# EEG · Identity & Patterns

### Investigating EEG Brain Signals and Deeply Analyzing Human Identity

A CEN 493 graduation project comparing a custom temporal CNN and ShallowFBCSPNet for EEG-based subject identification and source-defined gender classification. Explore full-brain, lobe, and left/right channel groups with explicit evidence provenance.

![Verified report comparison](assets/full_brain_comparison.png)

**Start here:** [Colab demo notebook](notebooks/EEG_Demo.ipynb) · [Evidence audit](docs/EVIDENCE.md) · [Private inference](docs/INFERENCE.md) · [Reproduction guide](docs/REPRODUCIBILITY.md)

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/FHD-8/eeg-graduation-project/blob/main/notebooks/EEG_Demo.ipynb)

## What you can try

| Experience | Available now | What it means |
|---|---|---|
| Explore report results | Yes, no EEG files needed | Verified transcription of 48 report summary rows |
| Inspect training runs | Yes, with provenance warning | 480 historical CSV records; aggregates cross-checked against report |
| Select task, model and EEG trial | Yes, when private artifacts are supplied | Real PyTorch inference; no bundled weights or trial data |
| Reproduce six experiments | Adapted Colab notebooks supplied | Requires authorized FIF data, participant metadata, compute and dependency installation |

**No training or real EEG inference was rerun for this release.** The original executed paired notebooks, checkpoints, and EEG recordings were not available locally. An empty prediction is never replaced with a simulated one. See [validation status](docs/VALIDATION.md).

## Report highlights

Mean session-5 test accuracy over ten runs, transcribed from Appendix C of the available `CEN493_Report_v5_Updated.pdf`:

| Full-brain task | ShallowFBCSPNet | Custom CNN |
|---|---:|---:|
| Gender classification | 99.61% | 99.79% |
| Subject identification | 98.48% | 94.72% |

These are within-cohort, across-session results: training sessions 1–3, validation session 4, test session 5. The same participants appear across splits. They **do not establish generalization to new people**, clinical utility, or deployment readiness. Ten seeds reuse the same test trials; they are not ten independent populations. The early eight-person notebook results use different cohorts and channel mappings and are not pooled with the all-11 report comparison.

## Run in Google Colab

1. Open [Google Colab](https://colab.research.google.com/), choose **File → Upload notebook**, and upload `notebooks/EEG_Demo.ipynb`.
2. Run the setup cell, then upload the supplied repository ZIP when prompted. No GitHub account is required for this route.
3. Use the task, experiment, model and region controls to explore historical evidence.
4. For actual prediction, follow the separate private-inference cells. Provide your own trusted checkpoint and matching trial bundle. Leave private outputs unshared.

The notebook checks ZIP paths before extraction. Never upload raw data to the public GitHub repository.

## Run the optional Streamlit app

Use Python 3.12 in a fresh environment:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The results browser requires no weights. For private inference, additionally install `requirements-inference.txt`. Dependency ranges are compatibility targets, not a fully tested lockfile. Record your actual runtime with `python -m pip freeze` after a successful installation.

For an optional public results app, deploy `app.py` from this repository using [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app). Publish only this sanitized repository. The inference panel is intended for a private runtime and no participant upload widget is provided. No live hosted app is claimed by this release.

## Repository guide

```text
app.py                      Optional interactive results browser
eeg_demo.py                 Strict private inference and export helpers
notebooks/EEG_Demo.ipynb     Presentation-friendly Colab entry point
notebooks/reproduce/        Six adapted paired training notebooks
results/                    Public aggregates and provenance-tagged evidence
assets/                     Rebuilt figures from verified report values
docs/                       Audit, protocol, data handling, citations, demo script
tests/                      Evidence and input-contract checks
```

## Responsible interpretation and attribution

EEG is biometric information. This repository contains no raw recordings, participant attribute table, trained weights, student numbers, credentials, or full report. The dataset's redistribution terms and participant consent have not been independently established; obtain data from its authors under applicable terms. The source-defined binary labels are an experimental annotation, not a claim that EEG determines a person's gender identity.

Upstream dataset and benchmark: **Cueless EEG Imagined Speech for Subject Identification: Dataset and Benchmarks**, Derakhshesh et al., 2025, [DOI: 10.1109/TBIOM.2025.3634273](https://doi.org/10.1109/TBIOM.2025.3634273). This team did not collect or create the upstream dataset. See [attribution and license boundaries](docs/ATTRIBUTION.md) and [privacy](docs/DATA_PRIVACY.md). Project reuse rights remain reserved pending the team's license decision.

## Team

Mohammed Saleh Alshehri · Fahad Obaid Alassadi · Abdullah Ibrahim Alfawaz  
Advisor: Prof. Yousef A. Alotaibi  
College of Computer and Information Sciences, Computer Engineering Department · CEN 493

Names and project title follow the report cover; student identifiers are omitted.
