# 05 — HAKEM 4 — Bilimsel Kongre Bildirisi Hakemi

**Kod adı:** `delta` · **Değerlendirilen:** MEETCON_EGE_5_TAM_METIN_2026.docx + MEETCON_EGE_5_OZET_BILDIRI_2026.docx · **Tarih:** 05.11.2026

> **Simülasyon uyarısı:** Bu rapor, gerçek bir MEETCON-EGE hakem kararı **değildir**. Bildiriyi gönderim öncesinde denetlemek için yapılmış bir simülasyon değerlendirmesidir.
>
> **Süreç:** `paper-review` Skill'inin paralel hakem yöntemi kullanıldı. Her hakem ayrı bir `claude -p` sürecinde (model: Sonnet) çalıştı ve diğer hakemlerin raporlarını görmedi. Hakemlere tam metin ve özet dosyasının metin çıkarımı, resmî kongre koşulları (meetcon.org/meetcon-ege, 05.11.2026) ve rol tanımı verildi. Araç izni yalnızca arXiv araması (Hakem 3 için ek olarak WebSearch) ile sınırlıydı; izin denetimini atlayan bir bayrak kullanılmadı. Skill'in varsayılanından iki fark var: (1) Rastgele "mercek" yerine kullanıcı tarafından tanımlanan sabit roller kullanıldı; tohum (SEED) yalnızca tonu belirledi. (2) Rapor dili Türkçedir. Hakem metni aşağıda **değiştirilmeden** verilmiştir.
>
> **Bağımsızlık sınırı:** Rol tanımları koordinatör tarafından yazıldı. Hakem 1 ve Hakem 4'ün rol metinleri, koordinatörün ön incelemede fark ettiği bazı konulara (optimizer=auto, XAI karelerindeki taşıtlar, şablon alt başlıkları) dikkat çekiyordu. Bu nedenle bu konularda hakemler arasındaki görüş birliği kısmen yönlendirilmiş olabilir.
>
> **Koordinatör doğrulama notları (hakem metnini değiştirmez):**
> - Hakemin "metin çıkarımından doğrulanamıyor" dediği biçim koşulları Word dosyasının **kopyası** üzerinden ölçüldü (orijinal dosya değiştirilmedi):
>   - Gövde Times New Roman 12 pt, satır aralığı 1,0, girintisiz ✔.
>   - **Başlık stilleri (Heading 1/2) PDF çıktısında Calibri Bold olarak basılıyor** ✖. TNR kuralına aykırıdır; tüm ana ve alt başlıklar bu durumdadır.
>   - Tam metin PDF düzeninde **7 sayfa** (en az 4 sayfa koşulu ✔).
>   - Özet dosyasında özet gövdesi **10,5 pt, 1,35 satır aralığı**; resmî örnek özet dosyası 12 pt, 1,5 kullanıyor ✖ (küçük biçim sapması).
>   - Özet kelime sayısı: TR 235, EN 272 ✔.
>   - Şekil 1 alt yazısı şeklin altındaki sayfaya (s. 5) kaymış; şekil s. 4'te kalıyor ✖ (küçük düzen sorunu).
> - Özet dosyasında "TürkiyeÖğr. Gör." gibi birleşik görünen satırlar Word'de ayrı satırlardır (satır sonu karakteri); PDF çıktısında doğru görünüyor. Bu madde bir **metin çıkarımı kalıntısıdır**.
> - Zhu et al. bağlantısı ve diğer DOI'ler doğrulandı (bkz. 01).

---

## Hakem raporu (özgün metin)

SEED: 68b2655809cfa781ecf5e42e9d9f6c6a
TUTUM: Hasımsal (SEED[2:4] = "b2" = 178; 178 mod 3 = 1)

*Bu rapor bir simülasyon hakem kararıdır; gerçek MEETCON kararı değildir. Hakem kodu: delta (HAKEM 4, biçim ve yapı odağı).*

### Özet değerlendirme

Bildiri, tek bir drone videosunda YOLO11n ile insan ve taşıt tespiti için üç koşulu karşılaştırıyor: 100 görüntülük baseline, XAI (occlusion-sensitivity tabanlı zamansal sıralama) ile seçilmiş 100 kare eklenmiş model ve rastgele seçilmiş 100 etiketli görüntü eklenmiş model. Aynı 100 görüntü ve 450 nesnelik test kümesinde mAP50-95 sırasıyla 66,79 / 69,17 / 71,68 çıkıyor. Yani rastgele ekleme XAI eklemesinden 2,51 puan önde. Yazarlar nedensel ve genelleme iddialarından kaçınıyor, sınırlılıkları açıkça yazıyor. Bu dürüstlük büyük bir artı. Raporladığım rakamlarda iç tutarlılık var: sınıf ortalamaları genel mAP50-95'i, sınıf bazlı P/R değerleri genel P/R'yi ve fark hesapları da verilen farkları veriyor. Hasımsal okumayla ana sorun şu: başlık ve anahtar kelimeler "aktif öğrenme / XAI destekli seçim" yönünde bir katkı vaat ediyor, ama verinin gösterdiği tek şey, önerilen sıralamanın rastgele seçimden iyi olmadığı. Bu fark da kontrolsüz bir karşılaştırma (farklı havuz, farklı sınıf dağılımı) içinde ölçülmüş. Biçim açısından iki dosya arasında başlık/anahtar kelime/yazar unvanı tutarsızlıkları var. Ayrıca gövde alt başlıkları, resmî örnek şablondan (yapay zekâ etiği makalesi) kalma ve içerikle eşleşmiyor.

### Güçlü yönler

1. Negatif ve belirsiz sonuç açıkça raporlanıyor. Rastgele modelin XAI modelinden üstün olması gizlenmiyor, ilk NMS uyarılı skor (≈0,6932) ile nihai skorun (0,7168) neden ayrıldığı da yazılıyor.
2. Nedensel olmayan yorum disiplini var. Havuz farkı, sınıf dağılımı farkı, baseline optimizer farkı ve tek seed açıkça sınırlılık olarak sayılıyor.
3. Sayılar kendi içinde tutarlı. Test kutuları 103 + 347 = 450. Genel mAP50-95, iki sınıfın ortalamasına eşit: (74,43+63,91)/2 = 69,17 ve (74,73+68,63)/2 = 71,68. Farklar 2,38 / 4,89 / 2,51 olarak doğru. Genel P/R de sınıf bazlı değerlerin ortalamasıyla uyuşuyor.
4. XAI yöntemi "dikkat" değil, "operasyonel duyarlılık ölçümü" olarak konumlanıyor. Adebayo ve ark. (2018) ile D-RISE ayrımı doğru yapılıyor.
5. Dairesellik uyarısı var. Yüksek/düşük sürüklenme TV teşhisinin, sıralama ölçütüyle ilişkili gruplarla yapıldığı ve bağımsız doğrulama sayılamayacağı belirtiliyor.
6. Zorunlu Türkçe bölümler (ÖZET, GİRİŞ, ARAŞTIRMA VE BULGULAR, SONUÇ, KAYNAKÇA) mevcut. İngilizce özet ve başlık var, iki yazarın e-posta ve cep telefonları iki dosyada da verilmiş. Metindeki tüm atıflar kaynakçada karşılığını buluyor.

### Kritik eksikler

**1. Başlık / anahtar kelime / katkı iddiası tutarsızlığı ve iki dosya arasında uyumsuzluk**
- **Sorun** — İki dosyanın başlığı farklı, anahtar kelimeleri farklı ve başlıktaki "aktif öğrenme" ifadesi metindeki çalışmayla örtüşmüyor.
- **Yer** — Tam metin başlığı: "…TEMPORAL XAI FRAME SELECTION…". Özet dosyası İngilizce başlığı: "…EXPLAINABLE AI-ASSISTED TEMPORAL ACTIVE LEARNING…". Özet dosyası Türkçe başlığı: "…ZAMANSAL AKTİF ÖĞRENME". Anahtar kelime listeleri iki dosyada ve iki dilde farklı.
- **Neden önemli** — Özetler ISBN'li kitapta tek başına yayımlanacak. Başlıkla "aktif öğrenme" vaadi ediliyor, oysa gövde çalışmayı "one completed frame-ranking workflow" olarak tanımlıyor. Tek tur ekleme yapılmış, iteratif sorgu döngüsü yok, rastgele koşul ise önceden etiketli bir havuzdan geliyor. Tam metin ise başlıkta "active learning" demiyor, ama anahtar kelimelerde diyor. Tam metin anahtar kelimeleri "person detection, vehicle detection, active learning, occlusion sensitivity, XAI" iken özet dosyasında "object detection, explainable artificial intelligence" var ve "occlusion sensitivity" yok. Türkçe listede de "insan tespiti, taşıt tespiti, XAI" ile "nesne tespiti, açıklanabilir yapay zekâ" ayrışıyor.
- **Tür** — Kesin hata (iki dosyanın karşılaştırılmasından kanıtlanabilir).
- **Öneri** — Gönderim öncesi zorunlu. Tek bir başlık (TR ve EN karşılıklı) ve tek bir anahtar kelime seti belirleyin. "Aktif öğrenme" yalnızca gerçekten bir sorgu stratejisi karşılaştırması olarak savunulabiliyorsa kalsın. Aksi hâlde "XAI-destekli zamansal kare sıralaması: kontrolsüz bir pilot karşılaştırma" gibi iddiayı verinin düzeyine çeken bir başlığa geçin.

**2. XAI karelerinin test kümesinden zamansal bağımsızlığı raporlanmamış**
- **Sorun** — Rastgele set için SHA-256 çakışma kontrolü yapıldığı yazılıyor, ancak 900 karelik XAI havuzu ve seçilen 100 kare için test/doğrulama karelerine zamansal yakınlık kontrolü metinde yok.
- **Yer** — Methodology > "Data collection…" paragrafları. Tablo 1'de ve Tablo 2'de yok.
- **Neden önemli** — XAI kareleri aynı tek videodan "ayrıca çıkarılmış" ve test kareleri de aynı videodan. Bitişik karelere yakın XAI karelerinin test görüntüleriyle çok benzer olması, XAI skorunu şişirebilir. Aynı risk rastgele set için de geçerli, çünkü 1.142 görüntülük koleksiyonun hangi videodan geldiği metinde yok. Byte-düzeyi hash bu durumu elemez, yazarlar da bunu kısmen kabul ediyor. Karşılaştırmanın hangi yöne saptığı bilinmiyor.
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi zorunlu: Havuzun kaynağını (aynı video mu, başka kayıt mı?), seçilen karelerin test karelerine en yakın zaman farkını (saniye) ve görsel yakınlık için basit bir metriği (ör. mevcut hash/öznitelik benzerliği) metinde raporlayın. Yapılmadıysa "yapılmadı" yazın.

**3. Ana karşılaştırmanın bilgilendirici değeri çok düşük, ve bu, özet ve sonuçta daha açık söylenmeli**
- **Sorun** — XAI ve rastgele koşulları farklı havuzlardan, farklı sınıf bileşimiyle (XAI: 0 taşıt; rastgele: 38 taşıt) ve tek seed ile karşılaştırılıyor; üstelik baseline'ın optimizer yapılandırması eşleştirilmemiş.
- **Yer** — Tablo 1, Tablo 2, Tablo 3; Sonuç.
- **Neden önemli** — Taşıt mAP50-95'in XAI'da baseline'ın altına düşmesi (67,16 → 63,91) ve taşıt kutusu eklenmemiş olması, "XAI seçimi taşıtta zarar veriyor" ile "sınıf bileşimi/sürüklenme" arasında ayrım yapılmasına izin vermiyor. Test kümesinde 347 taşıt kutusu var, ama taşıt eklemesi yalnızca 38 kutu. Bu nedenle rastgele modeldeki taşıt iyileşmesi (+1,47) tek seed gürültüsünden ayırt edilemez. Yazarlar bunu zaten "nedensel sonuç yok" diyerek kabul ediyor. Ancak başlık ve anahtar kelimeler (Kritik #1) bu ihtiyatı taşımıyor.
- **Tür** — Belirsizlik — ek analiz/deney gerekli.
- **Öneri** — Gönderim öncesi zorunlu olan yalnızca ifade düzeltmesi: özet ve sonuçta "XAI seçiminin bir üstünlüğü gösterilememiştir; rastgele ekleme daha yüksek skor vermiştir" biçimini ilk planda tutun. Mevcut veriyle seed tekrarı veya sınıf-eşleşmiş yeniden örnekleme gönderim sonrası geliştirme olarak önerilir. Yeni araştırma projesi gerekmez.

### Önemli eksikler

**4. Gövde alt başlıkları içerikle eşleşmiyor (şablondan taşınmış)**
- **Sorun** — Başlıklar resmî örnekteki yapay zekâ etiği makalesinden alınmış gibi duruyor ve içeriği yansıtmıyor.
- **Yer** — "Ethical System and Ethical Behavior" (içerik: araştırma bütünlüğü, gizlilik, XAI sınırı); "The Concept of Intelligence and Artificial Intelligence" (içerik: YOLO11n, oklüzyon duyarlılığı yöntemi, ORB/RANSAC); "Data collection and examination of ethical principles" (içerik: veri ve çakışma kontrolü); "Analysis of the research problem" (içerik: aday eşleme, sıralama skoru S, TV teşhisi); "Model of the Research" (içerik: eğitim ve değerlendirme ayarları, NMS tekrarı).
- **Neden önemli** — Okuyucu yöntemi bulamaz. "Zeka kavramı" başlığı altında özel bir XAI skor tanımı yer alıyor. Yalnızca başlıklar şablonla uyumlu olsun diye kullanılmış izlenimi veriyor. Resmî kural alt başlıkları zorunlu kılmıyor (doğrulanmış koşullarda yalnızca beş ana bölüm sayılmış), bu nedenle şablon başlıklarını korumak gerekmez.
- **Tür** — Kesin hata (başlık ile içerik karşılaştırmasından).
- **Öneri** — Gönderim öncesi zorunlu, düşük maliyetli: Örneğin "Veri Kümesi ve Bölünmeler", "XAI Tabanlı Kare Sıralama Yöntemi", "Eğitim ve Değerlendirme Protokolü", "Etik ve Gizlilik Notu" gibi içeriği yansıtan başlıklara geçin. İlk üç başlığın tamamı, Yöntem'i GİRİŞ ile ARAŞTIRMA VE BULGULAR arasında ayrı ana bölüm yapar.

**5. Çift dilli ve çift başlıklı yapı, Tartışma bölümü eksikliği**
- **Sorun** — "INTRODUCTION / GİRİŞ", "REFERENCES / KAYNAKÇA" ve "CONCLUSION AND DISCUSSION / SONUÇ" başlıkları üst üste yazılmış. "Discussion" adı verilen bölümde yalnızca sonuç var, ayrı bir tartışma yok.
- **Yer** — Başlıklar; "CONCLUSION AND DISCUSSION" / "SONUÇ".
- **Neden önemli** — Tam metin İngilizce yazılmış, bölüm başlıkları Türkçe-İngilizce karışık; yorumlar (örneğin Tablo 3 sonrası alternatif açıklama, P/R trade-off) bulgular içinde ve literatüre bağlanmadan duruyor. Literatürle karşılaştırma yok.
- **Tür** — Belirsizlik — açıklama gerekli (hangi dilde ve hangi başlık düzeniyle gönderileceği).
- **Öneri** — Gönderim öncesi: Tek dilli başlık düzeni seçin (resmî zorunlu bölümler Türkçe adlarla sayıldığı için Türkçe başlıklar yeterli). "SONUÇ" altında kısa bir "TARTIŞMA" paragrafı ekleyin.

**6. Literatür çok dar; zamansal/video aktif öğrenme ve kare seçimi yok**
- **Sorun** — Yalnızca bir drone aktif öğrenme çalışması (Yamani ve ark., 2024) ve genel aktif öğrenme kaynakları var; video içi redundancy/anahtar kare seçimi ve video tabanlı aktif öğrenme yok.
- **Yer** — GİRİŞ; KAYNAKÇA (11 kaynak).
- **Neden önemli** — "Rastgele seçim güçlü bir baseline'dır" ve "çeşitlilik tabanlı seçim" tartışması için ilgili çalışmalar gerekir. Örneğin arXiv aramasında görülen [2205.07708] çeşitlilik tabanlı aktif öğrenmeyi 3B tespitte inceliyor, [2312.07169] ise video eylem tespitinde yarı gözetimli aktif öğrenme öneriyor. Bunlar doğrudan bu çalışmanın alanı olmasa da yazarların atıf yapıp konumlandırabileceği örnekler. YOLO ailesi veya mAP değerlendirme protokolü için de kaynak yok.
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi: 3–5 ilgili kaynak ekleyin. Gönderim sonrası kapsamlı tarama yapılabilir.

**7. Veri/kod erişilebilirliği ve video izin durumu**
- **Sorun** — "Tekrarlanabilir" ifadesi kullanılıyor, ancak kod, seçim CSV'si ve veri için erişim ifadesi yok. Videonun yayın izni ve rıza durumu "sağlanmadı" olarak bırakılmış.
- **Yer** — Özet ("reproducible random selection"); Ethical System bölümü.
- **Neden önemli** — Yazarlar etik kurul onayı iddia etmiyor, bu dürüst. Ancak videonun kaynağı (kendi çekimi mi, üçüncü taraf mı) belirsiz kalıyor ve insan içeren görüntüyle yapılan bir çalışma için okuyucu bunu bilmek ister. Seçim kaydı "korundu" deniyor ama paylaşılmıyor.
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi zorunlu: Videonun kaynağını/sahipliğini tek cümleyle yazın ve kod/seçim kaydının paylaşılıp paylaşılmadığını belirtin. Etik kurul belgesi resmî koşullarda belirtilmemiştir, bu yüzden zorunlu kural gibi sunulmamalı.

**8. Baseline optimizer yapılandırması belirtilmemiş**
- **Sorun** — Baseline'ın "trainer-default" optimizer'ı kullandığı yazılıyor, ancak hangisi olduğu ve eğitim adım sayısı verilmiyor.
- **Yer** — Model of the Research.
- **Neden önemli** — Baseline→XAI/rastgele artışının bir kısmı optimizer ve adım sayısı farkından gelebilir; yazarlar bunu kabul ediyor ama büyüklüğü değerlendirilemiyor. Ek olarak baseline değerlendirmesi NMS tekrar prosedüründen geçmedi, yani üç koşul tam eşleşmiş değil.
- **Tür** — Belirsizlik — açıklama gerekli.
- **Öneri** — Gönderim öncesi: Baseline'ın gerçek optimizer adını, lr değerini ve epoch/adım sayısını yazın. Mümkünse aynı tekrar değerlendirmeyi baseline'a uygulamak gönderim sonrası geliştirme olarak yeterlidir.

### Küçük düzeltmeler

- Yazar unvanı tutarsız: özet dosyasında "Öğr. Gör. Muhammed Canhakan Bodur" yazılıyor, aynı dosyadaki tabloda ve tam metinde unvan yok. Talha Eser için hiçbir yerde unvan yok. Özet dosyasında satırlar birleşik görünüyor ("TürkiyeÖğr. Gör.", "05519444841Öğr. Gör."). Bu, metin çıkarımı kaynaklı olabilir ama Word dosyasında doğrulayın.
- Muhammed Canhakan Bodur'un uzmanlık alanı olarak "Yapay Zekâ Operatörlüğü eğitimi" yazılmış; bu bir alan değil, eğitim adı.
- Telefon formatı iki dosyada farklı (+90 551 944 48 41 ve 05519444841); kabul edilebilir ama tek biçim seçilebilir.
- Tam metin başlığının Türkçe karşılığı tam metinde görünmüyor; özet dosyasındakiyle eşleştirin.
- Video süresi: 10.416 kare / 29,97 kare/sn ≈ 347,5 sn, yani ≈ 5 dk 47–48 sn. Metinde "yaklaşık 5 dk 46 sn" yazıyor; küçük sapma, düzeltin veya "yaklaşık 5 dk 47 sn" yazın.
- Özet kelime sayısı bu çıkarımdan kesin sayılmadı; 200–300 aralığında görünüyor, ancak yazarlar iki dildeki özeti yeniden saymalı. Özet çok sayıda sayısal değer taşıyor; okunabilirliği artırmak için bazı P/R değerleri özetten çıkarılabilir.
- "mAP50-95" yazımı özet ve tablolarda farklı (tire ile en tire): tek biçim kullanın. Türkçe metinde "%94,04", İngilizce metinde "94.04%" kullanımı dil bazında tutarlı, bu doğru.
- "kod aracılığıyla yapılan tekrarlanabilir rastgele seçim" ifadesi Türkçede kulağa yabancı geliyor; "sabit tohumlu rastgele seçim" daha açık.
- Şekil 1 panel etiketleri ASCII Türkçe ve karışık ("YUKSEK | ONCEKI", "SIMDI", "FARK", "TV=0.296"); alt yazı İngilizce. Etiketleri alt yazıyla aynı dilde ve doğru karakterlerle yazın. Şekildeki TV değerleri (0,296 ve 0,135) tek örnek değerleri; medyanlarla (0,279 / 0,153) karıştırılmaması için alt yazıda "örnek" olduğu belirtilsin. Şekil/tablo puntosu resmî olarak yazara bırakılmış; okunabilir olduğundan emin olun.
- Tablo 4 gövdede tek cümleyle verilebilecek bir protokol bilgisini tablolaştırıyor; yer kazanmak için metne alınabilir.
- Kaynakça: Zhu ve ark. (2018) girdisinde "et al." kullanılmış (APA 7 yazar listesini yazar) ve URL kesik/şüpheli görünüyor ("…ECCV2018_W27.py"); bağlantıyı doğrulayın. Kaynaklara ilişkin DOI/URL doğruluğunu bu çıkarımdan doğrulayamam. Metindeki tüm atıflar listede karşılık buluyor.
- TNR 12 punto, 1,00 satır aralığı, girintisiz paragraf, ana başlıkların büyük harf ve kalın olması ve en az 4 sayfa koşulları metin çıkarımından doğrulanamıyor; yazarlar Word dosyasında kontrol etmelidir.
- Benzerlik oranının %30 ve altı olması koşulu bu incelemede değerlendirilemedi; bir yüzde üretilmemiştir.
- Zamanlama: özet son gönderim tarihi bugün (05.11.2026); özet dosyasındaki başlık ve anahtar kelime düzeltmeleri (Kritik #1) bu tarihe yetiştirilmeli. Tam metin için 12.11.2026 saat 17:00 son tarih.

### Karar

**Majör revizyon**

Gerekçe: Değerlendirmeyi kongre bildirisi standardıyla yaptım; çoklu benchmark, kapsamlı ablasyon veya çok seed'li istatistik beklemedim ve bunları zorunlu tutmadım. Bu standartta bile bilimsel dürüstlük güçlü: yazarlar negatif sonucu, kontrolsüz tasarımı ve etik sınırları açıkça yazıyor ve rakamlar iç tutarlılık denetimimden geçti. Buna karşın, iki dosya arasındaki başlık/anahtar kelime uyumsuzluğu ve veriyle desteklenmeyen "aktif öğrenme" çerçevesi (özetin tek başına yayımlanacağı düşünülürse) ile şablondan kalma, içerikle örtüşmeyen alt başlıklar yapısal olarak düzeltilmeli. Test kümesiyle zamansal yakınlık ve havuz kaynağı bilgisi de yazarlardan istenmeli. Bu düzeltmelerin çoğu yeni deney gerektirmeyen metin ve açıklama işleridir; bu yüzden karar Ret değil, majör revizyondur. Bu karar bir simülasyon hakem kararıdır ve gerçek MEETCON kararı yerine geçmez.
