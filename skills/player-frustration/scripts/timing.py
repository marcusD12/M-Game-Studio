import csv, json, math, statistics, sys
from collections import defaultdict

def summarize(stream):
    groups = defaultdict(list)
    rows = csv.DictReader(stream)
    if rows.fieldnames != ['metric','cohort','start_ms','end_ms']:
        raise ValueError('Expected metric,cohort,start_ms,end_ms')
    for row in rows:
        metric, cohort = (row[k] or '' for k in ('metric','cohort'))
        if None in row or not metric.strip() or not cohort.strip():
            raise ValueError('Invalid labels or field count')
        a, b = (float(row[k] or 'nan') for k in ('start_ms','end_ms'))
        if not (0 <= a <= b < math.inf):
            raise ValueError('Invalid interval')
        groups[metric.strip(), cohort.strip()].append(b-a)
    if not groups:
        raise ValueError('No intervals')
    result = []
    for (metric, cohort), durations in sorted(groups.items()):
        durations.sort()
        n = len(durations)
        result.append(dict(metric=metric, cohort=cohort, count=n,
            median_ms=statistics.median(durations), p95_ms=durations[math.ceil(.95*n)-1],
            max_ms=durations[-1]))
    return result

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as stream:
        print(json.dumps(summarize(stream), indent=2, allow_nan=False))
