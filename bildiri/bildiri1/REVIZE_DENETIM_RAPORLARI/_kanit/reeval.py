"""Denetim amaçlı yeniden değerlendirme. Eğitim yok; kaynak dosyalar değişmez. Çıktı scratchpad'e."""
import sys, json, hashlib, os, csv, shutil, bisect, re
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
H = Path.home()/"Downloads"
PR = H/"Drone_XAI_Bildiri_Projesi_duzeltilmis"/"Drone_XAI_Bildiri_Projesi"/"calisma"
W = {
 "Baseline_100": PR/"1280_deneyi/egitimler/ilk100_1280_earlystop/weights/best.pt",
 "XAI_200": PR/"1280_deneyi/egitimler/ilk100_xai100_1280_earlystop/weights/best.pt",
 "Random_200": H/"testt3/rastgele_200_yeni_egitim/runs/random_100/weights/best.pt",
}
TEST_A = PR/"veri_kumeleri/ilk100/test/images"
TEST_B = PR/"1280_deneyi/veri_kumeleri/ilk100_xai100/test/images"
def h(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def dirhash(d): return {f.name:h(f) for f in sorted(Path(d).glob("*.jpg"))}
ha, hb = dirhash(TEST_A), dirhash(TEST_B)
info = {"testA_n":len(ha),"testB_n":len(hb),"same_test_images":ha==hb}
la = {f.name:h(f) for f in sorted((TEST_A.parent/"labels").glob("*.txt"))}
lb = {f.name:h(f) for f in sorted((TEST_B.parent/"labels").glob("*.txt"))}
info["same_test_labels"] = la==lb
# subset test set: drop test frames within +-30 frames of any random-added train frame
rand = [int(x) for x in open(OUT.parent/"random_added_frames.txt").read().split()]
rs = sorted(rand)
def near(k):
    i=bisect.bisect_left(rs,k); return min(abs(k-rs[j]) for j in (i-1,i) if 0<=j<len(rs))
sub = OUT/"test_subset"; (sub/"images").mkdir(parents=True, exist_ok=True); (sub/"labels").mkdir(parents=True, exist_ok=True)
dropped=[]
for f in sorted(TEST_A.glob("*.jpg")):
    k=int(re.search(r'(\d+)\.jpg$',f.name).group(1))
    if near(k)<=30: dropped.append(k); continue
    shutil.copy2(f, sub/"images"/f.name); shutil.copy2(TEST_A.parent/"labels"/(f.stem+".txt"), sub/"labels"/(f.stem+".txt"))
info["subset_dropped_test_frames"]=dropped
yfull = OUT/"full.yaml"; yfull.write_text(f"path: .\ntrain: {TEST_A}\nval: {TEST_A}\ntest: {TEST_A}\nnc: 2\nnames:\n  0: person\n  1: vehicle\n")
ysub = OUT/"subset.yaml"; ysub.write_text(f"path: .\ntrain: {sub/'images'}\nval: {sub/'images'}\ntest: {sub/'images'}\nnc: 2\nnames:\n  0: person\n  1: vehicle\n")
from ultralytics import YOLO
from ultralytics.utils import LOGGER, nms
import logging
orig = nms.non_max_suppression
def more(*a, **k): k["max_time_img"]=10.0; return orig(*a, **k)
nms.non_max_suppression = more
class C(logging.Handler):
    def __init__(s): super().__init__(logging.WARNING); s.m=[]
    def emit(s,r):
        if "NMS time limit" in r.getMessage(): s.m.append(r.getMessage())
col=C(); LOGGER.addHandler(col)
res={"info":info}
for setname,y in (("full",yfull),("subset",ysub)):
    for name,w in W.items():
        n0=len(col.m)
        m = YOLO(str(w)).val(data=str(y), split="test", imgsz=1280, batch=2, conf=0.001, iou=0.7, max_det=300,
                            workers=0, project=str(OUT/"runs"), name=f"{setname}_{name}", exist_ok=True, plots=False, verbose=False)
        b=m.box
        p,r,ap50,ap = b.p.tolist(), b.r.tolist(), b.ap50.tolist(), b.ap.tolist()
        res[f"{setname}/{name}"]=dict(P=b.mp,R=b.mr,mAP50=b.map50,mAP5095=b.map,
            per_class={int(c):dict(P=p[i],R=r[i],mAP50=ap50[i],mAP5095=ap[i]) for i,c in enumerate(b.ap_class_index)},
            nt=m.nt_per_class.tolist() if hasattr(m,'nt_per_class') else None, nms_warnings=len(col.m)-n0)
        json.dump(res, open(OUT/"reeval_results.json","w"), indent=1, default=float)
        print(setname,name,round(b.map,4), flush=True)
nms.non_max_suppression = orig
print("DONE")
