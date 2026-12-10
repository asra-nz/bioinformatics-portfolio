import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Define input files
# --------------------------------------------------

runinfo_file = "results/selected_runinfo.csv"
mlst_file = "results/mlst/ecoli_achtman_mlst.tsv"
quast_file = "results/quast/report.tsv"
ast_file = "results/pk_ast_summary.csv"

# --------------------------------------------------
# 2. Read the existing results
# --------------------------------------------------

runinfo = pd.read_csv(runinfo_file)
mlst = pd.read_csv(mlst_file, sep="\t")
quast = pd.read_csv(quast_file, sep="\t")
ast = pd.read_csv(ast_file)

# --------------------------------------------------
# 3. Define the six selected isolates
# --------------------------------------------------

isolate_order = [
    "Ec-1008-PK",
    "Ec-1010-PK",
    "Ec-1013-PK",
    "Ec-1048-PK",
    "Ec-1065-PK",
    "Ec-1067-PK"
]

# --------------------------------------------------
# 4. Prepare sequencing metadata
# --------------------------------------------------

metadata = runinfo[
    ["SampleName", "Run", "BioSample", "spots", "bases",
     "avgLength", "Platform", "Model"]
].copy()

metadata = metadata.rename(columns={
    "SampleName": "Isolate",
    "Run": "SRA_Run",
    "spots": "Read_Pairs",
    "bases": "Total_Read_Bases",
    "avgLength": "Average_Read_Length",
    "Platform": "Sequencing_Platform",
    "Model": "Sequencing_Model"
})

# --------------------------------------------------
# 5. Prepare MLST results
# --------------------------------------------------

mlst["Isolate"] = mlst["FILE"].apply(
    lambda x: Path(str(x)).stem
)

mlst_table = mlst[
    ["Isolate", "ST", "STATUS", "SCORE"]
].copy()

mlst_table = mlst_table.rename(columns={
    "ST": "Achtman_ST",
    "STATUS": "MLST_Status",
    "SCORE": "MLST_Score"
})

# --------------------------------------------------
# 6. Extract selected QUAST metrics
# --------------------------------------------------

quast_metrics = [
    "Total length",
    "# contigs (>= 0 bp)",
    "N50",
    "Largest contig",
    "L50",
    "GC (%)"
]

quast_selected = quast[
    quast["Assembly"].astype(str).str.strip().isin(quast_metrics)
].copy()

quast_selected["Assembly"] = (
    quast_selected["Assembly"].astype(str).str.strip()
)

quast_selected = quast_selected.set_index("Assembly")

missing_metrics = [
    metric for metric in quast_metrics
    if metric not in quast_selected.index
]

if missing_metrics:
    raise ValueError(
        f"Missing QUAST metrics: {missing_metrics}"
    )

quast_table = quast_selected.loc[quast_metrics].T
quast_table.index.name = "Isolate"
quast_table = quast_table.reset_index()

quast_table = quast_table.rename(columns={
    "Total length": "Assembly_Length_bp",
    "# contigs (>= 0 bp)": "Contigs",
    "N50": "N50_bp",
    "Largest contig": "Largest_Contig_bp",
    "L50": "L50",
    "GC (%)": "GC_Percent"
})

quast_table["Assembly_Length_Mb"] = (
    quast_table["Assembly_Length_bp"] / 1_000_000
).round(3)

# --------------------------------------------------
# 7. Prepare AST results
# --------------------------------------------------

antibiotics = [
    "AMP", "CRO", "CAZ", "FEP", "CIP", "GEN", "TOB",
    "AMK", "MEM", "IPM", "ETP", "SXT", "TZP", "PMB"
]

ast_selected = ast[
    ast["BioSample"].isin(metadata["BioSample"])
].copy()

ast_columns = [
    "BioSample", "n_tested", "n_R"
] + antibiotics

ast_table = ast_selected[ast_columns].copy()

ast_table = ast_table.rename(columns={
    "n_tested": "n_tested_all_tests",
    "n_R": "n_R_all_tests"
})

for antibiotic in antibiotics:
    ast_table[antibiotic] = (
        ast_table[antibiotic]
        .fillna("-")
        .astype(str)
        .str.strip()
        .str.upper()
    )

ast_table["R_14_panel"] = ast_table[antibiotics].eq("R").sum(axis=1)
ast_table["I_14_panel"] = ast_table[antibiotics].eq("I").sum(axis=1)
ast_table["S_14_panel"] = ast_table[antibiotics].eq("S").sum(axis=1)
ast_table["Unreported_14_panel"] = (
    ast_table[antibiotics].isin(["-", "NAN", ""])
).sum(axis=1)

# --------------------------------------------------
# 8. Combine all four sources
# --------------------------------------------------

final = metadata.merge(
    mlst_table,
    on="Isolate",
    how="left",
    validate="one_to_one"
)

final = final.merge(
    quast_table,
    on="Isolate",
    how="left",
    validate="one_to_one"
)

final = final.merge(
    ast_table,
    on="BioSample",
    how="left",
    validate="one_to_one"
)

# --------------------------------------------------
# 9. Validate the combined table
# --------------------------------------------------

final = final.set_index("Isolate").reindex(isolate_order)
final = final.reset_index()

if len(final) != 6:
    raise ValueError("Expected exactly six isolates.")

if final["BioSample"].isna().any():
    raise ValueError("Missing BioSample information.")

if final["Achtman_ST"].isna().any():
    raise ValueError("Missing MLST results.")

if final["Assembly_Length_bp"].isna().any():
    raise ValueError("Missing QUAST results.")

if final["n_tested_all_tests"].isna().any():
    raise ValueError("Missing AST results.")

if final["BioSample"].duplicated().any():
    raise ValueError("Duplicate BioSample records detected.")

# --------------------------------------------------
# 10. Arrange final columns
# --------------------------------------------------

columns = [
    "Isolate",
    "BioSample",
    "SRA_Run",
    "Achtman_ST",
    "MLST_Status",
    "Assembly_Length_Mb",
    "Contigs",
    "N50_bp",
    "Largest_Contig_bp",
    "L50",
    "GC_Percent",
    "n_tested_all_tests",
    "n_R_all_tests",
    "R_14_panel",
    "I_14_panel",
    "S_14_panel",
    "Unreported_14_panel"
] + antibiotics

final = final[columns]

# --------------------------------------------------
# 11. Save the final table
# --------------------------------------------------

output_dir = Path("results/tables")
output_dir.mkdir(parents=True, exist_ok=True)

csv_file = output_dir / "Table1_Isolate_Characteristics.csv"
tsv_file = output_dir / "Table1_Isolate_Characteristics.tsv"

final.to_csv(csv_file, index=False)
final.to_csv(tsv_file, sep="\t", index=False)

# --------------------------------------------------
# 12. Report validation
# --------------------------------------------------

print("===== TABLE 1 COMPLETE =====")
print("Number of isolates:", len(final))
print("Columns:", len(final.columns))
print("All six isolates matched successfully.")
print("\nFinal table:")
print(final.to_string(index=False))

print("\nSaved files:")
print(csv_file)
print(tsv_file)
