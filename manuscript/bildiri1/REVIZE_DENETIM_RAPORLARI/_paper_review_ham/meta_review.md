# Meta-değerlendirme — "Camera-Motion-Compensated Temporal XAI Frame Selection for Person and Vehicle Detection in Drone Videos: A Single-Video Pilot Study" (revize)

## Hakem kararları

- **alfa** — Major revision: Sayılar kayıtlarla doğrulanıyor. Ancak başlık ve "en somut bulgu" cümlesi kanıtsız bir XAI katkısı ima ediyor, rastgele kolda test ve doğrulama komşuları var, yöntem tanımı tekrar üretilemiyor ve kayıtla çelişiyor.
- **bravo** — Major revision: Aritmetik tutarlı. Fakat rastgele kolda bildirilmemiş zamansal sızıntı var; kollar sahne, sınıf ve havuz bakımından denk değil; etkin batch yanlış verilmiş; belirsizlik raporlanmamış.
- **charlie** — Major revision: Özgünlük literatürde konumlandırılmamış ve hiçbir temel çizgiyle desteklenmemiş. Kayıtlarla doğrulanan kritik olgular (sızıntı, zaman bloklu bölme, eşit optimizer, skorlanan taşıt izleri, sahne farkı) bildiride eksik veya yanlış.
- **delta** — Major revision: Çekirdek, kongre bildirisi için kabul edilebilir. Ancak açıklanmayan sızıntı, geriletilmiş yöntem ayrıntıları, yanlış veya belirsiz bırakılmış eğitim olguları ve boş DISCUSSION başlığıyla bozuk bölüm hiyerarşisi düzeltilmeli.
- **echo** — Major revision: Rastgele kol geçerli bir temel çizgi değil (farklı havuz, eşleşmemiş sınıf ve sahne, test komşuları). Hiçbir deney XAI sıralamasını rastgele, uniform veya belirsizlik seçiminden ayırmıyor.

## Ortak endişeler

1. **Rastgele kolda bildirilmeyen test ve doğrulama yakın kopyaları; bildirideki sızıntı tartışması yanlış kola yönelik.** — alfa, bravo, charlie, delta, echo.
   > "Bildiri 'mümkün' diyerek sızıntıyı bir olasılık olarak sunuyor. Oysa kayıtlarda sızıntı doğrulanmış." (bravo)
2. **XAI ve rastgele kollar havuz, sınıf bileşimi ve sahne bakımından denk değil. Taşıt düşüşü seçim kuralının değil, taşıtsız park sahnelerinin sonucu olabilir. "En somut bulgu" vurgusu yanıltıcı.** — alfa, bravo, charlie, delta, echo.
   > "Taşıt mAP'inin düşmesi XAI skorunun bir özelliği değil, taşıtsız verinin beklenen sonucu." (echo)
3. **"Only confidence-eligible person detections contributed this score" ifadesi kayıtla çelişiyor (344 izin 25'i taşıt, skorlanmış ama düşük sıralanmış).** — alfa, charlie, delta, echo (bravo karşı yönde yanlış okuyor, bkz. not).
   > "Cümle, seçimin kaçınılmaz olarak insan-sınıflı olduğunu 'sadece insan skoru' diyerek yanlış kuruyor." (bravo §7; aynı raporun §3'ünde ise "XAI hattı yapısı gereği yalnızca insan izlerini skorluyor" deniyor)
4. **Yöntem ayrıntıları (q formülü, maske 114, D/O tanımları, yüzdelik sıralama, 900→499→344→160→100 hunisi) ilk sürümde vardı, revizede çıkarılmış. Tekrar üretilebilirlik geriledi.** — alfa, bravo, charlie, delta, echo.
   > "Doğrulanmış olgu elde varken bu bilgilerin çıkarılması tekrarlanabilirliği düşürüyor, dürüstlüğü artırmıyor." (echo)
5. **Doğrulanabilir olgular "doğrulanmadı" diye bırakılmış: zaman bloklu bölme, eşit optimizer ve lr, tabanın aynı protokoldeki skoru (66,79).** — alfa, bravo, charlie, delta, echo.
   > "Yazar elindeki kanıtı kullanmayıp güveni gereksiz düşürmüş." (echo)
6. **"effective nominal batch=2 with nbs=64" yanlış (etkin batch 64). Adım sayısı ve yakınsama (rastgele modelin en iyi epoch'u 49) karıştırıcı.** — alfa, bravo, charlie, delta, echo.
7. **Belirsizlik yok (tek seed). Eşleştirilmiş bootstrap ucuz ve eklenmeli; aralıklar iyimser.** — alfa, bravo, charlie, delta, echo.
8. **TV tanılaması döngüsel. Çok küçük nesnelerde (≈%0,04 alan) 8×8 ızgaranın anlamı ve D skorunun tespit hatasıyla ilişkisi gösterilmemiş; ablasyon yok.** — alfa, bravo, charlie, delta, echo.
9. **Literatür dar: nesne tespiti için aktif öğrenme ve uniform veya belirsizlik temelli temel çizgiler yok; özgünlük savunulmamış.** — bravo, charlie, echo (alfa ve delta minör olarak).
10. **Aynı havuzdan eşleşmiş temel çizgi yok (rastgele, uniform stride, belirsizlik, core-set).** — alfa, charlie, echo, delta (bravo sınıf-eşleşmiş kontrol olarak).
11. **Boş DISCUSSION başlığı; SONUÇ zorunlu bölümü alt başlık düzeyinde.** — delta (majör); alfa, bravo, charlie, echo (minör).
12. **Şekil 1 panel etiketleri karaktersiz Türkçe; Adebayo et al. kaydında "Muelly, J.".** — beş hakem (minör).
13. **NMS tekrar test çıktıları diske kaydedilmemiş; ≈0,6932 değeri kanıtlanamıyor.** — alfa, bravo, charlie, echo.

## Tekil endişeler

- **P/R değerleri, test kümesinin kendisinde seçilen işlem noktasında (maksimum F1) raporlanıyor; sabit eşik ve kutu ağırlıklı mAP verilmeli.** — bravo (echo da frekans ağırlıklı sonuç istiyor).
- **Etiket kaynağı farkı: XAI kareleri yazarlarca yeni etiketlendi, rastgele kareler önceden etiketli bir setten geliyor.** — echo.
- **Başlıktaki "person and vehicle detection in drone videos" ifadesi tek sahne için fazla geniş; dış geçerlilik birincil sorun.** — delta.
- **Yayın metninde kişisel telefon numaraları gereksiz; veri ve kod paylaşım beyanı yok.** — delta.
- **"Research Integrity…" bölümü literatür değil, sınırlılık içeriği taşıyor; yeri yanlış.** — alfa (charlie de minör).
- **Basit "sahne çeşitliliği vekili" hipotezi: yüksek drift kareleri kamera veya sahne değişimiyle çakışıyor olabilir.** — charlie.
- **Jocher & Qiu kaydındaki "Version 11.0.0" ile kullanılan Ultralytics 8.4.175 arasında tutarsızlık.** — charlie (koordinatör notu: YOLO11 model ailesi sürümü ile Python paket sürümü farklı şeylerdir; bu bir hata değil, açıklama eksikliğidir).

## Sıralama

1. **echo** — Rastgele kolun neden geçerli bir temel çizgi olmadığını (havuz, sahne, sınıf, etiket kaynağı, test komşuluğu) tek bir kırmızı takım argümanında birleştirdi. Sızıntı çıkarılmış farkın bile tek seed ile ayırt edilemeyeceğini vurguladı.
2. **alfa** — En teknik rapor. Hücre başına piksel ölçeği, güven kapısının yönü, homografi ve IoU eşiği, yakınsama ve "en somut bulgu" cümlesinin nedensel okunması gibi CV/XAI'ye özgü sorunları somut önerilerle verdi.
3. **delta** — Dış geçerlilik ve kongre biçimini (boş DISCUSSION, zorunlu SONUÇ hiyerarşisi, başlık dili) birlikte ele aldı. "Etiket gürültüsü" ile "sahne farkı" hipotezlerinin karıştırıldığını net biçimde ayırdı.
4. **bravo** — Aritmetiği bağımsız yeniden hesapladı ve işlem noktası seçimi ile makro/mikro ortalama gibi değerli metrik gözlemleri ekledi. Ancak bir yerde "XAI hattı yalnızca insan izlerini skorluyor" diyerek EK D8 ile çelişti ve bazı literatür önerilerini kimlik numarası olmadan, bellekten verdi.
5. **charlie** — Literatür ve özgünlük eleştirisi yerinde. Ancak çoğu öneri genel kaldı; Yamani et al. atfını "doğrulayamıyorum" dedi (koordinatör doğruladı) ve yazılım sürümü konusunda hatalı bir tutarsızlık iddiası taşıdı.

## Karar sentezi

**Major revision.** Beş hakem oy birliğiyle majör revizyon önerdi; ret ya da minör revizyon önerisi yok. Ortak gerekçe şu:
- Bildirinin dürüst, nedensellikten kaçınan dili ve kayıtlarla birebir doğrulanan sayıları kongre düzeyinde kabul edilebilir bir çekirdek oluşturuyor.
- Ancak bildiri kendi ana karşılaştırmasını etkileyen iki olguyu açıklamıyor: rastgele koldaki test ve doğrulama yakın kopyaları ile kolların sahne ve sınıf eşitsizliği.
- Bildiri ayrıca üç olguyu yanlış veya gereksiz belirsiz raporluyor: "yalnızca insan" skorlama, etkin batch, optimizer ve bölme.
- Yöntem ayrıntıları da önceki sürüme göre geriletilmiş.

Hakemlerin beşi de bu düzeltmelerin büyük bölümünün **yeni eğitim gerektirmeden**, eldeki kayıtlarla 12 Kasım 2026 tam metin son tarihinden önce yapılabileceğini belirtiyor. Aynı havuzdan eşleşmiş temel çizgiler, çoklu seed ve ikinci video ise sonraki çalışmaya bırakılabilir. Görüş ayrılığı kararın kendisinde değil, vurguda: echo ve charlie "XAI" başlığının ve özgünlük iddiasının daha köklü daraltılmasını isterken, delta ve alfa çekirdeği yeterli görüp düzeltmelerin metin düzeyinde kalabileceğini savunuyor.
