# Publication and updates

The intended public repository is [FHD-8/eeg-graduation-project](https://github.com/FHD-8/eeg-graduation-project). Check the live repository for current publication status.

## Upload manually if needed

1. Extract `EEG_Graduation_Demo.zip` on your computer.
2. Open the repository on GitHub. Choose **Add file → Upload files**.
3. Upload the contents of the extracted `EEG_Graduation_Demo` folder, with README.md at the repository root. Do not upload the ZIP as the only file.
4. Review the upload list and commit to `main`. Keep `private/`, EEG recordings, participant metadata, checkpoint files, and raw training-output ZIPs out of the upload.
5. Open the README, a plot, and `notebooks/EEG_Demo.ipynb` to verify rendering. Share the repository's page URL, not the clone URL ending in `.git`.

For updates with Git, clone the existing repository, copy reviewed public changes, inspect `git diff` and staged filenames, commit, and push. Do not force-push or replace other project files without review.

## Direct Colab launch

After the notebook is present on the default branch, use:

[Open the demo in Colab](https://colab.research.google.com/github/FHD-8/eeg-graduation-project/blob/main/notebooks/EEG_Demo.ipynb)

The results explorer is self-contained. Private inference additionally needs the repository ZIP and your own private artifacts.

## Optional hosted results explorer

The package supplies a Streamlit option rather than GitHub Pages, because the optional inference helper is Python-based. To publish only the results viewer, connect your GitHub account to Streamlit Community Cloud, choose this repository, branch `main`, and entrypoint `app.py`, then deploy. The root requirements.txt supplies viewer dependencies. No private EEG files are required or included. This step has not been performed in this release.

See the [official deployment instructions](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app). A hosted application URL must be copied from a successful deployment; do not invent one.
