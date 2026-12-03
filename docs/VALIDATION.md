# Release validation

## Results verification

- All 48 summary rows match the available report's Appendix C, Tables C1–C6. `scripts/audit_report.py` independently re-extracted and checked them from the PDF.
- For all 48 configurations, ten retained historical run records reproduce the report's minimum, maximum and mean to its two-decimal precision (tolerance 0.006 percentage points).
- The original gender notebook's 386/387 result was recalculated from its saved confusion matrix.
- Two regenerated plots were visually inspected. Their source values and regeneration script are included.

## Notebook and input checks

- Six unittest cases passed: report aggregates, original confusion matrix, cleared outputs/code syntax, valid input contract, metadata mismatch rejection, and malformed/nonfinite array rejection.
- All seven notebooks passed nbformat schema validation. Outputs and execution counts are cleared.
- The self-contained Colab viewer's Python cells were executed locally; task, experiment, region and model controls were exercised. This found and fixed empty initial dropdown selections.
- The actual Colab cloud runtime, Google Drive mounting and ZIP-upload browser flow were not exercised here.

## Streamlit check

The app's Python syntax was checked. An attempted Streamlit runtime test was blocked by the host's application-control policy when loading a newly installed pandas native module. A successful browser or Streamlit runtime test is therefore **not claimed**. Use a fresh environment and the supplied requirements before deployment.

## Model check

No real model training or EEG inference was performed: private checkpoint weights and EEG samples were not available. PyTorch model execution is not covered by the six passing tests. Structural test arrays contain zeros solely to test rejection/validation logic; they are not displayed as EEG and never produce claimed predictions.

## Publication review

Only the curated repository folder is intended for upload. Raw EEG, checkpoints, participant attribute mappings, student identifiers, original notebook output dumps, full PDF and credentials are excluded. Notebook source was scanned for common secret patterns and known student identifiers. Such a scan supplements, rather than proves, the privacy review.

The deployment option is Streamlit; no hosted app URL is asserted. The GitHub repository and the Colab launch link are separate from a live Streamlit deployment.
