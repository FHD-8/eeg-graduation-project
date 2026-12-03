# Data and publication boundaries

The public package contains aggregate metrics, generated plots, code, and documentation. It excludes the full report (which includes student identifiers), original notebook output dumps (which include Drive listings), participant attribute mappings, EEG data, checkpoints, secrets, and trial-level identity predictions.

EEG and identity labels can be identifying even when names are removed. A checkpoint can also leak training information. Neither pseudonymous labels nor a .gitignore file alone establish permission to publish.

Obtain dataset access through its authors and review their current terms, consent and institutional rules before using or distributing it. No dataset license is asserted here. The upstream code repository's MIT license does not automatically license recordings or participant attributes.

Run sensitive inference locally or in an appropriately authorized private Colab runtime. Mount only your own Drive and avoid sharing outputs. Generated training result ZIPs include per-subject information and must not be uploaded as public artifacts. Use only the curated `results/` folder for this release.

Before a future release: review `git status`, inspect staged files, clear notebook outputs, and check that no `private/`, `participants.tsv`, raw recordings, credentials or checkpoint files are staged. If sensitive files were ever committed, deleting them in a new commit does not remove their history.

This is a research demonstration. Do not use it for access control, clinical decisions, covert identification or demographic profiling. The binary demographic labels follow the source experiment and are not an assessment of gender identity.
