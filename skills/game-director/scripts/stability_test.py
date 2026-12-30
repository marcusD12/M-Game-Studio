"""Offline v10.1 regression fixtures. Requires assertions."""
from director import suite,simulate
from pathlib import Path
import tempfile,json
if not __debug__:raise RuntimeError('Assertions required')
jobs=[];expected=[]
def add(tool,data,status,**kw):
    jobs.append(dict(tool=tool,data=data,**kw));expected.append(status)
for dev,seat in [(None,None),(None,0),(0,None),('',0),(0,' '),(-1,1),(True,0),(0,False),(1.2,0),([],0)]:
    add('controllers',dict(events=[dict(event='join',device=dev,seat=seat)]),'incomplete')
for dev,seat in [(0,0),('pad','P1')]:
    evt=dict(event='join',device=dev,seat=seat)
    add('controllers',dict(events=[evt,dict(evt,event='action'),dict(device=dev,event='leave')],expected_count=0),'pass')
    add('controllers',dict(events=[evt,evt]),'fail')
    add('controllers',dict(events=[evt],expected_count=True),'incomplete')
for a,b,status in [('Time %.2f','Time','fail'),('%.2f','%.1f','fail'),('%s %d','%d %s','fail'),('%1$s %2$d','%2$d %1$s','pass'),('{a} {b}','{b} {a}','pass'),('%.2f seconds','ثانية %.2f','pass'),('%% %d','%d','pass'),('{n:.2f}','{n}','fail'),('%03d %03d','%03d','fail'),('{x}','{x','incomplete'),('50% discount','خصم 50%','pass')]:
    add('localization',dict(base={'a':a},translated={'a':b}),status)
for rating,status,bounds in [(0,'incomplete',dict(limits=dict(assessed_percent=90))),(0,'fail',dict(minimums=dict(assessed_percent=90))),(4,'pass',dict(minimums=dict(assessed_percent=100,coverage=1))),(3,'pass',dict(minimums=dict(assessed_percent=75))),(4,'incomplete',dict(minimums=dict(coverage=2))),(4,'incomplete',dict(minimums=dict(coverage=True))),(4,'incomplete',dict(minimum=dict(coverage=1)))]:
    add('quality',dict(criteria=[dict(name='visual',weight=1,rating=rating,evidence='fixture')]),status,**bounds)
q=dict(criteria=[dict(name='lighting',weight=1,rating=4,evidence='fixture'),dict(name='review',weight=1,rating=None,human_required=True)])
add('quality',q,'incomplete',minimums=dict(assessed_percent=90))
add('quality',q,'fail',minimums=dict(assessed_percent=90,coverage=1))
for lo,hi,status in [(1,3,'pass'),(3,3,'pass'),(2,2,'fail'),(4,5,'fail'),(5,2,'incomplete')]:
    add('memory',dict(resident_mb=[1,4]),status,minimums=dict(growth_mb=lo),maximums=dict(growth_mb=hi))
with tempfile.TemporaryDirectory() as td:
    dest=Path(td)/'fixtures.json'
    dest.write_text(json.dumps(dict(schema=1,build='test',scenario='stability',checks=jobs)))
    actual=list(suite(dest))
    assert len(actual)==len(expected)
    for job,(_,status,details),want in zip(jobs,actual,expected):assert status==want,(job,status,details,want)
print(len(jobs),'regressions passed')
if __name__=='__main__':
    for seed in range(10):assert simulate(seed,1000)['ok']
    print('10000 valid and 10000 injected synthetic traces passed')
