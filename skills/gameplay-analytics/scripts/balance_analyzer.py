"""Use one row per match with unique seat or faction labels. Null winner means draw. Rates use all appearances. Compare like formats and rotate players to control for skill."""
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
    out={}
    for m in rows(d['matches']):
        s=[label(x) for x in rows(m['seats'])]; w=m['winner']
        if len(set(s))!=len(s) or len(s)<2 or (w is not None and w not in s): raise ValueError('bad result')
        for a in s:
            v=out.setdefault(a,dict(games=0,wins=0,draws=0))
            v['games']+=1;v['wins']+=int(a==w);v['draws']+=int(w is None)
    for v in out.values(): v['win_rate']=v['wins']/v['games']
    return out

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python '+sys.argv[0]+' input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as stream:
            result=analyze(json.load(stream))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as exc:
        sys.exit('Invalid input: '+str(exc))
