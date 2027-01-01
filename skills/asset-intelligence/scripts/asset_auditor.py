"""Supply exported logical asset paths and a separate inventory. Check missing paths, blank licensing records and size budget. Does not verify rights or inspect binary meshes."""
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
    if set(d)-{'assets','available','max_bytes','total_budget_bytes','metadata'}:raise ValueError('unknown analyzer option')
    inv=set(label(x) for x in rows(d['available'],True)); limit=integer(d['max_bytes'],0); seen=set(); issues=[]
    total=0
    for a in rows(d['assets']):
        k=label(a['path'])
        if k in seen: issues.append([k,'duplicate'])
        seen.add(k)
        if k not in inv: issues.append([k,'missing'])
        if not isinstance(a.get('license'),str) or not a['license'].strip(): issues.append([k,'rights unclear'])
        size=integer(a['bytes'],0)
        total+=size
        if size>limit: issues.append([k,'over budget'])
    if 'total_budget_bytes' in d and total>integer(d['total_budget_bytes'],0):
        issues.append(['inventory','over total budget'])
    return dict(ok=not issues,issues=issues,total_bytes=total)

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python '+sys.argv[0]+' input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as stream:
            result=analyze(json.load(stream))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as exc:
        sys.exit('Invalid input: '+str(exc))
