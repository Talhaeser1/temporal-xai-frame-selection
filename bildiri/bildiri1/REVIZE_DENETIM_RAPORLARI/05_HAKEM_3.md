# 05 — Hakem 3 — Literatür ve Özgünlük

**Hakem kod adı:** `charlie` · **Karar (simülasyon):** **Majör revizyon**
**Bildiri:** MEETCON_EGE_5_TAM_METIN_REVIZE.docx + MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx · **Tarih:** 05.11.2026

> ⚠️ **Bu bir hakem simülasyonudur, gerçek MEETCON-EGE kararı değildir.** Resmî kongre değerlendirmesi 1–3 gün içinde "kabul veya red" olarak bildirilir.

**Yöntem:** `paper-review` Skill'i. Hakem, ayrı bir `claude -p --model sonnet` süreci olarak çalıştırıldı ve diğer dört hakemin çıktısını görmedi. Şablon: `reviewer.md (standart)`. İzinler: yalnızca `arxiv_search.py` için Bash (`--allowedTools`); `--dangerously-skip-permissions` **kullanılmadı**. Rol, Skill'in kendi `build_prompt` işlevine eklenen rol talimatıyla verildi; Skill betiği tek ortak alan desteklediği için ince bir sarmalayıcı kullanıldı (`_paper_review_ham/` içinde ham çıktı). Hakeme verilen paket: revize tam metin + özet dosyası + doğrulanmış kongre kuralları + biçim ölçümleri + koordinatörün deney kayıtlarından doğruladığı olgular (EK D, bildiride bulunmadıkları açıkça belirtilerek) + önceki tur eleştiri listesi.

**Koordinatör doğrulama notları** (hakem metni değiştirilmedi; bu notlar yalnızca okuyucu içindir):
- Hakem Yamani et al. (2024) atfını 'doğrulayamıyorum' diyor. Koordinatörün `citecheck:claims` kontrolünde kaynağın özeti 'Diverse Uncertainty Aggregation … class imbalance … labeling cost' ifadeleriyle atıf cümlesini **destekliyor** (01 §3).
- Hakemin 'Version 11.0.0 ile 8.4.175 tutarsız' tespiti: YOLO11 model ailesinin sürümü ile Ultralytics Python paket sürümü farklı şeylerdir; bu bir hata değil, en fazla açıklama eksikliğidir.
- Hakemin andığı [2110.08265] çalışmasının ayrıntılarını hakem de 'doğrulayamadım' diye işaretlemiş; koordinatör bu kaynağı doğrulamadı ve önermiyor. Doğrulanmış yakın kaynak adayları için bkz. 01 §4.

---

## Hakem raporu (değiştirilmemiş)

SEED: 7040bab1b4e198feac5c59896f1a5e5c

LENS: Related work and novelty attribution (7040bab1 → 0x70 = 112, 112 mod 6 = 4)
STANCE: Adversarial (0x40 = 64, 64 mod 3 = 1)

### Özet

Bildiri, tek bir drone videosunda (~5 dk 48 sn) YOLO11n ile insan/taşıt tespiti için üç koşulu karşılaştırır:
- 100 görüntülük taban model.
- Tabana, ORB+RANSAC homografi ile hizalanmış 8×8 örtme duyarlılığı haritalarının zamansal değişimine göre seçilmiş 100 kare eklenmiş XAI modeli. Bu 100 karede 529 insan ve 0 taşıt etiketi var.
- Tabana, başka bir etiketli koleksiyondan seed 42 ile seçilmiş 100 görüntü eklenmiş rastgele model.

Aynı 100 görüntülük testte rastgele model genel mAP50-95'te 71,68 ile XAI modelinden (69,17) 2,51 yp önde. Fark taşıt sınıfından geliyor (63,91 ve 68,63). Yazarlar fark için nedensellik iddia etmiyor ve sınırlılıkları açıkça yazıyor. Bu dürüstlük takdire değer. Ancak bu haliyle bildiride şunlar yok:
- Yöntemin literatürdeki konumunu savunan bir argüman.
- Yönteme dair herhangi bir olumlu kanıt.
- Doğru raporlanmış, doğrulanabilir bir deney betimi (EK D ile karşılaştırınca birkaç kritik nokta yanlış veya eksik raporlanıyor).

### Majör sorunlar

**1. Özgünlük iddiası savunulmuyor; yöntem hiçbir standart aktif öğrenme veya zamansal örnekleme yaklaşımıyla konumlandırılıp karşılaştırılmıyor (birincil mercek).**
- **Sorun:** Başlık ve yöntem "XAI tabanlı kare seçimi" olarak sunuluyor. Literatür bölümü yalnızca Settles (2009), Sener & Savarese (2018), Yamani vd. (2024) ve Bengar vd. (2019) cümlelerinden ibaret ve her birini "bizimki farklı" diyerek geçiyor.
- **Yer:** GİRİŞ, 2. paragraf; BACKGROUND (hiçbir nesne tespiti AL alt bölümü yok).
- **Neden önemli:** "Bu ayrım yöntemsel, kanıtlanmış bir üstünlük değil" cümlesi dürüst ama özgünlüğü boşaltıyor. Zamansal örnekleme için akla gelen basit rakipler hiç ele alınmıyor: düzgün aralıklı (uniform stride) seçim, kare farkı veya optik akış büyüklüğü, güven tabanlı belirsizlik örneklemesi, çeşitlilik/core-set seçimi.
  - Adversarial okuma: yüksek "drift" kareler büyük olasılıkla kamera/sahne değişimiyle çakışan karelerdir. Bu durumda yöntem, pahalı bir "sahne çeşitliliği" vekilinden ibarettir. Metin bunu çürütecek hiçbir kontrol sunmuyor.
  - Literatürde nesne tespiti için çeşitlilik tabanlı AL zaten çalışılmış; örneğin 3B tespitte [2205.07708] çeşitlilik tabanlı seçimi araştırıyor. Bu tür bir referans noktası bile yok.
  - Açıklama/bilgi güdümlü AL çizgisi de ele alınmıyor. [2110.08265] örnek seçimini bağlamsal/bilgi tabanlı anlamla ilişkilendirmeye çalışan bir AL çalışması (özetinden anlaşıldığı kadarıyla; ayrıntılarını doğrulayamadım). "Haritaların zamansal değişimi bilgilendiricilik göstergesidir" varsayımının bu yönlerle ilişkisi tartışılmıyor.
- **Ne giderir:**
  - Kısa ama gerçek bir ilgili çalışma bölümü yazın: nesne tespitinde AL (belirsizlik, çeşitlilik, hibrit), video AL, açıklama/saliency güdümlü seçim, drone veri setleri.
  - Katkıyı "tek videoda uygulanmış bir iş akışı" olarak daraltın. Bunun bir araştırma sorusu veya hipotez olarak neden anlamlı olduğunu gerekçelendirin.
  - En azından uniform-stride ve kare-farkı tabanlı iki ucuz temel çizgiyi aynı 900 karelik havuzdan ekleyin.
- Önem: **Kritik**. Gönderim: sınırlı sürümü (ilgili çalışma + katkı daraltma) **öncesi**; temel çizgi deneyleri **sonrası**.

**2. Seçim sinyalinin "bilgilendirici" olduğuna dair hiçbir kanıt, hipotez veya atıf yok.**
- **Sorun:** Haritalar arası zamansal fark neden değerli etiketleme adayı olsun?
- **Yer:** METHODOLOGY, "Camera-Motion-Compensated Temporal Ranking"; TV tanılaması.
- **Neden önemli:** Bengar vd. (2019) zamansal tutarlılığı tespit hatasına bağlıyor. Bu bildiride ise drift skorunun gerçek tespit hatasıyla (FN/FP) ilişkisi hiç ölçülmemiş. TV tanılaması da döngüsel (bildirinin kendisi söylüyor). Elde etiketli doğrulama/test seti olduğu için bu korelasyon ucuz biçimde hesaplanabilirdi.
- **Ne giderir:** D skoru ile kare başına tespit hatası arasında Spearman korelasyonu veya AUROC raporlayın (etiketli karelerde). Adebayo vd. tarzı bir sanity check ile birlikte sunun.
- Önem: **Önemli**. Gönderim: **sonrası** (ancak sınırlılıkta açıkça belirtilmeli).

**3. EK D'de kayıtlarla doğrulanan, sonuçların yorumunu değiştiren olgular bildiride yok veya yanlış raporlanıyor.**
- **Sorun:** Yazar, doğrulanmamış olarak bıraktığı şeylerin birçoğunu aslında kendi kayıtlarından kontrol edebilir.
- **Yer:** METHODOLOGY (bölmeler, optimizer), Discussion/Sonuç.
- **Neden önemli:**
  - **(a) Rastgele koldaki sızıntı (D2, D3, D5).** Rastgele eklenen 100 karenin 3'ü test zaman bölgesinde, 2'si doğrulama bölgesinde. Bunlar en yakın test karesine 3–6 kare (0,1–0,2 s) uzakta, aynı sahne ve aynı taşıtlar. Bildiri yalnızca "sızıntı mümkün" diyor; oysa bu sızıntı rastgele kola özgü ve doğrulanmış. XAI kolunda yok (D3).
    - Test'ten yakın 17 görüntü çıkarılınca Rastgele−XAI farkı 2,51'den 1,99 yp'ye iniyor (D5).
    - "Rastgele daha yüksek" şeklindeki ana bulgu sızıntı yönünde önyargılı ve bildiride bunun hiçbir izi yok.
  - **(b) Bölme yanlış betimleniyor (D1).** Bildiri "strict time-block holdout is not claimed / indices not verified" diyor. Kayıtlarda ise zaman bloklu bölme (0,3 s tampon, XAI havuzu en yakın test karesine ~18 s) var. Doğrulanabilir bir güvence bildiride eksik kalıyor. Aynı zamanda rastgele koleksiyonun zaman bölgesine göre elenmediği de yazılmıyor.
  - **(c) Optimizer (D7).** "Taban modelin optimizer'ı doğrulanmadı" deniyor; kayıtlar üç modelin de AdamW/lr0=0,001667 kullandığını gösteriyor. Önceki hakem turunun 2. eleştirisi bu yüzden hâlâ gereksiz yere açık duruyor. Ayrıca "effective nominal batch=2 with nbs=64" ifadesi yanıltıcı: gradyan biriktirmeyle etkin batch 64 (D7).
  - **(d) XAI skoru betimi yanlış (D8).** Bildiri "only confidence-eligible person detections contributed this score" diyor. Kayıtlara göre 344 uygun izin 25'i taşıt ve skorlanmış; sadece düşük sıralandı (medyan skor 0,068'e karşı 0,536). Betim, "sınıf yoğunlaşması yöntemin yapısal özelliği" ifadesini yanlış gerekçelendiriyor.
  - **(e) Taşıt düşüşünün kaynağı (D9, D10).** XAI karelerinin görsel kontrolünde yol/taşıt görünmüyor (park, yürüyüş yolu, spor alanı). Test bölgesi ise taşıt yoğun bir yol sahnesi (347 kutu). Bildiri bunu "bilinmiyor" diyerek açık bırakıyor ve "en somut sınıf bulgusu" olarak XAI'ın taşıtta düşüşünü sunuyor (Sonuç). Büyük olasılıkla bu, XAI havuzunun sahne dağılımının bir yansımasıdır, seçim kuralının değil. Başlangıç eğitiminin 44 taşıt etiketine karşı doğrulama 189 ve test 347 olması da (D10) bildiride yok.
  - **(f) Belirsizlik (D6).** Bildiri "CI yok, anlamlılık iddia edilemez" diyor. Test örnekleme güven aralığı (görüntü bazlı bootstrap) hesaplanabilir ve hesaplanmış durumda (Rastgele−XAI genel [0,90; 4,42], insan [−2,31; 3,46], taşıt [2,64; 7,00]). Bu da rapor edilmeli; aralıkların seed/eğitim belirsizliği içermediği ve ardışık karelerin korelasyonu nedeniyle iyimser olduğu belirtilerek.
- **Ne giderir:** (a)–(f)'yi metne ve tablolara olduğu gibi geçirin. Sızıntıyı gösteren 17 kareli duyarlılık analizini ve taşıt düşüşünün havuz/sahne kaynaklı olduğunu açıkça yazın. Sonuç paragrafını bu doğrultuda yeniden kurun.
- Önem: **Kritik**. Gönderim: **öncesi** (veri zaten elde; tam metin 12 Kasım'a kadar düzeltilebilir).

**4. Sonuç bölümündeki "somut bulgu" ve genel çerçeve yine de gereğinden fazla okuma yükü taşıyor.**
- **Sorun:** Sonuç, çalışmanın "tanımlı iş akışının uygulandığını ve ekleme setlerinin ölçülebilir biçimde farklı skorlar verdiğini" gösterdiğini söylüyor. Bu iki farklı veri seti için tautolojik bir ifade. Ardından taşıt düşüşünü "en somut sınıf bulgusu" ilan ediyor.
- **Yer:** DISCUSSION / SONUÇ.
- **Neden önemli:** Bu, madde 3(e)'ye göre sahne dağılımı artefaktıdır. Başlık hâlâ "XAI Frame Selection" diyor; okur bir seçim yöntemi sunulduğunu varsayıyor. Önceki turun 9. eleştirisi (abartılı iddia) kısmen sürüyor.
- **Ne giderir:** Başlığı ve katkıyı "bir iş akışının betimsel pilot raporu ve negatif/belirsiz sonuç" olarak yeniden kurun. "Hangi sınıf bulgusu sağlam, hangisi artefakt" ayrımını açık yazın.
- Önem: **Önemli**. Gönderim: **öncesi**.

**5. Atıf kalitesi ve iddia–kaynak uyumu.**
- **Sorun:** Kaynakça 13 maddeyle sınırlı. Bu maddelerin bir kısmı yöntem iddialarını değil genel arka planı destekliyor.
- **Yer:** KAYNAKÇA; GİRİŞ; BACKGROUND.
- **Neden önemli:**
  - Adebayo vd. 2018'de üçüncü yazar "Muelly, J." yazılmış, doğrusu "Muelly, M." (EK C).
  - Jocher & Qiu kaydı "Version 11.0.0" diyor; deneyde Ultralytics 8.4.175 kullanılmış. Yazılım sürümü atfı deneyle uyuşmuyor.
  - Zhu vd. (VisDrone-VDT2018) küçük nesne zorluğunu destekliyor, ama VisDrone gibi herkese açık bir drone veri setinde hiçbir doğrulama yok. Bu iddia veri setine hiç bağlanmıyor.
  - Yamani vd. (2024) için "class-diverse uncertainty aggregation and annotation cost" betimini kaynaktan doğrulayamıyorum; yazarlar atıf denetimini (citecheck) bu madde için ayrıca belgelemeli.
  - ORB/homografiyle kamera hareketi telafisinin drone videosunda kullanımına, nesne tespiti AL'de veri sızıntısı/yakın tekrar sorununa dair hiçbir atıf yok.
- **Ne giderir:** Atıf yazarını düzeltin, yazılım sürümünü gerçek koşuya göre yazın (8.4.175). Her iddiayı destekleyen kaynağı doğrulayın. İlgili çalışma bölümünü madde 1'e göre genişletin.
- Önem: **Küçük–Önemli**. Gönderim: yazar/sürüm düzeltmeleri **öncesi**; genişletme **sonrası** olabilir.

**6. Tekrarlanabilirlik ilk sürüme göre geriledi.**
- **Sorun:** Maske dolgu değeri (114), hücre duyarlılığı formülü, D ve O tanımları, havuz içi yüzdelik rank, ağırlıklı aralık çizelgeleme gibi ayrıntılar ilk sürümde vardı; revizede "doğrulanmadı" denerek çıkarılmış (D8). 900→499→344→160→100 hunisi de yok.
- **Yer:** METHODOLOGY, "Camera-Motion-Compensated Temporal Ranking".
- **Neden önemli:** Yöntemin kendisi katkı olarak sunuluyorsa tekrar üretilemez. Doğrulanmış ayrıntıyı silmek ters yönde bir hamle. Ayrıca NMS tekrar testi çıktı klasörleri boş (D11); rastgele modelin uyarılı ilk değeri için kayıt yok.
- **Ne giderir:** Koordinatörün doğruladığı formülleri ve parametreleri geri koyun (ek olarak sahte-kod). Kod/seçim kayıtlarını (CSV) ek olarak paylaşın.
- Önem: **Önemli**. Gönderim: **öncesi**.

### Minör sorunlar

- Şekil 1 panel etiketleri Türkçe karaktersiz ("YUKSEK", "ONCEKI", "SIMDI", "DUSUK"); EN/TR tutarlılığı için düzeltilmeli (EK C).
- "DISCUSSION" ana başlığı altında içerik yok; "SONUÇ / CONCLUSION" alt başlık olarak onun altında. Kongre kuralı ayrı SONUÇ başlığı istiyor (EK B).
- "Research Integrity, Privacy and Label Completeness" bölümü Background altında duruyor; gerçekte metodoloji/sınırlılık içeriği taşıyor.
- Özet EN 289, TR 252 kelime; kural 200–300 sınırı içinde, sorun yok. Ancak özet yüzde ondalıkları ve çok sayıda sayı içeriyor, okunurluğu düşük.
- Tablo 2'de "Overall mAP50–95 iki sınıfın ağırlıksız ortalamasıdır" notu iyi; ancak Ultralytics'in bu ortalamayı nasıl hesapladığı (sınıf bazlı AP ortalaması) bir cümleyle açıklanmalı.
- Aynı terim hem "XAI-selected" hem "temporal ranking" olarak geçiyor; tek bir ad kullanılmalı.

### Önceki eleştirilerin durumu

1) XAI seçimi rastgele ile karşılaştırılmamıştı: **Kısmen giderildi.** Rastgele kol eklendi, ancak farklı havuzdan geliyor ve sızıntı içeriyor (D3). Aynı havuzdan, aynı zaman bloğundan rastgele ve uniform-stride temel çizgisi hâlâ yok.
2) Taban ve XAI farklı optimizer: **Doğrulanamıyor → kayıtlara göre giderilmiş ama bildiride öyle yazmıyor.** D7 üç modelin aynı optimizer ve lr'yi kullandığını gösteriyor; bildiri hâlâ "doğrulanmadı" diyor.
3) Tek seed: **Giderilmedi.** Hâlâ bir eğitim seed'i var; yalnızca sınırlılık olarak belirtilmiş.
4) Taşıt sınıfında düşüş: **Kısmen giderildi.** Raporlanıyor, ama nedeni (havuzdaki sahne/taşıt yokluğu, D9) açıklanmadan "somut bulgu" olarak sunuluyor.
5) XAI karelerinde taşıt yok: **Kısmen giderildi.** Sayı raporlanıyor; "görsel olarak taşıt var mı bilinmiyor" ifadesi kayıtlarla (D9: taşıt görünmüyor) çelişmiyor ama gereksiz belirsiz bırakılmış.
6) TV tanılaması döngüsel: **Kısmen giderildi.** Döngüsellik kabul ediliyor, bağımsız doğrulama (hata korelasyonu) yapılmadı.
7) Literatür ve teknik açıklama eksik: **Kısmen giderildi.** Birkaç kaynak eklendi ama nesne tespitinde AL, video AL ve temel çizgiler hâlâ yok; teknik ayrıntı ilk sürüme göre azaldı.
8) Olası eğitim/test sızıntısı: **Giderilmedi.** Rastgele kolda doğrulanmış yakın-kare sızıntısı (D3) var ve bildiride yok; bölme güvencesi (D1) de bildiriye girmemiş.
9) Abartılı iddialar: **Kısmen giderildi.** Dil ölçülü, ama başlık ve "somut bulgu" cümlesi hâlâ güçlü bir yöntem izlenimi veriyor.
10) Tek video: **Giderilmedi.** Değişmedi; tek video sınırlılığı yazılı ama giderilmedi.

### Verdict

**Majör revizyon (Major revision)**

Yazarlar sınırlılıkları açıkça yazıyor ve bu dürüstlük kongre bildirisi düzeyinde değerli. Ancak özgün katkı literatürde konumlandırılmamış ve hiçbir temel çizgiyle desteklenmemiş. Doğrulanmış kritik olgular (rastgele koldaki test/doğrulama yakınlığı, zaman bloklu bölme, eşit optimizer, XAI skorundaki taşıt izleri, XAI havuzundaki sahne farkı) bildiride eksik veya yanlış. Bu düzeltmeler 12 Kasım'a kadar eldeki veriyle yapılabilir. Bunlar yapılırsa bildiri, iddiası daraltılmış betimsel bir pilot çalışma olarak sunuma uygun hale gelir.
