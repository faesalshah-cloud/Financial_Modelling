import unittest
from infrastructure_financial_model import model, SCENARIOS, irr, npv

class ModelTests(unittest.TestCase):
    def test_all_scenarios(self):
        for scenario in SCENARIOS:
            rows, summary = model(scenario)
            self.assertEqual(len(rows), 28)
            self.assertAlmostEqual(rows[-1]['debt'], 0)
            self.assertAlmostEqual(rows[-1]['net_fixed_assets'], 0)
            for r in rows:
                self.assertAlmostEqual(r['cash']+r['net_fixed_assets'],r['debt']+r['equity'])
            self.assertAlmostEqual(npv(summary['project_irr'],[0]+[r['project_cash_flow'] for r in rows]),0,places=6)
    def test_sensitivity(self):
        self.assertGreater(model('base',1.2,1)[1]['project_npv'],model('base',.8,1)[1]['project_npv'])
        self.assertGreater(model('base',1,.9)[1]['project_npv'],model('base',1,1.3)[1]['project_npv'])
    def test_irr(self):
        self.assertAlmostEqual(irr([-100,110]),.1)

if __name__=='__main__': unittest.main()