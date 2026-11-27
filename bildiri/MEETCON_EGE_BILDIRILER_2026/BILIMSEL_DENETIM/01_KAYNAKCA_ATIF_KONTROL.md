# 01 — Kaynakça ve Atıf Doğrulama Raporu

**İncelenen dosyalar:**
- `MEETCON_EGE_5_TAM_METIN_2026.docx` (tam metin; 11 kaynak, 11 metin içi atıf)
- `MEETCON_EGE_5_OZET_BILDIRI_2026.docx` (özet başvuru dosyası; metin içi atıf ve kaynakça **yok**)

**Kullanılan araçlar:** `citecheck:verify` (citecheck 0.4.1 — Crossref, OpenAlex, Semantic Scholar, arXiv, DOI çözümleme), `citecheck:claims` (atıf cümlesi–özet eşleştirmesi), Crossref REST API (cilt/sayı/sayfa), yayıncı ve açık erişim sayfaları (CVF Open Access, NeurIPS Proceedings, UW–Madison teknik rapor sayfası, BMVC 2018, Ultralytics belgeleri), arXiv tam metinleri.
**Erişim tarihi:** 05.11.2026. Orijinal Word dosyalarına dokunulmamıştır; atıf bağlamı çıkarımı için scratchpad'deki metin kopyası kullanılmıştır.

---

## 1. Özet sonuç

| Gösterge | Sonuç |
|---|---|
| Kaynakçadaki kaynak sayısı | 11 |
| Gerçekliği doğrulanan kaynak | **11 / 11** (uydurma veya bulunamayan kaynak **yok**) |
| citecheck kararı | 10 VERIFIED, 1 CHECK (Jocher & Qiu 2024 — inceleme sonucu: künye Ultralytics'in resmî önerdiği atıfla uyumlu, yalnızca sürüm bilgisi eksik) |
| DOI'si verilen kaynak | 4 (Fischler 1981, Rublee 2011, Yamani 2024, Zeiler 2014) — **dördü de doğru yayına çözümleniyor** |
| Metin içi atıfların kaynakçada karşılığı | **11 / 11 eşleşiyor** |
| Kaynakçada olup metinde kullanılmayan | **Yok** |
| Atıf–iddia uyumu | 10 DESTEKLİYOR, 1 MAKUL/KISMEN (Zhu et al. 2018), 0 DESTEKLEMİYOR, 0 ÇELİŞKİLİ |
| Kesin bibliyografik hata | 1 (Zhu et al. — verilen bağlantı makaleye değil atölye listeleme sayfasına gidiyor; yayın yılı/yeri eksik) |
| Eksik/iyileştirilebilir künye alanı | 5 (sayfa, DOI, sürüm, çalışmayan https bağlantısı) |

**Sonuç:** Kaynakçada masa başı ret (desk reject) gerektirecek sahte, yanlış yazarlı veya yanlış DOI'li kaynak yoktur. Sorunlar biçimsel ve küçük ölçeklidir. Asıl zayıflık bibliyografik değil, **literatür kapsamıdır** (bkz. Bölüm 5).

---

## 2. Kaynak bazında doğrulama tablosu

| # | Kaynak | DOI / kalıcı bağlantı | Bibliyografik doğruluk | İddiayı destekleme durumu | Tespit edilen hata | Önerilen düzeltme | Doğrulama bağlantısı |
|---|---|---|---|---|---|---|---|
| 1 | Adebayo, Gilmer, Muelly, Goodfellow, Hardt & Kim (2018). *Sanity checks for saliency maps.* NeurIPS 31, 9505–9515 | mlanthology.org bağlantısı (çalışıyor, 200) | **Doğru** — yazarlar, yıl, başlık, cilt (31) ve sayfa (9505–9515) resmî bildiri sayfasıyla uyumlu | **Destekliyor.** Özet: "reliance, solely, on visual assessment can be misleading"; bildirideki "görsel saliency tek başına açıklama sadakatini kanıtlayamaz" cümlesi bununla örtüşüyor | Yok | İsteğe bağlı: resmî NeurIPS bağlantısı tercih edilebilir | https://papers.nips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html · arXiv:1810.03292 |
| 2 | Fischler & Bolles (1981). *Random sample consensus…* CACM 24(6), 381–395 | 10.1145/358669.358692 | **Doğru** — Crossref: cilt 24, sayı 6, s. 381–395, Haziran 1981 | **Destekliyor.** RANSAC'ı tanıtan özgün çalışma; "RANSAC ile dayanıklı homografi" kullanım atfı için uygun | Yok | — | https://doi.org/10.1145/358669.358692 |
| 3 | Jocher & Qiu (2024). *Ultralytics YOLO11* [Computer software] | github.com/ultralytics/ultralytics (200) | **Doğru, eksik alanlı.** Künye, Ultralytics belgelerinin önerdiği resmî atıfla (yazarlar: Glenn Jocher, Jing Qiu; başlık "Ultralytics YOLO11"; yıl 2024; sürüm 11.0.0) uyumlu. citecheck'in CHECK uyarısı, Zenodo'daki genel "Ultralytics YOLO" (2026, 3 yazar) kaydıyla karşılaştırmadan kaynaklanıyor; bu farklı bir depo kaydıdır | **Destekliyor** (kullanılan yazılımın atfı) | Sürüm numarası ve lisans yok | "(Version 11.0.0) [Computer software]" ekleyin; deneylerde kullanılan **gerçek Ultralytics paket sürümünü** (ör. 8.3.x) Yöntem bölümünde ayrıca belirtin | https://docs.ultralytics.com/models/yolo11/ |
| 4 | Petsiuk, Das & Saenko (2018). *RISE…* BMVC | bmvc2018.org/contents/papers/1064.pdf | **Doğru.** PDF içeriği RISE makalesi (başlık, yazarlar doğrulandı) | **Destekliyor.** Özet: "probing the model with randomly masked versions"; "rastgele girdi yöntemleri" atfı için uygun | Verilen **https** bağlantısı bağlantı hatası veriyor; **http** sürümü çalışıyor | Bağlantıyı `http://bmvc2018.org/contents/papers/1064.pdf` yapın veya arXiv:1806.07421 ekleyin | http://bmvc2018.org/contents/papers/1064.pdf · https://arxiv.org/abs/1806.07421 |
| 5 | Petsiuk, Jain, Manjunatha, Morariu, Mehra, Ordonez & Saenko (2021). *Black-box explanation of object detectors via saliency maps.* CVPR, 11443–11452 | CVF Open Access sayfası (200) | **Doğru.** CVF sürümünde sayfa 11443–11452. IEEE Xplore sürümü (DOI 10.1109/CVPR46437.2021.01128) ise 11438–11447 sayfalarını veriyor | **Destekliyor.** Özet: D-RISE "localization and categorization" benzerlik ölçütü kullanıyor; bildirideki "lokalizasyon ve sınıf uyumu" ifadesiyle örtüşüyor | DOI yok; iki sürüm arasındaki sayfa farkı | DOI ekleyin; DOI'yi verirseniz sayfaları 11438–11447 yapın, CVF bağlantısını korursanız 11443–11452 kalsın (birini seçin, karıştırmayın) | https://doi.org/10.1109/CVPR46437.2021.01128 |
| 6 | Rublee, Rabaud, Konolige & Bradski (2011). *ORB…* ICCV, 2564–2571 | 10.1109/ICCV.2011.6126544 | **Doğru** — Crossref: s. 2564–2571 | **Destekliyor.** ORB'yi tanıtan özgün çalışma | Yok | — | https://doi.org/10.1109/ICCV.2011.6126544 |
| 7 | Sener & Savarese (2018). *Active learning for CNNs: A core-set approach.* ICLR | openreview.net/forum?id=H1aIuk-RW | **Doğru** (arXiv ön baskısı 2017, ICLR 2018) | **Destekliyor.** Özet aktif öğrenmeyi core-set problemi olarak tanımlıyor | Yok | — | https://openreview.net/forum?id=H1aIuk-RW · arXiv:1708.00489 |
| 8 | Settles (2009). *Active learning literature survey* (TR 1648), UW–Madison | research.cs.wisc.edu/techreports/…1648 (200) | **Doğru** | **Destekliyor.** Rapor özeti: aktif öğrenen, etiketlenecek örnekleri seçerek daha az etiketle daha yüksek doğruluğa ulaşmayı hedefler | Yok | — | https://research.cs.wisc.edu/techreports/viewreport.php?report=1648 |
| 9 | Yamani, Alyami, Luqman, Ghanem & Giancola (2024). *Active learning for single-stage object detection in UAV images.* WACV | 10.1109/WACV57701.2024.00187 | **Doğru, sayfa eksik.** Crossref (IEEE): s. 1849–1858; CVF sürümü: s. 1860–1869 | **Destekliyor.** Özet: "Diverse Uncertainty Aggregation (DUA)… more diverse variety of object classes" ve "reducing the number of images… does not necessarily lead to a lower labeling cost" — bildirideki "sınıf çeşitliliğine dayalı belirsizlik toplama ve etiketleme maliyeti" ifadesiyle örtüşüyor | Sayfa numarası yok | DOI ile tutarlı olarak "pp. 1849–1858" ekleyin | https://doi.org/10.1109/WACV57701.2024.00187 · CVF sayfası |
| 10 | Zeiler & Fergus (2014). *Visualizing and understanding convolutional networks.* ECCV 2014, 818–833 | 10.1007/978-3-319-10590-1_53 | **Doğru** — Crossref: LNCS, s. 818–833 | **Destekliyor.** Makalenin "Occlusion Sensitivity" bölümü (tam metin, arXiv:1311.2901 incelendi) görüntünün bölgelerini gri kare ile örtüp sınıflayıcı çıktısını izliyor — bildirideki "perturbasyon temelli açıklama emsali" iddiasının tam karşılığı | Yok (APA için editör ve LNCS cilt bilgisi isteğe bağlı) | — | https://doi.org/10.1007/978-3-319-10590-1_53 |
| 11 | Zhu, Wen, Du, Bian, Ling, Hu, et al. (2018). *VisDrone-VDT2018…* ECCV Workshops | openaccess.thecvf.com/ECCV2018_workshops/ECCV2018_W27.py | **Kısmen hatalı.** Çalışma gerçek; ancak (a) verilen bağlantı makaleye değil W27 atölyesinin **listeleme sayfasına** yönlendiriyor; (b) yayımlanmış sürüm *Computer Vision – ECCV 2018 Workshops*, LNCS, Springer, **2019**, s. 496–518 | **Makul / kısmen.** Özet "viewpoint change and scales" zorluklarını ve video tespit/izleme veri setini tanımlıyor. "Küçük nesne" ve "hareket" ifadeleri özette açıkça geçmiyor ancak veri setinin kapsamıyla uyumlu | Yanlış bağlantı; DOI, sayfa ve yayıncı bilgisi yok | DOI ekleyin: `https://doi.org/10.1007/978-3-030-11021-5_29`, sayfa 496–518. İsteğe bağlı: doğrudan CVF makale sayfasını kullanın | https://doi.org/10.1007/978-3-030-11021-5_29 · CVF makale sayfası: …/content_eccv_2018_workshops/w27/html/Zhu_VisDrone-VDT2018_…_paper.html |

---

## 3. Metin içi atıf ↔ kaynakça eşleşmesi

| Metin içi atıf | Bölüm | Kaynakçada | Not |
|---|---|---|---|
| (Settles, 2009) | Giriş | ✔ | — |
| Sener and Savarese (2018) | Giriş | ✔ | — |
| Yamani et al. (2024) | Giriş | ✔ | — |
| (Zhu et al., 2018) | Giriş | ✔ | Yayımlanma yılı 2019 (LNCS); atölye yılı 2018 — APA'da yayın yılı esas alınır |
| Adebayo et al. (2018) | Kavramsal çerçeve | ✔ | — |
| (Jocher & Qiu, 2024) | Kavramsal çerçeve | ✔ | — |
| (Zeiler & Fergus, 2014) | Kavramsal çerçeve | ✔ | — |
| (Petsiuk et al., 2018) | Kavramsal çerçeve | ✔ | — |
| (Petsiuk et al., 2021) | Kavramsal çerçeve | ✔ | — |
| (Rublee et al., 2011) | Kavramsal çerçeve | ✔ | — |
| (Fischler & Bolles, 1981) | Kavramsal çerçeve | ✔ | — |

- **Kaynakçada olup metinde atıf yapılmayan yayın: yok.**
- **Atıfsız anılan yöntem:** Metin "This is … not Grad-CAM" diyerek Grad-CAM'i anıyor ancak kaynak göstermiyor. Karşılaştırma yapıldığı için Selvaraju et al. (2017, ICCV) eklenmesi önerilir. (Bu öneri, Grad-CAM'in standart özgün kaynağıdır; eklenmeden önce künyesi citecheck ile doğrulanmalıdır.)
- **Bulgular, Yöntem ve Sonuç bölümlerinde hiç atıf yok.** mAP, IoU, NMS gibi ölçütler ve SHA-256 için kaynak gerekmez; ancak "normalized total-variation distance" ölçüsünün tanımı/kaynağı verilmemiştir (bkz. 08 ve hakem raporları).

---

## 4. Atıf–iddia uyumu (citecheck:claims)

`citecheck:claims` 11 atıf cümlesi çıkardı; 8 kaynak için özet indekslerden geldi, 3'ü (Settles, Zeiler & Fergus, Zhu) için özet yayıncı sayfası veya tam metinden elle tamamlandı.

| Etiket | Sayı | Kaynaklar |
|---|---|---|
| SUPPORTED (destekliyor) | 10 | Settles, Sener & Savarese, Yamani et al., Adebayo et al., Jocher & Qiu, Zeiler & Fergus, Petsiuk 2018, Petsiuk 2021, Rublee et al., Fischler & Bolles |
| PLAUSIBLE (makul) | 1 | Zhu et al. — "küçük nesne" ve "hareket" ayrıntısı özette yok, veri setinin içeriğiyle uyumlu |
| UNSUPPORTED (desteklemiyor) | 0 | — |
| CONTRADICTED (çelişkili) | 0 | — |
| UNCHECKED | 0 | — |

**Olumlu gözlem:** Bildiri atıfları aşırı yüklemiyor. Adebayo et al., D-RISE ve Yamani et al. için "bu çalışmalar bizim özel skorumuzu doğrulamaz" diye açıkça sınır çiziliyor. Bu, atıfların bildirinin kendi yöntemini meşrulaştırmak için kullanılmadığını gösterir ve iyi bir uygulamadır.

**Sınırlılık:** Değerlendirme özetlere ve açılabilen tam metinlere (Zeiler & Fergus tam metni, RISE PDF'i, CVF/NeurIPS sayfaları) dayanır. Diğer kaynakların tam metninin derinlerinde geçen bir ayrıntı gözden kaçmış olabilir. Ancak bildirideki atıf cümleleri genel/arka plan nitelikli olduğu için bu risk düşüktür.

---

## 5. Kaynak güncelliği ve literatür kapsamı

| Ölçüt | Durum |
|---|---|
| Yayın yılı dağılımı | 1981, 2009, 2011, 2014, 2018 (×4), 2021, 2024 (×2: biri yazılım) |
| Son 3 yıl (2023–2026) | Hakemli makale olarak yalnızca **1** (Yamani et al., 2024) |
| 2025–2026 kaynağı | **Yok** |

**Kapsam boşlukları** (yeni kaynak eklenirse her biri eklenmeden önce doğrulanmalıdır; ayrıntılı ve doğrulanmış öneriler Hakem 3 raporundadır):
1. **Video / zamansal tutarlılık temelli aktif öğrenme ve kare seçimi** — bildirinin özgünlük iddiasının doğrudan rakibi olan bu alt alan hiç kaynaklanmamış.
2. **Nesne tespiti için aktif öğrenme** — yalnızca Yamani et al. var; tutarlılık veya lokalizasyon temelli seçim yöntemleri yok.
3. **Açıklanabilirlik/saliency sinyalini örnek seçiminde kullanan çalışmalar** — bildirinin ana fikrine en yakın literatür.
4. **Kamera hareketi telafisi / ego-motion** ile drone videosu analizi.
5. **Grad-CAM** (metinde anılıyor, atıfsız).
6. YOLO ailesi ve YOLO11 için ayrıca bir yöntem kaynağı (isteğe bağlı; yazılım atfı mevcut).

Kongre bildirisi için 11 kaynak sayıca kabul edilebilir; ancak özgünlük iddiası taşıyan bir yöntem bildirisi için en yakın literatürün (madde 1–3) yokluğu, kaynak sayısından daha önemli bir eksikliktir.

---

## 6. Tam metin ↔ özet dosyası kaynak/iddia tutarlılığı

- Özet dosyasında atıf ve kaynakça yoktur. MEETCON özet şablonu da kaynakça içermediği için bu bir hata değildir.
- Özet dosyasındaki bilimsel iddialar ve sayılar tam metindekilerle birebir aynıdır (ayrıntılı karşılaştırma: `08_TAM_METIN_OZET_TUTARLILIK.md`).
- Kaynak düzeyinde tutarsızlık **yoktur**. Başlıktaki "Active Learning" ifadesi, tam metnin Giriş bölümünde Settles (2009) ve Yamani et al. (2024) ile tanımlanan aktif öğrenme döngüsünün gerçekte uygulanmamasıyla (tek turlu seçim) gerilim yaratır. Bu, kaynak değil terminoloji sorunudur (bkz. 08).

---

## 7. Düzeltme listesi (yalnızca kaynakça)

| Öncelik | Kaynak | Düzeltme |
|---|---|---|
| Gönderim öncesi | Zhu et al. | Bağlantıyı DOI ile değiştirin: 10.1007/978-3-030-11021-5_29; "Computer Vision – ECCV 2018 Workshops (LNCS), Springer, pp. 496–518" ekleyin; yayın yılını 2019 ile uyumlu hâle getirin (metin içi atıf dahil) veya atölye yılı 2018'i kullanma gerekçenizi tutarlı uygulayın |
| Gönderim öncesi | Petsiuk et al. (2018) | Çalışmayan https bağlantısını http veya arXiv:1806.07421 ile değiştirin |
| Önerilir | Petsiuk et al. (2021) | DOI ekleyin; sayfa aralığını seçilen sürümle tutarlı yapın |
| Önerilir | Yamani et al. (2024) | Sayfa ekleyin (IEEE: 1849–1858) |
| Önerilir | Jocher & Qiu (2024) | "(Version 11.0.0)" ekleyin; kullanılan paket sürümünü Yöntem bölümüne yazın |
| Önerilir | Metin | Grad-CAM için kaynak ekleyin (künye eklemeden önce doğrulanmalıdır) |

> Not: Bu raporda yer alan bütün düzeltilmiş değerler, açılan kayıtlardan (Crossref, CVF, NeurIPS, Ultralytics belgeleri) alınmıştır. Bellekten künye yazılmamıştır. Grad-CAM önerisi yalnızca yön göstermek içindir ve eklenmeden önce doğrulanmalıdır.
