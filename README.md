# Camera-Motion-Compensated Temporal XAI Frame Selection for Person and Vehicle Detection in Drone Videos

This repository contains the manuscript, review history and analysis scripts for a single-video pilot study presented to the MEETCON-EGE 5 congress (İzmir, 10–12 November 2026). The study selects training frames from drone video using occlusion-based explanations that are temporally aligned with camera-motion compensation.

**Status**
- Manuscript completed. The final version is `manuscript/yenigüncel/xai.docx`, dated 12 November 2026.
- Submission and acceptance have not been verified from the archived files.
- **Scientific outcome: negative.** Random selection outperformed XAI-based selection in this pilot.

## Methods
| Component | Setting |
|---|---|
| Detector | YOLO11n |
| Data | One drone video (5 min 48 s) |
| Explanations | Occlusion sensitivity: mask 114, 8×8 grid, target IoU ≥ 0.20 |
| Camera-motion compensation | ORB (1500 features), ratio test 0.75, RANSAC with 3 px threshold (≥ 12 inliers, inlier ratio ≥ 0.55); homography rescaled as H1280 = S·H640·S⁻¹ |
| Detection gate | Confidence ≥ 0.80 |
| Selection | Dynamic programming with a minimum spacing constraint; candidates reduced 900 → 499 → 344 → 160 → 100 |
| Comparison | 100 XAI-selected frames vs 100 random frames (seed 42), evaluated on a fixed test set |

The full parameter description is in `manuscript/bildiri1/BILDIRI_DUZELTILMIS/DEGISIKLIK_RAPORU.md` §1.

## Results
Revised version; imgsz 1280, seed 42, single run.

| Training set | mAP50-95 |
|---|---|
| Base model (100 frames) | 66.79 |
| + 100 XAI frames | 69.17 |
| + 100 random frames | 71.68 |

- Bootstrap 95% CI for the difference (random − XAI): [0.90; 4.42].
- Removing 17 test frames affected by leakage reduces the gap from 2.51 to 1.99 points.

## Limitations
- One video and one seed.
- Leakage in the random arm: 3 near-duplicate test frames and 2 near-duplicate validation frames.
- Unbalanced arms: the XAI arm contains 529 person and 0 vehicle labels, the random arm 374 person and 38 vehicle labels.
- A five-arm fair-comparison design was proposed (`ONCELIKLI_DENEY_HAKEM_ONERISI.txt`) but not run.
- testt3 uses a different class order from later datasets (0 = person).

## Review history
All reviews below are **AI-simulated reviewer assessments**, kept to document the revision process. They are not decisions by the congress.

| Round | Location | Reviewers | Outcome |
|---|---|---|---|
| 1 | `manuscript/papers/` | 3 | Reject |
| 2 | `manuscript/MEETCON_EGE_BILDIRILER_2026/BILIMSEL_DENETIM/` | 5 | Major revision |
| 3 | `manuscript/bildiri1/REVIZE_DENETIM_RAPORLARI/` | 5 | Major revision; evidence in `_kanit/` |

## Manuscript versions
1. `Drone_XAI_MEETCON_2026_{Ozet_Bildiri,Tam_Metin}.docx`: initial abstract and full text.
2. `MEETCON_EGE_BILDIRILER_2026/`: congress-format version with co-author and TR/EN abstracts.
3. `bildiri1/*_REVIZE.docx`: reframed as a single-video pilot study.
4. `bildiri1/BILDIRI_DUZELTILMIS/*_DUZELTILMIS.docx`: adds bootstrap and re-evaluation figures; `_analiz/` holds the scripts.
5. `yenigüncel/xai.docx`: final short-format version, with a plagiarism-check report (`xai_intihal.pdf`) and slides (`Sunum_TR_EN.pptx`).

An earlier slide deck is in `manuscript/presentation_2026-11-09/`.

## Data availability and privacy
- The test images (100 + 83 frames, about 611 MB) are not included; see `manuscript/_excluded_files.csv`.
- The original experiment code was written on a previous computer and is not available. Selection outputs and model records are in [xai-active-learning-experiments](https://github.com/Talhaeser1/xai-active-learning-experiments) (folders 01–02).
- Personal phone numbers in the archived manuscript copies have been masked. Author e-mail addresses are kept as part of the manuscripts.

## Reproduction
With the test images placed under `cikti/data/`, the scripts in `manuscript/bildiri1/BILDIRI_DUZELTILMIS/_analiz/` regenerate the bootstrap and re-evaluation analyses.

## AI assistance disclosure
AI assistants were used for analysis, drafting and the simulated peer reviews.

Authors: Talha Eser; the congress versions also list Muhammed Canhakan Bodur.
