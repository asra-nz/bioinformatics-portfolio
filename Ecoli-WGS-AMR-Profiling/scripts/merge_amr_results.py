
from pathlib import Path
import pandas as pd

# Project directories
input_dir = Path("results/amr")
output_dir = Path("results")

# Find the six individual AMRFinderPlus reports
files = sorted(input_dir.glob("Ec-*-PK.tsv"))

# Read and combine all reports
dataframes = []

for file in files:
    df = pd.read_csv(file, sep="\t")

    # Identify the isolate from the filename
    df.insert(0, "Isolate", file.stem)

    dataframes.append(df)

if not dataframes:
    raise FileNotFoundError("No individual AMRFinderPlus reports found.")

master = pd.concat(dataframes, ignore_index=True)

# Save the complete combined results
master.to_csv(
    output_dir / "amr_findings_master.tsv",
    sep="\t",
    index=False
)

# Create a unique identifier for each finding.
# Keep the detection method and reference details separate
# in the master table.
master["Finding_ID"] = (
    master["Element symbol"].fillna("").astype(str)
    + "|"
    + master["Method"].fillna("").astype(str)
    + "|"
    + master["Closest reference accession"].fillna("").astype(str)
)

# Create presence/absence matrix
presence = pd.crosstab(
    master["Finding_ID"],
    master["Isolate"]
)

presence = (presence > 0).astype(int)

# Save the comparison table
presence.to_csv(
    output_dir / "amr_presence_absence.tsv",
    sep="\t"
)

print("AMRFinderPlus consolidation completed.")
print(f"Reports combined: {len(files)}")
print(f"Total findings: {len(master)}")
print(f"Unique finding identifiers: {len(presence)}")
print("\nFindings per isolate:")
print(master.groupby("Isolate").size())
print("\nOutput files:")
print(output_dir / "amr_findings_master.tsv")
print(output_dir / "amr_presence_absence.tsv")
