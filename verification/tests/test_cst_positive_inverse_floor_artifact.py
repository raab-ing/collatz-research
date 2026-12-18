import json
import unittest

from cst_necklace import necklace_realizers


class PositiveInverseFloorArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open("data/cst-positive-prefix-inverse-floor.json") as f:
            cls.artifact = json.load(f)

    def test_every_champion_is_exact_first_crossing_realizer(self):
        self.assertGreaterEqual(len(self.artifact["champions"]), 8)
        for champion in self.artifact["champions"]:
            with self.subTest(seed=champion["seed"]):
                bits = [int(c) for c in champion["bits"]]
                self.assertEqual(len(bits), champion["first_crossing_length"])
                self.assertEqual(sum(bits), champion["weight"])
                weight = 0
                for t, bit in enumerate(bits[:-1], 1):
                    weight += bit
                    self.assertGreater(3**weight, 2**t)
                weight += bits[-1]
                self.assertLess(3**weight, 2 ** len(bits))
                value = champion["seed"]
                word = []
                for _ in range(len(bits)):
                    word.append(value & 1)
                    value = (3 * value + 1) // 2 if value & 1 else value // 2
                self.assertEqual(word, bits)
                self.assertEqual(value, champion["endpoint"])
                realizer = necklace_realizers(tuple(bits))[0]
                self.assertEqual(realizer.x, champion["seed"])
                self.assertEqual(realizer.y, champion["endpoint"])
                self.assertTrue(champion["realizer_match"])

    def test_rows_and_champions_agree(self):
        by_bound = {int(row["seed_bound"]): row for row in self.artifact["rows"]}
        for champion in self.artifact["champions"]:
            row = by_bound[int(champion["seed_bound"])]
            self.assertEqual(row["argmax_seed"], champion["seed"])
            self.assertEqual(row["max_positive_prefix_length"], champion["positive_prefix_length"])


    def test_fixed_width_scanner_tail_matches_arbitrary_precision_scan(self):
        fast = json.load(open("data/cst-positive-prefix-extremum-1e9-fastraw.json"))
        slow = json.load(open("data/cst-positive-prefix-extremum-1e9.json"))
        hist = {int(length): count for length, count in fast["histogram"]}
        tail = {}
        running = 0
        for length in range(max(hist), -1, -1):
            running += hist.get(length, 0)
            tail[length] = running
        slow_tail = {int(length): count for length, count in slow["survival_tail"]}
        self.assertEqual(tail, slow_tail)
        self.assertEqual(fast["max_positive_prefix_length"], slow["max_positive_prefix_length"])
        self.assertEqual(fast["argmax_seed"], slow["argmax_seed"])


if __name__ == "__main__":
    unittest.main()
