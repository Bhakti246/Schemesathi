import os, time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from search import search

load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=60000),   # 60 second
)

# list_models.py thi je nam male e ahi lakho
MODELS = ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash"]
MIN_SCORE = 0.25


def generate(prompt, retries=2):
    last_error = None
    for model in MODELS:
        for attempt in range(retries):
            try:
                print(f"Trying {model} (attempt {attempt + 1})...", flush=True)
                return client.models.generate_content(model=model, contents=prompt).text
            except Exception as e:
                last_error = e
                msg = str(e)
                print("  failed:", msg[:120], flush=True)
                if "404" in msg:
                    break                      # aa model nathi, biju try karo
                if any(k in msg.lower() for k in ("503", "504", "429", "500", "deadline", "unavailable", "timed out", "timeout")):
                    time.sleep(2 ** attempt * 2)
                    continue
                raise
    raise last_error


def answer(question):
    hits = search(question, k=4)
    if not hits or max(s for _, s in hits) < MIN_SCORE:
        return {
            "answer": "I could not find this in my documents. Please check the official MYSY portal (mysy.gujarat.gov.in).",
            "sources": [],
        }

    context = "\n\n".join(
        f"[{i+1}] ({r['source']}, page {r['page']})\n{r['text']}"
        for i, (r, s) in enumerate(hits)
    )
    prompt = f"""You are SchemeSathi, an assistant for Gujarat scholarship schemes.
Answer ONLY from the context below. Reply in the same language as the question
(English, Hindi or Gujarati). Cite sources like [1], [2].
If the context does not contain the answer, say you don't know and suggest checking
the official portal. Do not guess. Dates and amounts may change, so remind the user to verify.

Context:
{context}

Question: {question}"""

    text = generate(prompt)
    sources = [
        {"n": i + 1, "source": r["source"], "page": r["page"]}
        for i, (r, s) in enumerate(hits)
    ]
    return {"answer": text, "sources": sources}


if __name__ == "__main__":
    q = input("Question: ")
    out = answer(q)
    print("\n" + out["answer"])
    for s in out["sources"]:
        print(f"  [{s['n']}] {s['source']} page {s['page']}")