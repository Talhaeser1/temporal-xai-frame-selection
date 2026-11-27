# 08 — Ortak Hakem Raporu ve Genel Bilimsel Değerlendirme

**Bildiri:** *Camera-Motion-Compensated Temporal XAI Frame Selection for Person and Vehicle Detection in Drone Videos: A Single-Video Pilot Study* (revize tam metin + özet)
**Kongre:** MEETCON-EGE 5. Uluslararası Modern Bilimsel Araştırmalar Kongresi, 10–12 Kasım 2026, İzmir
**Tarih:** 05.11.2026

> ⚠️ **Bu rapor ve içindeki bütün kararlar SİMÜLASYONDUR.** Gerçek MEETCON-EGE hakem kararı değildir ve onun yerine geçmez.

**Beş hakem gerçekten çalıştırıldı.** Beş ayrı `claude -p --model sonnet` süreci paralel başlatıldı (başlangıçlar t+21 s ile t+75 s arasında). Beşi de başarıyla tamamlandı (rc = 0; rapor boyutları 13–20 KB; hepsinde Verdict bölümü var). Hakemler birbirinin çıktısını görmedi. İzin kontrolleri atlanmadı: yalnızca arXiv arama betiğine Bash izni verildi, `--dangerously-skip-permissions` kullanılmadı. Hiçbir hakem raporu koordinatör tarafından değiştirilmedi. Koordinatör notları 03–07 dosyalarının başında ayrıca verildi. Meta-değerlendirme, Skill kuralı gereği ana bağlamda yazıldı (`_paper_review_ham/meta_review.md`, `concerns_table.csv`, `results.json`).

**Bu turun farkı:** Koordinatör, yazarın diskindeki deney kayıtlarını buldu ve salt okunur biçimde inceledi. Bütün sonuçları yalnızca çıkarım yaparak yeniden üretti (02). Hakemler bu doğrulanmış olguları, bildiride yer almadıkları açıkça belirtilerek aldı.

---

## 0. Hakem kararları

| Hakem | Rol | Mercek / tutum (SSoT tohumundan) | Karar (simülasyon) | Tek cümlelik gerekçe |
|---|---|---|---|---|
| **alfa** (Hakem 1) | Bilgisayarlı görü ve XAI | İddia–kanıt uyumu / şüpheci ama adil | **Majör revizyon** | Başlık ve "en somut bulgu" kanıtsız bir XAI katkısı ima ediyor. Yöntem tekrar üretilemiyor ve kayıtla çelişiyor. Sızıntı yanlış kolda aranıyor. |
| **bravo** (Hakem 2) | Deneysel yöntem ve istatistik | Literatür / şüpheci ama adil | **Majör revizyon** | Rastgele kolda bildirilmemiş sızıntı var. Kollar denk değil. Etkin batch yanlış. Belirsizlik yok. |
| **charlie** (Hakem 3) | Literatür ve özgünlük | Literatür / hasımsal | **Majör revizyon** | Özgünlük konumlandırılmamış, temel çizgi yok. Doğrulanmış olgular eksik veya yanlış raporlanmış. |
| **delta** (Hakem 4) | Kongre bildirisi | Dış geçerlilik / şüpheci ama adil | **Majör revizyon** | Çekirdek kabul edilebilir. Ancak sızıntı açıklanmalı, yöntem ayrıntısı geri konmalı, DISCUSSION/SONUÇ hiyerarşisi düzeltilmeli. |
| **echo** (Hakem 5) | Eleştirel hakem | Zayıf temel çizgiler / azami hasımsal | **Majör revizyon** | Rastgele kol geçerli bir temel çizgi değil. Hiçbir deney XAI sıralamasını alternatiflerden ayırmıyor. |

**Kurul kararı (simülasyon): MAJÖR REVİZYON — oy birliği (5/5).** Ret veya minör revizyon önerisi yok. Beş hakemin beşi de düzeltmelerin büyük bölümünün eldeki kayıtlarla, **yeni eğitim yapmadan** 12.11.2026 öncesinde yapılabileceğini belirtti.

---

## 1. Güçlü yönler

1. **Sayısal bütünlük kanıtlandı.** Bildirideki bütün P, R, mAP50, mAP50-95 ve sınıf bazlı değerler, mevcut ağırlık dosyalarından bağımsız olarak birebir yeniden üretildi. Rastgele seçim (seed 42) 100/100 yeniden üretildi. Uydurma, kopyalama veya seçici raporlama bulgusu yok. *(Koordinatör; 5/5 hakem bunu güçlü yön olarak andı.)*
2. **Negatif sonucun dürüst raporlanması.** Önerilen XAI seçimi rastgele kolu geçemedi. Bildiri bunu özetin son cümlelerinde açıkça söylüyor ve nedensellik iddia etmiyor. *(5/5)*
3. **İddia düzeyi önceki tura göre belirgin biçimde düzeldi.** "Aktif öğrenme" kaldırıldı, "pilot study" eklendi, "solely" kaldırıldı. Başlık, anahtar kelimeler ve alt başlıklar düzeltildi. *(5/5)*
4. **Kaynakça temiz.** 13 kaynağın 13'ü gerçek, metin içi atıfların tamamı kaynakçada karşılık buluyor, atıflar iddiayı aşırı yüklemiyor. Tek hata bir yazarın baş harfi. *(01)*
5. **Tasarımın bildirilmeyen güçlü yanları da var.** Kayıtlara göre bölme zaman bloklu. XAI kolu test bölgesinden en az 18 s uzak. Üç modelin optimizer'ı aynı. Taban model aynı protokolde de aynı skoru veriyor. Bunlar bildiriye yazılırsa çalışma güçlenir. *(02)*

---

## 2. En önemli sorunlar

| # | Sorun | Hakemler | Tür | Önem | Ne zaman |
|---|---|---|---|---|---|
| 1 | **Rastgele kolda açıklanmayan test (3) ve doğrulama (2) yakın kopyaları.** 0,1–0,2 s uzaklıkta, aynı sahne ve aynı taşıtlar. Bildiri sızıntıyı yalnızca "mümkün" diyor ve XAI havuzu için tartışıyor. | 5/5 | **Kesin olgu** (kayıt + görsel) | **Kritik** | Gönderim öncesi (açıklama + duyarlılık analizi) |
| 2 | **Kollar denk değil:** havuz, sınıf (529/0 ve 374/38), sahne (XAI'de yalnızca park ve spor alanı; test taşıt yoğun yol), etiket kaynağı (rastgele = test etiketleriyle aynı set). "En somut bulgu" (taşıt düşüşü) seçim kuralının değil, sahne ve sınıf bileşiminin sonucu olabilir. | 5/5 | Tasarım karıştırıcısı | **Kritik** | Gönderim öncesi (dil + açıklama); kontrol kolu sonrası |
| 3 | **"Only … person detections contributed this score" yanlış.** 25 taşıt izi skorlanmış, düşük sıralanmış. Özetteki "For matched person detections" de aynı hatayı taşıyor. | 4/5 (bravo çelişkili) | **Kesin olgusal hata** | Önemli | Gönderim öncesi |
| 4 | **Doğrulanabilir olgular "doğrulanmadı" diye bırakılmış:** zaman bloklu bölme, eşit optimizer, taban 66,79, best epoch, sürüm. | 5/5 | Eksik raporlama | Önemli | Gönderim öncesi |
| 5 | **"effective nominal batch=2 with nbs=64" yanlış** (etkin batch 64). Rastgele modelin best epoch'u 49; yakınsama belirsiz. | 5/5 | **Kesin teknik hata** | Önemli | Gönderim öncesi |
| 6 | **Yöntem ayrıntılarının geri çekilmesi** (q, maske 114, D/O, yüzdelik sıralama, 900→499→344→160→100). Tekrar üretilebilirlik v0'a göre geriledi. | 5/5 | Eksik raporlama | Önemli | Gönderim öncesi |
| 7 | **Belirsizlik yok;** tek seed. Görüntü düzeyinde bootstrap ucuz. | 5/5 | İstatistik | Önemli | Bootstrap öncesi; çoklu seed sonrası |
| 8 | **XAI sinyalinin bilgilendiriciliği gösterilmemiş:** TV döngüsel, D–hata ilişkisi yok, ablasyon yok. Küçük nesnede (≈%0,04 alan) 8×8 ızgaranın anlamı tartışılmamış. | 5/5 | Yöntem geçerliliği | Önemli | Sonrası (sınırlılıkta yazılı) |
| 9 | **Aynı havuzdan eşleşmiş temel çizgi yok** (rastgele, uniform stride, belirsizlik, core-set). | 4–5/5 | Tasarım | Önemli | Sonrası |
| 10 | **Yapı:** DISCUSSION ana başlığı boş; SONUÇ zorunlu bölümü alt başlık düzeyinde. Şekil 1 etiketleri karaktersiz Türkçe. "Muelly, J." | 5/5 (delta majör) | **Kesin biçim hatası** | Küçük–Önemli | Gönderim öncesi |

---

## 3. Görüş ayrılıkları

| Konu | Görüşler | Kurulun değerlendirmesi |
|---|---|---|
| Başlıktaki "XAI Frame Selection" | echo ve charlie: kaldırılmalı veya "drift ranking" yapılmalı. alfa: yeniden çerçevelenmeli. delta: "tek sahne" vurgusu yeter. bravo: uyumlu hâle getirilmeli. | Başlık bir **yöntemi** adlandırıyor ve bildirinin konusu gerçekten bu yöntem. Kaldırmak zorunlu değil. "…: A Descriptive Single-Video Pilot" gibi bir ifade veya özette açık bir negatif sonuç cümlesi yeterli. **Gönderim öncesi, düşük maliyetli.** |
| Sızıntı için yeniden eğitim | alfa, delta, echo: mümkünse yeniden eğitin. bravo, charlie: en az duyarlılık analizini ekleyin. | Rastgele kolun 5 karesini değiştirip yeniden eğitmek tek bir eğitim (≈30 dk) demektir ve sonucu temizler. Ancak zorunlu değil. **Asgari koşul:** açık beyan + duyarlılık analizi (02 §4.2). |
| Bootstrap zorunlu mu? | Hepsi ekleyin diyor. echo: sızıntı çıkarıldıktan sonra bile ayırt edilemez. | Kongre bildirisi için zorunlu değil. Ancak ucuz ve okuyucuya en çok bilgi veren ek bu. Eklenirse "test örneklemesi belirsizliği; seed belirsizliği dahil değil; ardışık kareler nedeniyle iyimser" çekincesiyle verilmeli. |
| Literatür genişletme miktarı | bravo: 6–8 kaynak. charlie: kısa bir ilgili çalışma bölümü. diğerleri: minör. | Kongre bildirisi için 2–3 doğrulanmış kaynak (01 §4) yeterli. |
| Taşıt düşüşünün yorumu | 5/5: seçim kuralının değil, sahne ve sınıf bileşiminin sonucu. | Kurul aynı görüşte. Kayıtlar (taşıtsız park sahneleri, 25 düşük skorlu taşıt izi) bunu destekliyor. Sonuç cümlesi bu açıklamayla yeniden yazılmalı. |

---

## 4. Genel bilimsel değerlendirme — görev §7'deki 10 soru

**1. Revize bildiri önceki sürüme göre bilimsel açıdan gelişmiş mi?**
**Sunum ve iddia düzeyinde evet; bilimsel içerikte hayır.** v1'den v2'ye hiçbir deney sonucu değişmedi (09 §0). Değişiklikler başlık, çekince, alt başlık, kaynak ve biçim düzeltmeleri. Önceki turun kesin hatalarından 11'inin 9'u giderildi. Önerilen ve yalnızca çıkarım gerektiren analizlerin (tabanın aynı protokolle değerlendirilmesi, bootstrap, zaman uzaklığı) hiçbiri yapılmadı. Belirsizlikler kayıtlarla çözülmek yerine "doğrulanmadı" olarak işaretlendi. Yöntem ayrıntıları da v0'a göre azaldı. **v0'a göre** ise rastgele kol ve NMS düzeltmesiyle gerçek bir bilimsel ilerleme var.

**2. Önceki kritik hatalardan hangileri gerçekten giderilmiş?**
Kullanıcının listelediği 10 eleştiriden **1'i giderildi** (#9 abartılı iddialar). **6'sı kısmen giderildi** (#1 rastgele karşılaştırma, #2 optimizer, #4 taşıt düşüşü, #5 XAI karelerinde taşıt, #6 döngüsel doğrulama, #7 literatür ve teknik açıklama). **3'ü giderilmedi** (#3 tek seed, #8 sızıntı, #10 tek video). Ayrıntı: 09 §1. Önceki turun biçim hataları (K1–K11) büyük ölçüde giderildi.

**3. Hangi bilimsel sorunlar devam ediyor?**
- Kolların denk olmaması (havuz, sınıf, sahne, etiket kaynağı).
- Rastgele kolda açıklanmayan test ve doğrulama yakın kopyaları.
- Tek seed ve tek video.
- XAI sinyalinin bilgilendiriciliğine dair bağımsız kanıt olmaması.
- Aynı havuzdan temel çizgi olmaması.
- Tekrar üretilebilirlik için gereken yöntem ayrıntılarının eksik olması.

**4. Yeni sonuçlar XAI yönteminin faydasını destekliyor mu?**
**Hayır.** XAI eklemesi tabanı aştı (+2,38 yp genel, +8,0 yp insan). Ancak ek 100 görüntünün kendisi de artış getirir ve rastgele ekleme daha fazla artış getirdi (+4,89 yp). XAI eklemesi taşıt performansını tabanın altına düşürdü (bootstrap GA [−5,2; −1,5] yp). Mevcut tasarım XAI sıralamasını "herhangi bir 100 insan karesi ekleme" seçeneğinden ayıramıyor. Sonuçlar yöntemin **zararlı olduğunu da kanıtlamıyor**, çünkü karşılaştırma eşit değil.

**5. Rastgele seçimle karşılaştırma adil mi?**
**Hayır.** Eğitim ayarları, başlangıç kümesi, doğrulama, test ve değerlendirme protokolü eşit. Ancak rastgele kolun dört yapısal avantajı var: (i) videonun tamamından, test sahnesine benzeyen yol karelerine erişim; (ii) taşıt etiketleri; (iii) test etiketleriyle aynı etiket kaynağı; (iv) 3 test ve 2 doğrulama yakın kopyası. Sızıntı çıkarıldığında fark 2,51'den 1,99 yp'ye iniyor. Kalan farkın ne kadarının (i)–(iii)'ten, ne kadarının seçim kuralından geldiği bu tasarımla bilinemez.

**6. İnsan ve taşıt sınıfları için sonuçlar güvenilir mi?**
- **Sayısal olarak güvenilir:** Değerler gerçek çıktılarla birebir eşleşiyor.
- **Yorum olarak sınırlı:** İnsan sınıfı 35 görüntüde 103 kutu. İnsan farkı (0,30 yp) test örneklemesi belirsizliğinin içinde (GA [−2,3; 3,5]) ve temizlenmiş alt kümede yönü tersine dönüyor. Taşıt sınıfındaki fark (rastgele − XAI 4,7 yp; GA [2,6; 7,0]) test örneklemesine göre sağlam, ancak sahne ve sınıf bileşimiyle tam karışık ve tek seed'e dayanıyor.
- **Dolayısıyla:** "Taşıt etiketi içermeyen insan odaklı ekleme taşıt skorunu düşürdü" ifadesi **betimsel olarak güvenilir**. "XAI seçimi taşıtta kötüdür" ifadesi **güvenilir değil**.

**7. Literatür ve özgünlük açıklamaları yeterli mi?**
**Kongre bildirisi için sınırda.** Bengar et al. (2019) ve Grad-CAM eklenmesi en önemli boşluğu doldurdu ve doğru bağlamda kullanıldı. Nesne tespiti için aktif öğrenme (belirsizlik, konum farkındalığı, çeşitlilik) ve 2023 sonrası literatür hâlâ yok. Özgünlük "yöntemsel bir ayrım, kanıtlanmış üstünlük değil" diye dürüstçe tanımlanıyor. Bu dürüst bir tanım, ancak katkıyı zayıf bırakıyor. 2–3 doğrulanmış kaynak (01 §4) ve bir cümlelik konumlandırma yeterli olur.

**8. MEETCON-EGE kongresi için bilimsel yeterlilik düzeyi nedir?**
Çalışma bir **betimsel, tek videolu pilot çalışma** olarak kongre bildirisi düzeyine uygun bir çekirdek taşıyor: gerçek deney, doğrulanabilir sayılar, dürüst sınırlılıklar, temiz kaynakça ve resmî biçim kurallarına büyük ölçüde uyum (8 sayfa, TNR 12, 1,0, zorunlu bölümler mevcut). Ancak mevcut hâliyle ana karşılaştırmayı etkileyen bir sızıntıyı açıklamıyor ve üç olgusal veya teknik hata içeriyor. **§5'teki zorunlu düzeltmeler yapılırsa kurulun beklentisi "Minör revizyon / Kabul" düzeyidir.** Resmî kongre süreci yalnızca "kabul veya red" kararı veriyor; bu simülasyon gerçek bir karar öngörüsü değildir.

**9. Gönderimden önce mutlaka düzeltilmesi gereken hatalar var mı?**
**Evet, altı tane** (ayrıntılı metin önerileri 11'de):
1. Rastgele koldaki test ve doğrulama yakın kopyalarını açıkça yazın (+ duyarlılık sonucu).
2. "Only … person detections contributed" ve özetteki karşılığını düzeltin.
3. "effective nominal batch=2" ifadesini düzeltin (etkin batch 64).
4. Zaman bloklu bölmeyi, eşit optimizer'ı ve tabanın aynı protokoldeki sonucunu kayıtlardan yazın.
5. "Most concrete class-level finding" cümlesini sahne ve sınıf açıklamasıyla yeniden yazın.
6. DISCUSSION/SONUÇ başlık hiyerarşisini, Şekil 1 etiketlerini ve "Muelly, J." hatasını düzeltin.

**10. En az ek çalışma ile hangi düzeltmeler yapılabilir?**
- **Yalnızca metin (≈2–3 saat):** 9. sorudaki 1–6. maddeler; yöntem ayrıntılarının v0'dan geri konması (q, 114, D/O, huni); ilk eğitim ve doğrulama sınıf dağılımı; 1.142 görüntülük koleksiyonun aynı video olduğu ve etiket kaynağı; best epoch ve 50/50 epoch bilgisi; 2–3 doğrulanmış kaynak.
- **Yalnızca çıkarım (≈15 dk GPU):** Tabanın 10 s NMS protokolüyle yeniden değerlendirilmesi; temizlenmiş alt küme duyarlılık analizi; görüntü düzeyinde bootstrap. Koordinatörün betikleri `_kanit/` klasöründe; yazar bunları kendisi çalıştırıp sonuçları kendi kaydı olarak raporlamalıdır.
- **Tek bir yeniden eğitim (≈30 dk, isteğe bağlı):** Rastgele kolun test ve doğrulama bölgesine düşen 5 karesini, bölge dışındaki 5 uygun adayla değiştirip (seed 42 ile yeniden örnekleme) Rastgele-200'ü yeniden eğitmek. Sızıntı sorununu tamamen ortadan kaldırır.
- **Gönderim sonrası:** Aynı 900 karelik havuzdan rastgele ve uniform stride kolları; ≥ 3 seed; sınıf veya sahne eşleşmiş kontrol; D–hata korelasyonu; homografi ablasyonu; ikinci video.

---

## 5. Kurul kararı ve gerekçe

**Simülasyon kurul kararı: MAJÖR REVİZYON (5/5).**

Bildiri dürüst, iç tutarlı ve sayısal olarak doğrulanabilir bir pilot çalışmadır. Bu denetimde sayıların gerçek çıktılarla eşleştiği **kanıtlandı**. Bu, kongre bildirisi ölçeğinde ortalamanın üzerinde bir güvenilirlik göstergesidir.

Kararı majör revizyonda tutan iki sorun var:
1. Ana karşılaştırmayı etkileyen bir sızıntının (rastgele koldaki test ve doğrulama komşuları) **bildiride açıklanmaması**.
2. Kayıtlarla çelişen veya gereksiz belirsiz bırakılan **yöntem beyanları**.

Bu sorunların hiçbiri bilimsel suistimal göstermiyor; ikisi de kayıtların bildiriye eksik aktarılmasından kaynaklanıyor. İkisi de eldeki bilgiyle, yeni deney yapmadan, 12 Kasım 2026 17:00 tam metin son tarihinden önce giderilebilir. Bu durumda çalışma, iddiası "betimsel pilot" düzeyinde tutulduğu sürece kongre bildirisi olarak savunulabilir hâle gelir.

*Ayrıntılı kanıtlar: 01 (kaynakça), 02 (deney denetimi), 03–07 (hakem raporları), 09 (sürüm karşılaştırması), 10 (tutarlılık), 11 (düzeltme listesi). Skill ham çıktıları: `_paper_review_ham/`. Denetim kanıtları: `_kanit/`.*
