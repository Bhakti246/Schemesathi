import json

records = json.load(open("chunks.json", encoding="utf-8"))
items = json.load(open("eval_set.json", encoding="utf-8"))

bad = 0
for it in items:
    found = [r for r in records if any(k.lower() in r["text"].lower() for k in it["kw"])]
    if not found:
        bad += 1
    print(("OK        " if found else "NO CHUNK  ") + f"({len(found)}) " + it["q"])

print(f"\n{len(items) - bad}/{len(items)} questions have at least one matching chunk")