# SchemeSathi

A multilingual (English / Hindi / Gujarati) assistant that answers questions about
Gujarat scholarship schemes (MYSY, CMSS and others), with source citations.

## How it works
Question -> hybrid search (multilingual embeddings + BM25) -> top 4 chunks
-> Gemini -> answer with citations [1], [2]...
If retrieval is weak, it replies "I could not find this" instead of guessing.

## Evaluation
24-question test set (English, Roman Gujarati, Hindi). Metric: hit-rate@4
(does a top-4 chunk contain the expected fact).

| Search | Hit-rate@4 |
|---|---|
| Embeddings only | 75% (18/24) |
| Hybrid (embeddings + BM25) | 92% (22/24) |

This measures retrieval only, not answer correctness.

## Limitations
- PDFs with unreadable Gujarati fonts were skipped, so the knowledge base is mostly English.
- Some sources are third-party blogs; amounts and dates may be outdated.
- Small test set (24 questions).

## Run
1. Put source PDFs in `data/`, then run `python backend/ingest.py` and `python backend/index.py`
2. Add `GEMINI_API_KEY` to a `.env` file
3. `python -m uvicorn main:app --app-dir backend --port 8000`, open http://127.0.0.1:8000

## Sources
mysy.gujarat.gov.in, scholarships.gujarat.gov.in, digitalgujarat.gov.in