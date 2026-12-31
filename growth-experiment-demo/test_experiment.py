import unittest, tempfile, csv
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from experiment import Account, SAMPLE, score, ranked, campaign_url, export

class ExperimentTests(unittest.TestCase):
    def test_score_boundaries(self):
        self.assertEqual(score(Account('Blank','1-10',False,False,False,False)),0)
        self.assertEqual(score(Account('Fit','51-200',True,True,True,True)),100)
    def test_ranking(self):
        self.assertEqual([score(a) for a in ranked(SAMPLE)], [100,85,85,45,15])
    def test_utm_preserves_existing_query(self):
        q=parse_qs(urlsplit(campaign_url('https://example.com/checklist?lang=en','variant_a')).query)
        self.assertEqual(q['lang'],['en']); self.assertEqual(q['utm_content'],['variant_a'])
        self.assertEqual(q['utm_campaign'],['outbound_data_quality_checklist'])
    def test_invalid_url(self):
        with self.assertRaises(ValueError): campaign_url('example.com','x')
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'result.csv'; export(p)
            with p.open() as f: rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),5); self.assertEqual(rows[0]['fit_score'],'100')
            self.assertEqual(rows[-1]['priority'],'low')

if __name__=='__main__': unittest.main()
