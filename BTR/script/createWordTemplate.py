from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc = Document()

# --- Default font ---
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# --- TITLE PAGE ---
p = doc.add_paragraph()
p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = p.add_run()
run.add_picture('figures/UM-logo.jpg', width=Inches(4.7))  # 12 cm

doc.add_paragraph("\n\n")  # spacing

title = doc.add_paragraph()
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = title.add_run("Title of the Bachelor Thesis\n")
run.bold = True
run.font.size = Pt(24)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = subtitle.add_run("Subtitle (optional)")
run.font.size = Pt(16)

doc.add_paragraph("\n\n")

info = [
    ("Author:", "Your Name (Student ID)"),
    ("Supervisor:", "Dr. Supervisor Name"),
    ("Programme:", "Bachelor Programme Name\nMaastricht University"),
    ("Date:", "March 25, 2026")
]

for label, value in info:
    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run = p.add_run(f"{label} {value}")
    run.font.size = Pt(12)
    run.bold = True if label in ["Author:", "Supervisor:"] else False

doc.add_paragraph("\n\n\n")

p = doc.add_paragraph()
p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = p.add_run()
run.add_picture('figures/MSP-logo.jpg', width=Inches(1.2))  # 3 cm

doc.add_page_break()

# --- ABSTRACT ---
abstract_title = doc.add_paragraph("Abstract", style='Heading 1')
abstract_title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Provide a concise summary of the research question, methods, results, and conclusions.")

doc.add_page_break()

# --- TABLE OF CONTENTS ---
toc_title = doc.add_paragraph("Table of Contents", style='Heading 1')
toc_title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Insert Word's Table of Contents here: References → Table of Contents → Automatic Table 1.")

doc.add_page_break()

# --- MAIN SECTIONS ---
sections = {
    "Introduction": ["Background", "Research Question"],
    "Data Sample": ["Dataset Description", "Data Preprocessing"],
    "Methodology": ["Analysis Methods", "Experimental Setup"],
    "Results": ["Figures", "Tables"],
    "Discussion": ["Interpretation", "Limitations"],
    "Conclusion": ["Summary", "Future Work"]
}

for sec, subsecs in sections.items():
    sec_par = doc.add_paragraph(sec, style='Heading 1')
    for sub in subsecs:
        sub_par = doc.add_paragraph(sub, style='Heading 2')
        doc.add_paragraph(f"Write content for {sub} here.\n")

# --- REFERENCES ---
doc.add_page_break()
ref_title = doc.add_paragraph("References", style='Heading 1')
doc.add_paragraph("[1] National UFO Reporting Center. UFO Sightings Dataset. Available at: https://www.kaggle.com/datasets/NUFORC/ufo-sightings")

# --- PAGE NUMBERS ---
section = doc.sections[0]
footer = section.footer
p = footer.paragraphs[0]
p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = p.add_run("Page ")
fldChar1 = OxmlElement('w:fldChar')
fldChar1.set(qn('w:fldCharType'), 'begin')
run._r.append(fldChar1)
instrText = OxmlElement('w:instrText')
instrText.text = "PAGE"
run._r.append(instrText)
fldChar2 = OxmlElement('w:fldChar')
fldChar2.set(qn('w:fldCharType'), 'end')
run._r.append(fldChar2)

# --- SAVE FILE ---
doc.save("Bachelor_Thesis_Template_Full.docx")
print("Template created: Bachelor_Thesis_Template_Full.docx")