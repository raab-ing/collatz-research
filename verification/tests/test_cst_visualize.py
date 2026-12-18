import unittest

from cst_visualize import build_dashboard, champion_bits, necklace_dashboard_data


class VisualizationTests(unittest.TestCase):
    def test_necklace_dashboard_data(self):
        bits = champion_bits(40, 4591)
        data = necklace_dashboard_data(bits)
        self.assertEqual(len(data["rows"]), len(bits))
        self.assertIn("margin", data["rows"][0])
        self.assertIn("activation", data)

    def test_build_dashboard_writes_html(self):
        out = build_dashboard("visualizations/test-dashboard.html")
        text = out.read_text(encoding="utf-8")
        self.assertIn("cyclic odometer", text)
        self.assertIn("layer n=40", text)


if __name__ == "__main__":
    unittest.main()
