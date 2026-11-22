import os
from pypdf import PdfReader

for fname in sorted(os.listdir("data")):
    if fname.lower().endswith(".pdf"):
        reader = PdfReader(f"data/{fname}")
        text = "".join((p.extract_text() or "") for p in reader.pages)
        print(f"{fname[:45]:45} pages={len(reader.pages):3}  chars={len(text)}")