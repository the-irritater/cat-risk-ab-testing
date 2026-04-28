# Catastrophe Risk A/B Testing for Insurance Pricing

**Author:** Sanman Kadam  
**Project description:** A business-focused insurance analytics project that uses A/B testing, Monte Carlo simulation, and catastrophe-risk metrics to compare flat pricing with risk-based pricing.  
**Topics:** `insurance-analytics`, `ab-testing`, `catastrophe-risk`, `monte-carlo-simulation`, `risk-modelling`, `python`, `streamlit`, `data-science`

This project analyzes how catastrophe-risk factors influence insurance pricing outcomes using A/B testing, Monte Carlo simulation, and statistical modelling. It compares flat premium pricing against risk-based pricing to support a real business decision: **which pricing strategy better protects profitability when rare but severe losses occur?**

![Business impact comparison](assets/business_impact.png)

## Problem Statement

Insurance companies must price policies before knowing whether floods, cyclones, or other catastrophe events will occur. Flat pricing is simple, but it can undercharge high-risk policies and overcharge safer ones.

**Decision being made:** Should an insurer continue using flat premium pricing or shift toward risk-based pricing?

**Who benefits:** Pricing teams, underwriting teams, risk managers, and portfolio strategy teams.

**Why it matters:** A pricing strategy can look profitable in normal years but fail during extreme-loss years. The business needs pricing that improves premium adequacy while keeping tail risk visible.

## Approach

- Generated a synthetic property-insurance portfolio with property value, city, flood zone, building age, hazard score, and premium strategy.
- Assigned policies to two A/B groups: flat pricing and risk-based pricing.
- Simulated catastrophe-event occurrence and intensity across 1,000 Monte Carlo runs.
- Estimated policy-level claim amounts and aggregated them into portfolio-level outcomes.
- Compared strategies using profit, loss ratio, VaR, Tail VaR, and negative-profit probability.
- Validated the profit difference using Welch t-test and Mann-Whitney U test.

## Key Insights

- Risk-based pricing improved mean simulated profit by **INR 37.2M**.
- Portfolio loss ratio fell from **32.23%** to **25.64%**, a **6.59 percentage-point reduction**.
- 95% Tail Value at Risk decreased by **INR 9.2M**.
- Both statistical tests showed a significant profit difference between strategies.
- Risk-based pricing does not eliminate catastrophe losses; it improves premium adequacy so the portfolio can absorb those losses better.

## Decision Recommendation

Based on the simulation results, **risk-based pricing is the recommended strategy** for this portfolio.

The business should prioritize risk-based pricing for catastrophe-exposed segments because it produces higher expected profit, a lower loss ratio, and improved tail-risk performance. Before production use, this recommendation should be paired with fairness, affordability, regulatory, and explainability review.

## Results

| Metric | Flat Pricing | Risk-Based Pricing | Impact |
|---|---:|---:|---:|
| Mean total premium | INR 149.8M | INR 186.6M | +INR 36.8M |
| Expected claim loss | INR 48.3M | INR 47.8M | -INR 0.4M |
| Mean profit | INR 101.5M | INR 138.7M | +INR 37.2M |
| Mean portfolio loss ratio | 32.23% | 25.64% | -6.59 pp |
| 95% VaR | INR 443.3M | INR 441.3M | -INR 2.0M |
| 95% TVaR | INR 826.2M | INR 817.0M | -INR 9.2M |
| Probability of negative profit | 6.9% | 6.8% | -0.1 pp |

Statistical tests on simulated portfolio profit:

| Test | Statistic | P-value |
|---|---:|---:|
| Welch t-test | -4.3177 | 0.000017 |
| Mann-Whitney U | 70,124 | < 0.000001 |

## Visual Storytelling

### Business Impact

![Business impact comparison](assets/business_impact.png)

### Catastrophe Loss Tail Risk

![Simulated catastrophe loss distribution by pricing strategy](assets/loss_distribution.png)

### Profit Under Uncertainty

![Simulated profit distribution by pricing strategy](assets/profit_distribution.png)

## Repository Structure

```text
cat-risk-ab-testing/
|-- README.md
|-- notebooks/
|   `-- cat_risk_ab_testing.ipynb
|-- data/
|   `-- synthetic_policy_portfolio.csv
|-- assets/
|   |-- business_impact.png
|   |-- loss_distribution.png
|   `-- profit_distribution.png
|-- reports/
|   |-- statistical_tests.csv
|   `-- strategy_risk_summary.csv
|-- scripts/
|   `-- run_analysis.py
|-- src/
|   |-- data_generation.py
|   |-- metrics.py
|   |-- simulation.py
|   `-- visualization.py
|-- app/
|   `-- streamlit_app.py
|-- tests/
|   `-- test_pipeline.py
`-- requirements.txt
```

## How to Run

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the full reproducible analysis:

```bash
python scripts/run_analysis.py
```

Run tests:

```bash
python -m unittest discover -s tests
```

Open the notebook:

```bash
jupyter notebook notebooks/cat_risk_ab_testing.ipynb
```

Run the Streamlit dashboard:

```bash
streamlit run app/streamlit_app.py
```

## Tools Used

- Python
- pandas
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook
- Streamlit
- unittest

## Why This Is More Than a Basic A/B Test

Most A/B tests compare average conversion rates, click rates, or revenue. Insurance pricing decisions also require downside-risk analysis because rare catastrophe events can dominate portfolio performance.

This project extends A/B testing by adding catastrophe-event frequency and severity, policy-level claims simulation, portfolio aggregation, VaR, Tail VaR, and non-parametric testing for skewed outcomes.

## Limitations

This is an educational simulation, not a production actuarial or regulatory pricing model. A real catastrophe model would require detailed geospatial exposure data, historical hazard data, engineering-based vulnerability curves, policy terms, reinsurance structures, capital assumptions, and regulatory review.

## Portfolio / Resume Bullet

Built a catastrophe-risk A/B testing framework in Python using Monte Carlo simulation, VaR/TVaR, statistical testing, and a Streamlit dashboard to compare flat vs risk-based insurance pricing under extreme-event scenarios.
