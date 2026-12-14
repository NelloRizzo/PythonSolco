import PyPDF2

with open("esempio.pdf", "rb") as f:
    reader = PyPDF2.PdfReader(f)
    first_page = reader.pages[0]
    text = first_page.extract_text()

print(text)

from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Times", size=24)
pdf.cell(200, 10, txt="Titolo", ln=1, align="c")
pdf.set_font("Arial", size=12)
pdf.cell(200, 20, txt="Testo", ln=1, align="l")

data = ["Pippo","Pluto","Paperino"]
with pdf.table(width=50) as t:
    for i,d in enumerate (data):
        r = t.row()
        r.cell(str(i+1))
        r.cell(d)
        
pdf.output("test.pdf")
