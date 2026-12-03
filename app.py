from pathlib import Path
import json
import pandas as pd
import streamlit as st
from eeg_demo import ROOT, results

st.set_page_config(page_title='EEG | Identity & Patterns', page_icon='🧠', layout='wide')
st.markdown('### CEN 493 · GRADUATION RESEARCH')
st.title('What can EEG reveal about identity?')
st.write('Explore the evidence behind two neural networks, six experiments, and regional EEG comparisons.')
st.caption('Historical results • session-separated evaluation • no raw EEG distributed')
evidence, private = st.tabs(['Explore verified report results', 'Private inference'])
with evidence:
    df = pd.DataFrame(results())
    task = st.selectbox('Research task', df.task.unique())
    labels = {'01':'Lobe comparison','02':'Lobe comparison','03':'Full brain','04':'Left / right regions','05':'Left / right regions','06':'Full brain'}
    exp = st.selectbox('Experiment', df[df.task == task].experiment.unique(), format_func=lambda e: e+' · '+labels[e])
    part = df[df.experiment == exp]
    region = st.selectbox('Channel group', part.region.unique())
    chosen = part[part.region == region]
    cols = st.columns(2)
    for col, (_, row) in zip(cols, chosen.iterrows()):
        col.metric(row['model']+' · mean test accuracy', f"{row['mean']:.2f}%")
        col.caption(f"10 runs | range {row['worst']:.2f}–{row['best']:.2f}%")
    st.bar_chart(chosen.set_index('model')[['worst','mean','best']], y_label='Test accuracy (%)')
    st.info('Verified transcription from Appendix C. Training was not rerun. Ten runs reuse the same test set; they are not ten independent cohorts.')
    st.dataframe(part[['region','model','worst','mean','best','source']], hide_index=True, use_container_width=True)
    with st.expander('Inspect historical run detail and its evidence limits'):
        run = st.slider('Training run (not an EEG trial)', 1, 10, 1)
        raw = pd.DataFrame(json.loads((ROOT/'results/historical_runs.json').read_text()))
        st.dataframe(raw[(raw.experiment==exp)&(raw.region==region)&(raw.run==run)][['model','seed','correct','n_test','accuracy']],hide_index=True)
        st.caption('Derived historical CSV; aggregate best/worst/mean matched to the report. Executed paired notebooks are unavailable, so individual run provenance is not independently verified.')
    st.warning('Same participants appear in training and test sessions. These scores do not establish performance on new people. Early index-based lobe results use a different cohort/mapping and are kept separate.')
with private:
    st.write('Run locally or in a private Colab runtime with your own authorized weights and samples. The public demo contains neither.')
    enabled = st.checkbox('I am running privately and these files are trusted and authorized for this use.')
    task = st.selectbox('Inference task', ['Gender_Classification','Subject_Identification'])
    model = st.selectbox('Model', ['CNN','Shallow'])
    checkpoint = st.text_input('Checkpoint path', 'private/model.pt')
    trials = st.text_input('Trial bundle path', 'private/trials.npz')
    metadata = st.text_input('Metadata path', 'private/metadata.json')
    index = st.number_input('Trial index (starts at 0)', min_value=0, step=1)
    if st.button('Run real inference', disabled=not enabled):
        try:
            from eeg_demo import infer
            result = infer(checkpoint,trials,metadata,task,model,int(index))
            st.success('Predicted class: '+str(result['class']))
            st.bar_chart(pd.DataFrame({'class':result['classes'],'score':result['scores']}).set_index('class'))
            st.caption(result['notice'])
        except (ImportError, FileNotFoundError, ValueError, KeyError, RuntimeError) as exc:
            st.error(str(exc))
st.divider()
st.caption('Mohammed Saleh Alshehri · Fahad Obaid Alassadi · Abdullah Ibrahim Alfawaz | Advisor: Prof. Yousef A. Alotaibi')
