import json, faiss, numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
records = json.load(open("chunks.json", encoding="utf-8"))

vectors = model.encode([r["text"] for r in records], show_progress_bar=True)
vectors = np.array(vectors).astype("float32")
faiss.normalize_L2(vectors)

index = faiss.IndexFlatIP(vectors.shape[1])
index.add(vectors)
faiss.write_index(index, "schemes.index")

def search(query, k=3):
    q = model.encode([query]).astype("float32")
    faiss.normalize_L2(q)
    scores, ids = index.search(q, k)
    return [(records[i], float(s)) for i, s in zip(ids[0], scores[0])]

if __name__ == "__main__":
    tests = [
        "What is the income limit for MYSY?",
        "MYSY mate income limit ketli chhe?",
        "Which documents are required to apply?",
    ]
    for t in tests:
        print("\n=== QUESTION:", t)
        for rec, score in search(t):
            print(round(score, 2), rec["source"], "page", rec["page"])
            print("   ", rec["text"][:200].replace("\n", " "))