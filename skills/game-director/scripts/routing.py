"""Generate 800 starter cases or score recorded host choices. No model invocation."""
import argparse,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def cases():
    targets={}
    for file in sorted(ROOT.glob('*/SKILL.md')):
        line=next(x for x in file.read_text(encoding='utf8').splitlines() if x.startswith('description:'))
        targets[file.parent.name]=line[12:].strip().strip('"')
    names=list(targets)
    for i,n in enumerate(names):
        desc=targets[n];other=names[(i+37)%len(names)]
        for kind,prompt,want in [
         ('explicit',f'Use {n} for my project.',[n]),
         ('goal',f'Help with this goal. {desc}',[n]),
         ('context',f'For the current build, {desc} Keep the existing art.',[n]),
         ('ambiguous',f'Which workflow would you consider for this issue? {desc}',[n]),
         ('combined',desc+' Also, '+targets[other],[n,other]),
         ('negative',f'Count the letters in "{n}". Do not operate on a project.',[]),
         ('mixed','ساعدني في هذه المهمة مع الحفاظ على أسلوب اللعبة. '+desc,[n]),
         ('preserve',desc+' Do not change any approved input settings.',[n])]:
            yield dict(id=n+'/'+kind,prompt=prompt,expected=want)
def handoffs():
    source=ROOT/'game-director/references/handoffs.md'
    names={f.parent.name for f in ROOT.glob('*/SKILL.md')}
    seen=set()
    for line in source.read_text(encoding='utf8').splitlines():
        if not line.startswith('| ') or line.startswith('| Lead |'):continue
        lead,goal,partner,follow=[x.strip() for x in line.strip('|').split('|')]
        if lead in seen or lead==partner or not {lead,partner}<=names or not goal or not follow:
            raise ValueError('invalid owner or handoff '+lead)
        seen.add(lead)
        yield dict(id=lead+'/lead',prompt=goal,expected=[lead])
        yield dict(id=lead+'/transfer',prompt=goal+' Then '+follow[0].lower()+follow[1:],expected=[lead,partner])
    if seen!=names:raise ValueError('incomplete owner coverage')
def unique(items):
    result={}
    for key,value in items:
        if key in result:raise ValueError('duplicate recorded choice '+key)
        result[key]=value
    return result
def score(actual,ordered=False):
    tests={t['id']:t for t in (handoffs() if ordered else cases())}
    if not isinstance(actual,dict) or not actual or set(actual)-set(tests):raise ValueError('unknown or empty case set')
    errors=[];unknown=set();duplicates=[];extra=0;missing=0
    known={x for case in tests.values() for x in case['expected']}
    for k,v in actual.items():
        if not isinstance(v,list) or any(type(s)!=str for s in v):raise ValueError('expected workflow list')
        selected=set(v)
        expected=set(tests[k]['expected'])
        unknown.update(selected-known)
        if len(v)!=len(selected):duplicates.append(k)
        extra+=len(selected-expected)
        missing+=len(expected-selected)
        if len(v)!=len(selected) or selected!=expected or (ordered and v!=tests[k]["expected"]):errors.append(dict(id=k,expected=tests[k]['expected'],selected=v))
    return dict(total=len(tests),observed=len(actual),exact=len(actual)-len(errors),unrun=len(tests)-len(actual),mismatches=errors,unknown=sorted(unknown),duplicate_cases=duplicates,extra=extra,missing=missing)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--observed',type=Path)
    p.add_argument('--handoffs',action='store_true')
    args=p.parse_args()
    try:
        if args.observed:
            observed=json.loads(args.observed.read_text(encoding='utf-8-sig'),object_pairs_hook=unique)
            result=score(observed,args.handoffs)
        else:
            result=list(handoffs() if args.handoffs else cases())
    except (ValueError,OSError) as exc:p.error(str(exc))
    print(json.dumps(result,ensure_ascii=True,indent=2))
