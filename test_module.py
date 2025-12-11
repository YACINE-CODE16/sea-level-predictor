import unittest
import sea_level_predictor
import matplotlib as mpl


class LinePlotTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected title to be 'Rise in Sea Level'")

    def test_plot_labels(self):
        actual_xlabel = self.ax.get_xlabel()
        expected_xlabel = "Year"
        self.assertEqual(actual_xlabel, expected_xlabel, "Expected x-axis label to be 'Year'")
        actual_ylabel = self.ax.get_ylabel()
        expected_ylabel = "Sea Level (inches)"
        self.assertEqual(actual_ylabel, expected_ylabel, "Expected y-axis label to be 'Sea Level (inches)'")

    def test_plot_data_points(self):
        scatter_data = self.ax.collections[0].get_offsets().data
        actual_x = scatter_data[0][0]
        expected_x = 1880
        self.assertEqual(actual_x, expected_x, "Expected first data point x value to be 1880")
        actual_y = scatter_data[0][1]
        expected_y = 0.220472441
        self.assertAlmostEqual(actual_y, expected_y, places=4, msg="Expected first data point y value to be approximately 0.220472441")

    def test_plot_lines(self):
        lines = self.ax.get_lines()
        self.assertEqual(len(lines), 2, "Expected two lines in the plot")

        # Test first line (all data)
        line1_x = lines[0].get_xdata()
        line1_y = lines[0].get_ydata()
        self.assertEqual(line1_x[0], 1880, "Expected first line to start at 1880")
        self.assertEqual(line1_x[-1], 2050, "Expected first line to end at 2050")

        # Test second line (from 2000)
        line2_x = lines[1].get_xdata()
        line2_y = lines[1].get_ydata()
        self.assertEqual(line2_x[0], 2000, "Expected second line to start at 2000")
        self.assertEqual(line2_x[-1], 2050, "Expected second line to end at 2050")

    def test_plot_prediction_2050(self):
        lines = self.ax.get_lines()

        # First line prediction for 2050
        line1_y = lines[0].get_ydata()
        actual_prediction_1 = line1_y[-1]
        expected_prediction_1 = 10.27  # Approximate expected value
        self.assertAlmostEqual(actual_prediction_1, expected_prediction_1, delta=0.5,
                               msg=f"Expected first line 2050 prediction to be approximately {expected_prediction_1}")

        # Second line prediction for 2050
        line2_y = lines[1].get_ydata()
        actual_prediction_2 = line2_y[-1]
        expected_prediction_2 = 15.85  # Approximate expected value
        self.assertAlmostEqual(actual_prediction_2, expected_prediction_2, delta=0.5,
                               msg=f"Expected second line 2050 prediction to be approximately {expected_prediction_2}")


if __name__ == "__main__":
    unittest.main()
