# Evidence audit

## Inputs actually inspected

Four original notebooks in the project's read-only sources were inspected as JSON, including code and saved outputs: `Gender_mod.ipynb`, `Lobe_Gender_Classification.ipynb`, `EEG_Subject_Identification_4_Lobes_Colab_(2).ipynb`, and `eeg_data (1).ipynb`.

The exact requested `CEN493_Report_v5.pdf` filename was absent. The available `CEN493_Report_v5_Updated.pdf` (68 pages) was used, with Appendix C visually inspected and its text extracted. No assumption is made that it is byte-identical to the requested filename. File SHA-256 hashes are recorded in `source_manifest.json`.

The referenced chat could not be expanded because a read-thread tool was not exposed. This release relies on the supplied request and actual workspace files.

## Evidence levels

| File | Verification | Limit |
|---|---|---|
| `results/report_summary.json` / CSV | 48 rows transcribed from report Appendix C, Tables C1–C6 | Report transcription, not a fresh experiment |
| `results/historical_runs.json` | 480 retained records; accuracy recalculated as correct/n_test; every ten-run best/worst/mean matches the report within 0.006 percentage points | Derived CSV from earlier workspace work; original executed paired notebooks unavailable |
| `results/original_notebook_evidence.json` | Direct inspection of specified zero-based notebook cells and saved outputs | Historical outputs; not rerun |
| `notebooks/reproduce/` | Adapted existing paired code, outputs cleared, metadata mapping removed | Training not executed in this environment |

The historical CSV contains 500 rows. Twenty supplementary identity/Occipital rows are omitted because Appendix C's experiment 05 comparison contains only left/right regions. This is an explicit scope restriction, not removal of failed runs.

## Findings that change interpretation

- `Gender_mod.ipynb`, cell 17: stored confusion matrix `[[193,1],[0,193]]`, 386/387 correct = 99.7416%. This is a separate eight-participant experiment, not the report's all-11 comparison.
- `Lobe_Gender_Classification.ipynb`, cell 2: saved regional results include a 100% frontal score. The code selects indices using an assumed channel-name list that does not match the saved FIF channel list. Treat these as historical index-defined groups until corrected; do not claim anatomical localization.
- The same notebook, cell 4: new-participant testing contains 145 male trials and no female trials. It cannot establish two-class generalization. Its frontal accuracy is 61.38%, not the 100% same-cohort result.
- The identification notebook has multiple successive experiments, including an ensemble and open-set threshold exploration. Their outputs are not interchangeable with the six paired report experiments.
- The current paired notebooks have no saved outputs. Their hashes do not establish the provenance of the earlier executed notebooks referenced by the historical CSV. We verify the report and arithmetic without claiming a full chain to model execution.
- Corrected paired code uses channel names and preserves explicitly overlapping F7/F8 membership in frontal and temporal groups. Regional comparisons are not independent disjoint brain regions.

No subject-level predictions or learned weights are distributed. Error bars in the regenerated plots describe variation over repeated training seeds, not a population confidence interval. No statistical significance claim is made.
