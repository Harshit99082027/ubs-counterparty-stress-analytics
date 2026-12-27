# Counterparty Stress Exposure and Driver Monitor

Simulated scenario analysis built for counterparty credit risk stress testing practice. All data are simulated and labelled as such; no UBS, client, fund or live market data are used.

Run: `python3 analysis.py`

The script prints the metrics quoted on the CV: finding, action taken in scenario, and impact.

## Finding, action, impact (simulated)
- Finding: across 180 simulated counterparties and 14,000 positions, the top decile holds 29.7% of stressed exposure and equities plus credit drive 72.7% of USD 420.5m stress loss; 29 counterparties (16.1%) breach limits.
- Action: cut top-decile equity/credit delta by 30% in scenario.
- Impact: breach excess falls 13.4% and top-decile exposure falls 5.8%, showing targeted delta cuts beat blanket limit cuts.
