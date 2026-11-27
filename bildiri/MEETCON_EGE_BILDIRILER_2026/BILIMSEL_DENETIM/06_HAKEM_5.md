# 06 — HAKEM 5 — Eleştirel Bilimsel Hakem

**Kod adı:** `echo` · **Değerlendirilen:** MEETCON_EGE_5_TAM_METIN_2026.docx + MEETCON_EGE_5_OZET_BILDIRI_2026.docx · **Tarih:** 05.11.2026

> **Simülasyon uyarısı:** Bu rapor, gerçek bir MEETCON-EGE hakem kararı **değildir**. Bildiriyi gönderim öncesinde denetlemek için yapılmış bir simülasyon değerlendirmesidir.
>
> **Süreç:** `paper-review` Skill'inin paralel hakem yöntemi kullanıldı. Her hakem ayrı bir `claude -p` sürecinde (model: Sonnet) çalıştı ve diğer hakemlerin raporlarını görmedi. Hakemlere tam metin ve özet dosyasının metin çıkarımı, resmî kongre koşulları (meetcon.org/meetcon-ege, 05.11.2026) ve rol tanımı verildi. Araç izni yalnızca arXiv araması (Hakem 3 için ek olarak WebSearch) ile sınırlıydı; izin denetimini atlayan bir bayrak kullanılmadı. Skill'in varsayılanından iki fark var: (1) Rastgele "mercek" yerine kullanıcı tarafından tanımlanan sabit roller kullanıldı; tohum (SEED) yalnızca tonu belirledi. (2) Rapor dili Türkçedir. Hakem metni aşağıda **değiştirilmeden** verilmiştir.
>
> **Bağımsızlık sınırı:** Rol tanımları koordinatör tarafından yazıldı. Hakem 1 ve Hakem 4'ün rol metinleri, koordinatörün ön incelemede fark ettiği bazı konulara (optimizer=auto, XAI karelerindeki taşıtlar, şablon alt başlıkları) dikkat çekiyordu. Bu nedenle bu konularda hakemler arasındaki görüş birliği kısmen yönlendirilmiş olabilir.
>
> **Koordinatör doğrulama notları (hakem metnini değiştirmez):**
> - Özet kelime sayısı: TR 235, EN 272 (200–300 aralığında ✔). Biçim ölçümleri için 05 numaralı rapordaki notlara bakınız.
> - Yamani et al. (2024) künyesi ve DOI'si doğrulandı (bkz. 01). Zhu et al. bağlantısı listeleme sayfasına gidiyor (bkz. 01).
> - "Test etiketleri ile rastgele koleksiyonun aynı etiketleme sürecinden geldiği" ve "kutu stili farkı mAP50–95'i etkiliyor" ifadeleri hakemin kendi hipotezleridir; metinden doğrulanamaz.
> - Hakemin önerdiği "sınıf-eşleştirilmiş rastgele ekleme" yeni bir eğitim gerektirir. Ortak raporda bu öneri **gönderim sonrası** kategorisine alınmıştır.

---

## Hakem raporu (özgün metin)

SEED: a0315dbd7bf7f888b3518d50ebe02b0e

TUTUM: Hasımsal (SEED[2:4] = "31" → 49 mod 3 = 1). Ana sonucun yanlış olduğunu varsayıyorum ve neyin onu çürüteceğini arıyorum.

*Bu rapor bir simülasyon hakem değerlendirmesidir, gerçek bir MEETCON kararı değildir. Rapor yalnızca bildiride beyan edilenlere dayanır. Log, kod ve veri setine erişimim yok.*

---

### Özet değerlendirme

Bildiri, tek bir drone videosunda YOLO11n ile insan ve taşıt tespiti yapıyor. 100 görüntülük başlangıç kümesine eklenen 100 görüntüyü iki yolla seçiyor:

- **XAI seçimi:** ORB/RANSAC ile kamera hareketi telafi ediliyor, 8×8 occlusion-sensitivity haritalarının zamansal "drift" skoru hesaplanıyor ve 100 kare seçilip elle etiketleniyor.
- **Rastgele seçim:** Önceden etiketli, ayrı bir koleksiyondan seed 42 ile 100 görüntü seçiliyor.

Aynı 100 görüntülük testte mAP50-95 değerleri şöyle:

| Model | mAP50-95 |
|---|---|
| Baseline | %66,79 |
| XAI | %69,17 |
| Rastgele | %71,68 |

Rastgele model 2,51 puan önde. Yazarlar bu farkın seçim yöntemine bağlanamayacağını açıkça yazıyor ve bu dürüstlük takdire değer. Ancak kurgu, kendi sorusunu yanıtlayamayacak biçimde karıştırılmış (farklı havuz, farklı sınıf dağılımı, farklı etiket kaynağı, eşleşmemiş baseline, tek tohum, güven aralığı yok). Başlık ve başvuru formu ise çalışmanın gösterdiğinden fazlasını vaat ediyor. Metindeki tablolar kendi içinde tutarlı. Genel mAP50-95, sınıf mAP'lerinin ortalamasıyla uyuşuyor (XAI 69,17; rastgele 71,68) ve P/R değerleri de sınıf bazlı değerlerle örtüşüyor.

### Bu bildiri neyi gerçekten gösteriyor?

1. **Gösterdiği:** Tanımlanan boru hattı (ORB/RANSAC + occlusion-sensitivity sıralaması) uygulanabilir bir çıktı üretiyor. Bu tek videoda, sabit testte iki farklı 100'lük ekleme farklı skorlar veriyor.
2. **Göstermediği:**
   - XAI seçiminin yararlı ya da zararlı olduğunu.
   - İki eklemenin seçim kuralı dışındaki farklardan bağımsız karşılaştırılabildiğini.
   - Baseline'a göre kazancın veri eklemeden mi, optimizer/adım sayısı farkından mı geldiğini.
   - Genellemeyi.
3. **Bildirinin kendi verisinde açıkça görünen tek içerik bulgusu:** Taşıt etiketi içermeyen, yalnızca insan odaklı bir ekleme, taşıt mAP50-95'ini baseline'ın altına düşürdü (67,16 → 63,91). Taşıt etiketi içeren rastgele ekleme ise 68,63 verdi. Bu bulgu bile karıştırıcı etkenlerden (optimizer, etiket kaynağı, tek seed) bağımsız değil. Yine de sınıfa kördür seçimin riskini gösteren, bildirinin savunabileceği tek pozitif iddia budur. Mevcut metin bunu öne çıkarmıyor.
4. **Aşırı sınırlama sorunu:** Sonuç bölümündeki "desteklenen sonuç", boru hattının "uygulandığı" ve ekleme kümelerinin "ölçülebilir biçimde farklı skorlar ürettiği"dir. Bu neredeyse boş bir iddiadır. Katkı, ya hakkında bir şey söyleyebilen dar bir iddiaya (yukarıdaki sınıf-körlüğü gözlemi) ya da açıkça "yöntem tanımı + pilot" olarak yeniden çerçevelenmelidir.

### Güçlü yönler

1. Negatif ve belirsiz sonuçlar saklanmıyor: rastgele modelin ilk 0,6932 değeri, NMS uyarısı ve nihai 0,7168 şeffafça raporlanıyor.
2. Sınıf dağılımı farkı (529/0 ve 374/38) Tablo 1'de ve özette görünür.
3. Tek video, tek seed, güven aralığının yokluğu, homografi ve izlenebilirlik ablasyonu eksikliği ve TV tanısının döngüselliği dürüstçe belirtiliyor.
4. Tablo 2 ve 3'teki sayılar iç tutarlılığa sahip. Yeniden değerlendirme protokolü (Tablo 4) iki 200'lük model için eşit tutulmuş.
5. Occlusion-sensitivity haritaları nedensel açıklama olarak sunulmuyor. Adebayo vd. (2018) ile uyumlu bir temkin var.
6. SHA-256 ile birebir çakışma denetimi ve seçim kaydının (CSV) tutulması iyi bir pratiktir.
7. Etik bölüm, video izin durumunun bilinmediğini dürüstçe yazıyor.

### Kritik eksikler

**1. Başlık, başvuru formu ve bulgular uyumsuz; kapsam şişirilmiş**
- **Sorun:** Tam metin başlığı "TEMPORAL XAI FRAME SELECTION" derken, başvuru formu başlığı "…TEMPORAL ACTIVE LEARNING" diyor. İkisi de "person and vehicle detection" vaat ediyor, oysa XAI seçimi yalnızca insan eşleşmelerinden besleniyor ve sıfır taşıt etiketi üretiyor.
- **Yer:** Başlık (iki belge), Özet, Anahtar Kelimeler, Tablo 1, Tablo 3.
- **Neden önemli:**
  - "Active learning" ifadesi, model belirsizliğine dayalı döngüyü çağrıştırır. Burada tek tur, confidence ≥ 0,80 olan eşleşmelerden, açıklama kayması ile sıralama yapılıyor. Bu, belirsizlik örneklemenin tersi bir kapı filtresidir.
  - Taşıt sınıfı için seçim hiç çalışmıyor ve taşıt performansı baseline'ın altına düşüyor. Başlık bu sınıfı kapsıyormuş gibi görünüyor.
  - İki belgenin başlığı ve anahtar kelimeleri farklı olduğundan hangisinin kitapta yer alacağı belirsiz.
- **Tür:** Kesin hata (başlık/anahtar kelime tutarsızlığı); Belirsizlik — açıklama gerekli (kapsam şişkinliği).
- **Öneri (gönderim öncesi zorunlu):** Başlığı tek bir sürümde birleştirin. "Active learning" ifadesini kaldırın ya da gerekçelendirin (örn. "person-focused temporal explanation-based frame selection: a single-video pilot"). Özette XAI eklemesinin taşıt sınıfını kapsamadığını ilk cümlelerde söyleyin.

**2. Baseline geçerli bir kontrol değil; "iki model de baseline'dan iyi" iddiası seçim etkisini taşımıyor**
- **Sorun:** Baseline "kayıtlı trainer-default" optimizer ile eğitilmiş, 200'lük modeller AdamW (lr 0,001667) ile. Adım sayısı da farklı. Baseline NMS-yeniden-değerlendirmesine alınmamış, eski değerlendirmeden aktarılmış.
- **Yer:** "Model of the Research", Tablo 2–3.
- **Neden önemli:**
  - Baseline'a göre +2,38 / +4,89 puan hem veri eklemesi hem optimizer hem de adım sayısı farkını içeriyor.
  - Özet, optimizer olarak yalnızca AdamW'yi belirtiyor, baseline farkını söylemiyor.
  - Baseline'ın varsayılan optimizer'ı metinde adlandırılmamış. Bu bilgi doğrulanamıyor.
  - Aynı NMS zaman aşımı sorunu baseline'ı da etkilemiş olabilir. Rastgele modelde bu etki ~2,4 puandı (aşağıda).
- **Tür:** Belirsizlik — açıklama gerekli; Belirsizlik — ek analiz gerekli (yalnızca çıkarım).
- **Öneri (gönderim öncesi zorunlu):**
  - Baseline'ın optimizer ve epoch bilgilerini yazın.
  - Baseline ağırlığını Tablo 4'teki aynı protokolle (10 sn NMS zaman aşımı, conf 0,001) yeniden değerlendirin. Bu yeni eğitim gerektirmez.
  - Mümkünse baseline'ı AdamW ile yeniden eğitmek gönderim sonrası geliştirme olabilir.

**3. Veri sızıntısı ve zamansal bağımlılık denetlenmemiş; XAI kümesi için çakışma raporu yok**
- **Sorun:**
  - Başlangıç eğitim/doğrulama/test bölümlerinin videodan nasıl ayrıldığı yazılmamış (rastgele kare mi, ardışık segment mi).
  - SHA-256 denetimi yalnızca rastgele küme için rapor edilmiş.
  - XAI havuzunun (900 kare, videodan ayrıca çıkarılmış) test ve doğrulama karelerinden zaman olarak uzaklığı belirtilmemiş.
  - 0,75 sn aralık kuralı yalnızca seçilen kareler arasında geçerli.
  - 1.142 görüntülük koleksiyonun aynı videodan olup olmadığı yazılmamış.
- **Yer:** "Data collection and examination of ethical principles".
- **Neden önemli:** ~30 fps videoda komşu kareler neredeyse aynıdır. Yeniden çıkarılmış karelerde bayt düzeyinde SHA-256 çakışması hiçbir şey göstermez. Rastgele havuz test karelerinin zamansal komşularını içeriyorsa rastgele model yapay olarak avantajlı olur. Aynısı XAI havuzu için de geçerli olabilir. Test mAP50'lerinin %94–96 gibi tavana yakın olması bu endişeyi artırıyor. Bu, 2,51 puanlık farkı yorumlanamaz kılabilir.
- **Tür:** Belirsizlik — ek analiz gerekli (yeni eğitim gerektirmez).
- **Öneri (gönderim öncesi zorunlu):**
  - Bölümleme yöntemini ve kaynak videoyu açıklayın.
  - Her iki ekleme kümesi için, her test karesinin en yakın eğitim karesine zaman farkını ve/veya bir benzerlik ölçüsünü (pHash/SSIM) raporlayın.
  - Yakın kopyaları dışarıda bırakıp sonuçları yeniden raporlayın. Yeniden eğitim gerekirse bunu sınırlılık olarak yazıp gönderim sonrasına bırakın.

**4. Belirsizlik ölçümü yok ve değerlendirme protokolü duyarlılığı fark büyüklüğünde**
- **Sorun:** Tek seed, tek koşu, güven aralığı yok. Üstelik rastgele modelin skoru yalnızca NMS zaman aşımı ayarıyla 0,6932 → 0,7168 (~2,36 puan) kaydı. Bu, başlık farkı olan 2,51 puanla aynı mertebede.
- **Yer:** "Model of the Research", Tablo 2–4, Özet.
- **Neden önemli:** Değerlendirme ayarı duyarlılığı bile bu büyüklükteyse, farkın bir kısmı tamamen ölçümsel olabilir. Yeniden değerlendirme bir sonuç görüldükten sonra yalnızca uyarı veren model için yapılmış gibi görünüyor. Bunun XAI için de aynı sıraya göre yapılıp yapılmadığı metinde belirtilmemiş. Taşıt (347 kutu) ve özellikle insan (103 kutu, 35 görüntü) sınıfı için test küçük.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:**
  - **Gönderim öncesi zorunlu (yeniden eğitim yok):** Mevcut ağırlıklarla test görüntüleri üzerinde bootstrap güven aralığı (genel ve sınıf bazlı mAP50-95). İlk XAI değerlendirmesinde de NMS uyarısı olup olmadığını belirtin.
  - **Gönderim sonrası / zaman olursa:** Her koşul için en az 3 seed.

**5. Etiket kaynağı ve etiketleme tutarlılığı iki ekleme arasında eşit değil**
- **Sorun:** XAI görüntülerini yazarlar elle etiketlemiş (nasıl, kaç kişi, hangi kurallarla belirtilmemiş). Rastgele görüntüler ise kaynağı ve etiketleme protokolü bilinmeyen "mevcut etiketli koleksiyondan" geliyor.
- **Yer:** "Data collection…", "Analysis of the research problem".
- **Neden önemli:** Test etiketleri büyük olasılıkla o mevcut koleksiyonla aynı süreçten geliyor (metinde "existing image/label pairs" deniyor, ancak aynı koleksiyon olduğu açıkça yazılmamış). Kutu stili (sıkılık, kalabalık gruplama, kısmi görünen nesneler) uyuşmazlığı sıkı IoU eşiklerinde (mAP50-95) rastgele modele sistematik avantaj, XAI'ya dezavantaj verebilir. mAP50 farkı 1,49, mAP50-95 farkı 2,51 puan ve bu örüntü bu açıklamayla uyumlu. Bu hipotez metinde doğrulanamıyor.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri (gönderim öncesi zorunlu):** Etiketleme sürecini, etiketleyen sayısını, kuralları ve test etiketlerinin kaynağını yazın. Mümkünse XAI etiketlerinden küçük bir örneklemi ikinci bir kişiyle kontrol edin (gönderim sonrası olabilir).

### Önemli eksikler

**6. Seçim skorunun hata yakalama ile ilişkisi gösterilmemiş; TV tanısı döngüsel**
- **Sorun:** Yazarlar hata-korelasyon analizi yapılmadığını belirtiyor, ancak mevcut veriyle yapılabilecek ucuz bir kontrol yapılmamış. TV tanısında yüksek-drift grubunun ortalama eşleştirme IoU'su da daha düşük (0,609 vs 0,695).
- **Yer:** "Analysis of the research problem", Şekil 1.
- **Neden önemli:** Düşük IoU, drift skorunun belirli ölçüde eşleştirme/hizalama hatasını ölçüyor olabileceğini düşündürür. Yani seçilen kareler "modelin duyarlılığı değişen" değil "hizalaması bozuk" kareler olabilir. Bu, yöntemin temel varsayımına zarar verir.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:**
  - **Gönderim öncesi (yalnızca çıkarım):** Baseline modelin 100 XAI karesi ile 100 rastgele kare üzerindeki hatalarını (FN/FP, mAP) karşılaştırın. Bu, seçimin gerçekten "daha zor" kareler bulup bulmadığını gösterir.
  - TV tanısı ya sadeleştirilip "yalnızca betimleyici" diye etiketlenmeli ya da çıkarılmalıdır.

**7. Yöntem yeniden üretilebilir biçimde tanımlanmamış**
- **Sorun:** D ve O skorlarının formülü yok. "Hedef yanıt"ın hangi detector skoru olduğu, maskeleme dolgu değeri, "rank" yönü, ORB/homografi kalite ölçütleri (inlier oranı, hata) ve Ultralytics sürümü, augmentasyon ve gerçekte koşulan epoch sayısı yazılmamış. Kod/veri erişim ifadesi de yok; özetteki "tekrarlanabilir" ifadesi bu yüzden zayıf.
- **Yer:** "Conceptual Framework", "Analysis of the research problem", "Model of the Research".
- **Neden önemli:** Okuyucu ne yöntemi ne de karşılaştırmayı yeniden üretebilir.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri (gönderim öncesi zorunlu, deney gerektirmez):** Formülleri ve eksik ayarları ekleyin; mümkünse kod/seçim kaydı paylaşımı hakkında bir cümle yazın.

**8. Açıklama (explanation) geçerliliği yalnızca beyanla sınırlandırılmış**
- **Sorun:** Yazarlar weight-randomization kontrolü yapılmadığını belirtiyor. Ancak seçim skoru tamamen bu haritalara dayanıyor.
- **Yer:** "Ethical System and Ethical Behavior".
- **Neden önemli:** Nesne tespit edicilerde saliency sanity check'leri üzerine çalışmalar var ve bunların sonuçlarının açıklama yönteminden çok modele bağlı olabileceğini bildiriyor (örn. [2306.02424]). Bu, haritaların sıralama için güvenilirliğinin kendiliğinden varsayılamayacağını gösteren bir bağlam sunuyor. Özetleri dışında içeriğini doğrulayamadım. Yazarlar bunu kısıtlama olarak daha açık tartışabilir.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:** Gönderim öncesi yalnızca bu çalışmayı ilgili literatüre bağlayan bir cümle. Gerçek sanity check gönderim sonrası geliştirme.

**9. Veri kaynağı ve izin belirsizliği**
- **Sorun:** Videonun kim tarafından, hangi izinle çekildiği, paylaşılabilirliği ve 1.142 görüntülük etiketli koleksiyonun kaynağı/lisansı metinde yok. Kişiler görünüyor.
- **Yer:** Etik bölümü, Data collection.
- **Neden önemli:** Metin bunu dürüstçe kabul ediyor ve herkese açık yayın iddiasında bulunmuyor. Ancak doğrulanamayan veri kaynağı hem geçerlilik (madde 3, 5) hem etik açısından belirsizlik yaratıyor.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri (gönderim öncesi zorunlu):** Kayıt sahibini/kaynağı, kayıt koşulunu ve koleksiyonun kaynağını/lisansını bir cümleyle yazın. Çıktılarda yüz/plaka paylaşılmıyorsa bunu belirtin.

**10. Sonuç bölümü katkıyı belirsizleştiriyor ve sınıf bulgusu gerekçelendirilmiyor**
- **Sorun:** Sonuç, "ne yapıldı"ya indirgenmiş. Sınıf-körlüğü gözlemi ve XAI'nın daha fazla insan kutusuna (529 vs 374) rağmen insan mAP50-95'te rastgeleden farksız (74,43 vs 74,73) olması vurgulanmıyor. İkincisi de karıştırıcı etkenlerle çıkarım yapılamayacak bir gözlem, ama dürüstçe raporlanabilir.
- **Yer:** SONUÇ, Özet.
- **Neden önemli:** Okuyucu "bu çalışmadan ne öğrendim?" sorusuna yanıt bulamıyor.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri (gönderim öncesi):** Sonuçta üç açık ve temkinli gözlem listeleyin. Ayrıca sınıf-eşleştirilmiş bir rastgele ekleme (yalnızca insan içeren 100 görüntü, mevcut 861 havuzdan) eğitimi, sınıf kaynaklı açıklamayı ayırmak için çok daha bilgilendirici olur. Bu 200 görüntülük bir eğitimdir. Zaman kalırsa 12 Kasım'a kadar eklenebilir, aksi halde gönderim sonrası geliştirme olarak sınırlılıklara yazılmalı.

**11. İlgili çalışma zayıf**
- **Sorun:** Video/anahtar-kare seçimi ve detector aktif öğrenmesi için yalnızca birkaç genel referans var; AdamW ve YOLO11 için uygun atıflar yok.
- **Yer:** GİRİŞ, KAYNAKÇA.
- **Neden önemli:** Konumlandırma eksik. Örneğin 3B tespitte çeşitlilik tabanlı aktif öğrenmeyi inceleyen bir çalışma var ([2205.07708]) ve farklı bir alan olsa da, tespit için aktif öğrenmenin bütçeye göre değerlendirme çerçevesine örnek verebilir. Doğrudan karşılaştırılabilir değil.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** Gönderim öncesi 2–3 yakın referans eklemek yeterli.

### Küçük düzeltmeler

- Tam metinde Bodur'un unvanı yok; başvuru formunda "Öğr. Gör." var. Yazar bilgilerini eşitleyin.
- Türkçe ve İngilizce anahtar kelimeler farklı. Tam metinde "occlusion sensitivity" ve "XAI" var, formda yok. Formda "object detection" var, tam metinde "person/vehicle detection".
- Video süresi: 10.416 kare / 29,97 fps ≈ 347,5 sn ≈ 5 dk 47,5 sn. Metin "yaklaşık 5 dk 46 sn" diyor. Küçük tutarsızlık.
- Başlıklar ikili ve yinelenen (INTRODUCTION/GİRİŞ, REFERENCES/KAYNAKÇA). Kongre şablonuna uygunluğunu kontrol edin. Template alt başlıkları ("Ethical System…", "The Concept of Intelligence…") içerikle örtüşmüyor.
- Şekil 1 etiketleri aksansız Türkçe ("ONCEKI", "SIMDI", "YUKSEK") ve alt yazı İngilizce. Şekilde gösterilen TV değerleri (0,296; 0,135) örnek, metindeki 0,279/0,153 ise medyan. Bunu alt yazıda belirtin.
- "mAP50–95" (en dash) ve "mAP50-95" (tire) karışık. 0,6932 gibi oran gösterimi ile % gösterimi karışık. Birini seçin.
- Tablo 4 bilgisi tek cümleye indirilebilir.
- Zhu vd. (2018) URL'si ".py" ile bitiyor ve kesilmiş görünüyor; kontrol edin. Yamani vd. (2024) künyesini bağımsız doğrulayamadım.
- AdamW ve Ultralytics sürümü için atıf/sürüm ekleyin.
- Özet 200–300 kelime sınırında mı kontrol edin; çıkarımdan kesin sayamıyorum.
- Yazı tipi, boyut, satır aralığı ve minimum 4 sayfa koşulları ve %30 benzerlik sınırı metin çıkarımından doğrulanamıyor.

### Karar

**Majör revizyon**

Gerekçe: Bu bir kongre bildirisi olduğundan geniş benchmark, çoklu ablasyon veya onlarca deney beklemiyorum. Tek videolu bir pilot, açıkça pilot olarak sunulursa kabul edilebilir bir standarttır. Yazarların sınırlılıkları açıkça yazması da olumlu. Ancak mevcut hâliyle bildiri üç noktada bilimsel güvenilirlik eşiğinin altında kalıyor:

1. Başlık ve başvuru formu çalışmanın gösterdiğinden fazlasını vaat ediyor ve iki belge arasında tutarsız.
2. Baseline eşleşmemiş. Zamansal sızıntı ve etiket kaynağı farkı denetlenmemiş. Güven aralığı yok ve değerlendirme duyarlılığı fark büyüklüğünde.
3. Yöntem yeniden üretilemeyecek kadar eksik tanımlı.

Bunların büyük kısmı yeni eğitim gerektirmeyen düzeltmelerle giderilebilir: metin netleştirme, bootstrap CI, baseline'ın aynı protokolle yeniden değerlendirilmesi, yakın kopya/zaman aralığı analizi, baseline hata analizi. Bunlar yapılırsa ve sonuç kısmı gerçekte desteklenen gözlemlere (özellikle sınıf-körlüğü) odaklanırsa bildiri minör revizyon düzeyine yaklaşır. Bu karar, gerçek MEETCON kararı değil, simülasyon hakem kararıdır.
