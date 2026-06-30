import unittest

from alpha_diagnostics.diagnostics import diagnose_alpha


class DiagnosticsTest(unittest.TestCase):
    def test_diagnose_alpha_returns_status_and_summary(self):
        records = [
            {
                "date": "2026-01-01",
                "factor_return": 0.002,
                "benchmark_return": 0.001,
                "turnover": 0.3,
                "ic": 0.03,
                "rank_ic": 0.028,
                "volatility_regime": "low",
                "liquidity_regime": "normal",
            },
            {
                "date": "2026-01-02",
                "factor_return": 0.003,
                "benchmark_return": 0.001,
                "turnover": 0.35,
                "ic": 0.04,
                "rank_ic": 0.038,
                "volatility_regime": "medium",
                "liquidity_regime": "normal",
            },
            {
                "date": "2026-01-03",
                "factor_return": -0.001,
                "benchmark_return": -0.002,
                "turnover": 0.4,
                "ic": 0.02,
                "rank_ic": 0.019,
                "volatility_regime": "medium",
                "liquidity_regime": "thin",
            },
        ]
        result = diagnose_alpha(records)
        self.assertIn(result["status"], {"validated_candidate", "needs_review", "retire_or_research_further"})
        self.assertEqual(result["summary"]["observations"], 3)
        self.assertIn("medium", result["volatility_regimes"])

    def test_empty_records_fail(self):
        with self.assertRaises(ValueError):
            diagnose_alpha([])


if __name__ == "__main__":
    unittest.main()
