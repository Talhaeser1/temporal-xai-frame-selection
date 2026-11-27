# 04 — HAKEM 3 — Özgünlük ve Literatür Uzmanı

**Kod adı:** `charlie` · **Değerlendirilen:** MEETCON_EGE_5_TAM_METIN_2026.docx + MEETCON_EGE_5_OZET_BILDIRI_2026.docx · **Tarih:** 05.11.2026

> **Simülasyon uyarısı:** Bu rapor, gerçek bir MEETCON-EGE hakem kararı **değildir**. Bildiriyi gönderim öncesinde denetlemek için yapılmış bir simülasyon değerlendirmesidir.
>
> **Süreç:** `paper-review` Skill'inin paralel hakem yöntemi kullanıldı. Her hakem ayrı bir `claude -p` sürecinde (model: Sonnet) çalıştı ve diğer hakemlerin raporlarını görmedi. Hakemlere tam metin ve özet dosyasının metin çıkarımı, resmî kongre koşulları (meetcon.org/meetcon-ege, 05.11.2026) ve rol tanımı verildi. Araç izni yalnızca arXiv araması (Hakem 3 için ek olarak WebSearch) ile sınırlıydı; izin denetimini atlayan bir bayrak kullanılmadı. Skill'in varsayılanından iki fark var: (1) Rastgele "mercek" yerine kullanıcı tarafından tanımlanan sabit roller kullanıldı; tohum (SEED) yalnızca tonu belirledi. (2) Rapor dili Türkçedir. Hakem metni aşağıda **değiştirilmeden** verilmiştir.
>
> **Bağımsızlık sınırı:** Rol tanımları koordinatör tarafından yazıldı. Hakem 1 ve Hakem 4'ün rol metinleri, koordinatörün ön incelemede fark ettiği bazı konulara (optimizer=auto, XAI karelerindeki taşıtlar, şablon alt başlıkları) dikkat çekiyordu. Bu nedenle bu konularda hakemler arasındaki görüş birliği kısmen yönlendirilmiş olabilir.
>
> **Koordinatör doğrulama notları (hakem metnini değiştirmez):**
> - Hakemin "tahminen sınırın üzerinde olabilir (kesin sayım yapılmadı)" dediği özet uzunluğu ölçüldü: **TR 235, EN 272 kelime**. İkisi de resmî 200–300 aralığında; bu madde **geçersizdir**.
> - Hakemin önerdiği kaynakların (Bengar et al. 2019 — arXiv:1908.11757; Wang et al. — arXiv:1807.00147; Lin et al. — arXiv:2205.07708; Cores et al. 2021 CAIP) künyeleri bildiriye eklenmeden önce citecheck ile doğrulanmalıdır. Bunlar hakemin arama çıktısında gördüğü çalışmalardır; koordinatör tarafından bağımsız olarak doğrulanmamıştır.
> - "11 kaynaktan yalnızca ikisi 2024" ifadesinde 2024 kaynaklarından biri yazılımdır (Jocher & Qiu); hakemli 2024 makalesi yalnızca Yamani et al.'dır (bkz. 01).

---

## Hakem raporu (özgün metin)

SEED: 03edd058811dc056f1953b0f1e6568dd

TUTUM: Şüpheci ama adil (SEED[2:4] = `ed` = 237; 237 mod 3 = 0)

*Bu rapor bir simülasyon hakem değerlendirmesidir; gerçek MEETCON kararı değildir. Hakem: charlie (HAKEM 3 — Özgünlük ve Literatür Uzmanı).*

### Özet değerlendirme

Bildiri, tek bir drone videosunda (yaklaşık 5 dk 46 sn) YOLO11n ile insan ve taşıt tespiti için eğitim karesi seçimini inceliyor. Yöntem, ORB/RANSAC homografisiyle kamera hareketini telafi edip insan tespitleri için 8×8 occlusion-sensitivity haritalarının zamansal farkından kare sıralamak. Bu yöntemle seçilen 100 kare, mevcut etiketli bir koleksiyondan rastgele seçilen 100 kareyle karşılaştırılıyor. Ana bulgu şu: rastgele ekleme overall mAP50-95'te %71,68'e ulaşırken XAI ekleme %69,17'de kalıyor (baseline %66,79). Yazarlar bu farkı seçim yöntemine bağlamıyor. Havuzlar ve sınıf dağılımları farklı, ayrıca tek tohum ve tek video var. Özgünlük açısından yöntemin kombinasyonu (kamera hareketi telafili, perturbasyon tabanlı, zamansal "drift" skoru) ilginç ve açıkça "pilot" olarak sunuluyor. Ancak çalışma "aktif öğrenme" olarak çerçevelenirken video tabanlı aktif öğrenme literatürü neredeyse hiç kullanılmamış. Ayrıca özgünlük iddiasını destekleyecek kontrollü bir kanıt yok. Dürüst sınırlılık beyanları bildirinin en güçlü yanı. Bu beyanlar, başlık ve anahtar kelimelerdeki "aktif öğrenme" çerçevesiyle tam örtüşmüyor.

### Güçlü yönler

1. Sınırlılıklar olağandışı açık ve tutarlı yazılmış: farklı aday havuzları, sınıf dengesizliği, optimizer uyumsuzluğu, tek tohum, güven aralığı yokluğu. Negatif sonuç (XAI < random) gizlenmemiş.
2. Sonuç dili ölçülü. Nedensel üstünlük, etiketleme süresi tasarrufu ve genelleme iddia edilmiyor.
3. XAI haritalarının "nedensel açıklama" olmadığı belirtiliyor; Adebayo vd. (2018) ile Petsiuk vd. (2018, 2021) doğru bağlamda kullanılmış.
4. Yöntemin RISE/D-RISE ve Grad-CAM'den farkı belirtilmiş ve tasarım sabitlerinin optimize edilmediği söylenmiş.
5. NMS zaman aşımı uyarısının ilk değeri (≈0,6932) ile nihai değerin (0,7168) ayrı raporlanması şeffaf.
6. Dairesellik sorunu olan TV-mesafesi tanılaması, açıkça "keşifsel ve kısmen döngüsel" diye etiketlenmiş.
7. Etik bölümü, videonun yayın izni ve etik kurul onayı konusunda iddiada bulunmuyor.

### Kritik eksikler

**1. Video tabanlı / zamansal tutarlılık temelli aktif öğrenme literatürü eksik; özgünlük konumlandırması doğrulanamıyor.**
- **Sorun** — Bildiri kendi yaklaşımını "zamansal XAI seçimi" olarak sunuyor ama zamansal tutarlılıkla örnek seçen, tespit için video aktif öğrenme çalışmalarını anmıyor ve bunlardan nasıl ayrıştığını anlatmıyor.
- **Yer** — GİRİŞ (3. paragraf, yalnızca Settles, Sener & Savarese ve Yamani vd. anılıyor) ve KAYNAKÇA (11 kaynak).
- **Neden önemli** — Yöntemin yeniliği (zamansal değişim sinyaliyle seçim) ancak bu hatla karşılaştırılarak değerlendirilebilir. Aramada görülen Bengar vd., "Temporal Coherence for Active Learning in Videos" (ICCV Workshops 2019; arXiv 1908.11757, https://openaccess.thecvf.com/content_ICCVW_2019/html/CVRSUAD/Bengar_Temporal_Coherence_for_Active_Learning_in_Videos_ICCVW_2019_paper.html), ardışık karelerdeki tespitlerin zamansal tutarlılığından yanlış pozitif/negatif sayısını tahmin ederek örnek seçiyor. Bu, bildirinin "zamansal ardışık eşleşmeye dayalı seçim" fikrine kavramsal olarak çok yakın. Aradığım kadarıyla sürüklenme (drift) sinyalini açıklanabilirlik haritalarından türetmek ayırt edici bir fark gibi görünüyor, ancak bunu bildiri kendisi söylemiyor ve doğrulamıyor.
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi zorunlu: Bengar vd. (2019) ve benzeri çalışmalar tartışılmalı. "Biz sinyal olarak tespit tutarlılığı yerine saliency/sensitivity haritası kaymasını kullanıyoruz" gibi bir ayrım cümlesi eklenmeli. Bunun için yeni deney gerekmiyor.

**2. Başlık ve anahtar kelimelerdeki "aktif öğrenme" çerçevesi, kanıtlanan şeyle uyumsuz.**
- **Sorun** — Özet dosyasının başlığı ve anahtar kelimeleri "Zamansal Aktif Öğrenme" diyor; tam metin başlığı ise "Temporal XAI Frame Selection". Karşılaştırmanın rastgele kolu aktif öğrenme döngüsü olmayan, önceden etiketli bir havuzdan seçim.
- **Yer** — Özet başvuru dosyası başlığı (TR/EN) ve anahtar kelimeler; tam metin başlığı; tam metnin anahtar kelime listesi ("active learning").
- **Neden önemli** — Aktif öğrenme iddiası olağan olarak etiketsiz havuzda, çok turlu veya en azından kontrollü bir tek-tur karşılaştırma ister. Bu çalışmada rastgele kol aynı etiketsiz 900 kareden seçilmedi (Yöntem, "Choosing among pre-annotated images…" paragrafı). Başlık ile tam metin tutarsızdır ve özgünlük iddiasını abartıyor.
- **Tür** — Kesin hata (tutarsız etiketleme; iki belge arasında başlık ve anahtar kelime farkı metinden görülebilir).
- **Öneri** — Gönderim öncesi zorunlu: Başlıkları ve anahtar kelimeleri iki dosyada eşitleyin. "Aktif öğrenme" yerine "kare seçimi / örnek seçimi" ifadesini veya bunu açıkça "tek turluk pilot" diye niteleyin.

**3. Özgünlük iddiasını destekleyecek kontrollü karşılaştırma yok (yalnızca metnin kendi beyanı kapsamında).**
- **Sorun** — Yöntemin katkısı, aynı 900 karelik havuzdan rastgele seçilmiş 100 kareyle (veya yüksek güvenli tespit/entropi tabanlı basit bir seçimle) karşılaştırılmadığı için, "XAI sürüklenme skoru"nun bir katma değer sağlayıp sağlamadığı bilinmiyor.
- **Yer** — Yöntem (rastgele deney paragrafı), Tablo 1–3, SONUÇ.
- **Neden önemli** — Yazarlar bunu zaten itiraf ediyor. Ancak sonuç olarak yöntemin yenilik değeri, bu bildirideki verilerle ne olumlu ne olumsuz biçimde değerlendirilebiliyor. Üstelik XAI kolundaki sıfır taşıt etiketi, düşük taşıt mAP50-95'ini (63,91 vs 67,16 baseline) tek başına açıklayabilir ve bu tasarım gereği.
- **Tür** — Belirsizlik — ek analiz/deney gerekli.
- **Öneri** — Bunun için aynı 900 kareden fixed seed ile rastgele 100 kare seçmek, etiketlemek ve eğitmek: kongre bildirisi için gönderim öncesi zorunlu değil. Ancak bildiri, bu eksikliği bir "sonraki adım" olarak açıkça belirtmeli (gönderim sonrası geliştirme). Mevcut verilerle yapılabilecek ucuz bir analiz: XAI kolunun sınıf bazlı farkını, rastgele kolun yalnızca insan içeren alt kümesiyle sınırlı karşılaştırmak (rastgele 100 görüntünün 374 insan kutusunu içeren alt kümesi zaten var; eğer ayrıştırılabilirse).

### Önemli eksikler

**4. Kaynakça dar ve eski; konunun ilgili alt alanları (detection için AL, drone AL, XAI-guided seçim) yetersiz temsil ediliyor.**
- **Sorun** — 11 kaynağın dokuzu 2018 ve öncesi; yalnızca iki kaynak 2024. Nesne tespiti için aktif öğrenme literatürü (ör. Wang vd. "Cost-effective Object Detection: Active Sample Mining with Switchable Selection Criteria", arXiv 1807.00147), açıklanabilirlik sinyalinden örnek seçen çalışmalar ve 2025–2026 yayınları yok. YOLO11 için yalnızca yazılım atfı var.
- **Yer** — KAYNAKÇA; GİRİŞ.
- **Neden önemli** — Okuyucu yöntemin alandaki yerini ve rakip yaklaşımları göremiyor. Tespit için AL'nin temel problemi (görüntü başına birden çok nesne, sınıf dengesizliği) tam da bildirinin sınıf dengesizliği sorununa dokunuyor. Bu literatür bildiriye "sınıf dengeli seçim" gerekçesini kazandırırdı.
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi, kısa bir "İlgili çalışmalar" paragrafı eklenmeli. Araştırmada ayrıca görülen bağlamsal çalışmalar kullanılabilir: Lin vd., "Exploring Diversity-based Active Learning for 3D Object Detection in Autonomous Driving" (arXiv 2205.07708) tespit AL'sinde çeşitlilik tabanlı seçimin değerini gösteriyor; Cores vd. (CAIP 2021; https://persoal.citius.usc.es/manuel.mucientes/pubs/Cores21_caip.pdf) UAV videosunda zamansal bilgiyi kullanan tespiti inceliyor (AL değil, ancak bağlam olarak uygun). Not: İkincisi aktif öğrenme çalışması değildir; yalnızca drone videosunda zamansal bilgi kullanımı bağlamında anılmalı.

**5. Yamani vd. (2024) ile ayrışma yüzeysel.**
- **Sorun** — Yamani vd. için "kendi benchmarklarını ilgilendirir; bu zamansal açıklama sinyalini doğrulamaz" deniyor, ama yöntemin onlardan (örn. belirsizlik toplama, maliyet) kavramsal olarak nasıl farklılaştığı ve neden kıyaslanmadığı yazılmamış.
- **Yer** — GİRİŞ, 2. paragraf.
- **Neden önemli** — UAV görüntülerinde AL için en yakın kaynak budur. Karşılaştırmanın yapılmaması gerekçelendirilmeli (ör. farklı etiketleme/çıktı varsayımı).
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi: iki-üç cümlelik ayrıştırma. Deney gerekmez.

**6. Zhu vd. (2018) atfı, bildirinin kendi veri bağlamına bağlanmamış.**
- **Sorun** — VisDrone-VDT2018 yalnızca "zorluğu gösteren benchmark" olarak anılıyor. Bildirinin kendi videosunun nasıl çekildiği (irtifa, kamera, sahne türü) yok; bu da benzer çalışmalarla konumlandırmayı zorlaştırıyor.
- **Yer** — GİRİŞ, 4. paragraf; Yöntem.
- **Neden önemli** — Özgünlük ve genelleme sınırı okuyucu tarafından değerlendirilemiyor.
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi: video koşullarını (çözünürlük, irtifa aralığı, sahne) kısaca yazın.

**7. Özet dosyası ile tam metin arasında tutarsızlıklar.**
- **Sorun** — Özet dosyasında anahtar kelimeler farklı ("açıklanabilir yapay zekâ", "nesne tespiti" vs. tam metinde "XAI", "insan tespiti", "taşıt tespiti"). Özet dosyasında ikinci yazarın telefon numarası "05319522245" iken tam metinde "+90 531 952 22 45"; bu aynı numaradır, ancak yazar bilgisi bloğunda "Öğr. Gör." unvanı yalnızca özet dosyasında var. İkinci yazarın ORCID'i "—". İlk yazar için tam metinde "Kastamonu University, Tosya Vocational School" ile özet dosyasında "Yapay Zekâ Operatörlüğü" yazımı da uyumlu, ancak başlık farklı.
- **Yer** — Özet başvuru dosyası ve tam metin başlık/anahtar kelime blokları.
- **Neden önemli** — Aynı çalışmanın iki biçimde farklı konumlandırılması özgünlük iddiasının netliğini zayıflatır.
- **Tür** — Kesin hata (biçimsel tutarsızlık).
- **Öneri** — Gönderim öncesi zorunlu, kolay düzeltme.

### Küçük düzeltmeler

- Tam metinde "INTRODUCTION" ve "GİRİŞ" ile "REFERENCES" ve "KAYNAKÇA" çift başlık olarak duruyor. Kongre şablonu Türkçe başlıkları istiyor; çift başlık kafa karıştırıcı.
- Özette "kod aracılığıyla yapılan tekrarlanabilir rastgele seçim" ifadesi açık değil; "sabit tohumlu rastgele örnekleme" daha net olur.
- Özet 200–300 kelime sınırında mı kontrol edilmeli; mevcut özet tahminen bu sınırın üzerinde olabilir (kesin sayım yapılmadı).
- Şekil 1'in alt yazısında "YUKSEK/DUSUK/ONCEKI/SIMDI/FARK" etiketleri Türkçe karakter içermiyor ve İngilizce/Türkçe karışık; tutarlı hâle getirin.
- Tablo 2'de "mAP50–95" (uzun tire) ile metindeki "mAP50-95" (kısa tire) karışık kullanılmış.
- Anahtar kelime "aktif öğrenme" için bkz. Eksik 2.
- Zhu vd. (2018) künyesinde yazar listesi "et al." ile bitiyor; APA'da tüm yazarlar (ya da 20'ye kadar) yazılır, URL de eksik görünüyor (".py" ile bitiyor).
- Metindeki "Ethical System and Ethical Behavior", "The Concept of Intelligence and Artificial Intelligence" alt başlıkları şablon kalıntısı gibi duruyor ve içerikle örtüşmüyor.

### Karar

**Majör revizyon**

Gerekçe: Kongre bildirisi standardını esas aldım; dergi düzeyinde çok sayıda benchmark veya ablasyon beklemedim. Bu bir simülasyon kararıdır, gerçek MEETCON kararı değildir. Bildiri dürüst ve ölçülü: tek video, tek tohum, farklı havuzlar gibi sınırlar açıkça yazılmış ve sonuçlardan nedensel iddia çıkarılmıyor. Bu nedenle ret gerekmiyor. Ancak özgünlük açısından iki sorun düzeltilmeden kabul edilemez. Birincisi, zamansal tutarlılığa dayalı video aktif öğrenme literatürü (özellikle Bengar vd., 2019) ve tespit için AL literatürü ele alınmadığından, yöntemin yeniliği doğrulanamıyor. İkincisi, "aktif öğrenme" etiketi başlık ve anahtar kelimelerde kanıtlanan şeyden daha büyük bir iddia taşıyor ve iki belge arasında tutarsız. Her ikisi de yeni deney gerektirmeden, ilgili çalışmalar paragrafı ve başlık/anahtar kelime düzeltmesiyle giderilebilir. Aynı havuzdan rastgele kontrol kolu eklemek bilimsel değeri büyük ölçüde artırır, ancak kongre için gönderim sonrası geliştirme olarak kabul edilebilir.
