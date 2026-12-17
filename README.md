# An Explainable Computational Framework for Pathogenicity Prioritization of Missense Variants in the HTT Gene

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Bioinformatics](https://img.shields.io/badge/Field-Bioinformatics-purple)
![Status](https://img.shields.io/badge/Project-Research%20Project-success)

## Overview

Huntington's disease (HD) is an inherited neurodegenerative disorder primarily associated with CAG repeat expansion in the HTT gene. However, the functional significance of other HTT missense variants remains insufficiently understood, with many recorded as variants of uncertain significance (VUS).

This project develops an explainable, rule-based computational framework to prioritize HTT missense variants by integrating:

- Clinical annotations from ClinVar.
- Pathogenicity predictions from AlphaMissense.
- Evolutionary conservation derived from multiple sequence alignment.
- Normalized Shannon entropy.
- Transparent, rule-based variant prioritization.

The objective is to identify computationally interesting variants for further investigation, not to establish clinical pathogenicity.

## Research Objectives

1. Collect and curate HTT missense variants from ClinVar.
2. Normalize variant positions to a common reference protein sequence.
3. Integrate AlphaMissense pathogenicity predictions.
4. Estimate evolutionary conservation using MAFFT and Shannon entropy.
5. Develop an explainable evidence-integration framework.
6. Evaluate prioritization stability through sensitivity analysis.

## Methodology

The computational workflow consists of:

1. ClinVar data collection and preprocessing.
2. Protein-level variant extraction and mapping.
3. AlphaMissense pathogenicity annotation.
4. HTT protein sequence retrieval from UniProt.
5. Multiple sequence alignment using MAFFT.
6. Evolutionary conservation analysis using Shannon entropy.
7. Integration of pathogenicity and conservation evidence.
8. Rule-based computational prioritization.
9. Sensitivity analysis and candidate ranking.

## Computational Tools

| Tool / Library | Application |
|---|---|
| Python | Computational analysis |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Biopython | Protein sequence analysis |
| MAFFT | Multiple sequence alignment |
| AlphaMissense | Pathogenicity prediction |
| UniProt | Protein sequence retrieval |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

## Repository Structure

```text
HTT-Missense-Variant-Prioritization/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── methodology.md
│   ├── data_dictionary.md
│   └── reproducibility.md
│
├── results/
│   ├── figures/
│   └── tables/
│
├── src/
│   ├── alphamissense/
│   ├── conservation/
│   ├── data_processing/
│   ├── integration/
│   ├── prioritization/
│   ├── results/
│   ├── visualization/
│   ├── config.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

## Prioritization Framework

Variants are categorized into four computational priority levels:

| Category | Interpretation |
|---|---|
| High | Likely pathogenic AlphaMissense classification and high conservation |
| Moderate | Likely pathogenic prediction or ambiguous prediction with high conservation |
| Lower | Other combinations with sufficient conservation evidence |
| Insufficient Conservation Evidence | Fewer than two valid sequence observations |

## Scientific Disclaimer

The prioritization framework provides computational evidence and does not establish clinical pathogenicity.

AlphaMissense predictions and evolutionary conservation scores should not be interpreted as substitutes for experimental validation or clinical assessment.

## Documentation

- [Methodology](docs/methodology.md)
- [Data Dictionary](docs/data_dictionary.md)
- [Reproducibility](docs/reproducibility.md)

## Author

**Baisakhi Sahu**

B.Tech Bioinformatics  
Jaypee University of Information Technology

[LinkedIn](https://www.linkedin.com/in/baisakhisahu/)

---

This repository is an academic computational research project.

Sensitivity analysis produced between 34 and 59 high-priority candidates across the tested configurations.
