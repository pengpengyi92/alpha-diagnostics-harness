import unittest

from alpha_diagnostics.metrics import cumulative_return, max_drawdown, mean, stdev


class MetricsTest(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1.0, 2.0, 3.0]), 2.0)

    def test_stdev(self):
        self.assertAlmostEqual(stdev([1.0, 2.0, 3.0]), 1.0)

    def test_cumulative_return(self):
        self.assertAlmostEqual(cumulative_return([0.1, -0.1]), -0.01)

    def test_max_drawdown(self):
        self.assertAlmostEqual(max_drawdown([0.1, -0.2, 0.05]), -0.2)


if __name__ == "__main__":
    unittest.main()
