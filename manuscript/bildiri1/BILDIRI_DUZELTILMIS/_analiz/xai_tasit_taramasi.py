"""XAI ile secilen 100 karede otomatik tasit taramasi (yalnizca cikarim, kesin kanit DEGIL)."""
import sys, json
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
H = Path.home()/"Downloads"; PR = H/"Drone_XAI_Bildiri_Projesi_duzeltilmis/Drone_XAI_Bildiri_Projesi/calisma"
IM = sorted((PR/"1280_deneyi/veri_kumeleri/ilk100_xai100/train/images").glob("frame_*.jpg"))
assert len(IM) == 100
W = {"Baseline_100": PR/"1280_deneyi/egitimler/ilk100_1280_earlystop/weights/best.pt",
     "Random_200": H/"testt3/rastgele_200_yeni_egitim/runs/random_100/weights/best.pt"}
from ultralytics import YOLO
out = {}
for n, w in W.items():
    m = YOLO(str(w)); veh = {}
    for i in range(0, 100, 4):
        for r in m.predict([str(p) for p in IM[i:i+4]], imgsz=1280, conf=0.5, verbose=False, save=False):
            c = r.boxes.cls.cpu().numpy().tolist(); cf = r.boxes.conf.cpu().numpy().tolist()
            v = [round(x, 3) for k, x in zip(c, cf) if int(k) == 1]
            if v: veh[Path(r.path).name] = v
    out[n] = {"images": 100, "images_with_vehicle_conf_ge_0.5": len(veh), "detail": veh}
    print(n, out[n]["images_with_vehicle_conf_ge_0.5"])
json.dump(out, open("cikti/xai_tasit_taramasi.json", "w", encoding="utf-8"), indent=1)
