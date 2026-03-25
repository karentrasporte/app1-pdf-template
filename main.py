from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.set_auto_page_break(auto=False, margin=0)

df = pd.read_csv("topics.csv")

for index, row in df.iterrows():
    pdf.add_page()
    pdf.set_font("Times", size=24, style='B')
    pdf.set_text_color(100,100,100)
    pdf.cell(w=0, h=10, txt=row["Topic"], ln=1, align="L")
    pdf.line(10,21,200,21)

    # Set footer
    pdf.set_font("Times", size=12, style='I')
    pdf.set_text_color(180,180,180)
    pdf.cell(w=0, h=10, txt=row["Topic"], ln=1, align="R")

    for i in range(20, 290, 10):
        print(i)
        pdf.line(10, i, 200, i)

    for i in range(row["Pages"]-1):
        pdf.add_page()
        # Set footer
        pdf.set_font("Times", size=12, style='I')
        pdf.set_text_color(180,180,180)
        pdf.cell(w=0, h=10, txt=row["Topic"], ln=1, align="R")

        for x in range(20, 290, 10):
            print(i)
            pdf.line(10, x, 200, x)


pdf.output("output.pdf")