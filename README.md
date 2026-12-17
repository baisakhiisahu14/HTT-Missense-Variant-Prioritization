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

### 1. Variant Collection and Preprocessing
ClinVar records were filtered, cleaned, deduplicated and mapped to a common HTT reference protein sequence of 3,142 amino acids.

### 2. AlphaMissense Analysis
AlphaMissense scores were integrated and grouped using the published thresholds:

| Classification | Score |
|---|---|
| Likely Benign | < 0.34 |
| Ambiguous | 0.34–0.564 |
| Likely Pathogenic | > 0.564 |

### 3. Evolutionary Conservation
Huntingtin protein sequences from human, mouse, rat and Takifugu were aligned using MAFFT.

Normalized Shannon entropy was used to estimate residue-level conservation.

### 4. Variant Prioritization
AlphaMissense predictions and conservation evidence were combined using a transparent decision framework to assign computational priority categories.

### 5. Sensitivity Analysis
Alternative thresholds, sequence requirements and alignment settings were examined to evaluate the stability of the prioritization results.

## Key Findings

| Analysis | Result |
|---|---:|
| Initial ClinVar records | 303 |
| Unique HTT missense variants | 302 |
| AlphaMissense matched variants | 302 |
| Variants with conservation scores | 301 |
| ClinVar VUS variants | 242 (80.13%) |
| AlphaMissense likely benign | 221 |
| AlphaMissense ambiguous | 30 |
| AlphaMissense likely pathogenic | 51 |
| High-priority variants | 48 |
| Moderate-priority variants | 31 |
| Lower-priority variants | 222 |

Sensitivity analysis produced between 34 and 59 high-priority candidates across the tested configurations.
