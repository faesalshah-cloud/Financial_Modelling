import unittest

from customer_churn.retention_economics import calculate_retention_economics, recommend_action


class RetentionEconomicsTests(unittest.TestCase):
    def test_positive_scenario(self):
        result = calculate_retention_economics(100, 20, 0.10, 6, 10, 2)
        self.assertAlmostEqual(result["expected_saves"], 10)
        self.assertAlmostEqual(result["gross_retained_contribution"], 1200)
        self.assertAlmostEqual(result["campaign_cost"], 1200)
        self.assertAlmostEqual(result["net_benefit"], 0)

    def test_invalid_uplift_rejected(self):
        with self.assertRaises(ValueError):
            calculate_retention_economics(10, 10, 1.2, 6, 2, 1)

    def test_new_customer_action(self):
        self.assertIn("onboarding", recommend_action({"tenure": 2, "Contract": "Month-to-month"}))


if __name__ == "__main__":
    unittest.main()
