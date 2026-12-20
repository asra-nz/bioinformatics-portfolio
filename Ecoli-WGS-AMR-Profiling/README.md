# 🧬 Genomic Characterization and Antimicrobial Resistance Profiling of Six Pakistani *E. coli* Isolates


[![Python](https://img.shields.io/badge/Python-3.13.18-blue?logo=python&logoColor=white)](https://www.python.org/)
[![fastp](https://img.shields.io/badge/fastp-1.4.0-blue)](https://github.com/OpenGene/fastp)
[![MultiQC](https://img.shields.io/badge/MultiQC-1.35-blue)](https://multiqc.info/)
[![MEGAHIT](https://img.shields.io/badge/MEGAHIT-1.2.9-blue)](https://github.com/voutcn/megahit)
[![QUAST](https://img.shields.io/badge/QUAST-5.3.0-blue)](https://quast.sourceforge.net/)
[![MLST](https://img.shields.io/badge/MLST-2.35.0-blue)](https://github.com/tseemann/mlst)
[![AMRFinderPlus](https://img.shields.io/badge/AMRFinderPlus-4.2.7-blue)](https://github.com/ncbi/amr)
[![NCBI](https://img.shields.io/badge/NCBI-Public_Data-green)](https://www.ncbi.nlm.nih.gov/)
[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?logo=github&logoColor=white)](https://github.com/asra-nz/bioinformatics-portfolio)

## 🔬 Project Overview

Antimicrobial resistance (AMR) is a major public health challenge. Whole-genome sequencing (WGS) can help characterize genetic determinants associated with antimicrobial resistance in bacterial pathogens.

This project presents a comparative genomic analysis of six publicly available *Escherichia coli* isolates from Pakistan. The workflow combines sequencing-read quality control, draft genome assembly, assembly assessment, multilocus sequence typing (MLST), AMR determinant identification, and comparison with reported antimicrobial susceptibility testing (AST) results.

**Research question:** How are resistance-associated genes and mutations distributed among the selected isolates, and how do these genomic findings relate to their reported antimicrobial susceptibility profiles?

> **Study scope:** This is an exploratory analysis of six selected isolates. It does not estimate AMR prevalence across Pakistan.

## 📊 Project Highlights

| Analysis | Result |
|---|---:|
| Selected *E. coli* isolates | 6 |
| Genome assemblies assessed | 6 |
| Distinct Achtman sequence types | 5 |
| AMRFinderPlus findings | 84 |
| AMR-associated detections | 79 |
| Distinct AMR-associated genes and mutations | 35 |
| Biocide-associated findings | 5 |
| Antibiotics in AST comparison | 14 |

### Key observations

- All six isolates received perfect Achtman MLST assignments.
- Ec-1010-PK and Ec-1013-PK shared ST167 and identical sets of 22 AMR-associated determinants.
- AMRFinderPlus identified 79 AMR-associated detections across the six isolates.
- Genomic findings and reported AST results showed both concordant and discordant examples.
- Ec-1067-PK carried *bla*CTX-M-15 despite reported susceptibility to ceftazidime and cefepime. The discrepancy was documented, but its underlying mechanism was not determined.

## 🧫 Dataset and Selected Isolates

The broader source dataset contained 624 sequencing runs representing 624 unique BioSamples. An initial set of 54 Pakistani *E. coli* candidates was identified using available geographic and AST metadata.

A separate read-coverage and file-size screening evaluated 137 *E. coli* runs, of which 136 passed the screening criteria. Six isolates were selected for the final comparative analysis.

| Isolate | SRA accession | BioSample | Achtman ST |
|---|---|---|---:|
| Ec-1008-PK | SRR35795462 | SAMN51434424 | 609 |
| Ec-1010-PK | SRR35795964 | SAMN51434426 | 167 |
| Ec-1013-PK | SRR35795962 | SAMN51434428 | 167 |
| Ec-1048-PK | SRR35795880 | SAMN51434459 | 38 |
| Ec-1065-PK | SRR35795460 | SAMN51434470 | 10 |
| Ec-1067-PK | SRR35795458 | SAMN51434472 | 773 |

A subset of **600,000 paired-end read pairs per isolate** was analyzed.

The selected BioSample records contained collection metadata identifying NIBGE, Faisalabad, Pakistan, with a collection date of 2022-12-31 and hospital-associated human isolates.

## ⚙️ Bioinformatics Workflow

The analysis followed this general workflow:

```mermaid
flowchart TD
    A["NCBI sequencing and sample records"] --> B["Metadata retrieval and candidate selection"]
    B --> C["FASTQ read retrieval"]
    C --> D["Read QC and trimming - fastp"]
    D --> E["QC report aggregation - MultiQC"]
    E --> F["Draft genome assembly - MEGAHIT"]
    F --> G["Assembly assessment - QUAST"]
    G --> H["MLST assignment"]
    G --> I["AMR detection - AMRFinderPlus"]
    H --> J["Genomic and AST comparison"]
    I --> J
    J --> K["MIC and discordance review"]
    K --> L["Tables, figures and interpretation"]
```

| Stage | Tool / approach | Purpose |
|---|---|---|
| Metadata retrieval | NCBI records | Retrieve sequencing and BioSample metadata |
| Read processing | fastp | Read quality assessment and trimming |
| QC reporting | MultiQC | Aggregate quality-control reports |
| Genome assembly | MEGAHIT | Generate draft genome assemblies |
| Assembly assessment | QUAST | Evaluate assembly characteristics |
| Sequence typing | MLST | Assign Achtman sequence types |
| AMR identification | AMRFinderPlus | Identify acquired AMR genes and known resistance-associated mutations |
| Comparative analysis | Python | Organize genomic findings and compare them with AST results |

**Assembly note:** Shovill and SKESA were explored during workflow development but could not be run successfully within the available computational memory. MEGAHIT was used for the final assemblies.

## 📈 Selected Results

### 1. Genome assembly characteristics

| Isolate | Assembly length (bp) | Contigs | N50 (bp) | GC (%) |
|---|---:|---:|---:|---:|
| Ec-1008-PK | 4,722,585 | 253 | 56,066 | 50.65 |
| Ec-1010-PK | 5,179,768 | 230 | 118,765 | 50.73 |
| Ec-1013-PK | 5,186,432 | 256 | 118,765 | 50.72 |
| Ec-1048-PK | 5,382,442 | 250 | 136,029 | 50.48 |
| Ec-1065-PK | 5,073,216 | 160 | 230,847 | 50.69 |
| Ec-1067-PK | 4,876,324 | 234 | 82,055 | 50.77 |

Ec-1065-PK had the highest N50 and lowest contig count among the six assemblies. These metrics describe assembly contiguity, not independently verified assembly accuracy or completeness.

[View the complete isolate characteristics table](results/tables/Table1_Isolate_Characteristics.csv).

### 2. AMR determinant identification

AMRFinderPlus 4.2.7, using database version 2026-10-29.1, reported:

- **79 AMR-associated detections**, representing 35 distinct genes and mutations.
- **5 biocide-associated findings**, consisting of *qacE* and *qacEdelta1*.

The biocide-associated findings were excluded from the antibiotic-resistance determinant count.

Examples of detected determinants included *bla*CTX-M-15, *bla*TEM-1, *bla*OXA-1, *bla*NDM-5, *gyrA* and *parC* mutations, *qnrS1*, *tet(A)*, *sul1*, *sul2*, and *dfrA* genes.

Some findings require cautious interpretation. For example, *catB3* was reported as a partial match, and the functional effects of several detected mutations were not established.

### 3. Antimicrobial susceptibility and genotype–phenotype comparison

The AST comparison included 14 antibiotics:

AMP, CRO, CAZ, FEP, CIP, GEN, TOB, AMK, MEM, IPM, ETP, SXT, TZP, and PMB.

Across 84 isolate–antibiotic entries:

| AST category | Results |
|---|---:|
| Susceptible | 44 |
| Resistant | 34 |
| Intermediate | 4 |
| Unreported | 2 |

The genomic and AST comparison was manually curated and descriptive. It was not designed or validated as a predictive resistance model.

**Notable observation — Ec-1067-PK:** This isolate carried *bla*CTX-M-15 while showing susceptibility to ceftazidime (MIC 1) and cefepime (MIC 0.5). It was resistant to ceftriaxone (MIC >64). The discrepancy was identified and documented, but its underlying biological mechanism was not determined.

High sequence coverage and identity support a sequence match; they do not independently demonstrate gene expression, functionality, or clinical resistance.

## 🖼️ Visualizations

### Antimicrobial susceptibility profile

![AST heatmap](results/figures/AST_heatmap.png)

*Figure 1. AST profiles of the six selected isolates across the 14-antibiotic panel.*

### AMR determinant distribution

![AMR presence absence heatmap](results/figures/AMR_presence_absence_heatmap.png)

*Figure 2. Distribution of identified AMR-associated findings across the six isolates.*

### Genotype–phenotype comparison

![Genotype phenotype comparison](results/figures/Genotype_Phenotype_Comparison.png)

*Figure 3. Summary of categories used to compare genomic findings with reported AST phenotypes.*

## 🛠️ Tools and Technologies

| Tool | Version | Application |
|---|---|---|
| Ubuntu | 24.04.4 | Operating environment |
| Python | 3.13.18 | Data processing and analysis |
| fastp | 1.4.0 | Read quality control |
| MultiQC | 1.35 | QC report aggregation |
| MEGAHIT | 1.2.9 | Genome assembly |
| QUAST | 5.3.0 | Assembly assessment |
| MLST | 2.35.0 | Sequence typing |
| AMRFinderPlus | 4.2.7 | AMR identification |
| pandas | 3.1.1 | Data processing |
| Matplotlib | 3.11.2 | Visualization |
| Seaborn | 0.13.2 | Statistical visualization |
| Git | 2.43.0 | Version control |

**AMRFinderPlus database:** 2026-10-29.1

## ⚠️ Limitations

- **Small sample size:** Six selected isolates cannot represent the wider population of Pakistani *E. coli*.
- **Draft genome assemblies:** The assemblies may not resolve all genomic regions, plasmids, or mobile genetic elements.
- **Genotype–phenotype interpretation:** Detection of an AMR-associated gene or mutation does not necessarily establish gene expression or phenotypic resistance.
- **Exploratory comparison:** The manually curated genotype–phenotype mapping is descriptive, not a validated predictive model.
- **AST coverage:** Some detected resistance-associated determinants could not be evaluated because their corresponding antibiotics were not included in the AST panel.
- **Unresolved discrepancies:** Selected inconsistencies were reviewed using available MIC and sequence-match information, but their underlying mechanisms were not established.
- **Public-data limitations:** The analysis depends on the availability, quality, and metadata of publicly deposited sequencing and susceptibility records.

## 🔁 Reproducibility

The repository contains analysis scripts, processed summary data, tables, and figures documenting the main stages of the workflow.

Raw sequencing files, processed FASTQ files, genome assemblies, and execution logs are excluded from Git to keep the repository manageable.

The SRA and BioSample accessions listed above provide access to the corresponding public records. Software and AMRFinderPlus database versions are documented in this README.

## 📁 Repository Structure

```text
Ecoli-WGS-AMR-Profiling/
│
├── data/
│   ├── biosample_xml/
│   └── metadata and candidate datasets
│
├── scripts/
│   ├── 02_fetch_biosample_xml.sh
│   ├── 03_download_reads.sh
│   ├── 04_qc_assemble.sh
│   ├── 06_amrfinder.sh
│   ├── 07a_consolidate_amr.py
│   ├── 08_table2_amr_elements.py
│   ├── 09_check_mismatches.py
│   └── supporting scripts
│
├── results/
│   ├── amr/
│   ├── fastp/
│   ├── figures/
│   ├── mlst/
│   ├── multiqc/
│   ├── quast/
│   └── tables/
│
├── build_genotype_phenotype_comparison.py
├── build_isolate_characteristics_table.py
├── classify_amr_findings.py
├── plot_amr_presence_heatmap.py
├── plot_ast_heatmap.py
├── plot_genotype_phenotype_chart.py
└── README.md
```

## 📚 Data Sources and Acknowledgements

**Public databases**
- [NCBI Sequence Read Archive (SRA)](https://www.ncbi.nlm.nih.gov/sra)
- [NCBI BioSample](https://www.ncbi.nlm.nih.gov/biosample/)
- [NCBI AMRFinderPlus](https://www.ncbi.nlm.nih.gov/pathogens/antimicrobial-resistance/AMRFinder/)

**Source study**

Da Silva Duarte T, et al. *Mapping the resistance landscape: A large-scale study of polymyxin-resistant pathogens circulating in low- and middle-income countries.* Research Square, 2026.

[https://doi.org/10.21203/rs.3.rs-10465197/v1](https://doi.org/10.21203/rs.3.rs-10465197/v1)

This source is a preprint and has not been treated as a peer-reviewed publication.

The source study describes sequencing data deposited under BioProject [PRJNA1322038](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1322038) and reports antimicrobial susceptibility testing using VITEK2.

The original study used an earlier AMRFinderPlus version and database. This repository presents an independent reanalysis using AMRFinderPlus 4.2.7 and database 2026-10-29.1.

The source study describes sequencing performed at the Australian Genome Research Facility (AGRF), while the BioSample records contain University of Queensland sequencing-submission metadata. This repository does not independently resolve that metadata distinction.

## 👩‍💻 Author

**Bioinformatics portfolio project**

Research interests: Microbial genomics · Antimicrobial resistance · Whole-genome sequencing · Computational biology
