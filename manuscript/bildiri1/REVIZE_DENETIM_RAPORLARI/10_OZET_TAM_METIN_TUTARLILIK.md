# 10 — Özet Bildiri ile Tam Metin Tutarlılığı

**Karşılaştırılan dosyalar:**
- **TM:** `MEETCON_EGE_5_TAM_METIN_REVIZE.docx`. İngilizce gövde, ABSTRACT + ÖZET; PDF düzeninde 8 sayfa.
- **ÖB:** `MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx`. Başvuru formu, Türkçe ve İngilizce başlık, ÖZET + ABSTRACT; 3 sayfa.

**Yöntem:** Metinler programla çıkarıldı. Özet paragrafları dosyalar arasında birebir karşılaştırıldı. Özetlerdeki bütün sayılar düzenli ifadeyle ayıklanıp TR↔EN arasında ve gövdeyle eşleştirildi. Türkçe ve İngilizce özetler cümle cümle okundu. Orijinal dosyalar değiştirilmedi.

---

## 1. Özet tablo

| Kontrol | Sonuç |
|---|---|
| İngilizce başlık (TM ↔ ÖB form tablosu ↔ ÖB metin) | ✔ **Birebir aynı** |
| Türkçe başlık | ÖB'de var ve İngilizceyle anlamca eşleşiyor ✔. TM'de Türkçe başlık yok (resmî kurallar zorunlu tutmuyor; bilgi notu) |
| Yazarlar, unvan, kurum | ✔ Tutarlı ("Lecturer" = "Öğr. Gör."; "Can Hakan" yazımı iki dosyada aynı) |
| ABSTRACT (TM ↔ ÖB) | ✔ **Birebir aynı** (289 kelime) |
| ÖZET (TM ↔ ÖB) | ✔ **Birebir aynı** (252 kelime) |
| Anahtar kelimeler | ✔ İki dosyada ve iki dilde aynı 6 terim |
| TR ↔ EN özet sayıları | ✔ 48 sayının 48'i eşleşiyor; yalnızca TR'de "SHA-256" ibaresi var |
| Özetteki sayıların gövdede karşılığı | ✔ Hepsi gövdede ve tablolarda karşılık buluyor |
| Özette olup gövdede olmayan deney veya bulgu | **Yok** |
| Gövdenin ana bulgusunun özette yer alması | ✖ **Hayır** (bkz. §3, T1) |
| Özet ile gövde arasında olgusal çelişki | ⚠ **1** (eğitim optimizer'ı; bkz. §3, T2) |
| Hem özette hem gövdede bulunan, kayıtla çelişen ifade | ✖ **1** ("yalnızca insan tespitleri"; bkz. §3, T3) |
| Önceki turun tutarsızlıkları (başlık, anahtar kelime, "çakışmayan", "solely", unvan) | ✔ Hepsi giderildi |

---

## 2. Bilimsel içerik eşleşmesi

| Öğe | Özet (TR/EN) | Tam metin | Durum |
|---|---|---|---|
| Araştırma amacı | Seçim stratejisinin sınıf bazlı etkisi; XAI ve rastgele seçimin YOLO11n sonuçları | Giriş: "descriptive: what was observed in the fixed test set after these additions?" | ✔ |
| Video | ≈5 dk 48 s, tek video | 10.416 kare, 29,97 fps, ≈347,5 s | ✔ |
| Bölme | 100 / 50 / 100 | Aynı; ayrıca "strict time-block holdout is not claimed" | ✔ (gövdedeki çekince özette yok, bilgi notu) |
| XAI hattı | 900 aday, ORB + RANSAC, 8×8 maskeleme, zamansal değişim, 100 kare, elle etiket | Aynı; ayrıca güven ≥ 0,80, IoU ≥ 0,35, S = 0,70·rank(D) + 0,30·rank(O), 0,75 s | ✔ |
| Rastgele kol | Mevcut etiketli koleksiyon, seed 42, birebir kopyalar dışlanarak | 1.142 → 861 → 100; CSV kaydı | ✔ |
| Etiket sayıları | 529/0; 374/38 | Tablo 1 | ✔ |
| Eğitim | 1280 px, AdamW, batch 2, ≤ 50 epoch | "Both 200-image models used AdamW"; taban için "trainer-default … not established" | ⚠ T2 |
| Test | 100 görüntü, 450 nesne, NMS uyarısı yok | Tablo 4 | ✔ |
| Genel metrikler | XAI 94,04 / 90,57 / 95,06 / 69,17; rastgele 93,40 / 95,24 / 96,55 / 71,68 | Tablo 2 | ✔ |
| Sınıf mAP50-95 | İnsan 74,43 / 74,73; taşıt 63,91 / 68,63 | Tablo 3 | ✔ |
| Taban | "Önceki testten" 66,79 | Tablo 2; "historical descriptive comparisons" | ✔ |
| Fark | Rastgele +2,51 yp | Bulgular | ✔ |
| Nedensellik | "fark seçim yöntemine atfedilemez" / "cannot be attributed to the selection strategy" | Sonuç: "No … causal advantage of XAI over random sampling … is claimed" | ✔ |
| Sınırlılık | Tek video, tek seed | Sınırlılık paragrafı (çok daha geniş) | ✔ |

---

## 3. Eksik veya çelişkili açıklamalar (somut cümlelerle)

### T1 — Gövdenin "en somut bulgusu" özette yok
- **TM, Sonuç son cümlesi:** *"Thus the most concrete class-level finding in this single run is the decline of vehicle mAP50–95 under the person-only annotated XAI addition (67.16% historical baseline to 63.91%) and its absence in the mixed-class random addition (68.63%)."*
- **Özet:** Taşıt değerleri (63,91 / 68,63) var, ancak **tabanın taşıt değeri (67,16) ve XAI'deki düşüş özette yok**. Özet tabanın yalnızca genel değerini veriyor: "The baseline mAP50-95 from an earlier test was 66.79%".
- **Sonuç:** Okuyucu özetten XAI eklemesinin taşıt performansını tabanın **altına düşürdüğünü** öğrenemiyor; yalnızca rastgeleden düşük olduğunu görüyor.
- **Not:** Hakemlerin beşi de bu cümlenin bir sahne ve sınıf bileşimi etkisi olduğunu ve "en somut bulgu" olarak sunulmasının yanıltıcı olduğunu belirtti. Bu nedenle tutarlılık şu iki yoldan biriyle sağlanabilir: (a) cümle yeniden yazılıp özete taşınır, ör. *"XAI eklemesinde taşıt etiketi bulunmadığından taşıt mAP50-95 başlangıç modelinin (%67,16) altına indi (%63,91)"*; (b) Sonuç'taki vurgu yumuşatılır.

### T2 — Optimizer: özet ve gövde farklı şey söylüyor
- **Özet (EN):** *"Training used 1280-pixel inputs, AdamW, batch size 2, and up to 50 epochs."* (TR: *"Eğitimde 1280 piksel giriş, AdamW optimizasyonu…"*). Cümle bütün eğitimleri kapsıyor gibi okunuyor.
- **Gövde:** *"Both 200-image models used AdamW … The initial baseline run used the trainer-default optimizer setting; … It is therefore not established that the baseline used different optimization."* Sonuç bölümünde ise *"the baseline optimizer configuration … [was] not independently verified to be matched."*
- **Kayıt:** Üç modelin de AdamW, lr 0,001667 kullandığını gösteriyor (02 §2.2). Özetin söylediği doğru; gövde ise gereksiz bir belirsizlik bırakıyor.
- **Düzeltme:** Gövdeye kayıttaki bilgiyi yazın; özet olduğu gibi kalabilir.

### T3 — Her iki yerde aynı, ancak kayıtla çelişen ifade
- **Özet (EN):** *"For matched person detections in neighboring frames, occlusion-sensitivity maps were generated…"*; TR: *"Ardışık karelerde eşleştirilen insan tespitleri için … haritaları oluşturulmuş"*.
- **Gövde:** *"Only confidence-eligible person detections contributed this score."*
- **Kayıt:** 344 haritanın 25'i taşıt izi (`xai_puanlari.csv`). Bunlar skorlanmış ancak düşük sıralanmış, seçilen 100'ün tamamı insan.
- **Düzeltme (öneri):** EN *"For matched high-confidence detections in neighbouring frames … ; all 100 top-ranked frames were person-centred."* TR *"Ardışık karelerde eşleştirilen yüksek güvenli tespitler için … ; en yüksek sıralı 100 karenin tamamı insan merkezliydi."*

### T4 — Terim tutarlılığı (küçük)
- Anahtar kelime: *"örtme duyarlılığı"*. TR özet gövdesi: *"8×8 bölgesel maskeleme duyarlılığı haritaları"*. Aynı kavram için iki farklı Türkçe terim kullanılmış; birini seçin.
- EN özet *"exact duplicates"* diyor, TR özet *"birebir görüntü kopyaları (SHA-256)"* diyor. Anlam aynı; EN'ye "(SHA-256)" eklenebilir. İsteğe bağlı: kayıtta kare numarası eşleşmesi de kullanıldığı için *"exact-hash and exact-frame-number duplicates"* daha doğru olur.
- Gövdede *"mAP50–95"* (en dash), özette *"mAP50-95"* (hyphen) yazılıyor. Biçimsel bir fark; tek yazım seçin.

### T5 — Özette olmayan ama özetin yorumunu değiştiren bilgi
- Rastgele koldaki 3 test ve 2 doğrulama yakın kopyası (02 §4) ne gövdede ne özette açıklanıyor. Gövdeye eklendiğinde, özetteki *"Because the candidate pools and class distributions differed…"* cümlesine *"…and the random pool included near-duplicates of a few test and validation frames"* gibi kısa bir ek tutarlılığı korur. Ekleme EN özette yaklaşık 10–15 kelime getirir; mevcut 289 kelimeyle 300 sınırı aşılabilir, bu nedenle başka bir yerden kısaltma gerekir (bkz. 11).

### T6 — Artışlar ve düşüşler doğru belirtilmiş mi?

| İfade | Değerler | Doğru mu? |
|---|---|---|
| "The random model had a 2.51-percentage-point higher overall mAP50-95" | 71,68 − 69,17 | ✔ |
| Gövde: "2.38 percentage points higher in the XAI-augmented condition and 4.89 points higher in the random-augmented condition" | 69,17 − 66,79; 71,68 − 66,79 | ✔ |
| Gövde: "Random had higher recall and mAP50, whereas XAI had slightly higher precision" | R 95,24 > 90,57; mAP50 96,55 > 95,06; P 94,04 > 93,40 | ✔ |
| Gövde: "The vehicle mAP50–95 was lower in the XAI condition (63.91%) than in the random condition (68.63%) and baseline (67.16%)" | ✔ | ✔ |
| Gövde: "68.63 − 63.91 = 4.72 points, half of which contributes 2.36 points" | ✔ | ✔ |
| Gövde: "the two 200-image models had higher overall mAP50–95 than the 100-image baseline" | 69,17 ve 71,68 > 66,79 | ✔ |
| Özet: insan değerleri "74.43% and 74.73%" | Fark 0,30 yp; özet bir yorum yapmıyor | ✔ (nötr) |

Bütün artış ve düşüş yönleri doğru. Yönü yanlış verilen bir değer yok.

---

## 4. Türkçe ve İngilizce özetler aynı bilimsel sonucu anlatıyor mu?

**Evet.** İki özet cümle cümle eşleşiyor:
- Amaç cümlesi aynı.
- Yöntem sırası aynı (video → bölme → 900 aday → ORB/RANSAC → 8×8 → 100 kare → rastgele kol → 200'lük modeller → etiket sayıları → eğitim ayarları → yeniden değerlendirme).
- Bütün metrikler aynı değerleri taşıyor. Ondalık ayırıcı TR'de virgül, EN'de nokta; doğru.
- Sonuç cümlesi aynı: fark seçim yöntemine atfedilemez; tek video ve tek tohum.

Küçük ifade farkları (anlamı değiştirmiyor):
- TR *"kod aracılığıyla yapılan tekrarlanabilir rastgele seçim"* ↔ EN *"reproducible random selection implemented in Python"*.
- TR *"Önceki testten alınan başlangıç modeli"* ↔ EN *"The baseline … from an earlier test"*.
- TR'de "SHA-256" var, EN'de yok (T4).

---

## 5. Biçim tutarlılığı (iki dosya)

| Öğe | TM | ÖB | Not |
|---|---|---|---|
| Yazı tipi ve punto | TNR 12 (tablolar 9 pt, şekil alt yazısı 10 pt) | TNR 12 | ✔ Kural: TNR 12; tablo ve şekil puntosu serbest |
| Satır aralığı | 1,0 | 1,0 (iki satırda 1,5) | ✔ |
| Paragraf girintisi | Yok | Yok | ✔ |
| Özet uzunluğu | EN 289, TR 252 | Aynı | ✔ 200–300 (EN sınıra yakın) |
| Anahtar kelime sayısı | 6 | 6 | EGE sayfası sayı belirtmiyor; genel MeetCon sayfası 3–5 diyor. Doğrulanmış bir ihlal değil |
| İkinci yazar ORCID | Yok | "—" | ORCID'in zorunlu olduğu resmî sayfada doğrulanmadı; varsa eklenmesi önerilir |
| İkinci yazar uzmanlık alanı | — | "—" | Form alanı boş bırakılmış; doldurulması önerilir |

---

## 6. Sonuç

İki dosya **kendi aralarında tutarlıdır**. Başlık, yazarlar, özetler ve anahtar kelimeler birebir aynı. Önceki turdaki tutarsızlıkların hepsi giderilmiş. Kalan sorunlar dosyalar arası değil, **özet ile gövde ve kayıtlar arasındadır**:
1. Gövdenin vurguladığı taşıt düşüşü özette görünmüyor (T1).
2. Optimizer konusunda özet doğru, gövde gereksiz belirsiz (T2).
3. "Yalnızca insan tespitleri" ifadesi iki yerde de kayıtla çelişiyor (T3).
4. Rastgele kol sızıntısı iki yerde de açıklanmıyor (T5).

Bu düzeltmeler yapılırken özet son tarihinin (05.11.2026) geçmiş olabileceği dikkate alınmalıdır. Özet gönderildiyse, düzeltilmiş özet sekreteryaya (meetconege@gmail.com, konu: "MEETCON-EGE") kısa bir notla iletilebilir.
