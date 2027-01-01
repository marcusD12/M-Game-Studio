"""Validation for the 10.5 storm walk. No target-device inference from rendered clips."""
import math
def require(test,reason):
    if not test:raise ValueError(reason)
def number(v):
    return type(v) in (float,int) and math.isfinite(v)
def mechanics(d):
    for k,must in [('frames',240),('active_samples',480),('tread_samples',5760),('events',15),('wind_samples',40)]:
        require(type(d.get(k))==int and d[k]==must,'incomplete sample series: '+k)
    for k in ('packed_images','animated_trees','mesh_objects'):
        require(type(d.get(k))==int and d[k]>0,'invalid count: '+k)
    for k in ('max_pivot_drift_mm','median_contact_gap_mm','peak_contact_gap_mm','minimum_swing_gap_mm','max_tread_penetration_mm','min_forward_knee_mm','max_joint_separation_mm','max_skin_ring_offset_mm','root_excursion_mm','upper_tree_excursion_mm'):
        require(number(d.get(k)) and (k in ('min_forward_knee_mm','minimum_swing_gap_mm') or d[k]>=0),'invalid measurement: '+k)
    require(d['median_contact_gap_mm']<=d['peak_contact_gap_mm'],'contradictory pivot range')
    require(type(d.get('missing'))==list,'file dependency report required')
    flex=d['midstance_flexion_deg']
    require(isinstance(flex,list) and len(flex)==2 and all(number(a) for a in flex) and 0<=flex[0]<=flex[1]<=180,'invalid knee angles')
    issues=[]
    for field,cutoff in [('max_joint_separation_mm',1),('max_skin_ring_offset_mm',15),('max_pivot_drift_mm',2),('peak_contact_gap_mm',2),('root_excursion_mm',1)]:
        if d[field]>cutoff:issues.append(field)
    if d['min_forward_knee_mm']<=0:issues.append('knee direction')
    if d['minimum_swing_gap_mm']<0:issues.append('swing collision')
    if d['upper_tree_excursion_mm']<=d['root_excursion_mm']:issues.append('no distinct crown motion')
    if d['missing']:issues.append('resource references')
    notes=[]
    if d['max_tread_penetration_mm']>1:notes.append('Check tread penetration against surface compliance')
    return ('fail' if issues else 'measured'),dict(d,defects=issues,art_review=notes,scope='One storm walk, sampled pivot points and rings. Full collision and gameplay are separate checks.')
def browser(d):
    ranger=d.get('version')=='10.6'
    if ranger:
        require(d.get('route')=='creek-ranger' and type(d.get('pose_count'))==int and d['pose_count']==80,'unknown 10.6 route')
    else:
        require(d.get('version')=='10.5','unrecognized browser run')
    total,need=(80,75) if ranger else (240,120)
    require(d['warmup_seconds']==8 and d['measured_seconds']==24,'need an unedited browser run')
    require(d.get('mode') in ('Sky reflections','Scene reflections'),'unrecognized mode')
    require(type(d['width'])==int and type(d['height'])==int and d['width'] in (800,1280,1600,1920) and d['height']*8==d['width']*5,'invalid buffer size')
    require(isinstance(d['renderer'],str) and d['renderer'].strip() and type(d['software'])==bool,'renderer metadata missing')
    r=d['raw'];ms=r['callback_ms'];rendered=r['source_frames'];cpu=r['submit_ms']
    require(all(type(a)==list for a in [ms,rendered,cpu,r['gpu']]),'need raw series')
    require(len(ms)>0 and len(cpu)==len(rendered)==len(ms)+1,'inconsistent trace lengths')
    require(all(number(t) and t>0 for t in ms) and all(number(t) and t>=0 for t in cpu),'invalid time')
    require(all(type(f)==int and 1<=f<=total for f in rendered) and len(set(rendered))==d['frames_visited'],'bad sample labels')
    span=math.fsum(ms)
    require(span<=24000.01,'impossible duration')
    # Serial CPU time within the callback window. The final submission can
    # finish after the last callback. Allow a small timestamp quantization margin.
    require(math.fsum(cpu[:-1])<=span+2 and cpu[-1]<=24000,'impossible CPU submission time')
    if 'submit' in d:
        summary=d['submit']
        require(summary['count']==len(cpu) and all(abs(summary[key]-sorted(cpu)[math.ceil(p*len(cpu))-1])<.0001 for key,p in [('median_ms',.5),('p95_ms',.95),('p99_ms',.99)]),'bad CPU summary')
    def at(a,p):return sorted(a)[math.ceil(p*len(a))-1]
    require(d['callback']['count']==len(ms) and all(abs(d['callback'][name]-at(ms,p))<.0001 for name,p in [('median_ms',.50),('p95_ms',.95),('p99_ms',.99)]),'summary disagrees with raw intervals')
    result=dict(width=d['width'],height=d['height'],mode=d['mode'],renderer=d['renderer'],callback_samples=len(ms),source_coverage=len(set(rendered))/total,interval_p95_ms=at(ms,.95),interval_p99_ms=at(ms,.99),submit_p95_ms=at(cpu,.95),gpu_status=d['gpu_status'],scope='Browser callback cadence and CPU submission. GPU query time excludes presentation. Verify device identity and display separately.')
    gpu=r['gpu']
    if gpu:
        require(d['gpu_status'] in ('sampled','partial, pending queries excluded') and len(gpu)<=len(rendered),'invalid or disjoint GPU trace')
        # Both routes drain queries FIFO. Old captures have no submission IDs.
        # Match those samples to distinct ordered visits in one linear scan.
        cursor=0
        indexed='submission' in gpu[0]
        for x in gpu:
            require(type(x['frame'])==int and number(x['ms']) and x['ms']>0,'bad GPU sample')
            require(('submission' in x)==indexed,'mixed GPU trace formats')
            if indexed:
                pos=x['submission']
                require(type(pos)==int and cursor<=pos<len(rendered),'invalid or reused submission')
                cursor=pos
            else:
                while cursor<len(rendered) and rendered[cursor]!=x['frame']:cursor+=1
            require(cursor<len(rendered) and rendered[cursor]==x['frame'],'unmatched GPU observation')
            cursor+=1
        result['gpu_p95_ms']=at([x['ms'] for x in gpu],.95)
        require(d['gpu']['count']==len(gpu) and abs(d['gpu']['p95_ms']-result['gpu_p95_ms'])<.0001,'bad GPU summary')
    else:require(d.get('gpu') is None and d['gpu_status'] in ('no valid samples','extension unavailable','disjoint, measurements discarded'),'GPU evidence missing')
    sw=d['software'] or any(x in d['renderer'].lower() for x in ['swiftshader','llvmpipe','software rasterizer'])
    result['software']=sw
    if sw or sum(ms)<23000 or len(ms)<120 or len(set(rendered))<need:return 'incomplete',result
    return 'measured',result
