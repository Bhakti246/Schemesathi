import os, json, re, pymupdf

def chunk_text(text, size=800, overlap=150):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

def is_clean_english(text):
    latin = len(re.findall(r"[A-Za-z]", text))
    guj = len(re.findall(r"[\u0A80-\u0AFF]", text))
    if latin + guj == 0:
        return False
    return guj / (latin + guj) < 0.2   # Gujarati ghanu hoy to skip

records = []

def add_chunks(fname, page_no, text):
    kept = 0
    for c in chunk_text(text):
        if len(c.strip()) > 80 and is_clean_english(c):
            records.append({"source": fname, "page": page_no, "text": c})
            kept += 1
    return kept

for fname in sorted(os.listdir("data")):
    path = f"data/{fname}"
    kept = 0
    if fname.lower().endswith(".pdf"):
        doc = pymupdf.open(path)
        for page_no, page in enumerate(doc, 1):
            kept += add_chunks(fname, page_no, page.get_text())
    elif fname.lower().endswith(".txt"):
        kept += add_chunks(fname, 1, open(path, encoding="utf-8").read())
    else:
        continue
    print(f"{fname[:50]:50} chunks kept = {kept}")

json.dump(records, open("chunks.json", "w", encoding="utf-8"), ensure_ascii=False)
print("TOTAL chunks:", len(records))