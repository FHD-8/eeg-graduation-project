"""Rebuild report figures. Source values remain in results/report_summary.json."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
rows = json.loads((ROOT/'results/report_summary.json').read_text())
(ROOT/'assets').mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
colors={'Shallow':'#087F8C','CNN':'#635BCE'}
fig, axes=plt.subplots(1,2,figsize=(12,5.5),facecolor='#F8FAFC')
for ax,exp,title in zip(axes,['03','06'],['Gender classification','Subject identification']):
    part=[r for r in rows if r['experiment']==exp]
    ax.set_facecolor('#F8FAFC')
    for i,r in enumerate(part):
        ax.bar(i,r['mean'],color=colors[r['model']],width=.55)
        ax.errorbar(i,r['mean'],yerr=[[r['mean']-r['worst']],[r['best']-r['mean']]],color='#172B4D',capsize=6)
        ax.text(i,r['mean']+4,f"{r['mean']:.2f}%",ha='center',weight='bold',fontsize=16)
    ax.set(xticks=range(2),xticklabels=['ShallowFBCSPNet','Custom CNN'],ylim=(0,112),yticks=range(0,101,20),title=title,ylabel='Session-5 test accuracy (%)')
    ax.grid(axis='y',alpha=.15); ax.set_axisbelow(True)
fig.suptitle('FULL-BRAIN EEG | Two models, two tasks',x=.06,ha='left',fontsize=21,weight='bold',color='#142238')
fig.text(.06,.03,'Bars: mean of 10 runs • Whiskers: observed minimum–maximum\nSource: report Appendix C, Tables C3 & C6. Historical results; no fresh inference.',fontsize=10,color='#46546B')
fig.tight_layout(rect=[.02,.12,1,.92]);fig.savefig(ROOT/'assets/full_brain_comparison.png',dpi=170);plt.close(fig)
fig,axes=plt.subplots(2,3,figsize=(15,9),facecolor='white')
for ax,exp in zip(axes.flat,[f'{i:02d}' for i in range(1,7)]):
    part=[r for r in rows if r['experiment']==exp];groups=list(dict.fromkeys(r['region'] for r in part))
    for offset,model in [(-.18,'Shallow'),(.18,'CNN')]:
        vals=[next(r['mean'] for r in part if r['region']==g and r['model']==model) for g in groups]
        ax.barh(np.arange(len(groups))+offset,vals,height=.34,label=model,color=colors[model])
    ax.set(yticks=range(len(groups)),yticklabels=[g.replace('_',' ') for g in groups],xlim=(0,105),xlabel='Mean test accuracy (%)',title=f"{exp} · {part[0]['task']}")
    ax.invert_yaxis();ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
handles,labels=axes[0,0].get_legend_handles_labels()
fig.legend(handles,labels,loc='upper right',bbox_to_anchor=(.97,.98),ncol=2,frameon=False)
fig.suptitle('The complete comparison',fontsize=24,weight='bold',x=.04,ha='left')
fig.text(.04,.015,'48 report rows • 10 seeds per configuration • Same participants across sessions • Source: Appendix C, Tables C1–C6',fontsize=10)
fig.tight_layout(rect=[0,.05,1,.94]);fig.savefig(ROOT/'assets/all_experiments.png',dpi=150);plt.close(fig)
print('Rebuilt two figures from report_summary.json')
