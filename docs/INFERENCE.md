# Real inference with private files

The supplied adapter supports checkpoints from the adapted paired notebooks: `model_state_dict`, `config`, and ordered `channels`. It does not silently guess older checkpoint layouts. The CNN architecture matches the paired notebook's `StandardCNN1D`; Shallow uses braindecode 0.7 with the saved options.

## Prepare files

Run an authorized reproduction notebook, or locate a compatible checkpoint from your own prior run. The training notebook records the model family, class order, architecture, channel order, protocol revision, and epoch fingerprint in each checkpoint.

With the repository on Python's import path, run this **inside the training runtime** after DATA and CHANNELS have been built:

```python
from eeg_demo import export_private_bundle
export_private_bundle(
    checkpoint='/your/private/run/Full_Brain_best.pt',
    x_test=DATA['test'][0],
    all_channels=CHANNELS,
    destination='/your/private/demo'
)
```

This writes `trials.npz` and `metadata.json`. Keep them and the checkpoint private. Copying metadata onto unrelated data does not make those data valid: this contract checks consistency, not independent authenticity.

## Predict

```python
from eeg_demo import infer
prediction = infer(
    checkpoint='/your/private/run/Full_Brain_best.pt',
    trials='/your/private/demo/trials.npz',
    metadata_path='/your/private/demo/metadata.json',
    task='Gender_Classification',  # or Subject_Identification
    family='Shallow',              # or CNN
    trial_index=0
)
print(prediction)
```

Inputs are float32 volts, shape `(trials, checkpoint_channels, 500)`, 250 Hz, session 5, using preprocessed FIF data and **no extra scaling**. The exporter reorders channels exactly as the checkpoint requires. The loader rejects task/model mismatch, wrong channel order, wrong checkpoint hash, wrong protocol/epoch fingerprint, nonfinite values, wrong shape, and out-of-range trial indices.

Only load your own trusted artifacts. PyTorch uses `weights_only=True` and NumPy uses `allow_pickle=False`; there is no unsafe fallback. Older unsupported checkpoints require deliberate conversion by their owner in a trusted environment.

The softmax scores are uncalibrated. Subject identification is closed-set: an unknown person still receives one of the trained class labels. No unknown-person detector is implemented here. Trial labels are not needed for demonstration inference, and single-trial predictions are not an accuracy estimate.

## What remains unverified

Real checkpoint loading and inference have not been executed here because trained weights, EEG trials and PyTorch were unavailable. Input validation is tested independently. Do not claim successful real inference until you have run the adapter on authorized artifacts and compared a saved trial prediction with the original training notebook.
