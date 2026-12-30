"""Ordered stage cohorts. Flag increases in failure fraction over the previous stage when both samples meet the minimum. Keep quits and retries separately tagged. This is a descriptive screen."""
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
    n=integer(d['min_attempts']);jump=num(d['jump']);prev=None;out=[]
    if jump>1: raise ValueError('bad threshold')
    for row in rows(d['stages']):
        a=integer(row['attempts']);f=integer(row['failures'],0)
        if f>a: raise ValueError('impossible failures')
        from fractions import Fraction
        v=Fraction(f,a)
        out.append(dict(stage=label(row['id']),rate=float(v),low_sample=a<n,spike=a>=n and prev is not None and v>prev and v-prev>=Fraction(str(jump))))
        prev=v if a>=n else None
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
