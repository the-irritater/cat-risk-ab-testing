from __future__ import annotations

import unittest

import numpy as np
import pandas as pd

from src.data_generation import generate_policy_portfolio
from src.metrics import summarize_strategy_risk, tail_value_at_risk, value_at_risk
from src.simulation import aggregate_simulation_results, simulate_catastrophe_losses


class CatRiskPipelineTests(unittest.TestCase):
    def test_value_at_risk_and_tail_value_at_risk(self) -> None:
        losses = np.array([0, 10, 20, 30, 40, 100])

        self.assertEqual(value_at_risk(losses, confidence=0.5), 25.0)
        self.assertGreaterEqual(tail_value_at_risk(losses, confidence=0.8), 40.0)

    def test_portfolio_generation_has_expected_columns_and_balanced_groups(self) -> None:
        portfolio = generate_policy_portfolio(n_policies=1000, random_state=42)

        expected_columns = {
            "policy_id",
            "city",
            "property_value",
            "building_age",
            "flood_zone",
            "hazard_score",
            "premium_strategy",
            "premium_amount",
        }
        self.assertTrue(expected_columns.issubset(portfolio.columns))
        self.assertTrue(portfolio["hazard_score"].between(0.05, 0.98).all())
        self.assertEqual(set(portfolio["premium_strategy"].unique()), {
            "A_Flat_Pricing",
            "B_Risk_Based_Pricing",
        })

        group_share = portfolio["premium_strategy"].value_counts(normalize=True)
        self.assertTrue(group_share.between(0.4, 0.6).all())

    def test_simulation_pipeline_produces_strategy_summary(self) -> None:
        portfolio = generate_policy_portfolio(n_policies=200, random_state=7)
        simulated = simulate_catastrophe_losses(
            portfolio,
            n_simulations=25,
            event_probability=0.10,
            random_state=7,
        )
        aggregated = aggregate_simulation_results(simulated)
        summary = summarize_strategy_risk(aggregated, confidence=0.95)

        self.assertEqual(len(aggregated), 50)
        self.assertEqual(len(summary), 2)
        self.assertTrue((summary["mean_total_premium"] > 0).all())
        self.assertTrue((summary["expected_loss"] >= 0).all())
        self.assertTrue((summary["probability_of_negative_profit"] >= 0).all())
        self.assertTrue((summary["probability_of_negative_profit"] <= 1).all())
        self.assertIsInstance(summary, pd.DataFrame)


if __name__ == "__main__":
    unittest.main()
