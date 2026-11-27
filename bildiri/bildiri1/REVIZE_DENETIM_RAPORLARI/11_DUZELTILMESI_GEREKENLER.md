# 11 — Düzeltilmesi Gerekenler (öncelik sırasıyla)

**Kapsam:** 01–10 numaralı raporlardaki bulguların uygulanabilir iş listesi.
**Takvim** (https://www.meetcon.org/meetcon-ege, 05.11.2026 erişimi):
- Son özet gönderimi **05.11.2026** (bugün).
- Son tam metin gönderimi **12.11.2026, 17:00**; bu süre uzatılmayacak.
- Tam metin zorunlu değil.
- Benzerlik oranı ≤ %30 olmalı.
- Gönderim adresi: meetconege@gmail.com; konu satırına "MEETCON-EGE" yazılmalı.

> **İlke:** Aşağıdaki önerilen cümlelerdeki her değer, yazarın kendi deney kayıtlarından koordinatörce **okunmuştur** (dosya adları verilmiştir). Bildiriye eklemeden önce yazar aynı dosyalardan **kendisi doğrulamalıdır**. Köşeli parantezli **[ … ]** alanları yazar doldurmalıdır. Bu raporda hiçbir başarı değeri üretilmemiş veya değiştirilmemiştir. Orijinal Word dosyalarına dokunulmamıştır.

---

## P0 — Bugün (özet dosyası)

Özet zaten gönderildiyse, düzeltilmiş hâlini sekreteryaya kısa bir değişiklik notuyla iletin.

| # | İş | Mevcut | Önerilen | Kaynak |
|---|---|---|---|---|
| P0-1 | Seçim mekanizmasının yanlış tanımı (EN ve TR özet) | EN: "For matched person detections in neighboring frames, occlusion-sensitivity maps were generated with an 8-by-8 grid; 100 frames were selected…" | EN: "For matched high-confidence detections in neighboring frames, occlusion-sensitivity maps were generated with an 8-by-8 grid; the 100 top-ranked frames, all person-centred, were selected…" · TR: "Ardışık karelerde eşleştirilen yüksek güvenli tespitler için … haritaları oluşturulmuş; en yüksek sıralı ve tamamı insan merkezli 100 kare seçilerek…" | `xai_puanlari.csv` (344 izin 25'i taşıt) |
| P0-2 | Sızıntının özette belirtilmesi (isteğe bağlı ama önerilir) | "Because the candidate pools and class distributions differed, the difference cannot be attributed to the selection strategy." | "Because the candidate pools, scenes and class distributions differed, and the random pool included near-duplicates of three test frames, the difference cannot be attributed to the selection strategy." | `secim_kaydi.csv`, 02 §4 |
| P0-3 | EN özet 300 kelime sınırına yakın (289) | — | P0-2'yi eklerseniz yer açmak için şu cümleyi kısaltın: "Both 200-image models were reevaluated on the same test set of 100 images and 450 annotated objects without non-maximum suppression (NMS) timeout warnings." → "All models were evaluated on the same 100-image, 450-object test set." Sonra kelime sayısını yeniden sayın (200–300). | Kural: 200–300 kelime |
| P0-4 | Terim birliği | TR özet "bölgesel maskeleme duyarlılığı", anahtar kelime "örtme duyarlılığı" | Tek terim seçin (ör. "örtme duyarlılığı") | 10 §T4 |

---

## P1 — Tam metin gönderiminden önce ZORUNLU (yeni eğitim gerektirmez)

### P1-A · Olgusal ve teknik hatalar

| # | Yer (TM) | Mevcut ifade | Önerilen ifade | Kaynak dosya |
|---|---|---|---|---|
| A1 | Methodology → Video, Data Splits and Duplicate Checks | "Exact-byte SHA-256 comparisons were used … the new random training set had no identical-file collision … time distance … was not established, so temporal proximity or near-duplicate leakage remains possible…" | "Exact-hash (SHA-256) and exact-frame-number duplicates were excluded, but temporal neighbours were not. The 1,142-image collection consists of previously annotated frames of the same video, including frames from the validation and test time regions. Post-hoc inspection of frame indices showed that 3 of the 100 random additions lie 3–6 frames (0.1–0.2 s) from test frames (frames 9480, 9780, 10020) and 2 lie 1 frame from validation frames (8940, 9240), showing the same scene and vehicles. No XAI addition lies within 539 frames (≈ 18 s) of the test region." | `testt3/deney_rastgele_yeni/secim_kaydi.csv`, `calisma/manifest/{test,val}.csv`, `deney_rastgele_100_yeni.py` |
| A2 | Aynı bölüm | "The exact original frame indices and temporal gap of the 100/50/100 split were not independently verified … so a strict time-block holdout is not claimed." | "The split was a same-video time-block holdout: training/pool frames 0–8895, validation 8904–9411 and test 9420–10416, with a 0.3 s buffer. Initial training frames span 65–8891 and the 900-frame XAI pool spans 0–8881; the pool does not overlap the initial training frames." | `calisma/hazirlama.json`, `calisma/manifest/*.csv` |
| A3 | Camera-Motion-Compensated Temporal Ranking | "Only confidence-eligible person detections contributed this score; the pipeline therefore did not implement uncertainty sampling." | "Of 900 candidates, 499 frames had a detection with confidence ≥ 0.80, 344 stable tracks (319 person, 25 vehicle) received maps and scores, and spacing allowed 160 candidates. All 25 vehicle tracks ranked low (median S = 0.068 versus 0.536 for persons), so all 100 selected frames were person-centred. Because only high-confidence detections were eligible, the pipeline did not implement uncertainty sampling." | `xai_yeni_model/{uygunluk_raporu.json, xai_durum.json, xai_puanlari.csv}` |
| A4 | Training and Evaluation Protocol | "The initial baseline run used the trainer-default optimizer setting; the optimizer and effective learning rate actually resolved in that run were not independently verified … It is therefore not established that the baseline used different optimization." | "The baseline used optimizer=auto, which in Ultralytics 8.4.175 resolves to AdamW with lr0 = 0.001667 and β1 = 0.9 for two classes and fewer than 10,000 iterations, the same settings that were specified explicitly for the 200-image models. The only difference was the bias warm-up learning rate (0.0 versus 0.1) during the first three epochs. The learning-rate logs (results.csv) confirm this." | `1280_deneyi/egitimler/*/args.yaml`, `results.csv`; Ultralytics `engine/trainer.py` |
| A5 | Aynı bölüm | "effective nominal batch=2 with nbs=64" | "batch size 2 with nominal batch size nbs = 64, i.e. gradient accumulation over 32 batches (effective batch 64)" | `args.yaml` (nbs: 64, batch: 2) |
| A6 | Aynı bölüm | "the initial run's exact software version and selected best epoch were not reverified" | "All three runs completed the full 50 epochs (early stopping was not triggered); the best validation epochs (fitness = mAP50–95) were 39 (baseline), 37 (XAI) and 49 (random). The fixed-test evaluations used Ultralytics 8.4.175." *(Tabanın eğitim sürümünü `args.yaml` kaydetmiyor; bildirinin ilk sürümü 8.4.175 diyordu. Yazar doğrulamalı.)* | `results.csv` ×3, `test_karsilastirma_100/test_ayarlari.json` |
| A7 | Evaluation; Findings; Conclusion | "The baseline result … was not rerun … historical descriptive comparisons … not certified as identical-protocol comparisons." | **Önce** tabanı aynı protokolle yeniden değerlendirin. Yalnızca çıkarım gerekir; komut `nms_tekrar_test_xai_rastgele.py`'nin modeller listesine taban `best.pt` eklenerek çalıştırılabilir. Koordinatörün ölçümünde sonuç 66,79 oldu ve uyarı çıkmadı. Sonra: "The baseline was reevaluated under the same protocol; its metrics were unchanged ([yazarın kendi sonucu]) and no NMS warning occurred." Ardından bu çekince cümlelerini kaldırın ve Tablo 4'e taban sütunu ekleyin. | `_kanit/reeval.py`, `_kanit/reeval_results.json` |
| A8 | Conclusion, son cümle | "Thus the most concrete class-level finding … is the decline of vehicle mAP50–95 under the person-only annotated XAI addition … and its absence in the mixed-class random addition." | "The clearest class-level observation is descriptive: the XAI addition consisted entirely of person-centred park and sports-field frames without vehicles, whereas the test region is a vehicle-dense road scene; under this addition, vehicle mAP50–95 fell below the baseline (67.16% to 63.91%), while the mixed-class random addition did not show this decline (68.63%). This pattern is consistent with scene and class composition rather than with the ranking rule itself, which this design cannot isolate." | 02 §6, `xai_mosaic_*.jpg` |
| A9 | Research Integrity … ; Ranking | "A complete visual audit of all 100 XAI-selected frames was not available … The vehicle-annotation completeness remains unverified." / "…currently unknown…" | Önce 100 kareye kendiniz bakın. Koordinatör kontrolünde iki model güven ≥ 0,5 ile 0 taşıt buldu ve mozaikte yol veya taşıt görünmedi. Sonuç teyit edilirse: "Visual inspection of all 100 XAI frames found park, footpath and sports-field scenes without visible vehicles; neither the baseline nor the random model detected any vehicle at confidence ≥ 0.5 in these frames." | `_kanit/xai_vehicle_scan.json`, `_kanit/xai_mosaic_0.jpg`, `xai_mosaic_1.jpg` |
| A10 | Kaynakça | Adebayo, J., Gilmer, J., **Muelly, J.**, … | **Muelly, M.** | https://arxiv.org/abs/1810.03292 |

### P1-B · Eksik bilgiler (metin + küçük tablo)

| # | Eklenecek | Kaynak |
|---|---|---|
| B1 | **Yöntem ayrıntılarını geri koyun** (bildirinin ilk sürümünden, kodla doğrulayarak): maske dolgu değeri 114; q = max[0, (c₀ − c_mask)/max(c₀, 0,01)]; pertürbasyon sonrası hedef eşleşmesi IoU ≥ 0,20; D = genişletilmiş bölgede \|warp(M_{t−1}, H) − M_t\| ortalaması; O = sıkı kutu dışındaki duyarlılık payı; rank = havuz içi yüzdelik; ağırlıklı aralık çizelgeleme; ORB 640 px'te, H₁₂₈₀ = S·H₆₄₀·S⁻¹. Kırpma genişletme katsayısı ve ORB/RANSAC parametrelerini koddan ekleyin: **[ … ]**. | v0 metni; `secim_1280_yeni_model.py` |
| B2 | **Sınıf dağılımı tablosu:** ilk eğitim 312 insan / 44 taşıt; doğrulama 72 / 189; test 103 / 347 (Tablo 1'e iki satır). Tablo 1'deki "—" işaretlerini "0" yapın. | `ilk100_xai100/hazirlik_ozeti.json` |
| B3 | **Etiket kaynağı:** "XAI frames were newly annotated by the authors; random-arm and test labels come from the same pre-existing annotation set of the video." Etiketleyen ve kullanılan araç: **[ … ]**. | `manifest/test.csv` (`original_label` → `testt3_veri`) |
| B4 | **NMS tekrar testinin kaydı:** Çıktı klasörleri boş. Sonuçları JSON olarak kaydedin veya "values were taken from console output" diye belirtin. Kaydı bulunmayan ≈ 0,6932 değerini ya kayıtla destekleyin ya da metinden çıkarın. | `testt3/nms_tekrar_test_sonuclari/` |
| B5 | **Duyarlılık analizi** (yazar kendisi çalıştırmalı): rastgele kolun test bölgesindeki karelerine ±30 kare yakın 17 test görüntüsü çıkarıldığında mAP50-95. Koordinatörün sonucu: taban 65,26; XAI 67,02; rastgele 69,01; fark 1,99 yp. Tek cümle + bir tablo satırı. | `_kanit/reeval.py` |

### P1-C · Yapı ve biçim

| # | İş | Kural / kanıt |
|---|---|---|
| C1 | **DISCUSSION / SONUÇ hiyerarşisi:** Şu an "DISCUSSION" (Heading 1) altı boş, "SONUÇ / CONCLUSION" ise Heading 2. İki seçenek var: (a) "TARTIŞMA / DISCUSSION" altına sınırlılık paragrafını taşıyın, "SONUÇ / CONCLUSION"ı Heading 1 yapın; (b) "DISCUSSION" başlığını silip "SONUÇ VE TARTIŞMA / CONCLUSION AND DISCUSSION"ı Heading 1 yapın. | EGE kuralı: "ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ ve KAYNAKÇA bölümlerinin ayrı başlıklar altında gösterilmesi gerekmektedir" |
| C2 | **Şekil 1 panel etiketleri:** "YUKSEK / DUSUK · ONCEKI / SIMDI / FARK" → İngilizce ("HIGH / LOW · previous / current / difference") veya doğru Türkçe karakterler. Mümkünse renk ölçeği ekleyin. | PDF s. 5 |
| C3 | "Research Integrity, Privacy and Label Completeness" bölümü literatür değil, sınırlılık ve beyan içeriyor. Methodology sonuna veya Tartışma'ya taşıyın (isteğe bağlı). | alfa, charlie |
| C4 | Yazım birliği: "mAP50–95" / "mAP50-95"; "XAI model" yerine "XAI-augmented model". | — |
| C5 | Benzerlik raporu alın (≤ %30). Bu denetimde yüzde **üretilmemiştir**. | EGE kuralı |

---

## P2 — Gönderim öncesi ÖNERİLEN (yalnızca çıkarım veya tek bir eğitim)

| # | İş | Süre | Ne kazandırır |
|---|---|---|---|
| D1 | **Görüntü düzeyinde eşleştirilmiş bootstrap** (2000 tekrar). Koordinatörün sonucu: rastgele − XAI genel [0,90; 4,42], taşıt [2,64; 7,00], insan [−2,31; 3,46]; XAI − taban taşıt [−5,23; −1,47]. Yazar yeniden üretip "test-sampling uncertainty only; seed variance not included; optimistic because consecutive frames are correlated" çekincesiyle ekleyebilir. | ≈ 5 dk GPU | Okuyucu "rastgele > XAI" sıralamasının test örneklemesine dayanıklılığını görür |
| D2 | **Sızıntısız rastgele kol:** Rastgele havuzdan 8896–10416 aralığındaki kareleri dışlayın, seed 42 ile yeniden örnekleyin ve Rastgele-200'ü aynı ayarlarla yeniden eğitin (≈ 32 dk; önceki eğitim 1.911 s sürdü). Seçilen 100 kare değişeceği için yeni seçimi de kaydedin. | ≈ 40 dk | Sızıntıyı tamamen ortadan kaldırır; A1 ve B5 gereksizleşir |
| D3 | 2–3 doğrulanmış kaynak ekleyin (01 §4, ör. Choi et al. 2021; Kao et al. 2018/2019). Her eklemeden sonra `citecheck` çalıştırın. | 30 dk | Özgünlük konumlandırması |
| D4 | DOI ekleyin: Bengar et al. 2019 (10.1109/ICCVW.2019.00120), Petsiuk et al. 2021 (10.1109/CVPR46437.2021.01128) | 5 dk | APA tamlığı |

---

## P3 — Gönderim sonrası (kongre bildirisi için zorunlu değil)

1. Aynı 900 karelik havuzdan **rastgele** ve **uniform stride** 100'er kare; aynı etiketleme prosedürü. Seçim kuralını izole eden asıl deney budur.
2. **≥ 3 seed**; ortalama ± SS.
3. **Sınıf veya sahne eşleşmiş** kontrol (ör. 861 adaydan yalnızca park sahneleri veya yalnızca insan içeren kareler).
4. **D skoru ile taban modelin tespit hatası (FN/FP) arasındaki ilişki** (etiketli doğrulama ve test karelerinde Spearman veya AUROC).
5. **Ablasyon:** homografili ve homografisiz; yalnızca D, yalnızca O; 4×4, 8×8 ve 16×16 ızgara; güven eşiği 0,5 ve 0,8.
6. **Saliency sanity check** (ağırlık rastgeleleştirme).
7. **Belirsizlik örneklemesi** veya core-set temel çizgisi.
8. İkinci bir video veya uçuşta dış doğrulama.
9. Kod, seçim CSV'leri ve etiketlerin paylaşılması (video izni uygunsa).

---

## Hızlı kontrol listesi (gönderimden hemen önce)

- [ ] Özet: "person detections" ifadesi düzeltildi (P0-1); kelime sayısı 200–300 (yeniden sayıldı)
- [ ] Rastgele koldaki test ve doğrulama komşuları yazıldı (A1) **veya** rastgele kol sızıntısız yeniden eğitildi (D2)
- [ ] Zaman bloklu bölme kayıttan yazıldı (A2)
- [ ] Aday hunisi ve taşıt izleri yazıldı (A3)
- [ ] Optimizer eşitliği yazıldı (A4); etkin batch düzeltildi (A5); 50/50 epoch ve best epoch eklendi (A6)
- [ ] Taban aynı protokolle yeniden değerlendirildi ve çekinceler güncellendi (A7)
- [ ] Sonuç'un son cümlesi yeniden yazıldı (A8)
- [ ] XAI karelerine bakıldı; taşıt durumu yazıldı (A9)
- [ ] "Muelly, M." (A10)
- [ ] Yöntem ayrıntıları geri kondu (B1); sınıf dağılımı tablosu (B2); etiket kaynağı (B3); NMS kaydı (B4)
- [ ] DISCUSSION/SONUÇ başlık hiyerarşisi (C1); Şekil 1 etiketleri (C2)
- [ ] Benzerlik raporu ≤ %30 (C5)
- [ ] Tam metin ≥ 4 sayfa (şu an 8 ✔); TNR 12; satır aralığı 1,0; girinti yok ✔
- [ ] E-posta: meetconege@gmail.com; konu: "MEETCON-EGE"
