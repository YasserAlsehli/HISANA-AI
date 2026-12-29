"""Regression checks against the project team's internal validation summary."""
import unittest
from statistics import mean

from analyze import metrics, rows


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.runs = {int(row["seed"]): {k: int(v) for k, v in row.items()}
                     for row in rows("validation.csv")}

    def test_reference_split(self):
        observed = metrics(self.runs[42])
        expected = {"Accuracy": 0.9106, "Recall": 0.9062, "Precision": 0.5472,
                    "F1": 0.6824, "FPR": 0.0889}
        for name, value in expected.items():
            self.assertAlmostEqual(observed[name], value, delta=0.000051)

    def test_mean_across_splits(self):
        self.assertEqual(set(self.runs), {42, 7, 2026})
        for key, expected in {"Accuracy": 0.903, "Recall": 0.885,
                              "Precision": 0.525, "F1": 0.659, "FPR": 0.095}.items():
            actual = mean(metrics(r)[key] for r in self.runs.values())
            self.assertAlmostEqual(actual, expected, delta=0.00051)

    def test_link_subgroup_matches_indicator_counts(self):
        indicators = rows("indicators.csv")
        with_link = next(int(i["scam"]) for i in indicators if i["feature"] == "has_url")
        for r in self.runs.values():
            self.assertEqual(r["scams_without_url"] + with_link, r["tp"] + r["fn"])

    def test_inconsistent_counts_are_rejected(self):
        for changes in ({"tp": 30}, {"tn": 245}, {"flagged_without_url": 25}):
            with self.assertRaises(ValueError):
                metrics({**self.runs[42], **changes})


if __name__ == "__main__":
    unittest.main()
