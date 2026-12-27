"""Simulated fund portfolios. Not UBS, client or fund data."""
import json
import numpy as np
rng=np.random.default_rng(23)
n_funds=120; rows=[]
for f in range(n_funds):
    n=rng.integers(25,90); w=rng.dirichlet(np.ones(n)*rng.uniform(0.25,1.4))
    adv_share=rng.lognormal(-0.9,1.1,n)  # position / ADV
    liq_days=adv_share/0.20  # unwind at 20% ADV
    haircut=np.clip(0.01+0.22*np.sqrt(liq_days/10),0.01,0.55)
    stress_drop=rng.uniform(0.06,0.16)
    loss=float((w*(stress_drop+haircut)).sum())
    hhi=float((w**2).sum()); top5=float(np.sort(w)[::-1][:5].sum())
    illiq=float(w[liq_days>5].sum())
    rows.append((loss,hhi,top5,illiq,float((w*liq_days).sum())))
a=np.array(rows); loss,hhi,top5,illiq,days=a.T
hi=illiq>np.quantile(illiq,0.75)
# action: cap illiquid (>5d) at 15% NAV, redeploy to liquid names, scenario recompute approx
loss2=loss.copy(); excess=np.maximum(illiq-0.15,0); loss2=loss-excess*0.28
print(json.dumps({"funds":n_funds,"median_loss_pct":round(float(np.median(loss)*100),1),
"p90_loss_pct":round(float(np.quantile(loss,0.9)*100),1),
"hi_illiq_loss_pct":round(float(loss[hi].mean()*100),1),"lo_illiq_loss_pct":round(float(loss[~hi].mean()*100),1),
"corr_illiq_loss":round(float(np.corrcoef(illiq,loss)[0,1]),2),"corr_hhi_loss":round(float(np.corrcoef(hhi,loss)[0,1]),2),
"funds_illiq_over15":int((illiq>0.15).sum()),"loss_reduction_pp":round(float((loss.mean()-loss2.mean())*100),2),
"p90_after_pct":round(float(np.quantile(loss2,0.9)*100),1)},indent=2))
