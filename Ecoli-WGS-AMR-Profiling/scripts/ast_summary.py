"""
Summarize antibiotic susceptibility phenotypes from BioSample XML files.
"""

import csv
import glob
import os
import xml.etree.ElementTree as ET


# Antibiotics selected for the summary
MARKERS = [
    ("AMP", "ampicillin"),
    ("CRO", "ceftriaxone"),
    ("CAZ", "ceftazidime"),
    ("FEP", "cefepime"),
    ("CIP", "ciprofloxacin"),
    ("GEN", "gentamicin"),
    ("TOB", "tobramycin"),
    ("AMK", "amikacin"),
    ("MEM", "meropenem"),
    ("IPM", "imipenem"),
    ("ETP", "ertapenem"),
    ("SXT", "trimethoprim-sulfamethoxazole"),
    ("TZP", "piperacillin-tazobactam"),
    ("PMB", "polymyxin b"),
]

# Convert full phenotype names into short labels
LETTER = {
    "resistant": "R",
    "intermediate": "I",
    "susceptible": "S",
}


rows = []
warnings = []

xml_files = sorted(glob.glob("data/biosample_xml/*.xml"))

for path in xml_files:

    try:
        root = ET.parse(path).getroot()

    except ET.ParseError:
        warnings.append(f"Invalid XML: {path}")
        continue

    for ds in root.iter("DocumentSummary"):

        accession = ds.findtext("Accession", default="")
        country = ""

        # Extract the reported geographic location
        for attribute in ds.iter("Attribute"):
            if attribute.get("harmonized_name") == "geo_loc_name":
                country = (attribute.text or "").strip()
                break

        if not accession:
            warnings.append(f"Missing accession: {path}")
            continue

        if accession != os.path.basename(path).replace(".xml", ""):
            warnings.append(f"Accession/filename mismatch: {path}")

        if country != "Pakistan":
            warnings.append(f"Unexpected country for {accession}: {country}")

        # Extract antibiotic phenotypes from the antibiogram table
        pheno = {}

        for table in ds.iter("Table"):

            if table.get("class") != "Antibiogram.1.0":
                continue

            for antibiotic_row in table.findall(".//Row"):

                cells = [
                    (cell.text or "").strip()
                    for cell in antibiotic_row.findall("Cell")
                ]

                if len(cells) < 2:
                    continue

                antibiotic = cells[0].lower()
                phenotype = cells[1].lower()

                pheno[antibiotic] = LETTER.get(phenotype, "?")

        if not pheno:
            warnings.append(f"No antibiogram data: {accession}")
            continue

        # Build one summary row for this BioSample
        output = {
            "BioSample": accession,
            "country": country,
            "n_tested": len(pheno),
            "n_R": sum(value == "R" for value in pheno.values()),
        }

        for short_name, full_name in MARKERS:
            output[short_name] = pheno.get(full_name, "-")

        rows.append(output)


# Prepare the output directory
os.makedirs("results", exist_ok=True)

# Define CSV columns
fieldnames = [
    "BioSample",
    "country",
    "n_tested",
    "n_R",
] + [short_name for short_name, full_name in MARKERS]


# Write the summary only when records were successfully parsed
if rows:

    with open("results/pk_ast_summary.csv", "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Records written: {len(rows)}")

else:
    print("No valid AST records were found.")


# Report any data-quality warnings
print(f"XML files examined: {len(xml_files)}")
print(f"Warnings: {len(warnings)}")

for warning in warnings:
    print("WARNING:", warning)
