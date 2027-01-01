"""Offline regression checks for handoffs and reporting. No host model invocation."""
import json,re,tempfile
from pathlib import Path
from director import ROOT,suite,save_report
from routing import cases,score,handoffs,unique
if not __debug__:raise RuntimeError('Assertions required')
def check():
    skills={f.parent.name:f for f in ROOT.glob('*/SKILL.md')}
    handoff=ROOT/'game-director/references/integration.md'
    count=0
    for name,file in skills.items():
        doc=file.read_text(encoding='utf8')
        assert 'name: '+name+'\n' in doc,name
        assert 'references/integration.md' in doc,name
        for link in re.findall(r'(?:\.\./[\w-]+/)?(?:references|scripts|examples)/[\w./-]+\.(?:md|py|js|json|gd|html)\b',doc):
            target=(file.parent/link).resolve()
            assert target.is_relative_to(ROOT) and target.is_file(),(name,link)
            count+=1
    assert (handoff.parent/'../../scene-realism/references/visual-production.md').is_file()
    records=list(cases())
    assert len(records)==len(set(x['id'] for x in records))==len(skills)*8
    for row in records:
        assert set(row['expected'])<=skills.keys()
    transfers=list(handoffs())
    assert len({c['id'] for c in transfers})==len(skills)*2
    assert len({c['prompt'] for c in transfers})==len(transfers)
    known={case['id']:case['expected'] for case in transfers}
    assert score(known,True)['exact']==len(known)
    for transform in (lambda v:v[::-1],lambda v:v[:1],lambda v:v+v[:1]):
        observed={k:transform(v) for k,v in known.items() if len(v)==2}
        report=score(observed,True)
        assert report['exact']==0 and report['observed']==len(skills)
    try:json.loads('{"example":[],"example":[]}',object_pairs_hook=unique)
    except ValueError:pass
    else:raise AssertionError('duplicate choice silently accepted')
    print(len(transfers),'handoff fixtures and',3*len(skills),'negative controls passed')
    key='game-physics/explicit'
    assert score({key:['game-physics','game-physics']})['exact']==0
    assert score({key:['game-physics']})['exact']==1
    assert score({'game-physics/negative':[]})['exact']==1
    assert score({key:['game-vehicles']})['exact']==0
    src=ROOT/'game-director/examples/round.json'
    obj=json.loads(src.read_text(encoding='utf8'))
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'test.json'
        for field,value in [('schema',True),('build','  '),('scenario',{}),('checks',{})]:
            path.write_text(json.dumps({**obj,field:value}),encoding='utf8')
            try:list(suite(path))
            except ValueError:continue
            raise AssertionError(field)
        out=Path(tmp)/'report'
        assert save_report(out,'cross-system',list(suite(src)))==0
        version=json.loads((ROOT.parent/'plugin.json').read_text(encoding='utf8'))['version']
        assert version==json.loads((out/'results.json').read_text(encoding='utf8'))['toolkit']
        assert version in (out/'dashboard.html').read_text(encoding='utf8')
    print(len(skills),'skills,',count,'references,',len(records),'templates checked. Host selections untested.')
if __name__=='__main__':check()
