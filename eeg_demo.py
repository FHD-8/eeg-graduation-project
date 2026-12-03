"""Evidence browser and private checkpoint inference. No network or implicit downloads."""
from pathlib import Path
import json
import hashlib
import numpy as np

ROOT = Path(__file__).resolve().parent

def results():
    return json.loads((ROOT / 'results/report_summary.json').read_text())

def validate_trial_bundle(x, metadata, config, channels, checkpoint_sha256):
    if x.ndim != 3 or len(x) == 0 or x.shape[1:] != (len(channels), 500):
        raise ValueError('Expected nonempty trials x checkpoint channels x 500 samples.')
    if x.dtype != np.float32 or not np.isfinite(x).all():
        raise ValueError('Trials must be finite float32 values.')
    expected = {'channels': channels, 'sample_rate': 250, 'units': 'V',
                'preprocessing': 'preprocessed_fif_no_additional_scaling',
                'checkpoint_sha256': checkpoint_sha256,
                'task': config['task'], 'protocol_revision': config['revision'],
                'epochs_sha256': config['epochs_sha256']}
    for key, value in expected.items():
        if metadata.get(key) != value:
            raise ValueError(f'Trial/checkpoint mismatch: {key}. Re-export using the supplied helper.')
    if metadata.get('session') != 5:
        raise ValueError('The demo expects private session-5 trials.')
    return x

def build_model(config, n_channels):
    import torch
    family = config['model']
    options = dict(config['architectures'][family])
    if family == 'Shallow':
        from braindecode.models import ShallowFBCSPNet
        return ShallowFBCSPNet(in_chans=n_channels, **options)
    if family != 'CNN':
        raise ValueError('Unsupported model family.')

    class StandardCNN1D(torch.nn.Module):
        def __init__(self, n_channels, n_classes, input_window_samples,
                     filters, kernels, pool, adaptive_bins, hidden, dropout, batchnorm_eps):
            super().__init__()
            self.n_channels, self.n_times = n_channels, input_window_samples
            blocks, previous = [], n_channels
            for width, kernel in zip(filters, kernels):
                blocks.extend([torch.nn.Conv1d(previous, width, kernel, padding=kernel//2, bias=False),
                               torch.nn.BatchNorm1d(width, eps=batchnorm_eps),
                               torch.nn.ReLU(), torch.nn.MaxPool1d(pool)])
                previous = width
            self.features = torch.nn.Sequential(*blocks)
            self.classifier = torch.nn.Sequential(
                torch.nn.AdaptiveAvgPool1d(adaptive_bins), torch.nn.Flatten(),
                torch.nn.Linear(previous*adaptive_bins, hidden), torch.nn.ReLU(),
                torch.nn.Dropout(dropout), torch.nn.Linear(hidden, n_classes))

        def forward(self, x):
            return self.classifier(self.features(x))

    return StandardCNN1D(n_channels=n_channels, **options)

def infer(checkpoint, trials, metadata_path, task, family, trial_index):
    """Only use checkpoints you own/trust. weights_only never falls back to pickle."""
    checkpoint, trials = Path(checkpoint), Path(trials)
    if not checkpoint.is_file() or not trials.is_file() or not Path(metadata_path).is_file():
        raise FileNotFoundError('Private weights, trials.npz and metadata.json are required. No prediction was made.')
    import torch
    saved = torch.load(checkpoint, map_location='cpu', weights_only=True)
    config, channels = saved['config'], saved['channels']
    if config['task'] != task or config['model'] != family:
        raise ValueError('Selected task/model does not match checkpoint.')
    metadata = json.loads(Path(metadata_path).read_text())
    with np.load(trials, allow_pickle=False) as bundle:
        x = bundle['X']
    digest = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    validate_trial_bundle(x, metadata, config, channels, digest)
    if not isinstance(trial_index, int) or not 0 <= trial_index < len(x):
        raise ValueError(f'Trial index must be 0 to {len(x)-1}.')
    model = build_model(config, len(channels))
    model.load_state_dict(saved['model_state_dict'], strict=True)
    model.eval()
    with torch.inference_mode():
        scores = model(torch.from_numpy(x[trial_index:trial_index+1]))
    if scores.shape != (1, len(config['classes'])) or not torch.isfinite(scores).all():
        raise ValueError('Unexpected/nonfinite model output.')
    probability = torch.softmax(scores, dim=1)[0].numpy()
    return {'class': config['classes'][int(probability.argmax())],
            'classes': config['classes'], 'scores': probability.tolist(),
            'trial_index': trial_index, 'channels': channels,
            'notice': 'Fresh private inference. Scores are not calibrated certainty. Closed-set identity cannot recognize unknown people.'}

def export_private_bundle(checkpoint, x_test, all_channels, destination):
    """Call with DATA['test'][0] and CHANNELS from a supplied reproduction notebook."""
    import torch
    checkpoint, destination = Path(checkpoint), Path(destination)
    saved = torch.load(checkpoint, map_location='cpu', weights_only=True)
    config, channels = saved['config'], saved['channels']
    indices = [all_channels.index(c) for c in channels]
    x = np.asarray(x_test[:, indices, :], dtype=np.float32)
    metadata = {'channels': channels, 'sample_rate': 250, 'units': 'V', 'session': 5,
                'preprocessing': 'preprocessed_fif_no_additional_scaling',
                'checkpoint_sha256': hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
                'task': config['task'], 'protocol_revision': config['revision'],
                'epochs_sha256': config['epochs_sha256']}
    validate_trial_bundle(x, metadata, config, channels, metadata['checkpoint_sha256'])
    destination.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(destination/'trials.npz', X=x)
    (destination/'metadata.json').write_text(json.dumps(metadata, indent=2))
    return destination
