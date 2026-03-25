from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# Create document
doc = Document()

# --- Default font ---
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# --- TITLE PAGE ---
# Title info
doc.add_paragraph("\n\n")  # spacing
title = doc.add_paragraph()
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = title.add_run("Title of the MSP Report\n")
run.bold = True
run.font.size = Pt(24)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = subtitle.add_run("Subtitle (optional)")
run.font.size = Pt(16)

doc.add_paragraph("\n\n")

# Author and Date
info = [
    ("Author:", "Your Name (ID0000)"),
    ("Date:", "March 25, 2026")
]

for label, value in info:
    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run = p.add_run(f"{label} {value}")
    run.font.size = Pt(12)
    run.bold = True if label == "Author:" else False

doc.add_paragraph("\n\n\n")

# MSP logo at bottom
p = doc.add_paragraph()
p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = p.add_run()
run.add_picture('figures/MSP-logo.jpg', width=Inches(1.2))  # ~3 cm

doc.add_page_break()

# --- ABSTRACT ---
abstract_title = doc.add_paragraph("Abstract", style='Heading 1')
abstract_title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Provide a concise summary of the topic, methods, results, and conclusions.")

doc.add_page_break()

# --- TABLE OF CONTENTS ---
toc_title = doc.add_paragraph("Table of Contents", style='Heading 1')
toc_title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
doc.add_paragraph("Insert Word's Table of Contents here: References → Table of Contents → Automatic Table 1.")

doc.add_page_break()

# --- MAIN SECTIONS ---
sections = {
    "Introduction": ["Background", "Scientific Question"],
    "Data Sample": ["Dataset Description"],
    "Results and Discussion": ["Observations", "Plots", "Interpretation"]
}

for sec, subsecs in sections.items():
    doc.add_paragraph(sec, style='Heading 1')
    for sub in subsecs:
        doc.add_paragraph(sub, style='Heading 2')
        doc.add_paragraph(f"Write content for {sub} here.\n")

# --- REFERENCES ---
doc.add_page_break()
ref_title = doc.add_paragraph("References", style='Heading 1')
doc.add_paragraph("[1] National UFO Reporting Center. UFO Sightings Dataset. Available at: https://www.kaggle.com/datasets/NUFORC/ufo-sightings")

# --- SAVE FILE ---
doc.save("MSP_Report_Template.docx")
print("Template created: MSP_Report_Template.docx")