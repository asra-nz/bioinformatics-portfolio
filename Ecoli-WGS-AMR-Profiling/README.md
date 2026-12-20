# 🧬 Genomic Characterization and Antimicrobial Resistance Profiling of Six Pakistani *E. coli* Isolates

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Field-Bioinformatics-2563EB?style=for-the-badge](https://img.shields.io/badge/Field-Bioinformatics-2563EB?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Focus-Antimicrobial_Resistance-DC2626?style=for-the-badge](https://img.shields.io/badge/Focus-Antimicrobial_Resistance-DC2626?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Approach-Whole_Genome_Sequencing-0D9488?style=for-the-badge](https://img.shields.io/badge/Approach-Whole_Genome_Sequencing-0D9488?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Organism-Escherichia_coli-7C3AED?style=for-the-badge](https://img.shields.io/badge/Organism-Escherichia_coli-7C3AED?style=for-the-badge)" />
\</p>

\<p align="center">
&#x20; \<a href="[https://www.python.org/](https://www.python.org/)">\<img src="[https://img.shields.io/badge/Python-3.13.18-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.13.18-3776AB?style=flat-square\&logo=python\&logoColor=white)" />\</a>
&#x20; \<a href="[https://github.com/OpenGene/fastp](https://github.com/OpenGene/fastp)">\<img src="[https://img.shields.io/badge/fastp-1.4.0-4C8CBF?style=flat-square](https://img.shields.io/badge/fastp-1.4.0-4C8CBF?style=flat-square)" />\</a>
&#x20; \<a href="[https://multiqc.info/](https://multiqc.info/)">\<img src="[https://img.shields.io/badge/MultiQC-1.35-6A5ACD?style=flat-square](https://img.shields.io/badge/MultiQC-1.35-6A5ACD?style=flat-square)" />\</a>
&#x20; \<a href="[https://github.com/voutcn/megahit](https://github.com/voutcn/megahit)">\<img src="[https://img.shields.io/badge/MEGAHIT-1.2.9-00897B?style=flat-square](https://img.shields.io/badge/MEGAHIT-1.2.9-00897B?style=flat-square)" />\</a>
&#x20; \<a href="[https://quast.sourceforge.net/](https://quast.sourceforge.net/)">\<img src="[https://img.shields.io/badge/QUAST-5.3.0-43A047?style=flat-square](https://img.shields.io/badge/QUAST-5.3.0-43A047?style=flat-square)" />\</a>
&#x20; \<a href="[https://github.com/tseemann/mlst](https://github.com/tseemann/mlst)">\<img src="[https://img.shields.io/badge/MLST-2.35.0-795548?style=flat-square](https://img.shields.io/badge/MLST-2.35.0-795548?style=flat-square)" />\</a>
&#x20; \<a href="[https://github.com/ncbi/amr](https://github.com/ncbi/amr)">\<img src="[https://img.shields.io/badge/AMRFinderPlus-4.2.7-C62828?style=flat-square](https://img.shields.io/badge/AMRFinderPlus-4.2.7-C62828?style=flat-square)" />\</a>
&#x20; \<a href="[https://www.ncbi.nlm.nih.gov/](https://www.ncbi.nlm.nih.gov/)">\<img src="[https://img.shields.io/badge/NCBI-Public_Data-2E7D32?style=flat-square](https://img.shields.io/badge/NCBI-Public_Data-2E7D32?style=flat-square)" />\</a>
\</p>

\<p align="center">
&#x20; \<a href="[https://github.com/asra-nz/bioinformatics-portfolio](https://github.com/asra-nz/bioinformatics-portfolio)">
&#x20;   \<img src="[https://img.shields.io/badge/Portfolio-GitHub-181717?style=flat-square&logo=github&logoColor=white](https://img.shields.io/badge/Portfolio-GitHub-181717?style=flat-square\&logo=github\&logoColor=white)" />
&#x20; \</a>
&#x20; \<img src="[https://img.shields.io/badge/Analysis-Exploratory-0891B2?style=flat-square](https://img.shields.io/badge/Analysis-Exploratory-0891B2?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Data-Publicly_Available-16A34A?style=flat-square](https://img.shields.io/badge/Data-Publicly_Available-16A34A?style=flat-square)" />
\</p>

---

## 🔬 Project Overview

Antimicrobial resistance (AMR) is a major public health challenge. Whole-genome sequencing (WGS) provides an opportunity to investigate genetic determinants associated with antimicrobial resistance in bacterial pathogens.

This project presents a WGS-based analysis of six publicly available *Escherichia coli* isolates from Pakistan. The workflow combines sequencing-read quality control, draft genome assembly, assembly assessment, multilocus sequence typing (MLST), AMR determinant identification, and genotype–phenotype analysis using reported antimicrobial susceptibility testing (AST) results.

**Research question:** How are resistance-associated genes and mutations distributed among the selected isolates, and how do these genomic findings relate to their reported antimicrobial susceptibility profiles?

> **Study scope:** This exploratory analysis includes six selected isolates and does not estimate AMR prevalence across Pakistan.

## 📌 Project at a Glance

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Isolates-6-2563EB?style=for-the-badge](https://img.shields.io/badge/Isolates-6-2563EB?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Genome_Assemblies-6-0D9488?style=for-the-badge](https://img.shields.io/badge/Genome_Assemblies-6-0D9488?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Sequence_Types-5-7C3AED?style=for-the-badge](https://img.shields.io/badge/Sequence_Types-5-7C3AED?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/AST_Antibiotics-14-DC2626?style=for-the-badge](https://img.shields.io/badge/AST_Antibiotics-14-DC2626?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/AMR_Findings-79-F59E0B?style=for-the-badge](https://img.shields.io/badge/AMR_Findings-79-F59E0B?style=for-the-badge)" />
\</p>

| Project component   | Summary                                               |
| ------------------- | ----------------------------------------------------- |
| Organism            | *Escherichia coli*                                    |
| Geographic focus    | Pakistan                                              |
| Dataset             | Publicly available sequencing and AST records         |
| Selected isolates   | 6                                                     |
| Sequencing approach | Whole-genome sequencing                               |
| Sequence typing     | Achtman MLST                                          |
| AMR identification  | AMRFinderPlus                                         |
| Phenotypic data     | Reported AST results                                  |
| Analysis type       | Exploratory genomic and genotype–phenotype assessment |

## 🎯 Key Findings

- All six isolates received perfect Achtman MLST assignments.
- Five distinct sequence types were identified.
- Ec-1010-PK and Ec-1013-PK shared ST167 and identical sets of 22 AMR-associated determinants.
- AMRFinderPlus identified 79 AMR-associated detections, representing 35 distinct genes and mutations.
- Five additional findings were associated with biocide/stress resistance.
- Both concordant and discordant examples were observed between genomic findings and reported AST results.
- Ec-1067-PK carried *bla*CTX-M-15 despite reported susceptibility to ceftazidime and cefepime. The discrepancy was documented, but its underlying mechanism was not determined.

## 🧫 Dataset and Isolate Selection

The broader source dataset contained 624 sequencing runs representing 624 unique BioSamples. An initial set of 54 Pakistani *E. coli* candidates was identified using available geographic and AST metadata.

A separate read-coverage and file-size screening evaluated 137 *E. coli* runs, of which 136 passed the screening criteria. Six isolates were selected for the final analysis.

| Isolate    | SRA accession | BioSample    | Achtman ST |
| ---------- | ------------- | ------------ | ---------: |
| Ec-1008-PK | SRR35795462   | SAMN51434424 |        609 |
| Ec-1010-PK | SRR35795964   | SAMN51434426 |        167 |
| Ec-1013-PK | SRR35795962   | SAMN51434428 |        167 |
| Ec-1048-PK | SRR35795880   | SAMN51434459 |         38 |
| Ec-1065-PK | SRR35795460   | SAMN51434470 |         10 |
| Ec-1067-PK | SRR35795458   | SAMN51434472 |        773 |

A subset of **600,000 paired-end read pairs per isolate** was analyzed.

The selected BioSample records contained collection metadata identifying NIBGE, Faisalabad, Pakistan, with a collection date of 2022-12-31 and hospital-associated human isolates.

## ⚙️ Bioinformatics Workflow

The analysis followed a structured workflow from public sequencing data retrieval to genomic characterization and interpretation.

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
    H --> J["Genomic and AST analysis"]
    I --> J
    J --> K["MIC and discordance review"]
    K --> L["Tables, figures and interpretation"]
```

### Tools Used

| Tool                   | Version      | Purpose                            |
| ---------------------- | ------------ | ---------------------------------- |
| Ubuntu                 | 24.04.4      | Operating environment              |
| Conda                  | 26.9.4       | Environment and package management |
| Python                 | 3.13.18      | Data processing and analysis       |
| fastp                  | 1.4.0        | Read quality control and trimming  |
| MultiQC                | 1.35         | QC report aggregation              |
| MEGAHIT                | 1.2.9        | Draft genome assembly              |
| QUAST                  | 5.3.0        | Assembly assessment                |
| MLST                   | 2.35.0       | Sequence typing                    |
| AMRFinderPlus          | 4.2.7        | AMR determinant identification     |
| AMRFinderPlus database | 2026-10-29.1 | AMR reference database             |
| pandas                 | 3.1.1        | Data processing                    |
| Matplotlib             | 3.11.2       | Visualization                      |
| Seaborn                | 0.13.2       | Statistical visualization          |
| Git                    | 2.43.0       | Version control                    |

**Assembly note:** Shovill and SKESA were explored during workflow development but could not be run successfully within the available computational memory. MEGAHIT was used for the final assemblies.

## 📊 Results and Analysis

### 1. Genome Assembly Characteristics

| Isolate    | Assembly length (bp) | Contigs | N50 (bp) | GC (%) |
| ---------- | -------------------: | ------: | -------: | -----: |
| Ec-1008-PK |            4,722,585 |     253 |   56,066 |  50.65 |
| Ec-1010-PK |            5,179,768 |     230 |  118,765 |  50.73 |
| Ec-1013-PK |            5,186,432 |     256 |  118,765 |  50.72 |
| Ec-1048-PK |            5,382,442 |     250 |  136,029 |  50.48 |
| Ec-1065-PK |            5,073,216 |     160 |  230,847 |  50.69 |
| Ec-1067-PK |            4,876,324 |     234 |   82,055 |  50.77 |

Ec-1065-PK had the highest N50 and lowest contig count among the six assemblies. These metrics describe assembly contiguity, not independently verified assembly accuracy or completeness.

📄 [View the complete isolate characteristics table](results/tables/Table1_Isolate_Characteristics.csv).

### 2. MLST Results

All six isolates received perfect Achtman scheme matches, representing five distinct sequence types.

| Isolate    | Achtman sequence type |
| ---------- | --------------------: |
| Ec-1008-PK |                 ST609 |
| Ec-1010-PK |                 ST167 |
| Ec-1013-PK |                 ST167 |
| Ec-1048-PK |                  ST38 |
| Ec-1065-PK |                  ST10 |
| Ec-1067-PK |                 ST773 |

Ec-1010-PK and Ec-1013-PK shared ST167 and identical MLST allele profiles. These observations do not independently establish close genomic relatedness or direct transmission.

### 3. AMR Determinant Identification

AMRFinderPlus 4.2.7, using database version 2026-10-29.1, reported:

| Finding category                            | Number |
| ------------------------------------------- | -----: |
| AMR-associated detections                   |     79 |
| Distinct AMR-associated genes and mutations |     35 |
| Biocide-associated findings                 |      5 |
| **Total findings**                          | **84** |

Examples of detected determinants included:

- **Beta-lactam resistance-associated genes:** *bla*CTX-M-15, *bla*TEM-1, *bla*OXA-1, *bla*NDM-5.
- **Fluoroquinolone-associated findings:** *gyrA* and *parC* mutations, *qnrS1*.
- **Aminoglycoside-associated genes:** *rmtB1*, *aadA2*, *aadA5*, \*aph(3'')-Ib, *aph(6)-Id*.
- **Other resistance-associated genes:** *tet(A)*, *tet(B)*, *sul1*, *sul2*, *dfrA* genes, *mph(A)*, *mrx(A)* and *erm(B)*.

The biocide-associated findings consisted of *qacE* and *qacEdelta1* and were excluded from the antibiotic-resistance determinant count.

Some findings require cautious interpretation. For example, *catB3* was reported as a partial match, and the functional effects of several detected mutations were not established.

### 4. Antimicrobial Susceptibility Testing

The AST analysis included 14 antibiotics:

`AMP · CRO · CAZ · FEP · CIP · GEN · TOB · AMK · MEM · IPM · ETP · SXT · TZP · PMB`

Across 84 isolate–antibiotic entries:

| AST category    | Results |
| --------------- | ------: |
| 🟢 Susceptible  |      44 |
| 🔴 Resistant    |      34 |
| 🟡 Intermediate |       4 |
| ⚪ Unreported    |       2 |
| **Total**       |  **84** |

### 5. Genotype–Phenotype Analysis

The genomic and AST analysis identified examples of:

- Resistant phenotypes with relevant genomic findings.
- Susceptible phenotypes in isolates carrying resistance-associated genes.
- Intermediate phenotypes with or without mapped genomic findings.
- AST results without a corresponding mapped genomic finding.

The genotype–phenotype mapping was manually curated and descriptive. It was not designed or validated as a predictive resistance model.

**Notable observation — Ec-1067-PK**

This isolate carried *bla*CTX-M-15 while showing susceptibility to ceftazidime (MIC 1) and cefepime (MIC 0.5). It was resistant to ceftriaxone (MIC >64).

The discrepancy was identified and documented, but its underlying biological mechanism was not determined.

High sequence coverage and identity support a sequence match; they do not independently demonstrate gene expression, functionality, or clinical resistance.

## 🖼️ Data Visualizations

The following figures summarize the main outputs of the analysis.

### 1. Antimicrobial Susceptibility Profile



*Figure 1. AST profiles of the six selected isolates across the 14-antibiotic panel.*

### 2. AMR Determinant Distribution



*Figure 2. Distribution of identified AMR-associated findings across the six isolates.*

### 3. Genotype–Phenotype Analysis



*Figure 3. Summary of categories used to analyze genomic findings against reported AST phenotypes.*

## ⚠️ Study Limitations

- **Small sample size:** Six selected isolates cannot represent the wider population of Pakistani *E. coli*.
- **Draft genome assemblies:** The assemblies may not resolve all genomic regions, plasmids, or mobile genetic elements.
- **Genotype–phenotype interpretation:** Detection of an AMR-associated gene or mutation does not necessarily establish gene expression or phenotypic resistance.
- **Exploratory analysis:** The manually curated genotype–phenotype mapping is descriptive, not a validated predictive model.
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

### Public Databases

- [NCBI Sequence Read Archive (SRA)](https://www.ncbi.nlm.nih.gov/sra)
- [NCBI BioSample](https://www.ncbi.nlm.nih.gov/biosample/)
- [NCBI AMRFinderPlus](https://www.ncbi.nlm.nih.gov/pathogens/antimicrobial-resistance/AMRFinder/)

### Source Study

Da Silva Duarte T, et al. *Mapping the resistance landscape: A Large-Scale Study of Polymyxin-Resistant Pathogens Circulating in Low- and Middle-Income Countries.* Research Square, 2026.

[https://doi.org/10.21203/rs.3.rs-10465197/v1](https://doi.org/10.21203/rs.3.rs-10465197/v1)

This source is a preprint and has not been treated as a peer-reviewed publication.

The source study describes sequencing data deposited under BioProject [PRJNA1322038](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1322038) and reports antimicrobial susceptibility testing using VITEK2.

The original study used an earlier AMRFinderPlus version and database. This repository presents an independent reanalysis using AMRFinderPlus 4.2.7 and database 2026-10-29.1.

The source study describes sequencing performed at the Australian Genome Research Facility (AGRF), while the BioSample records contain University of Queensland sequencing-submission metadata. This repository does not independently resolve that metadata distinction.

---

## 👩‍💻 Author

**Bioinformatics Portfolio Project**

\<p>   \<a href="[https://github.com/asra-nz](https://github.com/asra-nz)">     \<img src="[https://img.shields.io/badge/GitHub-asra--nz-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-asra--nz-181717?style=for-the-badge\&logo=github\&logoColor=white)" />   \</a>   \<a href="[https://github.com/asra-nz/bioinformatics-portfolio](https://github.com/asra-nz/bioinformatics-portfolio)">     \<img src="[https://img.shields.io/badge/Portfolio-Bioinformatics-2563EB?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/Portfolio-Bioinformatics-2563EB?style=for-the-badge\&logo=github\&logoColor=white)" />   \</a> \</p>

**Research Interests**

\<p>
&#x20; \<img src="[https://img.shields.io/badge/Microbial_Genomics-0D9488?style=flat-square](https://img.shields.io/badge/Microbial_Genomics-0D9488?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Antimicrobial_Resistance-DC2626?style=flat-square](https://img.shields.io/badge/Antimicrobial_Resistance-DC2626?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Whole_Genome_Sequencing-2563EB?style=flat-square](https://img.shields.io/badge/Whole_Genome_Sequencing-2563EB?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Computational_Biology-7C3AED?style=flat-square](https://img.shields.io/badge/Computational_Biology-7C3AED?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/NGS_Analysis-0891B2?style=flat-square](https://img.shields.io/badge/NGS_Analysis-0891B2?style=flat-square)" />
\</p>

