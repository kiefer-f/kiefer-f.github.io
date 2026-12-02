"""Make the web copy of the CV: removes the phone number from the contact line.

    python tools/web_cv.py resume/Kiefer_Fallin_CV.pdf assets/cv/Kiefer-Fallin-CV.pdf

The contact line is truly redacted (its text is deleted from the PDF, not covered),
then re-set without the phone number, centered, in Times at the original size.
Document metadata is reset. Needs PyMuPDF (pip install pymupdf).
"""
import re
import sys

import pymupdf

PHONE = re.compile(r"\+?\d[\d .()-]{7,}\d")

src, dst = sys.argv[1], sys.argv[2]
doc = pymupdf.open(src)
page = doc[0]

# Find the line that holds the phone number
target = None
for block in page.get_text("dict")["blocks"]:
    for line in block.get("lines", []):
        text = "".join(s["text"] for s in line["spans"])
        if PHONE.search(text):
            target = (line, text)
            break
    if target:
        break
if not target:
    sys.exit("No phone number found on page 1; nothing changed.")

line, text = target
span = line["spans"][0]
size, origin_y = span["size"], span["origin"][1]
parts = [p.strip() for p in text.split("|")]
new_text = "  |  ".join(p for p in parts if not PHONE.search(p))

rect = pymupdf.Rect(line["bbox"])
page.add_redact_annot(rect + (-1, -1, 1, 1), fill=(1, 1, 1))
page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)

font = pymupdf.Font("tiro")  # Times-Roman (base 14)
width = font.text_length(new_text, fontsize=size)
x = (page.rect.width - width) / 2
page.insert_text((x, origin_y), new_text, fontname="tiro", fontsize=size, color=(0, 0, 0))

doc.set_metadata({"title": "Kiefer Fallin – CV", "author": "Kiefer Fallin"})
doc.del_xml_metadata()
doc.save(dst, garbage=4, deflate=True, clean=True)

# Verify: no phone-like strings left anywhere
check = pymupdf.open(dst)
left = [m.group() for p in check for m in PHONE.finditer(p.get_text())]
print("contact line now:", new_text)
print("phone-like strings left:", left or "none")
