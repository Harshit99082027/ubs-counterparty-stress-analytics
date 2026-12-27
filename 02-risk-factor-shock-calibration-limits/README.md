# Risk Factor Shock Calibration and Stress Limit Backtest

Simulated scenario analysis built for counterparty credit risk stress testing practice. All data are simulated and labelled as such; no UBS, client, fund or live market data are used.

Run: `python3 analysis.py`

The script prints the metrics quoted on the CV: finding, action taken in scenario, and impact.

## Finding, action, impact (simulated)
- Finding: over 1,250 simulated days, historical 99.5% shocks produce USD 35.6m loss versus USD 31.9m under normal shocks, an 11.6% understatement; the 10Y rates tail ratio of 1.19x is the largest.
- Action: calibrate shocks historically and backtest limits (10 exceedances in 1,000 days), then add a geopolitical narrative scenario.
- Impact: the narrative add-on is USD 49.6m, 139.1% of historical-shock loss, showing narrative scenarios capture risk history misses.
