# Methodology

## 1. Study Overview

This project develops an explainable computational framework for prioritizing missense variants in the HTT gene associated with Huntington's disease.

The framework integrates clinical annotation, protein-level pathogenicity predictions, and evolutionary conservation.

## 2. ClinVar Data Collection

HTT-associated missense variants are collected from ClinVar.

The dataset is processed to:
- Retain relevant HTT variants.
- Identify missense single nucleotide variants.
- Remove duplicate records.
- Extract protein-level amino acid substitutions.
- Separate classified variants from variants of uncertain significance.

## 3. AlphaMissense Analysis

AlphaMissense pathogenicity predictions are integrated using the canonical human HTT protein accession P42858.

Protein variants are matched using their amino acid substitutions.

The score interpretation follows these thresholds:

| Score | Classification |
|---|---|
| Below 0.34 | Likely benign |
| 0.34–0.564 | Ambiguous |
| Above 0.564 | Likely pathogenic |

Multiple matching records for a protein variant are consolidated using the mean pathogenicity score.

## 4. Evolutionary Conservation Analysis

HTT protein sequences from selected species are retrieved from UniProt.

Multiple sequence alignment is performed using MAFFT.

Conservation is estimated using Shannon entropy:

\[
H=-\sum_i p_i\log_2(p_i)
\]

Normalized conservation is calculated as:

\[
C=1-\frac{H}{\log_2(N)}
\]

where \(N\) represents the number of valid amino acid observations at an aligned position.

Positions with fewer than two contributing sequences are treated as having insufficient conservation evidence.

## 5. Evidence Integration

AlphaMissense predictions are integrated with evolutionary conservation scores using the corresponding protein variant and human HTT residue position.

## 6. Computational Prioritization

Variants are assigned computational priority categories:

- **High:** Likely pathogenic AlphaMissense classification and high conservation.
- **Moderate:** Likely pathogenic AlphaMissense classification, or ambiguous classification combined with high conservation.
- **Lower:** Other combinations with sufficient conservation evidence.
- **Insufficient conservation evidence:** Fewer than two sequences support the corresponding position.

The conservation threshold used is 0.80.

## 7. Sensitivity Analysis

Sensitivity analysis evaluates the effect of varying AlphaMissense and conservation thresholds on the number of high-priority variants.

## 8. Interpretation and Limitations

The framework provides computational prioritization rather than definitive clinical classification.

Limitations include:
- Dependence on existing computational predictions.
- Limited species representation in the conservation analysis.
- Potential correlation between prediction and conservation evidence.
- Lack of experimental validation.
- Limited availability of reliably classified HTT variants for independent validation.
