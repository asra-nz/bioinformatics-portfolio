from pathlib import Path
import pandas as pd

# Input and output files
input_file = Path("results/amr_findings_master.tsv")
output_file = Path("results/amr_findings_classified.tsv")

# Read the master table
df = pd.read_csv(input_file, sep="\t")

# Map AMRFinderPlus subtypes to biological categories
category_map = {
    "AMR": "AMR-associated finding",
    "POINT": "Resistance-associated point mutation",
    "POINT_DISRUPT": "Potentially disruptive resistance-associated mutation",
    "BIOCIDE": "Biocide-associated finding"
}

# Add biological classification
df["Biological_Category"] = df["Subtype"].map(category_map)

# Preserve the detection method in a clearly named column
df["Match_Status"] = df["Method"]

# Check for unclassified findings
if df["Biological_Category"].isna().any():
    raise ValueError("Some findings have an unrecognized Subtype.")

# Save the classified table
df.to_csv(output_file, sep="\t", index=False)

# Display summary
print("AMR classification completed.")
print("\nBiological categories:")
print(df["Biological_Category"].value_counts().to_string())

print("\nMatch methods:")
print(df["Match_Status"].value_counts().to_string())

print(f"\nOutput saved to: {output_file}")
print(f"Table dimensions: {df.shape}")
