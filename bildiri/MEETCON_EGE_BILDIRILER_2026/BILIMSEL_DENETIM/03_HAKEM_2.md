# 03 — HAKEM 2 — Bilimsel Deney ve İstatistik Uzmanı

**Kod adı:** `bravo` · **Değerlendirilen:** MEETCON_EGE_5_TAM_METIN_2026.docx + MEETCON_EGE_5_OZET_BILDIRI_2026.docx · **Tarih:** 05.11.2026

> **Simülasyon uyarısı:** Bu rapor, gerçek bir MEETCON-EGE hakem kararı **değildir**. Bildiriyi gönderim öncesinde denetlemek için yapılmış bir simülasyon değerlendirmesidir.
>
> **Süreç:** `paper-review` Skill'inin paralel hakem yöntemi kullanıldı. Her hakem ayrı bir `claude -p` sürecinde (model: Sonnet) çalıştı ve diğer hakemlerin raporlarını görmedi. Hakemlere tam metin ve özet dosyasının metin çıkarımı, resmî kongre koşulları (meetcon.org/meetcon-ege, 05.11.2026) ve rol tanımı verildi. Araç izni yalnızca arXiv araması (Hakem 3 için ek olarak WebSearch) ile sınırlıydı; izin denetimini atlayan bir bayrak kullanılmadı. Skill'in varsayılanından iki fark var: (1) Rastgele "mercek" yerine kullanıcı tarafından tanımlanan sabit roller kullanıldı; tohum (SEED) yalnızca tonu belirledi. (2) Rapor dili Türkçedir. Hakem metni aşağıda **değiştirilmeden** verilmiştir.
>
> **Bağımsızlık sınırı:** Rol tanımları koordinatör tarafından yazıldı. Hakem 1 ve Hakem 4'ün rol metinleri, koordinatörün ön incelemede fark ettiği bazı konulara (optimizer=auto, XAI karelerindeki taşıtlar, şablon alt başlıkları) dikkat çekiyordu. Bu nedenle bu konularda hakemler arasındaki görüş birliği kısmen yönlendirilmiş olabilir.
>
> **Koordinatör doğrulama notları (hakem metnini değiştirmez):**
> - Hakemin "benim bilgime dayanır, doğrulanmalı" dediği iki nokta Ultralytics kaynak koduyla **doğrulandı**: (i) `optimizer=auto` → AdamW, lr0 = 0,001667 (nc = 2, iterasyon < 10.000); (ii) `nbs=64` → batch 2'de `accumulate = 32`. Isınma döneminde birikim 1'den artarak başladığı için hakemin hesapladığı yaklaşık 78/156 güncelleme bir alt kestirim niteliğindedir. Asıl değerler deneyde kullanılan sürüme bağlıdır ve loglarla teyit edilmelidir.
> - "1.142 − 861 = 281" çıkarımı hakemin kendi hipotezidir; metinden doğrulanamaz.

---

## Hakem raporu (özgün metin)

SEED: e85e4e120bb7d699b5b85cb99af852af

TUTUM: Hasımsal (int("5e", 16) = 94; 94 mod 3 = 1)

*Bu rapor bir **simülasyon hakem kararıdır**; gerçek MEETCON kararı değildir. Rapor yalnızca bildirinin beyanlarına dayanır. Log, kod ve veri setine erişimim yoktur.*

---

### Özet değerlendirme

Bildiri, tek bir drone videosunda (10.416 kare, ~5 dk 46 sn) YOLO11n için üç koşulu karşılaştırıyor:
- 100 görüntülük baseline,
- baseline + ORB/RANSAC hareket telafili, occlusion-sensitivity tabanlı "zamansal sürüklenme" skoruyla seçilmiş 100 kare (XAI 200),
- baseline + 1.142 görüntülük mevcut etiketli koleksiyondan seed=42 ile çekilmiş 100 görüntü (Random 200).

Ana bulgu şu: Random 200 genel mAP50–95'te XAI 200'ün 2,51 puan üzerindedir (71,68 ve 69,17). Baseline 66,79'dur. Yazarların dili alışılmadık ölçüde temkinli: nedensellik, genelleme ve etiketleme süresi iddiası yok. Bu bir artıdır.

Hasımsal bir tutumla ana sonucun yanlış olduğunu varsaydım. Aşağıdaki dört senaryo, tablodaki sıralamayı yöntemden bağımsız olarak üretebilir:
1. Test karelerinin komşuları havuzlara sızmıştır.
2. XAI karelerindeki görünür taşıtlar etiketlenmemiştir.
3. Baseline ile 200'lük modeller farklı değerlendirme protokolleriyle ölçülmüştür.
4. Fark seed gürültüsü düzeyindedir.

Bildiri bu senaryoların hiçbirini dışlayacak kanıt sunmuyor. Sayılar kendi içinde tutarlı, ancak sıralamanın yöntemden kaynaklandığına dair kanıt düzeyi düşüktür. Bunu yazarlar da kısmen kabul ediyor.

**Tablo içi tutarlılık kontrolleri (kendi hesabım):**
- **Genel mAP50–95 = sınıf ortalaması:** Baseline (66,43+67,16)/2 = 66,795; XAI (74,43+63,91)/2 = 69,17; Random (74,73+68,63)/2 = 71,68. Üçü de tutuyor.
- **Farklar:** 69,17−66,79 = 2,38; 71,68−66,79 = 4,89; 71,68−69,17 = 2,51. Hepsi doğru.
- **P/R sınıf ortalamaları:**
  - XAI precision (91,1+97,0)/2 = 94,05; metinde 94,04.
  - XAI recall (98,1+83,1)/2 = 90,6; metinde 90,57.
  - Random precision (97,0+89,8)/2 = 93,4.
  - Random recall (94,5+96,0)/2 = 95,25; metinde 95,24.
  - Tablo ve metin uyumlu, "all" satırı makro ortalamadır.
- **Test kutuları:** 103+347 = 450. Doğru.
- **Fark ayrıştırması:** Genel 2,51 puanlık fark = ½(−0,30 [person] + −4,72 [vehicle]) = −2,51. Yani farkın 2,36 puanı (%94) vehicle sınıfından gelir; person sınıfı farkı 0,30 puandır. Bu, "seçim yöntemi farkı" yerine esasen "vehicle sınıfı farkı" olduğunu gösterir.
- **Video süresi–kare–fps:** 10.416/29,97 = 347,5 sn (5 dk 47,5 sn). 346 sn × 29,97 = 10.370 kare. Aradaki ~46 kare (~1,5 sn) "yaklaşık" ifadesiyle açıklanabilir, ama net değildir.

### Güçlü yönler

1. Eşleşmeyen havuz, sınıf dağılımı ve optimizer farkları gövde metinde ve özette açıkça sınırlılık olarak beyan edilmiştir. Nedensel iddia kurulmamıştır.
2. Test seti iki 200'lük model için sabittir (100 görüntü, 450 kutu). Sınıf bazında kutu sayıları verilmiştir (Tablo 3).
3. NMS zaman aşımı uyarısı gizlenmemiştir. İlk random sonucu (~0,6932) ile nihai sonuç (0,7168) ayrı belirtilmiş ve karıştırılmamıştır.
4. Güven eşiği, NMS IoU, max detections ve imgsz gibi ayarlar iki 200'lük model için eşleştirilmiş ve Tablo 4'te verilmiştir.
5. SHA-256 yönteminin sınırı (yakın kopyaları yakalamaz) ve tek video kaynaklı bağımlılık metinde açıkça yazılmıştır.
6. XAI haritası "nedensel açıklama" değil "operasyonel duyarlılık ölçümü" olarak sunulmuştur. Dairesel TV tanılaması (10 çift) da bağımsız kanıt sayılmamıştır.
7. Tek bildiri için seçim kuralı (rank birleşimi, 0,70/0,30 ağırlık, 0,75 sn aralık, 0,80 güven eşiği) sayısal olarak verilmiştir.

### Kritik eksikler

**1. Veri bölme biçimi belirtilmemiş; havuzların test karelerine zamansal komşuluğu denetlenmemiş (sızıntı riski)**
- **Sorun:** 100/50/100 bölmesi aynı videodan yapılmıştır. Bölmenin nasıl yapıldığı (ardışık bloklar mı, rastgele mi) yazılmamış. 900 karelik XAI havuzunun ve 861 adaylık random havuzun test/doğrulama karelerinin zamansal komşularını dışlayıp dışlamadığı da yazılmamıştır.
- **Yer:** Methodology → "Data collection…" paragrafları. Bölme prosedürü metinde yok.
- **Neden önemli:**
  - 250 etiketli kare 10.416 kareye tek tip dağılsa ortalama aralık ~42 kare (~1,4 sn) olur. 900 karelik havuzda ~11,6 kare (~0,39 sn) ve 1.142 görüntülükte (videonun tamamını kapsadığı varsayılırsa) ~9,1 kare (~0,30 sn) olur.
  - Bu aralıkta komşu kareler neredeyse aynı sahnedir. Test karesinin görsel ikizi eğitime girebilir.
  - SHA-256 kontrolü yalnızca bayt-bayt aynı dosyaları yakalar. XAI havuzu "ayrı çıkarılmış" ve yeniden boyutlandırılmış olduğundan, test karesinin yeniden çıkarılmış hâli bile hash'te eşleşmez.
  - Metin SHA kontrolünü yalnızca random küme için beyan ediyor. XAI karelerinin test/doğrulama ile örtüşme denetimi belirtilmemiş.
  - Sızıntı iki kolda eşit olmayabilir, bu yüzden sıralamayı da etkileyebilir.
  - 1.142 − 861 = 281. Hariç tutulan 250 başlangıç karesi bu koleksiyonun içindeyse (olası görünüyor, ancak doğrulanamıyor) koleksiyon aynı kaynaktan gelir. Bu, "bağımsız bir koleksiyon" izlenimini zayıflatır.
- **Tür:** Belirsizlik — açıklama gerekli (bölme protokolü ve koleksiyon kaynağı); denetim için ek analiz de gerekli.
- **Öneri:**
  - *Gönderim öncesi zorunlu (açıklama):*
    - Bölme prosedürünü, kare indekslerinin zaman dağılımını ve 1.142 görüntülük koleksiyonun kaynağını (aynı video mu, başka uçuşlar mı) yazın.
    - Aksi hâlde sonuçları "aynı videoya iç-dağılım sonucu" diye çerçeveleyin.
  - *Gönderim sonrası:*
    - Her eğitim karesinin en yakın test karesine zaman farkını (sn) raporlayın.
    - Test çevresinde ±N sn tampon dışlaması veya zaman-bloklu bölme yapın.
    - Perceptual hash veya SSIM ile yakın-kopya taraması ekleyin.

**2. Baseline, 200'lük modellerle aynı değerlendirme protokolünde yeniden ölçülmemiş; protokol duyarlılığı fark büyüklüğündedir**
- **Sorun:** Baseline "daha önceki sabit test değerlendirmesinden" taşınmış, NMS-timeout'lu protokolle yeniden çalıştırılmamıştır. Random modelin ilk değerlendirmesi protokol düzeltmesiyle 0,6932'den 0,7168'e (+2,36 puan) çıkmıştır.
- **Yer:** "Model of the Research", son iki paragraf; Tablo 2.
- **Neden önemli:**
  - Yalnızca değerlendirme protokolü değişince 2,36 puan oynamıştır. Bu, XAI–Random farkına (2,51) neredeyse eşittir.
  - Metne göre ilk protokolde (mAP50–95 ≈ 0,6932) Random, XAI'nin 0,6917 olan değerini yalnızca ~0,15 puan geçerdi. XAI'nin ilk değerlendirme sonucu belirtilmemiştir, bu yüzden bu karşılaştırma doğrulanamaz.
  - Baseline'ın değerlendirmesinde uyarı olup olmadığı belirtilmemiştir. Uyarı varsa baseline düşük ölçülmüş olabilir ve "+2,38 / +4,89 puan" kazanımlar şişmiş olabilir.
  - Baseline'ın conf/NMS IoU/imgsz ayarlarının 200'lük modellerle aynı olduğu da yazılı değildir.
  - Yani iki ana karşılaştırma da protokol farkıyla kirlenmiş olabilir.
- **Tür:** Kesin hata (karşılaştırma tasarımı eşit değil; metnin kendisi bunu söylüyor).
- **Öneri:** *Gönderim öncesi zorunlu* ve eğitim gerektirmez. Baseline'ı Tablo 4 ayarlarıyla, uzun NMS süresiyle yeniden değerlendirin. Tüm üç model için sınıf bazında P/R/mAP50 de verin; baseline için sınıf bazlı P/R/mAP50 şu an yok.

**3. XAI ekleme kümesinde sıfır taşıt etiketi: etiketleme protokolü belirsiz, vehicle sonuçları bu yüzden yorumlanamıyor**
- **Sorun:** 100 XAI karesinde 529 person ve 0 vehicle etiketi var; test setinde ise kutuların %77'si (347/450) vehicle. Karelerde görünür taşıt var mıydı, varsa neden etiketlenmedi?
- **Yer:** "Analysis of the research problem", son paragraf; Tablo 1; Tablo 3; tekrar-test P/R paragrafı.
- **Neden önemli:**
  - Metin sıfır vehicle'ı "uygulamanın bir özelliği" olarak açıklıyor (yalnızca person eşleşmeleri). Bu, karelerde taşıt olmadığı anlamına gelmez.
  - Taşıt görünür ama etiketlenmediyse bunlar eğitimde arka plan olarak öğretilir. Bu bir etiket gürültüsü ve düzensiz etiketleme sorunudur, "sınıf dengesizliği" değildir.
  - Gözlem bu yorumla uyumludur ama onu kanıtlamaz:
    - XAI'de vehicle recall %83,1 iken Random'da %96,0'dır. 347 kutu üzerinde ~288 ve ~333 kutu eder, yani ~45 kutu fark.
    - XAI'nin vehicle mAP50–95'i baseline'ın 3,25 puan altındadır (63,91 ve 67,16).
    - Vehicle için hiçbir yeni etiket eklenmediği hâlde performans düşmüştür.
  - Bu, 2,51 puanlık farkın %94'ünü açıklayan bileşendir (bkz. özet).
  - Kıyaslama için başlangıç 100 görüntüdeki sınıf dağılımı (person/vehicle kutu sayısı) ve doğrulama kümesinin dağılımı da verilmemiştir. Tablo 1 yalnızca eklenen kutuları gösteriyor, 200'lük eğitim kümelerinin toplam sınıf sayıları bilinmiyor.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:**
  - *Gönderim öncesi zorunlu:* Etiketleme kuralını yazın (yalnızca person mu, tüm sınıflar mı). XAI karelerinde görünen ancak etiketlenmeyen taşıt olup olmadığını bildirin. Tüm bölmelerin (başlangıç eğitimi, doğrulama, test, iki ek küme) sınıf bazlı toplam kutu ve görüntü sayılarını tek tabloya koyun.
  - *Gönderim sonrası:* Taşıtlar görünüyorsa XAI karelerine taşıt etiketlerini ekleyip modeli yeniden eğitin. Bu, seçim etkisini sınıf kapsamından ayırmanın en ucuz yoludur.

**4. Tek seed, tek koşu, güven aralığı yok; sıralama gürültü düzeyinde olabilir**
- **Sorun:** Her koşul seed=42 ile bir kez eğitilmiş. Test setinin güvensizliği (person için 35 görüntü/103 kutu) ve eğitim rastgeleliği ölçülmemiştir.
- **Yer:** Tablo 2, Tablo 3; "Findings" son paragrafı; Sonuç.
- **Neden önemli:**
  - Person mAP50–95 farkı 0,30 puandır (74,43 ve 74,73), üç görüntülük etiket yerleşimi farkıyla bile oynayabilir.
  - Genel fark ise esasen vehicle'dan gelen tek bir koşu farkıdır.
  - Vehicle recall için ham kutu düzeyinde binom SE ≈ √(0,831·0,169/347) ≈ 2,0 puan ve √(0,96·0,04/347) ≈ 1,05 puandır. 12,9 puanlık recall farkı bu gürültünün oldukça üstündedir (yaklaşık 5–6 SE). Ancak kutular 70 görüntüde ve tek videoda kümelenmiştir, bu yüzden gerçek belirsizlik daha büyüktür ve ölçülmemiştir.
  - Genel mAP50–95 farkı için ise böyle bir hesap yapılamaz, çünkü mAP için dağılım verisi yok.
  - Yazarlar bunu "istatistiksel olarak kanıtlanmış değil" diye doğru belirtiyor. Ancak Özet ve Sonuç'ta "en yüksek skor Random" cümlesi hâlâ sıralama okutuyor.
- **Tür:** Belirsizlik — ek analiz gerekli.
- **Öneri:**
  - *Gönderim öncesi zorunlu, eğitim gerektirmez:* Test tahminlerinden görüntü düzeyinde bootstrap ile mAP50–95 farkı için güven aralığı hesaplayın. Eşleştirilmiş fark kullanın.
  - *Gönderim sonrası:* Her koşul için 3–5 seed ile eğitin ve ortalama ± standart sapma verin.

**5. Eğitim bütçesi ve optimizer karşılaştırması: baseline "varsayılan" ayarı belirsiz, 200'lük modeller iki kat adım alıyor**
- **Sorun:** Baseline'ın optimizer'ı "kaydedilmiş varsayılan" olarak anılıyor ve 200'lük modellerden farklı olduğu söyleniyor. Adım sayıları da farklı. Bu fark doğrudan nicelendirilmemiş.
- **Yer:** "Model of the Research", ilk paragraf.
- **Neden önemli:**
  - Batch 2 ve ≤50 epoch için maksimum iterasyon 100 görüntüde 50×50 = 2.500, 200 görüntüde 5.000'dir (iki kat).
  - Ultralytics varsayılan nominal batch 64 kullanıyorsa gradyan birikimi ~32 olur. O durumda optimizer güncellemeleri çok az kalır (yaklaşık 78 ve 156). Bu ayrıntı bildiride yok; Ultralytics belgelerine dair benim bilgimdir ve doğrulanmalıdır.
  - Bildirilen lr = 0,001667, Ultralytics `optimizer=auto` formülünün (0,002×5/(4+nc), nc=2) çıktısıyla örtüşüyor. Bu da benim bilgime dayanır ve doğrulanmalıdır. Doğruysa baseline de aynı AdamW ve lr ile eğitilmiş olabilir; o zaman "optimizer farkı" yalnızca görünüşte olabilir. Bu durumda asıl karıştırıcı, eğitim adımı sayısıdır.
  - Early stopping (patience 20) ve en iyi epoch her koşul için belirtilmemiş. Üç modelin ne kadar eğitildiği ve yakınsayıp yakınsamadığı bilinmiyor.
  - Augmentation (mosaic vb.), versiyon (Ultralytics sürüm numarası), pretrained ağırlık adı da metinde yok.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** *Gönderim öncesi zorunlu (açıklama):* Baseline'ın gerçek optimizer/lr/epoch/en iyi epoch bilgisini ve Ultralytics sürümünü bildirin. Baseline'ı 200'lük kolların optimizer'ıyla ve eşit adım bütçesiyle yeniden eğitmek *gönderim sonrası* yapılabilir.

### Önemli eksikler

**6. Karşılaştırma adil değil: havuzlar, etiket maliyeti ve seçim ilkesi farklı**
- **Sorun:** Random kol, ayrı ve önceden etiketli bir koleksiyondan geliyor; XAI kol, 900 karelik etiketsiz havuzdan geliyor. İkisi aynı aday kümesinden çekilmemiştir.
- **Yer:** Giriş; "Data collection", üçüncü paragraf; Sonuç.
- **Neden önemli:**
  - Random kolun 374 person/38 vehicle dağılımı farklı bir veri kaynağına işaret edebilir. Metin bu kaynağın dağılımını ve alanını yazmıyor.
  - Random kol, XAI'nin 900 karesinden bağımsız bir uzun kuyruğa erişiyor. Fark "seçim kuralı" değil "havuz" farkı olabilir.
  - Metin bunu "yalnızca seçim yöntemine bağlanamaz" diye zaten itiraf ediyor. Ancak başlık ("XAI Frame Selection") ve form başlığı ("Aktif Öğrenme") daha güçlü bir çerçeve çiziyor.
  - Seçim yalnızca güven ≥0,80 olan person eşleşmelerinden geliyor. Model zaten emin olduğu örnekleri sıralıyor. Bu, belirsizlik tabanlı aktif öğrenmenin tersidir. Hata ve zor örnek yakalama kapasitesi ölçülmemiştir.
  - Çeşitlilik tabanlı aktif öğrenme literatürü, seçimin çeşitlilik ve bilgi ölçütlerine dayanmasını tartışır (örn. [2205.07708]); bu bildirideki yalnızca 0,75 sn zamansal aralık kuralı çeşitliliği güvence altına almaz.
- **Tür:** Belirsizlik — ek analiz/deney gerekli.
- **Öneri:**
  - *Gönderim öncesi zorunlu:* Başlığı ve form başlığını bulguyla uyumlu hâle getirin ("aktif öğrenme" ifadesini kaldırın veya "frame-ranking workflow, pilot" ifadesine çevirin). Random havuzun kaynağını ve sınıf dağılımını açıklayın.
  - *Gönderim sonrası:* Aynı 900 kareden rastgele 100 kare seçip etiketleyin (kontrol kolu).

**7. XAI kolunun çıktısının "yöntem" bileşenlerine ayrıştırılamaması**
- **Sorun:** Homografi telafisi, occlusion haritası ve sıralama ağırlıkları ayrı ayrı sınanmamıştır. Metin bunu doğru beyan ediyor.
- **Yer:** "Concept of Intelligence…", son paragraf; "Analysis…".
- **Neden önemli:** Zamansal sürüklenme skorunun sıradan bir "kare farkı" veya "güven düşüklüğü" skorundan ayırt edici bir değer katıp katmadığı bilinmiyor. Dolayısıyla başlıktaki "camera-motion-compensated XAI" ifadesi, değerlendirilen deneyle desteklenmiyor.
- **Tür:** Belirsizlik — ek analiz/deney gerekli.
- **Öneri:** *Gönderim sonrası:* Aynı havuzdan en azından basit bir güven-tabanlı veya kare-farkı tabanlı seçimle karşılaştırın. Gönderim öncesi için yeterli olan, bunu "yapılmadı" olarak açıkça sınırlılıkta tutmaktır (zaten var).

**8. Dairesel TV tanılaması: n=10 çift, işaret testi anlamsız**
- **Sorun:** 10 yüksek/10 düşük sürüklenme çiftinde TV medyanları 0,279 ve 0,153'tür ve 10/10 çiftte yüksek grup büyüktür. Gruplar aynı skorla kurulmuştur.
- **Yer:** "Analysis…", son paragraf; Şekil 1.
- **Neden önemli:** 10/10 için işaret testi p = 2×0,5¹⁰ ≈ 0,002'dir, ancak gruplar seçim ölçütüyle oluşturulduğundan bu p-değeri anlamsızdır. Eşleşme IoU'su da farklıdır (0,609 ve 0,695). Yazarlar bunu doğru ele alıyor. Yine de raporlamak yerine ek (supplementary) malzemeye taşınabilir.
- **Tür:** Belirsizlik — açıklama gerekli.
- **Öneri:** *Gönderim öncesi:* p-değeri verilmiyorsa böyle kalsın. Şekil 1'i "örnek" olarak etiketlemeyi sürdürün.

**9. Özet ve tam metin başlık/anahtar sözcük tutarsızlığı**
- **Sorun:** Başvuru formundaki başlıkta "Aktif Öğrenme" ve "Active Learning" geçer; tam metinde başlık "Temporal XAI Frame Selection" ve içerik aktif öğrenme iddiasından kaçınır.
- **Yer:** Belge 2, başlık tabloları ve başlık satırları; Belge 1 başlığı. Anahtar sözcükler de farklı (Belge 1'de "person detection, vehicle detection, XAI", Belge 2'de "object detection").
- **Neden önemli:** Aynı çalışmanın iki gönderimi farklı kapsam iddia ediyor. Form başlığı, bulgularla desteklenmeyen daha güçlü bir çerçeveyi duyuruyor.
- **Tür:** Kesin hata.
- **Öneri:** *Gönderim öncesi zorunlu:* Başlıkları tek biçime getirin.

### Küçük düzeltmeler

- Video süresi/fps/kare: 10.416 kare ve 29,97 fps, 347,5 sn eder. "5 dk 46 sn" ile uyuşmuyor. "Yaklaşık" yerine ölçülen süreyi yazın.
- Şekil 1 panel etiketleri ("YUKSEK/DUSUK/ONCEKI/SIMDI/FARK") Türkçe ve Türkçe karakter eksik, gövde metni İngilizce. Etiketleri İngilizceleştirin ve alt yazıda panel yapısını (2×3) ve TV değerlerini (0,296 ve 0,135) açıklayın.
- Üst satırda "INTRODUCTION / GİRİŞ", "REFERENCES / KAYNAKÇA" gibi çift başlıklar var. Kongre kuralı Türkçe ana başlıkları BÜYÜK harf ve kalın istiyor; çift dil bu kuralı bulanıklaştırabilir.
- Yöntem içeriği "Conceptual Framework" altındaki "Ethical System…" ve "The Concept of Intelligence and AI" başlıkları altına dağılmış (örn. homografi ve 8×8 maskeleme yöntemi). Şablondan kalan başlık adları içerikle uyuşmuyor.
- Ultralytics sürümü, commit ve pretrained ağırlık adı yok (Jocher & Qiu, 2024 yalnızca genel yazılım atfı).
- Zhu ve ark. (2018) URL'si kırpılmış görünüyor ("…ECCV2018_W27.py"); doğrulanmalı. Benim tarafımdan doğrulanamadı.
- Telefon biçimi tam metinde "+90 551 944 48 41", formda "05519444841". Tekdüze yazın. Formda "Öğr. Gör." unvanı var, tam metinde yok.
- Özet kelime sayısı (200–300) yazar tarafından sayılıp doğrulanmalı; İngilizce özet sınıra yakın görünüyor.
- Özetteki "Precision/Recall" değerleri hangi güven eşiğinde (operating point) verildiyse tabloya not düşün. Metin yalnızca "validation software's chosen operating point" diyor.
- Videonun yayın/izin durumu bilinmiyor. Yazarlar bunu doğru beyan etmiş, ancak kongreye gönderimde en azından "yayımlanmayacak" ifadesi eklenmeli.

### Karar

**Majör revizyon**

Gerekçe: Değerlendirmeyi, yalnızca doğru ve dürüst raporlamayı esas alan bir kongre bildirisi standardına göre yaptım. Dergi ölçeğinde deney zorunlu tutmuyorum. Bu bir simülasyon kararıdır, gerçek MEETCON kararı değildir. Bildirinin dili temkinli ve sayıları iç tutarlıdır, bu yüzden özet düzeyinde kitapta yer almasında sakınca görmüyorum. Ancak tam metindeki karşılaştırma tablosu şu hâliyle güvenilir değildir:

- Baseline farklı protokolle ölçülmüş olabilir (Kritik 2). Protokol değişimi tek başına 2,36 puan oynatmış, bu da headline farkına eşittir.
- Test sızıntısı denetlenmemiş (Kritik 1).
- XAI kolundaki sıfır taşıt etiketinin nedeni belirsiz (Kritik 3), oysa farkın %94'ü vehicle sınıfından geliyor.

Bu üç sorun büyük ölçüde açıklama ve eğitim gerektirmeyen yeniden değerlendirme/bootstrap ile giderilebilir. Bunlar yapılırsa ve başlıklar bulguyla uyumlu hâle getirilirse karar Minör revizyona inebilir. Çok seed'li eğitim ve aynı havuzdan random kontrol kolu *gönderim sonrası* geliştirmedir.
