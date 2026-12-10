import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from matplotlib.patches import Patch

# --------------------------------------------------
# 1. Read the existing presence/absence matrix
# --------------------------------------------------

input_file = "results/amr_presence_absence.tsv"

df = pd.read_csv(input_file, sep="\t")

# --------------------------------------------------
# 2. Separate finding names and isolate columns
# --------------------------------------------------

if "Finding_ID" not in df.columns:
    raise ValueError("Finding_ID column is missing.")

finding_ids = df["Finding_ID"].astype(str)

isolate_columns = [
    column for column in df.columns
    if column != "Finding_ID"
]

matrix = df[isolate_columns].copy()

# --------------------------------------------------
# 3. Validate the matrix
# --------------------------------------------------

if len(isolate_columns) != 6:
    raise ValueError("Expected exactly six isolate columns.")

if matrix.isnull().values.any():
    raise ValueError("Missing values found in the matrix.")

matrix = matrix.apply(pd.to_numeric)

if not matrix.isin([0, 1]).all().all():
    raise ValueError("Matrix must contain only 0 and 1.")

if finding_ids.duplicated().any():
    raise ValueError("Duplicate Finding_ID values detected.")

# --------------------------------------------------
# 4. Create readable row labels
# --------------------------------------------------

row_labels = [
    finding.replace("|", " | ")
    for finding in finding_ids
]

matrix.index = row_labels

# --------------------------------------------------
# 5. Create output directory
# --------------------------------------------------

output_dir = Path("results/figures")
output_dir.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 6. Draw the heatmap
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(13, 15))

sns.heatmap(
    matrix,
    cmap=sns.color_palette(
        ["#eeeeee", "#287c8e"]
    ),
    vmin=0,
    vmax=1,
    linewidths=0.5,
    linecolor="white",
    annot=True,
    fmt="d",
    annot_kws={"size": 8},
    cbar=False,
    ax=ax
)

ax.set_title(
    "AMR-Associated Genomic Findings in Six E. coli Isolates",
    fontsize=14,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("E. coli Isolates", fontsize=11)
ax.set_ylabel("Genomic Findings", fontsize=11)

ax.tick_params(axis="x", labelrotation=0, labelsize=9)
ax.tick_params(axis="y", labelrotation=0, labelsize=7)

# --------------------------------------------------
# 7. Add legend
# --------------------------------------------------

legend_items = [
    Patch(facecolor="#287c8e", label="Detected (1)"),
    Patch(facecolor="#eeeeee", label="Not detected (0)")
]

ax.legend(
    handles=legend_items,
    loc="upper left",
    bbox_to_anchor=(1.02, 1),
    frameon=False
)

plt.tight_layout()

# --------------------------------------------------
# 8. Save PNG and PDF
# --------------------------------------------------

png_file = output_dir / "AMR_presence_absence_heatmap.png"
pdf_file = output_dir / "AMR_presence_absence_heatmap.pdf"

fig.savefig(png_file, dpi=300, bbox_inches="tight")
fig.savefig(pdf_file, bbox_inches="tight")

plt.close(fig)

# --------------------------------------------------
# 9. Report completion
# --------------------------------------------------

print("===== AMR PRESENCE/ABSENCE HEATMAP COMPLETE =====")
print("Genomic findings:", len(matrix))
print("Isolates:", len(isolate_columns))
print("Total cells:", matrix.size)
print("\nSaved files:")
print(png_file)
print(pdf_file)
