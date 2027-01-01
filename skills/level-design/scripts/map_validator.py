"""Rectangular four-way grid with spawn S, exit E, floor . and wall #. Reports unreachable exits per spawn and floor unreachable from every spawn. Validate jumps and clearance separately in engine."""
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
    if set(d)-{'grid','require_all_cells','metadata'}:raise ValueError('unknown analyzer option')
    if type(d.get('require_all_cells',False))!=bool:raise ValueError('require_all_cells must be boolean')
    grid=rows(d['grid'])
    if any(not isinstance(line,str) or not line or len(line)!=len(grid[0]) or set(line)-set('#.SE') for line in grid): raise ValueError('bad grid')
    cells={(x,y):c for y,row in enumerate(grid) for x,c in enumerate(row) if c!='#'}
    starts=[a for a in cells if cells[a]=='S']; exits=[a for a in cells if cells[a]=='E']
    rows(starts);rows(exits)
    all_seen=set(); result=[]
    for start in starts:
        q=[start]; dist={start:0}
        for x,y in q:
            for pt in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
                if pt in cells and pt not in dist:
                    dist[pt]=dist[x,y]+1;q.append(pt)
        all_seen.update(dist)
        result.append(dict(spawn=start,exit_steps=[dist.get(e) for e in exits]))
    return dict(exits=exits,paths=result,unreachable=sorted(set(cells)-all_seen),fully_connected=len(all_seen)==len(cells) and all(None not in x['exit_steps'] for x in result),ok=(not d.get('require_all_cells') or len(all_seen)==len(cells)) and all(e in all_seen for e in exits) and all(None not in x['exit_steps'] for x in result))

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python '+sys.argv[0]+' input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as stream:
            result=analyze(json.load(stream))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as exc:
        sys.exit('Invalid input: '+str(exc))
