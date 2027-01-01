import json,tempfile
from pathlib import Path
from realism import plan,review,CAPS,PROFILES
if not __debug__:raise SystemExit('run without -O')
for mode in PROFILES:
    for caps in ((),CAPS,('af','ssr')):
        settings=plan(mode,caps)['settings']
        assert len(settings)==len({r['id'] for r in settings})==33
        assert all(r['state']=='unverified' and r['inspect'] for r in settings)
def get(mode,caps=(),enable=()):
    return {r['id']:r['requested'] for r in plan(mode,caps,enable)['settings']}
assert get('aaa')['rt_reflect']=='probes'
assert get('aaa',['ssr'])['rt_reflect']=='ssr'
assert get('aaa',['fsr'])['dlss']=='fsr-quality'
assert get('realistic',CAPS)['fg']=='off'
assert get('aaa',CAPS,['fg'])['fg']=='on'
assert get('cinematic',CAPS)['pt']=='reference'
assert get('indie',CAPS)['rt_sun']=='off'
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'index.json';(p.parent/'proof').write_text('fixture')
    rec=dict(requested='on',state='captured',device='fixture',build='debug',route='test',file='proof',observed='synthetic',base_fps=50,presented_fps=96,latency_ms=29)
    def audit(**kwargs):
        p.write_text(json.dumps(dict(profile='aaa',settings=dict(fg=rec|kwargs))))
        return review(plan('aaa',CAPS,['fg']),p)
    assert len(audit()['missing'])==32
    for changes in (dict(file='../x'),dict(state='pass'),dict(requested='off'),dict(latency_ms=0),dict(base_fps=True),dict(presented_fps=float('nan')),dict(state='na')):
        try:audit(**changes)
        except ValueError:pass
        else:raise AssertionError(changes)
print('15 profile matrices, 7 capability controls, partial review and 7 invalid records passed')

with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'index.json'
    source=plan('aaa')
    records={r['id']:dict(requested=r['requested'],state='na',reason='probe') for r in source['settings']}
    p.write_text(json.dumps(dict(profile='aaa',settings=records)))
    previous=review(source,p)
    assert not previous['missing']
    p.write_text(json.dumps(dict(profile='aaa',settings={})))
    for candidate in (source,previous):
        result=review(candidate,p)
        assert len(result['missing'])==33
        assert all(r['state']=='unverified' and not {'reason','sha256','evidence'}&r.keys() for r in result['settings'])
    assert not previous['missing']
print('Plan reuse and result isolation passed')
