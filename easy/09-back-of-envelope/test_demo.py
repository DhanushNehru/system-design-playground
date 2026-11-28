import unittest
from demo import estimate


class EstimateTest(unittest.TestCase):
    def test_average_rps(self):
        e = estimate(86_400, 10, 0.0, 0, 0)
        self.assertAlmostEqual(e.avg_rps, 10.0)

    def test_peak_is_higher_than_average(self):
        e = estimate(1000, 10, 0.5, 100, 100, peak_factor=4)
        self.assertAlmostEqual(e.peak_rps, e.avg_rps * 4)

    def test_storage(self):
        e = estimate(1_000_000, 1, 1.0, 1000, 0)
        self.assertAlmostEqual(e.storage_per_year_gb, 365.0)


if __name__ == "__main__":
    unittest.main()
