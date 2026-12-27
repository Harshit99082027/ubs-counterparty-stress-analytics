"""Simulated risk-factor histories and shock calibration. Not market or UBS data."""
import json
import numpy as np
rng=np.random.default_rng(7)
days=1250; factors=["Equity index","Rates 10Y","FX basket","Credit spread","Oil"]
vol=np.array([0.011,0.00045,0.005,0.00035,0.019]); drift=np.array([0.0003,0,0.00005,0,0.0002])
corr=np.array([[1,-.25,-.35,-.62,-.28],[-.25,1,.18,.30,-.12],[-.35,.18,1,.45,.22],[-.62,.30,.45,1,.25],[-.28,-.12,.22,.25,1]])
rets=rng.multivariate_normal(drift, np.outer(vol,vol)*corr, days)
# fat tails: 2% jump days
jump=rng.random(days)<0.02; rets[jump]*=rng.uniform(2.2,3.8,(jump.sum(),1))
# adverse 99.5% historical shock per factor (loss direction)
adverse=np.array([np.quantile(rets[:,0],0.005),np.quantile(rets[:,1],0.995),np.quantile(rets[:,2],0.005),np.quantile(rets[:,3],0.995),np.quantile(rets[:,4],0.005)])
normal=np.array([drift[0]-2.576*vol[0],2.576*vol[1],drift[2]-2.576*vol[2],2.576*vol[3],drift[4]-2.576*vol[4]])
ratio=np.abs(adverse/normal)
# portfolio sensitivities USDm per unit move; stress loss hist vs normal shocks
sens=np.array([-420,-5000,-260,-2500,-180],dtype=float)
loss_hist=float(-(sens*np.abs(adverse)).sum()*-1)  # magnitude below
loss_hist=float(np.abs(sens*adverse).sum()); loss_norm=float(np.abs(sens*normal).sum())
# backtest: 250d rolling normal shock, count exceedances of combined loss proxy
proxy=-(rets*np.abs(sens)).sum(axis=1)  # adverse-direction loss proxy, sign approx
exceed=0; total=0
for t in range(250,days):
    thresh=np.quantile(proxy[t-250:t],0.995); exceed+= proxy[t]>thresh; total+=1
# scenario narrative add-on: geopolitical oil+FX+credit joint move
addon=float(abs(sens[4]*0.12)+abs(sens[2]*0.05)+abs(sens[3]*0.006))
print(json.dumps({"days":days,"hist_shocks":[round(float(x),4) for x in adverse],
"tail_ratio_max":round(float(ratio.max()),2),"tail_ratio_factor":factors[int(ratio.argmax())],
"loss_hist_usdm":round(loss_hist,1),"loss_normal_usdm":round(loss_norm,1),
"understatement_pct":round(float((loss_hist/loss_norm-1)*100),1),
"backtest_exceedances":int(exceed),"backtest_days":total,
"geopolitical_addon_usdm":round(addon,1),"addon_vs_hist_pct":round(float(addon/loss_hist*100),1)},indent=2))
