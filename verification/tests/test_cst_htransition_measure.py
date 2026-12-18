import json
import math
import unittest

from cst_htransition_measure import transition_rows


class HTransitionMeasureTests(unittest.TestCase):
    def test_artifact_mass_consistency(self):
        data = json.load(open("data/cst-positive-htransition-measure.json"))
        self.assertEqual(data["schema"], "cst-positive-htransition-measure/v1")
        self.assertEqual(data["mass_consistency_failures"], 0)
        self.assertEqual(data["transition_count"], 160)

    def test_forced_critical_transition(self):
        data = json.load(open("data/cst-positive-htransition-measure.json"))
        row = next(
            x for x in data["rows"][-1]["rows"]
            if x["position"] == 50 and x["critical_offset"] == 0
        )
        self.assertFalse(row["zero_valid"])
        self.assertTrue(row["one_valid"])
        self.assertEqual(row["p_zero"], 0.0)
        self.assertEqual(row["p_one"], 1.0)

    def test_independent_small_recomputation(self):
        row = transition_rows(500, positions=(3,), max_offset=1)["rows"]
        critical = next(x for x in row if x["critical_offset"] == 0)
        uplifted = next(x for x in row if x["critical_offset"] == 1)
        self.assertTrue(critical["exact_mass_consistency"])
        self.assertEqual((critical["p_zero"], critical["p_one"]), (0.0, 1.0))
        self.assertAlmostEqual(uplifted["p_zero"] + uplifted["p_one"], 1.0)

    def test_deep_states_move_toward_critical_tilt_reference(self):
        data = json.load(open("data/cst-positive-htransition-measure.json"))
        rows = data["rows"][-1]["rows"]
        near = next(x for x in rows if x["position"] == 50 and x["critical_offset"] == 1)
        deep = next(x for x in rows if x["position"] == 50 and x["critical_offset"] == 10)
        self.assertLess(abs(deep["zero_deviation_from_critical_tilt"]), abs(near["zero_deviation_from_critical_tilt"]))


if __name__ == "__main__":
    unittest.main()
