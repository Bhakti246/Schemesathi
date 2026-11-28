import json, sys, re, faiss, numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
records = json.load(open("chunks.json", encoding="utf-8"))
index = faiss.read_index("schemes.index")

def tok(t):
    return re.findall(r"\w+", t.lower())

bm25 = BM25Okapi([tok(r["text"]) for r in records])

def search(query, k=4, pool=20):
    q = model.encode([query]).astype("float32")
    faiss.normalize_L2(q)
    _, ids = index.search(q, pool)
    vec_rank = {int(i): r for r, i in enumerate(ids[0])}

    bm = bm25.get_scores(tok(query))
    bm_rank = {int(i): r for r, i in enumerate(np.argsort(bm)[::-1][:pool])}

    fused = {}
    for d in set(vec_rank) | set(bm_rank):
        s = 0.0
        if d in vec_rank: s += 1 / (60 + vec_rank[d])
        if d in bm_rank:  s += 1 / (60 + bm_rank[d])
        fused[d] = s

    top = sorted(fused, key=fused.get, reverse=True)[:k]
    return [(records[d], float(np.dot(index.reconstruct(d), q[0]))) for d in top]
def semantic_search(query, k=4):
    q = model.encode([query]).astype("float32")
    faiss.normalize_L2(q)
    scores, ids = index.search(q, k)
    return [(records[i], float(s)) for i, s in zip(ids[0], scores[0])]

if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or input("Question: ")
    for rec, score in search(query):
        print(f"\n[{score:.2f}] {rec['source']} page {rec['page']}")
        print(rec["text"][:500].replace("\n", " "))