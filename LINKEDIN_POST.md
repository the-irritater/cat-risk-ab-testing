# LinkedIn Post Draft

I built an insurance analytics project that tests whether risk-based pricing can protect profitability better than flat pricing under catastrophe-risk scenarios.

The business problem: insurers need to price policies before knowing whether rare but severe events will occur. A flat pricing strategy is simple, but it can undercharge high-risk policies and weaken portfolio performance during extreme-loss years.

What I did:

- Created a synthetic property-insurance portfolio
- Compared flat pricing vs risk-based pricing using A/B testing logic
- Simulated catastrophe losses using Monte Carlo methods
- Measured profit, loss ratio, VaR, Tail VaR, and negative-profit probability
- Applied Welch t-test and Mann-Whitney U test to validate the difference

Key results:

- Risk-based pricing improved mean simulated profit by INR 37.2M
- Portfolio loss ratio dropped by 6.59 percentage points
- 95% Tail VaR reduced by INR 9.2M
- Statistical tests showed the profit difference was significant

The main learning: risk-based pricing does not remove catastrophe losses, but it improves premium adequacy so the portfolio is better prepared to absorb those losses.

Business recommendation: adopt risk-based pricing for catastrophe-exposed segments, while pairing it with fairness, affordability, regulatory, and explainability checks before production use.

Tools used: Python, pandas, NumPy, SciPy, Matplotlib, Jupyter Notebook, Streamlit.
