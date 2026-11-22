import fitz  # PyMuPDF

doc = fitz.open("data/Important instruction 2026-27 (3).pdf")
text = doc[0].get_text() + "\n---\n" + doc[1].get_text()
open("peek2.txt", "w", encoding="utf-8").write(text[:1500])
print("done")