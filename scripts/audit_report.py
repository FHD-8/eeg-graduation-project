"""Verify all public summary rows against an authorized local copy of the PDF.
Usage: python -m pip install pypdf
       python scripts/audit_report.py /path/to/CEN493_Report_v5_Updated.pdf
The PDF is read only and never copied into the repository.
"""
import sys,re,json
from pathlib import Path
from pypdf import PdfReader

text='\n'.join(page.extract_text() or '' for page in PdfReader(sys.argv[1]).pages)
text=text[text.rindex('Table C1.'):]
found={}
for exp,block in re.findall(r'Table C([1-6])\.(.*?)(?=Table C[1-6]\.|\Z)',text,re.S):
    for region,model,best,worst,mean in re.findall(r'(Frontal(?: Left| Right)?|Parietal(?: Left| Right)?|Temporal(?: Left| Right)?|Occipital|Central|Full Brain)\s+(ShallowFBCSPNet|Custom CNN)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)',block):
        key=(f'{int(exp):02d}',region.replace(' ','_'),'Shallow' if model=='ShallowFBCSPNet' else 'CNN')
        if key in found: raise ValueError('Duplicate report row')
        found[key]=[float(best),float(worst),float(mean)]
rows=json.loads((Path(__file__).resolve().parents[1]/'results/report_summary.json').read_text())
assert len(found)==len(rows)==48
for r in rows:
    assert found[(r['experiment'],r['region'],r['model'])]==[r['best'],r['worst'],r['mean']],r
print('PASS: all 48 report summary rows match the local PDF.')
