# 02 — Yeni Deney Sonuçlarının Denetimi

**İncelenen:** `MEETCON_EGE_5_TAM_METIN_REVIZE.docx` ve `MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx` içindeki bütün sayısal sonuçlar
**Tarih:** 05.11.2026
**Öncelik:** En yüksek (görev §4)

> **Bu raporun dayandığı kanıt.** Bildirideki sayılar yalnızca metne bakılarak değil, yazarın diskinde bulunan deney kayıtlarıyla karşılaştırıldı. Bu kayıtlar **salt okunur** biçimde incelendi; hiçbir dosya değiştirilmedi:
> - `Downloads/Drone_XAI_Bildiri_Projesi_duzeltilmis/Drone_XAI_Bildiri_Projesi/calisma/` — `hazirlama.json`, `manifest/{train,val,test,pool}.csv`, `1280_deneyi/egitimler/*/args.yaml` ve `results.csv`, `test_karsilastirma_100/test_ayarlari.json` ve `test_sonuclari.csv`, `veri_kumeleri/ilk100_xai100/hazirlik_ozeti.json`, `xai_yeni_model/{XAI_100.csv, xai_puanlari.csv, xai_durum.json, uygunluk_raporu.json}`, `XAI_ESLESTIRILMIS_INSAN_KONTROL/eslestirilmis_sonuclar.csv`
> - `Downloads/testt3/rastgele_200_yeni_egitim/` — `dataset/`, `runs/random_100/args.yaml` ve `results.csv`, `weights/best.pt`
> - `Downloads/testt3/deney_rastgele_yeni/{secim_kaydi.csv, NOTLAR.txt}`, `Downloads/deney_rastgele_100_yeni.py`, `Downloads/nms_tekrar_test_xai_rastgele.py`
> - Kurulu Ultralytics 8.4.175 kaynak kodu (`engine/trainer.py`, `utils/metrics.py`)
>
> Bu klasörlerin bildirinin deneylerine ait olduğu, **dosya içeriklerinin bildirideki değerlerle birebir eşleşmesinden** çıkarılmıştır (ör. etiket sayıları 529/0, 374/38, 103/347; 900 aday; seed 42; aynı test sonuçları). **Yazarın bu eşleşmeyi teyit etmesi gerekir.**
>
> Koordinatör ayrıca **yalnızca çıkarım** yaparak (eğitim yok, kaynak dosyalar değişmedi, çıktı scratchpad'e yazıldı) üç `best.pt` ağırlığını aynı test kümesinde yeniden değerlendirdi, bir duyarlılık analizi ve görüntü düzeyinde bootstrap yaptı. Bu analizler **bildirinin değil, denetimin ürünüdür**; bildiriye eklenirse yazarlar kendileri yeniden üretmelidir.

---

## 1. Kısa sonuç

| Soru | Cevap |
|---|---|
| Bildirideki sayılar gerçek çıktılarla eşleşiyor mu? | **Evet.** 3 model × (P, R, mAP50, mAP50-95) ve sınıf bazlı P/R/mAP50-95 değerlerinin **tamamı** bağımsız yeniden değerlendirmede iki ondalık basamağa kadar birebir üretildi. Rastgele seçim (seed 42) 100/100 yeniden üretildi. |
| Taban model aynı protokolle ölçülmüş mü? | Bildiri "ölçülmedi" diyor. Koordinatörün ölçümüne göre **aynı protokolde de 66,79** çıkıyor ve NMS uyarısı yok. Bildirideki "historical, not fully matched" çekincesi artık gereksiz. |
| Optimizer farklı mı? | **Hayır.** Üç model de AdamW, lr0 = 0,001667, β1 = 0,9 ile eğitildi. Tek fark, tabanda ilk 3 epoch'ta bias ısınma öğrenme oranının 0 olması. Bildiri bunu "doğrulanmadı" diye bırakıyor; kayıtlar doğruluyor. |
| XAI ve rastgele eşit koşullarda mı karşılaştırıldı? | **Hayır.** Eğitim ayarları, başlangıç kümesi, doğrulama, test ve değerlendirme protokolü eşit. Ancak (i) aday havuzu, (ii) sınıf bileşimi, (iii) etiket kaynağı ve (iv) test/doğrulama zaman bölgesine erişim farklı. |
| Veri sızıntısı var mı? | **Evet, rastgele kolda.** Eklenen 100 karenin 3'ü test karelerinin 3–6 kare (0,1–0,2 s) komşusu, 2'si doğrulama karelerinin 1 kare komşusu. **Bildiride açıklanmıyor.** XAI kolunda böyle bir yakınlık yok. |
| Sızıntı sonucu değiştiriyor mu? | **Sıralamayı değiştirmiyor, büyüklüğü küçültüyor.** Etkilenen 17 test görüntüsü çıkarıldığında rastgele − XAI farkı 2,51 → **1,99 yp**. |
| Fark istatistiksel olarak anlamlı mı? | Test örneklemesine göre bootstrap %95 GA **[0,90; 4,42] yp** (sıfırı içermiyor). Ancak tek seed olduğu için eğitim belirsizliği ölçülmedi. Ardışık test kareleri korelasyonlu olduğundan aralık iyimserdir. **Seçim yönteminin etkisi bu deneyle kanıtlanamaz.** |
| XAI karelerinde taşıt var mı? | Kanıtlar **yok** yönünde: iki model 100 karede güven ≥ 0,5 ile hiç taşıt bulmadı. Görsel mozaik kontrolünde de karelerin tamamı park ve spor alanı sahnesi. Bildiri bunu "doğrulanmadı" diye bırakıyor. |
| Seed | Her koşulda tek seed (42). Ortalama ± SS **hesaplanamaz**; bildiri de vermiyor (doğru). |

---

## 2. Bütün sayısal değerlerin denetim tablosu

**Durum kodları:** ✔ kayıtla birebir doğrulandı · ≈ kayıtla tutarlı (yuvarlama) · ⚠ doğru ama eksik veya yanıltıcı ifade · ✖ kayıtla çelişiyor · ? kayıt bulunamadı

### 2.1 Veri

| Kalem | Bildiri | Kayıt / bağımsız ölçüm | Durum |
|---|---|---|---|
| Video | 1 video, ≈5 dk 48 s, ≈29,97 fps, 10.416 kare | `hazirlama.json`: fps 29,97003, 10.416 kare → 347,55 s = 5 dk 47,5 s | ✔ (önceki "5 dk 46 s" hatası düzeltilmiş) |
| İlk eğitim | 100 görüntü | `manifest/train.csv`: 100 (kare 65–8891) | ✔ |
| İlk eğitim sınıf dağılımı | **verilmemiş** | `hazirlik_ozeti.json`: 312 insan / 44 taşıt | ⚠ eksik |
| Doğrulama | 50 görüntü | 50 (kare 8904–9407); 72 insan / 189 taşıt | ✔ (sınıf dağılımı verilmemiş ⚠) |
| Test | 100 görüntü, 450 nesne; 103 insan (35 görüntü), 347 taşıt (70 görüntü) | 100 (kare 9420–10401); 103 / 347 | ✔ |
| Bölme yöntemi | "strict time-block holdout is not claimed", "frame indices … not independently verified" | `hazirlama.json`: `same_video_temporal_split: true`; bölgeler 0–8895 / 8904–9411 / 9420–10416; tampon 0,3 s | ⚠ **bildiri kendi tasarımını küçümsüyor** — zaman bloklu bölme kayıtlı |
| XAI aday havuzu | 900 kare, ≤1920 px | `pool.csv`: 900 kare, kare 0–8881; ilk eğitimle kesişim 0; teste en yakın 539 kare (≈18 s), doğrulamaya 23 kare | ✔ (zaman uzaklığı bildiride yok ⚠) |
| XAI seçimi | 100 kare, 529 insan / 0 taşıt | `XAI_100.csv`: 100 kare (kare 301–8432, aralık ≥ 23 kare ≈ 0,77 s); etiketler 529 / 0 | ✔ |
| Rastgele koleksiyon | 1.142 etiketli görüntü | `testt3_veri`: 1.142 etiketli görüntü (967 `Ornek-Veri-1-RGB_*`, 174 `test1_*`, 1 diğer) — **aynı videonun kareleri** | ✔ (kaynağın aynı video olduğu bildiride yok ⚠) |
| Uygun aday | 861 | Betik mantığı yeniden uygulandı: 259 çakışma, 22 tekrar elendi → **861** | ✔ |
| Rastgele seçim | 100, seed 42, CSV kaydı | `secim_kaydi.csv`; `random.Random(42).sample` ile **100/100 yeniden üretildi** | ✔ |
| Rastgele sınıf dağılımı | 374 insan / 38 taşıt | Etiket dosyaları: 374 / 38 | ✔ |
| Eleme ölçütü | "excluding exact duplicates (SHA-256)" | Betik: SHA-256 **ve birebir aynı kare numarası** ile eleme; zaman komşuluğu ile eleme yok | ⚠ |
| Rastgele kolda test/doğrulama yakın kopyası | "time distance … not established, so … leakage remains possible" | **3 kare test bölgesinde** (9480, 9780, 10020; en yakın test karesine 6, 6, 3 kare), **2 kare doğrulama bölgesinde** (8940, 9240; 1 kare). Görsel olarak aynı sahne ve aynı taşıtlar. | ✖ **olasılık değil, gerçekleşmiş durum**; bildiri bunu açıklamıyor |

### 2.2 Eğitim

| Kalem | Bildiri | Kayıt | Durum |
|---|---|---|---|
| Model / ağırlık | YOLO11n, `yolo11n.pt` | Üç `args.yaml`'da yolo11n.pt; kullanılan iki dosyanın SHA-256 değeri aynı | ✔ |
| imgsz / batch / epoch / patience / seed | 1280 / 2 / ≤50 / 20 / 42 | Üç modelde aynı | ✔ |
| 200'lük modellerin optimizer'ı | AdamW, lr0 = 0,001667 | `args.yaml`: AdamW, 0,001667, momentum 0,9 | ✔ |
| Taban optimizer'ı | "trainer-default; resolved optimizer … not independently verified … not established that the baseline used different optimization" | `args.yaml`: `optimizer: auto`. Ultralytics 8.4.175 `build_optimizer`: nc = 2 ve < 10.000 iterasyon → **AdamW, lr = round(0,002·5/6, 6) = 0,001667, β1 = 0,9, warmup_bias_lr = 0**. `results.csv` lr/pg0 değerleri 200'lük modellerle aynı; yalnızca pg2 (bias) ısınmada farklı. | ⚠ **çözülebilir belirsizlik bırakılmış** — artık "same optimizer and lr; differs only in bias warm-up" yazılabilir |
| Gerçekleşen epoch | verilmemiş ("best epoch not reverified") | Üç model de **50/50 epoch** (erken durma yok). En iyi doğrulama epoch'u (fitness = mAP50-95): taban 39, XAI 37, rastgele **49** | ⚠ eksik; rastgele model son epoch'larda hâlâ gelişiyordu |
| Etkin batch | "effective nominal batch=2 with nbs=64" | Ultralytics: accumulate = round(nbs/batch) = 32 → **etkin batch 64**. 100 görüntü/epoch'ta epoch başına ≈1,6 optimizer adımı; 200 görüntüde ≈3,1 | ✖ **ifade yanlış**; ayrıca adım sayısı iki katına çıkıyor |
| Augmentation | mosaic 1,0, close_mosaic 10 | `args.yaml` ✔ (diğerleri varsayılan: fliplr 0,5, hsv, randaugment, erasing 0,4) | ✔ |
| Ultralytics sürümü | 8.4.175 (200'lük modeller); taban "reverified değil" | `test_ayarlari.json`: 8.4.175. İlk sürüm metni tabanın da 8.4.175 ile eğitildiğini yazıyordu | ≈ |
| Başlangıç noktası | Her iki 200'lük model yolo11n.pt'den ayrı başlatıldı | `args.yaml` ve `rastgele_200_kontrollu_egitim.py` ("XAI best.pt'den devam EDILMEZ") | ✔ |
| Eğitim süresi | verilmemiş | Taban 1.007 s, XAI 1.236 s, rastgele 1.911 s | (bilgi) |

### 2.3 Değerlendirme ve sonuçlar (genel)

Koordinatör, aynı `best.pt` ağırlıklarını conf 0,001, IoU 0,7, max_det 300, imgsz 1280, batch 2 ve 10 s/görüntü NMS süre sınırıyla yeniden değerlendirdi. İki test klasöründeki 100 görüntü ve 100 etiket dosyasının SHA-256 değerleri birebir aynı.

| Metrik (%) | Taban (bildiri) | Taban (yeniden) | XAI (bildiri) | XAI (yeniden) | Rastgele (bildiri) | Rastgele (yeniden) | Durum |
|---|---|---|---|---|---|---|---|
| Precision | 93,11 | 93,11 | 94,04 | 94,04 | 93,40 | 93,40 | ✔ |
| Recall | 84,66 | 84,66 | 90,57 | 90,57 | 95,24 | 95,24 | ✔ |
| mAP50 | 94,58 | 94,58 | 95,06 | 95,06 | 96,55 | 96,55 | ✔ |
| mAP50-95 | 66,79 | 66,79 | 69,17 | 69,17 | 71,68 | 71,68 | ✔ |
| NMS uyarısı | (bildiride taban için yok) | **yok** | yok | yok | yok | yok | ✔ |

### 2.4 Sınıf bazında

| Sınıf / metrik (%) | Taban | XAI | Rastgele | Bildiri ile |
|---|---|---|---|---|
| İnsan mAP50-95 | 66,43 | 74,43 | 74,73 | ✔ |
| Taşıt mAP50-95 | 67,16 | 63,91 | 68,63 | ✔ |
| İnsan P / R | 89,91 / 86,56 *(bildiride yok)* | 91,11 / 98,06 | 97,01 / 94,52 | ✔ (91,1/98,1; 97,0/94,5) |
| Taşıt P / R | 96,31 / 82,76 *(bildiride yok)* | 96,97 / 83,09 | 89,78 / 95,97 | ✔ (97,0/83,1; 89,8/96,0) |
| İnsan mAP50 | 95,47 | 97,42 | 98,13 | bildiride yok |
| Taşıt mAP50 | 93,68 | 92,70 | 94,97 | bildiride yok |

### 2.5 Türetilmiş değerler

| İfade | Hesap | Durum |
|---|---|---|
| Genel mAP50-95 = iki sınıfın makro ortalaması | XAI (74,43 + 63,91)/2 = 69,17; rastgele (74,73 + 68,63)/2 = 71,68; taban (66,43 + 67,16)/2 = 66,795 | ✔ |
| XAI − taban = +2,38; rastgele − taban = +4,89; rastgele − XAI = +2,51 yp | 69,17 − 66,79; 71,68 − 66,79; 71,68 − 69,17 | ✔ |
| Taşıt farkı 4,72 yp, yarısı 2,36 yp; insan farkı 0,30 yp | 68,63 − 63,91; /2; 74,73 − 74,43 | ✔ |
| Genel P/R = sınıf ortalaması | XAI P (91,11 + 96,97)/2 = 94,04; R (98,06 + 83,09)/2 = 90,575 | ✔ |
| İlk rastgele test (NMS uyarılı) ≈ 0,6932 | Kayıt bulunamadı. `nms_tekrar_test_sonuclari/` klasörleri boş (betik `plots=False`, sonuçları yalnızca konsola yazıyor) | ? |
| TV tanılaması: medyan 0,279 / 0,153; ortalama IoU 0,609 / 0,695; 10/10 | `eslestirilmis_sonuclar.csv` ✔ | ✔ |
| Şekil 1 tek örnek TV = 0,296 / 0,135 | Bu turda ayrı kayıtla karşılaştırılmadı | ? |

---

## 3. XAI ile rastgele seçim eşit koşullarda mı karşılaştırıldı?

| Koşul | XAI 200 | Rastgele 200 | Eşit mi? |
|---|---|---|---|
| Başlangıç 100 görüntü ve etiketleri | Aynı 100 kare (312 insan / 44 taşıt) | Aynı (kare numaraları ve etiket sayıları doğrulandı) | ✔ |
| Eklenen görüntü sayısı | 100 | 100 | ✔ |
| Aday havuzu | 900 kare, kare 0–8881, etiketsiz | 861 etiketli kare, **videonun tamamı (0–10.416)** | ✖ |
| Test/doğrulama zaman bölgesine erişim | Yok (teste ≥ 539 kare) | **5 kare** (3 test, 2 doğrulama bölgesinde) | ✖ |
| Sınıf bileşimi | 529 insan / **0 taşıt** | 374 insan / 38 taşıt | ✖ |
| Etiket kaynağı | Yazar tarafından yeni etiketlendi | `testt3_veri`'deki mevcut etiketler. **Test etiketleri de aynı kaynaktan** (`manifest/test.csv` → `original_label: …\testt3_veri\…`) | ✖ — kutu stili test etiketleriyle tutarlı olan kol rastgele; mAP50-95 sıkı IoU eşiklerinde buna duyarlıdır |
| Sahne dağılımı | 100 karenin tamamı park, yürüyüş yolu ve spor alanı (görsel kontrol) | Videonun tamamından; yol sahneleri dahil | ✖ — test bölgesi taşıt yoğun bir yol sahnesi |
| Optimizer, lr, epoch, batch, imgsz, augmentation, seed | Aynı | Aynı | ✔ |
| Optimizer adım sayısı | ≈ 2× taban | ≈ 2× taban | ✔ (iki 200'lük kol arasında) |
| Doğrulama kümesi | Aynı 50 kare | Aynı 50 kare, **ama eğitimde 2 kare 1 kare komşusu** → best.pt seçimi lehine yanlı | ✖ (küçük) |
| Test kümesi | Aynı 100 görüntü / 450 kutu (SHA-256 eşit) | Aynı | ✔ |
| Değerlendirme protokolü | Aynı | Aynı | ✔ |
| Eğitim tohumu | 42 (tek) | 42 (tek) | ✔ ama tek |

**Değerlendirme:** Karşılaştırma bir **"yöntem A ve yöntem B"** karşılaştırması değil, **iki farklı veri kaynağının** karşılaştırmasıdır. Rastgele kol, XAI kolunun erişemediği üç avantaja sahip: test sahnesine yakın kareler, taşıt etiketleri ve test etiketleriyle aynı etiket kaynağı. Bildiri bu karşılaştırmanın "seçim kuralını izole etmediğini" doğru söylüyor. Ancak bu avantajların ikisini (zaman komşuluğu, etiket kaynağı) **açıklamıyor**.

---

## 4. Veri sızıntısı

### 4.1 Rastgele kol (bildiride açıklanmayan)

`deney_rastgele_100_yeni.py` adayları yalnızca **birebir SHA-256** ve **birebir aynı kare numarası** ile eledi. `test1_*` adlı dosyalar aynı videodan 60 kare aralıkla alınmış ayrı bir kare kümesidir; test karelerinin birebir kopyası olmadıkları için elenmediler.

| Rastgele eklenen kare | Bölge | En yakın test/doğrulama karesi | Uzaklık | Gri ölçekli korelasyon (320×180) |
|---|---|---|---|---|
| `test1_009480` | Test | test 9474 | 6 kare (0,20 s) | 0,773 |
| `test1_009780` | Test | test 9774 | 6 kare (0,20 s) | 0,822 |
| `test1_010020` | Test | test 10023 | 3 kare (0,10 s) | 0,809 |
| `test1_008940` | Doğrulama | val 8939 | 1 kare (0,03 s) | 0,961 |
| `test1_009240` | Doğrulama | val 9241 | 1 kare (0,03 s) | 0,923 |

Karşılaştırma ölçütü: test kümesindeki ardışık çiftler (medyan aralık 8 kare) için medyan korelasyon **0,728**, birbirinden 300 kareden uzak test çiftleri için **≈ 0** (p95 = 0,22). Yan yana görsel karşılaştırmada aynı yol kesiti ve aynı araçlar görülüyor.

Test kareleri yaklaşık 8–10 kare aralıklı olduğu için, bu üç eğitim karesi **±30 kare içinde toplam 17 test görüntüsüne** komşudur (9457–9509, 9753–9797, 9999–10049).

### 4.2 Duyarlılık analizi (koordinatör, yalnızca çıkarım)

| Test kümesi | Taban | XAI | Rastgele | Rastgele − XAI | Taşıt: XAI / Rastgele | İnsan: XAI / Rastgele |
|---|---|---|---|---|---|---|
| Tam (100 görüntü, 450 kutu) | 66,79 | 69,17 | 71,68 | **2,51** | 63,91 / 68,63 | 74,43 / 74,73 |
| Komşular çıkarılmış (83 görüntü, 326 kutu) | 65,26 | 67,02 | 69,01 | **1,99** | 61,43 / 66,14 | 72,62 / 71,88 |

**Yorum:** Sızıntı sıralamayı değiştirmiyor; rastgele model, temizlenmiş alt kümede de daha yüksek. Ancak fark %21 küçülüyor ve insan sınıfında sıralama tersine dönüyor (72,62 > 71,88). Sızıntı, rastgele kolun avantajının **bir kısmını** açıklıyor, tamamını değil. Bu analiz doğrulama komşularının best.pt seçimine etkisini gidermez.

### 4.3 XAI kolu

XAI havuzu, kayıtlara göre test bölgesinden en az 539 kare (≈ 18 s) önce bitiyor. Doğrulama bölgesine en yakın mesafe 23 kare (≈ 0,77 s). XAI seçimindeki en geç kare 8432, yani doğrulamaya 472 kare (≈ 16 s) uzak. Seçilen karelerde test veya doğrulama yakın kopyası yok. Bildiri bu olumlu bilgiyi kullanmıyor ve "temporal proximity … not established" diyor. Bu ifade kayıtlar ışığında gereğinden fazla temkinli.

### 4.4 Başlangıç 100 ve doğrulama

İlk eğitim kümesinin son karesi 8891, doğrulamanın ilk karesi 8904: **13 kare (0,43 s)**. Tampon 0,3 s. Eğitim ve doğrulama sınırında bir yakın komşu çifti olabilir. Bu durum üç koşulda da ortak olduğundan karşılaştırmayı yanlı kılmaz, ama mutlak doğrulama skorlarını hafifçe şişirebilir.

---

## 5. Seed ve istatistik

- Her koşulda **tek seed (42)**, `deterministic: true`. Ortalama ve standart sapma **hesaplanamaz**. Bildiri bunu doğru söylüyor ("No across-seed standard deviations were available"); uydurulmuş bir SS yok.
- **Görüntü düzeyinde eşleştirilmiş bootstrap** (koordinatör; 2000 tekrar, 100 test görüntüsü yeniden örneklendi, aynı tahminler kullanıldı; resmî değerler birebir yeniden hesaplandı):

| Karşılaştırma | Genel mAP50-95 farkı, %95 GA (yp) | İnsan | Taşıt |
|---|---|---|---|
| Rastgele − XAI | **[0,90; 4,42]** (ort. 2,67; P(fark ≤ 0) = 0,001) | [−2,31; 3,46] | **[2,64; 7,00]** |
| XAI − Taban | [0,38; 4,29] | **[4,43; 11,34]** | **[−5,23; −1,47]** |
| Rastgele − Taban | [2,89; 6,94] | [4,90; 11,77] | [−1,04; 4,17] |

**Bootstrap neyi gösterir:** Bu üç sabit ağırlık dosyası için, test görüntülerinin örneklenmesinden kaynaklanan belirsizlik altında, rastgele modelin genel ve taşıt skoru XAI modelinden yüksek. XAI modelinin taşıt skoru tabandan düşük, insan skoru ise yüksek.

**Neyi göstermez:**
1. **Eğitim belirsizliğini** (seed, GPU belirlenimsizliği) içermez. Küçük veri ve batch 2 ile YOLO eğitimlerinde seed'ler arası mAP50-95 farkı 1–2 yp düzeyinde olabilir. Bu değer bu çalışmada ölçülmediği için yalnızca **olasılık** olarak belirtilmiştir.
2. Test kareleri aynı videonun ardışık kareleridir; görüntüler bağımsız değildir. Aralıklar **iyimserdir** (blok bootstrap daha geniş aralık verir).
3. Farkın **seçim kuralından** kaynaklandığını göstermez (§3'teki karıştırıcılar).
4. Sızıntıyı düzeltmez; temizlenmiş alt kümede fark 1,99 yp.

---

## 6. XAI seçim sürecinin kayıtla karşılaştırılması

| Bildiri ifadesi | Kayıt | Durum |
|---|---|---|
| "For matched person detections … occlusion-sensitivity maps were generated" (özet); "Only confidence-eligible person detections contributed this score" (yöntem) | `xai_puanlari.csv`: 344 uygun iz/haritanın **319'u insan, 25'i taşıt**. Taşıt izleri de haritalanmış ve skorlanmış, ancak düşük sıralanmış (medyan S = 0,068; insanda 0,536; taşıt maksimum 0,401). Seçilen 100'ün 100'ü insan. | ✖ **ifade yanlış.** Doğrusu: "Both classes were eligible; all 25 vehicle tracks ranked below the selection cut-off, so the 100 selections were all person-centred." |
| Güven ≥ 0,80; IoU ≥ 0,35; 0,75 s aralık; 8×8 ızgara; S = 0,70·rank(D) + 0,30·rank(O) | `uygunluk_raporu.json`, `xai_durum.json` ✔ | ✔ |
| Aday akışı (bildiride yok) | 900 → 499 yüksek güvenli kare → 344 kararlı iz → 160 aralık kapasitesi → 100 | ⚠ eksik (ilk sürümde vardı) |
| "precise sensitivity-mask fill value, crop expansion and homography inlier parameters … not independently confirmed here" | İlk sürümde maske değeri 114, q = max[0, (c₀ − c_mask)/max(c₀, 0,01)], D ve O tanımı, havuz içi yüzdelik sıralama, ağırlıklı aralık çizelgeleme ve H₁₂₈₀ = S·H₆₄₀·S⁻¹ açıkça yazılıydı. Seçim kaydında inlier sayısı ve oranı her kare için var (`inliers`, `inlier_ratio`). | ⚠ **tekrar üretilebilirlik geriledi** — ayrıntılar kodda ve kayıtta mevcut |
| XAI karelerinde taşıt: "currently unknown", "unverified" | İki model 100 karede güven ≥ 0,5 ile **0 taşıt** tespit etti. Mozaik görsel kontrolde yol veya taşıt görülmedi. | ⚠ büyük olasılıkla **taşıt yok**; yazar 100 kareye bakarak kesinleştirebilir |

---

## 7. Yeni deney neyi kanıtlıyor, neyi kanıtlamıyor?

**Kanıtladıkları (bu tek video, tek seed, bu üç ağırlık dosyası için):**
1. Tanımlanan XAI sıralama hattı uygulanmış ve kayıtlı. Seçim, etiketleme, eğitim ve test adımları izlenebilir.
2. Raporlanan bütün sayılar gerçek çıktılarla eşleşiyor; uydurma veya kopyalama hatası yok.
3. 100 ek görüntü (her iki kolda) genel mAP50-95'i tabanın üzerine çıkardı. Test örneklemesi belirsizliği altında bu fark sıfırdan ayrışıyor.
4. Yalnızca insan içeren park sahnelerinden oluşan XAI eklemesi insan skorunu artırdı (+8,0 yp, GA [4,4; 11,3]). Taşıt skorunu ise tabanın altına düşürdü (−3,25 yp, GA [−5,2; −1,5]).
5. Rastgele ekleme, XAI eklemesinden daha yüksek genel ve taşıt skoru verdi. Fark esas olarak taşıt sınıfından geliyor.

**Kanıtlamadıkları:**
1. XAI sıralamasının rastgele seçimden **iyi veya kötü** olduğu. Kontrol kolu aynı havuzdan değil; sınıf, sahne, etiket kaynağı ve test bölgesine erişim farklı.
2. Farkın eğitim tekrarlarında süreceği (tek seed).
3. Sürüklenme skorunun "bilgilendirici" kareleri bulduğu. Ablasyon ve hata ile korelasyon analizi yok; TV tanılaması döngüsel.
4. Etiketleme maliyetinde tasarruf (ölçülmedi; bildiri iddia etmiyor ✔).
5. Başka uçuş veya sahnelere genelleme (tek video).

**Genel hüküm:** Yeni deney, önceki turun "rastgele karşılaştırma yok" eksiğini **biçimsel olarak** gideriyor. Sonuç XAI yönteminin faydasını **desteklemiyor**; bildiri de bunu dürüstçe söylüyor. Ancak karşılaştırma bilimsel olarak **adil değildir** ve adaletsizliğin iki somut kaynağı (test/doğrulama yakın kopyaları, etiket kaynağı farkı) bildiride açıklanmıyor. Kongre bildirisi için yeterli olan, sonuçların **betimsel** sunulması ve bu iki kaynağın açıkça yazılmasıdır. Ek eğitim zorunlu değildir.

---

## 8. Bildiride düzeltilmesi gereken sayısal ve olgusal ifadeler

| # | Yer | Mevcut ifade | Önerilen düzeltme (kayda dayalı) |
|---|---|---|---|
| 1 | Yöntem → Duplicate checks; Özet | "excluding exact duplicates … (SHA-256)"; "time distance … not established, so … leakage remains possible" | "Exact-hash and exact-frame-number duplicates were excluded, but not temporal neighbours. Post-hoc frame-index inspection showed that 3 of the 100 random additions lie 3–6 frames (0.1–0.2 s) from test frames and 2 lie 1 frame from validation frames; no XAI addition lies within 539 frames of the test region." (+ §4.2 duyarlılık sonucu, yazar yeniden üretirse) |
| 2 | Yöntem → Video, Data Splits | "a strict time-block holdout is not claimed" | "Training/pool frames 0–8895, validation 8904–9411, test 9420–10416 (0.3 s buffer), from `hazirlama.json`." |
| 3 | Yöntem → Training | "the optimizer and effective learning rate actually resolved in that run were not independently verified" | "optimizer=auto resolved to AdamW (lr 0.001667, β1 0.9) in Ultralytics 8.4.175 for nc = 2, matching the 200-image runs except for bias warm-up (0 vs 0.1)." |
| 4 | Yöntem → Training | "effective nominal batch=2 with nbs=64" | "batch 2 with nbs = 64 (gradient accumulation 32, effective batch 64)" |
| 5 | Yöntem → Training | best epoch "not reverified" | "All runs completed 50 epochs; best validation epochs were 39 (baseline), 37 (XAI) and 49 (random)." |
| 6 | Yöntem → Ranking; Özet | "Only confidence-eligible person detections contributed this score"; "For matched person detections …" | §6 tablosundaki düzeltme (25 taşıt izi skorlanmış ama seçilmemiş). |
| 7 | Yöntem → Evaluation; Bulgular; Sonuç | Taban "not rerun … historical … not certified as identical-protocol" | Yazar tabanı aynı protokolle yeniden değerlendirirse (tek komut; koordinatörün ölçümü 66,79 ve uyarı yok) bu çekinceler kaldırılabilir. |
| 8 | Yöntem → Duplicate checks | 1.142 görüntülük koleksiyonun kaynağı belirsiz | "The 1,142-image collection consists of previously annotated frames of the same video; the test labels originate from the same annotation set, whereas the XAI frames were newly annotated by the authors." |
| 9 | Etik / Ranking | XAI karelerinde taşıt "unknown/unverified" | Yazarın 100 kareye bakması yeterli. Koordinatör kontrolü: iki modelde 0 taşıt tespiti, görsel olarak taşıt yok. |
| 10 | Tablo 1 | Taban satırında "Added images 0" ve "—" | İlk 100'ün sınıf dağılımını ekleyin (312 / 44); "—" yerine "0" kullanın. |
| 11 | Yöntem | Aday akışı yok | "900 → 499 → 344 (319 person, 25 vehicle) → 160 → 100" |

> **Uyarı:** Yukarıdaki değerler koordinatörün kayıtlardan okuduğu değerlerdir. Bildiriye eklenmeden önce yazarlar aynı dosyalardan kendileri doğrulamalıdır. Bu rapor hiçbir başarı değerini değiştirmemiş veya üretmemiştir; §4.2 ve §5'teki ek analizler denetim amaçlıdır ve yalnızca mevcut ağırlık dosyalarıyla yapılmıştır.

*Denetim betikleri ve ham çıktılar bu rapor klasöründe saklandı: `_kanit/reeval.py`, `_kanit/reeval_results.json`, `_kanit/bootstrap.py`, `_kanit/bootstrap_results.json`, `_kanit/xai_vehicle_scan.json`, `_kanit/random_added_frames.txt`, `_kanit/leak_pairs.jpg` (sol: rastgele kol karesi, sağ: en yakın test karesi), `_kanit/xai_mosaic_0.jpg`, `_kanit/xai_mosaic_1.jpg`. Betikler çalışma sırasında scratchpad yollarına yazacak biçimde kuruldu; yeniden çalıştırmak için çıktı klasörü bağımsız değişkenini ve `random_added_frames.txt` yolunu uyarlayın.*
