"""Non-destructive smoke and regression tests. Run using Python 3.10+ without -O."""
from director import *
from fractions import Fraction
from itertools import product
import tempfile
if not __debug__:sys.exit('assertions required')
def verify():
    bad=0;total=0
    analyzer=module('difficulty_analyzer')['analyze']
    for n,m,th in product([10,20,25,40,50,100],repeat=3):
        if th>50:continue
        for a,b in product(range(n+1),range(m+1)):
            total+=1
            expected=100*(b*n-a*m)>=th*n*m
            hit=analyzer(dict(min_attempts=1,jump=th/100,stages=[dict(id='A',attempts=n,failures=a),dict(id='B',attempts=m,failures=b)]))[1]['spike']
            bad+=hit!=expected
    print('threshold cases',total,'errors',bad)
    assert total==315005 and bad==0
    # A nonempty failure object is truthy. Check actual findings at both entry points.
    expected={
        'multiplayer_validator':('fail',lambda x:x['issues']==[[12,'divergence']]),
        'map_validator':('pass',lambda x:x['paths'][0]['exit_steps']==[6]),
        'build_auditor':('fail',lambda x:sorted(i[1] for i in x['issues'])==['case','excluded']),
        'save_validator':('fail',lambda x:x['issues']==[['migrate','coins']]),
        'asset_auditor':('fail',lambda x:{i[1] for i in x['issues']}=={'rights unclear','over budget'}),
        'balance_analyzer':('measured',lambda x:x['A']['draws']==1 and x['B']['wins']==0),
        'performance_analyzer':('measured',lambda x:x['episode_count']==1 and x['over_budget']==2),
        'difficulty_analyzer':('measured',lambda x:[v['spike'] for v in x]==[False,True]),
        'dialogue_auditor':('measured',lambda x:x['repeats']==[['A',1,2]]),
        'economy_simulator':('measured',lambda x:0<x['reached']<x['runs'] and 1<=x['median_turn']<=24)}
    with tempfile.TemporaryDirectory() as td:
        jobs=[];observations=[]
        for p in sorted(ROOT.glob('*/examples/*.json')):
            if p.parent.parent.name=='game-director':continue
            data=json.loads(p.read_text())
            result=run(p.stem,data)
            assert expected[p.stem][1](result),p.stem
            jobs.append(dict(tool=p.stem,id=p.stem,data=data))
            observations.append(result)
        assert sorted(expected)==sorted(j['tool'] for j in jobs)
        test=Path(td)/'suite.json'
        test.write_text(json.dumps(dict(schema=1,build='synthetic',scenario='adapter parity',checks=jobs)))
        for job,result,(label,status,report) in zip(jobs,observations,suite(test),strict=True):
            assert status==expected[job['tool']][0] and report==result and job['id'] in label
        print('10 analyzer contracts and integrated findings agreed')
    assert simulate(6,100)['ok']
    p=HERE.parent/'examples'/'round.json'
    assert all(v[1]=='pass' for v in suite(p))
    d=json.loads(p.read_text())
    row=d['checks'][0]['data']
    for invalid in [True,None,1.2,'1',-1,{},float('inf'),1001]:
        row['states']['c3']['points']=invalid
        assert judge(row)=='incomplete'
    row['states']['c3']['points']=1
    assert judge(row)=='pass'
    row['events']*=2
    assert judge(row)=='event_error'
    row['events']=row['events'][:1]
    for s in row['states'].values():s['points']=2
    assert judge(row)=='wrong_score'
    row['states']['c3']['points']=1
    assert judge(row)=='disagree'
    assert not run('multiplayer_validator',dict(peers=['a','b'],ticks=[dict(tick=1,states=dict(a={},b={}))]))['ok']
    assert not run('save_validator',dict(version=1,required=['coins'],cases=[dict(id='x',expected={'name':'x'},actual={'name':'x','version':1,'coins':None})]))['ok']
    assert not run('map_validator',dict(grid=['SE#.'],require_all_cells=True))['ok']
    assert run('dialogue_auditor',dict(window=3,ignore_punctuation=True,lines=[dict(speaker='A',text=x) for x in ['Wait!','Wait.']]))['repeats']
    for i,seq in enumerate([[40]*6+[12]*594,([40]+[12]*99)*6]):
        v=run('performance_analyzer',dict(target_fps=60,frame_ms=seq))
        assert v['episode_count']==[1,6][i] and v['episodes'][0]['duration_ms']==[240,40][i]
    g=d['checks'][-1]['data'];g['keys']={'C':['door']}
    assert not graph(g)['ok']
    assert not localization(dict(base={'a':'{name}'},translated={'a':'xx'}))['ok']
    assert module('timing')['summarize'](io.StringIO('metric,cohort,start_ms,end_ms\na,x,0,20'))[0]['median_ms']==20
    print('Fixture and integrated checks passed')
if __name__=='__main__':verify()
