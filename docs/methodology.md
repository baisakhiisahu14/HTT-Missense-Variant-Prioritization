# Methodology

## 1. Study Overview

This project presents an explainable computational framework for prioritizing missense variants in the *HTT* gene associated with Huntington's disease. The framework integrates clinical variant annotations, protein-level pathogenicity predictions, and evolutionary conservation to assess the potential functional significance of HTT missense variants.

The workflow combines data collection, preprocessing, AlphaMissense annotation, multiple sequence alignment, conservation analysis, evidence integration, and computational prioritization.

## 2. ClinVar Data Collection and Preprocessing

HTT-associated genetic variants were obtained from the ClinVar database. The collected records were examined to identify missense single nucleotide variants relevant to the study.

The preprocessing workflow involved:

- Filtering records associated with the *HTT* gene.
- Retaining missense single nucleotide variants.
- Removing duplicate variant records using variation identifiers.
- Extracting protein-level amino acid substitutions.
- Separating clinically classified variants from variants of uncertain significance (VUS) and unclassified variants.

ClinVar annotations were used to understand the existing clinical classification landscape of the selected variants.

## 3. AlphaMissense Pathogenicity Analysis

AlphaMissense predictions were incorporated to evaluate the potential pathogenicity of HTT missense variants. Predictions were matched using the canonical human HTT protein accession P42858 and corresponding protein-level amino acid substitutions.

Where multiple AlphaMissense records corresponded to the same protein variant, the mean pathogenicity score was calculated to obtain a consolidated prediction.

The AlphaMissense scores were interpreted using the following thresholds:

| AlphaMissense Score | Classification |
|---|---|
| Below 0.34 | Likely benign |
| 0.34–0.564 | Ambiguous |
| Above 0.564 | Likely pathogenic |

These classifications were subsequently used as one of the evidence components in the computational prioritization framework.

## 4. Evolutionary Conservation Analysis

HTT protein sequences from selected species were retrieved from the UniProt database. Multiple sequence alignment was performed using MAFFT (Multiple Alignment using Fast Fourier Transform).

Evolutionary conservation was assessed using Shannon entropy, which measures amino acid variability at each aligned position.

**Shannon entropy:**

$$
H = -\sum_{i=1}^{k} p_i \log_2(p_i)
$$

where $p_i$ represents the frequency of the $i$-th amino acid at a given alignment position, and $k$ denotes the number of distinct amino acid types observed at that position.

**Normalized conservation score:**

$$
C = 1 - \frac{H}{\log_2(N)}
$$

where $H$ is the Shannon entropy and $N$ is the number of valid amino acid observations at that alignment position.

The conservation score ranges from 0 to 1, with values closer to 1 indicating higher evolutionary conservation and values closer to 0 indicating greater sequence variability.

Alignment gaps and ambiguous amino acid residues were excluded from the entropy calculation. Positions with fewer than two valid amino acid observations were classified as having insufficient conservation evidence.

The resulting conservation scores were mapped to their corresponding human HTT protein residue positions and integrated with AlphaMissense predictions for downstream computational variant prioritization.

## 5. Evidence Integration

The AlphaMissense predictions and evolutionary conservation scores were integrated to construct a combined evidence table for HTT missense variants.

AlphaMissense predictions were matched using protein-level variant identifiers, while conservation scores were mapped using the corresponding human HTT amino acid positions.

The integrated dataset contained variant-level information, AlphaMissense pathogenicity scores and classifications, conservation scores, and the number of sequences contributing to each conservation estimate.

This integration enabled the assessment of individual variants using complementary computational evidence.

## 6. Computational Variant Prioritization

A rule-based prioritization framework was developed by combining AlphaMissense classifications with evolutionary conservation scores.

A conservation threshold of 0.80 was used to distinguish highly conserved positions from comparatively variable positions.

Variants were assigned to four computational priority categories:

- **High Priority:** Variants classified as likely pathogenic by AlphaMissense and located at highly conserved positions.
- **Moderate Priority:** Variants classified as likely pathogenic regardless of conservation score, or variants with ambiguous AlphaMissense classification located at highly conserved positions.
- **Lower Priority:** Variants with sufficient conservation evidence that did not satisfy the high- or moderate-priority criteria.
- **Insufficient Conservation Evidence:** Variants mapped to positions supported by fewer than two valid amino acid observations.

The resulting categories represent computational prioritization levels and are not equivalent to clinical pathogenicity classifications.

## 7. Sensitivity Analysis

Sensitivity analysis was performed to examine how changes in the AlphaMissense and conservation thresholds affected the identification of high-priority variants.

Multiple threshold combinations were evaluated by varying the AlphaMissense score threshold and the conservation score threshold.

The number of high-priority variants obtained under each combination was recorded to assess the stability of the prioritization framework.

