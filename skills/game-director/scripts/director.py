"""Realistic Game 12.0. Run from an unpacked plugin with Python 3.10+."""
import argparse, csv, html, io, json, math, os, re, runpy, sys, time, subprocess, statistics
from pathlib import Path
from functools import lru_cache
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
@lru_cache(None)
def module(name):
    if not re.fullmatch('[a-z_]+',name):raise ValueError('invalid name')
    src=list(ROOT.glob('*/scripts/'+name+'.py'))
    if len(src)!=1 or src[0].parent==HERE:raise ValueError('unknown analyzer')
    return runpy.run_path(str(src[0]))
def run(n,d):
    return module(n)['analyze'](d)
def judge(d):
    states=d.get('states',{})
    events=d.get('events',[])
    if set(states)!={'host','c1','c2','c3'} or not events:return 'incomplete'
    for s in states.values():
        if not isinstance(s,dict) or s.get('round')!='r1' or type(s.get('points')) not in (int,float) or not 0<=s['points']<=1000 or int(s['points'])!=s['points']:return 'incomplete'
    snap=run('multiplayer_validator',dict(peers=list(states),integer_fields=['points'],ticks=[dict(tick=10,states=states)]))
    if not snap['ok']:return 'disagree'
    if list(module('check_trace')['check'](json.dumps(e) for e in events)):return 'event_error'
    if events!=[dict(award='finish',event='score',round='r1',tick=10)]:return 'unexpected_event'
    return 'pass' if states['host']['points']==1 else 'wrong_score'

def scan(root):
    root=Path(root).resolve(strict=True)
    if not root.is_dir():raise ValueError('project directory required')
    engines=[]
    for n,m in [('Unity','ProjectSettings/ProjectVersion.txt'),('Godot','project.godot'),('Unreal','*.uproject'),('Blender','*.blend'),('Web','package.json')]:
        for file in sorted(root.glob(m)):
            if not file.resolve().is_relative_to(root):continue
            item={'engine_hint':n,'marker':str(file.relative_to(root))}
            if n=='Unity':item['version']=file.read_text()[:100].splitlines()[0]
            if n=='Unreal':item['association']=json.loads(file.read_text()).get('EngineAssociation')
            engines.append(item)
    counts={}
    for folder,dirs,files in os.walk(root):
        dirs[:]=[k for k in dirs if not k.startswith('.') and k not in ('Library','Temp','node_modules','Intermediate','Binaries','Saved','__pycache__')]
        for file in files:
            ext=Path(file).suffix.lower()
            if ext in '.cs .gd .ts .js .uasset .blend .glb .gltf .fbx .png .wav .tscn .unity .cpp'.split():counts[ext]=counts.get(ext,0)+1
    deps={}
    for path,key in [('Packages/manifest.json','dependencies'),('package.json','dependencies')]:
        p=root/path
        if p.is_file() and p.resolve().is_relative_to(root):deps[path]=sorted(json.loads(p.read_text()).get(key,{}))
    return dict(markers=engines,inventory=counts,declared_dependencies=deps)

def graph(d):
    from collections import deque
    def label(value):
        if not isinstance(value,str) or not value.strip():
            raise ValueError('expected a nonempty graph label')
        return value
    def labels(values):
        if not isinstance(values,list):
            raise ValueError('graph labels must be arrays')
        for value in values:
            label(value)
        return values

    # Check even unreachable branches so an early exit cannot hide malformed input.
    spawns=labels(d['spawns'])
    goals=set(labels(d['goals']))
    adj=d['edges']
    keys=d.get('keys',{})
    if not goals or not spawns:raise ValueError('missing goals or spawns')
    if not isinstance(adj,dict) or not isinstance(keys,dict):
        raise ValueError('expected node maps for edges and keys')
    pickups={label(node):frozenset(labels(items)) for node,items in keys.items()}
    for node,edges in adj.items():
        label(node)
        if not isinstance(edges,list):raise ValueError('expected an edge array')
        for edge in edges:
            if not isinstance(edge,dict):raise ValueError('invalid edge')
            label(edge.get('to'))
            if 'requires' in edge:labels(edge['requires'])

    result=[]
    for spawn in spawns:
        start=(spawn,pickups.get(spawn,frozenset()))
        q=deque([start])
        parents={start:None}
        found={}
        expanded=0
        while q:
            state=q.popleft()
            expanded+=1
            if expanded>50000:raise ValueError('state budget exceeded')
            loc,owned=state
            if loc in goals and loc not in found:
                # Store a path only for the first (shortest) arrival at each goal.
                path=[]
                cursor=state
                while cursor is not None:
                    path.append(cursor[0])
                    cursor=parents[cursor]
                found[loc]=path[::-1]
                if len(found)==len(goals):break
            for edge in adj.get(loc,()):
                if not owned.issuperset(edge.get('requires',())):continue
                dest=edge['to']
                child=(dest,owned|pickups[dest] if dest in pickups else owned)
                if child not in parents:
                    parents[child]=state
                    q.append(child)
        result.append(dict(spawn=spawn,paths=found,missing=sorted(goals-set(found))))
    return dict(ok=not any(r['missing'] for r in result),routes=result)

PRINTF=re.compile(r"%(?:(?:\d+\$)|(?:\([^)]+\)))?[-+ #0']*(?:\d+|\*)?(?:\.(?:\d+|\*))?(?:hh|ll|[hlLztj])?[diuoxXfFeEgGaAcsp]")
def placeholders(text):
    from string import Formatter
    named=[];ordered=[]
    def fields(t,depth=0):
        if depth>3:raise ValueError('unsupported nested format')
        for literal,key,spec,conversion in Formatter().parse(t):
            if key is not None:
                (ordered if key=='' else named).append(('brace',key,spec,conversion or ''))
                if spec:fields(spec,depth+1)
    fields(text)
    for m in PRINTF.finditer(text.replace('%%','')):
        token=m.group()
        if token.startswith('% ') and m.start() and text[m.start()-1].isdigit():continue
        (named if re.match(r'%(?:\d+\$|\()',token) else ordered).append(('printf',token))
    return sorted(named),ordered

def localization(d):
    issues=[]
    base=d['base'];target=d['translated']
    if not base or not target:raise ValueError('missing locale')
    for k,s in base.items():
        t=target.get(k,'')
        if not t.strip():issues.append([k,'missing'])
        elif placeholders(s)!=placeholders(t):issues.append([k,'placeholders'])
    if not isinstance(d.get('bounds',[]),list):raise ValueError('bounds must be an array')
    for row in d.get('bounds',[]):
        if row['id'] not in base:raise ValueError('bounds refer to an unknown string')
        for k in ('text_width','width','text_height','height'):
            v=row[k]
            if type(v) not in (int,float) or not math.isfinite(v) or v<0:raise ValueError('invalid text bounds')
        if row['text_width']>row['width'] or row['text_height']>row['height']:issues.append([row['id'],'overflow'])
    return dict(ok=not issues,issues=issues,scope='strings and supplied measurements only')

def controllers(d):
    if set(d)-{'events','expected_count','metadata'}:raise ValueError('unknown controller option')
    seats={};issues=[]
    if 'expected_count' in d and (type(d['expected_count'])!=int or d['expected_count']<0):raise ValueError('invalid expected count')
    def valid_id(x):
        return (type(x)==int and x>=0) or (type(x)==str and bool(x.strip()) and x==x.strip())
    # JSON object keys stringify IDs. Reject ambiguous aliases across a whole trace,
    # including disconnects, before a saved report can silently lose a binding.
    id_types={'device':{},'seat':{}}
    def remember(field,value):
        prior=id_types[field].setdefault(str(value),type(value))
        if prior is not type(value):
            raise ValueError('ambiguous '+field+' ID at event '+str(i))
    if not d['events']:raise ValueError('empty input')
    for i,e in enumerate(d['events']):
        dev,kind=e['device'],e['event']
        if not valid_id(dev) or (kind in ('join','action') and not valid_id(e.get('seat'))):raise ValueError('invalid device or seat at event '+str(i))
        remember('device',dev)
        if 'seat' in e:
            if not valid_id(e['seat']):raise ValueError('invalid seat')
            remember('seat',e['seat'])
        if kind=='join':
            if dev in seats or e['seat'] in seats.values():issues.append([i,'duplicate binding'])
            else:seats[dev]=e['seat']
        elif kind=='leave':
            if dev not in seats:issues.append([i,'unknown device'])
            elif 'seat' in e and seats[dev]!=e['seat']:issues.append([i,'wrong seat on leave'])
            else:del seats[dev]
        elif kind=='action':
            if dev not in seats or seats[dev]!=e['seat']:issues.append([i,'wrong seat'])
        else:raise ValueError('unknown event')
    if 'expected_count' in d and len(seats)!=d['expected_count']:issues.append(['end','count'])
    return dict(ok=not issues,issues=issues,seats=seats)

def inspect_asset(p):
    if p.suffix.lower() in ['.png','.jpg','.jpeg','.webp']:
        from PIL import Image
        with Image.open(p) as im:
            info=dict(size=im.size,rgba8_bytes=im.width*im.height*4)
            im.verify()
            return info
    if p.suffix.lower()=='.wav':
        import wave
        with wave.open(str(p)) as w:return dict(rate=w.getframerate(),channels=w.getnchannels(),duration=w.getnframes()/w.getframerate())
    if p.suffix.lower()=='.glb':
        import struct
        with p.open('rb') as src:
            magic,version,length,n,tag=struct.unpack('<4sIII4s',src.read(20))
            if magic!=b'glTF' or version!=2 or length!=p.stat().st_size or tag!=b'JSON' or n>min(length-20,32000000):raise ValueError('GLB header')
            a=json.loads(src.read(n))
    elif p.suffix.lower()=='.gltf':a=json.loads(p.read_text())
    else:raise ValueError('unsupported file')
    return dict(version=a['asset']['version'],meshes=len(a.get('meshes',[])),materials=len(a.get('materials',[])),animations=len(a.get('animations',[])),scope='inventory only')

def image_check(d,path):
    from PIL import Image,ImageChops
    baseline,current=path(d['baseline']),path(d['current'])
    if baseline==current:raise ValueError('baseline must be a separate capture')
    with Image.open(baseline) as left,Image.open(current) as right:
        if left.size!=right.size:return dict(ok=False,issue='resolution mismatch')
        w,h=left.size
        x,y,X,Y=d.get('region',[0,0,w,h])
        if any(type(n)!=int for n in (x,y,X,Y)) or not 0<=x<X<=w or not 0<=y<Y<=h:raise ValueError('invalid region')
        r=(x,y,X,Y)
        delta=ImageChops.difference(left.convert('RGBA').crop(r),right.convert('RGBA').crop(r))
        bands=delta.split()
        mx=bands[0]
        for band in bands[1:]:mx=ImageChops.lighter(mx,band)
        threshold=d.get('tolerance',0); limit=d.get('max_fraction',0)
        if type(threshold) not in (int,float) or type(limit) not in (int,float) or not 0<=threshold<=255 or not 0<=limit<=1:raise ValueError('invalid tolerance')
        changed=sum(mx.histogram()[int(threshold)+1:])/((X-x)*(Y-y))
        return dict(ok=changed<=limit,region=r,changed_fraction=changed)

def extra(n,d):
    if n=='network':
        sent=d['sent']; recv=d['received']
        if not sent or not isinstance(sent,dict) or not isinstance(recv,list):raise ValueError('need nonempty send log')
        def timestamp(value):
            if type(value) not in (int,float) or not math.isfinite(value) or value<0:
                raise ValueError('expected finite nonnegative milliseconds')
            return value
        for packet,value in sent.items():
            if not isinstance(packet,str) or not packet.strip():raise ValueError('invalid packet ID')
            timestamp(value)
        samples=[];seen=set();dups=0
        for e in recv:
            key=e['id']
            if key not in sent:raise ValueError('unknown packet')
            delta=timestamp(e['ack_ms'])-sent[key]
            if not math.isfinite(delta) or delta<0:raise ValueError('invalid monotonic timestamp')
            if key in seen:dups+=1;continue
            seen.add(key);samples.append(delta)
        return dict(unacknowledged_fraction=(len(sent)-len(seen))/len(sent),duplicate_acks=dups,median_rtt_ms=statistics.median(samples) if samples else None)
    if n=='budget':
        weights=0; observed=0; points=0; blockers=[];names=set()
        if not d['criteria']:raise ValueError('no criteria')
        for item in d['criteria']:
            if set(item)-{'name','weight','rating','evidence','source','human_required','minimum','required','metadata'}:
                raise ValueError('unknown criterion option')
            label=item['name']
            if not isinstance(label,str) or not label.strip() or label.strip().casefold() in names:raise ValueError('unique named criteria required')
            names.add(label.strip().casefold())
            w=item['weight'];s=item['rating']
            if type(w) not in (int,float) or not 0<w<=100:raise ValueError('weight')
            if type(item.get('minimum',2))!=int or not 0<=item.get('minimum',2)<=4:raise ValueError('minimum must be 0..4')
            if any(type(item[k])!=bool for k in ('required','human_required') if k in item):raise ValueError('invalid criterion flags')
            weights+=w
            if s is not None:
                if type(s)!=int or not 0<=s<=4 or not isinstance(item.get('evidence'),str) or not item['evidence'].strip():raise ValueError('rating needs evidence')
                if item.get('human_required') and item.get('source')!='human':raise ValueError('human evidence required')
                observed+=w;points+=w*s
            if item.get('required') and (s is None or s<item.get('minimum',2)):blockers.append(item['name'])
        return dict(coverage=observed/weights,assessed_percent=25*points/observed if observed else None,blockers=blockers)
    if n=='journey':
        current=d['initial'];seen=[];transitions=d['transitions']
        if not d['events']:raise ValueError('empty journey')
        for i,event in enumerate(d['events']):
            key=event['action']
            if key not in transitions.get(current,{}):return dict(ok=False,index=i,prior=current,invalid_action=key,replay=d['events'][:i+1])
            current=transitions[current][key];seen.append(current)
            if current!=event['observed']:return dict(ok=False,index=i,expected=current,replay=d['events'][:i+1])
        return dict(ok=current==d['final'],visited=seen)
    if n=='recovery':
        fields=d['fields']
        if not isinstance(d['pairs'],list) or not d['pairs'] or not isinstance(fields,list) or not fields:
            raise ValueError('require arrays of pairs and fields')
        if any(not isinstance(k,str) or not k.strip() for k in fields) or len(set(fields))!=len(fields):
            raise ValueError('expected distinct named save fields')
        def snapshot(value):
            if value is None:raise ValueError('missing nested recovery value')
            if isinstance(value,(list,dict)):
                for child in (value.values() if isinstance(value,dict) else value):snapshot(child)
        for i,pair in enumerate(d['pairs']):
            for k in d['fields']:
                a,b=pair['continuous'][k],pair['reloaded'][k]
                snapshot(a)
                snapshot(b)
                if json.dumps(a,sort_keys=True,allow_nan=False)!=json.dumps(b,sort_keys=True,allow_nan=False):
                    return dict(ok=False,index=i,field=k)
        return dict(ok=True)
    raise ValueError('unknown check')

def summarize(name,d,path):
    if name=='character_skin':
        from skin_review import check
        return check(d)
    if name in ('walk_mechanics','browser_pacing'):
        from field_review import mechanics,browser
        return (mechanics if name=='walk_mechanics' else browser)(d)
    if name=='environment':
        from life import advance
        if not isinstance(d['frames'],list) or not d['frames']:raise ValueError('missing controls')
        state={};peak={}
        for c in d['frames']:
            state=advance(state,c,1/30)
            for k,v in state.items():peak[k]=max(abs(v),peak.get(k,0))
        return 'measured',dict(state,frames=len(d['frames']),peak_absolute=peak)
    if name=='regions':
        from regions import regions
        return 'measured',regions(d,path)
    if name=='scene3d':
        if not isinstance(d.get('engine'),str) or not d['engine']:raise ValueError('missing engine')
        for k in ('meshes','solids','lights','materials'):
            if type(d[k])!=int or d[k]<0:raise ValueError('invalid count')
        if d['solids']>d['meshes']:raise ValueError('inconsistent counts')
        if any(not isinstance(d[k],list) for k in ('views','review','missing_images')):raise ValueError('missing evidence')
        if d['review'] or d['missing_images'] or not d['solids'] or not d['materials']:return 'fail',d
        if not d['views']:raise ValueError('missing camera samples')
        seen=set()
        flags=d.get('art_review',[])
        if not isinstance(flags,list) or any(not isinstance(x,str) or not x.strip() for x in flags):raise ValueError('invalid review notes')
        for view in d['views']:
            if view['frame'] in seen:raise ValueError('duplicate camera sample')
            seen.add(view['frame'])
            lo,hi=view['depth']
            if any(type(x) not in (int,float) or not math.isfinite(x) for x in (lo,hi)):raise ValueError('invalid camera depth')
            if type(view['frame'])!=int or type(view['centers'])!=int or not 0<view['centers']<=d['solids'] or not 0<lo<=hi:raise ValueError('invalid camera sample')
        return 'measured',d
    if name=='round':
        verdict=judge(d)
        return ('pass' if verdict=='pass' else 'incomplete' if verdict=='incomplete' else 'fail'),verdict
    if name=='trace':
        if not d['events']:raise ValueError('missing trace')
        issues=list(module('check_trace')['check'](json.dumps(x) for x in d['events']))
        return ('fail' if issues else 'pass'),issues
    if name=='timing':return 'measured',module('timing')['summarize'](io.StringIO(path(d['csv']).read_text(encoding='utf-8-sig')))
    if name in ('network','quality','journey','recovery'):
        v=extra('budget' if name=='quality' else name,d)
        if name=='quality' and v['blockers']:return 'blocked',v
    elif name=='forest_replay':
        from forest import check,pixels
        result=check(d)
        if "pixels" in d:
            result.update(pixels(d,path))
            result["violations"]+=result["pixel_errors"]
            result["scope"]="Metadata and source matching outside glow band. Inspect source content and transition line manually."
        else:result["pixel_frames"]=0
        return ('fail' if result['violations'] else 'measured'),result
    elif name=='paired_render':
        from compare import compare
        return 'measured',compare(d,path)
    elif name=='sequence':
        from temporal import sequence
        return 'measured',sequence(d,path)
    elif name=='image':v=image_check(d,path)
    elif name=='asset':v=inspect_asset(path(d['file']))
    elif name=='graph':v=graph(d)
    elif name=='seeds':
        if not isinstance(d['maps'],list) or not d['maps']:raise ValueError('missing seeds')
        seen=set()
        for g in d['maps']:
            seed=g['seed']
            if type(seed) not in (str,int) or not str(seed).strip():raise ValueError('invalid seed')
            key=str(seed).strip()
            if key in seen:raise ValueError('duplicate seed')
            seen.add(key)
        tests=[dict(seed=g['seed'],**graph(g)) for g in d['maps']]
        v=dict(ok=all(g['ok'] for g in tests),results=tests)
    elif name=='controllers':v=controllers(d)
    elif name=='localization':v=localization(d)
    elif name=='memory':
        values=d['resident_mb']
        if len(values)<2 or any(type(x) not in [int,float] or x<0 or not math.isfinite(x) for x in values):raise ValueError('invalid samples')
        v=dict(peak_mb=max(values),growth_mb=values[-1]-values[0],
               peak_growth_mb=max(values)-values[0],samples=len(values),
               scope='growth alone does not establish a leak')
    else:v=run(name,d)
    if name=='multiplayer_validator' and any(i[1]=='incomplete' for i in v['issues']):return 'incomplete',v
    if isinstance(v,dict) and type(v.get('ok'))==bool:return ('pass' if v['ok'] else 'fail'),v
    return 'measured',v

def suite(file):
    base=file.resolve().parent
    def path(x):
        p=(base/x).resolve()
        if not p.is_relative_to(base):raise ValueError('file outside evidence directory')
        return p
    def unique_fields(items):
        record={}
        for key,value in items:
            if key in record:raise ValueError('duplicate evidence key '+key)
            record[key]=value
        return record
    def read_evidence(source):
        return json.loads(source.read_text(encoding='utf-8-sig'),object_pairs_hook=unique_fields)
    data=read_evidence(file)
    if not isinstance(data,dict) or type(data.get('schema')) is not int or data['schema']!=1 or not isinstance(data.get('checks'),list) or not data['checks'] or any(not isinstance(data.get(k),str) or not data[k].strip() for k in ('build','scenario')):raise ValueError('invalid suite')
    from collections import Counter
    ids=Counter(j['id'] for j in data['checks'] if isinstance(j,dict) and isinstance(j.get('id'),str))
    for i,job in enumerate(data['checks']):
        name='invalid check'
        try:
            if not isinstance(job.get('tool'),str) or not job['tool']:raise ValueError('missing tool')
            name=job['tool']
            if 'id' in job:
                k=job['id']
                if not isinstance(k,str) or not k.strip() or k!=k.strip() or ids[k]!=1:raise ValueError('need a unique check id')
            if ('data' in job)==('file' in job):raise ValueError('choose exactly one evidence source')
            d=job['data'] if 'data' in job else read_evidence(path(job['file']))
            # One build per suite. Strip explicit provenance before strict analyzer validation.
            if isinstance(d,dict) and 'build' in d:
                if d['build']!=data['build']:raise ValueError('evidence belongs to another build')
                d={key:value for key,value in d.items() if key!='build'}
            status,v=summarize(name,d,path)
            json.dumps(v,allow_nan=False)
            if set(job)-{'data','file','tool','limits','minimums','maximums','name','id','description'}:raise ValueError('unknown check option')
            if any(k in job for k in ('limits','minimums','maximums')) and status in ('measured','pass'):
                low=job.get('minimums',{})
                if 'limits' in job and 'maximums' in job:raise ValueError('choose limits or maximums')
                high=job.get('maximums',job.get('limits',{}))
                for k in ('limits','minimums','maximums'):
                    if k in job and (not isinstance(job[k],dict) or not job[k]):raise ValueError('empty or invalid bounds')
                if name=='quality' and high.keys() & {'assessed_percent','coverage'}:raise ValueError('use minimums for quality metrics')
                if name=='quality' and 'assessed_percent' in low and v['coverage']<1 and 'coverage' not in low:raise ValueError('partial score requires a coverage minimum')
                def numeric(x):return type(x) in (int,float) and math.isfinite(x)
                for k in set(low)|set(high):
                    if not numeric(v[k]) or any(not numeric(m[k]) for m in (low,high) if k in m):raise ValueError('finite numeric bounds and result required')
                    if name=='quality' and k in low and not 0<=low[k]<=(1 if k=='coverage' else 100):raise ValueError('quality threshold out of range')
                    if k in low and k in high and low[k]>high[k]:raise ValueError('reversed bounds')
                    # Only absorb floating point roundoff in the derived rate.
                    eps=2*math.ulp(v[k]) if name=='performance_analyzer' and k=='mean_fps' else 0
                    if (k in low and low[k]-v[k]>eps) or (k in high and v[k]-high[k]>eps):status='fail'
                if status=='measured' and not (name in ('scene3d','walk_mechanics','character_skin') and v.get('art_review')):status='pass'
        except (ImportError,OSError) as exc:status,v='blocked',str(exc)
        except Exception as exc:status,v='incomplete',str(exc)
        tag=job.get('id',job.get('name')) if isinstance(job,dict) else None
        suffix=f' [{tag}]' if isinstance(tag,str) and tag.strip() else ''
        yield f'{i+1}. {name}{suffix}',status,v

def save_report(out,title,results):
    out.mkdir(parents=True,exist_ok=False)
    manifest=ROOT.parent/'plugin.json'
    version=json.loads(manifest.read_text(encoding='utf8')).get('version','unknown') if manifest.is_file() else 'unpackaged'
    report=dict(schema=1,toolkit=version,scenario=title,checks=results)
    (out/'results.json').write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False),encoding='utf8')
    esc=html.escape
    blocks=''.join('<details data-status="'+s+'"><summary><b>'+s+'</b> '+esc(k)+'</summary><pre>'+esc(json.dumps(v,indent=2,ensure_ascii=False))+'</pre></details>' for k,s,v in results)
    ui="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Realistic Game """+esc(version)+"""</title>
<style>body{background:#10232d;color:#eef6f1;font:16px system-ui;max-width:920px;margin:6vh auto;padding:0 18px}small,b{color:#74e7c1}details{padding:16px;border-bottom:1px solid #41606e}summary,select{cursor:pointer}b{display:inline-block;width:110px;text-transform:uppercase;font-size:13px}details:not([data-status=pass]) b{color:#ffc06d}pre{overflow:auto}select{padding:8px}</style>
<small>REALISTIC GAME / """+esc(version)+""" • LOCAL EVIDENCE</small><h1>"""+esc(title)+"""</h1><p>Results apply only to these checks. Measured values are observations. Inspect any art_review flags even when numerical budgets are met. A pass applies only to the supplied checks.</p>
<select onchange="document.querySelectorAll('details').forEach(e=>e.hidden=this.value!='all'&&e.dataset.status!=this.value)"><option>all</option><option>pass</option><option>fail</option><option>incomplete</option><option>blocked</option><option>measured</option></select>"""+blocks
    (out/'dashboard.html').write_text(ui,encoding='utf8')
    print(out,[(k,s) for k,s,_ in results])
    return 2 if not results or any(s in ('incomplete','blocked') for _,s,_ in results) else 1 if any(s=='fail' for _,s,_ in results) else 0

def simulate(seed,count):
    import random
    rng=random.Random(seed)
    for i in range(count):
        free=set(range(4)); active={}; events=[]
        for _ in range(40):
            dev=rng.randrange(4)
            if dev not in active:
                seat=rng.choice(sorted(free));free.remove(seat);active[dev]=seat
                events.append(dict(device=dev,event='join',seat=seat))
            elif rng.random()<.3:
                free.add(active.pop(dev));events.append(dict(device=dev,event='leave'))
            else:events.append(dict(device=dev,event='action',seat=active[dev]))
        if not controllers(dict(events=events,expected_count=len(active)))['ok']:return dict(ok=False,events=events)
        fault=events+[dict(device=5,event='action',seat=0)]
        if controllers(dict(events=fault))['ok']:return dict(ok=False,events=fault)
    return dict(ok=True,seed=seed,valid=count,injected=count,scope='synthetic local-input model')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['scan','lab','suite','simulate'])
    parser.add_argument('source',nargs='?',type=Path)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--repeat',type=int,default=3)
    parser.add_argument('--seed',type=int,default=6)
    a=parser.parse_args()
    if a.out.exists():parser.error('choose a new output directory')
    results=[];title=a.mode
    try:
        if a.mode in ('suite','scan') and not a.source:raise ValueError('source required')
        if a.mode=='lab':
            if not 1<=a.repeat<=20:raise ValueError('repeat must be 1..20')
            from lab import lab
            title='Godot local fixture • expected fault detection'
            for k,ok,v in lab(a.repeat,judge):results.append((k,'pass' if ok else 'fail',v))
        elif a.mode=='scan':results.append(('Project inventory','measured',scan(a.source)))
        elif a.mode=='simulate':
            d=simulate(a.seed,100);results.append(('Synthetic controller traces','pass' if d['ok'] else 'fail',d))
        else:
            data=json.loads(a.source.read_text(encoding='utf-8-sig'))
            title=str(data['build'])+' / '+str(data['scenario'])
            results.extend(suite(a.source))
    except Exception as exc:
        results.append((a.mode,'blocked' if isinstance(exc,(OSError,subprocess.SubprocessError,RuntimeError,ImportError)) else 'incomplete',str(exc)))
    return save_report(a.out,title,results)

if __name__=='__main__':sys.exit(main())
