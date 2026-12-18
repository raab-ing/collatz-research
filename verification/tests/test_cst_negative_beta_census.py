import json
import unittest


class NegativeBetaCensusTests(unittest.TestCase):
    def test_length27_negative_beta_details(self):
        data = json.load(open("data/cst-negative-beta-detail-27.json"))
        self.assertEqual(data["length"], 27)
        self.assertEqual(data["negative_word_count"], 25)
        self.assertEqual(data["negative_rotation_total"], 50)
        self.assertEqual(data["minimum_margin"], -26)
        self.assertEqual(data["coefficient_positive_negative_rotation_count"], 0)

    def test_length25_27_extension_summary(self):
        data = json.load(open("data/cst-negative-beta-census-25-27.json"))
        row27 = next(r for r in data["rows"] if r["length"] == 27)
        self.assertEqual(row27["word_count"], 312455)
        self.assertEqual(row27["words_with_negative_rotations"], 25)
        self.assertTrue(row27["separation_certified"])

    def test_length31_is_clean(self):
        data = json.load(open("data/cst-negative-beta-census-31.json"))
        row = data["rows"][0]
        self.assertEqual(row["word_count"], 1900470)
        self.assertEqual(row["words_with_negative_rotations"], 0)
        self.assertEqual(row["negative_rotation_total"], 0)
        self.assertEqual(row["minimum_margin"], 50)

    def test_fast_rust_census_33_38(self):
        data = json.load(open("data/cst-negative-beta-fast-census-33-38.json"))
        rows = {r["length"]: r for r in data["rows"]}
        self.assertEqual(rows[34]["word_count"], 13472296)
        self.assertEqual(rows[35]["word_count"], 39993895)
        self.assertEqual(rows[37]["word_count"], 87986917)
        self.assertEqual(data["total_negative_rotations"], 0)
        self.assertEqual(rows[35]["minimum_margin"], 4)

    def test_fast_rust_census_39_42(self):
        data = json.load(open("data/cst-negative-beta-fast-census-39-42.json"))
        rows = {r["length"]: r for r in data["rows"]}
        self.assertEqual(rows[39]["word_count"], 257978502)
        self.assertEqual(rows[40]["word_count"], 820236724)
        self.assertEqual(rows[42]["word_count"], 1899474678)
        self.assertEqual(data["total_negative_rotations"], 0)

    def test_fast_rust_census_39_43(self):
        data = json.load(open("data/cst-negative-beta-fast-census-39-43.json"))
        rows = {r["length"]: r for r in data["rows"]}
        self.assertEqual(rows[43]["word_count"], 5723030586)
        self.assertEqual(rows[43]["words_with_negative_rotations"], 0)
        self.assertEqual(rows[43]["minimum_margin"], 11)
        self.assertEqual(data["total_negative_rotations"], 0)


if __name__ == "__main__":
    unittest.main()
