# MEETCON-EGE 5 (2026) Bildirisi — Drone Videolarında Kamera Hareketi Telafili Zamansal XAI ile Kare Seçimi

> **Arşiv deposu (private)**, 2026-11-28. Kaynak: `Desktop\bildiri` (birebir kopyası `Desktop\leptop\bildiri`). Dosyalar salt-okunur kopyalandı.
> Başlık (son hâl): *"Camera-Motion-Compensated Temporal XAI Frame Selection for Person and Vehicle Detection in Drone Videos: A Single-Video Pilot Study"*.
> Kongre: MEETCON-EGE 5, 10–12 Kasım 2026, İzmir.

## Durum
- **Bildiri metni tamamlandı.** Son sürüm `bildiri/yenigüncel/xai.docx`, 12 Kasım 2026 tarihli. Benzerlik raporu `xai_intihal.pdf` (yaklaşık %3 benzerlik gösteriyor). TR/EN sunum dosyası: `Sunum_TR_EN.pptx`.
- **Gönderim ve kabul DOĞRULANMADI.** Hiçbir dosyada açıkça "gönderildi" ya da "kabul edildi" yazmıyor. Klasör tarihleri gönderildiğini düşündürüyor ama bu yalnızca bir çıkarım.
- Bilimsel sonuç **negatif / pilot düzeyinde**: XAI ile kare seçimi rastgele seçimi geçemedi.
- Hakem raporlarının hepsi **simüle edilmiş LLM hakem değerlendirmeleri**. Dosyalar da bunu açıkça belirtiyor. Gerçek bir kongre hakem kararı değiller.

## Amaç ve yöntem
Tek bir drone videosu üzerinde çalışıldı (5 dk 48 sn). Kullanılanlar:
- YOLO11n
- ORB+RANSAC ile kamera hareketi telafisi
- 8×8 occlusion-sensitivity (zamansal XAI) haritaları

Karşılaştırma: XAI ile seçilen 100 kare ve rastgele seçilen 100 kare (seed 42). İkisi de sabit, 100 görüntülük bir test setinde değerlendirildi.
İlk sürümlerde çalışma "aktif öğrenme" olarak çerçevelenmişti; sonra "tek videolu pilot çalışma"ya daraltıldı.

Yöntemin ayrıntıları `bildiri1/BILDIRI_DUZELTILMIS/DEGISIKLIK_RAPORU.md` §1'de:
- Occlusion XAI: maske 114, 8×8 ızgara, hedef IoU ≥ 0.20.
- Kamera hareketi telafisi: ORB 1500 öznitelik, oran testi 0.75, RANSAC 3 px (≥ 12 inlier, oran ≥ 0.55), H1280 = S·H640·S⁻¹.
- Güven kapısı: ≥ 0.80.
- Seçim: aralık kısıtlı dinamik programlama.
- Kare akışı: 900 → 499 → 344 → 160 → 100.

## Sonuçlar (düzeltilmiş sürüm; imgsz 1280, seed 42, tek koşu, mAP50-95)
| Kol | mAP50-95 |
|---|---|
| Başlangıç 100 | 66.79 |
| XAI 200 | 69.17 |
| Rastgele 200 | 71.68 |

- Rastgele − XAI farkı için bootstrap %95 GA: [0.90; 4.42]. Yani **rastgele seçim XAI'den daha iyi çıktı.**
- Sızıntılı 17 test karesi çıkarılınca fark 2.51 puandan 1.99 puana iniyor.
- Kaynağı bulunamayan ≈0.6932 değeri metinden çıkarıldı.

## Sürüm geçmişi (eskiden yeniye)
1. `Drone_XAI_MEETCON_2026_Ozet_Bildiri.docx` / `_Tam_Metin.docx`, 5 Kasım 12:29. Özet 826 kelime, tam metin 3112 kelime.
2. `MEETCON_EGE_BILDIRILER_2026/MEETCON_EGE_5_{OZET_BILDIRI,TAM_METIN}_2026.docx`. 11 kaynak, ortak yazar eklendi, TR ve EN özet var.
3. `bildiri1/MEETCON_EGE_5_*_REVIZE.docx`, 5 Kasım 16:15. 13 kaynak. "Pilot" ifadesi başlığa eklendi.
4. `bildiri1/BILDIRI_DUZELTILMIS/*_DUZELTILMIS.docx`, 5 Kasım 19:00. 15 kaynak. Bootstrap ve yeniden değerlendirme figürleri eklendi. Değişiklikler `DEGISIKLIK_RAPORU.md` dosyasında.
5. **`yenigüncel/xai.docx`**, 12 Kasım. Kısaltılmış gönderim formatı. 2372 kelime, 13 kaynak.
- Sunumlar: `yenigüncel/Sunum_TR_EN.pptx` (15 slayt), `onceki_sunum/Drone_XAI_MEETCON_2026_Sunum.pptx` (9 Kasım, 10 slayt).

## Hakem ve ajan denetimleri (simüle)
- **Tur 1** (`papers/Drone_XAI_MEETCON_2026_Tam_Metin/`): 3 hakemin üçü de **Reddet** dedi.
- **Tur 2** (`MEETCON_EGE_BILDIRILER_2026/BILIMSEL_DENETIM/01–09`): 5 hakemin hepsi **Majör revizyon** istedi. Atıf kontrolü ve öncelik listesi de bu klasörde.
- **Tur 3** (`bildiri1/REVIZE_DENETIM_RAPORLARI/01–11`): 5 hakemin hepsi yine **Majör revizyon** istedi. Ana bulgular:
  - Rastgele kolda sızıntı: testte 3, doğrulamada 2 neredeyse aynı kare.
  - İki kol karşılaştırılabilir değil: XAI kolunda 529 insan / 0 taşıt, rastgele kolda 374 insan / 38 taşıt.
  - Etkin batch iddiası yanlış.
  - Deney tek seed ile yapıldı.
  
  Kanıtlar `_kanit/` klasöründe: bootstrap, reeval, citecheck JSON dosyaları, leak_pairs.jpg ve XAI mozaikleri.
- `bildiri1/ONCELIKLI_DENEY_HAKEM_ONERISI.txt`: 5 kollu adil bir karşılaştırma deneyi önerisi. **Bu deney koşturulmadı.**

## Bilinen hatalar ve sınırlılıklar (gizlenmemiştir)
- Deney tek video ve tek seed ile yapıldı. Rastgele kolda sızıntı var ve iki kolun sınıf dağılımları dengesiz.
- testt3 sınıf sırası (0=insan) teknofest_birlesik sırasının (0=taşıt) tersi. Ayrıntı için `yolo-model-karsilastirmalari` README'sine bakın.
- Deneylerin val/test setleri, bu makinede bulunmayan `C:\Users\Talha Eser\Downloads\Drone_XAI_Bildiri_Projesi_duzeltilmis` klasörüne işaret ediyor (eski bilgisayar).
- Deney çıktıları (100+100 seçimleri, modeller) `etiketleyici-xai-aktif-ogrenme` ve `xai-aktif-ogrenme-deneyleri` depolarında belgelendi.

## Dosya yapısı
```
bildiri/
  Drone_XAI_MEETCON_2026_{Ozet_Bildiri,Tam_Metin}.docx   (sürüm 1)
  MEETCON_EGE_BILDIRILER_2026/   (sürüm 2 + BILIMSEL_DENETIM)
  bildiri1/   (sürüm 3–4, REVIZE_DENETIM_RAPORLARI, BILDIRI_DUZELTILMIS/_analiz betik ve logları)
  papers/Drone_XAI_MEETCON_2026_Tam_Metin/   (tur 1 hakem çıktıları)
  yenigüncel/   (son sürüm xai.docx, xai_intihal.pdf, Sunum_TR_EN.pptx)
  onceki_sunum/
  _haric_tutulanlar.csv
```

## Arşive alınmayanlar
- `_analiz/cikti/data/test_full` (100 görüntü) ve `test_subset` (83 görüntü), etiketleriyle birlikte. Toplam ~611 MB. Veri seti olduğu için alınmadı.
- `MEETCON_EGE_BILDIRILER_2026.zip`: sürüm 2'nin daha önceki bir kopyası.
- `papers/Yeni Microsoft PowerPoint Sunusu (2).pptx`: **kullanıcıya ait değil.** Başka bir yazarın EUCONGRESS sunumu.

## Yeniden üretme
`bildiri1/BILDIRI_DUZELTILMIS/_analiz/` klasöründeki betikler, test görüntüleri `cikti/data/` altına yerleştirildikten sonra bootstrap ve yeniden değerlendirme figürlerini üretir.
