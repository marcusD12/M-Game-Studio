"""Compare canonical gameplay snapshots or stable state IDs at acknowledged ticks. Exclude cosmetic particles and interpolation. Logs must cover the same roster period."""
import sys, json, math
from statistics import median

def integer(x, minimum=1):
    if type(x) is not int or x < minimum:
        raise ValueError('integer outside range')
    return x

def num(x):
    if type(x) not in (int,float) or not math.isfinite(x) or x<0:
        raise ValueError('expected finite nonnegative number')
    return x

def label(x):
    if not isinstance(x,str) or not x.strip():
        raise ValueError('empty label')
    return x

def rows(x, empty=False):
    if not isinstance(x,list) or (not x and not empty):
        raise ValueError('invalid list')
    return x

def canonical(v,required):
    if v is None or v=={} or v==[] or isinstance(v,str) and not v.strip():
        raise ValueError("empty snapshot")
    if required and (not isinstance(v,dict) or any(v.get(k) is None for k in required)):
        raise ValueError("missing required fields")
    if isinstance(v,dict):
        v=v.copy()
        for k in required:
            val=v[k]
            if type(val) not in (int,float) or not abs(val)<=9007199254740991 or int(val)!=val:
                raise ValueError("invalid integral field "+k)
            v[k]=int(val)
    return json.dumps(v,sort_keys=True,allow_nan=False)

def analyze(d):
    if set(d)-{'peers','ticks','integer_fields'}:raise ValueError('unknown multiplayer option')
    keys=[label(k) for k in rows(d.get('integer_fields',[]),True)]
    if len(set(keys))!=len(keys):raise ValueError('duplicate integral field')
    peers=[label(x) for x in rows(d['peers'])]
    if len(set(peers))!=len(peers) or len(peers)<2: raise ValueError('bad roster')
    issues=[]; last=-1
    for row in rows(d['ticks']):
        t=integer(row['tick'],0); state=row['states']
        if t<=last or not isinstance(state,dict): raise ValueError('bad snapshot')
        last=t
        if set(state)!=set(peers): issues.append([t,'roster mismatch'])
        else:
            try:
                if len({canonical(x,keys) for x in state.values()})!=1: issues.append([t,'divergence'])
            except ValueError as exc:
                issues.append([t,'incomplete',str(exc)])
    return dict(ok=not issues,issues=issues)

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python '+sys.argv[0]+' input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as stream:
            result=analyze(json.load(stream))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as exc:
        sys.exit('Invalid input: '+str(exc))
