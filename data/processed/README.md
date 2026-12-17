# Processed Data

This directory stores intermediate datasets generated during the HTT variant prioritization workflow.

## Expected outputs

- Cleaned ClinVar missense variants
- Parsed protein variant information
- Filtered AlphaMissense predictions
- Multiple sequence alignment files
- Evolutionary conservation scores
- Integrated variant evidence

## Data handling

- Intermediate files are generated from the original raw datasets.
- Original raw data should not be overwritten.
- Large generated files are excluded from version control unless specifically selected for publication.
- Final analysis tables are stored in `results/tables/`.
