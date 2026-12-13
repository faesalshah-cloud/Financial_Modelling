import csv
import math
import unittest
from pathlib import Path
from generate_datasets import generate

class PortfolioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sectors = generate()
    def test_all_exports(self):
        for sector in self.sectors:
            with self.subTest(sector=sector):
                folder = Path(__file__).resolve().parents[1]/'datasets'/sector
                self.assertEqual(len(list(folder.glob('*.csv'))),3)
                with (folder/'financial_statements.csv').open() as f:
                    rows = list(csv.DictReader(f))
                self.assertEqual(len(rows),84 if sector=='infrastructure' else 24)
                self.assertEqual({r['scenario'] for r in rows},{'base','upside','downside'})
                for r in rows:
                    if sector=='infrastructure':
                        gap=float(r['net_fixed_assets'])+float(r['cash'])-float(r['debt'])-float(r['equity'])
                    else:
                        gap=float(r['balance_check'])
                    self.assertTrue(math.isfinite(gap))
                    self.assertAlmostEqual(gap,0,places=6)
