"""Small synthetic cross-system regressions. Requires Python assertions."""
from reliability_test import check
from routing import score
from director import suite
from pathlib import Path
import tempfile,json
if not __debug__:raise SystemExit('enable assertions')
def verify():
    # High-end graphics: single assets fit, combined residency proxy and spikes exceed caps.
    assets=dict(available=['a','b'],assets=[dict(path=i,license='fixture',bytes=80) for i in 'ab'],max_bytes=90)
    assert check('asset_auditor',dict(assets,total_budget_bytes=159))=='fail'
    assert check('asset_auditor',dict(assets,total_budget_bytes=160))=='pass'
    assert check('memory',dict(resident_mb=[100,180,100]),maximums=dict(peak_growth_mb=50))=='fail'
    assert check('performance_analyzer',dict(target_fps=60,frame_ms=[12]*999+[91]),maximums=dict(worst_ms=45))=='fail'
    # Party: handoff, restart, stale input.
    seq=[dict(event='join',seat=1,device=1),dict(event='leave',device=1),dict(event='join',seat=1,device=2)]
    for dev,status in [(2,'pass'),(1,'fail')]:
        assert check('controllers',dict(events=seq+[dict(event='action',device=dev,seat=1)],expected_count=1))==status
    # Horror: prior observation and an unsupported location change.
    seen=dict(event='observed',actor='guard',target='p',tick=1,point=[1,0,1])
    for x,status in [(1,'pass'),(2,'fail')]:
        assert check('trace',dict(events=[seen,dict(seen,tick=2,event='last_known',point=[x,0,1])]))==status
    # Racing: checkpoint continuity after reloading.
    for value,status in [(3,'pass'),(2,'fail'),(None,'incomplete')]:
        pair=dict(continuous={'lap':{'gate':3}},reloaded={'lap':{'gate':value}})
        assert check('recovery',dict(fields=['lap'],pairs=[pair]))==status
    # Co-op: disconnect, ownership change, invalid claim.
    a=dict(event='claim',task='wheel',actor='one',tick=1)
    b=dict(a,actor='two',tick=3)
    assert check('trace',dict(events=[a,b]))=='fail'
    assert check('trace',dict(events=[a,dict(a,event='release',tick=2),b]))=='pass'
    case=dict(id='return',actual=dict(version=1,x=None),expected=dict(version=1))
    save=dict(required=['x'],version=1,cases=[case])
    for nulls,status in [('xyz','incomplete'),([], 'fail'),(['x'],'pass')]:
        assert check('save_validator',dict(save,nullable=nulls))==status
    assert check('save_validator',dict(save,cases=[case,case]))=='incomplete'
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        (root/'trial.json').write_text('{"resident_mb":[1,99],"resident_mb":[1,1]}')
        job=dict(tool='memory',file='trial.json',maximums=dict(growth_mb=2))
        p=root/'suite.json'
        p.write_text(json.dumps(dict(schema=1,build='unit',scenario='duplicates',checks=[job])))
        assert next(suite(p))[1]=='incomplete'
    result=score({'game-physics/explicit':['unknown','unknown']})
    assert result['unknown']==['unknown'] and result['duplicate_cases']==['game-physics/explicit']
    assert result['extra']==result['missing']==1 and result['exact']==0
    print('Five synthetic scenario groups, evidence and route controls passed')
if __name__=='__main__':verify()
