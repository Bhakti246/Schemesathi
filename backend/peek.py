from pypdf import PdfReader

r = PdfReader("data/Important instruction 2026-27 (3).pdf")
text = r.pages[0].extract_text() + "\n---\n" + r.pages[1].extract_text()
open("peek.txt", "w", encoding="utf-8").write(text[:1500])
print("done")