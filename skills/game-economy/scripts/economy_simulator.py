"""Simulate independent reward rolls each turn, then pay the fixed cost down to a zero floor. Count first hits after payment. Compare reward schedules on identical seeds."""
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
    import random
    rng=random.Random(integer(d['seed'],0))
    runs,steps=integer(d['runs']),integer(d['steps'])
    if runs*steps>10000000: raise ValueError('reduce simulation size')
    p=num(d['chance'])
    if p>1: raise ValueError('probability exceeds one')
    reward,cost,goal=[num(d[k]) for k in ('reward','cost','goal')]
    hits=[]; end=[]
    for _ in range(runs):
        money=0; reached=False
        for t in range(1,steps+1):
            money=max(0,money+(reward if rng.random()<p else 0)-cost)
            if not reached and money>=goal:
                hits.append(t); reached=True
        end.append(money)
    return dict(runs=runs,reached=len(hits),median_turn=median(hits) if hits else None,median_end=median(end))

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python '+sys.argv[0]+' input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as stream:
            result=analyze(json.load(stream))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as exc:
        sys.exit('Invalid input: '+str(exc))
