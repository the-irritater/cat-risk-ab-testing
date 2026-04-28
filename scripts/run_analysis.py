"""Run the full CAT-risk A/B testing analysis and save report artifacts."""

from __future__ import annotations

import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(PROJECT_ROOT / ".cache" / "matplotlib"))

import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

sys.path.append(str(PROJECT_ROOT))

from src.data_generation import generate_policy_portfolio
from src.metrics import summarize_strategy_risk
from src.simulation import aggregate_simulation_results, simulate_catastrophe_losses
from src.visualization import (
    plot_business_impact,
    plot_loss_distribution,
    plot_profit_distribution,
)


def main() -> None:
    data_dir = PROJECT_ROOT / "data"
    assets_dir = PROJECT_ROOT / "assets"
    reports_dir = PROJECT_ROOT / "reports"

    data_dir.mkdir(exist_ok=True)
    assets_dir.mkdir(exist_ok=True)
    reports_dir.mkdir(exist_ok=True)

    portfolio = generate_policy_portfolio(n_policies=5000, random_state=42)
    portfolio.to_csv(data_dir / "synthetic_policy_portfolio.csv", index=False)

    simulated = simulate_catastrophe_losses(
        portfolio,
        n_simulations=1000,
        event_probability=0.08,
        random_state=42,
    )
    aggregated = aggregate_simulation_results(simulated)
    summary = summarize_strategy_risk(aggregated, confidence=0.95)
    summary.to_csv(reports_dir / "strategy_risk_summary.csv", index=False)

    profit_a = aggregated.loc[
        aggregated["premium_strategy"] == "A_Flat_Pricing", "total_profit"
    ]
    profit_b = aggregated.loc[
        aggregated["premium_strategy"] == "B_Risk_Based_Pricing", "total_profit"
    ]

    ttest = stats.ttest_ind(profit_a, profit_b, equal_var=False)
    mann_whitney = stats.mannwhitneyu(profit_a, profit_b, alternative="two-sided")
    statistical_tests = pd.DataFrame(
        [
            {
                "test": "Welch t-test",
                "statistic": ttest.statistic,
                "p_value": ttest.pvalue,
            },
            {
                "test": "Mann-Whitney U",
                "statistic": mann_whitney.statistic,
                "p_value": mann_whitney.pvalue,
            },
        ]
    )
    statistical_tests.to_csv(reports_dir / "statistical_tests.csv", index=False)

    fig = plot_loss_distribution(aggregated)
    fig.tight_layout()
    fig.savefig(assets_dir / "loss_distribution.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig = plot_profit_distribution(aggregated)
    fig.tight_layout()
    fig.savefig(assets_dir / "profit_distribution.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig = plot_business_impact(summary)
    fig.tight_layout()
    fig.savefig(assets_dir / "business_impact.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    flat = summary.loc[summary["premium_strategy"] == "A_Flat_Pricing"].iloc[0]
    risk = summary.loc[summary["premium_strategy"] == "B_Risk_Based_Pricing"].iloc[0]
    profit_improvement = risk["mean_profit"] - flat["mean_profit"]
    loss_ratio_reduction = (
        flat["mean_portfolio_loss_ratio"] - risk["mean_portfolio_loss_ratio"]
    )
    tvar_reduction = flat["TVaR_95"] - risk["TVaR_95"]

    print("Analysis complete.")
    print(f"Mean profit improvement: INR {profit_improvement:,.0f}")
    print(f"Portfolio loss-ratio reduction: {loss_ratio_reduction:.2%}")
    print(f"Tail VaR reduction: INR {tvar_reduction:,.0f}")
    print(f"Saved summary: {reports_dir / 'strategy_risk_summary.csv'}")
    print(f"Saved charts: {assets_dir}")


if __name__ == "__main__":
    main()
