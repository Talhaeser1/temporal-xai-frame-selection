# 06 — Hakem 4 — Kongre Bildirisi Değerlendirmesi

**Hakem kod adı:** `delta` · **Karar (simülasyon):** **Majör revizyon**
**Bildiri:** MEETCON_EGE_5_TAM_METIN_REVIZE.docx + MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx · **Tarih:** 05.11.2026

> ⚠️ **Bu bir hakem simülasyonudur, gerçek MEETCON-EGE kararı değildir.** Resmî kongre değerlendirmesi 1–3 gün içinde "kabul veya red" olarak bildirilir.

**Yöntem:** `paper-review` Skill'i. Hakem, ayrı bir `claude -p --model sonnet` süreci olarak çalıştırıldı ve diğer dört hakemin çıktısını görmedi. Şablon: `reviewer.md (standart)`. İzinler: yalnızca `arxiv_search.py` için Bash (`--allowedTools`); `--dangerously-skip-permissions` **kullanılmadı**. Rol, Skill'in kendi `build_prompt` işlevine eklenen rol talimatıyla verildi; Skill betiği tek ortak alan desteklediği için ince bir sarmalayıcı kullanıldı (`_paper_review_ham/` içinde ham çıktı). Hakeme verilen paket: revize tam metin + özet dosyası + doğrulanmış kongre kuralları + biçim ölçümleri + koordinatörün deney kayıtlarından doğruladığı olgular (EK D, bildiride bulunmadıkları açıkça belirtilerek) + önceki tur eleştiri listesi.

**Koordinatör doğrulama notları** (hakem metni değiştirilmedi; bu notlar yalnızca okuyucu içindir):
- Hakeme verilen kongre kuralları https://www.meetcon.org/meetcon-ege sayfasından 05.11.2026'da alındı (özet 200–300 kelime; TNR 12; satır aralığı 1,00; girinti yok; ana başlıklar BÜYÜK ve kalın; en az 4 sayfa; ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA ayrı başlıklar; benzerlik ≤ %30; tam metin son tarihi 12.11.2026 17:00). Genel MeetCon kurallar sayfasındaki 15 sayfa üst sınırı ve kenar boşlukları EGE'ye özgü olarak doğrulanamadı.
- Biçim ölçümleri, Word dosyalarının **kopyası** PDF'e çevrilerek yapıldı (orijinaller değiştirilmedi): 8 sayfa; gövde TNR 12, 1,0; tablolar 9 pt; Şekil 1 alt yazısı 10 pt.
- Hakemin 'yayın metninde kişisel telefon numarası' gözlemi bir öneridir; kongre başvuru formu telefon numarasını zorunlu tutuyor, ancak tam metinde bulunmasını zorunlu tutan bir kural doğrulanmadı.
- Benzerlik oranı bu denetimde ölçülmedi; hiçbir yüzde üretilmedi.

---

## Hakem raporu (değiştirilmemiş)

SEED: 8fff8c7e9aa78ccb784d38001b5ba912

LENS: SEED[0:2]="8f"=143, 143 mod 6 = 5 → Dış geçerlilik (External validity)
STANCE: SEED[2:4]="ff"=255, 255 mod 3 = 0 → Şüpheci ama adil (Skeptical-but-fair)

### Özet

Bildiri, tek bir drone videosunda (≈5 dk 48 sn) YOLO11n ile insan/taşıt tespiti için iki "100 kare ekleme" stratejisini karşılaştırıyor. Biri ORB+RANSAC homografi ile kamera hareketi telafili, 8×8 örtme duyarlılığı haritalarının zamansal değişimine göre sıralanan XAI seçimi. Diğeri 1.142 görüntülük etiketli koleksiyondan seed=42 ile yapılan rastgele seçim. Sonuçlar 100 görüntülük sabit test kümesinde (450 nesne) raporlanıyor. Genel mAP50-95 değerleri: taban %66,79, XAI %69,17, rastgele %71,68. Yazarlar farkı seçim yöntemine atfetmiyor. Bildiri bu konuda dürüst ve çekingen, ancak dış geçerlilik, sızıntı ve bildirim eksiklikleri ciddi. Bildirinin kendi "doğrulanmadı" dediği birkaç nokta, koordinatörün kayıtlarında (EK D) aslında doğrulanabilir ve bazıları bildirinin kaygılarından daha kötü çıkıyor.

### Majör sorunlar

1. **Dış geçerlilik: tek video, tek sahne, tek tohum; test dağılımı eğitim dağılımından farklı.**
   - Sorun: Tüm sonuçlar tek videodan gelen, ardışık kareleri yüksek korelasyonlu 100 test görüntüsüne dayanıyor. Test sahnesi taşıt yoğun bir yol (347 taşıt/103 insan, EK D9). XAI kareleri ise park/yürüyüş yolu sahnesi (EK D9). "Eğitim kareleri nereden, test nereden" sorusu hem sınıf hem sahne düzeyinde dengesiz.
   - Yer: Methodology "Video, Data Splits…"; Table 2–3; Conclusion.
   - Neden önemli: Taşıt AP'sindeki XAI düşüşü ve rastgele avantajı, seçim kuralının değil sahne–test eşleşmesinin sonucu olabilir. Başlıktaki "person and vehicle detection in drone videos" ifadesi tek sahne için fazla geniş. Çıkarım yeni uçuşlara, kameralara, irtifalara aktarılamaz.
   - Çözüm: Başlık ve özette "tek sahne/tek video" vurgusunu güçlendirmek. Mümkünse ikinci bir videoda ve ≥3 tohumla tekrar etmek. Bunlar yapılamıyorsa sonuçları yalnızca "vaka gözlemi" olarak çerçevelemek.
   - Önem: Kritik. Gönderim öncesi: çerçeveleme düzeltmesi. Deney tekrarı: sonrası.

2. **Bölme/sızıntı betimlemesi hem yetersiz hem EK D ile çelişiyor; bildirinin "sızıntı olasılığı" dili gerçek sızıntıyı gizliyor.**
   - Sorun: Bildiri "kesin zaman bloklu holdout iddia edilmiyor, kare indeksleri doğrulanmadı" diyor. EK D1'e göre bölme aslında zaman bloklu (eğitim+havuz 0–8895, doğrulama 8904–9411, test 9420–10416, tampon ≈9 kare) ve XAI havuzu testten en az 539 kare (≈18 sn) uzak. Buna karşılık EK D2–D3'e göre rastgele kolun koleksiyonu aynı videonun kareleridir. Seçilen 100 kareden 3'ü test bölgesinde, 2'si doğrulama bölgesinde. Test karelerine 3–6 kare (0,1–0,2 sn) uzaktalar ve aynı sahne/taşıtlar görünüyor. Doğrulama komşuları 1 kare uzakta ve bu küme best.pt seçiminde kullanıldı.
   - Yer: Methodology, "Video, Data Splits and Duplicate Checks" (SHA-256 paragrafı); Conclusion.
   - Neden önemli: Bildiri yalnızca "birebir SHA-256 çakışması yok" diyerek rastgele kolun temiz olduğu izlenimini veriyor. Oysa kayıtlar rastgele kolun testle neredeyse aynı sahneden kareler içerdiğini gösteriyor. Bu, rastgele modelin 2,51 puanlık "avantajının" bir kısmını açıklayabilir ve XAI kolunda böyle bir sızıntı yok. Asimetri, karşılaştırmanın temel geçerliliğini zayıflatıyor. EK D5 duyarlılık analizinde yakın 17 test görüntüsü çıkarılınca fark 1,99 puana iniyor; yani sızıntı payı ölçülebilir.
   - Çözüm: Gerçek kare indekslerini ve tamponu bildiriye yazmak. Rastgele koldaki test/doğrulama bölgesi karelerini (5 kare) dışlayıp yeniden eğitmek, ya da en azından ±30 kare duyarlılık analizini raporlamak. "Sızıntı olasılığı" yerine tespit edilen yakın kareleri açıkça belirtmek.
   - Önem: Kritik. Gönderim öncesi: raporlama. Yeniden eğitim: mümkünse önce, yoksa sonra.

3. **Rastgele ve XAI kolları farklı adaylardan ve farklı sınıf bileşiminden; karşılaştırma yorumlanamaz, ancak bildiri yine de tabloda sıralıyor.**
   - Sorun: XAI havuzu 900 etiketsiz kare, rastgele havuz önceden etiketli 861 uygun görüntü. XAI eklemesinde 0 taşıt, rastgele eklemede 38 taşıt kutusu var. Testin %77'si taşıt kutusu (347/450). Bu durumda XAI'nin taşıtta düşmesi "neredeyse kaçınılmaz" bir sonuçtur. Bildiri "plausible alternative explanation" diyerek geçiştiriyor.
   - Yer: Table 1, Table 3, Findings paragrafları, Conclusion'daki "most concrete class-level finding".
   - Neden önemli: Sonuç bölümü taşıt düşüşünü "en somut bulgu" olarak öne çıkarıyor. Bu, sınıf verisi yokluğunun trivial bir sonucunu seçim yönteminin bulgusu gibi sunmak. Yazarlar nedensellik iddia etmiyor ama vurgu yanıltıcı.
   - Çözüm: Sınıf bileşimini eşitleyen bir kontrol kolu (rastgele insan-yalnız etiketleri ya da XAI havuzundan rastgele 100 kare) eklemek. Bu mümkün değilse "en somut bulgu" cümlesini kaldırıp, sınıf yokluğunun beklenen etkisi olarak sunmak.
   - Önem: Kritik. Gönderim öncesi: ifade. Kontrol kolu: sonrası.

4. **İstatistiksel belirsizlik tamamen yok; koordinatörün bootstrap sonucu bildirideki "fark anlamlı değil" tonunu da aşan bilgi taşıyor.**
   - Sorun: Güven aralığı, çoklu tohum veya test yok. Bildiri "should not be described as statistically established" diyor. EK D6'ya göre yalnızca test-örnekleme belirsizliği için bile rastgele−XAI genel farkı [0,90; 4,42], taşıt [2,64; 7,00], insan [−2,31; 3,46]. Bu aralıklar ardışık kare korelasyonu ve tohum varyansı yüzünden iyimser. 100 görüntülük, yüksek korelasyonlu testte 2,5 puanlık fark ile tek tohum varyansı karşılaştırılamaz. Epoch 37/39/49'da en iyi doğrulama epoch'u da farklı (EK D7).
   - Yer: Findings, son paragraf; Abstract'taki "2,51 yüzde puan daha yüksek".
   - Neden önemli: Okuyucu sıralamayı (rastgele > XAI > taban) yine de okuyacak. Belirsizliği bilmeden bu sıralama bilgi taşımıyor.
   - Çözüm: En az 3–5 tohum, ortalama ± SD; görüntü düzeyinde bootstrap aralıklarını kısıtlarıyla birlikte eklemek. Bu mümkün değilse özete "tek tohum varyansı bilinmiyor" ifadesini kutu içinde vurgulamak.
   - Önem: Önemli. Gönderim öncesi: bootstrap ve kısıtının raporlanması. Çoklu tohum: sonrası.

5. **Optimizer/eğitim protokolü betimlemesi hatalı ve "etkin batch" yanıltıcı; kayıtlar bildiriden daha net ve daha temiz.**
   - Sorun: Bildiri tabanın optimizer'ının "doğrulanmadı" olduğunu ve "different optimization" olasılığını bırakıyor. EK D7'ye göre üç modelde de AdamW, lr0=0,001667 ve yalnızca ilk 3 epoch'ta warmup_bias_lr farkı var. Üç model de 50 epoch'u tamamlamış, erken durma tetiklenmemiş. Bildiri "effective nominal batch=2 with nbs=64" yazıyor. Gerçekte gradyan biriktirme 32 ve etkin batch 64. 200 görüntüyle epoch başına ~100 adım, birikimle yalnızca ~3 optimizer adımı/epoch; yani eğitim veri başına çok az güncelleme yapıyor, bu da sonuçların 50 epoch içinde yakınsamadığı yorumunu mümkün kılıyor. Ayrıca "patience 20" yazılı ama tetiklenmediği belirtilmemiş. En iyi epoch 49 (rastgele) sınıra çok yakın.
   - Yer: Methodology, "Training and Evaluation Protocol".
   - Neden önemli: Hem yanlış bir ayrıntı (etkin batch) hem de gereksiz belirsizlik (optimizer) var. Rastgele modelin yakınsamayı en geç yakalaması, bütçe sınırlı eğitimde veri bileşiminden bağımsız bir fark olabilir.
   - Çözüm: args.yaml'dan doğrulanan optimizer, lr0, birikim ve epoch bilgilerini yazmak; "effective batch = 64 (batch 2 × accumulate 32)" demek; 50 epoch'un tamamının koşulduğunu belirtmek.
   - Önem: Önemli. Gönderim öncesi.

6. **Yöntemin tekrarlanabilirliği geriye gitmiş: önceki sürümdeki ayrıntılar çıkarılmış; ayrıca bir metodoloji ifadesi kayıtla çelişiyor.**
   - Sorun: Skor tanımı ("D absolute difference… O…") belirsiz bırakılmış; maske dolgu değeri, kırpma genişlemesi, homografi parametreleri "should be extracted" diye atlanmış. EK D8'e göre bu ayrıntılar (dolgu 114, hücre duyarlılığı q formülü, havuz içi yüzdelik rank, ağırlıklı aralık çizelgeleme) ilk sürümde vardı ve kayıtlarda mevcut. Ayrıca bildiri "only confidence-eligible person detections contributed this score" diyor; kayıtlarda ise 344 kararlı izin 25'i taşıt ve skorlanmış, düşük sıralandıkları için seçilmemiş. Dolayısıyla "taşıtın sıfır olması" ardında bir tasarım kararı (insan-yalnız skor) değil, taşıt izlerinin düşük sıralanması da var. Hunide 900 → 499 → 344 → 160 → 100 seçim hunisi bildiride yok.
   - Yer: Methodology, "Camera-Motion-Compensated Temporal Ranking".
   - Neden önemli: Bir yöntem makalesi (başlık "XAI frame selection") yöntemi tekrarlanamaz bırakıyor; bir de olgusal olarak yanlış cümle içeriyor.
   - Çözüm: Doğrulanmış parametreleri ve formülleri geri koymak, seçim hunisini ve taşıt izlerinin skorlanıp elendiğini yazmak.
   - Önem: Önemli. Gönderim öncesi (metin işi, kayıtlar elde).

7. **Taşıt etiketi eksikliği "bilinmiyor" diye bırakılmış, oysa kayıt kontrolüyle yanıtlanabiliyor ve çıkarımı değiştiriyor.**
   - Sorun: Bildiri, 100 XAI karesindeki taşıt etiketi eksikliğini "unverified" diyor. EK D9: 100 karenin tamamı park/yürüyüş yolu/spor alanı; yol ve taşıt görünmüyor, taban ve rastgele modeller de ≥0,5 güvenle hiç taşıt bulmuyor. Yani sıfır taşıt etiketi büyük olasılıkla doğru, ve bu da XAI kolunun taşıt için "hiç bilgi taşımayan" bir örnek kümesi olduğu anlamına geliyor. Bu bildiri için bir "etiket gürültüsü" riski değil, sahne dağılımı sorunudur.
   - Yer: "Research Integrity, Privacy and Label Completeness"; Methodology.
   - Neden önemli: Yanlış hipotez ("etiket gürültüsü") ile doğru hipotez ("sahne farkı") arasında okuyucu yanlış yöne yönlendiriliyor.
   - Çözüm: Görsel denetimi tamamlayıp bulguyu (taşıtsız sahne) açıkça yazmak. Dış geçerlilik açısından, XAI seçiminin taşıt içeren sahnelere hiç ulaşamadığını bir sınırlılık olarak belirtmek.
   - Önem: Önemli. Gönderim öncesi.

8. **Kongre bildirisi biçimi: boş DISCUSSION başlığı, zorunlu bölüm adları, iki dilli başlık yığılması.**
   - Sorun: EK C'ye göre ana başlıklar arasında "DISCUSSION" altında hiç paragraf yok ve hemen "SONUÇ / CONCLUSION" alt başlığı geliyor. Hem hiyerarşi (SONUÇ ana başlık olmalı, EK B zorunlu başlıklar: ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA) hem de içerik açısından (tartışma ve sonuç karışmış, tartışma metni "Conclusion" altında) sorunlu. Metinde hem ABSTRACT hem ÖZET var ve "BACKGROUND AND RELATED WORK" ile "METHODOLOGY" Türkçe karşılık içermiyor; başlık dili tutarsız.
   - Yer: DISCUSSION / SONUÇ başlıkları; ana başlık listesi.
   - Neden önemli: Resmî şablonun "SONUÇ"u ayrı başlık şartına uyumsuzluk riski var; boş başlık editoryal olarak dikkat çekici.
   - Çözüm: DISCUSSION'ı ya kaldırmak ya da sınırlılıklar/tartışma paragraflarıyla doldurmak; "SONUÇ / CONCLUSION"ı ana başlık yapmak. Başlıkları tutarlı iki dilli ya da tek dilli yapmak.
   - Önem: Önemli. Gönderim öncesi.

9. **Şekil 1 ve Tablo 2'nin sunumu; ayrıca TV tanılaması hâlâ döngüsel ve olası gerekçe veriyor.**
   - Sorun: Şekil 1 panel etiketleri Türkçe karaktersiz ("YUKSEK | ONCEKI", "SIMDI", "FARK", "DUSUK") ve İngilizce metne karışmış Türkçe. TV tanılaması bildiride zaten döngüsel olarak işaretli, ancak yine de metin bölümünün ortasında ve Şekil 1 ile sunularak ağırlık kazanıyor; insan kutuları görüntü alanının ≈%0,04'ü (EK D12), 8×8 ızgara bu kadar küçük hedeflerde nesne başına çok kaba bir çözünürlük sağlıyor, bu bildiride yok.
   - Yer: Methodology "exploratory diagnostic"; Figure 1.
   - Neden önemli: Okuyucu, haritaların anlamlı bir işaret taşıdığını düşünebilir. Küçük nesne boyutu bu yoruma karşı önemli bir bağlam.
   - Çözüm: Panel etiketlerini İngilizceye ya da düzgün Türkçe karakterlere çevirmek; nesne alan oranını (≈%0,04) belirtmek; TV tanılamasını kısa bir sınırlılık notuna indirmek.
   - Önem: Küçük. Gönderim öncesi.

10. **"Baseline retained from earlier evaluation" ifadesi artık gereksiz belirsizlik yaratıyor.**
    - Sorun: Bildiri tabanın yeniden değerlendirilmediğini ve farkların "tam eşleşmeli olmadığını" vurguluyor. EK D4'e göre koordinatör tabanı aynı protokolle yeniden değerlendirdi: 66,79 (değişmedi), üç modelde de NMS uyarısı yok. Ayrıca bildirideki tüm değerler birebir yeniden üretildi.
    - Yer: Training and Evaluation Protocol; Findings.
    - Neden önemli: Gereksiz çekince okuyucuyu yanıltıyor; yazar bu doğrulamayı (ya da kendi tekrarını) bildiriye alıp 2,38/4,89 puanlık farkları "tam eşleşmeli" diye sunabilir. Güçlü yön: sayıların kayıtlarla birebir örtüştüğü doğrulandı.
    - Çözüm: Taban için de tekrar değerlendirme yapıp Tablo 4'e eklemek.
    - Önem: Küçük. Gönderim öncesi.

### Minör sorunlar

- Özet uzunluğu: EN 289, TR 252 kelime; EK B'deki 200–300 aralığında. Uygun. Ancak özet yoğun sayısal ayrıntı içeriyor ve okunabilirlik düşük.
- TR ve EN özet birebir uyumlu ve anahtar kelimeler aynı; bu olumlu.
- Adebayo et al. (2018) kaynakçada üçüncü yazar "Muelly, J." yazılmış; doğrusu "Muelly, M.". Düzeltilmeli.
- Ultralytics YOLO11 yazılım kaydı: citecheck "CHECK" verdi (URL canlı). APA'ya uygun yazılım kaydı biçimi kontrol edilmeli (sürüm "11.0.0" ile "8.4.175" tutarsızlığı).
- Zhu et al. (2019) kaynağı VisDrone-VDT2018 raporu; metinde "drone detection benchmarks" ifadesi için uygun ama "ECCV 2018 Workshops" yılı 2019 ile karışabilir; "et al." yerine ilk 20 yazar APA 7'ye göre yazılmalı.
- Literatür boşluğu: Drone/UAV'de aktif öğrenme için Yamani et al. (2024) dışında yakın literatür, video kare seçimi, çekirdek-küme yöntemleri ve YOLO tabanlı aktif öğrenme çalışmaları sınırlı. Yaptığım arXiv taraması bu konuda doğrudan örtüşen bir çalışma döndürmedi; yakın bir referans olarak nesne tespitinde çeşitlilik tabanlı aktif öğrenme [2205.07708] ve video eylem tespitinde yarı gözetimli aktif öğrenme [2312.07169] var. Bunlar kapsamlı bir kıyas oluşturmaz, ancak bildirinin yalnızca iki aktif öğrenme kaynağı (Settles, Sener) ve bir UAV kaynağına dayanması dar kalıyor.
- Kısaltmalar (TV, ORB, NMS, IoU) ilk kullanımda açılmamış.
- Tam metin 8 sayfa; EK B'deki en az 4 sayfa koşulunu sağlıyor. Tablo puntosu (9 pt) ve Şekil 1 alt yazısı (10 pt) yazara bırakılmış; ancak okunabilirlik için 10 pt tercih edilebilir.
- Tam metinde yazar telefonları ve e-postalar yayımlanacak metinde bulunuyor; kongre formu zorunlu kılsa da yayın metninde kişisel telefon numaralarının tutulması gereksiz (EK A zaten formda alıyor).
- "Occlusion sensitivity" ifadesi Türkçede "örtme duyarlılığı" ve özette "bölgesel maskeleme duyarlılığı" olarak farklı kullanılmış; terim tutarlılığı sağlanmalı.
- Etik: Kaynak videonun yayın izni ve rıza durumu bilinmiyor. Bildiri bunu açıkça yazıyor; ancak veri ve kod paylaşımı hakkında hiçbir ifade yok (video, etiketler, seçim CSV'leri, betik).

### Önceki eleştirilerin durumu

1. XAI seçimi rastgele seçimle karşılaştırılmamıştı: **Kısmen giderildi.** Rastgele kol eklendi, ancak farklı havuz, farklı sınıf bileşimi ve yakın kare sızıntısı nedeniyle kontrollü karşılaştırma değil (Majör 2–3).
2. Taban ve XAI farklı optimizer: **Kısmen giderildi.** Bildiri hâlâ "doğrulanmadı" diyor; kayıtlar üç modelde aynı optimizer'ı doğruluyor (Majör 5), yani sorun fiilen yok ama bildiri bunu kanıtlayamıyor.
3. Tek seed: **Giderilmedi.** Hâlâ tek tohum; sınırlılık olarak açıkça belirtilmiş.
4. Taşıt sınıfında düşüş: **Kısmen giderildi.** Raporlanıyor ve XAI taşıt etiketsizliğiyle ilişkilendiriliyor; ancak sebep (taşıtsız sahne) netleştirilmemiş (Majör 7).
5. XAI karelerinde taşıt yok: **Kısmen giderildi.** Bildiri bunu açıkça yazıyor ve doğrulanmadığını söylüyor; kayıtlar taşıtsız sahneyi gösteriyor.
6. TV tanılaması döngüsel: **Kısmen giderildi.** Döngüsellik açıkça kabul edilmiş, değerler doğru (EK D12), fakat tanılama hâlâ metinde yer alıyor.
7. Literatür/teknik açıklama eksik: **Kısmen giderildi.** Literatür genişlemiş (13 kaynak), ama yöntem ayrıntıları ilk sürüme göre geriledi (Majör 6).
8. Eğitim/test arasında veri sızıntısı: **Giderilmedi.** Rastgele kolda 3 test ve 2 doğrulama bölgesi karesi, 0,1–0,2 sn uzaklıkta (EK D3); bildiri bunu bilmiyor/yazmıyor (Majör 2).
9. Abartılı iddialar ("aktif öğrenme" başlığı vb.): **Giderildi.** Başlık "pilot study" ve metin iddialardan kaçınıyor; yalnızca başlıktaki "person and vehicle detection in drone videos" geniş kalıyor.
10. Tek video: **Giderilmedi.** Sınırlılık olarak belirtilmiş, ancak çözülmemiş (Majör 1).

### Verdict

**Majör revizyon (Major revision)**

Bildiri dürüst çerçevelemesi, nedensellik iddiasından kaçınması ve doğrulanabilir sayılarıyla (EK D4) kongre bildirisi olarak kabul edilebilir bir çekirdeğe sahip. Ancak rastgele kolun test/doğrulama bölgesine 0,1–0,2 sn uzaklıkta kareler içermesi bildiride yok ve karşılaştırmayı asimetrik biçimde bozuyor; yöntem ayrıntıları ilk sürüme göre geriletilmiş; optimizer, etkin batch ve zaman bloklu bölme gibi doğrulanabilir olgular "doğrulanmadı" diye bırakılmış ya da yanlış yazılmış; ayrıca boş DISCUSSION başlığı ve zorunlu bölüm hiyerarşisi düzeltilmeli. Bu düzeltmeler çoğunlukla metin ve kayıt işi olduğundan gönderim öncesi yapılabilir; yeni deneyler (çoklu tohum, sınıf-eşitlenmiş kontrol, ikinci video) sonraki çalışmaya bırakılabilir.
