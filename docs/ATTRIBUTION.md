# Attribution and license boundaries

## Graduation project

Title and team names follow the available report cover. Original project files remain read-only and are not redistributed wholesale. Their hashes and the code lineage are listed in `source_manifest.json`. The six reproduction notebooks adapt existing paired notebooks in the project workspace; the private inference CNN mirrors their model definition. The demo, input checks, plots and documentation are new packaging work.

No project-wide open-source permission has been inferred from the request to publish. `LICENSE` reserves project reuse rights until the team and institution select a license they have authority to grant. This does not remove or replace third-party license obligations.

## Dataset and benchmark authors

Ali Derakhshesh, Zahra Dehghanian, Reza Ebrahimpour, and Hamid R. Rabiee. *Cueless EEG Imagined Speech for Subject Identification: Dataset and Benchmarks*. IEEE Transactions on Biometrics, Behavior, and Identity Science, 2025. [DOI](https://doi.org/10.1109/TBIOM.2025.3634273).

- [Upstream code and citation](https://github.com/Alidr79/cueless_EEG_subject_identification)
- [Dataset source](https://huggingface.co/datasets/Alidr79/cueless_EEG_subject_identification)

The upstream code repository identifies an MIT license. No upstream source files are vendored here. Dataset redistribution permission was not verified; data and original participant records are not bundled. Cite the upstream authors when discussing the dataset, not only the graduation team.

## Software

Dependencies are installed separately, not vendored. Preserve each package's license when redistributing it. ShallowFBCSPNet is provided by [Braindecode](https://braindecode.org/) and builds on the work of Schirrmeister et al., *Deep learning with convolutional neural networks for EEG decoding and visualization*, Human Brain Mapping (2017), [DOI](https://doi.org/10.1002/hbm.23730). PyTorch, MNE-Python, NumPy, pandas, scikit-learn, Matplotlib, ipywidgets, and Streamlit remain their authors' work.

## Publication documentation

- [GitHub: create a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)
- [Streamlit: deploy an app](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app)

Links are attribution and setup references, not claims that a deployment or a complete reproduction has occurred.
