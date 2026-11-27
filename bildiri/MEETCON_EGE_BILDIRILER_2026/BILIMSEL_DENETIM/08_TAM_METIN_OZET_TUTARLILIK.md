# 08 — Tam Metin ve Özet Bildiri Tutarlılık Raporu

**Karşılaştırılan dosyalar**
- **TM:** `MEETCON_EGE_5_TAM_METIN_2026.docx` (İngilizce gövde; ABSTRACT + ÖZET; 7 sayfa PDF düzeninde, ≈3.100 kelime)
- **ÖB:** `MEETCON_EGE_5_OZET_BILDIRI_2026.docx` (MEETCON özet başvuru formu; ÖZET + ABSTRACT)

**Yöntem:** Her iki dosyanın metni programla çıkarıldı. Özet paragrafları kelime kelime karşılaştırıldı (`difflib`). Özetlerdeki bütün sayılar düzenli ifadeyle ayıklanıp gövde metinle ve TR↔EN arasında eşleştirildi. Tablolardaki türetilmiş değerler elle yeniden hesaplandı. Orijinal dosyalar değiştirilmedi.

---

## 1. Kısa sonuç

| Alan | Durum |
|---|---|
| Özet metinleri (TM içindeki ↔ ÖB içindeki) | **Birebir aynı** (ABSTRACT ve ÖZET; 0 kelime farkı) |
| Sayısal sonuçlar (özet ↔ gövde) | **Tutarlı.** Özetteki 47 sayısal değerin tamamı gövdede birebir yer alıyor |
| TR ↔ EN özet sayıları | **Tutarlı** (TR'de olup EN'de olmayan veya tersi sayı yok) |
| Başlık | **TUTARSIZ** — iki dosyada farklı İngilizce başlık; TM'de Türkçe başlık yok |
| Anahtar kelimeler | **TUTARSIZ** — 4 farklı liste |
| Yazar bilgileri | Küçük tutarsızlıklar (unvan, bölüm adı) |
| Özet kelime sayısı | TR 235, EN 272 → resmî 200–300 aralığında ✔ |
| Özetin desteklenmeyen iddiası | Başlıktaki "Active Learning" ve TR özetteki "çakışmayan" ifadesi, gövdenin desteklediğinden daha güçlü |

---

## 2. Fark tablosu

| # | Alan | Tam metin (TM) | Özet dosyası (ÖB) | Tür | Önem | Öneri |
|---|---|---|---|---|---|---|
| 1 | İngilizce başlık | "CAMERA-MOTION-COMPENSATED **TEMPORAL XAI FRAME SELECTION** FOR PERSON AND VEHICLE DETECTION IN DRONE VIDEOS" | "CAMERA-MOTION-COMPENSATED **EXPLAINABLE AI-ASSISTED TEMPORAL ACTIVE LEARNING** FOR PERSON AND VEHICLE DETECTION IN DRONE VIDEOS" | Kesin tutarsızlık | **Yüksek** — programda ve bildiri kitabında hangi başlığın kullanılacağı belirsizleşir | İki dosyada **tek başlık** kullanın. Gövdenin desteklediği başlık TM'dekidir ("frame selection"). Özet zaten gönderildiyse başlık değişikliği için kongre sekreteryasına (meetconege@gmail.com) bilgi verin |
| 2 | Türkçe başlık | **Yok** | "…KAMERA HAREKETİ TELAFİLİ AÇIKLANABİLİR YAPAY ZEKÂ DESTEKLİ ZAMANSAL **AKTİF ÖĞRENME**" | Eksik + tutarsız | Orta | TM'ye Türkçe başlık eklemek zorunlu görünmüyor (resmî sayfa yalnızca İngilizce özeti zorunlu tutuyor). Ancak ÖB'deki Türkçe başlık, 1. maddedeki karar doğrultusunda "…Zamansal XAI Destekli Kare Seçimi" biçiminde uyumlu hâle getirilmeli |
| 3 | "Aktif öğrenme" iddiası | Gövde aktif öğrenmeyi yalnızca arka plan olarak anıyor; uygulanan işlem **tek turlu**, model–etiketleme–yeniden seçim döngüsü yok. TM başlığında bu terim yok | Başlıkta "Active Learning" / "Aktif Öğrenme" | Özetin/başlığın gövdeden güçlü iddiası | Yüksek | Başlıktan "aktif öğrenme"yi çıkarın veya "tek turlu, aktif öğrenmeden esinlenen seçim" olarak sınırlayın |
| 4 | EN anahtar kelimeler | drone, YOLO11n, person detection, vehicle detection, active learning, occlusion sensitivity, XAI, ORB, RANSAC (9) | Drone, YOLO11n, object detection, active learning, explainable artificial intelligence, ORB, RANSAC (7) | Tutarsızlık | Düşük–orta | Tek liste belirleyin; 3–6 terim yeterlidir |
| 5 | TR anahtar kelimeler | drone, YOLO11n, insan tespiti, taşıt tespiti, aktif öğrenme, XAI, ORB, RANSAC (8; EN'deki "occlusion sensitivity" karşılığı yok) | Drone, YOLO11n, nesne tespiti, aktif öğrenme, açıklanabilir yapay zekâ, ORB, RANSAC (7) | TM içinde TR↔EN uyumsuzluğu + dosyalar arası tutarsızlık | Düşük | TR ve EN listeleri birebir karşılık gelsin |
| 6 | Yazar unvanı | "Muhammed Canhakan Bodur" (unvansız) | "Öğr. Gör. Muhammed Canhakan Bodur" | Tutarsızlık | Düşük | Unvan kullanımını iki dosyada eşitleyin. Resmî şablon unvanlı yazımı örnekliyor ("Dr.", "Prof. Dr.") |
| 7 | Kurum/bölüm | "…Artificial Intelligence Operations **Program**" | "Yapay Zekâ Operatörlüğü" / "Artificial Intelligence Operations" | Küçük fark | Düşük | Programın resmî adını tek biçimde yazın |
| 8 | ORCID | Yalnızca 1. yazar | Yalnızca 1. yazar; 2. yazar "—" | Tutarlı ama eksik | Düşük | Şablonda her yazar için ORCID alanı var. Resmî sayfa ORCID'i zorunlu ilan etmiyor; varsa ekleyin |
| 9 | Telefon biçimi | "+90 551 944 48 41" | "05519444841" | Biçim farkı | Çok düşük | İsteğe bağlı |
| 10 | Rastgele kümenin dışlanma ölçütü | Gövde: yalnızca **birebir dosya (SHA-256)** çakışması dışlandı; yakın kopyalar dışlanamaz | EN özet: "excluding **exact duplicates**" ✔ — TR özet: "…kümeleriyle **çakışmayan** 100 görüntü" | TR özet EN'den ve gövdeden **güçlü** | Orta | TR: "…kümelerindeki görüntülerin birebir kopyaları (SHA-256) dışlanarak…" |
| 11 | Taban model değerlendirme protokolü | Gövde: taban sonucu **önceki** sabit test değerlendirmesinden; NMS tekrar değerlendirmesinde yeniden çalıştırılmadı | Özet: "Both models were reevaluated…" cümlesinden hemen sonra taban mAP50–95 = %66,79 veriliyor | Eksik bağlam (çelişki değil) | Orta | Özete "(taban model önceki değerlendirmeden)" ibaresini ekleyin |
| 12 | Nedensellik dili | Gövde: "do not identify a causal selection-strategy effect", "No … causal advantage … is claimed" | Özet: "cannot be attributed **solely** to selection strategy" | Özet gövdeden **yumuşak**; "solely" kısmi atfı ima ediyor | Orta | "…fark seçim stratejisine atfedilemez; tasarım bunu ayırt etmeye izin vermez" |
| 13 | Tek seed / tek video / istatistik testi yok | Gövde açıkça belirtiyor | Özette yok | Eksik sınırlılık | Düşük–orta | Özete yarım cümle: "tek video, tek seed, istatistiksel test yok" |
| 14 | Video süresi ↔ kare sayısı | "≈5 min 46 s", "≈29.97 frames/s", "10,416 frames" → 10.416 / 29,97 = **347,5 s ≈ 5 dk 47,5 s** (5 dk 46 s × 29,97 ≈ 10.370 kare) | "Yaklaşık 5 dakika 46 saniye" | Hem TM hem ÖB'de küçük iç tutarsızlık | Düşük | Süreyi "≈5 dk 47 s" yapın veya kare sayısı/fps'i kaynaktan kontrol edin |
| 15 | Özet yazı biçimi | 12 pt, 1,0 satır aralığı | Özet gövdesi **10,5 pt**, 1,35 satır aralığı (resmî özet örneği: 12 pt, 1,5) | Biçim | Düşük | Resmî örnek dosyadaki biçimi uygulayın (bkz. Hakem 4 raporu) |

---

## 3. Sayısal değerlerin çapraz kontrolü (özet ↔ tablolar ↔ hesap)

| Büyüklük | Özet (TR/EN) | Gövde / Tablo | Bağımsız hesap | Sonuç |
|---|---|---|---|---|
| Eğitim / doğrulama / test görüntüsü | 100 / 50 / 100 | 100 / 50 / 100 | — | ✔ |
| Aday kare havuzu (XAI) | 900 | 900 | — | ✔ |
| XAI ile seçilen kare | 100 | 100 (Tablo 1) | — | ✔ |
| Rastgele seçilen görüntü | 100 (seed 42) | 100; 1.142 → 861 uygun aday | — | ✔ |
| XAI eklemesi etiketleri | 529 insan / 0 taşıt | 529 / 0 | — | ✔ |
| Rastgele ekleme etiketleri | 374 insan / 38 taşıt | 374 / 38 | — | ✔ |
| Test kümesi | 100 görüntü / 450 nesne | 103 insan + 347 taşıt | 103 + 347 = 450 | ✔ |
| Test görüntü dağılımı | — | insan 35 görüntüde, taşıt 70 görüntüde | 35 + 70 = 105 > 100 → en az 5 görüntüde iki sınıf birlikte; metin "Some images contain both" diyor | ✔ |
| XAI P / R / mAP50 / mAP50–95 | 94,04 / 90,57 / 95,06 / 69,17 | Tablo 2 aynı | Sınıf P ort. (91,1+97,0)/2 = 94,05; R ort. (98,1+83,1)/2 = 90,60; mAP50–95 ort. (74,43+63,91)/2 = 69,17 | ✔ (P/R sınıf değerleri 1 ondalıkla verildiğinden ±0,05 yuvarlama farkı normal) |
| Rastgele P / R / mAP50 / mAP50–95 | 93,40 / 95,24 / 96,55 / 71,68 | Tablo 2 aynı | P (97,0+89,8)/2 = 93,40; R (94,5+96,0)/2 = 95,25; mAP50–95 (74,73+68,63)/2 = 71,68 | ✔ |
| Taban mAP50–95 | 66,79 | Tablo 2: 66,79; Tablo 3: 66,43 / 67,16 | (66,43+67,16)/2 = 66,795 | ✔ (yuvarlama) |
| Fark (Rastgele − XAI, mAP50–95) | 2,51 yp | 2,51 | 71,68 − 69,17 = 2,51 | ✔ |
| XAI − taban / Rastgele − taban | — | 2,38 / 4,89 | 69,17 − 66,79 = 2,38; 71,68 − 66,79 = 4,89 | ✔ |
| Sınıf mAP50–95 (insan / taşıt) | 74,43–74,73 / 63,91–68,63 | Tablo 3 aynı | — | ✔ |
| İlk rastgele değerlendirme (NMS uyarılı) | — | ≈0,6932 | Nihai tabloya karıştırılmamış | ✔ (şeffaf raporlama) |
| imgsz / batch / epoch / patience / seed | 1280 / 2 / ≤50 / — / 42 | 1280 / 2 / 50 / 20 / 42 | — | ✔ (patience özette yok, sorun değil) |
| Optimizer | "AdamW" | 200'lük modeller AdamW, lr0 = 0,001667; taban "trainer-default" | Ultralytics `optimizer=auto`, nc = 2 ve 10.000'den az iterasyonda **AdamW, lr0 = 0,002·5/(4+2) = 0,001667** seçer (kaynak kod: `ultralytics/engine/trainer.py`) | ⚠ Gövdedeki "taban modelin optimizer'ı farklıydı" ifadesi **doğrulanamıyor**. Varsayılan ayar kullanıldıysa taban model de büyük olasılıkla AdamW / 0,001667 ile eğitildi. Taban modelin `args.yaml` dosyasıyla kontrol edilmeli |

**Sonuç:** Özet ile gövde arasında **sayısal çelişki yoktur**. Raporlanan genel metrikler, sınıf değerleriyle matematiksel olarak tutarlıdır. Bu tutarlılık sayıların **kendi içinde** uyumlu olduğunu gösterir; deney loglarına erişilmediğinden değerlerin gerçek çıktılarla eşleştiği **doğrulanamamıştır**.

---

## 4. Türkçe ↔ İngilizce özet anlam karşılaştırması

| Cümle/kavram | EN | TR | Uyum |
|---|---|---|---|
| Amaç | "reports YOLO11n results for XAI-assisted temporal selection and reproducible random selection implemented in Python" | "…XAI destekli zamansal seçim ile kod aracılığıyla yapılan tekrarlanabilir rastgele seçimin YOLO11n sonuçları araştırılmıştır" | ✔ |
| Harita | "occlusion-sensitivity maps … 8-by-8 grid" | "8×8 bölgesel maskeleme duyarlılığı haritaları" | ✔ (terim farkı küçük; TR'de "örtme (occlusion) duyarlılığı" daha doğrudan karşılık olur) |
| Seçim ölçütü | "selected according to temporal changes and manually annotated" | "zamansal değişimlere göre 100 kare seçilerek elle etiketlenmiştir" | ✔ |
| Rastgele havuz | "excluding exact duplicates" | "çakışmayan" | ✖ TR daha güçlü (bkz. Fark #10) |
| Tekrar değerlendirme | "reevaluated … without NMS timeout warnings" | "NMS zaman aşımı görülmeden yeniden değerlendirme" | ✔ |
| Nedensellik | "cannot be attributed solely" | "yalnızca seçim yöntemine bağlanamaz" | ✔ (birbirleriyle uyumlu; ikisi de gövdeden yumuşak, bkz. Fark #12) |
| Ondalık ayracı | nokta | virgül | ✔ (dil kuralına uygun) |

---

## 5. Özetin tam metnin desteklemediği iddia içerip içermediği

1. **"Active Learning" (ÖB başlığı):** Gövde tek turlu bir seçim tanımlıyor; tekrarlı sorgu–etiket–yeniden eğitim döngüsü yok. → **Desteklenmeyen terminoloji iddiası.**
2. **"Explainable AI-assisted":** Gövde, haritaların "nedensel açıklama değil, operasyonel duyarlılık ölçümü" olduğunu açıkça söylüyor. Başlıkta "XAI" kullanımı yaygın bir etiket olarak kabul edilebilir; ancak gövdedeki temkinli tanımla gerilim yaratıyor. → Düşük risk.
3. **"çakışmayan" (TR özet):** Gövde yakın kopyaların dışlanamadığını söylüyor. → **Gövdeden güçlü ifade.**
4. **Başarı iddiası:** Özet XAI'nin üstün olduğunu iddia etmiyor; aksine rastgele seçimin daha yüksek mAP50–95 verdiğini açıkça raporluyor. → **Abartılı başarı iddiası yok** (olumlu).
5. **Özgünlük iddiası:** Özette "ilk", "yeni", "özgün" gibi açık bir özgünlük iddiası yok. → Sorun yok.

---

## 6. Gönderim öncesi yapılması gerekenler (yalnızca tutarlılık)

1. İki dosyada **tek ve aynı başlık** (öneri: TM'deki "frame selection" başlığı ve Türkçe karşılığı).
2. TR özetteki "çakışmayan" ifadesini "birebir kopyaları dışlanarak" olarak düzeltin.
3. Anahtar kelimeleri dört listeden tek bir TR/EN eşleşik listeye indirin.
4. Taban model optimizer ifadesini eğitim loglarıyla kontrol edip TM'de düzeltin (bkz. Bölüm 3 son satır).
5. Video süresi / kare sayısı / fps üçlüsünü uyumlu hâle getirin.
6. Yazar unvanı ve bölüm adını iki dosyada eşitleyin.

> Resmî takvime göre son özet gönderim tarihi **05 Kasım 2026**, son tam metin tarihi **12 Kasım 2026 17:00**'dir (meetcon.org/meetcon-ege, 05.11.2026 erişimi). Özet dosyası zaten gönderildiyse 1. ve 2. maddeler için sekreteryaya yazılı düzeltme bildirilmesi gerekebilir. Özetin gönderilip gönderilmediği bu denetimde bilinmiyor.
