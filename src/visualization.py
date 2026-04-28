"""Visualization helpers."""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

STRATEGY_LABELS = {
    "A_Flat_Pricing": "Flat pricing",
    "B_Risk_Based_Pricing": "Risk-based pricing",
}

STRATEGY_COLORS = {
    "A_Flat_Pricing": "#687385",
    "B_Risk_Based_Pricing": "#12805c",
}


def _money_millions(value: float, _position: int) -> str:
    return f"INR {value / 1_000_000:.0f}M"


def _style_axis(ax) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.24)
    ax.set_axisbelow(True)


def plot_loss_distribution(aggregated: pd.DataFrame):
    """Plot simulated claim losses with tail-risk markers."""
    fig, ax = plt.subplots(figsize=(10, 5.8))
    for strategy, g in aggregated.groupby("premium_strategy"):
        color = STRATEGY_COLORS[strategy]
        label = STRATEGY_LABELS[strategy]
        ax.hist(g["total_claim"], bins=35, alpha=0.46, color=color, label=label)
        var_95 = g["total_claim"].quantile(0.95)
        ax.axvline(var_95, color=color, linestyle="--", linewidth=2)
        ax.text(var_95, ax.get_ylim()[1] * 0.90, "95% VaR", color=color, rotation=90)

    ax.set_title("Catastrophe Loss Tail Risk by Pricing Strategy", fontweight="bold")
    ax.set_xlabel("Total simulated claim loss")
    ax.set_ylabel("Simulation Count")
    ax.xaxis.set_major_formatter(FuncFormatter(_money_millions))
    ax.legend(frameon=False)
    _style_axis(ax)
    return fig


def plot_profit_distribution(aggregated: pd.DataFrame):
    """Plot simulated profit with average profit markers."""
    fig, ax = plt.subplots(figsize=(10, 5.8))
    for strategy, g in aggregated.groupby("premium_strategy"):
        color = STRATEGY_COLORS[strategy]
        label = STRATEGY_LABELS[strategy]
        ax.hist(g["total_profit"], bins=35, alpha=0.46, color=color, label=label)
        mean_profit = g["total_profit"].mean()
        ax.axvline(mean_profit, color=color, linestyle="--", linewidth=2)
        ax.text(
            mean_profit,
            ax.get_ylim()[1] * 0.88,
            "Mean profit",
            color=color,
            rotation=90,
        )

    ax.axvline(0, color="#b42318", linewidth=1.5, alpha=0.8)
    ax.set_title("Profit Distribution Under Catastrophe Uncertainty", fontweight="bold")
    ax.set_xlabel("Total simulated profit")
    ax.set_ylabel("Simulation Count")
    ax.xaxis.set_major_formatter(FuncFormatter(_money_millions))
    ax.legend(frameon=False)
    _style_axis(ax)
    return fig


def plot_business_impact(summary: pd.DataFrame):
    """Plot the core business decision metrics side by side."""
    ordered = summary.set_index("premium_strategy").loc[
        ["A_Flat_Pricing", "B_Risk_Based_Pricing"]
    ]
    labels = [STRATEGY_LABELS[strategy] for strategy in ordered.index]
    colors = [STRATEGY_COLORS[strategy] for strategy in ordered.index]

    metrics = [
        ("mean_profit", "Mean profit", "INR M"),
        ("mean_portfolio_loss_ratio", "Loss ratio", "%"),
        ("TVaR_95", "95% Tail VaR", "INR M"),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(13, 4.8))
    for ax, (column, title, unit) in zip(axes, metrics):
        values = ordered[column]
        if unit == "INR M":
            plot_values = values / 1_000_000
            ylabel = "INR millions"
            labels_on_bars = [f"{value:.1f}M" for value in plot_values]
        else:
            plot_values = values * 100
            ylabel = "Percent"
            labels_on_bars = [f"{value:.1f}%" for value in plot_values]

        bars = ax.bar(labels, plot_values, color=colors, width=0.58)
        ax.set_title(title, fontweight="bold")
        ax.set_ylabel(ylabel)
        ax.tick_params(axis="x", rotation=12)
        _style_axis(ax)

        upper_padding = max(plot_values) * 0.16 if max(plot_values) else 1
        ax.set_ylim(0, max(plot_values) + upper_padding)
        for bar, text in zip(bars, labels_on_bars):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                text,
                ha="center",
                va="bottom",
                fontweight="bold",
            )

    fig.suptitle("Business Impact: Profit, Loss Ratio, and Tail Risk", fontweight="bold")
    fig.tight_layout()
    return fig
