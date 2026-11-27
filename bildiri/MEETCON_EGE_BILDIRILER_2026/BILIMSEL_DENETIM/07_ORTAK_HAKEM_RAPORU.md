# 07 — Ortak Hakem Kurulu Raporu (Meta-değerlendirme)

**Bildiri:** *Camera-Motion-Compensated Temporal XAI Frame Selection for Person and Vehicle Detection in Drone Videos* (tam metin) / *…Explainable AI-Assisted Temporal Active Learning…* (özet dosyası)
**Kongre:** MEETCON-EGE 5. Uluslararası Modern Bilimsel Araştırmalar Kongresi, 10–12 Kasım 2026, İzmir
**Tarih:** 05.11.2026

> ⚠️ **Bu rapor ve içindeki bütün kararlar SİMÜLASYONDUR.** Gerçek MEETCON-EGE hakem kararları değildir ve onların yerine geçmez. Resmî sayfaya göre kongrenin kendi değerlendirmesi 1–3 gün içinde "kabul veya red" biçiminde bildirilmektedir.

**Yöntem:** Beş bağımsız hakem (`paper-review` Skill'inin paralel `claude -p` yöntemi, ayrı süreçler, birbirini görmeden) + koordinatörün kendi doğrulamaları: kaynakça (`citecheck:verify`, `citecheck:claims`), resmî kongre koşulları, Word dosyalarının kopyası üzerinde biçim ölçümü, sayıların yeniden hesaplanması ve Ultralytics kaynak kodu. Sentez, hakem raporları ana bağlamda okunarak yapıldı (Skill kuralı: meta-değerlendirme alt ajana devredilmez).

**Beş hakem gerçekten çalıştırıldı.** Beş sürecin beşi de başarıyla tamamlandı (alfa 160 s, bravo 174 s, charlie 174 s, delta 174 s, echo 227 s). Hiçbir hakem raporu koordinatör tarafından yazılmadı veya düzenlenmedi.

---

## 0. Hakem kararları

| Hakem | Rol | Tutum (tohumdan) | Karar (simülasyon) | Tek cümlelik gerekçe |
|---|---|---|---|---|
| **alfa** (Hakem 1) | Bilgisayarlı görü | Şüpheci ama adil | **Majör revizyon** | Yöntem (D/O/S, hedef skor, parametreler) tekrar üretilemiyor. XAI karelerindeki taşıtların durumu ve protokol eşitsizliği giderilmeli. |
| **bravo** (Hakem 2) | Deney ve istatistik | Hasımsal | **Majör revizyon** | Taban farklı protokolle ölçülmüş. Protokol duyarlılığı (≈2,36 yp) ana farka (2,51 yp) eşit. Sızıntı denetlenmemiş. Farkın %94'ü taşıt sınıfından geliyor. |
| **charlie** (Hakem 3) | Özgünlük ve literatür | Şüpheci ama adil | **Majör revizyon** | Zamansal tutarlılık temelli video aktif öğrenme literatürü yok; "aktif öğrenme" etiketi kanıttan büyük. |
| **delta** (Hakem 4) | Kongre bildirisi biçimi | Hasımsal | **Majör revizyon** | İki dosya arasında başlık ve anahtar kelime uyuşmuyor. Alt başlıklar örnek şablondaki başka bir makaleden kalmış. Sızıntı bilgisi yok. |
| **echo** (Hakem 5) | Eleştirel hakem | Hasımsal | **Majör revizyon** | Başlık vaadi şişkin, kontrol grubu eşleşmemiş, belirsizlik ölçülmemiş. Sonuç bölümü katkıyı neredeyse boş bir iddiaya indiriyor. |

**Kurul kararı (simülasyon): MAJÖR REVİZYON** — oy birliği. **Ret** önerisi yok. Beş hakemin beşi de sorunların büyük bölümünün **yeni eğitim gerektirmeden** (metin, açıklama, yalnızca çıkarım ile yeniden değerlendirme) giderilebileceğini ve bu durumda kararın **Minör revizyona** inebileceğini belirtti.

---

## 1. Bildirinin en güçlü 5 yönü

1. **Negatif sonucun dürüstçe raporlanması.** Önerilen XAI seçimi, rastgele seçimden daha düşük genel mAP50–95 verdi (69,17 ve 71,68). Bildiri bunu gizlemiyor, özetin son cümlelerinde de açıkça veriyor. NMS uyarısı nedeniyle terk edilen ilk değer (≈0,6932) da yazılmış ve nihai tabloya karıştırılmamış. *(5/5 hakem)*
2. **Kontrollü, nedenselliğe kaçmayan dil.** Farklı aday havuzları, sınıf dengesizliği, tek seed, tek video, güven aralığı ve ablasyon eksikliği bildirinin kendisinde sınırlılık olarak sayılıyor. Etiketleme süresi tasarrufu veya genelleme iddiası yok. *(5/5)*
3. **Sayısal iç tutarlılık.** Genel mAP50–95, sınıf değerlerinin makro ortalamasına; genel P/R, sınıf P/R ortalamalarına; verilen farklar (2,38 / 4,89 / 2,51) hesaba eşit. Özetteki 47 sayının tamamı gövdede birebir karşılık buluyor. Bu sonuç koordinatör ve üç hakem tarafından ayrı ayrı yeniden hesaplandı. *(Koordinatör + alfa, bravo, delta, echo)*
4. **XAI haritalarının doğru konumlandırılması.** Haritalar "nedensel açıklama" değil, "operasyonel duyarlılık ölçümü" olarak sunuluyor. Grad-CAM, RISE ve D-RISE'tan farkı belirtiliyor ve Adebayo et al. (2018) doğru bağlamda kullanılıyor. Döngüsel TV tanılaması da bağımsız kanıt olarak sunulmuyor. *(5/5)*
5. **Kaynakça bütünlüğü ve şeffaf kayıt.** 11 kaynağın 11'i gerçek. 4 DOI doğru yayına çözümleniyor, metin içi atıfların tamamı kaynakçada karşılık buluyor ve hiçbir atıf iddiayı aşırı yüklemiyor. Rastgele seçim sabit seed (42) ve CSV kaydıyla yapılmış; test kümesinin sınıf bileşimi (103/347) verilmiş. *(Koordinatör — 01; echo, alfa)*

---

## 2. En önemli 10 bilimsel sorun

| # | Sorun | Raporlayan hakemler | Tür | Önem |
|---|---|---|---|---|
| 1 | **"Aktif öğrenme" çerçevesi ve iki dosya arasında başlık ve anahtar kelime tutarsızlığı.** Özet dosyasının başlığı "Temporal Active Learning"; tam metin başlığı "Temporal XAI Frame Selection". Uygulanan işlem tek turlu, güven ≥0,80 kapılı ve yalnızca insan sinyaline dayalı bir seçimdir; aktif öğrenme döngüsü (sorgu, etiket, yeniden eğitim, yeniden sorgu) yoktur. | alfa, bravo, charlie, delta, echo (5/5) | **Kesin hata** (tutarsızlık metinden kanıtlanabilir) | Kritik |
| 2 | **Veri sızıntısı ve zamansal yakınlık denetlenmemiş.** 100/50/100 bölmesinin nasıl yapıldığı (rastgele kare mi, zaman bloğu mu) yazılmamış. 900 karelik XAI havuzunun test karelerine yakınlığı raporlanmamış. 1.142 görüntülük koleksiyonun kaynağı belirtilmemiş. SHA-256 yeniden çıkarılmış kareleri yakalayamaz. 29,97 fps'te komşu kareler neredeyse aynıdır. | alfa, bravo, delta, echo (4/5) | Belirsizlik — açıklama + ek analiz (eğitimsiz) | Kritik |
| 3 | **XAI karelerinde sıfır taşıt etiketinin nedeni belirsiz.** Karelerde görünen taşıt varsa ve etiketlenmediyse, bu taşıtlar eğitimde "arka plan" olarak öğretilir; bu bir etiket gürültüsüdür, sınıf dengesizliği değildir. XAI'de taşıt Recall'u %83,1 (rastgelede %96,0) ve taşıt mAP50–95 değeri tabanın altında (63,91 / 67,16). Test kutularının %77'si taşıttır. | alfa, bravo, echo (3/5); charlie ve delta sonucu not ediyor | Belirsizlik — açıklama gerekli | Kritik |
| 4 | **Taban model aynı değerlendirme protokolünde ölçülmemiş.** Yalnızca NMS ayarı değişince rastgele modelin skoru 0,6932'den 0,7168'e çıkmış (+2,36 yp). Bu, XAI ile rastgele arasındaki farka (2,51 yp) neredeyse eşittir. Tabanın uyarı alıp almadığı ve XAI'nin ilk değerlendirme sonucu bilinmiyor. | alfa, bravo, echo (3/5); delta not ediyor | bravo: Kesin hata (tasarım eşit değil); diğerleri: Belirsizlik | Kritik |
| 5 | **Taban model optimizer'ı ve eğitim bütçesi.** Bildiri "taban modelin optimizer yapılandırması farklıydı" diyor. Oysa 0,001667 değeri, Ultralytics `optimizer=auto`'nun nc = 2 için ürettiği değerle birebir aynı (koordinatör kaynak kodla doğruladı). Bu nedenle taban model de büyük olasılıkla AdamW / 0,001667 ile eğitildi ve bildirideki ifade **yanlış olabilir**. Öte yandan adım sayısı gerçekten farklı; `nbs=64` ve batch 2 ile gradyan birikimi 32'dir, yani optimizer güncellemesi çok azdır. | alfa, bravo, delta, echo (4/5) | Belirsizlik — loglarla kontrol | Önemli |
| 6 | **Belirsizlik ölçümü yok.** Tek seed, tek koşu, güven aralığı yok. İnsan sınıfı yalnızca 35 test görüntüsünde 103 kutu. İnsan farkı 0,30 yp; genel farkın %94'ü taşıt sınıfından geliyor. | alfa, bravo, echo (3/5); delta kısmen | Belirsizlik — ek analiz (eğitimsiz bootstrap mümkün) | Önemli |
| 7 | **Yöntem tekrar üretilemiyor.** D ve O formülleri, hedef dedektör skoru, maskeleme dolgu değeri, genişleme katsayısı, rank'in hangi küme üzerinde yapıldığı, kare düzeyine indirgeme, 900 karenin çıkarılma adımı, ORB/RANSAC parametreleri, Ultralytics sürümü, augmentation ve gerçekleşen epoch sayısı yazılmamış. | alfa, echo (2/5); bravo kısmen | Belirsizlik — açıklama gerekli | Önemli |
| 8 | **Karşılaştırma seçim kuralını izole etmiyor.** Rastgele kol, aynı 900 karelik havuzdan değil, önceden etiketlenmiş ayrı bir koleksiyondan seçildi. Sürüklenme skorunun katma değeri ne olumlu ne olumsuz yönde değerlendirilebiliyor. Güven ≥0,80 kapısı, belirsizlik örneklemesinin tersine, modelin zaten emin olduğu örnekleri seçiyor. | 5/5 | Belirsizlik — ek deney (gönderim sonrası) | Önemli |
| 9 | **Literatür boşluğu.** Zamansal tutarlılığa dayalı video aktif öğrenme (ör. Bengar et al., ICCVW 2019, arXiv:1908.11757 — Hakem 3'ün arama çıktısından), nesne tespiti için aktif öğrenme ve saliency temelli örnek seçimi yok. Hakemli kaynakların yalnızca biri 2023 sonrasına ait. | charlie, delta, echo (3/5) | Belirsizlik — açıklama (yeni deney gerekmez) | Önemli (charlie: Kritik) |
| 10 | **Yapı ve biçim.** Alt başlıklar resmî örnek tam metindeki *yapay zekâ etiği* makalesinden birebir alınmış ("Ethical System and Ethical Behavior", "The Concept of Intelligence and Artificial Intelligence" vb.) ve içerikle örtüşmüyor. Başlıklar Calibri ile basılıyor (kural: TNR). Başlıklar çift dilli ve tekrarlı. Şekil 1 etiketleri karaktersiz Türkçe ("YUKSEK/ONCEKI/SIMDI"). Özet dosyasında 10,5 pt kullanılmış. | delta (kesin hata); alfa, bravo, charlie, echo (küçük düzeltme); koordinatör ölçümü | **Kesin hata** | Önemli (bilimsel değil, sunum) |

**Listeye girmeyen ancak dikkate alınması gereken tekil sorunlar:**
- **Etiket kaynağı ve etiketleme protokolü farkı** — *yalnızca echo.* XAI kareleri yazarlar tarafından elle etiketlendi; rastgele kareler ise bilinmeyen bir süreçten geliyor. Kutu stili farkı, sıkı IoU eşiklerinde mAP50–95'i etkileyebilir (hipotez).
- **Homografi telafisinin nicel geçerliliği** (inlier oranı, yeniden projeksiyon hatası) — *yalnızca alfa.* Yüksek sürüklenme grubunda eşleşme IoU'sunun daha düşük olması (0,609 / 0,695), skorun hizalama hatasını ölçüyor olabileceğini düşündürüyor (echo da bu gözleme katılıyor).
- **Sonuç bölümünün katkıyı neredeyse boş bir iddiaya indirmesi** — *yalnızca echo.* Savunulabilir tek içerik bulgusu olarak sınıfa kör seçimin taşıt performansını düşürmesini öneriyor.
- **Küçük drone nesnelerinde 8×8 ızgaranın hücre boyutu** — *yalnızca alfa.*
- **Video süresi iç tutarsızlığı:** 10.416 kare / 29,97 fps = 347,5 s ≈ 5 dk 47,5 s; metinde 5 dk 46 s yazıyor — *bravo, delta, echo ve koordinatör.*

---

## 3. Hakemlerin ortak görüşleri

1. **Karar: Majör revizyon, Ret değil** (5/5). Gerekçe: Bilimsel dürüstlük güçlü, ancak karşılaştırma tasarımı ve sunum şu hâliyle güvenilir sonuca izin vermiyor.
2. **Başlık ve anahtar kelimeler düzeltilmeli; "aktif öğrenme" kaldırılmalı veya "tek turlu pilot" olarak sınırlanmalı** (5/5).
3. **XAI ile rastgele arasındaki farkın seçim yöntemine atfedilemeyeceği konusunda bildiriyle aynı görüşteler** (5/5). Bildirinin bu konudaki temkinli dili doğru bulundu.
4. **Düzeltmelerin çoğu yeni eğitim gerektirmiyor** (5/5): metin, yöntem ayrıntısı, etiketleme ve bölme beyanı, tabanı aynı protokolle yeniden değerlendirme, bootstrap.
5. **Çoklu seed, aynı havuzdan rastgele kol ve ablasyonlar kongre bildirisi için gönderim öncesi zorunlu değildir; gönderim sonrası geliştirme olarak yeterlidir** (5/5).
6. **Şekil 1 ve TV tanılaması bağımsız kanıt değildir; "yalnızca örnekleyici" olarak kalmalıdır** (alfa, bravo, echo, delta).
7. **Videonun kaynağı, izin durumu ve paylaşılabilirliği tek cümleyle yazılmalı; etik kurul belgesi resmî koşul olmadığı için zorunlu tutulmamalı** (alfa, delta, echo).

---

## 4. Hakemler arasındaki görüş ayrılıkları

| Konu | Görüşler | Kurulun değerlendirmesi |
|---|---|---|
| Literatür boşluğunun ağırlığı | charlie: **Kritik** (özgünlük doğrulanamıyor). delta ve echo: Önemli. alfa ve bravo: değinmiyor. | Bir yöntem bildirisinde en yakın rakip literatürün yokluğu, özgünlük iddiasını doğrulanamaz kılar. Ancak bildiri açık bir "ilk biz yaptık" iddiası taşımıyor. **Önemli**, gönderim öncesi 2–4 doğrulanmış kaynakla giderilmeli. |
| Tabanın farklı protokolle ölçülmesi | bravo: **Kesin hata**. alfa ve echo: Belirsizlik — ek analiz. delta: gönderim sonrası olabilir. | Metin, tabanın NMS tekrar değerlendirmesine alınmadığını **açıkça söylüyor**; protokol eşitsizliği bu nedenle kanıtlanmış bir olgudur. Bunun sonuca etkisi ise bilinmiyor. Kurul: "kesin tasarım eşitsizliği, etkisi belirsiz". Yalnızca çıkarım gerektirdiği için **gönderim öncesi yapılmalı**. |
| Bootstrap güven aralığı | bravo ve echo: gönderim öncesi **zorunlu**. alfa: "güçlü öneri". delta: değinmiyor. | Kongre bildirisi için zorunlu değil. Ancak fark büyüklüğü protokol gürültüsüne eşit olduğundan, mümkünse yapılmalı. Yapılamazsa, sıralama dili ("random reached the highest") kaldırılmalı. |
| Bildirinin temkin düzeyi | alfa, bravo, charlie, delta: temkin en güçlü yön. echo: temkin aşırıya kaçmış, sonuç "neredeyse boş". | Kurul her iki görüşü de geçerli buluyor. Temkin korunmalı, ancak Sonuç bölümü 2–3 somut ve sınırlı gözlem söylemeli (bkz. 09). |
| Sınıf-eşleşmiş rastgele eğitim | echo: zaman kalırsa 12 Kasım'a kadar eklenebilir. alfa: gönderim sonrası. Diğerleri: değinmiyor. | Yeni eğitim gerektirir ve kullanıcı yönergesi gereksiz deney önermemeyi istiyor. **Gönderim sonrası.** |
| Özet düzeyinde yayımlanabilirlik | bravo: içerik özet düzeyinde kitapta yer alabilir. delta: özet tek başına yayımlanacağı için başlık düzeltmesi acil. | İkisi de doğru: özetin sayıları tutarlı, ancak başlığı kanıttan büyük. **Başlık düzeltilirse özet bilimsel olarak savunulabilir.** |
| Alt başlıkların ağırlığı | delta: Kesin hata, önemli. Diğerleri: küçük düzeltme. | Bilimsel geçerliliği etkilemez, ancak okuyucuda "şablon doldurma" izlenimi bırakır ve yöntem bölümünü bulmayı zorlaştırır. **Gönderim öncesi düzeltilmeli** (maliyeti düşük). |
| Hakem çekinceleri ve koordinatör doğrulaması | Bazı hakemler özet uzunluğunu (charlie: "sınırın üzerinde olabilir"), biçim koşullarını, DOI'leri ve Ultralytics davranışını doğrulayamadığını yazdı. | Koordinatör bunları ölçtü: özet TR 235 / EN 272 kelime ✔; DOI'ler ✔; `optimizer=auto` → AdamW 0,001667 ✔; başlıklar Calibri ✖; özet gövdesi 10,5 pt ✖. charlie'nin özet uzunluğu çekincesi **geçersizdir.** |

---

## 5. Kesin hatalar ile ek doğrulama veya deney gerektiren belirsizliklerin ayrımı

### 5.1 Kesin hatalar (dosyaların kendisinden kanıtlanabilir)

| # | Hata | Kanıt | Düzeltme |
|---|---|---|---|
| K1 | İki dosyada farklı İngilizce başlık; TM'de Türkçe başlık yok | TM ve ÖB başlık satırları | Tek başlık |
| K2 | "Active Learning" başlığı, gövdenin tanımladığı tek turlu işlemle uyuşmuyor | ÖB başlığı ↔ TM Giriş ("one completed frame-ranking workflow") | Terimi kaldırın veya sınırlayın |
| K3 | Dört farklı anahtar kelime listesi; TM'de TR↔EN eşleşmiyor | TM ve ÖB anahtar kelime satırları | Tek eşleşik liste |
| K4 | TR özetteki "çakışmayan" ifadesi, EN özetten ("exact duplicates") ve gövdeden (yakın kopyalar dışlanamaz) güçlü | TR/EN özet, Yöntem 2. paragraf | "birebir kopyaları dışlanarak" |
| K5 | Alt başlıklar resmî örnek makaleden birebir alınmış ve içerikle uyuşmuyor | Resmî örnek tam metin (meetcon.org, FULL TEXTS (5).docx) ↔ TM | İçeriği yansıtan başlıklar |
| K6 | Başlıklar Calibri ile basılıyor; kural TNR | TM kopyasından PDF yazı tipi listesi | Heading stillerini TNR yapın |
| K7 | Taban ile 200'lük modeller farklı değerlendirme protokolüyle ölçülmüş | TM "Model of the Research" (açık beyan) | Tabanı aynı protokolle yeniden değerlendirin veya tabloda açıkça işaretleyin |
| K8 | Video süresi, kare sayısı ve fps birbirini tutmuyor (347,5 s ≠ 346 s) | TM ve ÖB | Değerleri uyumlu hâle getirin |
| K9 | Zhu et al. bağlantısı makaleye değil listeleme sayfasına gidiyor; BMVC https bağlantısı çalışmıyor | 01 | DOI veya doğru bağlantı |
| K10 | Şekil 1 etiketleri karaktersiz Türkçe; alt yazı ayrı sayfaya kaymış | PDF görünümü | Etiketleri İngilizce yapın; alt yazıyı şeklin altında tutun |
| K11 | Özet dosyasında özet gövdesi 10,5 pt; resmî kural 12 pt | ÖB biçim ölçümü | 12 pt |

### 5.2 Açıklama ile çözülebilecek belirsizlikler (yazarların elindeki bilgi yeterli)

| # | Belirsizlik | Gerekli bilgi |
|---|---|---|
| A1 | Bölme yöntemi (100/50/100) | Rastgele kare mi, zaman bloğu mu; kare indeksleri |
| A2 | 1.142 görüntülük koleksiyonun kaynağı | Aynı video mu; kim, hangi kuralla etiketledi |
| A3 | 900 karelik havuzun test ve doğrulama kareleriyle ilişkisi | Dışlama yapıldı mı; yapılmadıysa "yapılmadı" |
| A4 | XAI karelerinde görünür taşıt var mı, etiketlendi mi | Etiketleme kuralı; 100 karede görünür taşıt sayımı (eğitim gerektirmez) |
| A5 | Tabanın gerçek optimizer/lr değeri, gerçekleşen epoch, best.pt epoch'u, Ultralytics sürümü | `args.yaml`, `results.csv` |
| A6 | D, O formülleri, hedef skor, parametreler | Kod |
| A7 | XAI'nin ilk değerlendirmesinde NMS uyarısı olup olmadığı | Log |
| A8 | Video kaynağı, izin durumu, paylaşılabilirlik | Yazar beyanı |

### 5.3 Ek analiz gerektiren belirsizlikler (yalnızca çıkarım; yeniden eğitim yok)

| # | Analiz | Ne zaman |
|---|---|---|
| E1 | Taban ağırlığını Tablo 4 protokolüyle yeniden değerlendirme (sınıf bazlı P/R/mAP50 dahil) | **Gönderim öncesi (önerilir)** |
| E2 | Eklenen karelerin en yakın test karesine zaman uzaklığı (kare indekslerinden) | Gönderim öncesi (indeksler varsa) |
| E3 | Görüntü düzeyinde eşleştirilmiş bootstrap güven aralığı (mAP50–95 farkı) | Gönderim öncesi (mümkünse); yapılamazsa sıralama dili kaldırılmalı |
| E4 | Homografi inlier oranı ve yeniden projeksiyon hatası dağılımı (mevcut çıktılardan) | Gönderim öncesi veya sonrası |

### 5.4 Ek deney gerektiren belirsizlikler (yeni eğitim veya etiketleme; gönderim sonrası)

| # | Deney |
|---|---|
| D1 | Her koşul için 3–5 seed |
| D2 | Aynı 900 karelik havuzdan rastgele 100 kare (kontrol kolu) |
| D3 | Sınıf-eşleşmiş rastgele ekleme (861 adaydan yalnızca insan içeren görüntüler) |
| D4 | XAI karelerine taşıt etiketleri ekleyip yeniden eğitim (A4'te görünür taşıt çıkarsa) |
| D5 | Homografili ve homografisiz ablasyon; 8×8 ızgara duyarlılığı |
| D6 | Saliency sanity check (ağırlık rastgeleleştirme) |
| D7 | Sürüklenme skoru ile tespit hatası arasındaki ilişki |
| D8 | Zaman bloklu bölme veya pHash/SSIM ile yakın kopya dışlaması ve yeniden eğitim |

---

## 6. Bilimsel sonuçların denetimi (Görev §4 özeti)

| Kalem | Bildirideki beyan | Denetim sonucu |
|---|---|---|
| Eğitim görüntüsü sayıları | Taban 100; XAI 200 = 100 + 100; Rastgele 200 = 100 + 100 | Tablo 1, metin ve özetler arasında tutarlı ✔ |
| XAI ile seçilen kare | 900 aday → 100 | Tutarlı ✔. Seçim CSV'si veya kare listesi bildiride yok; doğrulanamaz |
| Rastgele seçim deneyi | **Tamamlanmış** olarak raporlanıyor: 1.142 → 861 uygun aday → 100 (seed 42) | Bildiri bunu tamamlanmış ve sonuçlanmış olarak sunuyor; **planlanmış veya yarım bırakılmış bir rastgele deney beyanı yok**. Loglar görülmediği için gerçekten yürütüldüğü bağımsız olarak doğrulanamaz. Bu denetimde hiçbir sonuç üretilmemiştir |
| İnsan/taşıt etiketleri | XAI 529/0; Rastgele 374/38; Test 103/347 | Tutarlı ✔. Başlangıç eğitim kümesi ve doğrulama kümesinin sınıf dağılımı **verilmemiş** |
| mAP50, mAP50–95, P, R | Tablo 2–3 ve tekrar test P/R değerleri | Tümü iç tutarlı ✔ (makro ortalama ve farklar yeniden hesaplandı) |
| Optimizer ve öğrenme oranı | 200'lük modeller AdamW, lr0 = 0,001667; taban "trainer-default" | 0,001667 = Ultralytics `auto` (nc = 2) ✔. Tabanın farklı optimizer kullandığı ifadesi **doğrulanamaz ve muhtemelen yanlıştır** → loglarla kontrol edilmeli |
| Model / epoch / batch / imgsz / seed | YOLO11n / ≤50 (patience 20) / 2 / 1280 / 42 | Metin ve özet arasında tutarlı. Gerçekleşen epoch sayısı ve best epoch verilmemiş. Ultralytics sürümü yok |
| Test kümesinin sabitliği | Aynı 100 görüntü ve 450 nesne; etiketler değiştirilmedi | 200'lük iki model için beyan tutarlı ✔. Taban farklı bir değerlendirme koşusundan geliyor ⚠ |
| Değerlendirme protokolü | conf 0,001; IoU 0,7; max_det 300; NMS süre sınırı 10 s/görüntü (yalnızca 200'lük modeller) | Protokol eşit değil (K7) |
| Sonuçların yöntemden kaynaklandığı iddiası | Bildiri bu iddiayı **yapmıyor** | Doğru ✔. Başlıktaki "active learning" ve özetteki "solely" sözcüğü bu temkinle çelişiyor (K2; bkz. 08 #12) |

> Deney logları, eğitim kodu ve veri görülmemiştir. Yukarıdaki ✔ işaretleri, değerlerin **kendi içinde ve dosyalar arasında tutarlı** olduğunu gösterir; gerçek çıktılarla eşleştiklerini göstermez.

---

## 7. Kongreye göndermeden önce mutlaka düzeltilmesi gerekenler

*(Ayrıntılı uygulama sırası: `09_DUZELTME_ONCELIKLERI.md`. Hiçbiri yeni eğitim gerektirmez.)*

1. **Tek başlık, "aktif öğrenme" olmadan; tek anahtar kelime listesi** (K1–K3). Özet son tarihi 05.11.2026 olduğu için özet zaten gönderildiyse sekreteryaya düzeltme bildirin.
2. **TR özetteki "çakışmayan" ifadesini düzeltin** (K4). Özete taban modelin önceki değerlendirmeden geldiğini ekleyin; "solely" ifadesini kaldırın.
3. **Veri bölme yöntemi, 1.142 görüntülük koleksiyonun kaynağı ve 900 karelik havuz ile test arasındaki ilişkiyi yazın** (A1–A3). Kontrol yapılmadıysa "yapılmadı" diye açıkça belirtin.
4. **XAI karelerindeki taşıtların durumunu yazın** (A4). 100 kareye bakıp görünür taşıt sayımı yapmak yeterlidir.
5. **Taban modelin optimizer ifadesini loglarla kontrol edip düzeltin; Ultralytics sürümünü, gerçekleşen epoch sayısını ve best epoch'u ekleyin** (A5).
6. **Tabanı aynı protokolle yeniden değerlendirin (E1)** veya Tablo 2'de tabanın farklı protokolden geldiğini dipnotla açıkça belirtin ve taban karşılaştırmalarının dilini zayıflatın.
7. **D, O, hedef skor ve temel parametreleri yöntem bölümüne ekleyin** (A6). Kısa bir parametre tablosu yeterlidir.
8. **Alt başlıkları içerikle uyumlu hâle getirin, başlık yazı tipini TNR yapın, tek dilli başlık düzeni kullanın, Şekil 1 etiketlerini ve alt yazı yerini düzeltin** (K5, K6, K10).
9. **2–4 doğrulanmış yakın kaynak ekleyin** (özellikle zamansal tutarlılık temelli video aktif öğrenme) **ve Grad-CAM'e atıf yapın.** Zhu et al. ve RISE bağlantılarını düzeltin (K9).
10. **Video süresi, yazar unvanı ve kurum adı tutarlılığını sağlayın; video kaynağı ve izin durumunu tek cümleyle yazın** (K8, A8).

---

## 8. Gönderim sonrasında geliştirilebilecek noktalar

- Çoklu seed (D1), aynı havuzdan rastgele kontrol kolu (D2), sınıf-eşleşmiş rastgele ekleme (D3).
- XAI karelerine taşıt etiketi ekleyerek yeniden eğitim (D4; A4 sonucuna bağlı).
- Homografi ablasyonu ve ızgara duyarlılığı (D5); saliency sanity check (D6); sürüklenme–hata ilişkisi (D7).
- Zaman bloklu bölme ve yakın kopya dışlaması (D8); ikinci bir videoda dış doğrulama.
- Kod ve seçim kaydının paylaşılması (izin durumu uygunsa).
- Etiketleme süresinin ölçülmesi (etiketleme maliyeti iddiası kurulacaksa).

---

## 9. Bildiri düzeyinde gerekçeli genel değerlendirme

Bu çalışma, kongre bildirisi ölçeğinde **dürüst, iç tutarlı ve temkinli** bir pilot deneydir. Önerilen yöntem rastgele seçimi geçemedi; bildiri bunu saklamıyor ve sonuçtan nedensellik çıkarmıyor. Bilimsel yayın etiği açısından bu, ortalamanın üzerinde bir tutumdur. Kaynakçada uydurma veya yanlış eşleşmiş kaynak yoktur.

Bildirinin zayıflığı dürüstlükte değil, **karşılaştırılabilirlik** ve **sunum** konularındadır:

- **Başlık ve özet dosyası çalışmanın gösterdiğinden fazlasını vaat ediyor.** "Aktif öğrenme" deniyor, ancak tek turlu, güven kapılı, yalnızca insan sinyaline dayalı bir seçim yapılmış. İki dosya da birbiriyle uyuşmuyor.
- **Karşılaştırmayı belirleyen bilgiler yazılmamış.** Üç koşulun karşılaştırılabilirliğini belirleyen dört bilgi eksik: veri bölme ve sızıntı durumu, XAI karelerindeki taşıtların durumu, taban modelin değerlendirme protokolü ve tabanın optimizer'ı. Bu bilgiler olmadan "iki model de tabandan iyi" ve "rastgele en yüksek" sıralamaları yorumlanamaz. Özellikle protokol değişikliğinin tek başına yarattığı fark (≈2,36 yp), raporlanan ana farkla (2,51 yp) aynı büyüklüktedir.
- **Yöntem ayrıntısı yetersiz.** Önerilen skor (D, O) tekrar üretilebilecek ayrıntıda tanımlanmamış.
- **Biçim kusurları var.** Alt başlıklar resmî örnek dosyadaki başka bir makaleden alınmış ve okuyucuda şablon doldurma izlenimi bırakıyor.

Bu sorunların neredeyse tamamı, yazarların elindeki bilgiyle veya yalnızca çıkarım gerektiren kısa analizlerle, 12 Kasım 2026 17:00 tam metin son tarihinden önce giderilebilir. Ek eğitim gerektiren hiçbir deney gönderim öncesi zorunlu değildir.

**Simülasyon kurul kararı: Majör revizyon** (5/5 oy birliği). §7'deki on madde yerine getirilirse kurulun beklentisi **Minör revizyon / Kabul** düzeyidir. Bu karar gerçek bir MEETCON-EGE kararı değildir.

---

## Ek A — Endişe tablosu (paper-review Skill çıktısı; yalnızca majör endişeler)

| Endişe | alfa | bravo | charlie | delta | echo |
|---|---|---|---|---|---|
| "Aktif öğrenme" başlığı ve iki dosya arasında başlık/anahtar kelime tutarsızlığı | ✔ | ✔ | ✔ | ✔ | ✔ |
| Bölme yöntemi belirsiz; test karelerine zamansal yakınlık/sızıntı denetlenmemiş | ✔ | ✔ | — | ✔ | ✔ |
| 1.142 görüntülük rastgele koleksiyonun kaynağı belirsiz | ✔ | ✔ | — | ✔ | ✔ |
| XAI karelerinde sıfır taşıt etiketinin nedeni (görünür ama etiketsiz taşıt riski) | ✔ | ✔ | — | — | ✔ |
| Taban model aynı NMS protokolüyle yeniden değerlendirilmemiş; protokol etkisi ≈ ana fark | ✔ | ✔ | — | ✔ | ✔ |
| Taban model optimizer'ı / eğitim adımı belirsiz (`optimizer=auto` ile aynı olabilir) | ✔ | ✔ | — | ✔ | ✔ |
| Tek seed; güven aralığı yok; küçük insan test kümesi | ✔ | ✔ | — | — | ✔ |
| D/O/S skoru ve parametreler tekrar üretilemeyecek düzeyde tanımlanmış | ✔ | — | — | — | ✔ |
| Aynı havuzdan kontrol yok; sürüklenme skorunun değeri ölçülemiyor | ✔ | ✔ | ✔ | ✔ | ✔ |
| Güven ≥0,80 kapısı belirsizlik örneklemesine ters | ✔ | ✔ | — | — | ✔ |
| Video/zamansal aktif öğrenme ve tespit AL literatürü eksik | — | — | ✔ | ✔ | ✔ |
| Alt başlıklar şablondan, içerikle uyumsuz | — | — | — | ✔ | — |
| Homografi telafisinin nicel geçerliliği yok | ✔ | — | — | — | — |
| Etiketleme protokolü ve etiket kaynağı farkı | — | — | — | — | ✔ |
| Sonuç bölümü katkıyı belirsizleştiriyor | — | — | — | — | ✔ |
| Video kaynağı ve izin durumu | ✔ | — | — | ✔ | ✔ |

## Ek B — Hakem raporlarının yararlılık sıralaması

1. **bravo** — Kendi hesaplarıyla, genel farkın %94'ünün taşıt sınıfından geldiğini ve protokol değişikliğinin (+2,36 yp) ana farka eşit olduğunu gösterdi. Bu iki gözlem, bulguların yorumunu en çok değiştiren katkılardır.
2. **alfa** — Yöntemin tekrar üretilemeyen kısımlarını en eksiksiz listeleyen, güven kapısının seçim yönünü ve homografi geçerliliğini sorgulayan teknik rapor.
3. **echo** — "Bildiri neyi gerçekten gösteriyor?" analizi ve etiket kaynağı farkı hipotezi ile tek pozitif savunulabilir bulguyu (sınıfa kör seçimin taşıt performansını düşürmesi) öne çıkardı.
4. **delta** — Şablon alt başlıklarının başka bir makaleden alındığını ve dosyalar arası tutarsızlıkları kesin hata olarak belgeledi. Biçim koşullarını ölçemedi; koordinatör tamamladı.
5. **charlie** — En yakın rakip çalışmayı (Bengar et al. 2019) bulmak önemli bir katkı. Ancak özet uzunluğu çekincesi ölçümle geçersiz çıktı ve rapor diğerlerine göre dar kapsamlı.

> Skill'in ayrı `concerns_table.csv` / `results.json` çıktıları, kullanıcının belirlediği dosya listesine sadık kalmak için ayrı dosya olarak üretilmedi; endişe tablosu Ek A'da verilmiştir. Ham hakem çıktıları 02–06 dosyalarında değiştirilmeden yer alıyor.
