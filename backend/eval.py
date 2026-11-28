import json
from search import search, semantic_search

items = json.load(open("eval_set.json", encoding="utf-8"))

def hit(results, kws):
    text = " ".join(r["text"].lower() for r, _ in results)
    return any(k.lower() in text for k in kws)

for name, fn in [("semantic-only", semantic_search), ("hybrid", search)]:
    ok = 0
    for it in items:
        if hit(fn(it["q"], k=4), it["kw"]):
            ok += 1
        else:
            print(f"  [{name}] MISS: {it['q']}")
    print(f"{name}: {ok}/{len(items)} = {100*ok/len(items):.0f}% hit-rate@4\n")