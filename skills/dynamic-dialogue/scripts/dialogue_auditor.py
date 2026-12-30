"""Use chronological lines. Flag exact repeats per speaker after case and whitespace normalization within the preceding window of lines. Review intentional refrains manually."""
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
    window=integer(d['window']); last={}; hits=[]
    for i,row in enumerate(rows(d['lines']),1):
        import unicodedata
        if d.get('ignore_punctuation',False):
            row=dict(row,text=''.join(c for c in label(row['text']) if not unicodedata.category(c).startswith('P')))
        key=(label(row['speaker']),' '.join(label(row['text']).casefold().split()))
        if key in last and i-last[key]<=window:hits.append([key[0],last[key],i])
        last[key]=i
    return dict(repeats=hits)

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python '+sys.argv[0]+' input.json')
    try:
        with open(sys.argv[1],encoding='utf-8-sig') as stream:
            result=analyze(json.load(stream))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as exc:
        sys.exit('Invalid input: '+str(exc))
