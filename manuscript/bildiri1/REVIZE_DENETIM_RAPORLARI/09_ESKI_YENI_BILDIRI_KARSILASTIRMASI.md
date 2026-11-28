# 09 — Eski ve Yeni Bildiri Karşılaştırması

**Tarih:** 05.11.2026
**Amaç:** Önceki eleştirilerin revize sürümde giderilip giderilmediğini belirlemek. Eski dosyalar **yalnızca karşılaştırma için** okundu. Eski sürümlerin sonuçları yeni sürümün sonuçları gibi kullanılmadı.

## 0. Karşılaştırılan sürümler

| Kod | Dosya | Hakem turu | Not |
|---|---|---|---|
| **v0** | `bildiri/Drone_XAI_MEETCON_2026_Tam_Metin.docx` | 1. tur: `bildiri/papers/Drone_XAI_MEETCON_2026_Tam_Metin/` (3 hakem; kararlar Ret / Ret / Ret) | Yalnızca taban ve XAI modeli var; **rastgele kol yok** |
| **v1** | `bildiri/MEETCON_EGE_BILDIRILER_2026/MEETCON_EGE_5_TAM_METIN_2026.docx` (+ özet) | 2. tur: `…/BILIMSEL_DENETIM/` (5 hakem; oy birliğiyle Majör revizyon) | Rastgele kol eklenmiş; NMS tekrar testi |
| **v2** | `bildiri1/MEETCON_EGE_5_TAM_METIN_REVIZE.docx` (+ özet) | **Bu denetim** | İncelenen sürüm |

### Önemli tespit: v1 → v2 arasında deney sonuçları değişmedi

İki sürümün kaynakça öncesi metinlerindeki bütün sayılar programla karşılaştırıldı:
- v1'de olup v2'de olmayan sayılar yalnızca **"46"** (5 dk **46** s → **48** s düzeltmesi), **"2018"** (Zhu et al. yılı → 2019) ve bir "2".
- v2'de yeni görünen sayıların **tamamı**, v1'de zaten bulunan değerlerin yeni cümlelerde tekrarı veya yeni türetilmiş değerlerdir: 4,72 / 2,36 / 0,30 yp ayrıştırması, 347,5 s, 8.4.175 sürüm bilgisi, nbs = 64, Şekil 1 alt yazısındaki TV değerleri, yeni kaynak yılları (2017, 2019).
- **Tablo 1–4 ve özetlerdeki bütün P, R, mAP50, mAP50-95 ve etiket sayıları v1 ile birebir aynı.**

Dolayısıyla "bazı deney sonuçlarını değiştirdim" ifadesi **v1'e göre doğrulanamıyor**: v2'deki değişiklikler metin, başlık, çekince ve kaynakça değişiklikleridir. **v0'a göre** ise önemli bir yeni deney var: rastgele seçim kolu ve iki 200'lük modelin NMS uyarısız tekrar değerlendirmesi. Bu yeni sonuçlar (v1'de ilk kez raporlanan) bu denetimde yazarın deney kayıtlarıyla doğrulandı (bkz. 02).

> Yazar v1'den sonra yeni bir eğitim veya değerlendirme yaptıysa, bunun çıktısı v2 metnine yansımamış. Diskteki dosya zaman damgaları da bununla uyumlu: rastgele eğitimin `results.csv` ve `best.pt` dosyaları 05.11.2026 14:33, NMS tekrar betiği 14:47, v1 tam metin 15:23, v2 tam metin 16:15. v1 ile v2 arasında yeni bir eğitim veya test çıktısı bulunamadı. Zaman damgaları yalnızca yardımcı kanıttır.

---

## 1. Görevde listelenen 10 eleştirinin durumu

Sınıflandırma, **v2 metnine** ve koordinatörün **deney kayıtlarından doğruladığı olgulara** (02) dayanır. "Metinde" ve "kayıtta" ayrımı yapılmıştır: bir sorun kayıtlarla çözülebilir olduğu hâlde metinde çözülmemişse "kısmen" sayılmıştır.

| # | Eleştiri (ilk kaynak) | v2'deki durum | Sınıf | Kanıt |
|---|---|---|---|---|
| 1 | XAI seçimi rastgele seçimle karşılaştırılmamış (v0, 1. tur, 3/3 hakem) | Rastgele kol var (v1'den beri): aynı ilk 100, aynı eğitim ayarları, aynı test, aynı protokol. **Ancak** aday havuzu farklı (videonun tamamından önceden etiketli 861 kare; XAI 900 karelik havuzdan). Sınıf bileşimi farklı (374/38 ve 529/0), etiket kaynağı farklı (rastgele kol test etiketleriyle aynı kaynaktan). Rastgele kolda **3 test ve 2 doğrulama yakın kopyası** var. | **Kısmen giderildi** | Tam metin "Video, Data Splits…" ve Tablo 1; kayıtlar: `secim_kaydi.csv`, 02 §3–4 |
| 2 | Farklı optimizer (v0: taban `auto`, XAI açık AdamW) | v2 metni "it is not established that the baseline used different optimization" diyor; Sonuç bölümünde hâlâ "baseline optimizer configuration … not independently verified to be matched" yazıyor. **Kayıtlar sorunu çözüyor:** `auto` → AdamW, lr 0,001667, β1 0,9; tek fark bias ısınma lr'si. Metin bu çözümü kullanmıyor. | **Kısmen giderildi** (bilimsel olarak sorun yok; metinde belirsiz bırakılmış) | `args.yaml` ×3, `results.csv` lr sütunları, Ultralytics 8.4.175 `trainer.py` (02 §2.2) |
| 3 | Yalnızca tek seed ile eğitim | Her koşulda tek seed (42); ortalama ± SS yok. Sınırlılık olarak açıkça yazılmış ("one training seed per condition"). | **Giderilmedi** (dürüstçe beyan edilmiş) | Özet son cümlesi; Training protocol |
| 4 | Taşıt sınıfında performans düşüşü (v0) | Düşüş aynen sürüyor (67,16 → 63,91). Artık **açıkça raporlanıyor ve yorumlanıyor**: sınıf bileşimiyle ilişkilendiriliyor, genel farkın ≈ 2,36 yp'sinin taşıttan geldiği hesaplanmış, Sonuç'ta "en somut sınıf bulgusu" olarak sunulmuş. Düşüş bir sonuçtur; "giderilmesi" beklenmez. Beklenen doğru raporlanmasıdır. | **Kısmen giderildi** (raporlama ✔, nedeni test edilmedi) | Tablo 3, Bulgular 3. paragraf, Sonuç son cümlesi; bootstrap GA [−5,2; −1,5] (02 §5) |
| 5 | Seçilen XAI karelerinde taşıt bulunmaması (v0) | v2, sıfır taşıt etiketinin "görünür taşıt yok" anlamına gelmediğini ve görsel denetimin yapılmadığını yazıyor. Ayrıca "only confidence-eligible **person** detections contributed this score" diyor; **bu kayıtla çelişiyor**: 344 uygun izin 25'i taşıt, skorlanmış ama düşük sıralanmış. Koordinatör kontrolü: iki model 100 karede 0 taşıt tespit etti, görsel olarak park sahneleri. | **Kısmen giderildi** (belirsizlik dürüstçe beyan edilmiş; neden yanlış açıklanmış; çözülebilir kontrol yapılmamış) | Ranking paragrafı; `xai_puanlari.csv`; `xai_vehicle_scan.json` |
| 6 | XAI doğrulamasının döngüsel olması (v0, 3/3 hakem) | TV tanılaması artık "partly circular", "may reflect alignment error", "cannot independently validate usefulness" olarak sunuluyor. Şekil 1 alt yazısı "not evidence of a causal selection benefit" diyor. **Bağımsız doğrulama (hata korelasyonu, sanity check) eklenmemiş.** | **Kısmen giderildi** (aşırı iddia kaldırıldı; döngüsellik sürüyor) | Ranking son paragrafı, Şekil 1 alt yazısı |
| 7 | Literatür ve teknik açıklama eksikleri (v0, v1) | **Literatür:** Bengar et al. (2019) ve Grad-CAM eklendi, doğru bağlamda kullanıldı; alt başlıklar içeriğe uygun hâle getirildi. Nesne tespiti için aktif öğrenme ve 2023 sonrası kaynak hâlâ yok. **Teknik açıklama:** Ultralytics sürümü, mosaic ve nbs eklendi. **Ancak** v0'da bulunan q formülü, maske değeri 114, D ve O tanımları, yüzdelik sıralama, aralık çizelgeleme ve 499/344/160 aday akışı v2'de **yok**; "should be extracted from the executable experiment script… not independently confirmed" deniyor. Tekrar üretilebilirlik v0'a göre **geriledi**. | **Kısmen giderildi** | Background bölümü; Ranking paragrafı; v0 "Occlusion response" paragrafı |
| 8 | Eğitim ve test veri setleri arasında olası veri sızıntısı (v0, v1) | v2 riski açıkça kabul ediyor ("leakage remains possible"), ancak bölmenin zaman bloklu olduğunu da "doğrulanmadı" diye geri çekiyor. v0 "chronological holdouts … temporal buffer" diyordu. **Kayıtlar:** zaman bloklu bölme ve 0,3 s tampon gerçekten var; XAI kolu temiz; **rastgele kolda 3 test ve 2 doğrulama yakın kopyası** var. Etkilenen test görüntüleri çıkarıldığında rastgele − XAI farkı 2,51 → 1,99 yp. | **Giderilmedi** (somut sızıntı var ve açıklanmıyor) | `hazirlama.json`, `manifest/*.csv`, `secim_kaydi.csv`, `leak_pairs.jpg` (02 §4) |
| 9 | Eksik veya abartılı bilimsel iddialar (v0, v1) | Başlık "…: A Single-Video Pilot Study" oldu; "active learning" başlıktan ve anahtar kelimelerden çıkarıldı; "solely" kaldırıldı; nedensellik, etiketleme süresi ve genelleme iddiası yok. Sonuç, betimsel ve sınırlı. Kalan küçük sorun: özet "For matched **person** detections … maps were generated" diyerek seçim mekanizmasını yanlış tanımlıyor (bkz. #5). | **Giderildi** (küçük olgusal düzeltme dışında) | Başlık, anahtar kelimeler, özet son cümleleri, Sonuç |
| 10 | Tek video kullanılması (v0) | Hâlâ tek video. Başlıkta ve sınırlılıklarda açıkça yazılmış; genelleme iddiası yok. | **Giderilmedi** (beyan edilmiş sınırlılık) | Başlık; Giriş son paragrafı |

**Sayım:** Giderildi **1** · Kısmen giderildi **6** · Giderilmedi **3** · Doğrulanamıyor **0**

> **Neden "doğrulanamıyor" yok?** Bu turda yazarın deney kayıtları diskte bulundu ve okundu. Kayıtlar olmasaydı #1, #2, #5 ve #8 "doğrulanamıyor" olurdu.

---

## 2. Önceki turun (v1, 5 hakem) kesin hata listesi (K1–K11)

| # | v1 hatası | v2 | Kanıt |
|---|---|---|---|
| K1 | İki dosyada farklı başlık | ✔ Giderildi — iki dosyada aynı İngilizce başlık; özette eşleşen Türkçe başlık | TM ve ÖB başlıkları |
| K2 | "Active Learning" başlığı | ✔ Giderildi | — |
| K3 | Dört farklı anahtar kelime listesi | ✔ Giderildi — iki dosyada ve iki dilde aynı 6 terim | — |
| K4 | TR özette "çakışmayan" ifadesi | ✔ Giderildi — "birebir görüntü kopyaları (SHA-256) dışlanarak" | TR özet |
| K5 | Şablondan kalan alt başlıklar | ✔ Giderildi | Yeni başlıklar: Research Integrity…, Detector and Perturbation-Based Sensitivity, Video, Data Splits…, Camera-Motion-Compensated Temporal Ranking, Training and Evaluation Protocol |
| K6 | Başlıklar Calibri | ✔ Giderildi — başlık metni TNR; yalnızca başlık sonu boşluklarında Calibri gömülü (görünmez) | PDF yazı tipi listesi (kopya) |
| K7 | Taban farklı protokolle ölçülmüş | ⚠ **Yazar yeniden değerlendirmedi**; metne ayrıntılı çekince eklendi. Koordinatörün ölçümüne göre aynı protokolde de 66,79 çıkıyor. | 02 §2.3 |
| K8 | Video süresi tutarsızlığı | ✔ Giderildi (5 dk 48 s; 347,5 s) | — |
| K9 | Zhu et al. ve RISE bağlantıları | ✔ Giderildi | 01 |
| K10 | Şekil 1 etiketleri ve alt yazı yeri | ⚠ Kısmen — alt yazı şeklin altında ve tek örnek / medyan ayrımı yapılmış ✔; panel etiketleri hâlâ "YUKSEK / ONCEKI / SIMDI / FARK" ✖ | PDF s. 5 |
| K11 | Özet gövdesi 10,5 pt | ✔ Giderildi (12 pt) | Biçim ölçümü |

## 3. Önceki turun açıklama ile çözülebilir belirsizlikleri (A1–A8)

| # | Belirsizlik | v2 | Kayıtlarda çözüm |
|---|---|---|---|
| A1 | Bölme yöntemi | ✖ "not independently verified … not claimed" | `hazirlama.json`: zaman blokları + 0,3 s tampon |
| A2 | 1.142 görüntülük koleksiyonun kaynağı | ✖ yazılmamış | Aynı video; test etiketleriyle aynı etiket seti |
| A3 | XAI havuzu ile test ilişkisi | ⚠ "not established" | Teste ≥ 539 kare |
| A4 | XAI karelerinde görünür taşıt | ⚠ "unknown" | Model ve görsel kontrol: büyük olasılıkla yok |
| A5 | Taban optimizer'ı, epoch, best epoch, sürüm | ⚠ "not verified" | AdamW/0,001667; 50 epoch; best 39; 8.4.175 |
| A6 | D, O formülleri ve parametreler | ✖ v0'daki ayrıntılar da çıkarılmış | v0 metni + kod |
| A7 | XAI'nin ilk değerlendirmesinde NMS uyarısı | ✖ yazılmamış | İlk test değeri (0,691685) tekrar testle aynı |
| A8 | Video kaynağı ve izin | ✔ "not provided in the experimental record … does not assert …" | — |

**Gözlem:** v2 belirsizlikleri **çözmek yerine çoğunlukla "doğrulanmadı" diye işaretlemiş.** Bu bilimsel dürüstlük açısından savunulabilir. Ancak bilgilerin yazarın kendi kayıtlarında bulunduğu göz önüne alındığında, gereksiz bir zayıflık oluşturuyor. Bazı durumlarda (bölme, D/O ayrıntıları) daha önce doğru verilen bilginin geri çekilmesine yol açmış.

---

## 4. v2'de ortaya çıkan yeni sorunlar

| # | Yeni sorun | Tür | Yer |
|---|---|---|---|
| Y1 | Adebayo et al. (2018) kaydında "Muelly, **J.**" (v1'de doğru "M." idi) | Kesin hata (küçük) | Kaynakça |
| Y2 | "Only confidence-eligible person detections contributed this score" ve özetteki "For matched person detections" — kayıtla çelişiyor (25 taşıt izi skorlanmış) | Olgusal hata | Ranking; özet |
| Y3 | "effective nominal batch=2 with nbs=64" — etkin batch 64 (accumulate 32) | Teknik hata | Training protocol |
| Y4 | **DISCUSSION** ana başlığının altında hiçbir metin yok; hemen "SONUÇ / CONCLUSION" alt başlığı geliyor (Heading 2). SONUÇ zorunlu bölümü ana başlık düzeyinde değil. | Yapı hatası | PDF s. 7 |
| Y5 | Yöntem ayrıntılarının (q formülü, maske 114, D/O tanımı, aday akışı) çıkarılması | Tekrar üretilebilirlikte gerileme | Ranking |
| Y6 | Bölmenin zaman bloklu olduğu bilgisinin geri çekilmesi | Gereksiz zayıflatma | Video, Data Splits |
| Y7 | EN özet 289 kelime (sınır 300); v1'de 272 | Sınıra yakın, ihlal değil | Özet |
| Y8 | Rastgele koldaki test ve doğrulama yakın kopyaları — v1'de de vardı, ancak bu turda kayıtlarla **ilk kez kanıtlandı** | Bilimsel sorun (açıklanmamış) | 02 §4 |
| Y9 | Rastgele kol etiketlerinin test etiketleriyle aynı kaynaktan gelmesi — bu turda kayıtlarla ilk kez tespit edildi | Karıştırıcı (açıklanmamış) | 02 §3 |

---

## 5. Genel karşılaştırma hükmü

- **Sunum ve iddia düzeyi belirgin biçimde gelişti.** Başlık, anahtar kelimeler, alt başlıklar, iki dosya arası tutarlılık, yazı tipi, özet puntosu, video süresi ve kaynak bağlantıları düzeltildi. Aşırı iddia neredeyse tamamen kaldırıldı. v1'in kesin hatalarından **11'inin 9'u giderildi**.
- **Bilimsel içerik v1'e göre değişmedi.** Yeni deney, yeniden değerlendirme veya ek analiz yok. Önceki turun yalnızca çıkarım gerektiren analizleri (tabanın aynı protokolle değerlendirilmesi, bootstrap, zaman uzaklığı) yapılmamış.
- **Belirsizlik yönetimi "beyan" yoluyla yapılmış.** Kayıtlarla çözülebilecek dört belirsizlik (bölme, optimizer, XAI-taşıt, havuz-test uzaklığı) çözülmek yerine "doğrulanmadı" olarak bırakılmış. Bu tercih, rastgele koldaki **gerçek** sızıntının fark edilmesini de engellemiş.
- **v0'a göre** çalışma, kontrol kolu ve NMS düzeltmesiyle bilimsel olarak gerçekten ilerlemiş. Ret düzeyinden çıkmasının nedeni budur.
