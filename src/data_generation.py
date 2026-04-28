"""Synthetic insurance portfolio generation for CAT-risk A/B testing."""

from __future__ import annotations

import numpy as np
import pandas as pd


def generate_policy_portfolio(n_policies: int = 5000, random_state: int = 42) -> pd.DataFrame:
    """Generate a synthetic property-insurance portfolio.

    Strategy A uses flat premium pricing.
    Strategy B uses risk-based premium pricing.
    """
    rng = np.random.default_rng(random_state)

    cities = np.array(["Mumbai", "Thane", "Navi Mumbai", "Pune", "Ratnagiri", "Raigad"])
    city_risk_base = {
        "Mumbai": 0.82,
        "Thane": 0.68,
        "Navi Mumbai": 0.62,
        "Pune": 0.35,
        "Ratnagiri": 0.74,
        "Raigad": 0.79,
    }

    city = rng.choice(cities, size=n_policies, p=[0.28, 0.18, 0.16, 0.16, 0.10, 0.12])
    property_value = rng.lognormal(mean=np.log(4_500_000), sigma=0.45, size=n_policies)
    property_value = np.clip(property_value, 800_000, 25_000_000)

    building_age = rng.integers(1, 45, size=n_policies)
    flood_zone = rng.choice(["Low", "Medium", "High"], size=n_policies, p=[0.40, 0.38, 0.22])
    flood_zone_factor = pd.Series(flood_zone).map({"Low": 0.15, "Medium": 0.45, "High": 0.78}).to_numpy()
    city_factor = pd.Series(city).map(city_risk_base).to_numpy()

    hazard_score = (
        0.55 * city_factor
        + 0.35 * flood_zone_factor
        + 0.10 * (building_age / building_age.max())
        + rng.normal(0, 0.06, n_policies)
    )
    hazard_score = np.clip(hazard_score, 0.05, 0.98)

    strategy = rng.choice(["A_Flat_Pricing", "B_Risk_Based_Pricing"], size=n_policies, p=[0.50, 0.50])

    flat_premium_rate = 0.012
    risk_based_rate = 0.007 + 0.014 * hazard_score
    premium_amount = np.where(
        strategy == "A_Flat_Pricing",
        property_value * flat_premium_rate,
        property_value * risk_based_rate,
    )

    portfolio = pd.DataFrame(
        {
            "policy_id": np.arange(1, n_policies + 1),
            "city": city,
            "property_value": property_value.round(2),
            "building_age": building_age,
            "flood_zone": flood_zone,
            "hazard_score": hazard_score.round(4),
            "premium_strategy": strategy,
            "premium_amount": premium_amount.round(2),
        }
    )
    return portfolio


if __name__ == "__main__":
    df = generate_policy_portfolio()
    df.to_csv("data/synthetic_policy_portfolio.csv", index=False)
    print(f"Saved {len(df):,} policies to data/synthetic_policy_portfolio.csv")
