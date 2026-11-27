# 07 — Hakem 5 — Eleştirel Bilimsel Hakem

**Hakem kod adı:** `echo` · **Karar (simülasyon):** **Majör revizyon**
**Bildiri:** MEETCON_EGE_5_TAM_METIN_REVIZE.docx + MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx · **Tarih:** 05.11.2026

> ⚠️ **Bu bir hakem simülasyonudur, gerçek MEETCON-EGE kararı değildir.** Resmî kongre değerlendirmesi 1–3 gün içinde "kabul veya red" olarak bildirilir.

**Yöntem:** `paper-review` Skill'i. Hakem, ayrı bir `claude -p --model sonnet` süreci olarak çalıştırıldı ve diğer dört hakemin çıktısını görmedi. Şablon: `reviewer_alignment_forum.md (Skill'in eleştirel 'alignment-forum' şablonu)`. İzinler: yalnızca `arxiv_search.py` için Bash (`--allowedTools`); `--dangerously-skip-permissions` **kullanılmadı**. Rol, Skill'in kendi `build_prompt` işlevine eklenen rol talimatıyla verildi; Skill betiği tek ortak alan desteklediği için ince bir sarmalayıcı kullanıldı (`_paper_review_ham/` içinde ham çıktı). Hakeme verilen paket: revize tam metin + özet dosyası + doğrulanmış kongre kuralları + biçim ölçümleri + koordinatörün deney kayıtlarından doğruladığı olgular (EK D, bildiride bulunmadıkları açıkça belirtilerek) + önceki tur eleştiri listesi.

**Koordinatör doğrulama notları** (hakem metni değiştirilmedi; bu notlar yalnızca okuyucu içindir):
- Hakem 'sızıntı çıkarıldığında bile fark (1,99 yp) tek seed ve iyimser bootstrap ile ayırt edilemez' diyor. Bootstrap yalnızca **tam test kümesi** için yapıldı (GA [0,90; 4,42]); temizlenmiş 83 görüntülük alt küme için ayrı bir GA hesaplanmadı. 'Ayırt edilemez' ifadesi seed belirsizliği ölçülmediği için savunulabilir, ancak test örneklemesi açısından kanıtlanmış değildir.
- Hakemin 'etiket kaynağı farkı' gözlemi kayıtlarla destekleniyor: test etiketleri ve rastgele kol etiketleri aynı `testt3_veri` setinden, XAI etiketleri ise yeni etiketleme oturumundan geliyor (02 §3).

---

## Hakem raporu (değiştirilmemiş)

**SEED:** abfab7110ba9a99c89a76ec02365a2c5
**AXIS:** 3 — Weak baselines (zayıf/eşleşmemiş temel çizgiler)
**STANCE:** 1 — Maximally adversarial (sonuç, aksi ispatlanana dek artefakt varsayılır)

Not: arXiv taraması yapıldı; seçim-stratejisi karşılaştırmaları için doğrudan uygun bir karşı-sonuç çıkmadı (ilgili görünen biri video eylem tespitinde yarı-denetimli aktif öğrenme [2312.07169], diğeri 3B tespitte çeşitlilik tabanlı aktif öğrenme [2205.07708]). Bu yüzden bu yazılardan bildiri aleyhine ya da lehine bir bulgu çıkarmıyorum. Aşağıdaki eleştiriler bildirinin metnine ve EK'lere dayanır.

### Özet

Bildiri üç iddia taşıyor:
1. Kamera hareketi telafili, tıkama duyarlılığı tabanlı bir zamansal sıralama hattı uygulanmıştır.
2. 100 XAI kare eklenen YOLO11n, tabana göre +2,38 yp mAP50-95 almıştır.
3. Rastgele 100 etiketli kare ekleyen model +4,89 yp almış (XAI'den 2,51 yp yüksek) ve XAI kolunda taşıt mAP'i düşmüştür.

Yazarlar nedensel iddiadan kaçınıyor. Bu dürüstlük takdire değer, ancak bildirinin bir ana bulgusu yok. "XAI vs rastgele" karşılaştırması deneysel olarak anlamsız, çünkü iki kol hem havuz hem sınıf kompozisyonu hem de sahne açısından farklı. Üstelik EK D'ye göre rastgele kol, bildirinin açıklamadığı biçimde test ve doğrulama karelerinin yakın kopyalarını içeriyor. Sonuç olarak yayımlanan tek "bulgu" (rastgele > XAI, taşıtta düşüş) ya sızıntıyla şişmiş ya da XAI'nin zaten taşıtsız bir park sahnesinden seçilmesinin trivial sonucu.

### Majör sorunlar

**1. Rastgele kolda test/doğrulama yakın kopyaları açıklanmamış; bildirideki "sızıntı" analizi yanıltıcı biçimde yetersiz** `[Evidence — alternative explanations / Reproducibility]`
- **Önem:** Kritik. **Zamanlama:** Gönderim öncesi (bildiriye yazmak mümkün).
- **Nerede:** Metodoloji, "Duplicate Checks" paragrafı. Bildiri "no identical-file collision" diyor ve yakın kopyaları "olasılık" olarak bırakıyor. EK D2/D3 ise bunun gerçekleştiğini gösteriyor: 100 rastgele kareden 3'ü test bölgesinde (9480, 9780, 10020), 2'si doğrulama bölgesinde (8940, 9240). En yakın test karesine uzaklık 3–6 kare (0,1–0,2 s). Doğrulama komşuları 1 kare uzakta (korelasyon 0,92–0,96). Elemenin yalnızca SHA-256 ve birebir kare numarasıyla yapıldığı da EK D2'de.
- **Neden önemli:** Doğrulama kümesi best.pt seçiminde kullanıldı (rastgele kol için en iyi epoch 49, XAI için 37; EK D7). Yani rastgele model hem seçimde hem testte komşu kareleri eğitimde görmüş olabilir. Bu, "rastgele > XAI" farkının (özellikle taşıtta, 347 kutulu testte) bir kısmını doğrudan açıklayabilir. D5'te bu 17 test görüntüsü çıkarılınca fark 2,51'den 1,99 yp'ye iniyor; tamamen kaybolmuyor ama sızıntı-bağımsız ana kestirim 2,51 olarak sunulamaz.
- **Düzeltme:** D3 ve D5'in bildiriye alınması (kaç kare, hangi mesafe, sızıntı çıkarılmış sonuç). Sızıntısız yeniden eğitim yapılması veya rastgele havuzun zaman-bloklu bölgeye göre yeniden süzülmesi (±tampon).

**2. Bildirinin dürüstlük iddiası ile gerçek kayıtlar arasındaki tutarsızlık: hem fazla hem eksik beyan** `[Narrative — overclaiming / Reproducibility]`
- **Önem:** Önemli. **Zamanlama:** Gönderim öncesi.
- **Nerede:** (a) Bildiri "strict time-block holdout is not claimed" ve "frame index ranges not verified" diyor. EK D1'e göre zaman bloklu bölme gerçekten yapılmış (eğitim+havuz 0–8895, doğrulama 8904–9411, test 9420–10416, tampon ≈9 kare). Yazar elindeki kanıtı kullanmayıp güveni gereksiz düşürmüş. Ama bu tampon (0,3 s) bile yakın kopya riskine karşı çok kısa. (b) "Only confidence-eligible person detections contributed this score" ifadesi, EK D8'e göre yanlış: 344 uygun izin 25'i taşıt izi ve skorlanmış (düşük sıralanmış, medyan 0,068 vs 0,536). Doğru ifade "yalnızca insan izleri seçildi" olmalı. (c) Baz modelin optimizer'ı için "doğrulanmadı" deniyor; EK D7'ye göre üç modelin optimizer ve lr'si aynı (AdamW, 0,001667; fark yalnızca ilk 3 epoch bias warmup lr'si). (d) "effective nominal batch=2 with nbs=64" yanıltıcı: nbs=64 ile gradyan biriktirme 32, etkin batch 64. Bu, 100 → 200 görüntüde güncelleme sayısını ve dolayısıyla "eğitim süresi" karışıklığını doğrudan etkiliyor.
- **Neden önemli:** Okur hem gereksiz belirsizlik hem de gerçek yanlış bilgi (b, d) alıyor. Geri çekilen yöntem ayrıntıları (maske dolgu değeri 114, q formülü, D/O tanımları, ağırlıklı aralık çizelgeleme; EK D8) ilk sürümde vardı, revizede "doğrulanmadı" diye çıkarılmış. Doğrulanmış olgu elde varken bu bilgilerin çıkarılması tekrarlanabilirliği düşürüyor, dürüstlüğü artırmıyor.
- **Düzeltme:** D1, D7, D8 olgularının bildiriye yazılması; yanlış cümlelerin düzeltilmesi; skor tanımlarının geri konulması.

**3. XAI kolu aslında "sahne seçimi": farklı alan, taşıtsız kareler; "XAI" etkisi ile alan kayması ayrıştırılamıyor** `[Evidence — distinguishing test]`
- **Önem:** Kritik. **Zamanlama:** Yorum gönderim öncesi, deney sonrası.
- **Nerede:** Tablo 1, Tablo 3, Sonuç. EK D9: 100 XAI karesinin tamamı park/yürüyüş yolu/spor alanı sahnesi, taşıt görünmüyor; test ise taşıt yoğun yol sahnesi (347 kutu). EK D10: ilk eğitim 312 insan / 44 taşıt, doğrulama 72 / 189; bu dağılımlar bildiride yok.
- **Neden önemli:** Bildiri "sıfır taşıt etiketi görsel olarak taşıt olmadığını kanıtlamaz, doğrulanmadı" diyor (Majör: "complete visual audit not available"). Oysa koordinatörün kontrolü taşıtların gerçekten olmadığını gösteriyor; bildiri bunu bilinmeyen olarak bırakıyor. Daha önemlisi: taşıt mAP'inin düşmesi XAI skorunun bir özelliği değil, taşıtsız verinin beklenen sonucu; hiçbir şey XAI sıralamasını bu sonuçtan ayırt etmiyor. Bildiri "most concrete class-level finding" diye bunu öne çıkarıyor, bu da gerçekte kompozisyon etkisinin yeniden keşfi. Ayrıca mevcut bulguda "XAI" kelimesi geri kalan deneyle gereğinden fazla ilişkilendiriliyor: başlık ve anahtar kelimeler XAI'yi taşıyor, ama sıralama kriterini rastgele/uniform bir zaman sıralamasıyla (aynı havuzdan) karşılaştıran hiçbir deney yok.
- **Düzeltme:** Aynı 900 kare havuzundan rastgele, düzgün zaman aralıklı (uniform stride) ve belirsizlik (düşük güven/entropi) örneklemesiyle 100'er kare seçip aynı protokolle eğitmek; sınıf ve sahne dengelenmiş karşılaştırma. Aksi halde başlıktan "XAI frame selection" iddiası kaldırılmalı.

**4. İstatistiksel belirsizlik yok; fark gürültü düzeyinde olabilir ve rapor edilen sayılar tek seed** `[Evidence — statistical rigor]`
- **Önem:** Önemli. **Zamanlama:** Kısmen öncesi (bootstrap), kısmen sonrası (çoklu seed).
- **Nerede:** Tablo 2–3, "No multiple-seed distributions, confidence intervals..." cümlesi. Test: 103 insan kutusu / 35 görüntü, 347 taşıt kutusu / 70 görüntü; ardışık kareler güçlü korelasyonlu.
- **Neden önemli:** EK D6 bootstrap'ı (yalnızca test örnekleme belirsizliği, seed ve eğitim varyansı dahil değil, korelasyon nedeniyle iyimser): Rastgele−XAI genel [0,90; 4,42], insan [−2,31; 3,46], taşıt [2,64; 7,00]. Yani genel farkın GA'sı bile iyimser ve seed varyansı eklenmeden 0'a yakın. 100 görüntülük eğitim kümesi ve batch 2'de seed-to-seed mAP50-95 oynaması yüzlerce kutuluk bir testte 2 yp'yi kolayca aşar. Epoch 37/39/49 farkı da erken durma/seçim gürültüsünün büyük olduğunu gösteriyor. "Observed differences should not be described as statistically established" cümlesi doğru, ama rakamlar Tablo ve Özet'te yine de tek sayı olarak sıralanmış.
- **Düzeltme:** En az 3–5 seed (veya bootstrap + seed raporu); eşleştirilmiş görüntü bootstrap GA'larının bildiriye alınması.

**5. 8×8 tıkama haritalarının gerçek bilgi taşıdığına dair kanıt yok; TV tanılaması döngüsel** `[Evidence — distinguishing test / ablations]`
- **Önem:** Önemli. **Zamanlama:** Sonrası.
- **Nerede:** Metodoloji, "exploratory diagnostic" paragrafı; Şekil 1; EK D12 (insan kutuları görüntü alanının ≈%0,04'ü).
- **Neden önemli:** Nesne bu kadar küçükken 8×8 ızgara hücresi birkaç piksel; duyarlılık haritası ağırlıklı olarak tespit güveni gürültüsünü ölçüyor olabilir. D skoru homografi hatası, hareket bulanıklığı ve eşleşme IoU'sundan ayırt edilemez (yüksek sürüklenme grubunda ort. IoU 0,609 vs 0,695, yani hizalama hatası alternatif açıklama). Homografi ve XAI bileşenleri ayrı ablasyonla incelenmemiş; "bileşen X işi yapıyor mu" sorusu hiç test edilmemiş. S = 0,7·rank(D) + 0,3·rank(O) ağırlıkları keyfi.
- **Düzeltme:** Basit kontrol: skoru rastgele permütle/şiddeti gürültü ile değiştir; D yerine tespit güveni farkı ya da basit kutu-kayma (box jitter) ile sırala. D'nin ya da homografisiz varyantın seçilen karelerin kalitesini değiştirip değiştirmediğini göster.

**6. Baseline'lar zayıf ve eşleşmemiş (kırmızı takım ekseni)** `[Evidence — baselines]`
- **Önem:** Kritik. **Zamanlama:** Sonrası (yeni deney), ancak mevcut sınırlama metni öncesinde güçlendirilmeli.
- **Nerede:** Tablo 1–2, Giriş ("three completed conditions"), Metodoloji "random experiment".
- **Neden önemli:** (i) "Rastgele" kol bir temel çizgi değil: XAI'nin kullandığı 900 karelik etiketsiz havuzdan değil, önceden etiketlenmiş 861 adaylık, aynı videonun kareleri olan ve test bölgesine zaman olarak yakın alanları da kapsayan bir koleksiyondan çekilmiş. Bu, XAI'ye karşı değil ona karşı hile gibi iş görüyor: rastgele kol, taşıt içeren ve test sahnesine benzeyen kareleri bol bulunduran bir havuzdan geliyor (D2/D9). (ii) Hiçbir güçlü seçim yöntemi yok: aynı havuzdan rastgele, düzgün zaman aralıklı örnekleme, belirsizlik/entropi, çeşitlilik (core-set; bildirinin kendi atıf yaptığı Sener & Savarese 2018) veya Yamani vd. 2024 tarzı sınıf-çeşitli belirsizlik. Bildiri Bengar vd. 2019'u "yeniden üretmiyoruz" diyerek geçiyor; yani literatürdeki en yakın video aktif öğrenme yaklaşımı baseline olarak yok. (iii) Yine de, tek başına 100 kareyi 200'e çıkarmak mAP'i zaten artırır (+2,38/+4,89): "ek veri iyidir" dışında bir bilgi yok. (iv) Taban modelin "değişmeden 66,79" olduğu D4'te doğrulanmış; bildiri bunu bilmeden "tam eşleşmiş yeniden değerlendirme değil" diye hedge ediyor, yani elindeki eşleşmeyi göstermiyor. (v) Tasarım, XAI kolunda manuel etiketleme, rastgele kolda önceden etiketli veri kullanıyor; etiket kalitesi/insan-etiketleyici farklılığı da eşleşmemiş.
- **Düzeltme:** Aynı havuzdan (900 kare, aynı bölge) rastgele, uniform ve belirsizlik tabanlı üç kolu aynı etiketleme prosedürüyle eklemek; sınıf dağılımı eşitlenmiş bir kol (stratified) eklemek; en az bir yayımlanmış aktif öğrenme yöntemini (ör. core-set) çalıştırmak. Bunlar olmadan "XAI vs rastgele" tablosu başlığa değil, yalnızca betimsel bir not olarak kalabilir.

### Minör sorunlar

- **Başlık ve anahtar kelimeler** ("XAI frame selection") bildirinin kendi sınırlamalarıyla çelişiyor; "pilot" yeterli bir güvenlik ağı değil. Başlığa "descriptive" ya da "negative/null result" benzeri açıklık eklenmeli.
- **Özet (EN 289 kelime):** 300 sınırına çok yakın; hakem yorumu uyarınca azaltılırsa kritik uyarılar (sızıntı, taşıtsız XAI kareleri) yer bulabilir.
- **Anlatım:** Kısaca "decline of vehicle mAP50–95 ... 67.16% → 63.91%" cümlesi Sonuç'ta en önemli bulgu gibi sunulmuş. Bu, kompozisyonun beklenen sonucu; ifade değiştirilmeli.
- **Tablo 2'de** hassasiyet/duyarlılık (precision/recall) iki sınıf için tek operasyon noktasında; F1 veya PR eğrileri yok.
- **"Overall mAP, iki sınıfın ağırlıksız ortalaması"** doğru bir not, ama test 103 insan / 347 taşıt; frekans ağırlıklı sonuç da raporlanmalı.
- **Şekil 1:** Panel etiketleri Türkçe karaktersiz ("YUKSEK | ONCEKI", EK C) ve İngilizce bildiriye yabancı; tek örnek, rastgele seçim değil. Rastgele örnekli (random sampled) bir galeri verilmeli.
- **Başlık yapısı:** "DISCUSSION" altında içerik yok, doğrudan "SONUÇ / CONCLUSION" geliyor; EGE kuralları (ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA) açısından tutarsız.
- **Kaynakça:** Adebayo vd. 2018'de üçüncü yazar "Muelly, M." olmalı (EK C). Ultralytics YOLO11 kaydı yazılım atfı olarak zayıf; sürüm ve commit belirtilmeli.
- **NMS tekrar testi çıktıları** diske kaydedilmemiş (plots=False; EK D11): kanıt izi yok. Rastgele modelin uyarılı ilk değeri (≈0,6932) için kayıt bulunamadı, ancak bildiri bu sayıyı yine de metne yazıyor.
- **Metin-içi iç tutarsızlık:** "approximately 900 candidate frames ... the pool comprised 900 images extracted separately" ile 10.416 kare ve 29,97 fps (≈347,5 s) hesabı gereksiz ayrıntı olarak yer kaplıyor; asıl gerekli olan bölme aralıkları (D1) yok.
- **Gizlilik/izin:** Kaynak video için yayın izni belirsiz olduğu belirtilmiş; bu dürüst ama kongre sunumunda görüntü kullanılacaksa çözülmeli.

### Önceki eleştirilerin durumu

1. **XAI seçimi rastgeleyle karşılaştırılmamıştı:** Kısmen giderildi. Bir rastgele kol eklendi ama farklı havuzdan, sızıntılı ve sınıf-eşleşmemiş (Majör 1, 3, 6).
2. **Taban ve XAI farklı optimizer:** Kısmen giderildi. Bildiri "doğrulanmadı" diyor; EK D7'ye göre optimizer aynı. Düzeltme metne geçmeli. Etkin batch (64) hâlâ yanlış anlatılıyor.
3. **Tek seed:** Giderilmedi. Sınırlama olarak itiraf edilmiş, deneysel olarak ele alınmamış (Majör 4).
4. **Taşıt sınıfında düşüş:** Kısmen giderildi. Raporlanıyor ve XAI'nin taşıtsız oluşuyla ilişkilendiriliyor, ancak bulgu yanlışlıkla ana sonuç olarak sunulmuş (Majör 3).
5. **XAI karelerinde taşıt yok:** Kısmen giderildi. Sayı raporlanıyor ama "görsel olarak doğrulanmadı" deniyor; EK D9 olguyu doğruluyor ve bildiri bunu kullanmıyor.
6. **TV tanılaması döngüsel:** Kısmen giderildi. Döngüsellik bildirimde kabul edilmiş, ancak çözülmemiş ve alternatif (hizalama hatası) açıklaması dışlanmamış (Majör 5). D12 değerleri doğru.
7. **Literatür/teknik açıklama eksik:** Kısmen giderildi. Literatür genişlemiş, ama kritik yöntem ayrıntıları (D8) revizede kaldırılmış; yani teknik açıklama geriledi.
8. **Eğitim/test sızıntısı:** Giderilmedi, hatta gizlendi. Yalnızca SHA-256 ile "kopya yok" deniyor; EK D3'teki yakın kopyalar açıklanmamış (Majör 1).
9. **Abartılı bilimsel iddialar:** Giderildi (büyük ölçüde). İddialar hedge edilmiş. Ancak başlık/anahtar kelimelerdeki "XAI frame selection" ve Sonuç'taki vurgu hâlâ fazla.
10. **Tek video:** Giderilmedi; bir sınırlama olarak açıkça yazılmış ancak çözülmemiş.

### Verdict

**Majör revizyon (Major revision)**

Bildiri bir kongre sunumu için dürüst ve temkinli bir dille yazılmış; fakat tek "bulgusu" olan rastgele kol, XAI koluna karşı geçerli bir temel çizgi değil: farklı havuzdan, sınıf ve sahne bakımından eşleşmemiş ve EK D3'e göre test/doğrulama karelerine 3–6 kare yakın kopyalar içeriyor, bunlar bildiride yok. Sızıntı çıkarıldığında bile fark (1,99 yp) tek seed ve iyimser bootstrap GA'sıyla (0,90–4,42) ayırt edilemez ve hiçbir deney XAI sıralamasını rastgele/uniform/belirsizlik seçiminden ayırmıyor. Gönderim öncesi yapılabilecekler: D1, D3, D5, D6, D7, D8, D9, D10'u bildiriye eklemek ve yanlış ifadeleri düzeltmek. Başlıktaki iddia, aynı havuzdan eşleşmiş temel çizgiler ve çoklu seed ile desteklenene kadar betimsel sonuçla sınırlı tutulmalı.
