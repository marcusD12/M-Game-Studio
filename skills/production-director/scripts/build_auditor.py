"""Compare relative paths from a required-file manifest and packaged inventory. Report exact missing paths, case mismatches, case collisions and unwanted suffixes. A clean list still needs a launch test."""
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
    def path(x):
        s=label(x).replace(chr(92),'/')
        if ':' in s or any(v in ('','.','..') for v in s.split('/')): raise ValueError('use relative paths')
        return s
    req={path(x) for x in rows(d['required'])}
    pack=[path(x) for x in rows(d['packaged'],True)]
    suffix=tuple(label(x).casefold() for x in rows(d['excluded_suffixes'],True))
    lookup={}; issues=[]
    for x in pack:
        if x.casefold() in lookup: issues.append([x,'collision'])
        lookup[x.casefold()]=x
        if x.casefold().endswith(suffix): issues.append([x,'excluded'])
    for x in sorted(req-set(pack)): issues.append([x,'case' if x.casefold() in lookup else 'missing'])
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
