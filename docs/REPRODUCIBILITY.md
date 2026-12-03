# Reproduction protocol

## Two distinct goals

The report figures and aggregate arithmetic can be reproduced without EEG. Model training requires private data and substantial compute. Reproducing the code does not guarantee bit-identical results across GPU/software versions.

## Six paired notebooks

| Prefix | Task | Channel experiment |
|---|---|---|
| 01 | Gender classification | Four lobes plus central comparison |
| 02 | Subject identification | Four lobes plus central comparison |
| 03 | Gender classification | Full brain |
| 04 | Gender classification | Left/right frontal, parietal, temporal |
| 05 | Subject identification | Left/right groups; supplementary occipital |
| 06 | Subject identification | Full brain |

Open the relevant notebook in Colab, run its dependency installation, restart the runtime if necessary, mount your own Drive, and set `BASE` to your authorized `Dataset/derivatives/preprocessed_eeg` directory. Data are expected at `sub-XX/ses-YY/eeg/sub-XX_ses-YY_eeg.fif`. Never commit that directory.

Gender notebooks now require a private `Dataset/participants.tsv` with `participant_id` and `sex` or `gender`. Accepted source values are m/male/f/female. Obtain these labels from an authorized source; do not infer them from participant numbers. This replaces an unverified hard-coded mapping in the earlier notebooks. If authorized metadata differ, document a new protocol rather than claiming an exact historical reproduction.

## Fixed protocol

- All 11 reference participants; session-separated split: 1–3 train, 4 validation, 5 test.
- Expected epoch counts: 3,155 training, 540 validation, 532 testing. Count mismatches stop execution for investigation.
- 30 named EEG channels, 250 Hz; annotation-aligned 500-sample windows from 0 to 1.996 seconds, no baseline correction. The code preserves volts and adds no normalization.
- Event names: backward, forward, left, right, stop. These index imagined-speech trials; the model targets identity or the source-defined demographic class, not word recognition.
- Duplicate epochs, missing files, wrong sample rates, bad channels and unexpected annotations cause validation failures.
- Custom CNN: temporal convolution blocks 32/64/128 filters, kernels 7/5/3, batch normalization, ReLU, max pooling; adaptive pooling to 8 bins; hidden layer 64, dropout 0.5.
- ShallowFBCSPNet: 40 temporal and spatial filters; temporal length 25, mean-pooling length 75/stride 15, automatic final convolution, batch normalization, dropout 0.5.
- AdamW, learning rate 0.001, weight decay 0.01; batch 64; maximum 40 epochs; patience 7. CNN uses cross entropy; Shallow uses negative log likelihood. Gender class weighting is computed from training labels.
- Select the checkpoint by validation balanced accuracy; select a best lobe using session 4, not the highest session-5 score. Central is supplemental.
- Ten paired random seeds are generated and persisted by the source workflow. Reusing a batch preserves its seeds; a new batch is a new experiment. To reproduce historical seeds, use the per-experiment seed list in `historical_runs.json` and deliberately configure the seed manifest before training.

## Environment

Target Python 3.12. See `requirements-inference.txt`; original paired notebooks explicitly pin braindecode 0.7 and skorch 1.3.1. The historical complete environment was not available, so no fully resolved environment lock is claimed. Colab may change preinstalled versions: restart after installation and preserve `pip freeze`, GPU information, protocol.json and run seeds privately with your run.

## Adaptations made for sharing

Notebook outputs and execution metadata were cleared; student numbers and participant attribute mappings are not bundled. Gender labels now come from private metadata. Checkpoint loads use `weights_only=True`. The early legacy notebooks are referenced by hashes and evidence extracts rather than redistributed with Drive listings or participant details. Training exports can contain per-participant predictions and private protocol metadata: do not upload the generated result ZIP wholesale.

Run `python -m unittest discover -s tests -v` for public evidence and input-contract checks. Plot rebuilding is provided in `scripts/make_figures.py`.
