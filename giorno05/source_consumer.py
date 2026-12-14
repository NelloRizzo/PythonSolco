import csv

from pathlib import Path

folder = Path("./clienti")

db = []
count = 0
for file in folder.iterdir():
    if file.is_file():
        count += 1
        with file.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            db.extend([row for row in reader])

print(f"Letti {len(db)} records da {count} files")

from fpdf import FPDF, XPos, YPos

pdf = FPDF(unit="mm", format="A4")

pdf.add_page()
pdf.set_font("Times", size=24)
pdf.set_text_color((255,0,0))

pdf.cell(210, 10, text="Elenco Clienti", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

sum = 0
pdf.set_text_color(0)
pdf.set_font("Helvetica", size=12)
with pdf.table() as t:
    row = t.row()
    row.cell("Nome", align="c")
    row.cell("Fatturato", align="c")
    for cli in db[:10]:
        row = t.row()
        row.cell(cli["nome"])
        row.cell(cli["fatturato"], align="r")
        sum += float(cli["fatturato"])
    row = t.row()
    pdf.set_font("Helvetica", size=14)
    row.cell("Totale", align="r")
    row.cell(f"{sum:.2f}", align="r")

pdf.output("elenco_clienti.pdf")
