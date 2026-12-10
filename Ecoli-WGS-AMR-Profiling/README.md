# 🧬 Whole-Genome Sequencing and Antimicrobial Resistance Profiling of *Escherichia coli*

### Comparative genomic analysis of six publicly available Pakistani *E. coli* isolates

---

## 📌 Project Overview

Antimicrobial resistance (AMR) is an important global public health challenge. Whole-genome sequencing (WGS) provides an opportunity to investigate the genetic determinants associated with antimicrobial resistance in bacterial pathogens.

This project presents a comparative WGS-based analysis of **six publicly available *Escherichia coli* isolates from Pakistan**. The workflow integrates sequencing metadata, read quality assessment and trimming, quality-control report aggregation, genome assembly, assembly assessment, multilocus sequence typing (MLST), AMR determinant identification, and genotype–phenotype comparison.

The primary objective was to investigate the distribution of resistance-associated genes and mutations among the selected isolates and examine how these genomic findings relate to their reported antimicrobial susceptibility testing (AST) results.

> **Study scope:** This is an exploratory analysis of six selected isolates. The findings describe these isolates and are not intended to estimate AMR prevalence across Pakistan.

## 📑 Table of Contents

1. Project Highlights
2. Research Objectives
3. Dataset and Isolate Selection
4. Bioinformatics Workflow
5. Results
6. Visualizations
7. Project Structure
8. Tools and Technologies
9. Reproducibility
10. Limitations

---

## 🎯 Project Highlights

| Analysis | Result |
| --------------------------------------- | ------- |
| Initial Pakistani candidate isolates | 54 |
| Selected *E. coli* isolates | 6 |
| Read pairs analyzed per isolate | 600,000 |
| Genome assemblies assessed | 6 |
| MLST assignments | 6 |
| AMRFinderPlus findings | 84 |
| AMR-associated detections | 79 |
| Distinct AMR-associated genes/mutations | 35 |
| Biocide-associated findings | 5 |
| Antibiotics in the comparison panel | 14 |

### Key observations

- Six isolates received six Achtman MLST assignments, representing five distinct sequence types, with two isolates belonging to ST167.
- AMRFinderPlus identified 79 AMR-associated detections representing 35 distinct genes and mutations.
- Ec-1010-PK and Ec-1013-PK carried identical sets of 22 AMR-associated determinants.
- Genomic findings and reported AST phenotypes showed both concordant and discordant examples.
- Selected discordant findings were further examined using available MIC values and sequence-match information.

---

## 🔬 Research Objectives

The project was designed to:

1. Retrieve and organize publicly available *E. coli* sequencing and BioSample metadata.
2. Identify Pakistani isolates with available antimicrobial susceptibility information.
3. Perform read quality assessment and genome assembly.
4. Evaluate assembly characteristics using QUAST.
5. Assign sequence types using MLST.
6. Identify acquired AMR genes and known resistance-associated mutations using AMRFinderPlus.
7. Compare genomic findings with reported AST phenotypes.
8. Generate reproducible tables and visual summaries.

---

## 🧫 Dataset and Isolate Selection

The initial dataset contained **54 Pakistani *E. coli* candidate isolates** with AST information.

Public sequencing records and BioSample metadata were processed to identify suitable isolates for comparative analysis. Six isolates were selected for the final study.

### Selected isolates

| Isolate | SRA Accession | BioSample | Achtman ST |
| ---------- | ------------- | ------------ | ---------- |
| Ec-1008-PK | SRR35795462 | SAMN51434424 | 609 |
| Ec-1010-PK | SRR35795964 | SAMN51434426 | 167 |
| Ec-1013-PK | SRR35795962 | SAMN51434428 | 167 |
| Ec-1048-PK | SRR35795880 | SAMN51434459 | 38 |
| Ec-1065-PK | SRR35795460 | SAMN51434470 | 10 |
| Ec-1067-PK | SRR35795458 | SAMN51434472 | 773 |

A subset of **600,000 read pairs per isolate** was used in the analysis.

---

## ⚙️ Bioinformatics Workflow

The analysis followed a sequence of data retrieval, processing, genomic characterization and comparative interpretation steps.

### Workflow overview

```text
Public NCBI datasets
        │
        ▼
Candidate metadata retrieval
        │
        ▼
Selection of six Pakistani isolates
        │
        ▼
FASTQ read retrieval
        │
        ▼
Read quality assessment and trimming
             (fastp)
        │
        ▼
Quality-control report aggregation
             (MultiQC)
        │
        ▼
Genome assembly
             (MEGAHIT)
        │
        ▼
Assembly quality assessment
             (QUAST)
        │
        ├─────────────────────┐
        ▼                     ▼
      MLST              AMR detection
                         (AMRFinderPlus)
        │                     │
        └──────────┬──────────┘
                   ▼
       Genomic and AST comparison
                   │
                   ▼
       Tables, figures and interpretation
```

### 1. Metadata retrieval and processing

BioSample XML records and sequencing run metadata were retrieved and processed.

Candidate records were filtered using country and AST availability information. Selected sequencing runs were linked to their corresponding BioSample accessions.

### 2. Read processing and quality control

Sequencing reads were retrieved and processed using the project workflow.

The following tools were used:

- **fastp:** sequencing-read quality assessment, filtering and trimming.
- **MultiQC:** aggregation and summarization of quality-control reports generated during read processing.

fastp generated HTML and JSON reports, which were subsequently summarized using MultiQC.

### 3. Genome assembly

Genome assemblies were generated using **MEGAHIT**.

The processed sequencing reads were assembled into contigs for each isolate. The resulting draft assemblies were used for downstream genomic characterization.

### 4. Assembly quality assessment

Assembly characteristics were evaluated using **QUAST**.

The assessed metrics included:

- Total assembly length
- Number of contigs
- GC content
- N50
- Largest contig
- L50

### 5. Multilocus sequence typing

MLST was performed using the Achtman *E. coli* scheme.

All six isolates received perfect scheme matches.

### 6. AMR determinant identification

**AMRFinderPlus** was used to identify acquired antimicrobial resistance genes and known resistance-associated mutations.

| Component | Version |
| ---------------------- | ------------ |
| AMRFinderPlus | 4.2.7 |
| AMRFinderPlus database | 2026-10-29.1 |

Individual isolate findings were consolidated into a master dataset and processed to generate:

- AMR findings master table
- AMR presence/absence matrix
- Biologically classified findings
- Annotated AMR elements table

### 7. Genotype–phenotype comparison

Genomic findings were compared with reported AST results for a 14-antibiotic panel:

**AMP, CRO, CAZ, FEP, CIP, GEN, TOB, AMK, MEM, IPM, ETP, SXT, TZP and PMB.**

A manually curated mapping of selected genomic determinants to relevant antibiotic classes was used to organize the comparison.

This mapping was descriptive and was not designed or validated as a predictive resistance model.

---

## 📊 Results

### 1. Genome assembly characteristics

| Isolate | Assembly Length (bp) | Contigs | N50 (bp) | GC (%) |
| ---------- | -------------------- | ------- | -------- | ------ |
| Ec-1008-PK | 4,722,585 | 253 | 56,066 | 50.65 |
| Ec-1010-PK | 5,179,768 | 230 | 118,765 | 50.73 |
| Ec-1013-PK | 5,186,432 | 256 | 118,765 | 50.72 |
| Ec-1048-PK | 5,382,442 | 250 | 136,029 | 50.48 |
| Ec-1065-PK | 5,073,216 | 160 | 230,847 | 50.69 |
| Ec-1067-PK | 4,876,324 | 234 | 82,055 | 50.77 |

Ec-1065-PK had the highest N50 and the lowest contig count among the six assemblies. These metrics describe assembly contiguity but do not independently establish assembly accuracy or completeness.

Full isolate characteristics are provided in `results/tables/Table1_Isolate_Characteristics.csv`.

### 2. MLST results

| Isolate | Achtman Sequence Type |
| ---------- | --------------------- |
| Ec-1008-PK | ST609 |
| Ec-1010-PK | ST167 |
| Ec-1013-PK | ST167 |
| Ec-1048-PK | ST38 |
| Ec-1065-PK | ST10 |
| Ec-1067-PK | ST773 |

Ec-1010-PK and Ec-1013-PK shared ST167 and identical MLST allele profiles. They also carried identical AMRFinderPlus findings.

These observations are consistent with a shared sequence-type and AMR profile, but MLST alone cannot establish close genomic relatedness or direct transmission.

### 3. AMR determinant identification

AMRFinderPlus reported **84 total findings** across the six isolates.

These consisted of:

- **79 AMR-associated detections**, representing 35 distinct genes and mutations.
- **5 biocide-associated stress findings**, consisting of qacE and qacEdelta1.

The five biocide-associated findings were excluded from the antibiotic-resistance determinant count.

#### Distribution across isolates

| Isolate | ST | AMR Detections | Stress Findings |
| ---------- | --- | --------------- | --------------- |
| Ec-1065-PK | 10 | 1 | 1 |
| Ec-1008-PK | 609 | 7 | 1 |
| Ec-1048-PK | 38 | 10 | 0 |
| Ec-1067-PK | 773 | 17 | 1 |
| Ec-1010-PK | 167 | 22 | 1 |
| Ec-1013-PK | 167 | 22 | 1 |
| **Total** | — | **79** | **5** |

#### Major detected AMR-associated determinants

| Functional group | Examples |
| ----------------------------------- | ------------------------------------------------------------- |
| Beta-lactamases and carbapenemase | blaCTX-M-15, blaTEM-1, blaOXA-1, blaNDM-5 |
| Fluoroquinolone-associated findings | gyrA_S83L, gyrA_D87N, parC_S80I, parC_S57T, parE_S458A, qnrS1 |
| Aminoglycoside-associated findings | rmtB1, aadA2, aadA5, aph(3'')-Ib, aph(6)-Id |
| Trimethoprim-associated genes | dfrA7, dfrA12, dfrA17 |
| Sulfonamide-associated genes | sul1, sul2 |
| Tetracycline-associated genes | tet(A), tet(B) |
| Macrolide-associated genes | mph(A), mrx(A), erm(B) |
| Phenicol-associated genes | catA1, catB3 |
| Other findings | aac(6')-Ib-cr5, ble |

Ec-1010-PK and Ec-1013-PK carried an identical set of 22 AMR-associated determinants.

**Important interpretation notes:**

- `catB3` was reported as a partial match (`PARTIALX`) and should be treated as tentative.
- `ble` is associated with bleomycin resistance, not the conventional antibiotics in the AST panel.
- The potential effects of `acrR_V29YfsTer44`, `ompF_Q88Ter`, `cirA_S90YfsTer15`, `ftsI_N337NYRIN`, `mrdA_K572N` and `cyaA_S352T` require cautious interpretation.
- The presence of a resistance-associated gene or mutation does not independently establish a resistance phenotype.

**Annotation provenance:** The `Functional_Category` and `Proposed_Mechanism` columns in Table 2 are general-knowledge, literature-based annotations added by the project's Python script. They are not direct AMRFinderPlus output fields.

Some detected determinants are associated with antibiotic classes outside the 14-antibiotic AST panel and therefore could not be evaluated against the reported phenotypes.

### 4. Antimicrobial susceptibility results

Across the six isolates and 14-antibiotic panel, the 84 AST entries comprised:

| AST category | Number of results |
| ---------------- | ----------------- |
| Susceptible (S) | 44 |
| Resistant (R) | 34 |
| Intermediate (I) | 4 |
| Unreported | 2 |
| **Total** | **84** |

### 5. Genotype–phenotype comparison

The comparison identified examples of:

- Resistant phenotypes with relevant genomic findings.
- Susceptible phenotypes in isolates carrying resistance-associated genes.
- Intermediate phenotypes with or without mapped genomic findings.
- AST results without a corresponding mapped genomic finding.

The comparison is descriptive and should not be interpreted as a validated prediction model or a measure of clinical diagnostic accuracy.

### 6. MIC and discordant-evidence review

Selected MIC values and AMRFinderPlus hit-quality information were reviewed to investigate examples where genomic findings and AST phenotypes did not align straightforwardly.

| Isolate | Antibiotic | Phenotype | MIC |
| ---------- | ----------------------------- | ------------ | ----- |
| Ec-1067-PK | Cefepime | Susceptible | 0.5 |
| Ec-1067-PK | Ceftazidime | Susceptible | 1 |
| Ec-1067-PK | Ceftriaxone | Resistant | >64 |
| Ec-1067-PK | Piperacillin-tazobactam | Susceptible | <4/4 |
| Ec-1048-PK | Ciprofloxacin | Intermediate | 0.5 |
| Ec-1048-PK | Trimethoprim-sulfamethoxazole | Susceptible | <1/19 |
| Ec-1010-PK | Meropenem | Intermediate | 8 |
| Ec-1013-PK | Meropenem | Resistant | >16 |

Selected genomic hits, including blaCTX-M-15, blaNDM-5, sul2 and dfrA7, showed high reported sequence coverage and identity.

High sequence identity and coverage support a sequence match, but do not demonstrate gene expression, functionality or clinical resistance. MIC interpretation also depends on the applicable testing and breakpoint standards.

---

## 📈 Visualizations

The project includes three main figures.

### Antimicrobial susceptibility profile

![AST heatmap](results/figures/AST_heatmap.png)

*Figure 1. AST profiles of the six selected isolates across the 14-antibiotic panel.*

### AMR gene and mutation distribution

![AMR presence absence heatmap](results/figures/AMR_presence_absence_heatmap.png)

*Figure 2. Presence/absence distribution of identified AMR findings across the six isolates.*

### Genotype–phenotype comparison

![Genotype phenotype comparison](results/figures/Genotype_Phenotype_Comparison.png)

*Figure 3. Summary of categories used to compare genomic findings with reported AST phenotypes.*

PDF versions of the figures are also available in `results/figures/`.

---

## 📁 Project Structure

```text
Ecoli-WGS-AMR-Profiling/
│
├── data/
│   ├── biosample_xml/
│   ├── ecoli_candidates_all.csv
│   ├── ecoli_candidates_filtered.csv
│   ├── pk_biosample_ids.txt
│   ├── prj_runinfo.csv
│   └── samples.tsv
│
├── scripts/
│   ├── 02_fetch_biosample_xml.sh
│   ├── 03_download_reads.sh
│   ├── 04_qc_assemble.sh
│   ├── 06_amrfinder.sh
│   ├── 07a_consolidate_amr.py
│   ├── 08_table2_amr_elements.py
│   ├── 09_check_mismatches.py
│   ├── ast_summary.py
│   ├── check_reads.sh
│   └── merge_amr_results.py
│
├── results/
│   ├── amr/
│   ├── fastp/
│   ├── figures/
│   ├── mlst/
│   ├── multiqc/
│   ├── quast/
│   ├── tables/
│   ├── amr_findings_classified.tsv
│   ├── amr_findings_master.tsv
│   ├── amr_presence_absence.tsv
│   ├── amrfinder_all_hits.csv
│   ├── discordant_evidence_review.tsv
│   ├── genotype_phenotype_comparison.csv
│   ├── pk_ast_summary.csv
│   ├── pk_candidates_joined.csv
│   ├── pk_candidates_sorted.csv
│   └── selected_runinfo.csv
│
├── build_genotype_phenotype_comparison.py
├── build_isolate_characteristics_table.py
├── classify_amr_findings.py
├── convert_table1_to_pdf.py
├── plot_amr_presence_heatmap.py
├── plot_ast_heatmap.py
├── plot_genotype_phenotype_chart.py
├── README.md
└── .gitignore
```

Raw sequencing files, processed FASTQ files, genome assemblies and execution logs are excluded from Git.

## 🛠 Tools and Technologies

| Tool | Application |
| -------------------- | ------------------------------------ |
| Linux / Ubuntu | Computational environment |
| Conda | Environment and package management |
| SRA Toolkit | Public sequencing data retrieval |
| fastp | Read quality assessment and trimming |
| MultiQC | Quality-control report aggregation |
| MEGAHIT | Genome assembly |
| QUAST | Assembly quality assessment |
| MLST | Sequence type assignment |
| AMRFinderPlus | AMR gene and mutation identification |
| Python | Data processing and analysis |
| pandas | Tabular data processing |
| Matplotlib / Seaborn | Data visualization |
| Git / GitHub | Version control and project sharing |

## 🔁 Reproducibility

The analysis was conducted in an Ubuntu environment using a Conda-based bioinformatics setup.

The repository contains the analysis scripts, processed summary data, tables and figures used to document the project.

Raw sequencing files and assembled genomes are not included. The SRA and BioSample accessions provided above can be used to locate the corresponding public records.

AMRFinderPlus version and database information are documented in the methods section.

## ⚠️ Limitations

1. The final analysis includes only six isolates and cannot represent the wider population of Pakistani *E. coli*.
2. Draft genome assemblies may not resolve all genomic regions, plasmids or mobile genetic elements.
3. AMRFinderPlus identifies curated resistance-associated genes and mutations, but detection alone does not establish expression or phenotypic resistance.
4. Functional mechanism descriptions in Table 2 are literature-based annotations added during post-processing.
5. The genotype–phenotype comparison uses a manually curated mapping and is not a validated predictive model.
6. Some detected genes are associated with antibiotic classes not included in the AST panel.
7. Selected discordant findings were reviewed using available MIC and sequence-match information, but further experimental and genomic analysis would be needed to establish their causes.
8. Shared MLST types and AMR profiles do not independently establish transmission or direct epidemiological relationships.

---

## 📚 Data Sources

- [NCBI Sequence Read Archive (SRA)](https://www.ncbi.nlm.nih.gov/sra)
- [NCBI BioSample](https://www.ncbi.nlm.nih.gov/biosample)
- [NCBI AMRFinderPlus](https://www.ncbi.nlm.nih.gov/pathogens/antimicrobial-resistance/AMRFinder/)

The project uses publicly available sequencing and sample metadata. Credit belongs to the original data submitters and the repositories that make these records accessible.

---

## 👩‍💻 Author

**Bioinformatics portfolio project**

Focus areas: Microbial genomics · Antimicrobial resistance · Whole-genome sequencing · Computational biology
