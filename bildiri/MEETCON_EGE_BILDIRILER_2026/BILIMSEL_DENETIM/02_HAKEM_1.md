# 02 — HAKEM 1 — Bilgisayarlı Görü Uzmanı

**Kod adı:** `alfa` · **Değerlendirilen:** MEETCON_EGE_5_TAM_METIN_2026.docx + MEETCON_EGE_5_OZET_BILDIRI_2026.docx · **Tarih:** 05.11.2026

> **Simülasyon uyarısı:** Bu rapor, gerçek bir MEETCON-EGE hakem kararı **değildir**. Bildiriyi gönderim öncesinde denetlemek için yapılmış bir simülasyon değerlendirmesidir.
>
> **Süreç:** `paper-review` Skill'inin paralel hakem yöntemi kullanıldı. Her hakem ayrı bir `claude -p` sürecinde (model: Sonnet) çalıştı ve diğer hakemlerin raporlarını görmedi. Hakemlere tam metin ve özet dosyasının metin çıkarımı, resmî kongre koşulları (meetcon.org/meetcon-ege, 05.11.2026) ve rol tanımı verildi. Araç izni yalnızca arXiv araması (Hakem 3 için ek olarak WebSearch) ile sınırlıydı; izin denetimini atlayan bir bayrak kullanılmadı. Skill'in varsayılanından iki fark var: (1) Rastgele "mercek" yerine kullanıcı tarafından tanımlanan sabit roller kullanıldı; tohum (SEED) yalnızca tonu belirledi. (2) Rapor dili Türkçedir. Hakem metni aşağıda **değiştirilmeden** verilmiştir.
>
> **Bağımsızlık sınırı:** Rol tanımları koordinatör tarafından yazıldı. Hakem 1 ve Hakem 4'ün rol metinleri, koordinatörün ön incelemede fark ettiği bazı konulara (optimizer=auto, XAI karelerindeki taşıtlar, şablon alt başlıkları) dikkat çekiyordu. Bu nedenle bu konularda hakemler arasındaki görüş birliği kısmen yönlendirilmiş olabilir.
>
> **Koordinatör doğrulama notları (hakem metnini değiştirmez):**
> - Hakemin "bilgim doğruysa" diye çekinceyle yazdığı `optimizer=auto` davranışı Ultralytics kaynak koduyla **doğrulandı** (`ultralytics/engine/trainer.py`): nc = 2 ve 10.000'in altında iterasyon olduğunda AdamW seçilir ve lr0 = 0,002·5/(4+2) = 0,001667 olur.
> - Gradyan birikimi de doğrulandı: varsayılan `nbs=64` ve batch 2 ile `accumulate = 32` (ısınma sırasında 1'den başlayarak artar). Bu, ana branch'teki koda göredir. Deneylerde kullanılan sürüm ve gerçek ayarlar `args.yaml` ile teyit edilmelidir.
> - Zhu et al. bağlantısı makaleye değil, W27 atölyesinin listeleme sayfasına gidiyor (doğrulandı; bkz. 01). Yamani et al. DOI'si doğru (bkz. 01).
> - Özet kelime sayısı ölçüldü: TR 235, EN 272 (200–300 aralığında).

---

## Hakem raporu (özgün metin)

SEED: 75d8b5f8ba52524c0472c9f1b24a8423

TUTUM: Şüpheci ama adil

*Bu rapor bir **simülasyon hakem değerlendirmesidir**; gerçek MEETCON-EGE kararı değildir. Hakem kodu: alfa (HAKEM 1, Bilgisayarlı Görü). Değerlendirme yalnızca bildirinin beyanlarına dayanır. Log, kod ve veri setine erişilmemiştir.*

### Özet değerlendirme

Bildiri, tek bir drone videosunda (~5 dk 46 sn, 10.416 kare) YOLO11n ile insan ve taşıt tespiti için iki farklı 100 görüntülük eğitim eklemesini karşılaştırıyor. İlki, ORB + RANSAC homografi ile kamera hareketi telafi edilmiş, 8×8 occlusion-sensitivity haritalarının zamansal farkına dayalı "sürüklenme" skoruyla (S = 0.70·rank(D) + 0.30·rank(O)) seçilen XAI kareleri. İkincisi, ayrı bir etiketli koleksiyondan seed 42 ile rastgele çekilen görüntüler. Rastgele eklemeli model, XAI eklemeli modele göre daha yüksek genel mAP50-95 elde ediyor (%71,68 ve %69,17; taban %66,79). Yazarlar bu farkı nedensel olarak yorumlamıyor ve sınırlamaları açıkça yazıyor. Bu dürüstlük bildirinin en değerli yanı. Aritmetik tutarlılığı da iyi: Tablo 2 ile 3 ve metindeki farklar (2,38 / 4,89 / 2,51 puan) ile sınıf ortalamaları birbirini tutuyor. Rolüm açısından asıl sorun şu: yöntem tekrar üretilebilecek ayrıntıda tanımlanmamış ve seçim kuralının ne tür kareleri seçtiği (özellikle taşıtların akıbeti) belirsiz. Kısmen buna bağlı olarak başlık, anahtar kelimeler ve başvuru dosyası ("zamansal aktif öğrenme") metindeki ihtiyatlı bulgudan daha büyük bir iddia taşıyor. Kongre standardında yöntem betimi ve çerçeveleme düzeltildiğinde yayımlanabilir bir pilot çalışma.

### Güçlü yönler

1. Negatif ve belirsiz sonuçlar saklanmıyor. XAI'nin rastgeleden düşük çıktığı açıkça yazılmış. İlk rastgele değerin (≈0,6932) NMS uyarısı nedeniyle terk edilip nihai tabloda karıştırılmadığı belirtilmiş.
2. Nedensellik dili kontrollü. Aday havuzlarının farklılığı, sınıf dengesizliği, tek tohum, tek video ve baseline optimizer uyumsuzluğu hem özette hem sonuçta sayılmış.
3. Sınıf bazlı raporlama (Tablo 3) ve etiket sayıları (Tablo 1) doğru yapılmış. Test kümesinin sınıf dağılımı (103 insan / 347 taşıt) verilmiş. Bu, XAI'nin taşıt düşüşünü yorumlamayı mümkün kılıyor.
4. Özel perturbasyon yönteminin Grad-CAM, RISE veya D-RISE olmadığı doğru söylenmiş. Saliency haritalarının nedensel/dikkat açıklaması olarak okunamayacağı, Adebayo ve ark. (2018) ile gerekçelendirilmiş. Homografi ablasyonunun yapılmadığı da kabul edilmiş.
5. Tam metin ile özet dosyasındaki özetlerde sayılar birebir tutarlı. Hash tabanlı çakışma kontrolü yapılmış ve sınırı (yakın-kopya) belirtilmiş.
6. Etik: videonun yayım izni ve etik kurul onayı hakkında olmayan şey var gibi sunulmamış.

### Kritik eksikler

**1. XAI ile seçilen karelerde taşıtların durumu belirsiz; bu, taşıt sonucunu yorumsuz bırakıyor.**
- **Yer:** "Analysis of the research problem", Tablo 1, Tablo 3 ve "Test boxes" sütunu.
- **Sorun:** XAI karelerinde "sıfır taşıt etiketi" var, ancak bu karelerde taşıt bulunup bulunmadığı ve bulunuyorsa etiketlenmeden bırakılıp bırakılmadığı metinde yok.
- **Neden önemli:** Taşıt karede görünüp etiketsizse, eğitim bu nesneleri açıkça arka plan olarak öğretir. XAI modelinin taşıt Recall'unun %83,1 (rastgelede %96,0) ve taşıt mAP50-95'inin tabana göre düşük kalması (63,91 / 67,16) bununla uyumlu olurdu. Karede taşıt hiç yoksa yorum "dağılım kayması"na döner. İkisi çok farklı sonuç. Metindeki "plausible alternative explanation" ifadesi bu ayrımı yapmıyor. Test kümesinin %77'si taşıt kutusu (347/450) olduğundan genel mAP50-95 farkını büyük ölçüde bu belirler.
- **Tür:** Belirsizlik — açıklama gerekli (bir kısmı için ek analiz).
- **Öneri:** Gönderim öncesi zorunlu. 100 XAI karesinde görünür taşıt var mı, etiketsiz mi, yazarlar mevcut karelerde sayarak raporlamalı. Mevcut checkpoint'lerle bu karelerde arka plan-FP/FN analizi yapılabilir.

**2. Seçim kuralı tekrar üretilebilir biçimde tanımlanmamış (D, O, rank, eşleştirme, gating).**
- **Yer:** "Analysis of the research problem"; Şekil 1 alt yazısı; metinde formül yok.
- **Sorun:** Yalnızca "D mutlak farkı özetledi, O merkez dışı göreli duyarlılığı yansıttı" deniyor.
- **Neden önemli:** Aşağıdakiler belirtilmemiş, dolayısıyla "XAI seçimi" yeniden kurulamıyor:
  - D ve O'nun matematiksel tanımı; haritaların normalizasyonu; "expanded neighborhood" genişleme katsayısı; "merkez" bölgenin tanımı.
  - Occlusion maskesinin dolgu değeri ve hedef skorun hangisi olduğu (objectness, sınıf güveni, IoU-tabanlı bir benzerlik).
  - rank() işleminin hangi küme üzerinde (çift, nesne, kare) yapıldığı; bir karede birden çok insan varsa nesne skorlarının kare skoruna nasıl indirgendiği; çiftin hangi karesinin seçildiği.
  - "Neighboring frames" arasındaki zaman aralığı; 900 karenin 10.416 kareden nasıl çıkarıldığı (adım aralığı).
  - Yüksek S'nin neden "bilgilendirici" sayıldığı. D yüksekliği hizalama hatasından da doğabilir, yazarlar bunu kendileri de not ediyor.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** Gönderim öncesi zorunlu. Formüller (en azından D, O ve S'in kare düzeyi indirgemesi) ile parametre tablosu (ORB nfeatures, eşleştirme oranı testi, RANSAC eşiği, occlusion dolgusu, genişleme katsayısı, kare adımı) eklenmeli. Mümkünse seçilen 100 kare kimlik listesi ve seçim CSV'si paylaşılmalı.

**3. Güven eşiği ≥0,80 kapısı, aktif öğrenmenin tipik hedefiyle çelişiyor; "aktif öğrenme" etiketi bu haliyle kuvvetli.**
- **Yer:** Başvuru dosyası başlığı ("Temporal Active Learning"), Anahtar kelimeler, GİRİŞ, "Analysis of the research problem".
- **Sorun:** Adaylar baseline modelin güveni ≥0,80 olan tespitlerden oluşuyor. Seçim, modelin zaten emin olduğu insanlar çevresinde yapılıyor. Taşıtlar ve düşük güvenli/kaçırılan nesneler tasarım gereği dışarıda kalıyor. Tek tur, tek-sınıf-sinyalli, güven kapılı bir seçim için "aktif öğrenme" terimi tam metin başlığında kullanılmamış ama başvuru dosyası başlığında ve anahtar kelimelerde kullanılıyor.
- **Neden önemli:** Tutarsız çerçeveleme hem okuyucuyu yanıltıyor hem de iki dosya arasında başlık farkı yaratıyor. Tek turlu pool-based seçim teknik olarak AL'nin bir turu sayılabilir, ama iterasyon, belirsizlik/çeşitlilik ölçütü ve etiketleme maliyeti karşılaştırması olmadığı için "aktif öğrenme" olarak adlandırmak aşırı.
- **Tür:** Kesin hata (iki dosya arasındaki başlık/anahtar kelime tutarsızlığı); bir kısmı açıklama gerekli.
- **Öneri:** Gönderim öncesi zorunlu. Başlık ve anahtar kelimeler iki dosyada eşitlenmeli. "Active learning" yerine "XAI-guided frame selection (single-round pilot)" gibi bir ifade tercih edilmeli. Güven kapısının seçim üzerindeki etkisi tartışmada açıkça yazılmalı.

**4. Karşılaştırma, seçim kuralını izole etmiyor; üstelik rastgele havuzun kökeni ve bağımsızlığı belirsiz.**
- **Yer:** "Data collection", GİRİŞ, Sonuç.
- **Sorun:** Rastgele ek, 1.142 görüntülük etiketli bir koleksiyondan (861 uygun aday) çekilmiş. Bu koleksiyonun nereden geldiği (aynı video mu, başka uçuşlar mı) ve nasıl derlendiği (kim hangi kriterle etiketledi) yazılmamış.
- **Neden önemli:** Başlangıç, doğrulama ve test görüntüleri de "mevcut görüntü/etiket çiftleri"nden geldiği için aynı koleksiyondan olması muhtemel. Bu durumda rastgele çekim, test karelerinin zamansal komşularını içerebilir. Hash kontrolü bunu yakalamaz (yazarlar da belirtmiş). XAI havuzunun test/doğrulama karelerine zamansal yakınlığı ise hiç raporlanmamış. Bu, iki kolu farklı yönlerde ve bilinmeyen miktarda şişirebilir. Ek olarak rastgele havuz önceden etiketlenmiş, yani daha önce birisi tarafından seçilmiş/ayıklanmış olabilir.
- **Tür:** Belirsizlik — açıklama gerekli (sızıntı ölçümü için ek analiz).
- **Öneri:** Gönderim öncesi zorunlu: koleksiyonun kökeni ve test kareleriyle zaman/kare indeksi örtüşmesi (örn. eklenen her karenin test karelerine en yakın zaman uzaklığı) raporlanmalı. Sınıf-eşleşmiş rastgele kontrol (örn. 861 adaydan yalnızca insan içeren 100 görüntü) yeni etiketleme gerektirmediği için gönderim sonrası geliştirme olarak önerilir, ama zamanı varsa tam metne konabilir.

**5. Optimizer/eğitim adımı karışıklığı, Ultralytics varsayılanlarıyla birlikte baseline iddialarını belirsizleştiriyor.**
- **Yer:** "Model of the Research".
- **Sorun:** 200 görüntülük modellerin AdamW, lr0 = 0,001667 kullandığı, taban modelin ise "recorded trainer-default optimizer configuration" kullandığı yazılı. Taban optimizer'ın ne olduğu açık değil.
- **Neden önemli:** lr = 0,001667, `optimizer=auto` ile 2 sınıfta Ultralytics'in hesapladığı değerle (0,002·5/(4+nc)) örtüşüyor. Bilgim doğruysa `auto` toplam yineleme sayısı 10.000'in altındaysa AdamW seçiyor. O zaman 100 görüntülük taban da aynı optimizer'ı kullanmış olabilir ve "optimizasyon da değişiyor" ifadesi yanlış olabilir. Bunu metinden doğrulayamıyorum, yazarlar kendi Ultralytics sürümünde kontrol etmeli. Ayrıca batch 2 ile nominal batch 64'e birikim (accumulate ≈ 32) yapılıyorsa 100 görüntü/epoch başına yaklaşık 1–2, 200 görüntü için yaklaşık 3 optimizer güncellemesi düşer. Yani 50 epoch'ta toplam güncelleme sayısı çok az. Bu durumda 100 → 200 kazancının önemli bir kısmı veriden değil adım sayısından gelebilir ve modeller eksik eğitilmiş olabilir. Bu da erken durdurma (patience 20) ve best.pt seçiminin anlamını etkiler.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** Gönderim öncesi zorunlu: Ultralytics sürümü, tam `args.yaml` bilgisi (optimizer, accumulate/nbs, warmup, augmentation, close_mosaic), gerçekleşen epoch sayısı ve best.pt epoch'u tabloya eklenmeli. Taban modelin gerçek optimizer'ı net yazılmalı.

**6. Değerlendirme protokolü kollar arasında eşit değil; fark büyüklüğü protokol gürültüsüyle aynı mertebede.**
- **Yer:** "Model of the Research", Tablo 2, Tablo 4.
- **Sorun:** Taban sonuç "daha önceki sabit test değerlendirmesinden" alınmış ve yeniden değerlendirilmemiş. 10 sn'lik NMS süresi sadece iki 200 görüntülük modele uygulanmış.
- **Neden önemli:** Aynı rastgele modelin yalnızca NMS uyarısı bulunan ve bulunmayan değerlendirmesi arasındaki fark yaklaşık 2,4 puan (0,6932 → 0,7168). Bu, rapor edilen XAI–rastgele farkıyla (2,51) neredeyse aynı. Taban ile 200 görüntülük modeller arasındaki farklar (2,38 ve 4,89) da değerlendirme protokolü farkına bağlı olabilir. conf=0,001 ile NMS zaman aşımı, tespit listelerini kesip mAP'i bozuyor. Tabanın değerlendirme sırasında böyle bir uyarı verip vermediği belirtilmemiş. Ayrıca yeniden değerlendirmeyi tetikleyen şeyin yalnızca rastgele modelde uyarı çıkması olması, XAI'nin ilk değerlendirmesinin sonucunu da bilmeyi gerektirir.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:** Gönderim öncesi zorunlu ve ucuz: üç checkpoint de aynı komut ve aynı NMS süresiyle yeniden değerlendirilmeli. Mevcut ağırlıklarla yeniden eğitim gerekmez.

**7. İstatistiksel belirsizlik hiç ölçülmemiş; test kümesi çok küçük.**
- **Yer:** Tablo 2–3, "Findings" son paragraf.
- **Sorun:** Tek tohum, 100 test görüntüsü, 103 insan kutusu (35 görüntüde). Güven aralığı yok.
- **Neden önemli:** Yazarlar farkların "istatistiksel olarak kanıtlanmadığını" söylüyor, doğru. Ama sayıların yorumunda yine de sıralama ("random highest") kullanılıyor. Özellikle insan sınıfı farkı (74,43 / 74,73) gürültü içinde; taşıtta 4,7 puanlık fark da aynı video içinde aynı sahnelerden gelen görüntülerle bağımlı örnekler üzerinde.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:** Mevcut tahminler üzerinden test görüntüsü düzeyinde (eşleştirilmiş) bootstrap güven aralığı gönderim öncesi güçlü öneri (yeniden eğitim gerektirmez). Çoklu tohum eğitimi gönderim sonrası geliştirme olabilir.

### Önemli eksikler

**1. Occlusion-sensitivity tasarımı küçük drone nesneleri için gerekçelendirilmemiş.**
- **Sorun:** 8×8 ızgara, genişletilmiş nesne çevresinde uygulanıyor, ama insan kutusu piksel olarak küçükse hücreler birkaç pikselden oluşur. Bu durumda haritalar ağırlıklı olarak gürültü ve çıkarım ölçeği etkisi taşıyabilir.
- **Yer:** "Conceptual framework", "Analysis".
- **Neden önemli:** Sürüklenme sinyalinin hizalama hatasından, ızgara aliasing'inden ve gerçek model duyarlılığından ayrıştırılması gerekir. Yazarlar yalnızca "tasarım ayarları optimize edilmedi" diyor.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** Tipik kutu boyutu (piksel) ve hücre boyutu rapor edilmeli. 8×8 seçiminin gerekçesi yazılmalı; gönderim sonrası geliştirme olarak 4×4/16×16 duyarlılığı ve D-RISE ile karşılaştırma önerilir. D-RISE'ın dedektörler için lokalizasyon ve sınıf uyumunu birlikte ele aldığı literatürde gösterilmiş durumda [2006.03204]; yazarların kendi yöntemi için sanity check yapılmaması da dedektörler için tasarlanmış testlerin varlığı göz önüne alınınca [2306.02424] bir boşluk.

**2. Homografi telafisinin geçerliliği hiçbir nicel ölçüyle desteklenmemiş.**
- **Sorun:** Düzlemsel sahne/saf dönme varsayımı ihlal edilebilir (yüksek nesneler, insanlar, paralaks). Eşleşme ve inlier sayısı, yeniden projeksiyon hatası ve homografi başarısızlık oranı verilmemiş. Telafi edilmemiş durumlarla karşılaştırma yok.
- **Yer:** "Conceptual framework" son paragraf; keşifsel TV tanılaması.
- **Neden önemli:** Başlıktaki "camera-motion-compensated" ifadesi, katkının ana unsurlarından birini taşıyor. TV tanılamasında yüksek-sürüklenme grubunda ortalama eşleşme IoU'sunun düşük olması (0,609 / 0,695) hizalama hatası yorumunu açıkça güçlendiriyor.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:** En azından inlier oranı ve yeniden projeksiyon hatasının dağılımı raporlanmalı (gönderim öncesi, mevcut çıktılardan). Telafili/telafisiz ablasyon gönderim sonrası geliştirme.

**3. Keşifsel TV tanılaması (10 vs 10) kanıt değeri taşımıyor ve Şekil 1 de yalnızca betimleyici.**
- **Sorun:** Gruplar aynı skorla oluşturulduğundan karşılaştırma döngüsel (yazarlar bunu kabul ediyor). n=10, dağılım/aralık verilmemiş, "eşleşmiş" olmanın ne anlama geldiği belirsiz.
- **Yer:** "Analysis", Şekil 1.
- **Neden önemli:** Bu bölüm okuyucuya yöntemin işe yaradığı izlenimini verebilir. Gerçek doğrulama, sürüklenme skorunun tespit hatasıyla (kaçırma, IoU düşüşü, güven değişimi) ilişkisini sınamak olurdu.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:** Bölüm kısaltılıp "yalnızca örnekleyici" olarak sunulmalı veya skor–hata ilişkisi (bağımsız bir ölçüt) mevcut baseline tahminleriyle hesaplanmalı. İkincisi gönderim sonrası geliştirme olabilir. Şekil 1'e ölçek/renk çubuğu ve nesne boyutu eklenmeli.

**4. Basit seçim ölçütleriyle karşılaştırma yok.**
- **Sorun:** Aynı 900 karelik havuzdan rastgele veya düzenli aralıklı bir kolun bulunmaması, "XAI haritası" katkısını (ya da yalnızca insan içeren/güvenli kareleri seçmenin etkisini) ayırt etmeyi imkânsız kılıyor. Metin bu eksikliği zaten kabul ediyor.
- **Yer:** GİRİŞ, Sonuç.
- **Neden önemli:** Önerilen skorun kendisinin değeri hakkında hiçbir bilgi yok.
- **Tür:** Belirsizlik — ek analiz/deney gerekli.
- **Öneri:** Gönderim sonrası geliştirme (yeni etiketleme gerektirir). Bu bildiri için yeterli olan, bunun açıkça "gelecek çalışma" olarak yazılması.

**5. Tekrar üretilebilirlik bilgileri eksik.**
- **Sorun:** Ultralytics sürümü, donanım, augmentation ayarları, veri/kod erişilebilirlik beyanı, bölmelerin oluşturulma yöntemi ve 900 karenin çıkarma kuralı yok. Başlangıç/doğrulama/test bölümlerinin zamansal olarak ayrılıp ayrılmadığı belirsiz.
- **Yer:** "Data collection", "Model of the Research".
- **Neden önemli:** Tek video ve küçük kümelerde bölme stratejisi (rastgele kare mi, zaman bloğu mu) sonucu doğrudan belirler.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** Gönderim öncesi zorunlu (kısa bir paragraf/tablo).

**6. Veri kaynağı ve etik belirsizlikleri.**
- **Sorun:** Videonun yayım/rıza durumu bilinmiyor. Yazarlar iddia etmiyor, ama veri ve kod paylaşımının mümkün olup olmadığı da belirsiz kalıyor. Resmî sayfada etik kurul belgesi koşulu belirtilmemiş, bu yüzden ret nedeni değil.
- **Yer:** "Ethical System and Ethical Behavior".
- **Neden önemli:** Kişi içeren drone görüntüsünde veri sahipliği ve yeniden üretilebilirlik doğrudan ilişkili.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** Görüntülerin kimin tarafından hangi izinle çekildiği ve paylaşılabilirliği tek cümleyle yazılmalı (gönderim öncesi). Paylaşılamıyorsa, bunun doğrudan bir sınırlama olarak yazılması yeterli.

**7. Etiketleme maliyeti ile ilgili çerçeveleme.**
- **Sorun:** Giriş, etiketleme çabasını motivasyon olarak kuruyor. Ancak etiketleme süresi ölçülmemiş ve rastgele kol önceden etiketli veriden geldiği için maliyet karşılaştırması imkânsız. XAI kolunda 529 insan kutusu, rastgele kolda 374 insan kutusuyla benzer insan mAP50-95'i (74,43 / 74,73) elde ediliyor. Yani kutu başına verimlilik açısından XAI avantajlı görünmüyor; bunu da kararlı yorumlamak için yeterli veri yok.
- **Yer:** GİRİŞ, Sonuç.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** Gönderim öncesi, giriş paragrafının maliyet motivasyonunu zayıflatması ve insan kutusu başına gözlemin tarafsız yazılması.

### Küçük düzeltmeler

- Tam metin başlığı ("…Frame Selection…") ile başvuru dosyası başlığı ("…Temporal Active Learning…") ve anahtar kelime listeleri farklı. Türkçe/İngilizce başlıklar da başvuru dosyasında eşleştirilmeli.
- Başvuru dosyasında "Öğr. Gör." unvanı yalnızca ikinci yazarda ve yalnızca orada geçiyor; tam metinde unvan yok. ORCID yalnızca bir yazar için var. Telefon biçimi tam metinde (+90 …) ve başvuru dosyasında (05…) farklı.
- "INTRODUCTION / GİRİŞ", "ABSTRACT / ÖZET", "REFERENCES / KAYNAKÇA" gibi çift başlıklar yerleşik biçimde birbirini tekrarlıyor. "CONCEPTUAL FRAMEWORK" altındaki "Ethical System and Ethical Behavior" ve "The Concept of Intelligence and Artificial Intelligence" alt başlıkları şablon kaynaklı görünüyor ve içeriğe uymuyor (yöntem açıklamaları "Intelligence" başlığı altında). Bölüm yapısı kongrenin gerektirdiği başlıklarla (ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA) uyumlu, ancak yöntem bölümü "ARAŞTIRMA VE BULGULAR"dan önce ayrı duruyor; bu kabul edilebilir.
- "mAP50–95" ile "mAP50-95" yazımı ve "Precision/Recall" ondalık ayırıcıları (nokta/virgül) metinde tutarsız.
- Kaynakça: Zhu ve ark. (2018) bağlantısı ("…ECCV2018_W27.py") bozuk görünüyor, bağlantı doğrulanmalı. Yazar listesinde "et al." APA 7 ile uyumsuz. YOLO11 için sürüm numarası ve Ultralytics'in tek-yazar yerine kurumsal atıf biçimi gözden geçirilmeli. Yamani ve ark. (2024) atfı için DOI'nin doğruluğu doğrulanmalı.
- Özet 200–300 kelime sınırının üst ucunda görünüyor. Şablon sınırı için kelime sayısı kontrol edilmeli.
- Dil: İngilizce metin akıcı ancak çok uzun ve savunmacı cümleler var ("must not be presented as…" tekrarları); sonuç bölümü özetle büyük ölçüde örtüşüyor. Kısaltılabilir.
- Şekil 1: iç panel etiketleri ("ONCEKI", "SIMDI", "FARK") Türkçe karakter ve dil bakımından alt yazıyla uyumsuz; kolay okunur bir ölçek eklenmeli. Ek olarak Şekil 1 ile bölümde verilen ortanca TV değerlerinin (0,279 / 0,153) örnek paneller (0,296 / 0,135) ile ilişkisi belirtilmeli.
- Tablo 1'de taban için "—" yerine 0 veya "n/a" tutarlı kullanılmalı.

### Karar

**Majör revizyon**

Gerekçe: Bildiri, bir kongre bildirisi standardında, yani küçük ölçekli bir pilot olarak, dürüst raporlama ve temkinli yorum açısından olumlu bir örnek. Ancak şu hâliyle bilimsel olarak güvenilir sayılması için yöntemin tekrar üretilebilir tanımı (D/O/S, eşleştirme, parametreler), XAI karelerindeki taşıtların durumu, test kümesiyle zamansal örtüşme ve protokol eşitliği (NMS yeniden değerlendirmesi, taban dahil) gibi eksiklerin giderilmesi gerekiyor. Bunların çoğu yeni deney gerektirmeden, mevcut veri ve ağırlıklarla (açıklama, bootstrap güven aralığı, eşit protokolle yeniden değerlendirme) çözülebilir. Ek olarak başlık ve anahtar kelimelerdeki "active learning" çerçevesi, tek turlu ve güven kapılı bir seçim için fazla iddialı ve iki dosya arasında tutarsız. Çok tohumlu eğitim, ablasyonlar, aynı havuzdan rastgele kol ve D-RISE karşılaştırması ise gönderim sonrası geliştirme olarak önerilir; kongre bildirisi için zorunlu değildir. Bu rapor bir simülasyon hakem kararıdır; gerçek MEETCON-EGE kararı değildir.

**Dış kaynaklar (arama çıktısından):** Padmanabhan ve ark., dedektörler için saliency sanity check'leri [2306.02424]; Petsiuk ve ark., D-RISE [2006.03204].
