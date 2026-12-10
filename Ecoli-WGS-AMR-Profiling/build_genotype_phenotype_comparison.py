
import pandas as pd

# ============================================================
# 1. LOAD AST AND AMRFINDERPLUS RESULTS
# ============================================================

ast = pd.read_csv("results/pk_ast_summary.csv")

amr = pd.read_csv(
    "results/amr_findings_classified.tsv",
    sep="\t"
)


# ============================================================
# 2. ISOLATE-TO-BIOSAMPLE MAPPING
# ============================================================

biosample_map = {
    "Ec-1008-PK": "SAMN51434424",
    "Ec-1010-PK": "SAMN51434426",
    "Ec-1013-PK": "SAMN51434428",
    "Ec-1048-PK": "SAMN51434459",
    "Ec-1065-PK": "SAMN51434470",
    "Ec-1067-PK": "SAMN51434472"
}

selected = list(biosample_map.keys())


# ============================================================
# 3. ANTIBIOTICS INCLUDED IN THE COMPARISON
# ============================================================

antibiotics = [
    "AMP", "CRO", "CAZ", "FEP", "CIP", "GEN", "TOB",
    "AMK", "MEM", "IPM", "ETP", "SXT", "TZP", "PMB"
]


# ============================================================
# 4. CURATED GENOTYPE-PHENOTYPE EVIDENCE MAP
# ============================================================

evidence_map = {

    "AMP": [
        "blaTEM-1",
        "blaOXA-1",
        "blaCTX-M-15"
    ],

    "CRO": [
        "blaCTX-M-15"
    ],

    "CAZ": [
        "blaCTX-M-15"
    ],

    "FEP": [
        "blaCTX-M-15"
    ],

    "IPM": [
        "blaNDM-5"
    ],

    "ETP": [
        "blaNDM-5"
    ],

    "MEM": [
        "blaNDM-5"
    ],

    "CIP": [
        "gyrA_D87N",
        "gyrA_S83L",
        "parC_S80I",
        "parC_S57T",
        "parE_S458A",
        "qnrS1",
        "aac(6')-Ib-cr5"
    ],

    "SXT": [
        "dfrA7",
        "dfrA12",
        "dfrA17",
        "sul1",
        "sul2"
    ],

    "GEN": [
        "rmtB1"
    ],

    "TOB": [
        "rmtB1"
    ],

    "AMK": [
        "rmtB1"
    ],

    "TZP": [
        "blaCTX-M-15",
        "blaTEM-1",
        "blaOXA-1",
        "blaNDM-5"
    ],

    "PMB": []
}


# ============================================================
# 5. VALIDATE REQUIRED COLUMNS AND SELECTED DATA
# ============================================================

required_ast_columns = ["BioSample"] + antibiotics

required_amr_columns = [
    "Isolate",
    "Type",
    "Element symbol"
]

missing_ast_columns = [
    column for column in required_ast_columns
    if column not in ast.columns
]

missing_amr_columns = [
    column for column in required_amr_columns
    if column not in amr.columns
]

if missing_ast_columns:
    raise ValueError(
        f"Missing AST columns: {missing_ast_columns}"
    )

if missing_amr_columns:
    raise ValueError(
        f"Missing AMRFinderPlus columns: {missing_amr_columns}"
    )

# Keep only the six selected isolates
ast = ast[
    ast["BioSample"].isin(biosample_map.values())
].copy()

# Check that every selected isolate has exactly one AST record
for isolate, biosample in biosample_map.items():

    matching = ast[
        ast["BioSample"] == biosample
    ]

    if len(matching) != 1:
        raise ValueError(
            f"Expected one AST record for {isolate} "
            f"({biosample}), found {len(matching)}"
        )

# Keep AMR-associated findings for selected isolates
amr = amr[
    (amr["Isolate"].isin(selected)) &
    (amr["Type"] == "AMR")
].copy()


# ============================================================
# 6. BUILD GENOTYPE-PHENOTYPE COMPARISON
# ============================================================

records = []

for isolate in selected:

    biosample = biosample_map[isolate]

    isolate_ast = ast[
        ast["BioSample"] == biosample
    ]

    ast_row = isolate_ast.iloc[0]

    isolate_amr = amr[
        amr["Isolate"] == isolate
    ]

    # Extract detected AMR-associated finding symbols
    detected = set(
        isolate_amr["Element symbol"].dropna()
    )

    for antibiotic in antibiotics:

        ast_result = str(
            ast_row[antibiotic]
        ).strip().upper()

        relevant_findings = evidence_map[antibiotic]

        found = [
            finding
            for finding in relevant_findings
            if finding in detected
        ]

        # ----------------------------------------------------
        # 7. SCIENTIFICALLY PRECISE INTERPRETATION LABELS
        # ----------------------------------------------------

        if ast_result == "-":

            interpretation = "AST result unreported"

        elif found and ast_result == "R":

            interpretation = (
                "Resistance phenotype with relevant genomic finding"
            )

        elif found and ast_result == "I":

            interpretation = (
                "Intermediate phenotype with relevant genomic finding"
            )

        elif found and ast_result == "S":

            interpretation = (
                "Susceptible phenotype with resistance-associated finding"
            )

        elif not found and ast_result == "R":

            interpretation = (
                "Resistance without mapped genomic finding"
            )

        elif not found and ast_result == "I":

            interpretation = (
                "Intermediate without mapped genomic finding"
            )

        elif not found and ast_result == "S":

            interpretation = (
                "Susceptible; no mapped finding detected"
            )

        else:

            interpretation = "Review AST result"

        # ----------------------------------------------------
        # 8. STORE COMPARISON RECORD
        # ----------------------------------------------------

        records.append({

            "Isolate": isolate,

            "BioSample": biosample,

            "Antibiotic": antibiotic,

            "AST_Result": ast_result,

            "Relevant_Genomic_Findings": (
                "; ".join(found)
                if found
                else "None detected"
            ),

            "Interpretation": interpretation

        })


# ============================================================
# 9. CREATE AND SAVE FINAL COMPARISON TABLE
# ============================================================

comparison = pd.DataFrame(records)

output_file = (
    "results/genotype_phenotype_comparison.csv"
)

comparison.to_csv(
    output_file,
    index=False
)


# ============================================================
# 10. DISPLAY RESULTS AND QUALITY CHECKS
# ============================================================

print("\n===== GENOTYPE-PHENOTYPE COMPARISON =====")

print(
    comparison.to_string(index=False)
)

print("\n===== SUMMARY =====")

print(
    "Total comparison records:",
    len(comparison)
)

print("\nRecords per isolate:")

print(
    comparison.groupby("Isolate").size()
)

print("\nAST result counts:")

print(
    comparison["AST_Result"].value_counts()
)

print("\nInterpretation counts:")

print(
    comparison["Interpretation"].value_counts()
)

print("\n===== QUALITY CHECKS =====")

print(
    "Expected records: 84"
)

print(
    "Actual records:",
    len(comparison)
)

print(
    "Unique isolates:",
    comparison["Isolate"].nunique()
)

print(
    "Unique antibiotics:",
    comparison["Antibiotic"].nunique()
)

print(
    "Duplicate isolate-antibiotic pairs:",
    comparison.duplicated(
        subset=["Isolate", "Antibiotic"]
    ).sum()
)

if (
    len(comparison) == 84
    and comparison["Isolate"].nunique() == 6
    and comparison["Antibiotic"].nunique() == 14
    and comparison.duplicated(
        subset=["Isolate", "Antibiotic"]
    ).sum() == 0
):

    print("\nPASS: Comparison table passed basic quality checks.")

else:

    print("\nWARNING: Please investigate the comparison table.")

print("\nSaved file:", output_file)
