import unittest

from cst_word_count import count_first_crossing_words, modulus_word_spacing


class TestWordCount(unittest.TestCase):
    def test_counts_match_exhaustive_enumeration(self):
        expected = {
            15: 108950,
            16: 312455,
            17: 663535,
            18: 1900470,
            19: 5936673,
            20: 13472296,
        }
        for n, count in expected.items():
            self.assertEqual(count_first_crossing_words(n)[0], count)

    def test_spacing_positive_on_stress_layers(self):
        for n in [40, 93, 146]:
            spacing, count, length = modulus_word_spacing(n)
            self.assertGreater(spacing, 0)
            self.assertGreater(count, 0)
            self.assertGreater(length, n)


if __name__ == "__main__":
    unittest.main()
