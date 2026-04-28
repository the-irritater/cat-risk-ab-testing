"""Catastrophe event simulation utilities."""

from __future__ import annotations

import numpy as np
import pandas as pd


def simulate_catastrophe_losses(
    portfolio: pd.DataFrame,
    n_simulations: int = 1000,
    event_probability: float = 0.08,
    random_state: int = 42,
) -> pd.DataFrame:
    """Run Monte Carlo CAT-loss simulations at policy level.

    Loss severity increases with hazard score and event intensity. This is a
    simplified educational CAT model, not an actuarial production model.
    """
    rng = np.random.default_rng(random_state)
    records = []

    values = portfolio["property_value"].to_numpy()
    hazard = portfolio["hazard_score"].to_numpy()
    premiums = portfolio["premium_amount"].to_numpy()
    strategies = portfolio["premium_strategy"].to_numpy()

    for sim in range(1, n_simulations + 1):
        event_occurs = rng.binomial(1, event_probability)

        if event_occurs:
            event_intensity = rng.beta(2.5, 4.0)
            damage_ratio = hazard * event_intensity * rng.lognormal(mean=-1.55, sigma=0.55, size=len(portfolio))
            damage_ratio = np.clip(damage_ratio, 0, 0.85)
        else:
            event_intensity = 0.0
            damage_ratio = np.zeros(len(portfolio))

        claim_amount = values * damage_ratio
        profit = premiums - claim_amount
        loss_ratio = np.divide(claim_amount, premiums, out=np.zeros_like(claim_amount), where=premiums != 0)

        sim_df = pd.DataFrame(
            {
                "simulation_id": sim,
                "event_occurrence": event_occurs,
                "event_intensity": event_intensity,
                "premium_strategy": strategies,
                "premium_amount": premiums,
                "claim_amount": claim_amount,
                "profit": profit,
                "loss_ratio": loss_ratio,
            }
        )
        records.append(sim_df)

    return pd.concat(records, ignore_index=True)


def aggregate_simulation_results(simulated: pd.DataFrame) -> pd.DataFrame:
    """Aggregate simulated results by simulation and pricing strategy."""
    agg = (
        simulated.groupby(["simulation_id", "premium_strategy"], as_index=False)
        .agg(
            total_premium=("premium_amount", "sum"),
            total_claim=("claim_amount", "sum"),
            total_profit=("profit", "sum"),
            avg_loss_ratio=("loss_ratio", "mean"),
            event_occurrence=("event_occurrence", "max"),
            event_intensity=("event_intensity", "max"),
        )
    )
    agg["portfolio_loss_ratio"] = agg["total_claim"] / agg["total_premium"]
    return agg
