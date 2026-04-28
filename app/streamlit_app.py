"""Streamlit dashboard for CAT-risk A/B testing."""

import os
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache" / "matplotlib"))
sys.path.append(str(ROOT))

from src.data_generation import generate_policy_portfolio
from src.metrics import summarize_strategy_risk
from src.simulation import aggregate_simulation_results, simulate_catastrophe_losses
from src.visualization import (
    plot_business_impact,
    plot_loss_distribution,
    plot_profit_distribution,
)

st.set_page_config(page_title="CAT Risk A/B Testing", layout="wide")

st.title("CAT Risk A/B Testing: Insurance Pricing Strategies")
st.write(
    "Compare flat premium pricing vs risk-based pricing under simulated catastrophe events."
)

with st.sidebar:
    st.header("Simulation Settings")
    n_policies = st.slider("Number of policies", 1000, 10000, 5000, 500)
    n_simulations = st.slider("Monte Carlo simulations", 100, 3000, 1000, 100)
    event_probability = st.slider("Catastrophe event probability", 0.01, 0.20, 0.08, 0.01)
    confidence = st.selectbox("Risk confidence level", [0.90, 0.95, 0.99], index=1)
    run = st.button("Run simulation")

if run:
    portfolio = generate_policy_portfolio(n_policies=n_policies, random_state=42)
    simulated = simulate_catastrophe_losses(
        portfolio,
        n_simulations=n_simulations,
        event_probability=event_probability,
        random_state=42,
    )
    aggregated = aggregate_simulation_results(simulated)
    summary = summarize_strategy_risk(aggregated, confidence=confidence)

    st.subheader("Portfolio Sample")
    st.dataframe(portfolio.head(20), use_container_width=True)

    st.subheader("Strategy Risk Summary")
    st.dataframe(summary, use_container_width=True)

    st.subheader("Business Impact")
    st.pyplot(plot_business_impact(summary))

    col1, col2 = st.columns(2)
    with col1:
        st.pyplot(plot_loss_distribution(aggregated))
    with col2:
        st.pyplot(plot_profit_distribution(aggregated))

    st.subheader("Business Interpretation")
    flat = summary[summary["premium_strategy"] == "A_Flat_Pricing"].iloc[0]
    risk = summary[summary["premium_strategy"] == "B_Risk_Based_Pricing"].iloc[0]
    profit_diff = risk["mean_profit"] - flat["mean_profit"]
    loss_ratio_diff = flat["mean_portfolio_loss_ratio"] - risk["mean_portfolio_loss_ratio"]

    st.write(
        f"Risk-based pricing changed average profit by INR {profit_diff:,.0f} and reduced "
        f"portfolio loss ratio by {loss_ratio_diff:.2%} compared with flat pricing."
    )
else:
    st.info("Choose simulation settings and click Run simulation.")
