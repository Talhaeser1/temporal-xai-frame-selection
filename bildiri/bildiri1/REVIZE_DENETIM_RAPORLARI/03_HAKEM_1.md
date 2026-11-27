# 03 — Hakem 1 — Bilgisayarlı Görü ve XAI

**Hakem kod adı:** `alfa` · **Karar (simülasyon):** **Majör revizyon**
**Bildiri:** MEETCON_EGE_5_TAM_METIN_REVIZE.docx + MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx · **Tarih:** 05.11.2026

> ⚠️ **Bu bir hakem simülasyonudur, gerçek MEETCON-EGE kararı değildir.** Resmî kongre değerlendirmesi 1–3 gün içinde "kabul veya red" olarak bildirilir.

**Yöntem:** `paper-review` Skill'i. Hakem, ayrı bir `claude -p --model sonnet` süreci olarak çalıştırıldı ve diğer dört hakemin çıktısını görmedi. Şablon: `reviewer.md (standart)`. İzinler: yalnızca `arxiv_search.py` için Bash (`--allowedTools`); `--dangerously-skip-permissions` **kullanılmadı**. Rol, Skill'in kendi `build_prompt` işlevine eklenen rol talimatıyla verildi; Skill betiği tek ortak alan desteklediği için ince bir sarmalayıcı kullanıldı (`_paper_review_ham/` içinde ham çıktı). Hakeme verilen paket: revize tam metin + özet dosyası + doğrulanmış kongre kuralları + biçim ölçümleri + koordinatörün deney kayıtlarından doğruladığı olgular (EK D, bildiride bulunmadıkları açıkça belirtilerek) + önceki tur eleştiri listesi.

**Koordinatör doğrulama notları** (hakem metni değiştirilmedi; bu notlar yalnızca okuyucu içindir):
- Hakemin 'insan kutuları ≈30×30 piksel, 8×8 hücre 3–4 piksel' hesabı kendi yaklaşık hesabıdır (EK D12'deki ≈%0,04 alan oranı ve 1920 px genişlikten). Genişletilmiş kırpma nedeniyle gerçek hücre boyutu daha büyük olabilir; hakem bunu belirtmiş.
- Hakemin 'Gerçek bir tartışma bölümü yok' gözlemi PDF'te doğrulandı (s. 7: DISCUSSION başlığı boş).

---

## Hakem raporu (değiştirilmemiş)

SEED: a4304bb7af16448b3eaae6cf0eba68d7

```
LENS: Claim-vs-evidence alignment (0xa4 = 164; 164 mod 6 = 2)
STANCE: Skeptical-but-fair (0x30 = 48; 48 mod 3 = 0)
```

**Hakem:** alfa, Hakem 1 (Bilgisayarlı Görü ve XAI)

### Özet

Bildiri, tek bir drone videosunda (≈5 dk 48 sn, 10.416 kare) insan ve taşıt tespiti için YOLO11n eğitim karesi seçimini inceliyor. İlk 100 görüntülük bir taban model kuruluyor. Ardından 900 adaylık havuzda ORB+RANSAC homografisiyle kamera hareketi telafi ediliyor. Eşleşen insan tespitleri için 8×8 örtme duyarlılığı haritaları çıkarılıyor. D (sürüklenme) ve O (nesne dışı duyarlılık) sıralamasıyla 100 kare seçilip elle etiketleniyor (529 insan, 0 taşıt). Karşılaştırma kolu olarak, mevcut etiketli bir koleksiyondan seed=42 ile 100 rastgele kare ekleniyor (374 insan, 38 taşıt). Aynı 100 görüntülük testte genel mAP50-95 değerleri şöyle: taban 66,79, XAI 69,17, rastgele 71,68. Yazarlar farkın seçim yöntemine atfedilemeyeceğini açıkça söylüyor. Bildiri dürüst ve temkinli yazılmış. Ancak başlık ve çerçeve, kanıtın desteklemediği bir "XAI kare seçimi" katkısı ima ediyor. Sonuç bölümü de nedensel okunmaya açık bir "en somut bulgu" öne çıkarıyor. Ayrıca bildirideki "doğrulanmadı" ifadelerinin birkaçı, kayıtlar incelendiğinde yanlış yönde ya da eksik çıkıyor. Bunların en önemlisi rastgele kolun sızıntı riski.

### Majör sorunlar

**1. Başlık ve sonuç, kanıtın desteklemediği bir "XAI seçimi" katkısı ima ediyor; "en somut bulgu" ise nedensel okunuyor (iddia–kanıt uyumu).**
- **Önem:** Kritik. **Zamanlama:** Gönderim öncesi (metin düzeltmesi, ek deney gerekmez).
- **Sorun:** Çalışmanın tek ölçülen değişkeni "iki farklı 100'lük ek kümenin" sonucudur. XAI kolu ile rastgele kol farklı havuzlardan geliyor: 900 karelik video havuzu ile 1.142 görüntülük etiketli koleksiyon. Sınıf bileşimleri de farklı. Başlıktaki "Temporal XAI Frame Selection" ve yöntem bölümünün ayrıntısı, seçim kuralının ölçülmüş bir etkisi varmış izlenimi veriyor.
- **Nerede:** Başlık. Sonuç bölümünün son cümleleri: "the most concrete class-level finding … is the decline of vehicle mAP50–95 under the person-only annotated XAI addition (67.16% … to 63.91%) and its absence in the mixed-class random addition".
- **Neden önemli:** Bu cümle, yazarların kendi "nedeni kanıtlanamaz" uyarısına rağmen XAI seçiminden taşıt düşüşüne giden nedensel bir okuma öneriyor. EK D9'a göre XAI karelerinin tamamı park, yürüyüş yolu ve spor alanı sahnesi. Test ise taşıt yoğun bir yol sahnesi (347 taşıt kutusu). Bu durumda taşıt farkı büyük olasılıkla alan/sahne ve etiket sınıfı kayması etkisidir. XAI seçim kuralının bir özelliği olduğu gösterilmemiştir. Rastgele kol da XAI'nin ürettiği sıralamayla değil, tamamen farklı bir kaynaktan geliyor. Bu yüzden iki kolun farkı, "XAI mi rastgele mi" sorusuna hiçbir bilgi vermiyor.
- **Çözüm:** (a) Başlığı ve anahtar kelimeleri "iş akışının uygulanması ve iki farklı ek kümenin tanımlayıcı karşılaştırması" olarak yeniden çerçeveleyin. (b) Sonuç bölümündeki "en somut bulgu" cümlesini kaldırın veya "sahne ve sınıf dağılımı farkıyla tamamen karışık gözlem" olarak yeniden yazın. (c) Asıl soru için aynı 900 karelik havuzdan seed'li rastgele ve ardışık-aralıklı kontrol kolları ekleyin. Bu, kabul sonrası ek çalışma olabilir.

**2. Rastgele kolda doğrulama/test bölgesine yakın kareler var; bildiri sızıntı riskini yanlış kolda arıyor ve iki kolun farkını şişiriyor.**
- **Önem:** Kritik. **Zamanlama:** Gönderim öncesi (açıklama ve duyarlılık analizinin eklenmesi); düzeltilmiş deney sonrası.
- **Sorun:** Bildiri "zaman mesafesi bilinmiyor, sızıntı mümkün" diyor. Bu, XAI havuzuna dair bir belirsizlik olarak yazılmış. Kayıtlar ise (EK D3) rastgele eklenen 100 karenin 3'ünün test zaman bölgesinde (kare 9480, 9780, 10020), 2'sinin doğrulama bölgesinde (8940, 9240) olduğunu gösteriyor. Test karelerine uzaklıkları 3–6 kare (0,1–0,2 sn). Aynı sahne ve aynı taşıtlar görünüyor. Gri ölçekli korelasyon 0,77–0,82. Doğrulama komşuları 1 kare uzakta (0,92–0,96). Doğrulama kümesi `best.pt` seçiminde kullanıldı. XAI kolunda böyle bir yakınlık yok (D3). Eleme yalnızca birebir SHA-256 ve aynı kare numarasına dayanıyor (D2).
- **Nerede:** Methodology › "Video, Data Splits and Duplicate Checks". Ayrıca "the random experiment was drawn from a separate 1,142-image annotated collection" ifadesi.
- **Neden önemli:** Bildiri rastgele kolun aynı videodan geldiğini söylemiyor; "separate" kelimesi aksini düşündürüyor. Rastgele kolun (özellikle taşıt) avantajı kısmen test ve doğrulama sızıntısı olabilir. Başlıkta ve özette tek sayı olarak verilen "2,51 yp" farkı bu nedenle kirli. Koordinatörün duyarlılık analizinde (D5) yakın 17 görüntü çıkarılınca fark 1,99 yp'ye düşüyor. Taşıt farkı 4,72 yp iken sızıntısız alt kümede yaklaşık 4,71 yp (66,14−61,43); bu fark büyük ölçüde korunuyor. Dolayısıyla sızıntı farkı tek başına açıklamıyor ama azaltıyor.
- **Çözüm:** Rastgele kolun aynı videodan olduğunu açıkça yazın. Test ve doğrulama zaman bölgelerine ±N kare yakın adayları dışlayarak rastgele seçimi yenileyin; bu mümkün değilse D5 benzeri duyarlılık analizini bildiriye ekleyin. Kare indeksleri ve zaman tamponunu (0,3 sn) raporlayın. Bildirideki "kesin zaman bloklu holdout iddia edilmiyor" ifadesi, bölmenin aslında zaman bloklu olduğu ve doğrulandığı gerçeğiyle (D1) değiştirilmeli.

**3. Seçim yönteminin teknik tanımı tekrar üretilemez; ayrıca tarif gerçek boru hattıyla çelişiyor.**
- **Önem:** Kritik (tekrar üretilebilirlik). **Zamanlama:** Gönderim öncesi (metin); kod/veri paylaşımı kabul sonrası olabilir.
- **Sorun:** D ve O için formül verilmemiş. D "mutlak farkın özeti", O "nesne dışı göreli duyarlılık" olarak tarif ediliyor. Maske dolgu değeri, kırpma genişletme oranı, homografi inlier eşikleri, hedef skor (güven mü, nesnellik mi, sınıf skoru mu) ve "ardışık/komşu" karelerin zaman aralığı belirtilmemiş. Metin bunları "betikten çıkarılmalı" diye bırakıyor. EK D8'e göre bu ayrıntılar (dolgu 114, q = max[0,(c0−cmask)/max(c0,0,01)], D'nin genişletilmiş bölgede ortalaması, O'nun sıkı kutu dışı pay olması, rank = havuz içi yüzdelik) bildirinin ilk sürümünde vardı. Revizyonda "doğrulanmadı" diye çıkarılmış. Bu bir geriye gidiştir.
- **Çelişki:** "only confidence-eligible person detections contributed this score; the pipeline therefore did not implement uncertainty sampling" cümlesi kayıtlarla (D8) örtüşmüyor. 344 uygun izin 25'i taşıt; taşıt izleri de skorlanmış, düşük sıralanmış (medyan skor 0,068, insanda 0,536). Yani "taşıt yok" sonucu, yalnızca güven kapısının değil, skor tasarımının da bir sonucu. Huni (900→499→344→160→100) bildiride yok.
- **Neden önemli:** Okuyucu yöntemi yeniden uygulayamaz ve taşıt sıfırının nedenini yanlış (yalnızca "güven kapısı") yorumlayabilir.
- **Çözüm:** Formülleri, parametreleri ve huniyi bir ek tablo/ek metinde verin. İlk sürümdeki ayrıntıları geri koyun; kayıtlardan doğrulandıkları için gerekçe kalmadı. Kod ve seçim CSV'lerini bir depoda paylaşın.

**4. Perturbasyon haritasının geçerliliği ve ölçeği hiç gösterilmemiş; D/O skoru ile "yararlı kare" arasında bağ yok.**
- **Önem:** Önemli. **Zamanlama:** Büyük kısmı kabul sonrası; metin düzeltmesi öncesi.
- **Sorun:** İnsan kutuları görüntü alanının yaklaşık %0,04'ü kadar (D12). Bu, 1920 piksel genişlikte kabaca 30×30 piksel mertebesi (yaklaşık, benim hesabımdır). 8×8 ızgara bu durumda 3–4 piksellik hücreler anlamına geliyor. Nesne çevresi genişletildiği için bu rakam değişebilir ama yine de dar bir ölçek. Bu çözünürlükte sensitivite, tespit skorundaki gürültüye ve model basamaklarına açıktır. Bildiri bunu tartışmıyor.
- **Eşleştirme:** Güven ≥0,80 kapısı modelin zaten emin olduğu kolay örnekleri seçiyor; hatalı veya belirsiz örnekler elenir. Bu, bilgilendirici örnek aramak için tersi bir filtre. Küçük nesnelerde homografi sonrası kutu IoU ≥0,35 eşiği, birkaç piksellik hizalama hatasında bile eşleşmeyi bozar. Bildiri eşiğin etkisini ölçmediğini söylüyor ama ablasyon da yok.
- **Eksik kanıt:** D/O skoru yüksek karelerin taban modelin gerçek hata oranıyla veya sonraki iyileşmeyle ilişkili olduğuna dair hiçbir veri yok. Adebayo et al. (2018) bildirinin kendi alıntısı. Kendi "ağırlık rastgeleleştirme / hata korelasyonu yapılmadı" itirafı, XAI'nin neden gerektiğini yanıtsız bırakıyor.
- **Çözüm:** Homografili/homografisiz ve D'li/D'siz basit bir ablasyon (ör. rastgele skor veya yalnızca bbox hareketine dayalı sıralama); hatalı tespitlerle D/O korelasyonu; ızgara boyutu duyarlılığı; hücre başına piksel sayısının raporlanması.

**5. TV tanılaması döngüsel ve Şekil 1 bir doğrulama olarak okunabilir.**
- **Önem:** Önemli. **Zamanlama:** Gönderim öncesi (başlık/alt yazı); bağımsız doğrulama sonrası.
- **Sorun:** Yüksek ve düşük sürüklenme grupları D ile ilişkili bir skorla oluşturulduğu için TV farkı (0,279 ve 0,153; 10/10 çift) beklenen bir sonuçtur. Ortalama IoU da gruplar arasında farklı (0,609 ve 0,695). Yani fark hizalama hatasını yansıtıyor olabilir. Yazarlar bunu kabul ediyor. Buna rağmen Şekil 1 bu tanılamanın tek görsel kanıtı olarak sunuluyor ve yöntem bölümünün ortasında duruyor.
- **Şekil 1 (EK C):** Panel etiketleri Türkçe karaktersiz ("YUKSEK | ONCEKI", "DUSUK"). Tek örnek çiftler (TV 0,296 / 0,135) gösteriliyor. Ölçek çubuğu, hücre boyutu, nesne piksel boyutu ve renk skalası belirtilmemiş.
- **Çözüm:** Şekle "yalnızca örnek; doğrulama değildir" uyarısını ekleyin (alt yazıda kısmen var). Etiketleri düzeltin; piksel ölçeği ve renk çubuğu ekleyin. Başarı/başarısızlık örnekleri (en kötü hizalanan çiftler) de gösterin.

**6. Eğitim protokolü anlatımı yanlış ya da eksik: bildiri doğrulanmış bilgileri "doğrulanmadı" diye bırakıyor ve iki ayrıntıyı yanlış veriyor.**
- **Önem:** Önemli. **Zamanlama:** Gönderim öncesi.
- **Sorun 1 (optimizer):** Bildiri tabanın optimizer'ını "doğrulanmadı" diyor. Kayıtlar (D7) üç modelde de AdamW ve lr0=0,001667 olduğunu gösteriyor. Tek fark ilk 3 epoch'taki `warmup_bias_lr` (0,0 ve 0,1). Bu, önceki turdaki "farklı optimizer" eleştirisini (EK E-2) büyük ölçüde çürütüyor. Bildiri bunu sonuçlandırabilirdi.
- **Sorun 2 (taban):** Bildiri tabanın NMS tekrarında yeniden ölçülmediğini söylüyor ve 2,38 / 4,89 yp farklarını "tam eşleşmemiş" sayıyor. Koordinatör taban modeli aynı protokolle yeniden değerlendirdi: 66,79, değişmedi (D4). Bu nedenle bu çekince kaldırılabilir.
- **Sorun 3 (batch):** "effective nominal batch=2 with nbs=64" ifadesi yanıltıcı. Kayıtlarda gradyan birikimi 32; etkin batch 64 (D7). Batch 2 yalnızca fiziksel batch.
- **Sorun 4 (yakınsama):** Üç model de 50 epoch'un tamamını koştu; erken durma tetiklenmedi. En iyi epoch: taban 39, XAI 37, rastgele 49 (D7). Rastgele modelin en iyi epoch'u son epoch'a çok yakın; eğitim bitmemiş olabilir. 200'lük modeller epoch başına iki kat adım atıyor, yani toplam optimizasyon adımı tabana göre iki kat (taban-200 farkı sayısı bu nedenle de karışıyor). Bu, bildiride yalnızca "training-set size changes … optimization steps" diye geçiyor.
- **Çözüm:** Optimizer eşitliğini ve gerçek etkin batch'i yazın. Taban yeniden ölçümünü bildirin. Eğitim eğrilerini veya en iyi epoch'ları raporlayın. Mümkünse adım sayısını eşitleyin veya epoch'u artırın.

**7. İstatistiksel belirsizlik raporlanmamış; 2–3 puanlık farklar yorumlanabilir olmaktan uzak, oysa bir kısmı kolayca hesaplanabilir.**
- **Önem:** Önemli. **Zamanlama:** Büyük kısmı gönderim öncesi (bootstrap ucuz); çoklu seed sonrası.
- **Sorun:** Tek seed, tek video, aralıksız ardışık kareler. Bildiri "güven aralığı yok" diyor ama görüntü düzeyinde eşleştirilmiş bootstrap ucuzdur. Koordinatör bunu yaptı (D6): rastgele−XAI genel [0,90; 4,42], insan [−2,31; 3,46], taşıt [2,64; 7,00]; XAI−taban taşıt [−5,23; −1,47]. Bu aralıklar yalnızca test örneklemesini kapsıyor, eğitim seed'ini değil, ve ardışık kareler korele olduğu için iyimser. Yani sonuç "istatistiksel olarak kanıtlanmadı" diyen bildiriden daha ayrıntılı bir resim sunuyor.
- **Ek:** Genel mAP50-95 sınıf ortalaması; insan sınıfı yalnızca 103 kutu / 35 görüntü ile testin yarısı ağırlığında. Precision/recall işlem noktasında rapor edilmiş (Tablo 2); sınıf bazında P/R sonradan veriliyor ve zıt yönler gösteriyor (ör. XAI taşıtta P 97,0 / R 83,1; rastgele P 89,8 / R 96,0).
- **Çözüm:** Eşleştirilmiş bootstrap (uyarıyla) bildirilsin. Mümkünse ≥3 seed. Genel metrik yerine sınıf bazlı sonuçlar öne alınsın.

**8. Kayıt tutma ve denetlenebilirlik eksik; kod, veri ve video izni belirsiz.**
- **Önem:** Önemli. **Zamanlama:** Gönderim öncesi (beyan); paylaşım kabul sonrası olabilir.
- **Sorun:** Kod, seçim CSV'si, etiketler ve veri için erişim bilgisi yok. NMS tekrar testinin çıktı klasörleri boş (plots=False; yalnızca konsol; D11). Rastgele modelin uyarılı ilk değeri (≈0,6932) için kayıt bulunamadı. Bildiri bu rakamı metinde veriyor ama kanıtlanamıyor. Videonun yayım izni ve etik durumu bilinmiyor (bildiri bunu açıkça yazıyor). Bu dürüst bir beyan ama kongre bildirisi için bile açık bir sınırlama.
- **Çözüm:** Ham değerlendirme çıktılarını (JSON/CSV) kaydedin ve ek olarak yayımlayın. Kanıtlanamayan ≈0,6932 değerini çıkarın veya "kayıt yok" notu ekleyin. Veri/kod erişim bölümü ekleyin.

### Minör sorunlar

- Bildiri EK C'ye göre ABSTRACT bölümü ayrı; ancak "DISCUSSION" başlığının altında hiç paragraf yok ve hemen "SONUÇ / CONCLUSION" geliyor. Gerçek bir tartışma bölümü yok. Bulgular, sınırlamalar ve olası mekanizmalar (domain/sınıf kayması) ayrı bir tartışmada toplanmalı.
- Bildiri "Research Integrity, Privacy and Label Completeness" başlığını Background and Related Work içine koymuş; bu bölüm literatür değil, sınırlamalar ve beyan içeriyor. Başka bir yere taşınmalı.
- İlgili çalışma kapsamı dar: aktif öğrenme (Settles, Sener & Savarese, Yamani, Bengar), RISE/D-RISE, Grad-CAM var. Ancak nesne tespiti için yerelleştirme farkındalıklı aktif öğrenme ve video tabanlı kare seçimi ile gerçek (tracking/uyum tabanlı) baseline'lar ve D-RISE'ın kendisi açıklama yöntemi olarak denenmemiş. Yöntemin neden D-RISE yerine özel bir 8×8 ızgara olduğu gerekçelendirilmemiş.
- Adebayo et al. (2018) kaynakçada üçüncü yazar "Muelly, J." olarak yazılmış; doğrusu "Muelly, M." (EK C).
- "Both 200-image models … without NMS timeout warnings" ifadesi özet ve gövdede tekrar ediyor; özette sonuç sayıları ağır. Özet 289 kelime (EN) ve 252 (TR); 200–300 kuralı içinde.
- Kısaltmalar (D, O, S, TV) ilk kullanımda tanımlı olmalı; S formülünde "rank" tanımı (yüzdelik mi, sıra mı) belirtilmemiş.
- Tablo 2'de Precision/Recall hangi güven eşiğinde (en iyi F1 mi?) hesaplandığı yazılmamış.
- Video kare hızı ve kare sayısı tutarlı (10.416 / 29,97 ≈ 347,5 sn); yine de "5 dk 48 sn" (348 sn) ile uyumlu olduğu tek cümlede söylenebilir.
- Şekil 1 alt yazısı 10 pt, tablolar 9 pt; kongre kuralları buna izin veriyor (EK B).
- Kongre kurallarına göre başlık biçimi ve bölüm adları (ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA) bulunuyor; DISCUSSION boş başlığı kaldırılmalı.

### Önceki eleştirilerin durumu

1. **XAI, rastgele seçimle karşılaştırılmamıştı:** Kısmen giderildi. Rastgele kol eklendi ama farklı havuzdan, aynı videoya ait olduğu belirtilmeden ve test/doğrulamaya yakın karelerle (D3); eşleşmiş bir karşılaştırma değil.
2. **Taban ve XAI farklı optimizer:** Kısmen giderildi. Bildiri "doğrulanmadı" diyor; kayıtlar (D7) optimizer ve lr'nin aynı olduğunu gösteriyor. Bildirinin bunu açıkça yazması gerekiyor.
3. **Tek seed:** Giderilmedi. Yalnızca sınırlama olarak beyan edilmiş.
4. **Taşıt sınıfında düşüş:** Kısmen giderildi. Raporlanmış ve yorumlanmış, ancak neden (sahnede taşıt yok, D9) doğrulanmamış bırakılmış.
5. **XAI karelerinde taşıt yok:** Kısmen giderildi. Açıkça belirtilmiş; "görsel denetim yok" diyor, oysa denetim yapılmış (D9). Skor tasarımı etkisi de eksik (D8).
6. **TV tanılaması döngüsel:** Kısmen giderildi. Döngüsellik kabul edilmiş, düzeltilmemiş; Şekil 1 hâlâ tek kanıt.
7. **Literatür ve teknik açıklama eksik:** Giderilmedi / geriledi. Literatür genişlemiş ama D/O/maske ayrıntıları ilk sürümden çıkarılmış (D8).
8. **Eğitim/test sızıntısı:** Giderilmedi. Bildiri yanlış kolda belirsizlik bildiriyor; gerçek yakınlık rastgele kolda (D3); zaman bloklu bölme bildirilmemiş (D1).
9. **Abartılı iddialar:** Büyük ölçüde giderildi, ancak başlıktaki "XAI Frame Selection" ve sonuçtaki "en somut bulgu" cümlesi hâlâ abartı riski taşıyor.
10. **Tek video:** Giderilmedi. Yalnızca beyan edilmiş; çözülmesi bu bildiri kapsamında beklenmiyor.

### Verdict

**Majör revizyon (Major revision)**

Bildiri dürüst ve temkinli yazılmış ve rakamları kayıtlarla doğrulanıyor (D4: tüm değerler birebir üretildi). Ancak başlık ve sonuç bölümü, kanıtın desteklemediği bir "XAI seçimi" katkısı ima ediyor. Rastgele kolda doğrulama/test bölgesine yakın kareler var ve bildiri sızıntıyı yanlış kolda arıyor. Seçim yönteminin teknik tanımı tekrar üretilemez ve gerçek boru hattıyla çelişiyor. Yine de bu sorunların çoğu ek deney gerektirmeden metin düzeltmesiyle (formüller, kayıtlardan doğrulanmış gerçekler, sızıntı duyarlılık analizi, bootstrap aralıkları, yeniden çerçeveleme) giderilebilir. Bunlar yapılırsa kongre bildirisi düzeyinde kabul edilebilir bir tek-video pilot çalışma ortaya çıkar.
