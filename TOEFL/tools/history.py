"""查某个词以前有没有标过：python3 TOEFL/tools/history.py reinvestment skillful ...
输出：套 段号（YYYYMMDD），生词后无标记，熟词僻义后加 P；日期估算的加“约”。"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ucwr import nlp

LOG = os.path.join(os.path.dirname(__file__), "..", "data", "reading-log.json")


def norm(x):
    return re.sub(r"\(.*", "", x).strip().lower()


def lookup(words, exclude=None):
    log = json.load(open(LOG))
    out = {}
    for w in words:
        lem = nlp(w)[0].lemma_.lower() if " " not in w else w.lower()
        keys = {w.lower(), lem}
        hits = []
        for r in log:
            if exclude and (r["set"], r["passage"]) == exclude:
                continue
            for lst, tag in ((r.get("unknown_lemmas") or [], ""), (r.get("poly_lemmas") or [], "P")):
                if any(norm(x) in keys for x in lst):
                    d = (r.get("date") or "").replace("-", "")
                    if not d:
                        d = "日期不详"
                    elif r.get("date_estimated"):
                        d = "约" + d
                    hits.append(f'{r["set"]} {r["passage"]}（{d}）{tag}')
                    break
        out[w] = hits
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    skip = None
    if args and args[0].startswith("--skip="):  # 例：--skip=2021:12-1 不算当前这一段
        a, b = args.pop(0)[7:].split(":")
        skip = (a, b)
    for w, h in lookup(args, skip).items():
        print(w, "→", "、".join(h) if h else "没标过")
