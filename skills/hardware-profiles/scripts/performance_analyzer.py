"""Use contiguous positive frame intervals in milliseconds. Nearest-rank percentiles. Separate warmup and active gameplay. Frame intervals alone cannot identify GPU bottlenecks."""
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
    fps=num(d['target_fps'])
    seq=[num(x) for x in rows(d['frame_ms'])]
    v=sorted(seq)
    if min(fps,v[0])<=0: raise ValueError('nonpositive timing')
    n=len(v)
    episodes=[]
    budget=1000/fps
    elapsed=0
    for i,x in enumerate(seq):
        if x>budget:
            if not i or seq[i-1]<=budget:
                episodes.append(dict(first_frame=i,start_ms=elapsed,duration_ms=0,frames=0,excess_ms=0))
            ep=episodes[-1]
            ep["frames"]+=1
            ep["duration_ms"]+=x
            ep["excess_ms"]+=x-budget
        elapsed+=x
    return dict(episodes=episodes,episode_count=len(episodes),excess_ms=sum(e['excess_ms'] for e in episodes),p999_ms=v[math.ceil(.999*n)-1],count=n,mean_fps=1000*n/math.fsum(v),p95_ms=v[math.ceil(.95*n)-1],p99_ms=v[math.ceil(.99*n)-1],over_budget=sum(x>1000/fps for x in v),worst_ms=v[-1])

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python '+sys.argv[0]+' input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as stream:
            result=analyze(json.load(stream))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as exc:
        sys.exit('Invalid input: '+str(exc))
