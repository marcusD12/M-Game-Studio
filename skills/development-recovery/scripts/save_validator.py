"""Compare post-load snapshots from disposable save fixtures to expected top-level fields. Does not open live saves or execute migrations."""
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

def analyze(d):
    issues=[]; ver=integer(d['version']);keys=[label(k) for k in rows(d['required'])]
    nullable={label(k) for k in rows(d.get('nullable',[]),True)}
    seen=set()
    for c in rows(d['cases']):
        a=c['actual']; b=c['expected']; name=label(c['id'])
        if name in seen:raise ValueError('duplicate save case')
        seen.add(name)
        json.dumps([a,b],allow_nan=False)
        if not isinstance(a,dict) or not isinstance(b,dict) or not b: raise ValueError('invalid case')
        if type(a.get('version'))!=int or a['version']!=ver: issues.append([name,'version'])
        for k in sorted(set(keys)|set(b)):
            if k not in a or (a[k] is None and k not in nullable) or (k in b and json.dumps(a[k],sort_keys=True)!=json.dumps(b[k],sort_keys=True)):issues.append([name,k])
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
