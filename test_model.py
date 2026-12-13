import unittest
from financial_model import forecast
from valuation import dcf, sensitivity

class ModelTests(unittest.TestCase):
    def test_reconciliation(self):
        for scenario in ('base','upside','downside'):
            cash=200
            for r in forecast(scenario):
                self.assertAlmostEqual(r['assets'],r['liabilities_equity'])
                self.assertAlmostEqual(r['cash'],cash+r['cash_movement'])
                cash=r['cash']
    def test_scenarios(self):
        self.assertGreater(forecast('upside')[-1]['revenue'],forecast()[-1]['revenue'])
        self.assertGreater(forecast()[-1]['revenue'],forecast('downside')[-1]['revenue'])
        self.assertEqual(forecast()[:3][0]['revenue'],forecast('upside')[0]['revenue'])
    def test_valuation(self):
        rows=forecast(); self.assertGreater(dcf(rows,.12,.04)['enterprise_value'],dcf(rows,.14,.04)['enterprise_value'])
        self.assertEqual(len(sensitivity(rows)),25)
        with self.assertRaises(ValueError): dcf(rows,.04,.04)

if __name__=='__main__': unittest.main()
