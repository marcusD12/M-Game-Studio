"""Check ordered, normalized JSONL events from one gameplay session."""
import sys, json, math

def check(lines):
    last = -1
    owners, evidence, scores = {}, {}, set()
    for i, line in enumerate(lines, 1):
        try:
            e = json.loads(line)
            t = e["tick"]
            if type(t) is not int or t < 0 or t < last:
                raise ValueError("invalid or decreasing tick")
            last = t
            kind = e["event"]
            def key(name):
                s = e[name]
                if not isinstance(s, str) or not s.strip():
                    raise ValueError("invalid " + name)
                return s
            if kind == "score":
                k = key("round"), key("award")
                if k in scores:
                    yield i, "duplicate award"
                scores.add(k)
            elif kind in ("claim", "release"):
                k, a = key("task"), key("actor")
                if kind == "claim":
                    if owners.get(k, a) != a:
                        yield i, "conflicting claim"
                    else:
                        owners[k] = a
                elif owners.get(k) != a:
                    yield i, "invalid release"
                else:
                    del owners[k]
            elif kind in ("observed", "last_known"):
                k = key("actor"), key("target")
                v = e["point"]
                if not isinstance(v, list) or len(v) != 3 or not all(type(x) in (float,int) and math.isfinite(x) for x in v):
                    raise ValueError("invalid point")
                if kind == "observed":
                    evidence[k] = v
                elif k not in evidence or math.dist(v, evidence[k]) > 0.001:
                    yield i, "unsupported last-known point"
            else:
                raise ValueError("unknown event")
        except (KeyError, ValueError, TypeError, OverflowError) as err:
            yield i, str(err)
    if last < 0:
        yield 0, "no valid tick"

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as src:
        issues = list(check(src))
    for row, message in issues:
        print(row, message)
    print(len(issues), "issue(s)")
    sys.exit(bool(issues))
