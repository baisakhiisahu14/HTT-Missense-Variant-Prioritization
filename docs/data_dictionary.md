# Data Dictionary

This document describes the key variables used in the HTT missense variant prioritization workflow.

## 1. Variant Information

| Column | Description |
|---|---|
| VariationID | ClinVar identifier assigned to a genetic variant |
| Name | Variant description provided by ClinVar |
| Protein change | Amino acid substitution associated with the variant |
| Reference_AA | Original amino acid |
| Position | Amino acid position in the HTT protein |
| Alternate_AA | Substituted amino acid |
| Variant_ID | Protein-level variant identifier |

## 2. AlphaMissense Features

| Column | Description |
|---|---|
| uniprot_id | UniProt accession of the reference protein |
| protein_variant | Protein-level variant identifier used for matching |
| am_pathogenicity | AlphaMissense pathogenicity score |
| AlphaMissense_Classification | Classification derived from the AlphaMissense score |

## 3. Evolutionary Conservation Features

| Column | Description |
|---|---|
| Human_Position | Position in the human HTT protein |
| Human_AA | Human reference amino acid |
| Number_of_Sequences | Number of valid amino acid observations |
| Shannon_Entropy | Measure of amino acid variability |
| Conservation_Score | Normalized evolutionary conservation score |

## 4. Prioritization Output

| Column | Description |
|---|---|
| Final_Priority | Final computational priority category |

Possible priority categories:

- High
- Moderate
- Lower
- Insufficient conservation evidence

## 5. Interpretation

AlphaMissense scores and evolutionary conservation scores represent computational evidence. The final priority categories indicate candidates for further investigation and should not be interpreted as clinically confirmed pathogenicity classifications.
