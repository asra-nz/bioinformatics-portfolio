
#!/usr/bin/env python3
"""
Build Table 2: Important AMR genes and mutations.

Input:
    results/amr_findings_classified.tsv

Outputs:
    results/tables/Table2_Important_AMR_Elements.csv
    results/tables/Table2_Important_AMR_Elements.tsv
"""

from pathlib import Path
import sys
import pandas as pd


INPUT = Path("results/amr_findings_classified.tsv")
OUTPUT_DIR = Path("results/tables")

CATEGORY_INFO = {
    # Beta-lactam resistance
    "blaCTX-M-15": (
        "Beta-lactamase",
        "Extended-spectrum beta-lactam hydrolysis",
        "Beta-lactams; especially extended-spectrum cephalosporins"
    ),
    "blaTEM-1": (
        "Beta-lactamase",
        "Beta-lactam hydrolysis",
        "Beta-lactams; spectrum depends on the enzyme"
    ),
    "blaOXA-1": (
        "Beta-lactamase",
        "Beta-lactam hydrolysis",
        "Beta-lactams"
    ),
    "blaNDM-5": (
        "Carbapenemase",
        "Metallo-beta-lactamase-mediated beta-lactam hydrolysis",
        "Beta-lactams, including carbapenems"
    ),

    # Quinolone resistance
    "qnrS1": (
        "Target protection protein",
        "Protection of DNA gyrase and topoisomerase IV",
        "Fluoroquinolones"
    ),
    "aac(6')-Ib-cr5": (
        "Drug-modifying enzyme",
        "Acetylation of certain aminoglycosides and fluoroquinolones",
        "Selected aminoglycosides and fluoroquinolones"
    ),

    # Aminoglycoside resistance
    "rmtB1": (
        "16S rRNA methyltransferase",
        "Modification of the aminoglycoside target site",
        "Aminoglycosides"
    ),
    "aadA2": (
        "Aminoglycoside-modifying enzyme",
        "Adenylylation of susceptible aminoglycosides",
        "Especially streptomycin and spectinomycin"
    ),
    "aadA5": (
        "Aminoglycoside-modifying enzyme",
        "Adenylylation of susceptible aminoglycosides",
        "Especially streptomycin and spectinomycin"
    ),
    "aph(3'')-Ib": (
        "Aminoglycoside-modifying enzyme",
        "Phosphorylation of susceptible aminoglycosides",
        "Especially streptomycin"
    ),
    "aph(6)-Id": (
        "Aminoglycoside-modifying enzyme",
        "Phosphorylation of susceptible aminoglycosides",
        "Especially streptomycin"
    ),

    # Trimethoprim and sulfonamide resistance
    "dfrA7": (
        "Target replacement",
        "Altered dihydrofolate reductase",
        "Trimethoprim"
    ),
    "dfrA12": (
        "Target replacement",
        "Altered dihydrofolate reductase",
        "Trimethoprim"
    ),
    "dfrA17": (
        "Target replacement",
        "Altered dihydrofolate reductase",
        "Trimethoprim"
    ),
    "sul1": (
        "Target replacement",
        "Altered dihydropteroate synthase",
        "Sulfonamides"
    ),
    "sul2": (
        "Target replacement",
        "Altered dihydropteroate synthase",
        "Sulfonamides"
    ),

    # Tetracycline resistance
    "tet(A)": (
        "Efflux pump",
        "Active tetracycline efflux",
        "Tetracyclines"
    ),
    "tet(B)": (
        "Efflux pump",
        "Active tetracycline efflux",
        "Tetracyclines"
    ),

    # Phenicol resistance
    "catA1": (
        "Drug-modifying enzyme",
        "Chloramphenicol acetylation",
        "Phenicol antibiotics"
    ),
    "catB3": (
        "Drug-modifying enzyme",
        "Potential chloramphenicol acetylation; partial match requires caution",
        "Phenicol antibiotics"
    ),

    # Other antimicrobial classes
    "mph(A)": (
        "Drug-modifying enzyme",
        "Macrolide phosphorylation",
        "Macrolides"
    ),
    "mrx(A)": (
        "Resistance-associated protein",
        "Associated with macrolide resistance",
        "Macrolides"
    ),
    "erm(B)": (
        "Ribosomal target modification",
        "23S rRNA methylation",
        "Macrolides, lincosamides and streptogramin B"
    ),
    "ble": (
        "Drug-associated resistance protein",
        "Bleomycin resistance-associated mechanism",
        "Bleomycin"
    ),

    # Chromosomal resistance-associated mutations
    "gyrA_S83L": (
        "Target modification",
        "DNA gyrase substitution",
        "Fluoroquinolones"
    ),
    "gyrA_D87N": (
        "Target modification",
        "DNA gyrase substitution",
        "Fluoroquinolones"
    ),
    "parC_S80I": (
        "Target modification",
        "Topoisomerase IV substitution",
        "Fluoroquinolones"
    ),
    "parC_S57T": (
        "Target modification",
        "Topoisomerase IV substitution",
        "Fluoroquinolones; functional significance requires context"
    ),
    "parE_S458A": (
        "Target modification",
        "Topoisomerase IV substitution",
        "Fluoroquinolones"
    ),
    "acrR_V29YfsTer44": (
        "Potential regulatory disruption",
        "Frameshift in an AcrAB-TolC efflux regulator; possible altered regulation",
        "Potentially multiple antimicrobial classes; effect not established"
    ),
    "ftsI_N337NYRIN": (
        "Penicillin-binding protein mutation",
        "PBP3-associated sequence change",
        "Beta-lactams; functional effect not established"
    ),
    "mrdA_K572N": (
        "Penicillin-binding protein mutation",
        "PBP2-associated amino-acid substitution",
        "Beta-lactams; functional effect not established"
    ),
    "ompF_Q88Ter": (
        "Porin mutation",
        "Premature stop in OmpF; possible reduced outer-membrane permeability",
        "Potentially multiple beta-lactams; effect not established"
    ),
    "cirA_S90YfsTer15": (
        "Transporter mutation",
        "Frameshift in an iron-uptake receptor",
        "Potential permeability or uptake-related effects; uncertain"
    ),
    "cyaA_S352T": (
        "Regulatory/metabolic mutation",
        "Amino-acid substitution in adenylate cyclase",
        "Resistance relevance requires further validation"
    ),
}


def main():

    if not INPUT.exists():
        sys.exit("Input file not found: " + str(INPUT))

    df = pd.read_csv(INPUT, sep="\t")

    required = [
        "Isolate",
        "Element symbol",
        "Biological_Category",
        "Match_Status"
    ]

    for col in required:
        if col not in df.columns:
            sys.exit("Required column missing: " + col)

    # Retain antibiotic-resistance-associated findings only.
    allowed_categories = [
        "AMR-associated finding",
        "Resistance-associated point mutation",
        "Potentially disruptive resistance-associated mutation"
    ]

    amr = df[
        df["Biological_Category"].isin(allowed_categories)
    ].copy()

    records = []

    for symbol, group in amr.groupby("Element symbol", sort=True):

        symbol = str(symbol)

        if symbol not in CATEGORY_INFO:
            sys.exit(
                "No biological annotation defined for: " + symbol
            )

        category, mechanism, antibiotic_class = CATEGORY_INFO[symbol]

        isolates = sorted(group["Isolate"].dropna().unique())

        statuses = sorted(
            group["Match_Status"].dropna().astype(str).unique()
        )

        records.append({
            "Gene_or_Mutation": symbol,
            "Biological_Category": (
                group["Biological_Category"].iloc[0]
            ),
            "Functional_Category": category,
            "Proposed_Mechanism": mechanism,
            "Relevant_Antibiotic_Class": antibiotic_class,
            "Isolates_Detected": "; ".join(isolates),
            "Number_of_Isolates": len(isolates),
            "AMRFinderPlus_Match_Status": "; ".join(statuses)
        })

    table = pd.DataFrame(records)

    # Validation
    expected = amr["Element symbol"].nunique()

    if len(table) != expected:
        sys.exit("Validation failed: unexpected number of findings.")

    if table["Gene_or_Mutation"].duplicated().any():
        sys.exit("Validation failed: duplicate gene/mutation entries.")

    if "catB3" in table["Gene_or_Mutation"].values:
        catb3 = table.loc[
            table["Gene_or_Mutation"] == "catB3",
            "AMRFinderPlus_Match_Status"
        ].iloc[0]

        print("catB3 match status:", catb3)
        print("Interpret catB3 cautiously as a partial match.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    csv_file = OUTPUT_DIR / "Table2_Important_AMR_Elements.csv"
    tsv_file = OUTPUT_DIR / "Table2_Important_AMR_Elements.tsv"

    table.to_csv(csv_file, index=False)
    table.to_csv(tsv_file, sep="\t", index=False)

    print("\n===== TABLE 2 VALIDATION =====")
    print("Input findings:", len(df))
    print("Excluded biocide-associated findings:",
          len(df) - len(amr))
    print("AMR-associated unique genes/mutations:", len(table))
    print("Output rows:", len(table))

    print("\n===== TABLE 2 =====")
    print(table.to_string(index=False))

    print("\nSaved files:")
    print(csv_file)
    print(tsv_file)


if __name__ == "__main__":
    main()
