import base64
import struct
import unittest

import matplotlib

from college_visualization import create_score_chart

matplotlib.use("Agg")


def ranked_colleges(count):
    """Synthetic ranked rows for chart tests only."""
    return [{"name": f"Synthetic College {number}", "score": 100 - number * 7.5}
            for number in range(1, count + 1)]


def png_size(chart):
    data = base64.b64decode(chart)
    return struct.unpack(">II", data[16:24])


class ScoreChartTests(unittest.TestCase):
    def test_chart_is_a_valid_png_image(self):
        data = base64.b64decode(create_score_chart(ranked_colleges(5)))
        self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))

    def test_chart_shows_at_most_five_colleges(self):
        five = png_size(create_score_chart(ranked_colleges(5)))
        eight = png_size(create_score_chart(ranked_colleges(8)))
        self.assertEqual(five, eight)

    def test_fewer_than_five_colleges_make_a_shorter_chart(self):
        two_width, two_height = png_size(create_score_chart(ranked_colleges(2)))
        five_width, five_height = png_size(create_score_chart(ranked_colleges(5)))
        self.assertEqual(two_width, five_width)
        self.assertLess(two_height, five_height)

    def test_single_college_chart(self):
        data = base64.b64decode(create_score_chart(ranked_colleges(1)))
        self.assertTrue(data.startswith(b"\x89PNG"))

    def test_empty_results_return_no_chart(self):
        self.assertIsNone(create_score_chart([]))

    def test_long_names_are_drawn_without_changing_the_rows(self):
        rows = [{"name": "A Very Long University Name That Keeps Going-Main Campus Online",
                 "score": 64.25}]
        original = [dict(row) for row in rows]
        self.assertIsNotNone(create_score_chart(rows))
        self.assertEqual(rows, original)

    def test_no_pyplot_figures_are_left_open(self):
        import matplotlib.pyplot as plt
        before = plt.get_fignums()
        create_score_chart(ranked_colleges(5))
        self.assertEqual(plt.get_fignums(), before)


if __name__ == "__main__":
    unittest.main()
