import json
import unittest


class RoofRotationScanArtifactTests(unittest.TestCase):
    def test_interval_padded_tail_scan(self):
        lines = open("data/cst-roof-rotation-certified-tail-10781273.jsonl").read().strip().splitlines()
        summary = json.loads(lines[-1])
        self.assertEqual(summary["stop"], 10781273)
        self.assertEqual(summary["first_weight"], 0)
        self.assertEqual(summary["tail_best_weight"], 2095907)
        self.assertLess(summary["tail_best_upper"], summary["radius"])
        self.assertEqual(summary["radius"], 710220447738)

    def test_exploratory_scan_identifies_next_upper_convergent(self):
        data = json.load(open("data/cst-roof-rotation-scan-12m-summary.json"))
        summary = data["summary"]
        self.assertEqual(summary["first_weight"], 10781274)
        row = next(r for r in data["rows"] if r["weight"] == 10781274)
        self.assertGreater(row["value"], 2.1e14)

    def test_rust_interval_padded_tail_scan(self):
        lines = open("data/cst-roof-rotation-rust-certified-tail-10781273.jsonl").read().strip().splitlines()
        summary = json.loads(lines[-1])
        self.assertEqual(summary["stop"], 10781273)
        self.assertEqual(summary["first_weight"], 0)
        self.assertEqual(summary["tail_best_weight"], 2095907)
        self.assertLess(summary["tail_best_upper"], summary["radius"])
        self.assertGreater(summary["radius"] - summary["tail_best_upper"], 2_000_000)


if __name__ == "__main__":
    unittest.main()
