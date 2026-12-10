import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------------------------------
# 1. Read the comparison table
# --------------------------------------------------

input_file = "results/genotype_phenotype_comparison.csv"

df = pd.read_csv(input_file)

# --------------------------------------------------
# 2. Validate the input
# --------------------------------------------------

required_columns = ["Isolate", "Antibiotic", "Interpretation"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

if len(df) != 84:
    raise ValueError(f"Expected 84 comparisons, found {len(df)}")

if df["Interpretation"].isna().any():
    raise ValueError("Missing interpretation values found.")

# --------------------------------------------------
# 3. Count each interpretation category
# --------------------------------------------------

counts = df["Interpretation"].value_counts()

# --------------------------------------------------
# 4. Prepare readable category labels
# --------------------------------------------------

label_map = {
    "Susceptible; no mapped finding detected":
        "Susceptible; no mapped\nfinding detected",

    "Resistance phenotype with relevant genomic finding":
        "Resistance with relevant\ngenomic finding",

    "Susceptible phenotype with resistance-associated finding":
        "Susceptible with resistance-\nassociated finding",

    "Intermediate without mapped genomic finding":
        "Intermediate without mapped\ngenomic finding",

    "Intermediate phenotype with relevant genomic finding":
        "Intermediate with relevant\ngenomic finding",

    "AST result unreported":
        "AST result unreported"
}

labels = [label_map.get(category, category) for category in counts.index]

# --------------------------------------------------
# 5. Create output directory
# --------------------------------------------------

output_dir = Path("results/figures")
output_dir.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 6. Create horizontal bar chart
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(12, 7))

bars = ax.barh(
    labels[::-1],
    counts.values[::-1]
)

ax.set_title(
    "Summary of Genotype–Phenotype Comparisons",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Number of Isolate–Antibiotic Comparisons", fontsize=11)
ax.set_ylabel("Interpretation Category", fontsize=11)

ax.set_xlim(0, max(counts.values) + 8)

ax.bar_label(
    bars,
    padding=4,
    fontsize=10
)

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.4
)

ax.set_axisbelow(True)

plt.tight_layout()

# --------------------------------------------------
# 7. Save PNG and PDF
# --------------------------------------------------

png_file = output_dir / "Genotype_Phenotype_Comparison.png"
pdf_file = output_dir / "Genotype_Phenotype_Comparison.pdf"

fig.savefig(png_file, dpi=300, bbox_inches="tight")
fig.savefig(pdf_file, bbox_inches="tight")

plt.close(fig)

# --------------------------------------------------
# 8. Report results
# --------------------------------------------------

print("===== GENOTYPE–PHENOTYPE CHART COMPLETE =====")
print("Total comparisons:", len(df))
print("\nCategory counts:")
print(counts.to_string())

print("\nSaved files:")
print(png_file)
print(pdf_file)
