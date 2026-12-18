import json
import unittest

from cst_completion_measure import completion_distribution
from cst_positive_prefix_completion import count_positive_with_prefix


class CompletionMeasureTests(unittest.TestCase):
    def test_artifact_partitions_positive_count(self):
        data = json.load(open("data/cst-positive-completion-measure.json"))
        self.assertEqual(data["schema"], "cst-positive-completion-measure/v1")
        for row in data["rows"]:
            for dist in row["distributions"]:
                self.assertTrue(dist["sum_matches_positive_count"])
                self.assertAlmostEqual(sum(e["fraction"] for e in dist["entries"]), 1.0)

    def test_r3_ratio_trend(self):
        data = json.load(open("data/cst-positive-completion-measure.json"))
        rows = data["r3_summary"]
        self.assertEqual([r["length"] for r in rows], [100, 300, 1000, 2000])
        self.assertLess(rows[0]["ratio_111_to_110"], rows[-1]["ratio_111_to_110"])
        self.assertAlmostEqual(rows[1]["ratio_111_to_110"], 5.186250699098614)
        self.assertAlmostEqual(rows[-1]["fraction110"] + rows[-1]["fraction111"], 1.0)

    def test_weight_only_reduction_independent_case(self):
        dist = completion_distribution(80, 4)
        entries = {e["prefix"]: e for e in dist["entries"]}
        self.assertEqual(entries["1101"]["count"], entries["1110"]["count"])
        self.assertEqual(entries["1101"]["count"], count_positive_with_prefix((1, 1, 0, 1), 80))


if __name__ == "__main__":
    unittest.main()
