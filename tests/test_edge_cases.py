import unittest
from valuation import dcf
class EdgeTests(unittest.TestCase):
    def test_invalid_terminal_growth(self):
        with self.assertRaises(ValueError): dcf([], .1, .1)
    def test_constant_cash_flow(self):
        rows=[dict(fcff=10,cash=0,debt=0) for _ in range(8)]
        self.assertAlmostEqual(dcf(rows,.1,0)['enterprise_value'],100)
