import unittest
import json
import statistics
import ast
from pathlib import Path
import numpy as np
from eeg_demo import ROOT, results, validate_trial_bundle

class EvidenceTests(unittest.TestCase):
    def test_report_matches_retained_run_aggregates(self):
        rows=results()
        runs=json.loads((ROOT/'results/historical_runs.json').read_text())
        self.assertEqual(len(rows),48); self.assertEqual(len(runs),480)
        for row in rows:
            subset=[r for r in runs if all(r[k]==row[k] for k in ['experiment','region','model'])]
            self.assertEqual(sorted(r['run'] for r in subset),list(range(1,11)))
            values=[100*r['correct']/r['n_test'] for r in subset]
            for actual,expected in zip([min(values),max(values),statistics.mean(values)],[row['worst'],row['best'],row['mean']]):
                self.assertLess(abs(actual-expected),.006)

    def test_original_confusion_matrix(self):
        r=json.loads((ROOT/'results/original_notebook_evidence.json').read_text())[0]
        cm=np.array(r['confusion_matrix'])
        self.assertEqual(cm.sum(),387)
        self.assertAlmostEqual(cm.trace()/cm.sum()*100,r['accuracy'])

    def test_notebooks_have_no_outputs_and_parse(self):
        for path in (ROOT/'notebooks').rglob('*.ipynb'):
            n=json.loads(path.read_text(encoding='utf8'))
            self.assertEqual(n['nbformat'],4)
            for c in n['cells']:
                if c['cell_type']=='code':
                    self.assertFalse(c.get('outputs'))
                    source=''.join(c['source'])
                    code='\n'.join(line for line in source.splitlines() if not line.lstrip().startswith(('!','%')))
                    ast.parse(code,filename=str(path))

class InputContractTests(unittest.TestCase):
    def setUp(self):
        self.x=np.zeros((2,2,500),dtype=np.float32)  # structural fixture, never displayed as EEG
        self.config={'task':'Subject_Identification','revision':'revision-test','epochs_sha256':'epoch-test'}
        self.channels=['Fp1','Fp2']
        self.meta=dict(channels=self.channels,sample_rate=250,units='V',session=5,
                       preprocessing='preprocessed_fif_no_additional_scaling',checkpoint_sha256='hash-test',
                       task='Subject_Identification',protocol_revision='revision-test',epochs_sha256='epoch-test')

    def test_valid_contract(self):
        self.assertIs(validate_trial_bundle(self.x,self.meta,self.config,self.channels,'hash-test'),self.x)

    def test_rejects_mismatches(self):
        for key,value in [('channels',['Fp2','Fp1']),('units','uV'),('sample_rate',500),('session',4),('checkpoint_sha256','wrong'),('task','wrong')]:
            with self.subTest(key=key),self.assertRaises(ValueError):
                validate_trial_bundle(self.x,dict(self.meta,**{key:value}),self.config,self.channels,'hash-test')

    def test_rejects_bad_arrays(self):
        for x in [self.x[:,:,:499],self.x.astype('float64'),np.full_like(self.x,np.nan),self.x[:0]]:
            with self.assertRaises(ValueError):
                validate_trial_bundle(x,self.meta,self.config,self.channels,'hash-test')

if __name__=='__main__': unittest.main()
