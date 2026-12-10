
#!/usr/bin/env python3
"""Check MIC values and AMRFinderPlus hit quality for selected discordant results."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd


PAIRS = [
    ("Ec-1067-PK", "SAMN51434472",
     ["ceftazidime", "cefepime", "ceftriaxone",
      "piperacillin-tazobactam"]),
    ("Ec-1048-PK", "SAMN51434459",
     ["piperacillin-tazobactam",
      "trimethoprim-sulfamethoxazole", "ciprofloxacin"]),
    ("Ec-1065-PK", "SAMN51434470",
     ["trimethoprim-sulfamethoxazole"]),
    ("Ec-1008-PK", "SAMN51434424",
     ["ceftazidime", "piperacillin-tazobactam"]),
    ("Ec-1010-PK", "SAMN51434426", ["meropenem"]),
    ("Ec-1013-PK", "SAMN51434428", ["meropenem"]),
]

XML_DIR = Path("data/biosample_xml")
HITS_FILE = Path("results/amrfinder_all_hits.csv")


def main():
    print("===== MIC VALUES FROM BIOSAMPLE ANTIBIOGRAMS =====")
    print("%-12s %-34s %-13s %s" %
          ("Isolate", "Antibiotic", "Phenotype", "MIC / Standard"))

    for sample, biosample, drugs in PAIRS:
        xml_file = XML_DIR / (biosample + ".xml")

        if not xml_file.exists():
            sys.exit("Missing XML file: " + str(xml_file))

        root = ET.parse(xml_file).getroot()

        for row in root.iter("Row"):
            cells = [(c.text or "").strip()
                     for c in row.findall("Cell")]

            if len(cells) >= 4 and cells[0].lower() in drugs:
                print("%-12s %-34s %-13s %s %s" %
                      (sample, cells[0], cells[1],
                       cells[2], cells[3]))

    print("\n===== AMRFINDERPLUS HIT QUALITY =====")

    if not HITS_FILE.exists():
        sys.exit("Missing consolidated file: " + str(HITS_FILE))

    hits = pd.read_csv(HITS_FILE)

    required = ["sample", "symbol"]
    for column in required:
        if column not in hits.columns:
            sys.exit("Missing column: " + column)

    low = {c.lower(): c for c in hits.columns}

    def find_column(*names):
        for name in names:
            if name.lower() in low:
                return low[name.lower()]
        sys.exit("Missing expected column: " + str(names))

    identity_col = find_column(
        "% Identity to reference",
        "% Identity to reference sequence"
    )
    coverage_col = find_column(
        "% Coverage of reference",
        "% Coverage of reference sequence"
    )
    method_col = find_column("Method")
    contig_col = find_column("Contig id")

    checks = [
        ("Ec-1065-PK", "dfrA7"),
        ("Ec-1067-PK", "blaCTX-M-15"),
        ("Ec-1048-PK", "sul2"),
        ("Ec-1048-PK", "blaCTX-M-15"),
        ("Ec-1010-PK", "blaNDM-5"),
        ("Ec-1013-PK", "blaNDM-5"),
    ]

    for sample, symbol in checks:
        selected = hits[
            (hits["sample"] == sample) &
            (hits["symbol"] == symbol)
        ]

        if selected.empty:
            print("%-12s %-15s NOT FOUND" % (sample, symbol))
            continue

        for _, hit in selected.iterrows():
            print(
                "%-12s %-15s method=%-10s identity=%s "
                "coverage=%s contig=%s" %
                (
                    sample,
                    symbol,
                    hit[method_col],
                    hit[identity_col],
                    hit[coverage_col],
                    hit[contig_col]
                )
            )


if __name__ == "__main__":
    main()
