
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch

# =====================================================
# 1. LOAD AST DATA
# =====================================================

ast = pd.read_csv("results/pk_ast_summary.csv")

# =====================================================
# 2. SELECT THE SIX PROJECT ISOLATES
# =====================================================

isolate_map = {
    "SAMN51434424": "Ec-1008-PK",
    "SAMN51434426": "Ec-1010-PK",
    "SAMN51434428": "Ec-1013-PK",
    "SAMN51434459": "Ec-1048-PK",
    "SAMN51434470": "Ec-1065-PK",
    "SAMN51434472": "Ec-1067-PK"
}

antibiotics = [
    "AMP", "CRO", "CAZ", "FEP", "CIP", "GEN", "TOB",
    "AMK", "MEM", "IPM", "ETP", "SXT", "TZP", "PMB"
]

selected = ast[
    ast["BioSample"].isin(isolate_map.keys())
].copy()

# Check that all six isolates are present
if len(selected) != 6:
    raise ValueError(
        f"Expected 6 isolates, found {len(selected)}"
    )

# Arrange rows in the intended order
selected["BioSample"] = pd.Categorical(
    selected["BioSample"],
    categories=list(isolate_map.keys()),
    ordered=True
)

selected = selected.sort_values("BioSample")

# Use isolate names instead of BioSample IDs
selected["Isolate"] = selected["BioSample"].astype(str).map(
    isolate_map
)

# =====================================================
# 3. CONVERT AST CATEGORIES INTO NUMERIC VALUES
# =====================================================

value_map = {
    "S": 0,
    "I": 1,
    "R": 2,
    "-": 3
}

matrix = selected.set_index("Isolate")[antibiotics]

numeric_matrix = matrix.apply(
    lambda column: column.map(value_map)
).astype(float)
# Check for unexpected AST values
if numeric_matrix.isna().any().any():
    raise ValueError(
        "Unexpected or missing AST values found."
    )

# =====================================================
# 4. CREATE FIGURE DIRECTORY
# =====================================================

os.makedirs("results/figures", exist_ok=True)

# =====================================================
# 5. DEFINE COLORS
# =====================================================

colors = [
    "#70AD83",  # Susceptible
    "#F2CF66",  # Intermediate
    "#D96B6B",  # Resistant
    "#B8B8B8"   # Unreported
]

cmap = ListedColormap(colors)

norm = BoundaryNorm(
    [-0.5, 0.5, 1.5, 2.5, 3.5],
    cmap.N
)

# =====================================================
# 6. DRAW HEATMAP
# =====================================================

fig, ax = plt.subplots(figsize=(13, 5.5))

image = ax.imshow(
    numeric_matrix.values,
    cmap=cmap,
    norm=norm,
    aspect="auto"
)

# Antibiotic labels
ax.set_xticks(range(len(antibiotics)))
ax.set_xticklabels(
    antibiotics,
    rotation=45,
    ha="right",
    fontsize=10
)

# Isolate labels
ax.set_yticks(range(len(selected)))
ax.set_yticklabels(
    selected["Isolate"],
    fontsize=10
)

# Display S, I, R and - inside each cell
labels = {
    0: "S",
    1: "I",
    2: "R",
    3: "-"
}

for row in range(numeric_matrix.shape[0]):
    for col in range(numeric_matrix.shape[1]):

        value = int(
            numeric_matrix.iloc[row, col]
        )

        ax.text(
            col,
            row,
            labels[value],
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            color="black"
        )

# Add legend
legend_items = [
    Patch(facecolor=colors[0], label="Susceptible (S)"),
    Patch(facecolor=colors[1], label="Intermediate (I)"),
    Patch(facecolor=colors[2], label="Resistant (R)"),
    Patch(facecolor=colors[3], label="Unreported (-)")
]

ax.legend(
    handles=legend_items,
    loc="upper center",
    bbox_to_anchor=(0.5, -0.24),
    ncol=4,
    frameon=False
)

ax.set_title(
    "Antibiotic Susceptibility Profiles of Six E. coli Isolates",
    fontsize=14,
    fontweight="bold",
    pad=18
)

ax.set_xlabel(
    "Antibiotics",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "E. coli Isolates",
    fontsize=11,
    fontweight="bold"
)

# Add cell borders
ax.set_xticks(
    [x - 0.5 for x in range(1, len(antibiotics))],
    minor=True
)

ax.set_yticks(
    [y - 0.5 for y in range(1, len(selected))],
    minor=True
)

ax.grid(
    which="minor",
    color="white",
    linestyle="-",
    linewidth=1.5
)

ax.tick_params(
    which="minor",
    bottom=False,
    left=False
)

plt.tight_layout()

# =====================================================
# 7. SAVE FIGURES
# =====================================================

plt.savefig(
    "results/figures/AST_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.savefig(
    "results/figures/AST_heatmap.pdf",
    bbox_inches="tight"
)

plt.show()

print("\n===== AST HEATMAP COMPLETE =====")
print("Selected isolates:", len(selected))
print("Antibiotics:", len(antibiotics))
print("Total cells:", numeric_matrix.size)

print("\nSaved files:")
print("results/figures/AST_heatmap.png")
print("results/figures/AST_heatmap.pdf")
