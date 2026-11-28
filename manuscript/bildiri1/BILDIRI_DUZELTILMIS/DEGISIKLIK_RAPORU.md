# Değişiklik Raporu — MEETCON-EGE 5 Bildirisi (Revizyon Modu)

**Tarih:** 05.11.2026
**Kaynak dosyalar (dokunulmadı):** `MEETCON_EGE_5_TAM_METIN_REVIZE.docx`, `MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx` (değişiklik zamanı 16:15, değişmedi)
**Çıktılar:**
- `MEETCON_EGE_5_TAM_METIN_DUZELTILMIS.docx`
- `MEETCON_EGE_5_OZET_BILDIRI_DUZELTILMIS.docx`
- `_analiz/` — kullanılan betikler, gerçek çıktı dosyaları ve konsol kaydı

**İlke:** Yeni eğitim yapılmadı. Hiçbir başarı değeri uydurulmadı. Metne eklenen her sayı ya yazarın kayıt dosyalarından ya da `_analiz/` altında bu revizyonda çalıştırılan ve kaydedilen yalnızca-çıkarım analizlerinden alındı. XAI karelerinin görsel incelemesinin yapıldığı **iddia edilmedi**.

---

## 1. Kullanılan kanıtlar

| Kanıt | Dosya | Ne doğrulandı |
|---|---|---|
| Zaman bloklu bölme | `calisma/hazirlama.json`, `manifest/{train,val,test,pool}.csv` | Bölgeler 0–8895 / 8904–9411 / 9420–10416, 0,3 s tampon. İlk eğitim 65–8891, havuz 0–8881, test 9420–10401 |
| Sınıf dağılımları | `veri_kumeleri/ilk100/{train,val,test}/labels` (yeniden sayıldı) | 312/44, 72/189, 103/347. Eklenen XAI 529/0, rastgele 374/38 |
| XAI aday hunisi | `xai_yeni_model/{uygunluk_raporu.json, xai_durum.json, xai_puanlari.csv, XAI_100.csv}` | 900 → 499 → 344 (319 insan / 25 taşıt) → 160 → 100. Medyan S: insan 0,536, taşıt 0,068 (taşıt en yüksek 0,401). Seçilen 100'ün 100'ü insan. Kareler 301–8432, en küçük aralık 23 kare |
| Yöntem parametreleri | `run.py`, `secim_1280_yeni_model.py` | Maske 114; q formülü; hedef IoU ≥ 0,20; inceleme bölgesi kutunun 4 katı (en az 220 px); O için 1,5× kutu; ORB 1500, oran testi 0,75; RANSAC 3 px, ≥ 12 inlier, oran ≥ 0,55; H₁₂₈₀ = S·H₆₄₀·S⁻¹; havuz içi normalize sıra; dinamik programlama ile aralık kısıtlı en büyük toplam skor |
| Optimizer | 3 × `args.yaml`, `results.csv`, Ultralytics 8.4.175 `trainer.py` (satır 1173–1182) | Taban `auto` → AdamW, lr0 = round(0,002·5/6; 6) = 0,001667, momentum 0,9, warmup_bias_lr 0. 200'lük modeller AdamW, 0,001667, 0,9, warmup_bias_lr 0,1 |
| Epoch | 3 × `results.csv`; fitness = mAP50–95 (`metrics.py` satır 1019) | 50/50 epoch; en iyi epoch 39 / 37 / 49 |
| Sürüm | 3 × `best.pt` meta verisi | 8.4.175 |
| Rastgele kol sızıntısı | `testt3/deney_rastgele_yeni/secim_kaydi.csv` + manifest | 9480, 9780, 10020 → teste 6, 6, 3 kare; 8940, 9240 → doğrulamaya 1 kare |
| Etiket kaynağı | `manifest/test.csv` (`original_label`), `secim_kaydi.csv` | Test ve rastgele etiketler aynı `testt3_veri` kümesinden |
| NMS ilk test kaydı | `testt3/nms_tekrar_test_sonuclari/` | Klasörler boş; ≈0,6932 değerinin kaydı yok → metinden çıkarıldı |
| Kaynakça | Crossref API (doi.org kayıtları) | Choi 2021, Kao 2019, Bengar 2019, Petsiuk 2021, Yamani 2024 künyeleri ve sayfaları |

### 1.1 Bu revizyonda çalıştırılan analizler (yalnızca çıkarım)

Betik: `_analiz/analiz_yeniden_degerlendirme.py`. Çıktılar: `_analiz/cikti/yeniden_degerlendirme_sonuclari.json`, `bootstrap_sonuclari.json`, `_analiz/cikti_konsol.log`.

Betik önce şunları doğruladı:
- İki test klasörünün 100 görüntüsü ve 100 etiketi SHA-256 düzeyinde aynı.
- Rastgele kare listesi doğrudan `secim_kaydi.csv` kaydından türetildi; denetimdeki `random_added_frames.txt` dosyası 99 satırdı, kullanılmadı.
- Test verisi `_analiz/cikti/data` altına kopyalandı; kaynak klasörlere `labels.cache` yazılmadı.

Protokol: imgsz 1280, batch 2, conf 0,001, IoU 0,7, max_det 300, NMS süre sınırı 10 s/görüntü, Ultralytics 8.4.175, RTX 3050.

| Model | P | R | mAP50 | mAP50–95 | İnsan | Taşıt | NMS uyarısı |
|---|---|---|---|---|---|---|---|
| Taban 100 | 93,11 | 84,66 | 94,58 | **66,79** | 66,43 | 67,16 | 0 |
| XAI 200 | 94,04 | 90,57 | 95,06 | 69,17 | 74,43 | 63,91 | 0 |
| Rastgele 200 | 93,40 | 95,24 | 96,55 | 71,68 | 74,73 | 68,63 | 0 |
| *Alt küme (83 görüntü / 326 kutu)* | | | | | | | |
| Taban 100 | | | | 65,26 | 65,33 | 65,18 | 0 |
| XAI 200 | | | | 67,02 | 72,62 | 61,43 | 0 |
| Rastgele 200 | | | | 69,01 | 71,88 | 66,14 | 0 |

- **Alt küme:** Çıkarılan 17 test karesi 9457, 9474, 9486, 9496, 9503, 9509, 9753, 9763, 9774, 9792, 9797, 9999, 10014, 10023, 10034, 10045, 10049. Bunlar rastgele kolun test bölgesindeki üç karesine ±30 kare uzaklıkta.
- **Bootstrap:** 2000 tekrar, eşleştirilmiş görüntü düzeyinde, rng 42. Resmî değerler bu tahminlerden birebir yeniden hesaplandı. %95 güven aralıkları:
  - Rastgele − XAI genel [0,90; 4,42], insan [−2,31; 3,46], taşıt [2,64; 7,00].
  - XAI − taban genel [0,38; 4,29], insan [4,43; 11,34], taşıt [−5,23; −1,47].
- **Otomatik taşıt taraması** (`_analiz/xai_tasit_taramasi.py`, `cikti/xai_tasit_taramasi.json`): Taban ve rastgele modeller, 100 XAI karesinin hiçbirinde güven ≥ 0,5 ile taşıt bulmadı. Metinde yalnızca **destekleyici, kesin olmayan** bilgi olarak yer aldı; görsel denetimin yapılmadığı açıkça yazıldı.

---

## 2. Yapılan değişiklikler

### Özet (TR + EN; tam metin ve özet bildiri dosyalarında birebir aynı)

- "person detections" yerine "high-confidence detections … all of them person-centered" yazıldı (TR: "yüksek güvenli tespitler … tamamı insan merkezli").
- "Descriptive pilot", "consecutive time blocks" ve "aynı videonun koleksiyonu" eklendi.
- Taban modelin aynı protokolle değerlendirildiği ve taban taşıt değeri (67,16) eklendi.
- Sızıntı cümlesi eklendi: "five random additions were temporal neighbors of test or validation frames".
- Yer açmak için NMS ayrıntısı, EN'deki eğitim ayarları cümlesi ve "2,51 yp" cümlesi çıkarıldı. 2,51 yp farkı gövdede duruyor.
- Terim birliği sağlandı: "örtme duyarlılığı", "mAP50–95", "XAI-augmented model".
- Kelime sayıları: **EN 285, TR 250** (200–300 aralığında).
- Başlık ve anahtar kelimeler değişmedi.

### Tam metin

| Bölüm | Değişiklik |
|---|---|
| Giriş ¶2 | Choi et al. (2021) ve Kao et al. (2019) eklendi. Bu belirsizlik tabanlı temel çizgilerin uygulanmadığı açıkça yazıldı. |
| Giriş ¶3 | Rastgele adayların "aynı videonun" etiketli koleksiyonundan geldiği eklendi. |
| Research Integrity ¶1 | Görsel denetimin **yapılmadığı** yazıldı. Otomatik tarama "supporting but non-conclusive" olarak verildi. Taşıt etiket tamlığı "unverified" olarak kaldı. |
| Detector ¶1 | Pertürbasyon ayrıntıları eklendi: bölge, 114, q, IoU 0,20, en küçük hücre boyutu ≈27 px. |
| Detector ¶3 | ORB/RANSAC parametreleri ve 640 → 1280 homografi ölçeklemesi eklendi. |
| Data Splits ¶1 | "Strict time-block … not claimed" cümlesi kaldırıldı. Kayıttaki zaman bloklu bölme yazıldı. |
| Data Splits ¶2 | Sınıf dağılımları, eleme ölçütü (SHA-256 ve kare numarası) ve **kesinleşmiş sızıntı** (5 kare) yazıldı. XAI havuzunun teste uzaklığı (539 kare ≈ 18 s) eklendi. |
| Data Splits ¶3 | Koleksiyonun aynı video olduğu ve etiket kaynağı farkı eklendi. |
| Tablo 1 | Taban satırında "—" yerine "0" yazıldı. Yapı ve biçim değişmedi. |
| Ranking ¶1–3 | Aday hunisi (900 → 499 → 344 [319/25] → 160 → 100) eklendi. D ve O tanımları, normalize sıra ve dinamik programlamayla seçim yazıldı. **"Only person detections contributed" hatası düzeltildi:** iki sınıf da skorlandı, taşıt izleri düşük sıralandı. |
| Şekil 1 alt yazısı | Görsel değiştirilmedi. Panel etiketlerinin İngilizce karşılıkları alt yazıya eklendi. |
| Training ¶1 | Optimizer eşitliği eklendi: auto → AdamW, 0,001667; yalnızca bias ısınması farklı. Etkin batch düzeltildi (64, 32 adım biriktirme, epoch başına adım sayısı). 50/50 epoch ve en iyi epoch'lar (39 / 37 / 49) eklendi. Sürüm 8.4.175 olarak yazıldı. |
| Evaluation ¶1 | Tabanın aynı protokolle post-hoc yeniden değerlendirildiği yazıldı. Doğrulama komşularının checkpoint seçimine olası etkisi belirtildi. |
| Evaluation ¶2 | Kaydı bulunmayan ≈0,6932 değeri çıkarıldı. |
| Findings ¶ (Tablo 2 sonrası) | "Not certified as identical-protocol" çekincesi kaldırıldı, çünkü taban aynı protokolle yeniden ölçüldü. |
| Findings (yeni paragraf) | Bootstrap güven aralıkları ve keşifsel duyarlılık analizi eklendi. Sınırlamaları yazıldı: tek seed, ardışık kareler, iyimser aralık, "does not resolve the leakage problem". |
| Başlık yapısı | Boş "DISCUSSION" başlığının altına sınırlılık paragrafı taşındı. "SONUÇ / CONCLUSION" Heading 2'den Heading 1'e alındı. Başlık metinleri değiştirilmedi. |
| Discussion | Sınırlılıklar güncellendi: havuz, sızıntı, etiket kaynağı, sınıf bileşimi, eksik temel çizgiler, ablasyon, D–hata ilişkisi, sanity check, görsel denetim, sızıntısız yeniden eğitimin yapılmadığı. |
| Conclusion | "Most concrete finding" cümlesi betimsel gözlem olarak yeniden yazıldı. Desen seçim kuralına değil sınıf bileşimi, havuz ve test bölgesine zamansal yakınlık farklarına bağlandı. "Advantage or disadvantage" iddia edilmediği eklendi. Sahne iddiası (park/spor alanı) görsel denetim olmadığı için **eklenmedi**. |
| Kaynakça | "Muelly, J." → "Muelly, M.". Bengar (DOI, 914–923), Petsiuk 2021 (DOI, IEEE sayfaları 11438–11447) ve Yamani (DOI, IEEE sayfaları 1849–1858) güncellendi. Choi et al. (2021) ve Kao et al. (2019) eklendi. Kaynak sayısı 15. |

### Özet bildiri formu

- Yalnızca ÖZET ve ABSTRACT paragrafları değiştirildi (tam metinle birebir aynı).
- Form tabloları, başlıklar ve yazar bilgileri değişmedi. İkinci yazar "Öğr. Gör. Muhammed Can Hakan Bodur" olarak duruyor; uzmanlık alanı ve ORCID "—" olarak bırakıldı (uydurulmadı).

---

## 3. Hakem raporlarındaki sorunların durumu

| # | Sorun (kaynak rapor) | Durum | Açıklama |
|---|---|---|---|
| 1 | Rastgele kolda açıklanmayan test (3) ve doğrulama (2) yakın kopyaları (08 #1, 11 A1) | **Kısmen giderildi** | Açıkça yazıldı, duyarlılık analizi eklendi. Sızıntının kendisi yeniden eğitim gerektiriyor ve giderilmedi. |
| 2 | Kollar denk değil: havuz, sınıf, sahne, etiket kaynağı (08 #2) | **Kısmen giderildi** | Bütün farklar metinde açık. Denk bir kontrol kolu yeni deney gerektiriyor. |
| 3 | "Only person detections contributed" ve özetteki karşılığı (08 #3, 11 A3, P0-1) | **Giderildi** | Kayda göre düzeltildi. "Top-ranked" önerisi yerine kodla uyumlu "aralık kısıtlı en büyük toplam skor" tanımı kullanıldı. |
| 4 | Doğrulanabilir olguların "doğrulanmadı" bırakılması (08 #4, 11 A2/A4/A6) | **Giderildi** | Zaman bloğu, optimizer, epoch'lar ve sürüm kayıtlardan yazıldı. |
| 5 | Etkin batch hatası (08 #5, 11 A5) | **Giderildi** | |
| 6 | Yöntem ayrıntıları eksik (08 #6, 11 B1) | **Giderildi** | Koddan doğrulanarak eklendi. |
| 7 | Belirsizlik yok, tek seed (08 #7, 11 D1) | **Kısmen giderildi** | Bootstrap eklendi. Çoklu seed yapılmadı (yeni eğitim gerekiyor). |
| 8 | XAI sinyalinin bilgilendiriciliği gösterilmemiş; TV döngüsel; 8×8 ızgara (08 #8) | **Kısmen giderildi** | Izgaranın genişletilmiş bölgeye uygulandığı açıklandı. D–hata ilişkisi ve ablasyon yapılmadı, sınırlılıkta yazılı. |
| 9 | Aynı havuzdan temel çizgi yok (08 #9) | **Giderilemedi** | Yeni deney gerekiyor. Sınırlılık olarak yazıldı. |
| 10 | DISCUSSION / SONUÇ hiyerarşisi (08 #10, 11 C1) | **Giderildi** | |
| 11 | Şekil 1 etiketleri karaktersiz Türkçe (11 C2) | **Kısmen giderildi** | Görsel korundu; etiket karşılıkları alt yazıya eklendi. Görsel yeniden üretilmedi. |
| 12 | "Muelly, J." (01, 11 A10) | **Giderildi** | |
| 13 | Taban modelin aynı protokolle ölçülmemesi (11 A7) | **Giderildi** | Bu revizyonda çalıştırıldı ve kaydedildi (66,79, uyarı yok). Tablo 4 yapısı korunduğu için taban sütunu tabloya eklenmedi; bilgi metinde. |
| 14 | "Most concrete finding" cümlesi (11 A8, 10 T1) | **Giderildi** | Betimsel olarak yeniden yazıldı. Sahne iddiası görsel denetim gerektirdiği için eklenmedi. |
| 15 | XAI karelerinde taşıt durumu (11 A9) | **Kısmen giderildi** | Otomatik tarama kesin olmayan kanıt olarak eklendi. **Görsel denetim yapılmadı** ve metinde böyle yazıyor. |
| 16 | Sınıf dağılımı tablosu (11 B2) | **Giderildi** | Değerler metinde, Tablo 1'de "0". Tabloya satır eklenmedi (tablo yapısı korundu). |
| 17 | Etiket kaynağı (11 B3) | **Kısmen giderildi** | Kaynak farkı yazıldı. Etiketleyen kişi ve kullanılan araç bilinmiyor, yazılmadı. |
| 18 | NMS ilk test kaydı ve 0,6932 (11 B4) | **Giderildi** | Değer çıkarıldı. |
| 19 | Duyarlılık analizi (11 B5) | **Giderildi** | Keşifsel olarak, sınırlamalarıyla eklendi. |
| 20 | "Research Integrity" bölümünün yeri (11 C3) | **Giderilemedi (bilinçli)** | Başlıkların korunması istendiği için taşınmadı. |
| 21 | Yazım birliği: mAP50–95, XAI-augmented (11 C4, 10 T4) | **Giderildi** | |
| 22 | Benzerlik raporu ≤ %30 (11 C5) | **Giderilemedi** | Bu ortamda üretilemez. Yazarın gönderimden önce alması gerekiyor. |
| 23 | Sızıntısız rastgele kolla yeniden eğitim (11 D2) | **Giderilemedi** | Yeni eğitim yasaklandı. Sınırlılıkta yazıldı. |
| 24 | Eksik literatür (11 D3, 01 §4) | **Giderildi** | Choi 2021 ve Kao 2019 Crossref ile doğrulanarak eklendi. 2025–2026 kaynağı eklenmedi. |
| 25 | DOI eksikleri (11 D4, 01 §6) | **Giderildi** | Yamani için IEEE sürümüne geçildi. |
| 26 | Özette sızıntının belirtilmesi (11 P0-2, 10 T5) | **Giderildi** | |
| 27 | EN özetin 300 kelime sınırına yakınlığı (11 P0-3) | **Giderildi** | 285 kelime. |
| 28 | Özette optimizer ifadesi ile gövdenin çelişmesi (10 T2) | **Giderildi** | Gövde düzeltildi. |
| 29 | Başlıkta "XAI Frame Selection" (08 §3) | **Değiştirilmedi (bilinçli)** | Kurul zorunlu bulmadı; başlıkların korunması istendi. Negatif sonuç özette açık. |
| 30 | P/R'nin seçilen işlem noktasında raporlanması (bravo) | **Değiştirilmedi** | Metinde zaten belirtiliyor (Findings ¶1). |
| 31 | Tek video, dış geçerlilik (delta) | **Giderilemedi** | Yeni veri gerekiyor. Başlık ve sınırlılıkta açık. |
| 32 | Saliency sanity check, belirsizlik/core-set temel çizgisi (P3) | **Giderilemedi** | Yeni deney gerekiyor. Sınırlılıkta yazılı. |
| 33 | İkinci yazarın uzmanlık alanı ve ORCID'i (10 §5) | **Giderilemedi** | Bilgi verilmedi, uydurulmadı. |

---

## 4. Giderilemeyen sorunlar (özet liste)

1. Rastgele koldaki zamansal sızıntının kendisi (açıklandı; düzeltilmesi için yeniden eğitim gerekiyor).
2. Aynı havuzdan, aynı etiketleme süreciyle eşleşmiş temel çizgi: rastgele, uniform stride, belirsizlik veya core-set.
3. Çoklu seed ve eğitim varyansı.
4. D skoru ile tespit hatası ilişkisi, homografi ve D/O ablasyonu, saliency sanity check.
5. 100 XAI karesinin **görsel** denetimi (yazarın yapması gerekiyor). Denetim yapılırsa Research Integrity ¶1 ve Ranking ¶3 cümleleri güncellenebilir.
6. Etiketleyen kişi ve etiketleme aracı bilgisi.
7. İkinci veya dış bir video.
8. Benzerlik raporu (≤ %30).
9. İkinci yazarın uzmanlık alanı ve ORCID'i (form alanları "—").

---

## 5. Biçim kontrolü

`_analiz/kontrol.py` sonuçları:

**Tam metin**
- Sayfa düzeni, kenar boşlukları ve bölüm sayısı aynı.
- `styles.xml`, medya, numaralandırma ve başlık/altbilgi parçaları **byte düzeyinde aynı**.
- 4 tablonun boyutu ve hücre biçimleri aynı. Tek içerik değişikliği Tablo 1'deki iki "—" → "0".
- 1 görsel (Şekil 1) değişmedi.
- Bütün paragraflar orijinaldeki bir paragrafın biçimini taşıyor (TNR 12; şekil alt yazısı 10).
- "mAP50-95" (tire) kalmadı. "İHA" geçmiyor. Tek "UAV" Yamani et al. makalesinin kendi başlığında.

**Özet bildiri**
- Bölümler, form tabloları ve biçim aynı. Yalnızca iki özet paragrafının metni değişti.

**Atıf / kaynakça**
- 15 kaynak, 15 metin içi atıf, birebir eşleşme. Kaynakça alfabetik sırada.

**Kelime sayıları**
- EN özet 285, TR özet 250 (iki dosyada da aynı).

**Sayfa sayısı: doğrulanamadı.** Word ile PDF dışa aktarımı denendi. Word görünmez bir iletişim kutusunda takıldı ve durduruldu; hiçbir dosya değişmedi. Metin yaklaşık 1–2 sayfa uzadı (orijinal 8 sayfaydı). Kongrenin "en az 4 sayfa" kuralı açısından risk yok, ancak tablo ve şekil yerleşimi Word'de açılıp gözle kontrol edilmelidir.
