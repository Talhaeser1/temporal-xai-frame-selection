"""Revizyon icin yalnizca-cikarim analizi (egitim YOK, kaynak dosyalar degismez).

1) A7: Baseline_100, XAI_200, Random_200 best.pt agirliklari ayni sabit 100 goruntuluk
   testte ayni protokolle degerlendirilir (imgsz 1280, batch 2, conf 0.001, IoU 0.7,
   max_det 300, NMS sure siniri 10 s/goruntu).
2) B5: Rastgele kolun test bolgesindeki (>= 9420) eklenmis karelerine +-30 kare
   yakin test goruntuleri cikarilarak kesifsel duyarlilik analizi.
3) D1: Gercek tahmin istatistiklerinden goruntu duzeyinde eslestirilmis bootstrap
   (2000 tekrar, seed 42). Yalnizca test orneklemesi belirsizligi.

Test verisi bu klasore KOPYALANIR; Ultralytics'in labels.cache dosyasi kaynak
klasorlere yazilmaz. Kullanim:  python -I analiz_yeniden_degerlendirme.py
"""
import bisect
import csv
import hashlib
import json
import logging
import re
import shutil
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(__file__).resolve().parent / "cikti"
OUT.mkdir(parents=True, exist_ok=True)
H = Path.home() / "Downloads"
PR = H / "Drone_XAI_Bildiri_Projesi_duzeltilmis" / "Drone_XAI_Bildiri_Projesi" / "calisma"
W = {
    "Baseline_100": PR / "1280_deneyi/egitimler/ilk100_1280_earlystop/weights/best.pt",
    "XAI_200": PR / "1280_deneyi/egitimler/ilk100_xai100_1280_earlystop/weights/best.pt",
    "Random_200": H / "testt3/rastgele_200_yeni_egitim/runs/random_100/weights/best.pt",
}
TEST_A = PR / "veri_kumeleri/ilk100/test"                      # Random_200 data.yaml test yolu
TEST_B = PR / "1280_deneyi/veri_kumeleri/ilk100_xai100/test"   # XAI_200 test kopyasi
SECIM = H / "testt3/deney_rastgele_yeni/secim_kaydi.csv"
MANIFEST_TEST = PR / "manifest/test.csv"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def dirhash(d, pat):
    return {f.name: sha(f) for f in sorted(Path(d).glob(pat))}


info = {"weights_sha256": {k: sha(v) for k, v in W.items()}}
ia, ib = dirhash(TEST_A / "images", "*.jpg"), dirhash(TEST_B / "images", "*.jpg")
la, lb = dirhash(TEST_A / "labels", "*.txt"), dirhash(TEST_B / "labels", "*.txt")
info.update(test_images_A=len(ia), test_images_B=len(ib),
            same_test_images=ia == ib, same_test_labels=la == lb)
assert ia == ib and la == lb and len(ia) == 100, "Test kumeleri ayni degil!"

# Rastgele kolun eklenen kareleri dogrudan secim kaydindan
sel = list(csv.DictReader(open(SECIM, encoding="utf-8-sig")))
rand = sorted(int(r["kare_no"]) for r in sel if r["grup"] == "02_rastgele_100")
assert len(rand) == 100
test_frames = sorted(int(float(r["frame"])) for r in csv.DictReader(open(MANIFEST_TEST, encoding="utf-8-sig")))
val_frames = sorted(int(float(r["frame"]))
                    for r in csv.DictReader(open(PR / "manifest/val.csv", encoding="utf-8-sig")))
info["random_frames_in_val_or_test_region"] = [f for f in rand if f >= 8896]
info["random_nearest_test_val"] = {
    f: {"nearest_test": min(abs(f - t) for t in test_frames),
        "nearest_val": min(abs(f - v) for v in val_frames)} for f in rand if f >= 8896}


def near(k):
    i = bisect.bisect_left(rand, k)
    return min(abs(k - rand[j]) for j in (i - 1, i) if 0 <= j < len(rand))


# Test verisini kopyala (tam + alt kume)
full, sub = OUT / "data/test_full", OUT / "data/test_subset"
for d in (full, sub):
    if d.exists():
        shutil.rmtree(d)
    (d / "images").mkdir(parents=True)
    (d / "labels").mkdir(parents=True)
dropped = []
for f in sorted((TEST_A / "images").glob("*.jpg")):
    k = int(re.search(r"(\d+)\.jpg$", f.name).group(1))
    lab = TEST_A / "labels" / (f.stem + ".txt")
    shutil.copy2(f, full / "images" / f.name)
    shutil.copy2(lab, full / "labels" / lab.name)
    if near(k) <= 30:
        dropped.append(k)
        continue
    shutil.copy2(f, sub / "images" / f.name)
    shutil.copy2(lab, sub / "labels" / lab.name)
info["subset_rule"] = "test frames within +-30 frames of any random-added training frame removed"
info["subset_dropped_test_frames"] = dropped
info["subset_n_images"] = 100 - len(dropped)

yamls = {}
for name, d in (("full", full), ("subset", sub)):
    y = OUT / f"{name}.yaml"
    y.write_text(f"path: {d.as_posix()}\ntrain: images\nval: images\ntest: images\n"
                 "nc: 2\nnames:\n  0: person\n  1: vehicle\n", encoding="utf-8")
    yamls[name] = y

from ultralytics import YOLO, __version__ as UV  # noqa: E402
from ultralytics.utils import LOGGER, nms  # noqa: E402
from ultralytics.utils import metrics as M  # noqa: E402

info["ultralytics"] = UV
orig_nms = nms.non_max_suppression


def nms_10s(*a, **k):
    k["max_time_img"] = 10.0
    return orig_nms(*a, **k)


nms.non_max_suppression = nms_10s


class Warn(logging.Handler):
    def __init__(self):
        super().__init__(logging.WARNING)
        self.m = []

    def emit(self, r):
        if "NMS time limit" in r.getMessage():
            self.m.append(r.getMessage())


wl = Warn()
LOGGER.addHandler(wl)
REC = []
orig_upd = M.DetMetrics.update_stats


def rec(self, stat):
    REC.append({k: np.array(stat[k]).copy() for k in ("tp", "conf", "pred_cls", "target_cls")}
               | {"im_name": stat["im_name"]})
    return orig_upd(self, stat)


M.DetMetrics.update_stats = rec

res = {"info": info}
per_image = {}
for setname, y in yamls.items():
    for name, w in W.items():
        REC.clear()
        n0 = len(wl.m)
        m = YOLO(str(w)).val(data=str(y), split="test", imgsz=1280, batch=2, conf=0.001, iou=0.7,
                             max_det=300, workers=0, project=str(OUT / "runs"),
                             name=f"{setname}_{name}", exist_ok=True, plots=False, verbose=False)
        b = m.box
        res[f"{setname}/{name}"] = dict(
            P=b.mp, R=b.mr, mAP50=b.map50, mAP5095=b.map,
            per_class={int(c): dict(P=b.p[i], R=b.r[i], mAP50=b.ap50[i], mAP5095=b.ap[i])
                       for i, c in enumerate(b.ap_class_index)},
            n_images=len(REC), nms_warnings=len(wl.m) - n0)
        if setname == "full":
            per_image[name] = list(REC)
        print(setname, name, "mAP50-95", round(float(b.map), 4), "NMS warnings", len(wl.m) - n0, flush=True)
        json.dump(res, open(OUT / "yeniden_degerlendirme_sonuclari.json", "w", encoding="utf-8"),
                  indent=1, default=float)
nms.non_max_suppression = orig_nms
M.DetMetrics.update_stats = orig_upd


# ---- D1: bootstrap (gercek tahminlerden) ----
def score(recs, idx):
    tp = np.concatenate([recs[i]["tp"] for i in idx])
    cf = np.concatenate([recs[i]["conf"] for i in idx])
    pc = np.concatenate([recs[i]["pred_cls"] for i in idx])
    tc = np.concatenate([recs[i]["target_cls"] for i in idx])
    r = M.ap_per_class(tp, cf, pc, tc)
    ap, cls = r[5], r[6]
    out = {int(c): float(ap[i].mean()) for i, c in enumerate(cls)}
    return float(np.mean([out.get(0, 0.0), out.get(1, 0.0)])), out.get(0, np.nan), out.get(1, np.nan)


names = [r["im_name"] for r in per_image["XAI_200"]]
for n in per_image:  # ayni goruntu sirasini dogrula
    assert [r["im_name"] for r in per_image[n]] == names
N = len(names)
allidx = np.arange(N)
check = {n: [round(x * 100, 2) for x in score(per_image[n], allidx)] for n in per_image}
print("recomputed full (overall, person, vehicle %):", check)
rng = np.random.default_rng(42)
B = 2000
pairs = [("Random_200", "XAI_200"), ("XAI_200", "Baseline_100"), ("Random_200", "Baseline_100")]
D = {p: [] for p in pairs}
Dc = {p: [] for p in pairs}
for _ in range(B):
    idx = rng.integers(0, N, N)
    s = {n: score(per_image[n], idx) for n in per_image}
    for a, c in pairs:
        D[(a, c)].append(s[a][0] - s[c][0])
        Dc[(a, c)].append((s[a][1] - s[c][1], s[a][2] - s[c][2]))
boot = {"method": "paired image-level nonparametric bootstrap, 2000 resamples of the 100 test images, "
                  "rng seed 42, fixed predictions of the three best.pt checkpoints; mAP50-95 recomputed "
                  "with ultralytics ap_per_class",
        "recomputed_full_percent": check}
for p in pairs:
    d = np.array(D[p]) * 100
    dc = np.array(Dc[p]) * 100
    boot[f"{p[0]} - {p[1]}"] = dict(
        point=round(check[p[0]][0] - check[p[1]][0], 2),
        mean=float(d.mean()), ci95=[float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))],
        frac_le0=float((d <= 0).mean()),
        person_ci95=[float(np.nanpercentile(dc[:, 0], 2.5)), float(np.nanpercentile(dc[:, 0], 97.5))],
        vehicle_ci95=[float(np.nanpercentile(dc[:, 1], 2.5)), float(np.nanpercentile(dc[:, 1], 97.5))])
    print(p, json.dumps(boot[f"{p[0]} - {p[1]}"]), flush=True)
json.dump(boot, open(OUT / "bootstrap_sonuclari.json", "w", encoding="utf-8"), indent=1)
print("DONE")
