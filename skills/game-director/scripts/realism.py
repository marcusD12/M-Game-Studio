"""Generate 33 review decisions and check a project evidence index. Python 3.10+."""
import argparse, json, math, hashlib
from pathlib import Path
PROFILES = ('indie','stylized','realistic','aaa','cinematic')
# id | display | one intent per profile | required capability | fallback | inspect
ROWS = """textures|Texture Quality|medium authored high high highest|-|-|close-up seams, mip residency and streaming spikes
crowd|Crowd Density|low authored context context staged|-|-|unique silhouettes, collision, CPU cost and plausible occupancy
fov|Field of View|user user user user shot|-|-|declare vertical or horizontal axis and aspect, check aiming and edges
grain|Film Grain|off authored off off subtle|-|-|inspect sky gradients and dark skin at output scale
ca|Chromatic Aberration|off off off off off|-|-|edge text and contrast
dof|Depth of Field|off authored dialogue dialogue focus|-|-|focus changes, hair edges and gameplay cues
flare|Lens Flare|off authored subtle subtle motivated|-|-|occlude the source and verify fade
blur|Motion Blur|off optional optional optional shutter|-|-|fast pan and disocclusion, keep UI sharp
vignette|Vignetting|off authored subtle subtle subtle|-|-|inspect corners and accessibility
contact|Contact Shadows|low authored high high high|-|-|boot, tire and furniture contact at oblique angles
face|Improved Facial Lighting Geometry|basic authored high high highest|-|-|lids, lips, cornea, nose shadow and mouth cavity in motion
af|Anisotropy|4x 8x 8x 16x 16x|af|trilinear|grazing asphalt or trail texture under movement
caster|Local Shadow Mesh Quality|proxy authored matched matched full|-|-|compare caster and object outlines
local|Local Shadow Quality|medium authored high high highest|-|-|small overlapping lights and bias
range|Cascaded Shadows Range|short scene scene extended shot|csm|directional|check view-end fade while moving
cascade|Cascaded Shadows Resolution|medium medium high high highest|csm|directional|shimmer across split boundaries
distant|Distant Shadows Resolution|baked authored mixed high highest|-|-|roof and far canopy anchoring
fog|Volumetric Fog Resolution|depth authored medium high highest|volume|depth|inspect shafts, trails, horizon and low fog while moving
cloud|Volumetric Cloud Quality|sky authored medium high highest|cloud|sky|time continuity and horizon detail
decals|Max Dynamic Decals|32 64 128 256 512|decals|pooled-mesh|eviction of old prints before contact marks
ssr|Screen Space Reflections Quality|off authored medium high high|ssr|probes|edge loss, off-screen object and water shimmer
sss|Subsurface Scattering Quality|approx authored medium high highest|sss|wrapped|ear backlight, skin tone and waxiness
ao|Ambient Occlusion|low authored medium high high|ao|baked|avoid double darkening and halos
color|Color Precision|standard standard hdr hdr hdr|hdr|dithered|banding, tone curve and output transfer
mirror|Mirror Quality|probe authored half high high|planar|probe|perspective, self-visibility, update lag and cost
lod|Level of Detail|adaptive authored adaptive high shot|-|-|check shape and shading at threshold both directions
rt_reflect|Ray Traced Reflections|off off optional on on|rt_reflect|ssr-or-probes|off-screen reflections and noise
rt_sun|Ray Traced Sun Shadows|off off optional on on|rt_sun|directional|penumbra, foliage, thin wires and contact
rt_local|Ray Traced Local Shadows|off off optional on on|rt_local|shadow-map|cost and noise under many lights
rt_light|Ray Traced Lighting|off off optional on on|rt_light|baked-or-probes|indirect light, leakage, temporal smear
pt|Path Tracing|off off off off reference|pt|raster-reference|offline comparator only, track samples and denoising
dlss|DLSS|off off quality quality off|dlss|native|native comparison, ghosting, thin geometry and HUD
fg|Frame Generation|off off optional optional off|fg|off|base FPS, presented FPS, input latency and HUD artifacts"""
CAPS={'fsr','xess'} | {r.split('|')[3] for r in ROWS.splitlines()}-{'-'}
def plan(profile='realistic',caps=(),enable=()):
    if profile not in PROFILES or set(caps)-CAPS: raise ValueError('unknown profile or capability')
    out=[]
    for row in ROWS.splitlines():
        key,name,levels,cap,fallback,test=row.split('|')
        target=levels.split()[PROFILES.index(profile)]
        selected=target
        if target=='optional': selected='on' if key in enable else 'off'
        if selected not in ('off','authored','sky','depth','probe','standard','approx') and cap!='-' and cap not in caps:
            selected=fallback
        if key=='dlss' and selected=='native':selected=next((x+'-quality' for x in ('fsr','xess') if x in caps),'native')
        if selected=='ssr-or-probes':selected='ssr' if 'ssr' in caps else 'probes'
        out.append(dict(id=key,setting=name,target=target,requested=selected,inspect=test,state='unverified'))
    if set(enable)-{r['id'] for r in out if r['target']=='optional'}:raise ValueError('enable only available optional ids')
    return dict(schema='realism-12',profile=profile,capabilities=sorted(set(caps)),settings=out)
def review(p,index):
    # File presence and attribution only. Never infer visual quality from a filename.
    # A previous review may itself be passed as the plan. Rebuild derived fields.
    fresh=[{k:v for k,v in row.items() if k not in ('evidence','sha256','reason')} for row in p['settings']]
    for row in fresh:row['state']='unverified'
    p=dict(p,settings=fresh)
    data=json.loads(index.read_text(encoding='utf-8'))
    if data['profile']!=p['profile'] or not isinstance(data['settings'],dict):raise ValueError('wrong evidence')
    root=index.resolve().parent
    if set(data['settings'])-{a['id'] for a in p['settings']}:raise ValueError('unknown setting')
    for r in p['settings']:
        e=data['settings'].get(r['id'])
        if e is None:continue
        if e.get('requested')!=r['requested']:raise ValueError('stale setting '+r['id'])
        if e.get('state') in ('blocked','na','failed'):
            if not str(e.get('reason') or '').strip():raise ValueError('missing reason')
            r.update(state=e['state'],reason=e['reason']);continue
        if e.get('state')!='captured':raise ValueError('invalid state')
        for k in ('device','build','route','observed'):
            if not isinstance(e.get(k),str) or not e[k].strip():raise ValueError('missing '+k)
        f=(root/e['file']).resolve()
        if not f.is_relative_to(root) or not f.is_file() or not f.stat().st_size:raise ValueError('invalid capture')
        with f.open('rb') as src:
            h=hashlib.sha256()
            for chunk in iter(lambda:src.read(65536),b''): h.update(chunk)
        if r['id']=='fg' and r['requested']=='on':
            for k in ('base_fps','presented_fps','latency_ms'):
                v=e.get(k)
                if type(v) not in (float,int) or not math.isfinite(v) or v<=0:raise ValueError('missing '+k)
        r.update(state='captured',sha256=h.hexdigest(),evidence=e)
    p['missing']=[a['id'] for a in p['settings'] if a['state'] in ('failed','blocked','unverified')]
    return p
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('profile',choices=PROFILES)
    a.add_argument('--caps',nargs='*',choices=sorted(CAPS),default=[])
    a.add_argument('--enable',nargs='*',default=[])
    a.add_argument('--review',type=Path)
    opt=a.parse_args();p=plan(opt.profile,opt.caps,opt.enable)
    if opt.review:p=review(p,opt.review)
    print(json.dumps(p,indent=2))
    if p.get('missing'):raise SystemExit(2)
