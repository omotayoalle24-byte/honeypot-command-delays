"""Regression tests for the appendix transcription and contrast direction."""
import json
import unittest

from analyze import RESULTS, comparisons, summarize


class StudyTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(RESULTS.read_text(encoding="utf-8"))

    def test_observations_and_effect_size(self):
        n, f, eta = summarize(self.data["anova"]["sessions"])
        self.assertEqual(n, 6560)
        self.assertAlmostEqual(f, 18.984626, places=5)
        self.assertAlmostEqual(eta, 0.008613, places=5)

    def test_unique_ip_subset(self):
        n, f, eta = summarize(self.data["anova"]["unique_ip"])
        self.assertEqual(n, 2889)
        self.assertLess(f, 1)
        self.assertLess(eta, 0.001)

    def test_control_direction_and_bounds(self):
        contrasts = comparisons(self.data["tukey_sessions"])
        self.assertEqual(contrasts[5], (0.2203, 0.0301, 0.4106))
        self.assertEqual(contrasts[2], (0.4499, 0.2802, 0.6196))

    def test_invalid_interval_is_detected(self):
        rows = self.data["tukey_sessions"]
        rows[-1][-1] = False
        with self.assertRaises(ValueError):
            comparisons(rows)


if __name__ == "__main__":
    unittest.main()
