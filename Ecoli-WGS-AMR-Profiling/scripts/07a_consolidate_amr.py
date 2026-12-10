#!/usr/bin/env python3
"""Combine the six AMRFinderPlus result files into one table (results/amrfinder_all_hits.csv)."""
import os
import sys
import pandas as pd

samples = pd.read_csv("data/samples.tsv", sep="\t")
frames = []
for s in samples["sample"]:
    path = "results/amr/%s.tsv" % s
    if not os.path.exists(path):
        sys.exit("Missing AMRFinderPlus result: " + path)
    d = pd.read_csv(path, sep="\t")
    d["sample"] = s
    frames.append(d)
amr = pd.concat(frames, ignore_index=True)

low = {c.lower(): c for c in amr.columns}


def pick(*names):
    for n in names:
        if n.lower() in low:
            return low[n.lower()]
    sys.exit("Could not find any of %s in columns: %s" % (names, list(amr.columns)))


amr["symbol"] = amr[pick("Element symbol", "Gene symbol")].astype(str)
amr["type"] = amr[pick("Type", "Element type")].astype(str).str.upper()
amr["cls"] = amr[pick("Class")].fillna("").astype(str).str.upper()
amr["sub"] = amr[pick("Subclass")].fillna("").astype(str).str.upper()
amr.to_csv("results/amrfinder_all_hits.csv", index=False)

print("%d rows from %d isolates" % (len(amr), len(samples)))
print(amr.groupby("sample").size().to_string())
print()
print(amr.groupby("type").size().to_string())
