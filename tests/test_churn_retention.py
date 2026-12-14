import unittest
import pandas as pd

from customer_churn.churn_retention import segment_churn, threshold_report


class ChurnAnalyticsTests(unittest.TestCase):
    def test_segment_churn_rates(self):
        sample = pd.DataFrame({
            "Contract": ["Monthly", "Monthly", "Annual", "Annual"],
            "Churn": ["Yes", "No", "No", "No"],
        })
        result = segment_churn(sample, "Contract").set_index("Contract")
        self.assertAlmostEqual(result.loc["Monthly", "churn_rate"], 0.5)
        self.assertAlmostEqual(result.loc["Annual", "churn_rate"], 0.0)

    def test_threshold_report_counts(self):
        result = threshold_report([0, 1, 1, 0], [0.1, 0.8, 0.4, 0.7], thresholds=(0.5,))
        row = result.iloc[0]
        self.assertEqual(row["true_churners_identified"], 1)
        self.assertEqual(row["false_positives"], 1)
        self.assertEqual(row["missed_churners"], 1)


if __name__ == "__main__":
    unittest.main()
