import sys, json, numpy as np
from pathlib import Path
S=Path(sys.argv[1]); H=Path.home()/"Downloads"
from ultralytics import YOLO
from ultralytics.utils import metrics as M, nms
orig=nms.non_max_suppression
def more(*a,**k): k["max_time_img"]=10.0; return orig(*a,**k)
nms.non_max_suppression=more
REC=[]
_orig=M.DetMetrics.update_stats
def rec(self, stat):
    REC.append({k:np.array(stat[k]).copy() for k in ("tp","conf","pred_cls","target_cls")}); return _orig(self, stat)
M.DetMetrics.update_stats=rec
W={"Baseline":H/"Drone_XAI_Bildiri_Projesi_duzeltilmis/Drone_XAI_Bildiri_Projesi/calisma/1280_deneyi/egitimler/ilk100_1280_earlystop/weights/best.pt",
   "XAI":H/"Drone_XAI_Bildiri_Projesi_duzeltilmis/Drone_XAI_Bildiri_Projesi/calisma/1280_deneyi/egitimler/ilk100_xai100_1280_earlystop/weights/best.pt",
   "Random":H/"testt3/rastgele_200_yeni_egitim/runs/random_100/weights/best.pt"}
per={}
for n,w in W.items():
    REC.clear()
    m=YOLO(str(w)).val(data=str(S/"eval/out/full.yaml"),split="test",imgsz=1280,batch=2,conf=0.001,iou=0.7,max_det=300,workers=0,plots=False,verbose=False,project=str(S/"eval/out/runs"),name="bs_"+n,exist_ok=True)
    per[n]=list(REC); print(n,len(REC),"imgs  official mAP50-95",round(m.box.map,4))
def score(recs, idx):
    tp=np.concatenate([recs[i]["tp"] for i in idx]); cf=np.concatenate([recs[i]["conf"] for i in idx])
    pc=np.concatenate([recs[i]["pred_cls"] for i in idx]); tc=np.concatenate([recs[i]["target_cls"] for i in idx])
    r=M.ap_per_class(tp,cf,pc,tc)
    ap=r[5]; cls=r[6]  # ap shape (nc,10)
    out={int(c):float(ap[i].mean()) for i,c in enumerate(cls)}
    return float(np.mean([out.get(0,0.0),out.get(1,0.0)])), out.get(0,np.nan), out.get(1,np.nan)
N=len(per["XAI"]); allidx=np.arange(N)
for n in per: print(n,"recomputed full", [round(x,4) for x in score(per[n],allidx)])
rng=np.random.default_rng(42); B=2000
pairs=[("Random","XAI"),("XAI","Baseline"),("Random","Baseline")]
D={p:[] for p in pairs}; Dc={p:[] for p in pairs}
for b in range(B):
    idx=rng.integers(0,N,N)
    s={n:score(per[n],idx) for n in per}
    for a,c in pairs:
        D[(a,c)].append(s[a][0]-s[c][0]); Dc[(a,c)].append((s[a][1]-s[c][1], s[a][2]-s[c][2]))
res={}
for p in pairs:
    d=np.array(D[p])*100; dc=np.array(Dc[p])*100
    res[f"{p[0]}-{p[1]}"]=dict(overall_mean=float(d.mean()),ci95=[float(np.percentile(d,2.5)),float(np.percentile(d,97.5))],p_le0=float((d<=0).mean()),
        person_ci95=[float(np.nanpercentile(dc[:,0],2.5)),float(np.nanpercentile(dc[:,0],97.5))],
        vehicle_ci95=[float(np.nanpercentile(dc[:,1],2.5)),float(np.nanpercentile(dc[:,1],97.5))])
    print(p, json.dumps(res[f"{p[0]}-{p[1]}"]))
json.dump(res,open(S/"eval/bootstrap_results.json","w"),indent=1)
