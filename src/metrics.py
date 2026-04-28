"""Risk metrics for CAT modelling."""

from __future__ import annotations

import numpy as np
import pandas as pd


def value_at_risk(losses: pd.Series | np.ndarray, confidence: float = 0.95) -> float:
    """Return VaR at the selected confidence level."""
    return float(np.quantile(losses, confidence))


def tail_value_at_risk(losses: pd.Series | np.ndarray, confidence: float = 0.95) -> float:
    """Return Tail VaR / Conditional Tail Expectation."""
    losses = np.asarray(losses)
    var = value_at_risk(losses, confidence)
    tail_losses = losses[losses >= var]
    return float(tail_losses.mean()) if len(tail_losses) else var


def summarize_strategy_risk(aggregated: pd.DataFrame, confidence: float = 0.95) -> pd.DataFrame:
    """Create strategy-level performance and tail-risk summary."""
    rows = []
    for strategy, g in aggregated.groupby("premium_strategy"):
        losses = g["total_claim"]
        profits = g["total_profit"]
        rows.append(
            {
                "premium_strategy": strategy,
                "mean_total_premium": g["total_premium"].mean(),
                "expected_loss": losses.mean(),
                "mean_profit": profits.mean(),
                "mean_portfolio_loss_ratio": g["portfolio_loss_ratio"].mean(),
                f"VaR_{int(confidence * 100)}": value_at_risk(losses, confidence),
                f"TVaR_{int(confidence * 100)}": tail_value_at_risk(losses, confidence),
                "probability_of_negative_profit": (profits < 0).mean(),
            }
        )
    return pd.DataFrame(rows)
