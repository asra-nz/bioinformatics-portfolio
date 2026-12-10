import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle,
    Paragraph, Spacer
)
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from pathlib import Path

# Input and output
input_file = "results/tables/Table1_Isolate_Characteristics.tsv"
output_file = "results/tables/Table1_Isolate_Characteristics.pdf"

# Read TSV
df = pd.read_csv(input_file, sep="\t")

# Create PDF document
doc = SimpleDocTemplate(
    output_file,
    pagesize=landscape(A3),
    rightMargin=12 * mm,
    leftMargin=12 * mm,
    topMargin=15 * mm,
    bottomMargin=15 * mm
)

# Styles
styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "TableTitle",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=15,
    alignment=TA_CENTER,
    spaceAfter=8
)

note_style = ParagraphStyle(
    "Note",
    parent=styles["Normal"],
    fontSize=8,
    leading=10
)

# Convert table values into strings
headers = list(df.columns)
rows = df.fillna("").astype(str).values.tolist()

# Wrap long column headings
header_cells = [
    Paragraph(
        str(header).replace("_", " "),
        ParagraphStyle(
            "Header",
            fontName="Helvetica-Bold",
            fontSize=6.5,
            leading=7.5,
            textColor=colors.white
        )
    )
    for header in headers
]

table_data = [header_cells] + rows

# Create table
table = Table(
    table_data,
    repeatRows=1,
    hAlign="CENTER"
)

table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#24476B")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
    ("FONTSIZE", (0, 1), (-1, -1), 6.5),
    ("LEADING", (0, 1), (-1, -1), 8),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("GRID", (0, 0), (-1, -1), 0.35, colors.grey),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1),
     [colors.white, colors.HexColor("#EAF0F6")]),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))

# Build document
story = [
    Paragraph(
        "Table 1. Characteristics of Six E. coli Isolates",
        title_style
    ),
    Paragraph(
        "Achtman MLST, assembly quality, sequencing metadata, "
        "and antibiotic susceptibility profiles.",
        note_style
    ),
    Spacer(1, 5 * mm),
    table,
    Spacer(1, 4 * mm),
    Paragraph(
        "Note: n_R_all_tests represents resistant results across all "
        "reported AST tests. R_14_panel, I_14_panel, S_14_panel and "
        "Unreported_14_panel summarize the 14 antibiotics displayed. "
        "N50 and assembly length are reported in base pairs and megabases, "
        "respectively. MLST uses the Achtman scheme.",
        note_style
    )
]

doc.build(story)

print("PDF successfully created:", output_file)
print("Rows:", len(df))
print("Columns:", len(df.columns))
