"""Simulated counterparty stress exposure. Not UBS or live portfolio data."""
import json
import numpy as np
rng=np.random.default_rng(41)
n_cp, n_pos = 180, 14000
assets=np.array(["Equities","Rates","FX","Credit","Commodities"])
shocks={"Equities":-0.28,"Rates":0.018,"FX":-0.12,"Credit":0.035,"Commodities":-0.22}  # price/spread shocks
dur={"Equities":1,"Rates":6.5,"FX":1,"Credit":4.2,"Commodities":1}
cp=rng.integers(0,n_cp,n_pos); asset=rng.choice(assets,n_pos,p=[.28,.24,.18,.18,.12])
notional=rng.lognormal(14.2,1.1,n_pos)/1e6  # USD m
delta=rng.normal(0.15,0.75,n_pos).clip(-1.5,1.5)
# wrong-way: some counterparties concentrated in equities/credit get worse delta under stress
ww = np.isin(cp, rng.choice(n_cp,25,replace=False))
pnl=np.array([notional[i]*delta[i]*(shocks[asset[i]]*dur[asset[i]] if asset[i] in("Rates","Credit") else shocks[asset[i]]) for i in range(n_pos)])
pnl=np.where(ww & np.isin(asset,["Equities","Credit"]), pnl*1.35, pnl)
exposure=np.zeros(n_cp); base_exp=rng.lognormal(2.2,0.9,n_cp)
for i in range(n_cp): exposure[i]=max(base_exp[i]-pnl[cp==i].sum(),0)  # loss increases exposure owed
limit=base_exp*1.8
breach=exposure>limit
top=np.argsort(exposure)[::-1][:18]  # top 10%
share_top=exposure[top].sum()/exposure.sum()
by_asset={a: float(-pnl[asset==a].sum()) for a in assets}
total_loss=float(-pnl.sum()); eq_cr=(by_asset["Equities"]+by_asset["Credit"])/total_loss
# action scenario: cut equity/credit delta 30% for top-decile counterparties
pnl2=pnl.copy(); mask=np.isin(cp,top) & np.isin(asset,["Equities","Credit"]) & (pnl<0); pnl2[mask]*=0.7
exp2=np.array([max(base_exp[i]-pnl2[cp==i].sum(),0) for i in range(n_cp)])
print(json.dumps({"counterparties":n_cp,"positions":n_pos,"breaches":int(breach.sum()),"breach_pct":round(float(breach.mean()*100),1),
"top10_share_pct":round(float(share_top*100),1),"eq_credit_loss_share_pct":round(float(eq_cr*100),1),
"stress_loss_usdm":round(total_loss,1),"exposure_reduction_pct":round(float((1-exp2.sum()/exposure.sum())*100),1),
"breaches_after":int((exp2>limit).sum())},indent=2))
print("top_decile_exposure_reduction_pct", round(float((1-exp2[top].sum()/exposure[top].sum())*100),1))
print("breach_excess_reduction_pct", round(float((1-np.maximum(exp2-limit,0).sum()/np.maximum(exposure-limit,0).sum())*100),1))
