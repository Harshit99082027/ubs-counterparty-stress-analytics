# Fund Liquidity, Concentration and Unwind Stress Analyser

Simulated scenario analysis built for counterparty credit risk stress testing practice. All data are simulated and labelled as such; no UBS, client, fund or live market data are used.

Run: `python3 analysis.py`

The script prints the metrics quoted on the CV: finding, action taken in scenario, and impact.

## Finding, action, impact (simulated)
- Finding: across 120 simulated funds, high-illiquidity funds lose 24.7% versus 22.8% for low-illiquidity funds; illiquid-share correlation with loss is 0.33 while concentration (HHI) correlation is -0.08.
- Action: cap holdings needing over 5 days to unwind at 15% of NAV in scenario.
- Impact: mean scenario loss falls 1.79 percentage points and p90 loss falls to 25.9%, so liquidity caps beat concentration caps.
