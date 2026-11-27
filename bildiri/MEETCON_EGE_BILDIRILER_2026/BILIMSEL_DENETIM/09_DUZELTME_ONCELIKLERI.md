# 09 — Düzeltme Öncelikleri

**Kapsam:** 01–08 numaralı raporlardaki bulguların uygulanabilir iş listesi.
**İlke:** Yalnızca mevcut bildiriyi bilimsel olarak güvenilir hâle getiren işler. Yeni eğitim gerektiren deneyler en sona, "gönderim sonrası" bölümüne konmuştur.
**Takvim (resmî sayfa, 05.11.2026 erişimi):** Son özet gönderimi **05 Kasım 2026** (bugün). Son tam metin gönderimi **12 Kasım 2026, 17:00** (uzatılmayacak). Tam metin zorunlu değildir. Tam metinlerde benzerlik oranı ≤ %30 olmalıdır.

> Aşağıdaki metin önerilerinde köşeli parantez içindeki **[ … ]** alanlar yazarların kendi kayıtlarından doldurması gereken bilgilerdir. Bu denetimde hiçbir değer tahmin edilmemiş veya üretilmemiştir.

---

## P0 — BUGÜN (özet son tarihi: 05.11.2026)

| # | İş | Dosya | Süre | Gerekçe |
|---|---|---|---|---|
| P0-1 | **Tek başlık belirleyin ve "aktif öğrenme" ifadesini çıkarın.**<br>Öneri (EN): *Camera-Motion-Compensated Temporal XAI Frame Selection for Person and Vehicle Detection in Drone Videos: A Single-Video Pilot Study*<br>Öneri (TR): *Drone Videolarında İnsan ve Taşıt Tespiti için Kamera Hareketi Telafili Zamansal XAI Tabanlı Kare Seçimi: Tek Videolu Pilot Çalışma* | ÖB (TR + EN başlık; form tablosu dahil), TM | 10 dk | 5/5 hakem; kesin hata K1–K2 |
| P0-2 | **Anahtar kelimeleri tek, eşleşik listeye indirin.** Öneri: drone; YOLO11n; nesne tespiti / object detection; açıklanabilir yapay zekâ / explainable AI; örtme duyarlılığı / occlusion sensitivity; kare seçimi / frame selection | ÖB, TM | 5 dk | K3 |
| P0-3 | **TR özetteki "çakışmayan" ifadesini düzeltin** → "…ilk eğitim, doğrulama ve test kümelerindeki görüntülerin birebir kopyaları (SHA-256) dışlanarak…" | ÖB, TM | 2 dk | K4; gövdeyle uyum |
| P0-4 | **Özette nedensellik cümlesini netleştirin.** "cannot be attributed **solely**" → "…cannot be attributed to the selection strategy, because candidate pools and class distributions differed." TR: "…seçim yöntemine atfedilemez." | ÖB, TM | 2 dk | 08 #12 |
| P0-5 | **Özet gövdesini 12 pt yapın** (resmî örnek dosyadaki satır aralığını uygulayın) | ÖB | 2 dk | K11 |
| P0-6 | Yazar unvanı ve program adını iki dosyada eşitleyin | ÖB, TM | 5 dk | 08 #6–7 |
| P0-7 | **Özet zaten gönderildiyse:** düzeltilmiş özeti, değişiklikleri belirten kısa bir notla, konu satırına "MEETCON-EGE" yazarak **meetconege@gmail.com** adresine gönderin | — | 10 dk | Kitapta yanlış başlık yer almasın |

---

## P1 — TAM METİN GÖNDERİMİNDEN ÖNCE ZORUNLU (son tarih: 12.11.2026, 17:00)

### P1-A · Bilimsel güvenilirlik (açıklama; yeni eğitim yok)

| # | İş | Nereye | Nasıl doğrulanır |
|---|---|---|---|
| A1 | **Veri bölme yöntemi:** 100/50/100 kümelerinin videodan nasıl ayrıldığı (rastgele kare mi, zaman bloğu mu) ve kare indeks aralıkları | Yöntem → Veri | Bölme betiği ve kare listeleri |
| A2 | **1.142 görüntülük koleksiyonun kaynağı:** aynı video mu; kim, hangi kurallarla etiketledi; başlangıç ve test kümeleri bu koleksiyondan mı geliyor | Yöntem → Veri | Kayıtlar |
| A3 | **900 karelik XAI havuzu ile doğrulama ve test kümeleri arasındaki ilişki:** test karelerine yakın kareler dışlandı mı? Dışlanmadıysa açıkça yazın: *"Temporal proximity between the XAI pool and the test frames was not controlled."* | Yöntem + Sınırlılıklar | Çıkarma betiği |
| A4 | **XAI karelerindeki taşıtlar:** Etiketleme kuralı yalnızca insan mıydı? 100 karede görünür taşıt var mı? 100 kareye bakıp sayın (eğitim gerekmez) ve sonucu yazın:<br>– Görünür taşıt varsa ve etiketlenmediyse: *"[n] vehicles visible in [m] XAI frames were left unlabeled and therefore acted as background during training."* Ayrıca taşıt sonucunu bu bağlamda yeniden yorumlayın.<br>– Hiç yoksa: *"None of the 100 XAI frames contained visible vehicles."* | Yöntem + Bulgular | Görsel kontrol |
| A5 | **Taban model optimizer'ı:** Taban modelin `args.yaml` dosyasını açın. `optimizer: auto` ise Ultralytics nc = 2 ve 10.000'den az iterasyon için **AdamW, lr0 = 0,001667** seçer (kaynak kod doğrulandı). Bu durumda "*baseline used its recorded trainer-default optimizer configuration, so its comparison … also changes optimization*" cümlesi yanlıştır; şöyle düzeltin: *"All three models used Ultralytics optimizer=auto, which selected AdamW with lr0 = 0.001667; the baseline differs in training-set size and therefore in the number of optimizer steps."* | Model of the Research | `args.yaml`, eğitim logu (`optimizer:` satırı) |
| A6 | **Eğitim ayrıntıları:** Ultralytics paket sürümü; gerçekleşen epoch sayısı ve best.pt epoch'u (her koşul için); `nbs`/accumulate; augmentation (mosaic, close_mosaic); kullanılan önceden eğitilmiş ağırlık dosyası (ör. yolo11n.pt) | Model of the Research (küçük tablo) | `results.csv`, `args.yaml` |
| A7 | **Seçim skoru formülleri:** D ve O'nun tam tanımı (normalizasyon, "merkez bölge" tanımı); hedef dedektör skoru (sınıf güveni mi, objectness mi?); maskeleme dolgu değeri; genişleme katsayısı; rank'in hangi küme üzerinde yapıldığı; bir karede birden çok insan varsa kare skorunun nasıl hesaplandığı; "komşu kare" aralığı; 900 karenin çıkarılma adımı; ORB (nfeatures) ve RANSAC (eşik) parametreleri | Analysis of the research problem (formül + parametre tablosu) | Kod |
| A8 | **XAI'nin ilk değerlendirmesi:** İlk değerlendirmede NMS uyarısı oluştu mu, sonucu neydi? Bir cümleyle belirtin | Model of the Research | Log |
| A9 | **Video kaynağı ve izin:** Kim çekti, hangi koşulla, paylaşılabilir mi; yayımlanan görsellerde yüz veya plaka tanınabilir mi | Etik paragrafı | Yazar beyanı |

### P1-B · Bilimsel güvenilirlik (yalnızca çıkarım gerektiren kısa analizler)

| # | İş | Önem | Not |
|---|---|---|---|
| B1 | **Taban ağırlığını Tablo 4 protokolüyle (imgsz 1280, batch 2, conf 0,001, IoU 0,7, max_det 300, 10 s NMS süre sınırı) yeniden değerlendirin.** Tablo 2–3'ü bu değerlerle güncelleyin; taban için sınıf bazlı P/R da verin. | **Yüksek** | Tek komut. **Yapılamazsa:** Tablo 2'ye "Baseline evaluated in an earlier run without the extended NMS time limit; not directly comparable" dipnotu ekleyin ve taban karşılaştırmalarının (+2,38 / +4,89) dilini zayıflatın |
| B2 | Görüntü düzeyinde **eşleştirilmiş bootstrap** ile mAP50–95 farkı için %95 güven aralığı | Orta | **Yapılamazsa:** Sonuç bölümündeki "the randomly augmented model reached the highest observed score" türü sıralama cümlelerini "observed in a single run; not statistically tested" ile sınırlayın |
| B3 | Eklenen her karenin en yakın test karesine zaman uzaklığı (saniye; kare indekslerinden) — iki ekleme kümesi için özet istatistik (min/medyan) | Orta | Kare indeksleri yoksa A3'teki "kontrol edilmedi" beyanı yeterlidir |

### P1-C · Yapı, biçim ve kongre koşulları (kesin hatalar)

| # | İş | Kural / kanıt |
|---|---|---|
| C1 | **Alt başlıkları içeriğe göre yeniden adlandırın.** Önerilen eşleme:<br>"Ethical System and Ethical Behavior" → **Research Integrity, Privacy and Interpretation Limits**<br>"The Concept of Intelligence and Artificial Intelligence" → **Detector and Perturbation-Based Sensitivity Maps**<br>"Data collection and examination of ethical principles" → **Video, Data Splits and Duplicate Control**<br>"Analysis of the research problem" → **Camera-Motion-Compensated Temporal Ranking**<br>"Model of the Research" → **Training and Evaluation Protocol**<br>"CONCEPTUAL FRAMEWORK" → **BACKGROUND** | Mevcut başlıklar resmî örnek tam metindeki yapay zekâ etiği makalesinden birebir alınmış (K5) |
| C2 | **Başlık stillerini (Heading 1/2) Times New Roman yapın** | Kural: TNR 12; PDF çıktısında başlıklar Calibri Bold (K6) |
| C3 | **Zorunlu bölümleri koruyun:** ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA ayrı başlıklar olarak kalsın; ana başlıklar BÜYÜK harf ve kalın olsun. Çift başlıkları ("INTRODUCTION" + "GİRİŞ") tek satırda birleştirin (ör. "GİRİŞ / INTRODUCTION") veya tek dil seçin. "ARAŞTIRMA VE BULGULAR"ın İngilizce karşılığı eksik | Resmî tam metin kuralları |
| C4 | **Kısa bir TARTIŞMA paragrafı ekleyin** ve SONUÇ'u 2–3 somut, sınırlı gözlemle bitirin. Örnek (yalnızca mevcut verilerle):<br>(i) Bu tek video ve tek koşuda, taşıt etiketi içermeyen insan odaklı ekleme taşıt mAP50–95'ini tabanın altına düşürdü (63,91 / 67,16); karma ekleme düşürmedi (68,63).<br>(ii) İnsan sınıfında iki ekleme benzer sonuç verdi (74,43 / 74,73); XAI eklemesi daha fazla insan kutusu içermesine (529 / 374) rağmen fark gözlenmedi.<br>(iii) Genel fark (2,51 yp) büyük ölçüde taşıt sınıfından kaynaklandı.<br>Her gözlem "nedensel değildir, tek koşudur" çekincesiyle verilmelidir. | Hakem 5; kurul §4 |
| C5 | **Şekil 1:** Panel etiketlerini İngilizce yapın ("HIGH / LOW · previous / current / difference"); alt yazıyı şeklin hemen altında tutun (şu an sonraki sayfaya kayıyor); alt yazıda TV = 0,296 ve 0,135 değerlerinin tek örnek olduğunu, 0,279 ve 0,153'ün medyan olduğunu belirtin; renk ölçeği ekleyin | K10 |
| C6 | Video süresi, kare sayısı ve fps değerlerini uyumlu hâle getirin (10.416 / 29,97 = 347,5 s ≈ 5 dk 47,5 s) | K8 |
| C7 | Yazım birliği: "mAP50–95" ile "mAP50-95"; oran (0,6932) ile yüzde gösterimi; Tablo 1'deki "—" ile "0" kullanımı | Hakem 1–5 küçük düzeltmeler |

### P1-D · Kaynakça (bkz. 01 §7)

| # | İş |
|---|---|
| D1 | Zhu et al.: DOI `10.1007/978-3-030-11021-5_29` ekleyin; *Computer Vision – ECCV 2018 Workshops* (LNCS), Springer, s. 496–518; yıl 2019 (metin içi atıfla birlikte) |
| D2 | Petsiuk et al. (2018): Bağlantıyı `http://bmvc2018.org/contents/papers/1064.pdf` veya arXiv:1806.07421 yapın |
| D3 | Petsiuk et al. (2021): DOI ekleyin; sayfa aralığını seçilen sürümle tutarlı yapın |
| D4 | Yamani et al. (2024): s. 1849–1858 ekleyin |
| D5 | Jocher & Qiu (2024): "(Version 11.0.0)" ekleyin |
| D6 | **2–4 yakın kaynak ekleyin** ve her birine birer cümleyle bildiriden farkını yazın: zamansal tutarlılık temelli video aktif öğrenme (Hakem 3'ün bulduğu aday: Bengar et al., ICCVW 2019, arXiv:1908.11757), nesne tespiti için aktif öğrenme, Grad-CAM. **Her yeni kaynağı eklemeden önce `citecheck:verify` ile doğrulayın ve atıf cümlesinin kaynağın gerçekten söylediğiyle uyumlu olduğunu kontrol edin.** |

### P1-E · Sınırlılıklar paragrafına eklenecekler

Mevcut sınırlılık paragrafı iyi durumda. P1-A/B sonuçlarına göre şunları ekleyin:
- Bölme yöntemi ve zamansal yakınlık kontrolünün durumu (A1, A3, B3).
- XAI karelerindeki taşıt etiketleme durumu (A4).
- Taban modelin değerlendirme protokolü (B1 yapılmadıysa).
- Etiketleme süreci: XAI kareleri yazarlar tarafından etiketlendi; rastgele kareler [kaynak/süreç] (Hakem 5).
- Güven ≥0,80 kapısı, modelin zaten emin olduğu insan tespitlerini seçer; bu, belirsizlik örneklemesinden farklı bir seçim ilkesidir.

---

## P2 — GÖNDERİM SONRASI (kongre bildirisi için zorunlu değil)

| # | Geliştirme | Ne kazandırır |
|---|---|---|
| 1 | Her koşul için 3–5 seed; ortalama ± standart sapma | Farkın eğitim gürültüsünden ayrılması |
| 2 | Aynı 900 karelik havuzdan sabit seed ile rastgele 100 kare (kontrol kolu) | Seçim kuralının izole edilmesi — çalışmanın asıl sorusu |
| 3 | Sınıf-eşleşmiş rastgele ekleme (861 adaydan yalnızca insan içeren görüntüler) | Sınıf bileşimi etkisinin ayrıştırılması |
| 4 | A4'te görünür taşıt çıkarsa: XAI karelerine taşıt etiketi ekleyip yeniden eğitim | Etiket gürültüsü açıklamasının sınanması |
| 5 | Homografili ve homografisiz ablasyon; 4×4 / 8×8 / 16×16 ızgara; D-RISE karşılaştırması | Yöntem bileşenlerinin katkısı |
| 6 | Saliency sanity check (ağırlık rastgeleleştirme) | Haritaların modele duyarlı olduğunun gösterilmesi |
| 7 | Sürüklenme skoru ile taban modelin hatası (FN/FP) arasındaki ilişki | Seçimin "zor" kareleri bulup bulmadığı |
| 8 | Zaman bloklu bölme ve pHash/SSIM yakın kopya dışlaması | Sızıntı riskinin giderilmesi |
| 9 | İkinci bir video veya uçuşta dış doğrulama | Genellenebilirlik |
| 10 | Kod ve seçim CSV'sinin paylaşılması (izin uygunsa) | Tekrar üretilebilirlik |

---

## Hızlı kontrol listesi (gönderimden hemen önce)

- [ ] ÖB ve TM'de başlık birebir aynı; "active learning / aktif öğrenme" yok
- [ ] Anahtar kelimeler iki dosyada ve iki dilde aynı
- [ ] TR özette "çakışmayan" düzeltildi; "solely" kaldırıldı
- [ ] Özet 200–300 kelime (şu an TR 235 / EN 272 — değişiklik sonrası yeniden sayın)
- [ ] Özet ve tam metin 12 pt TNR; başlıklar TNR, BÜYÜK harf ve kalın; satır aralığı 1,00; paragraf girintisi yok
- [ ] ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA başlıkları mevcut
- [ ] Şablondan kalan alt başlıklar değiştirildi
- [ ] Bölme yöntemi, koleksiyon kaynağı, XAI havuzu ile test ilişkisi yazıldı
- [ ] XAI karelerindeki taşıt durumu yazıldı
- [ ] Taban optimizer ifadesi `args.yaml` ile kontrol edildi ve düzeltildi
- [ ] Taban modeli aynı protokolle yeniden değerlendirildi **veya** dipnotla işaretlendi
- [ ] D, O ve parametreler eklendi; Ultralytics sürümü ve epoch bilgisi eklendi
- [ ] Şekil 1 etiketleri İngilizce; alt yazı şeklin altında
- [ ] Video süresi düzeltildi
- [ ] Kaynakça düzeltmeleri (D1–D5) yapıldı; yeni kaynaklar citecheck ile doğrulandı
- [ ] Tam metin en az 4 sayfa (şu an 7)
- [ ] Benzerlik raporu alındı (≤ %30 koşulu; bu denetimde yüzde **üretilmemiştir**)
- [ ] E-posta konu satırı: "MEETCON-EGE"; adres: meetconege@gmail.com
