"""Onayli revizyonlari orijinal Word dosyalarinin KOPYALARINA uygular.
Orijinaller yalnizca okunur. Cikti: BILDIRI_DUZELTILMIS/*.docx"""
import copy
import re
import shutil
import sys
from pathlib import Path

import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(__file__).resolve().parents[2]
OUTD = BASE / "BILDIRI_DUZELTILMIS"
SRC_TM = BASE / "MEETCON_EGE_5_TAM_METIN_REVIZE.docx"
SRC_OB = BASE / "MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx"
DST_TM = OUTD / "MEETCON_EGE_5_TAM_METIN_DUZELTILMIS.docx"
DST_OB = OUTD / "MEETCON_EGE_5_OZET_BILDIRI_DUZELTILMIS.docx"

# ----------------------------------------------------------------- ortak metinler
ABS_EN = (
    "Selecting training frames for person and vehicle detection in drone videos may influence "
    "class-specific model performance. This descriptive pilot study reports YOLO11n results for "
    "explainable artificial intelligence (XAI)-assisted temporal selection and reproducible random "
    "selection implemented in Python. From one approximately 5-minute-48-second drone video, 100 images "
    "were allocated to initial training, 50 to validation, and 100 to testing in consecutive time blocks. "
    "After baseline training, 900 candidate frames were examined using ORB features and RANSAC-based "
    "homography for camera-motion compensation. For matched high-confidence detections in neighboring "
    "frames, occlusion-sensitivity maps were generated with an 8-by-8 grid; 100 frames were selected "
    "according to temporal map changes and manually annotated, all of them person-centered. In a separate "
    "experiment, 100 labeled images were randomly sampled with a fixed seed (42) from an existing annotated "
    "collection of the same video, excluding exact duplicates of the initial training, validation, and test "
    "images. Each addition was combined with the same initial 100 images to train a separate 200-image "
    "YOLO11n model. The XAI addition contained 529 person and zero vehicle annotations; the random addition "
    "contained 374 person and 38 vehicle annotations. All three models were evaluated under the same "
    "protocol on a 100-image, 450-object test set. For the XAI-augmented model, precision, recall, mAP50, "
    "and mAP50–95 were 94.04%, 90.57%, 95.06%, and 69.17%; the random model achieved 93.40%, 95.24%, "
    "96.55%, and 71.68%; the baseline mAP50–95 was 66.79%. Person-class mAP50–95 was 74.43% and 74.73%, "
    "and vehicle-class mAP50–95 was 63.91% and 68.63%, compared with 67.16% for the baseline. Because the "
    "candidate pools and class distributions differed, and five random additions were temporal neighbors "
    "of test or validation frames, the difference cannot be attributed to the selection strategy. The study "
    "used a single video and one training seed per condition."
)
ABS_TR = (
    "Drone videolarında insan ve taşıt tespitine yönelik eğitim karelerinin seçimi, modellerin sınıf "
    "bazındaki performansını etkileyebilir. Bu betimsel pilot çalışmada, açıklanabilir yapay zekâ (XAI) "
    "destekli zamansal seçim ile kod aracılığıyla yapılan tekrarlanabilir rastgele seçimin YOLO11n "
    "sonuçları incelenmiştir. Yaklaşık 5 dakika 48 saniyelik tek bir drone videosundan ardışık zaman "
    "bloklarına göre 100 görüntü başlangıç eğitimi, 50 görüntü doğrulama ve 100 görüntü test için "
    "ayrılmıştır. İlk modelin ardından 900 aday kare, ORB öznitelikleri ve RANSAC tabanlı homografiyle "
    "kamera hareketi telafi edilerek incelenmiştir. Ardışık karelerde eşleştirilen yüksek güvenli tespitler "
    "için 8×8 örtme duyarlılığı haritaları oluşturulmuş; haritalardaki zamansal değişime göre seçilen ve "
    "tamamı insan merkezli olan 100 kare elle etiketlenmiştir. Ayrı bir deneyde aynı videonun mevcut "
    "etiketli kare koleksiyonundan, ilk eğitim, doğrulama ve test kümelerindeki birebir görüntü kopyaları "
    "(SHA-256) dışlanarak 100 görüntü sabit tohumla (42) rastgele seçilmiştir. Her iki ek grup aynı "
    "başlangıç kümesine eklenerek iki ayrı 200 görüntülük YOLO11n modeli eğitilmiştir. XAI grubunda 529 "
    "insan ve sıfır taşıt; rastgele grupta 374 insan ve 38 taşıt etiketi bulunmaktadır. Üç model aynı "
    "protokolle 100 görüntü ve 450 nesneden oluşan test kümesinde değerlendirilmiştir. XAI destekli modelde "
    "Precision %94,04, Recall %90,57, mAP50 %95,06 ve mAP50–95 %69,17; rastgele modelde sırasıyla %93,40, "
    "%95,24, %96,55 ve %71,68 ölçülmüştür; başlangıç modelinin mAP50–95 değeri %66,79'dur. İnsan "
    "mAP50–95 sonuçları %74,43 ve %74,73; taşıt sonuçları %63,91 ve %68,63'tür (başlangıç modelinde "
    "%67,16). Aday havuzları ve sınıf dağılımları farklı olduğundan ve rastgele eklenen beş kare test veya "
    "doğrulama karelerinin zamansal komşusu olduğundan fark seçim yöntemine atfedilemez. Çalışma tek video "
    "ve koşul başına tek eğitim tohumu ile sınırlıdır."
)


def wc(t):
    return len(t.split())


for name, t in (("EN", ABS_EN), ("TR", ABS_TR)):
    n = wc(t)
    print(f"{name} abstract words: {n}")
    assert 200 <= n <= 300, name

# ----------------------------------------------------------------- yardimcilar


def set_text(p, text):
    runs = p.runs
    assert runs, "paragrafta run yok"
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def insert_after(p, text):
    new = copy.deepcopy(p._p)
    p._p.addnext(new)
    np_ = Paragraph(new, p._parent)
    set_text(np_, text)
    return np_


def body_items(d):
    out = []
    for ch in d.element.body.iterchildren():
        if ch.tag.endswith("}p"):
            out.append(Paragraph(ch, d))
        elif ch.tag.endswith("}tbl"):
            out.append(Table(ch, d))
        else:
            out.append(None)
    return out


def edit(items, idx, prefix, text):
    p = items[idx]
    assert p.text.startswith(prefix), (idx, p.text[:60])
    set_text(p, text)
    return p


# ================================================================= TAM METIN
shutil.copy2(SRC_TM, DST_TM)
d = docx.Document(DST_TM)
it = body_items(d)

edit(it, 8, "Selecting training frames", ABS_EN)
edit(it, 11, "Drone videolarında", ABS_TR)

edit(it, 16, "Active learning seeks", (
    "Active learning seeks to allocate labeling effort to selected examples instead of annotating every "
    "available sample (Settles, 2009). Selection strategies include uncertainty and diversity-based sampling; "
    "Sener and Savarese (2018) formulated a core-set perspective for convolutional networks. For object "
    "detection, Choi et al. (2021) estimated detector uncertainty through probabilistic modeling of the "
    "network outputs, and Kao et al. (2019) proposed localization-aware selection criteria based on the "
    "tightness and stability of predicted boxes. In drone-based single-stage detection, Yamani et al. (2024) "
    "examined class-diverse uncertainty aggregation and annotation cost. Their results concern their own "
    "benchmarks; they do not validate the particular temporal explanation signal evaluated here, and none of "
    "these uncertainty-based baselines was implemented in the present pilot. Bengar et al. (2019) used "
    "temporal coherence and tracked detections to estimate errors for active learning in videos; our pilot "
    "instead ranks temporal changes in detector occlusion-sensitivity maps and does not replicate their "
    "error-based baseline. This distinction is methodological, not a demonstrated advantage."))

edit(it, 17, "The study reports three", (
    "The study reports three completed YOLO11n conditions: a 100-image baseline, a 200-image set augmented "
    "by 100 temporally selected XAI frames, and a separate 200-image set augmented by 100 randomly selected "
    "labeled images. The random selection was genuinely performed by code using a fixed seed of 42; however, "
    "the random candidates came from an existing annotated collection of the same video rather than the "
    "900-frame pool used for XAI ranking. The question is descriptive: what was observed in the fixed test "
    "set after these additions? A controlled claim about the effect of the selection rule alone is not "
    "justified."))

edit(it, 21, "The central research-integrity", (
    "The central research-integrity concern is accurate reporting of both positive and negative results. "
    "The 100 XAI-selected images contained 529 person boxes and no vehicle boxes. The random addition "
    "contained 374 person and 38 vehicle boxes. These distributions were not made equivalent, and class-level "
    "results are therefore reported separately. The trained models were tested without editing the "
    "established test labels. Automated format checks confirm label structure, not that every annotation is "
    "visually flawless. Zero annotated vehicle boxes does not prove that these frames visually contain no "
    "vehicles. A complete manual visual audit of the 100 XAI-selected frames has not been carried out. As "
    "supporting but non-conclusive evidence, neither the baseline nor the random model produced a vehicle "
    "detection at confidence ≥ 0.5 on any of these 100 frames; such an automated check cannot exclude small, "
    "occluded or missed vehicles. Missed vehicle labels, if present, would add training-label noise and "
    "could affect the vehicle results; vehicle-annotation completeness therefore remains unverified."))

edit(it, 25, "The experiments used the compact", (
    "The experiments used the compact YOLO11n detector with two classes, person and vehicle, initialized "
    "from pretrained weights and trained using the Ultralytics implementation (Jocher & Qiu, 2024). For a "
    "candidate detection with confidence c₀, an 8 × 8 grid was laid over an object-centered region four "
    "times the box size (at least 220 pixels per side in the 1280-pixel input). Each cell was masked in turn "
    "with the constant value 114, the detector was rerun, and the cell received the relative response loss "
    "q = max[0, (c₀ − c_mask)/max(c₀, 0.01)], where c_mask is the highest same-class confidence among "
    "predictions overlapping the original box with IoU ≥ 0.20. Because the grid covers this expanded region "
    "rather than the whole image, each cell spans at least about 27 pixels even for small objects. This is a "
    "custom detector-specific perturbation procedure; it is not Grad-CAM and is not equivalent to the "
    "randomized masks in RISE or D-RISE."))

edit(it, 27, "For camera-motion compensation", (
    "For camera-motion compensation, ORB features (up to 1,500 keypoints, computed on 640 × 640 copies with "
    "detected objects masked out) were matched between nearby frames with a 0.75 ratio test (Rublee et al., "
    "2011), and a homography was estimated with RANSAC using a 3-pixel reprojection threshold (Fischler & "
    "Bolles, 1981). Estimates with fewer than 12 inliers, an inlier ratio below 0.55 or implausible "
    "transformed image extents were rejected, and accepted homographies were rescaled to the 1280-pixel "
    "input as H₁₂₈₀ = S·H₆₄₀·S⁻¹. The resulting transformation was used to approximately align comparisons "
    "across time. Homography cannot correct all parallax, moving foreground shapes, or incorrect object "
    "matches, and no with-versus-without-homography ablation was performed."))

edit(it, 30, "The study used one drone", (
    "The study used one drone recording of approximately 5 min 48 s at about 29.97 frames/s, comprising "
    "10,416 video frames (roughly 347.5 seconds). Existing image/label pairs provided the initial 100 training "
    "images, a fixed 50-image validation partition, and a fixed 100-image test partition. The partitions "
    "follow a same-video time-block design recorded in the data-preparation file: training and candidate-pool "
    "frames 0–8895, validation frames 8904–9411 and test frames 9420–10416, with a 0.3 s buffer between "
    "regions. The initial training frames span 65–8891. The XAI candidate pool comprised 900 images extracted "
    "separately from frames 0–8881, did not overlap the initial training frames, and was processed at up to "
    "1920 pixels in width before the 1280-pixel detector input. The same validation and test partitions were "
    "used when training and evaluating all models."))

edit(it, 31, "The held-out test comprises", (
    "The held-out test comprises 100 images and 450 labeled objects: 103 person boxes on 35 images and 347 "
    "vehicle boxes on 70 images. Some images contain both classes. The initial training set contained 312 "
    "person and 44 vehicle boxes, and the validation set 72 person and 189 vehicle boxes. Exact-byte SHA-256 "
    "comparisons and exact frame-number matching were used to exclude identical copies of training, "
    "validation and test images from the random addition, but temporal neighbors were not excluded. "
    "Post-hoc inspection of frame indices showed that three random additions (frames 9480, 9780 and 10020) "
    "lie 6, 6 and 3 frames (0.1–0.2 s) from test frames, and two (frames 8940 and 9240) lie one frame from "
    "validation frames. At this frame rate such neighbors are expected to be near-duplicate views, so the "
    "random arm contains confirmed temporal leakage toward the test and validation sets, not merely a "
    "possible one. By contrast, the XAI pool ends 539 frames (about 18 s) before the test region, and the "
    "latest XAI-selected frame (8432) is about 16 s before the validation region. Hashes cannot exclude "
    "near-duplicates in general, and one video also limits independence across images."))

edit(it, 32, "The random experiment was drawn", (
    "The random experiment was drawn from a 1,142-image annotated collection consisting of previously "
    "labeled frames of the same video, including frames from the validation and test time regions. After "
    "excluding image hashes and frame numbers belonging to the initial training, validation and test "
    "partitions, and excluding duplicate or invalid candidates, the preparation script reported 861 eligible "
    "distinct labeled candidates. It sampled 100 with a fixed Python random seed of 42 and preserved a CSV "
    "selection record. The random-arm labels and the test labels come from the same pre-existing annotation "
    "set, whereas the XAI frames were newly annotated for this study; any difference in annotation style "
    "may interact with the strict IoU thresholds of mAP50–95, but this effect was not measured. Choosing "
    "among pre-annotated images avoids new manual labeling for this comparison but does not estimate the "
    "annotation work needed for a true unlabeled-pool random baseline."))

# Tablo 1: "—" -> "0"
t1 = it[34]
assert isinstance(t1, Table) and t1.cell(1, 0).text == "Baseline"
for c in (3, 4):
    cell = t1.cell(1, c)
    assert cell.text == "—"
    set_text(cell.paragraphs[0], "0")

edit(it, 37, "The baseline YOLO11n detector", (
    "The baseline YOLO11n detector was applied to the 900-frame unlabeled pool. Candidate temporal matches "
    "were formed from nearby images where detections of either class had confidence of at least 0.80. ORB "
    "correspondences and a RANSAC homography compensated for camera movement, and same-class object pairs "
    "were accepted when the warped previous box and the current box had an IoU of at least 0.35. Of the 900 "
    "candidates, 499 frames contained a detection above the confidence threshold, and 344 stable tracks "
    "(319 person and 25 vehicle) received occlusion-sensitivity maps and scores. The confidence threshold "
    "was a gate for this pipeline, not a statistical calibration of correctness. Its effect on sampling was "
    "not independently measured."))

edit(it, 38, "For each accepted person match", (
    "For each stable track, occlusion-sensitivity maps were computed for the previous and current frames. "
    "Let Hₜ and Hₜ₊₁ denote those maps after approximate geometric alignment. The operational drift score D "
    "is the mean absolute difference between the warped previous map and the current map within the "
    "expanded object region, while O is the share of total sensitivity lying outside a region 1.5 times the "
    "current box. Both were converted to within-pool normalized ranks between 0 and 1, and the selection "
    "score was S = 0.70 × rank(D) + 0.30 × rank(O). A dynamic-programming procedure then chose the 100 "
    "frames with the largest summed S subject to a minimum separation of 0.75 s (more than 22 frames); 160 "
    "candidates could be accommodated under this spacing constraint. The weights, 8 × 8 grid and temporal "
    "spacing are design settings of this single pilot rather than experimentally optimized values. Both "
    "classes were eligible, but the 25 vehicle tracks ranked low (median S = 0.068 versus 0.536 for person "
    "tracks; vehicle maximum 0.401), and all 100 selected frames were person-centered. Because only "
    "high-confidence detections were eligible, the pipeline did not implement uncertainty sampling. The "
    "parameters above were taken from the executable selection script and its run records."))

edit(it, 39, "Exactly 100 XAI-ranked images", (
    "Exactly 100 XAI-ranked images were then manually labeled, yielding 529 person annotations and no "
    "vehicle annotations. Because person tracks dominated the ranking and confidence screening restricted "
    "the candidates, the resulting class concentration must be considered a property of this implementation "
    "and candidate pool. The total time needed to draw or correct those annotations was not measured; no "
    "assertion of faster labeling follows from this experiment. Whether the 100 selected frames contain "
    "visually present but unannotated vehicles has not been established by a completed manual audit; the "
    "zero count is an annotation-count observation, not a verified absence of visible vehicles."))

edit(it, 42, "Figure 1. Exploratory example", (
    "Figure 1. Exploratory example of person-centered high- and low-drift occlusion-sensitivity maps "
    "(single examples: TV = 0.296 and 0.135; 10-pair medians: 0.279 and 0.153, respectively). Panel labels: "
    "YUKSEK/DUSUK = high/low drift; ONCEKI/SIMDI/FARK = previous/current/difference. Map colors represent "
    "relative response change; the image is not evidence of a causal selection benefit."))

edit(it, 44, "The baseline and both 200-image", (
    "The baseline and both 200-image conditions used YOLO11n, an input size of 1280 pixels, batch size 2, a "
    "maximum of 50 epochs, early-stopping patience 20 and seed 42. Both 200-image models were set explicitly "
    "to AdamW with initial learning rate 0.001667 and momentum 0.9. The baseline run used optimizer=auto; "
    "for two classes and a short schedule, the Ultralytics automatic rule selects AdamW with "
    "lr0 = 0.002 × 5/(4 + number of classes) ≈ 0.001667 and momentum 0.9, and the baseline's logged learning "
    "rates are consistent with this setting. The baseline differed in the warm-up learning rate of the bias "
    "parameter group (0.0 under the automatic rule versus 0.1 in the 200-image runs). With a nominal batch "
    "size nbs = 64 and batch 2, gradients were accumulated over 32 batches (effective batch 64), so an epoch "
    "corresponds to roughly 1.6 optimizer steps for 100 images and 3.1 for 200 images; training-set size "
    "therefore also changes the number of optimization steps. All three runs completed the full 50 epochs "
    "without early stopping; the best validation epochs (fitness = validation mAP50–95) were 39 (baseline), "
    "37 (XAI) and 49 (random), so the random model was still improving near the end of training. XAI and "
    "random experiments used separate initializations from the same pretrained yolo11n.pt weights rather "
    "than continuing from each other's checkpoints. The checkpoint metadata of all three models records "
    "Ultralytics 8.4.175. Mosaic augmentation was used (mosaic = 1.0, close_mosaic = 10). No across-seed "
    "standard deviations were available."))

edit(it, 45, "For the 200-image models, the exact", (
    "For all three models, the exact 50-image validation set was used for checkpoint selection, and frozen "
    "best.pt checkpoints were evaluated on the 100-image test set with the same size (1280), batch (2), "
    "confidence threshold (0.001), NMS IoU threshold (0.7), maximum detections (300) and an extended NMS time "
    "allowance of 10 seconds per image. During revision, the baseline checkpoint was re-evaluated under this "
    "protocol in a post-hoc, inference-only run without retraining; its metrics matched the earlier recorded "
    "values to two decimals (mAP50–95 = 66.79%), and no NMS time-limit warning occurred for any of the three "
    "models. Because two random additions are one-frame neighbors of validation frames, checkpoint selection "
    "for the random model may have been slightly favored."))

edit(it, 46, "The first random-model test", (
    "The first random-model test had reported an NMS time-limit warning; its output was not saved, so that "
    "preliminary value is not reported. All values in the following tables come from the warning-free "
    "evaluations under the matched protocol."))

edit(it, 52, "Relative to the 100-image baseline", (
    "Relative to the 100-image baseline, overall mAP50–95 was 2.38 percentage points higher in the "
    "XAI-augmented condition and 4.89 points higher in the random-augmented condition. Random selection was "
    "2.51 points higher than XAI on this metric in the single completed run. Random had higher recall and "
    "mAP50, whereas XAI had slightly higher precision. These outcomes describe trained model checkpoints on "
    "a single common test partition evaluated under the same protocol; they do not identify a causal "
    "selection-strategy effect."))

p57 = edit(it, 57, "The repeat test also returned", (
    "The repeat test also returned person-class precision/recall values of 91.1%/98.1% for XAI and "
    "97.0%/94.5% for random; for vehicles, 97.0%/83.1% for XAI and 89.8%/96.0% for random. These values "
    "reinforce that precision and recall may trade off across classes and operating points. No multiple-seed "
    "distributions or significance tests were generated, so the observed differences should not be "
    "described as statistically established."))
insert_after(p57, (
    "Two post-hoc, inference-only analyses were added during revision; both reuse the three trained "
    "checkpoints and involve no retraining. First, a paired image-level bootstrap (2,000 resamples of the "
    "100 test images) gave 95% intervals for the random − XAI mAP50–95 difference of [0.90, 4.42] points "
    "overall, [−2.31, 3.46] for person and [2.64, 7.00] for vehicle; the XAI − baseline vehicle difference "
    "was [−5.23, −1.47] points. These intervals reflect test-image sampling only: they exclude training-seed "
    "variability, treat temporally correlated frames of one video as independent and are therefore "
    "optimistic. Second, in an exploratory sensitivity check, the 17 test images within ±30 frames of the "
    "three test-region random additions were removed (83 images, 326 boxes). Overall mAP50–95 became 65.26% "
    "(baseline), 67.02% (XAI) and 69.01% (random), reducing the random − XAI gap from 2.51 to 1.99 points; "
    "person mAP50–95 reversed order (72.62% XAI versus 71.88% random), while vehicle mAP50–95 remained lower "
    "for XAI (61.43% versus 66.14%). This check removes only the most obvious test neighbors; it does not "
    "address the validation neighbors used in checkpoint selection, other unmeasured similarity, or the pool, "
    "class and label-source differences, and it does not resolve the leakage problem."))

# Tablo 4 sonrasi bos paragraftan once: taban notu Tablo 4 basligina degil metne
# (tablo yapisi korunur)

# --- TARTISMA / SONUC yapisi
h_disc, h_conc = it[61], it[62]
assert h_disc.text == "DISCUSSION" and h_conc.text == "SONUÇ / CONCLUSION"
p63, p64, p65 = it[63], it[64], it[65]
assert p64.text.startswith("There are important limits")
set_text(p64, (
    "There are important limits to interpretation. The XAI and random additions were sampled from different "
    "candidate pools: the XAI pool ended about 18 s before the test region, whereas the random pool covered "
    "the whole video, included five temporal neighbors of test or validation frames and shared its "
    "annotation source with the test labels. The additions also differ in object-class composition (529/0 "
    "versus 374/38 person/vehicle boxes). All data originate from one video, only one seed was used per "
    "trained condition, and no outside-video validation was performed. The homography and occlusion-ranking "
    "components were not separately ablated, no same-pool random, uniform-stride, uncertainty or core-set "
    "baseline was trained, and the relation between the drift score and detector errors was not measured. "
    "The exploratory high-/low-drift map check is circular with respect to its selection criterion and does "
    "not independently establish explanation correctness, and no saliency sanity check was performed. A "
    "manual audit for visible but unlabeled vehicles in the XAI-selected images remains outstanding. A "
    "leakage-free random arm would require retraining and was not performed for this paper."))
# sinirlilik paragrafini DISCUSSION altina tasi
h_disc._p.addnext(p64._p)
# SONUC basligini Heading 1 yap
h_conc.style = h_disc.style
for r_c, r_d in zip(h_conc.runs, h_disc.runs):
    r_c.bold = r_d.bold

assert p63.text.startswith("The completed three-condition")
set_text(p63, (
    "The completed three-condition study reports what the measured data show, rather than positioning one "
    "frame-selection method as categorically better. On the same test set and under the same evaluation "
    "protocol, both 200-image models had higher overall mAP50–95 than the 100-image baseline, and the "
    "randomly augmented model reached the highest observed score (71.68%). Precision, recall and class-level "
    "outcomes were not uniformly ordered. The XAI augmentation was entirely person-centered, a substantial "
    "selection characteristic rather than an incidental detail."))
assert p65.text.startswith("The warning-free NMS repeat")
set_text(p65, (
    "The supported conclusion is that the defined camera-motion-compensated perturbation-ranking workflow "
    "was implemented and that the two 100-image additions produced measurably different detection scores "
    "and class distributions in this one-video experiment. No label-time saving, causal advantage or "
    "disadvantage of XAI relative to random sampling, or generalization to unseen videos is claimed. The "
    "clearest class-level observation is descriptive: under the person-only XAI addition, which contained no "
    "vehicle annotations, vehicle mAP50–95 fell below the baseline (67.16% to 63.91%), whereas the "
    "mixed-class random addition did not show this decline (68.63%). This pattern is consistent with "
    "differences in class composition, candidate pool and temporal proximity to the test region rather than "
    "with the ranking rule itself, which this design cannot isolate."))

# --- Kaynakca
edit(it, 68, "Adebayo, J.", it[68].text.replace("Muelly, J.", "Muelly, M."))
p_bengar = edit(it, 69, "Bengar, J. Z.", (
    "Bengar, J. Z., Gonzalez-Garcia, A., Villalonga, G., Raducanu, B., Habibi Aghdam, H., Mozerov, M., "
    "Lopez, A. M., & van de Weijer, J. (2019). Temporal coherence for active learning in videos. Proceedings "
    "of the IEEE/CVF International Conference on Computer Vision Workshops (ICCVW), 914–923. "
    "https://doi.org/10.1109/ICCVW.2019.00120"))
insert_after(p_bengar, (
    "Choi, J., Elezi, I., Lee, H.-J., Farabet, C., & Alvarez, J. M. (2021). Active learning for deep object "
    "detection via probabilistic modeling. Proceedings of the IEEE/CVF International Conference on Computer "
    "Vision (ICCV), 10244–10253. https://doi.org/10.1109/ICCV48922.2021.01010"))
p_jocher = it[71]
assert p_jocher.text.startswith("Jocher, G.")
insert_after(p_jocher, (
    "Kao, C.-C., Lee, T.-Y., Sen, P., & Liu, M.-Y. (2019). Localization-aware active learning for object "
    "detection. In Computer Vision – ACCV 2018 (pp. 506–522). Springer. "
    "https://doi.org/10.1007/978-3-030-20876-9_32"))
edit(it, 73, "Petsiuk, V., Jain, R.", (
    "Petsiuk, V., Jain, R., Manjunatha, V., Morariu, V. I., Mehra, A., Ordonez, V., & Saenko, K. (2021). "
    "Black-box explanation of object detectors via saliency maps. Proceedings of the IEEE/CVF Conference on "
    "Computer Vision and Pattern Recognition (CVPR), 11438–11447. https://doi.org/10.1109/CVPR46437.2021.01128"))
edit(it, 78, "Yamani, A.", (
    "Yamani, A., Alyami, A., Luqman, H., Ghanem, B., & Giancola, S. (2024). Active learning for single-stage "
    "object detection in UAV images. Proceedings of the IEEE/CVF Winter Conference on Applications of "
    "Computer Vision (WACV), 1849–1858. https://doi.org/10.1109/WACV57701.2024.00187"))

# --- Yazim birligi: mAP50-95 -> mAP50–95 (paragraf ve tablolar)
def all_pars(doc):
    for p in doc.paragraphs:
        yield p
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                yield from c.paragraphs


for p in all_pars(d):
    for r in p.runs:
        if "mAP50-95" in r.text:
            r.text = r.text.replace("mAP50-95", "mAP50–95")
d.save(DST_TM)
print("TM saved")

# ================================================================= OZET BILDIRI
shutil.copy2(SRC_OB, DST_OB)
o = docx.Document(DST_OB)
io = body_items(o)
edit(io, 31, "Drone videolarında", ABS_TR)
edit(io, 35, "Selecting training frames", ABS_EN)
for p in all_pars(o):
    for r in p.runs:
        if "mAP50-95" in r.text:
            r.text = r.text.replace("mAP50-95", "mAP50–95")
o.save(DST_OB)
print("OB saved")
