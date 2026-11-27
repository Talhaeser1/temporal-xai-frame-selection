# 04 — Hakem 2 — Deneysel Yöntem ve İstatistik

**Hakem kod adı:** `bravo` · **Karar (simülasyon):** **Majör revizyon**
**Bildiri:** MEETCON_EGE_5_TAM_METIN_REVIZE.docx + MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx · **Tarih:** 05.11.2026

> ⚠️ **Bu bir hakem simülasyonudur, gerçek MEETCON-EGE kararı değildir.** Resmî kongre değerlendirmesi 1–3 gün içinde "kabul veya red" olarak bildirilir.

**Yöntem:** `paper-review` Skill'i. Hakem, ayrı bir `claude -p --model sonnet` süreci olarak çalıştırıldı ve diğer dört hakemin çıktısını görmedi. Şablon: `reviewer.md (standart)`. İzinler: yalnızca `arxiv_search.py` için Bash (`--allowedTools`); `--dangerously-skip-permissions` **kullanılmadı**. Rol, Skill'in kendi `build_prompt` işlevine eklenen rol talimatıyla verildi; Skill betiği tek ortak alan desteklediği için ince bir sarmalayıcı kullanıldı (`_paper_review_ham/` içinde ham çıktı). Hakeme verilen paket: revize tam metin + özet dosyası + doğrulanmış kongre kuralları + biçim ölçümleri + koordinatörün deney kayıtlarından doğruladığı olgular (EK D, bildiride bulunmadıkları açıkça belirtilerek) + önceki tur eleştiri listesi.

**Koordinatör doğrulama notları** (hakem metni değiştirilmedi; bu notlar yalnızca okuyucu içindir):
- SSoT tohumu bu hakeme 'Related work' merceğini atadı; rol talimatı (deney ve istatistik) yine de raporun büyük kısmına yön verdi.
- **Düzeltme:** Hakem §3'te 'XAI hattı yapısı gereği yalnızca insan izlerini skorluyor' diyor. Bu, EK D8 ve kayıtla (`xai_puanlari.csv`: 344 izin 25'i taşıt, skorlanmış) **çelişir**. Aynı hakem §7'de doğru bilgiyi veriyor. Doğru olan §7'dir.
- Hakem §1'de MI-AOD ve Brust et al. çalışmalarını 'bellekten, kimlik numarası olmadan' anıyor. MI-AOD, koordinatörün citecheck ile doğruladığı Yuan et al. (2021, CVPR, doi:10.1109/cvpr46437.2021.00529) çalışmasıdır. Brust et al. bu denetimde doğrulanmadı ve önerilmemelidir.
- Hakemin 'P/R işlem noktası değerlendirilen kümenin kendisinde (maksimum F1) seçilir' gözlemi Ultralytics davranışıyla uyumludur.
- Hakemin 'seed'ler arası SS birkaç puana çıkabilir' ifadesini kendisi 'genel öngörü, bu veriye ait ölçüm değil' diye işaretlemiş; bu çalışmada ölçülmemiştir.

---

## Hakem raporu (değiştirilmemiş)

SEED: 2e3fe0b6e764eeb3413ff584cdb8547c

LENS: Related work and novelty attribution (0x2e = 46, 46 mod 6 = 4)
STANCE: Skeptical-but-fair (0x3f = 63, 63 mod 3 = 0)

Not run: I did not execute the paper's code or re-run any training. I recomputed the numbers from the paper's tables and used EK D as supplied. The single arXiv query I ran returned only tangentially related results.

### Özet

Bildiri, tek bir drone videosunda (10.416 kare, 100/50/100 eğitim/doğrulama/test) YOLO11n ile üç koşulu karşılaştırır. Koşullar: 100 görüntülük taban model, kamera hareketi telafili "XAI" kare sıralamasıyla seçilen 100 kare eklenmiş 200'lük model ve etiketli bir koleksiyondan seed 42 ile rastgele seçilen 100 görüntü eklenmiş 200'lük model. Sonuçlar tek test kümesinde (100 görüntü, 450 kutu) ve tek eğitim tohumuyla alınmıştır. Genel mAP50-95 değerleri taban 66,79, XAI 69,17 ve rastgele 71,68'dir. Vehicle sınıfında XAI 63,91, rastgele 68,63, taban 67,16 almıştır. Yazarlar seçim yöntemine nedensellik atfetmez; asıl bulgu olarak XAI koşulunda taşıt mAP50-95 düşüşünü raporlar.

Metindeki aritmetiği yeniden hesapladım ve tutarlı buldum:
- 69,17 − 66,79 = 2,38; 71,68 − 66,79 = 4,89; 71,68 − 69,17 = 2,51.
- Makro ortalamalar: (74,43 + 63,91)/2 = 69,17 ve (74,73 + 68,63)/2 = 71,68.
- Fark ayrışımı: taşıt katkısı 4,72/2 = 2,36, insan katkısı 0,30/2 = 0,15.
- Sınıf bazlı P/R değerlerinin ortalaması genel P/R ile uyuşuyor.
- 103 + 347 = 450 kutu; 10.416/29,97 ≈ 347,5 s.

Bildirinin dili genel olarak ölçülüdür. Ancak EK D ile karşılaştırıldığında asıl kritik sorunlar şunlardır:
- Rastgele kolda bildirinin hiç belirtmediği bir sızıntı var.
- Bazı yöntem ifadeleri yanlış ya da gereksiz belirsiz bırakılmış.
- "Rastgele" kol, doğru kontrol olmaktan uzak.

### Majör sorunlar

**1. Yeni "XAI" katkısı ve rastgele-taban kontrolü ilgili yazına göre konumlandırılmamış (merceğim: ilgili çalışmalar ve yenilik atfı).**
- **Sorun:** Bildiri yalnızca 13 kaynak atıf yapar ve nesne tespitinde aktif öğrenme yazınının büyük kısmını göz ardı eder.
  - Atıflar genel (Settles 2009, Sener & Savarese 2018) ve tek bir UAV makalesi (Yamani 2024) ile sınırlıdır.
  - Algılayıcıya özgü belirsizlik, çeşitlilik ve hibrit seçim yöntemleri (örn. detection-AL literatüründe MI-AOD ve Brust ve ark. gibi çalışmalar) hiç anılmamış. Bunları belleğimden anıyorum, aramada görmediğim için kimlik numarası veremiyorum.
  - Aramada görülen [2205.07708] gibi çalışmalar çeşitlilik tabanlı aktif öğrenmeyi bütçe kısıtında rastgele ve diğer seçim kuralıyla karşılaştırmanın standart pratik olduğunu gösterir.
- **Yer:** GİRİŞ ve BACKGROUND AND RELATED WORK; Kaynakça (13 kaynak).
- **Neden önemli:**
  - "XAI destekli seçim" fikrinin yenilik düzeyi okuyucu tarafından değerlendirilemiyor.
  - Çok yinelemeli bütçe eğrileri ve çoklu rastgele çekilişle karşılaştırma standardı bu yazında bilinir. Burada tek bütçe (+100) ve tek rastgele çekiliş kullanılmış.
  - Bengar ve ark.'nın (2019) zamansal tutarlılık temelli yaklaşımı ve Yamani ve ark. (2024) "kapsam dışı" denerek geçilmiş. Bu, rakip ölçütlerin hiçbir şekilde çalıştırılmamasının gerekçesi olamaz.
  - Başlıktaki "Temporal XAI Frame Selection" ifadesi, fiilen yapılan şeyin (tek bir özel perturbasyon skoru ve tek video) çok ötesinde bir yöntem ailesi çağrıştırıyor.
- **Çözüm:**
  - Detection-AL yazınından en az 6–8 çalışma ekleyin (belirsizlik, çeşitlilik ve video bağlamı).
  - "Rastgele seçim düşük bütçede genellikle güçlü bir taban çizgisidir" literatürüne dayanarak rastgele kontrolü bu çerçevede tartışın.
  - Başlığı, tek-video pilot ve "sıralama iş akışı" ile daha uyumlu hale getirin (örn. "XAI" yerine "perturbation-based drift ranking").
- **Önem:** Önemli. **Zamanlama:** Gönderim öncesi (metin düzeyinde, kaynak ekleme).

**2. Rastgele kolda bildirinin raporlamadığı zamansal sızıntı var ve bildirideki sızıntı tartışması yanlış yöne bakıyor.**
- **Sorun:** EK D2–D3'e göre rastgele havuz (1.142 etiketli görüntü) aynı videonun kareleridir. Elemede yalnızca birebir SHA-256 ve aynı kare numarası kullanılmıştır, zaman bölgesine göre eleme yapılmamıştır. Sonuç:
  - Seçilen 100 rastgele kareden 3'ü test bölgesinde, 2'si doğrulama bölgesindedir.
  - Bu kareler en yakın test karesine 3–6 kare (0,1–0,2 s) uzaktadır ve görsel olarak aynı sahne ve aynı taşıtları içerir (gri ölçekli korelasyon 0,77–0,82).
  - Doğrulama komşuları 1 kare uzakta, korelasyon 0,92–0,96.
  - Doğrulama kümesi best.pt seçiminde kullanıldı.
  - XAI kolunda böyle bir yakınlık yok. XAI havuzunun test bölgesine en yakın mesafesi 539 kare (≈18 s).
- **Yer:** METHODOLOGY › "Video, Data Splits and Duplicate Checks" ve DISCUSSION. Bildiri "temporal proximity or near-duplicate leakage remains possible" diyor, ancak bunu XAI havuzu için söylüyor ("time distance between the separate 900-frame XAI pool and evaluation images was not established"). Rastgele havuzun aynı videodan geldiğini hiç belirtmiyor, yalnızca "existing annotated collection" diyor.
- **Neden önemli:**
  - Çalışmanın asıl karşılaştırması olan rastgele − XAI = +2,51 yp, asimetrik bir sızıntıyla şişmiş olabilir. EK D5'te yakın 17 test görüntüsü çıkarıldığında fark 1,99 yp'ye iniyor (tam testte 2,51). Yani fark küçülüyor ama kaybolmuyor.
  - Sızıntının etkisi özellikle taşıt sınıfında önemli, çünkü test taşıt-yoğun bir yol sahnesi (347 kutu) ve sızan kareler bu sahneden.
  - Doğrulama komşuluğu, rastgele kolun en iyi epoch seçimini (epoch 49) dolaylı olarak kayırmış olabilir.
  - Bildiri "mümkün" diyerek sızıntıyı bir olasılık olarak sunuyor. Oysa kayıtlarda sızıntı doğrulanmış.
- **Çözüm:**
  - Rastgele havuzu 9420–10416 (test) ve 8904–9411 (doğrulama) bölgeleri ± tampon dışında yeniden örnekleyin ve iki modeli yeniden eğitin.
  - Bu mümkün değilse en azından D5'teki duyarlılık analizini (yakın kareler çıkarılmış) bildiriye ekleyin ve sızıntıyı açıkça kabul eden bir cümle yazın.
  - XAI havuzunun test bölgesine 539 kare uzaklıkta olduğunu raporlayın. Mevcut "doğrulanmadı" ifadesi gereksiz yere belirsiz.
- **Önem:** Kritik. **Zamanlama:** Gönderim öncesi (metin değişikliği şart; yeniden eğitim ideal).

**3. XAI ve rastgele kollar arasındaki karşılaştırma yöntemi bakımından eşdeğer değil; "seçim kuralı" etkisi ile "sahne/sınıf kapsamı" etkisi ayrıştırılamıyor.**
- **Sorun:** İki kol üç boyutta birden farklı: aday havuzu, sınıf bileşimi ve sahne kapsamı.
  - Havuz farkı: XAI için ham 900 kare (etiket gerekiyor), rastgele için hazır etiketli 861 uygun aday.
  - Sınıf bileşimi: XAI 529 insan / 0 taşıt, rastgele 374 / 38.
  - Sahne kapsamı (EK D9): koordinatörün görsel kontrolünde 100 XAI karesinin tamamı park, yürüyüş yolu ve spor alanı sahnesi. Yol veya taşıt görünmüyor. Test ise taşıt yoğun yol sahnesi.
  - Başlangıç eğitim kümesi 312 insan / 44 taşıt, doğrulama 72 insan / 189 taşıt, test 103 / 347 (EK D10). Bu dağılımlar bildiride yalnızca test için veriliyor. Eğitim ve doğrulama sınıf dağılımları yok.
- **Yer:** Tablo 1, Tablo 3, METHODOLOGY ve DISCUSSION.
- **Neden önemli:**
  - Bildirinin "asıl bulgusu" olan vehicle mAP50-95 düşüşü (67,16 → 63,91) ve rastgele kolda olmaması, seçim kuralından çok sahne/alan uyuşmazlığıyla açıklanabilir.
  - XAI hattı yapısı gereği yalnızca insan izlerini skorluyor ve son 100 seçimin tamamı insan izi (EK D8). Dolayısıyla "taşıt yok" bir tasarım sonucu, bir sürpriz değil.
  - Bildirinin "görsel olarak görünen ama etiketlenmemiş taşıt olabilir" kaygısı büyük olasılıkla boşa, çünkü EK D9'a göre kareler taşıt içermiyor. Gerçek neden sahne kapsamı.
- **Çözüm:**
  - Dengeleyici kontroller ekleyin: (a) rastgele 100 kareyi aynı 900'lük havuzdan çekin ve etiketleyin; (b) insan-yoğun, taşıtsız rastgele alt küme; (c) sınıf-eşleştirilmiş (stratified) rastgele.
  - Eğitim, doğrulama ve test için sınıf ve sahne dağılımlarını tek bir tabloda verin.
  - Tablo 3'e her kol için eğitimdeki sınıf başına kutu sayısını ekleyin.
- **Önem:** Kritik. **Zamanlama:** Tablo ve metin düzeltmeleri gönderim öncesi; yeni kontrol deneyleri sonrası.

**4. Belirsizlik niceliği yok; mevcut hakem-dışı bootstrap iyimser ve eğitim varyansını dışlıyor. Tek tohum "bulgu" cümlelerini taşımıyor.**
- **Sorun:** Bildiri "No multiple-seed distributions, confidence intervals or significance tests were generated" diyor. Sınıf bazlı farkların tamamı tek eğitim koşusuna dayanıyor. EK D6'daki görüntü düzeyinde eşleştirilmiş bootstrap (2000 tekrar, yalnızca test örnekleme belirsizliği):
  - Rastgele − XAI genel: ortalama 2,67 yp, %95 GA [0,90; 4,42].
  - İnsan: [−2,31; 3,46].
  - Taşıt: [2,64; 7,00].
  - XAI − Taban taşıt: [−5,23; −1,47].
  - Ardışık kareler korele olduğundan aralıklar iyimser; eğitim tohumu ve rastgele çekiliş varyansı da yok.
- **Yer:** "Findings" bölümü ve Sonuç.
- **Neden önemli:**
  - İnsan sınıfı test kutusu 103 ve yalnızca 35 görüntüde. Bu sınıfta 0,30 yp'lik fark gürültü düzeyinde.
  - Fark açıkça tek video, tek tohum, tek rastgele çekilişe dayanıyor. YOLO eğitiminde tohumlar arası mAP50-95 standart sapması düşük veri rejiminde genellikle birkaç puana çıkabilir (benim genel öngörüm, bu veriye ait bir ölçüm değil). Raporlanan 2,38 ve 2,51 yp'lik farklar bu büyüklükte olabilir.
  - "Most concrete class-level finding" olarak seçilen vehicle düşüşü, bildirinin kendi güvenilir bulgusu olarak sunulamayacak kadar karıştırılmış (bkz. madde 3).
- **Çözüm:**
  - Her kol için en az 3–5 tohum (hem eğitim hem rastgele çekiliş) çalıştırıp ortalama ± standart sapma verin.
  - Eşleştirilmiş bootstrap GA'larını (blok bootstrap ile) ve sızıntı duyarlılık analizini bildiriye ekleyin.
- **Önem:** Önemli. **Zamanlama:** Mevcut bootstrap'in eklenmesi gönderim öncesi; çoklu tohum sonrası.

**5. Eğitim koşullarının eşitliği yanlış raporlanmış ve eğitim bütçesi kolları karıştırıyor.**
- **Sorun:** Bildiri "effective nominal batch=2 with nbs=64" diyor. EK D7'ye göre nbs=64 ve batch=2 olduğunda gradyan biriktirme 32'dir ve etkin batch 64'tür. Ayrıca:
  - Üç model de 50 epoch'un tamamını koştu, erken durma tetiklenmedi.
  - En iyi epoch'lar: taban 39, XAI 37, rastgele 49.
  - Etkin batch 64 ile epoch başına optimizer adımı çok az. Benim kaba hesabım: 100 görüntü ile ~1–2, 200 görüntü ile ~3 adım/epoch, yani toplam birkaç yüz adım altında. Bu EK D7'den kendi türetmem.
  - Rastgele modelin en iyi epoch'unun son epoch'a (49) çok yakın olması eğitimin yakınsamadan kesildiğini gösteriyor. Dolayısıyla skorlar "veri kalitesini" mi yoksa "kaç adım atıldığını" mı yansıtıyor, belli değil.
  - Taban optimizer'ı belirsiz bırakılmış ("not independently verified"). EK D7 bunu çözüyor: optimizer=auto, nc=2 ve <10.000 iterasyonda AdamW, lr0=0,001667 seçiliyor. Yalnızca warmup_bias_lr farklı (0,0'a karşı 0,1). Bildiri bunu bilmeden "not established that the baseline used different optimization" demiş; doğrulanmış bilgiyi kullanmamış.
- **Yer:** METHODOLOGY › "Training and Evaluation Protocol".
- **Neden önemli:** Taban-200 karşılaştırması eğitim adımı sayısı ve iki küçük ayar farkıyla karışık. Yakınsamamış modellerde 2–3 yp'lik fark, veri farkından çok ısınma ve adım sayısı farkı olabilir.
- **Çözüm:**
  - "nominal batch=2" ifadesini düzeltin ("batch 2, accumulate 32, effective batch 64").
  - Üç modelin optimizer, lr ve warmup farklarını tabloyla verin.
  - Epoch'u artıran (örn. 150–300) veya adım sayısını eşitleyen bir kontrol ekleyin.
- **Önem:** Önemli. **Zamanlama:** Düzeltme gönderim öncesi; ek eğitim sonrası.

**6. Metrik yorumu: P ve R işlem noktasına bağlı ve test kümesinden seçiliyor; küçük "XAI daha yüksek precision" bulgusu yorumlanamaz.**
- **Sorun:** Precision ve recall "validation software's chosen operating point" ile raporlanıyor. Ultralytics bu noktayı değerlendirilen kümenin kendisinden (genellikle F1'i maksimize eden güven eşiği) seçer. Bu nedenle eşik modeller arasında farklı ve test üzerinde seçilmiş, yani karşılaştırma için hakkaniyetli değil. Aynı sebeple Tablo 2'deki "XAI daha yüksek precision" (94,04 − 93,40 = 0,64) ve taban recall 84,66 → 95,24 gibi farklar işlem noktası farkına bağlı olabilir. Ayrıca makro ortalama ile 103'e karşı 347 kutu ağırlığı arasındaki fark bildiride bir cümleyle geçilmiş; mikro (kutu ağırlıklı) sonuç verilmemiş.
- **Yer:** Tablo 2 ve ilgili paragraf; Tablo 4.
- **Neden önemli:** Taşıtlar kutuların %77'sini oluşturduğundan makro ortalama, nadir ve zor insan sınıfına yüksek ağırlık veriyor. Hangi ortalamanın "genel" sayılacağı sonucu değiştirebilir.
- **Çözüm:** P/R'yi sabit bir güven eşiğinde (örn. 0,25 ve 0,5) raporlayın, kutu ağırlıklı mAP'yi ekleyin ve PR eğrisi veya F1 eğrisi verin.
- **Önem:** Küçük–Önemli. **Zamanlama:** Gönderim öncesi (metin), eğri sonrası.

**7. Bildirinin doğrulanmış gerçekleri geri tutması ve bazı yöntem iddialarının yanlış olması, güvenilirliği ve tekrarlanabilirliği zedeliyor.**
- **Sorun:** EK D'ye göre:
  - D1: Bölme zaman bloklu yapılmış (eğitim+havuz 0–8895, doğrulama 8904–9411, test 9420–10416, tampon 0,3 s ≈ 9 kare). Bildiri "strict time-block holdout is not claimed" ve "kare indeksleri doğrulanmadı" diyor; yani lehine olan bir olguyu söylememiş.
  - D4: Taban model aynı protokolle yeniden değerlendirildiğinde 66,79 vermiş. Bildiri hâlâ "historical", "not fully matched reevaluations" diyor; bu uyarı artık gereksiz.
  - D8: Bildiri "Only confidence-eligible person detections contributed this score" diyor. Oysa 344 uygun izin 25'i taşıt, bunlar da skorlanmış (düşük sıralanmış, medyan skor 0,068). Cümle, seçimin kaçınılmaz olarak insan-sınıflı olduğunu "sadece insan skoru" diyerek yanlış kuruyor.
  - D8: Maske dolgu değeri (114), duyarlılık formülü, D ve O tanımları bildirinin ilk sürümünde vardı, revizede "doğrulanmadı" denerek kaldırılmış. Doğrulanabilir ayrıntıyı çıkarmak tekrarlanabilirliği azaltır.
  - D8: Seçim hunisi (900 → 499 → 344 → 160 → 100) bildiride yok.
  - D11: NMS tekrar testlerinin çıktı klasörleri boş (yalnızca konsola yazılmış); XAI tekrar değerleri ilk testle aynı (0,691685); rastgelenin uyarılı ilk değeri (≈0,6932) için kayıt bulunamadı. Bildiri bu değeri yine de metne koyuyor.
- **Yer:** METHODOLOGY (tamamı), "Training and Evaluation Protocol", DISCUSSION.
- **Neden önemli:** NMS zaman aşımının rastgele modelde ~2,4 yp (0,6932 → 0,7168) oynattığı iddiası, XAI-rastgele farkının (2,51 yp) büyüklüğünde. Bu, değerlendirme hattının hassasiyetini gösteren önemli bir bilgi ama doğrulanamıyor. Kod ve veri bağlantısı da yok.
- **Çözüm:**
  - Doğrulanmış parametreleri (dolgu değeri, formüller, huni sayıları, bölme indeksleri) geri ekleyin.
  - Taban yeniden değerlendirme sonucunu (66,79) "eşleşmiş protokol" olarak yazın.
  - Kod, seçim CSV'leri ve yapılandırma dosyalarını (args.yaml) paylaşın.
- **Önem:** Önemli. **Zamanlama:** Gönderim öncesi (metin).

**8. Tanılama (TV analizi) döngüsel ve "XAI doğrulaması" olarak yetersiz; Şekil 1 çıkarımsal değer taşımıyor.**
- **Sorun:** Yüksek ve düşük sürüklenme grupları aynı skorla oluşturulmuş, ortalama eşleşme IoU'ları farklı (0,609 ve 0,695) ve 10 çift var. Bildiri bunu kabul ediyor (EK D12 değerleri doğruluyor). İnsan kutuları görüntü alanının yaklaşık %0,04'ü (çok küçük nesneler); 8×8 ızgara bu ölçekte neredeyse tek bir hücreye çöküyor olabilir. Algılayıcı skorunun maskeleme duyarlılığı, 1920 piksel girdiyle 1280 piksel arasında yeniden ölçeklenen çok küçük nesnelerde güvenilir olmayabilir.
- **Yer:** METHODOLOGY › TV analizi ve Şekil 1.
- **Neden önemli:** Yöntemin temel varsayımı (sürüklenme yüksek kareler daha bilgilendiricidir) hiçbir bağımsız ölçümle sınanmadı: ne tespit hatasıyla korelasyon ne de rastgele sıralamayla karşılaştırma var. Homografi ve sıralama bileşenleri ayrı ayrı ablasyona tabi tutulmamış.
- **Çözüm:** Seçilen kareler ile seçilmeyenler arasında algılayıcı hatası (FN/FP) karşılaştırması, "sürüklenmeye göre rastgele sıralama" ve "homografisiz" ablasyonlar ekleyin.
- **Önem:** Önemli. **Zamanlama:** Sonrası (bildiri bunu sınırlılık olarak zaten yazıyor), metin tarafı önce.

### Minör sorunlar

- Özet ve Abstract'ta "XAI model" adlandırması yanıltıcı; modelin kendisi XAI değil, kare seçimi XAI-türevi bir skorla yapılmış.
- Tablo 2 ve 3'te hücre başına birim ve değerlerin hangi koşuda (yeniden değerlendirme mi, tarihsel mi) alındığı açık değil; Taban sütunu için "historical" notu gerekli veya (D4'e göre) artık gereksiz.
- Tablo 4 yalnızca "NMS timeout warning: None" ve parametre tekrarından ibaret; bilgi değeri düşük, sonuç tablosuyla birleştirilebilir.
- Başlıktaki "XAI" ifadesi ile Giriş'teki "does not claim universal accuracy" hedge'i uyumsuz; başlık hâlâ yöntemi öne çıkarıyor.
- Tam metinde "DISCUSSION" başlığının altında paragraf yok; hemen "SONUÇ / CONCLUSION" geliyor (EK C). Tartışma ve sonuç ayrılmalı.
- Şekil 1 panel etiketleri Türkçe karaktersiz ("YUKSEK | ONCEKI") ve iki dilli metinle uyumsuz.
- "Random" kolun seçimi için 861 uygun aday ve 100 örnekleme (EK D2'de koordinatörce birebir yeniden üretildi) iyi; ancak bildiri bu doğrulanabilirliği bir "tekrarlanabilir" iddiasına dönüştürmüyor.
- Adebayo ve ark. (2018) kaynağında üçüncü yazar "Muelly, M." olmalı (EK C).
- "İnsan" ve "person" ile "taşıt" ve "vehicle" terimleri karışık kullanılıyor; tek terim seçilmeli.
- Etiketleme süresi hiç ölçülmemiş; bu doğru şekilde not edilmiş ancak "faster labeling" ifadesine yaklaşan cümleler Giriş'te kaldırılabilir.

### Önceki eleştirilerin durumu

1. **Rastgele karşılaştırma yok:** Kısmen giderildi. Rastgele kol eklenmiş, ancak aday havuzu, sınıf bileşimi, sahne kapsamı farklı ve rastgele kolda sızıntı var (madde 2–3).
2. **Farklı optimizer:** Kısmen giderildi. Bildiri belirsizliği kabul ediyor; EK D7 üçünün aynı olduğunu doğruluyor ama bildiri bunu kullanmıyor, warmup_bias_lr farkını da vermiyor (madde 5).
3. **Tek tohum:** Giderilmedi. Sınırlılık olarak açıkça yazılmış ama çoklu tohum yok (madde 4).
4. **Taşıt düşüşü:** Kısmen giderildi. Raporlanıyor, ancak sahne/sınıf kapsamı karışıklığı tam ayrıştırılmadı (madde 3).
5. **XAI karelerinde taşıt yok:** Kısmen giderildi. Sayılar verilmiş; "görünür ama etiketsiz taşıt" kaygısı EK D9 ile büyük olasılıkla boş, asıl sorun sahne kapsamı.
6. **TV tanılaması döngüsel:** Kısmen giderildi. Döngüsellik kabul edilmiş, yeni bağımsız doğrulama yok (madde 8).
7. **Literatür/teknik açıklama eksik:** Kısmen giderildi. Kaynak sayısı artmış, ancak detection-AL yazını hâlâ eksik; teknik ayrıntılar da revizede azaltılmış (madde 1 ve 7).
8. **Veri sızıntısı:** Giderilmedi. XAI havuzu için olasılık belirtilmiş; rastgele kolda doğrulanmış sızıntı bildirilmemiş (madde 2).
9. **Abartılı iddialar:** Giderildi (büyük ölçüde). "Pilot", "nedensellik yok" dili tutarlı; yalnızca başlıktaki "XAI Frame Selection" ifadesi kalıyor.
10. **Tek video:** Giderilmedi. Sınırlılık olarak yazılmış, çözülmemiş.

### Verdict

**Majör revizyon (Major revision)**

Bildiri dil olarak dikkatli ve aritmetiği tutarlı; üç koşulun sayıları EK D4'te bağımsız olarak birebir üretildi. Ancak kayıtlarda doğrulanmış bir sızıntı (rastgele kolun test ve doğrulama karelerine 3–6 kare uzaklıktaki örnekleri) bildiride hiç yok ve sızıntı tartışması yanlış kola yöneltilmiş. Ek olarak "etkin batch" yanlış verilmiş, kollar sahne ve sınıf kapsamı bakımından denk değil ve belirsizlik tahmini yok. Bu eksikler metin düzeyinde (sızıntı duyarlılık analizi, düzeltilmiş eğitim ayrıntıları, doğrulanmış gerçeklerin eklenmesi, atıf genişletme) gönderim öncesi giderilirse bildiri, "sonuçlar nedensel değil, tanımlayıcıdır" çerçevesinde kongre düzeyinde kabul edilebilir. Çoklu tohum ve sızıntısız yeniden örnekleme ise sonraki çalışma için zorunlu kalır.
