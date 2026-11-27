# 01 — Kaynakça ve Atıf Doğrulaması (Revize Tam Metin)

**İncelenen dosya:** `MEETCON_EGE_5_TAM_METIN_REVIZE.docx` (kaynakça bölümü + metin içi atıflar)
**Tarih:** 05.11.2026
**Araçlar:** `citecheck:verify` (citecheck 0.4.1: Crossref, arXiv, Semantic Scholar, OpenAlex, doi.org) ve `citecheck:claims` (atıf cümlesi ile kaynak özetinin eşleştirilmesi). Orijinal Word dosyası değiştirilmedi. Kaynaklar, yazıldığı biçimiyle (düzeltilmeden) JSON listesine aktarıldı.

> Esas alınan kaynak sayısı **revize sürümdeki 13 kaynaktır**. Önceki sürümde 11 kaynak vardı; Bengar et al. (2019) ve Selvaraju et al. (2017) yeni eklenmiş.

---

## 1. Özet

| Gösterge | Sonuç |
|---|---|
| Kaynak sayısı | **13** |
| VERIFIED (başlık, yazar ve yıl indeks kaydıyla uyumlu) | **11** |
| CHECK (eser gerçek, bir alan farklı) | **2** — Adebayo et al. (2018) yazar adı hatası; Jocher & Qiu (2024) indekslenmeyen yazılım kaydı |
| MISMATCH / NOT_FOUND / uydurma şüphesi | **0** |
| Geri çekilmiş yayın | **0** |
| Metin içi atıf → kaynakça eşleşmesi | **13 / 13** (her kaynak metinde tam olarak bir kez atıflanıyor) |
| Kaynakçada olup metinde atıflanmayan | **Yok** |
| Atıf–iddia uyumu (özeti olan 9 çift) | **9 DESTEKLİYOR**, 0 makul, 0 desteklemiyor, 0 çelişkili |
| Özet bulunamayan (UNCHECKED) | **4** — Settles (2009), Zeiler & Fergus (2014), Zhu et al. (2019), Jocher & Qiu (2024) |

**Sonuç:** Kaynakçada uydurma, yanlış yazarlı veya başka yayına çözümlenen DOI yok. Masa başı ret riski taşıyan bir kaynak sorunu bulunmuyor. Düzeltilmesi gereken tek gerçek hata, Adebayo et al. (2018) kaydındaki üçüncü yazarın baş harfi. Bu hata **revizyon sırasında yeni ortaya çıkmış**: önceki sürümde "Muelly, M." doğru yazılmıştı.

---

## 2. Sorunlu kaynaklar

| # | Kaynak | Sorun | Kanıt | Düzeltme |
|---|---|---|---|---|
| 1 | Adebayo, J., Gilmer, J., **Muelly, J.**, Goodfellow, I., Hardt, M., & Kim, B. (2018). *Sanity checks for saliency maps.* NeurIPS 31 | Üçüncü yazarın adı **Michael Muelly**. "J." baş harfi yanlış. Önceki sürümde "Muelly, M." doğruydu, yani hata revizyonda girmiş. | arXiv kaydı: https://arxiv.org/abs/1810.03292 — "Julius Adebayo, Justin Gilmer, Michael Muelly, …" | "Muelly, J." → **"Muelly, M."** |
| 2 | Jocher, G., & Qiu, J. (2024). *Ultralytics YOLO11 (Version 11.0.0) [Computer software].* | Yazılım kaydı; akademik indekste yer almaz. URL canlı (HTTP 200). Hata değil. | https://docs.ultralytics.com/models/yolo11/ | İsteğe bağlı: deneylerde kullanılan paket sürümünü (Ultralytics **8.4.175**) yöntem bölümünde zaten veriyorsunuz. Kaynakçada GitHub deposu (https://github.com/ultralytics/ultralytics) da gösterilebilir. |

### Küçük biçim gözlemleri (VERIFIED kaynaklarda)

| Kaynak | Gözlem | Kanıt |
|---|---|---|
| Bengar et al. (2019) | DOI verilmemiş. Crossref kaydı: `10.1109/ICCVW.2019.00120` | https://doi.org/10.1109/iccvw.2019.00120 |
| Petsiuk et al. (2021) | DOI verilmemiş. Crossref: `10.1109/CVPR46437.2021.01128` | https://doi.org/10.1109/cvpr46437.2021.01128 |
| Yamani et al. (2024) | Sayfa 1860–1869 (CVF sürümü). IEEE/Crossref sürümünde 1849–1858; DOI `10.1109/WACV57701.2024.00187`. Hangi sürüm atıflanıyorsa ona uygun sayfa kullanılmalı. | https://doi.org/10.1109/wacv57701.2024.00187 |
| Sener & Savarese (2018) | ICLR 2018 olarak doğru. arXiv ön baskısı 2017 tarihli (1708.00489); yıl farkı normaldir. | https://openreview.net/forum?id=H1aIuk-RW · https://arxiv.org/abs/1708.00489 |
| Petsiuk et al. (2018) | BMVC 2018; bağlantı arXiv'e yönlendiriyor. Kabul edilebilir. | https://arxiv.org/abs/1806.07421 |
| Zhu et al. (2019) | Önceki turda istenen düzeltme yapılmış: DOI, LNCS, s. 496–518, yıl 2019 ✔ | https://doi.org/10.1007/978-3-030-11021-5_29 |
| Settles (2009) | Bağlantı MINDS@UW deposuna güncellenmiş ✔ | https://minds.wisconsin.edu/handle/1793/60660 |
| Selvaraju et al. (2017) | Yeni eklendi, DOI doğru ✔ | https://doi.org/10.1109/ICCV.2017.74 |

---

## 3. Kaynak bazında doğrulama tablosu

| # | Kaynak | citecheck | Doğrulama bağlantısı | Metin içi atıf ve iddia | Atıf–iddia kararı |
|---|---|---|---|---|---|
| 1 | Adebayo et al. (2018) | CHECK (yazar baş harfi) | https://arxiv.org/abs/1810.03292 | "Adebayo et al. (2018) showed why visual saliency alone cannot establish explanation fidelity." | **DESTEKLİYOR** — özet: "reliance, solely, on visual assessment can be misleading" ve bazı saliency yöntemlerinin modelden bağımsız olduğu |
| 2 | Bengar et al. (2019) | VERIFIED | https://doi.org/10.1109/iccvw.2019.00120 | "used temporal coherence and tracked detections to estimate errors for active learning in videos" | **DESTEKLİYOR** — özet: zamansal tutarlılık, ileri-geri izlenen tespitler, FP/FN hata tahmini |
| 3 | Fischler & Bolles (1981) | VERIFIED | https://doi.org/10.1145/358669.358692 | Homografinin RANSAC ile kestirilmesi | **DESTEKLİYOR** — RANSAC'ı tanıtan çalışma (araç atfı) |
| 4 | Jocher & Qiu (2024) | CHECK (yazılım) | https://docs.ultralytics.com/models/yolo11/ | YOLO11n / Ultralytics uygulaması | **UNCHECKED** (özet yok) — araç atfı olarak uygun |
| 5 | Petsiuk et al. (2018) | VERIFIED | https://arxiv.org/abs/1806.07421 | Rastgele maskeli girdi yöntemleri emsali | **DESTEKLİYOR** — RISE: rastgele maskelenmiş girdilerle önem haritası |
| 6 | Petsiuk et al. (2021) | VERIFIED | https://doi.org/10.1109/cvpr46437.2021.01128 | "D-RISE extends black-box explanation ideas to object detector predictions, including localization and class agreement" | **DESTEKLİYOR** — özet: konum ve kategori bileşenli benzerlik metriği, YOLOv3 ve Faster R-CNN |
| 7 | Rublee et al. (2011) | VERIFIED | https://doi.org/10.1109/ICCV.2011.6126544 | ORB öznitelik eşleştirme | **DESTEKLİYOR** — ORB'u tanıtan çalışma |
| 8 | Selvaraju et al. (2017) | VERIFIED | https://doi.org/10.1109/ICCV.2017.74 | Gradyan temelli Grad-CAM ile karşılaştırma | **DESTEKLİYOR** — Grad-CAM: son evrişim katmanına akan gradyanlarla konum haritası |
| 9 | Sener & Savarese (2018) | VERIFIED | https://openreview.net/forum?id=H1aIuk-RW | "formulated a core-set perspective for convolutional networks" | **DESTEKLİYOR** — aktif öğrenmeyi core-set seçimi olarak tanımlıyor |
| 10 | Settles (2009) | VERIFIED | https://minds.wisconsin.edu/handle/1793/60660 | Aktif öğrenmenin genel tanımı | **UNCHECKED** (özet indekste yok) — literatür taraması; iddia kapsamında |
| 11 | Yamani et al. (2024) | VERIFIED | https://doi.org/10.1109/wacv57701.2024.00187 | "examined class-diverse uncertainty aggregation and annotation cost" | **DESTEKLİYOR** — özet: Diverse Uncertainty Aggregation, sınıf dengesizliği, etiketleme maliyeti |
| 12 | Zeiler & Fergus (2014) | VERIFIED | https://doi.org/10.1007/978-3-319-10590-1_53 | Perturbasyon temelli görselleştirme emsali | **UNCHECKED** (özet yok). Önceki turda tam metin (arXiv:1311.2901) incelenmiş ve "occlusion sensitivity" bölümü bulunmuştu; bu turda yeniden açılmadı. |
| 13 | Zhu et al. (2019) | VERIFIED | https://doi.org/10.1007/978-3-030-11021-5_29 | "difficulty of detecting small objects amid viewpoint changes and motion" | **UNCHECKED** (özet yok). Önceki turda "makul" bulunmuştu; "küçük nesne" ifadesi özette açıkça geçmiyordu. |

> **Sınırlılık:** Atıf–iddia değerlendirmesi özetlere ve önceki turda açılan tam metinlere dayanır. Kaynakların derinlerinde geçen bir ayrıntı gözden kaçmış olabilir. Ancak bildirideki atıf cümleleri genel/arka plan nitelikli olduğu için bu risk düşüktür. **Tam metnine bu turda erişilmeyen hiçbir kaynak "kesin doğrulanmış" olarak işaretlenmemiştir**; VERIFIED etiketi künye doğruluğunu, DESTEKLİYOR etiketi özetle uyumu gösterir.

### Olumlu gözlem

Bildiri atıfları aşırı yüklemiyor. Adebayo et al., D-RISE, Yamani et al. ve Bengar et al. için "bu çalışmalar bizim skorumuzu doğrulamaz" diye açıkça sınır çiziliyor. Bengar et al. eklenmesi, önceki turda en çok eksikliği hissedilen yakın çalışmayı doğru bağlamda ("we do not replicate their error-based baseline") konumlandırıyor.

---

## 4. Eksik ve konuyla doğrudan ilgili literatür

Aşağıdaki adayların her biri bu turda `citecheck:verify` ile indeks kaydına karşı **doğrulandı** (6/6 VERIFIED). Bellekten yazılmadı. Hangilerinin ekleneceği yazarların kararıdır. Ekleme yapılırsa atıf cümlesi kaynağın gerçekten söylediğiyle uyumlu olmalı ve yeniden `citecheck` çalıştırılmalıdır.

| Aday | Neden ilgili | Doğrulama |
|---|---|---|
| Choi, J., Elezi, I., Lee, H.-J., Farabet, C., & Alvarez, J. M. (2021). *Active learning for deep object detection via probabilistic modeling.* ICCV | Nesne tespiti için belirsizlik temelli aktif öğrenme; bildirinin "uncertainty sampling uygulanmadı" ifadesine karşılık gelen temel yaklaşım | https://doi.org/10.1109/iccv48922.2021.01010 |
| Kao, C.-C., Lee, T.-Y., Sen, P., & Liu, M.-Y. (2018/2019). *Localization-aware active learning for object detection.* ACCV 2018 (LNCS 2019) | Konum belirsizliği temelli seçim; bildirideki homografi + IoU eşleşmesine kavramsal olarak yakın | https://doi.org/10.1007/978-3-030-20876-9_32 |
| Haussmann, E., et al. (2020). *Scalable active learning for object detection.* IEEE IV | Video/sürüş verisinde tespit için ölçeklenebilir veri seçimi; rastgele seçimle karşılaştırma | https://doi.org/10.1109/iv47402.2020.9304793 |
| Yuan, T., et al. (2021). *Multiple instance active learning for object detection.* CVPR | Görüntü düzeyinde örnek seçimi için güncel tespit aktif öğrenmesi | https://doi.org/10.1109/cvpr46437.2021.00529 |
| Ash, J. T., et al. (2020). *Deep batch active learning by diverse, uncertain gradient lower bounds.* ICLR (BADGE) | Belirsizlik + çeşitlilik birleşimi; Sener & Savarese'nin tamamlayıcısı | https://arxiv.org/abs/1906.03671 (ICLR 2020) |
| Du, D., et al. (2018). *The unmanned aerial vehicle benchmark: Object detection and tracking.* ECCV (UAVDT) | İnsan/taşıt içeren drone videosu ölçütü; VisDrone'un yanında doğal arka plan kaynağı | https://doi.org/10.1007/978-3-030-01249-6_23 |

**Kapsam boşluğu (değişmedi):** Hakemli kaynakların yalnızca biri (Yamani et al., 2024) 2023 sonrasına ait. 2025–2026 kaynağı yok. Kongre bildirisi için ret nedeni değildir; ancak bir veya iki güncel kaynak eklemek özgünlük konumlandırmasını güçlendirir.

---

## 5. Önceki tura göre değişim

| Önceki turdaki kaynakça bulgusu | Durum |
|---|---|
| Zhu et al. bağlantısı makaleye değil listeleme sayfasına gidiyordu; yıl 2018 | **Giderildi** (DOI, LNCS, sayfa, 2019) |
| RISE bağlantısı çalışmıyordu | **Giderildi** (arXiv) |
| Jocher & Qiu sürüm bilgisi yoktu | **Giderildi** ("Version 11.0.0") |
| Bengar et al. (zamansal tutarlılık temelli video AL) eksikti | **Giderildi** |
| Grad-CAM'e atıf yoktu | **Giderildi** |
| Petsiuk 2021 ve Yamani 2024 için DOI ve sayfa uyumu | **Kısmen** (Yamani'de CVF sayfaları var, DOI yok; Petsiuk 2021'de DOI yok) |
| Nesne tespiti için AL ve güncel literatür eksik | **Kısmen** (Bengar eklendi; tespit-AL ve 2023 sonrası kaynak hâlâ yok) |
| **Yeni hata** | Adebayo et al. kaydında "Muelly, J." (önceki sürümde doğruydu) |

---

## 6. Yapılması gerekenler (öncelik sırasıyla)

1. **Adebayo et al. (2018): "Muelly, J." → "Muelly, M."** (zorunlu; 1 dakika).
2. Bengar et al. (2019) ve Petsiuk et al. (2021) için DOI ekleyin (isteğe bağlı; APA 7 DOI'yi önerir).
3. Yamani et al. (2024) için atıflanan sürümü (CVF veya IEEE) netleştirin; DOI kullanılıyorsa sayfa 1849–1858 olmalı.
4. İsteğe bağlı: §4'teki doğrulanmış adaylardan bir veya ikisini (ör. Choi et al. 2021) giriş paragrafına bir cümleyle ekleyin. Her ekleme sonrası `citecheck` yeniden çalıştırılmalı.

*Ham çıktılar: `C:/Users/Talha Eser/.claude/plugins/data/citecheck-citecheck/report.json`, `claims.json`, `cand_report.json`.*
