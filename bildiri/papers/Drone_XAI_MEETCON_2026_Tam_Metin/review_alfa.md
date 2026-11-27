SEED: 0acddcfda2380d1cb43ec55390417b49

AXIS: Post-hoc-shaped hypothesis (0x0a = 10, 10 mod 8 = 2)
STANCE: Maximally adversarial (0xcd = 205, 205 mod 3 = 1)

---

### Summary

The paper builds a pipeline with these parts:
- a YOLO11n detector
- ORB/RANSAC camera compensation
- 8×8 occlusion maps
- a ranking score of 0.70·rank(D) + 0.30·rank(O)

The pipeline picks 100 frames from one drone video for annotation. Adding those frames to a 100-image baseline raises overall mAP50–95 from 0.6679 to 0.6917 and person mAP50–95 from 0.6643 to 0.7443. Vehicle mAP50–95 falls from 0.6716 to 0.6391. A 10-pair "exploratory control" shows that high-drift pairs have higher object-aligned TV distance than low-drift pairs.

The authors disclaim most of what a reader would want:
- There is no random-selection arm.
- There is a single seed.
- The optimizers differ between the two runs.
- Only one video is used.
- The XAI signal is not validated.

That honesty is to their credit. But once it is all conceded, the paper supports almost nothing. The title and abstract still sell "XAI frame selection", and the evidence says only that 100 more labeled frames helped a 100-image detector. I assume the results are artefactual until shown otherwise.

### Major concerns

1. **Issue** — The "verification" of the XAI signal is circular, and its thresholds and groups were shaped by the data. `[Evidence — post-hoc hypothesis / distinguishing test]`
   - **Where** — "Exploratory verification" paragraph; Conclusion paragraph 3.
   - **Why it matters**
     - High-drift versus low-drift groups are defined by D, the mean absolute difference of warped maps. The test then reports that high-drift pairs have larger TV distance between normalized maps. TV is a close cousin of D, so the outcome is nearly guaranteed by construction. The authors concede this ("partly built into the selection process").
     - The first diagnostic was discarded because the result was uncontrolled. The text only says the low-drift examples "often belonged to a different object class" and that the comparison was "not treated as an adequately controlled validation".
     - A second design then appeared with specific cutoffs: IoU ≥ 0.50, ΔIoU ≤ 0.12, Δconf ≤ 0.10, area ratio ≤ 2, lag difference ≤ 10. These numbers have no stated justification and read as chosen after seeing data.
     - The paper does not say how the 10 pairs were drawn from the eligible matches, nor how many candidate pairs met the limits. The word "preselected" in the Conclusion is unsupported.
     - 10 of 10 is a sign test with p ≈ 0.002 one-sided. That would be fine for a real test, but selection of pairs and thresholds is unaccounted for, and the quantity is tautological anyway.
     - High-drift pairs have lower matching IoU (0.609 vs 0.695). That is the obvious confound: worse box alignment gives worse object-aligned maps with no change in "explanation".
   - **What would address it**
     - Pre-register the matching rules and report how many eligible pairs exist and how the 10 were chosen.
     - Use a non-circular outcome, such as whether high-D frames are ones where the detector errs, have more missed objects or have higher loss.
     - Report the same analysis for a null drift measure, such as D computed after random homography perturbation.

2. **Issue** — The 0.70/0.30 weights, the 0.80 confidence gate, the 0.75 s spacing and the 8×8 grid are all fixed with no justification and no sensitivity analysis. `[Evidence — post-hoc hypothesis / missing ablations]`
   - **Where** — "Temporal explanation change and ranking"; the limitations paragraph says "no independent ablation establishes their optimality".
   - **Why it matters**
     - These look like tuned values with an unreported tuning history. If any variant of the weights was tried on the test set, the 100-image test set is contaminated by researcher degrees of freedom.
     - The paper does not state how many pipeline configurations were run before this one.
     - Rank-percentile mixing over a pool of only 344 pairs makes the 70/30 split mostly arbitrary.
   - **What would address it**
     - State the full number of configurations tried.
     - Show a sweep over weights, including D-only, O-only and neither.

3. **Issue** — The headline gain is not attributable to XAI selection. `[Evidence — baselines / ablations]`
   - **Where** — Model of the Research; Table 1.
   - **Why it matters**
     - There is no random-100, uncertainty-only, low-confidence or temporally-uniform arm. Adding data to a 100-image training set will almost always help.
     - The baseline uses the default optimizer while the augmented model uses AdamW at lr 0.001667. With batch size 2 and 50 epochs on 100 vs 200 images, the augmented model gets twice the gradient steps. That alone could produce gains.
     - The "Both completed their allotted 50 epochs" line implies the baseline may be undertrained too.
     - The abstract's phrase "choose frames for manual annotation" and the title imply a benefit that the study cannot test.
   - **What would address it**
     - Run at least random, uncertainty-top-k and uniform-spacing arms with identical optimizers.
     - Use ≥5 seeds per arm.
     - Add a step-matched baseline.

4. **Issue** — Vehicle performance dropped, and the selection concentrated entirely on one class. This is a failure of the method as an active learner. `[Evidence — alternative explanations]`
   - **Where** — Abstract; Conclusion paragraph 2; "Selection safeguards".
   - **Why it matters**
     - The pipeline chose frames with 529 people and 0 vehicles. That means the score is likely a proxy for "frames with many people" or small, moving objects, not for "informative frames".
     - The vehicle drop (−3.25 pp) is probably the more informative result, and it is waved off as "optimization and sampling variation".
     - That excuse also applies to the +8 pp person gain. The authors cannot invoke noise only for the inconvenient number.
     - Test set composition is 103 person objects vs 347 vehicle objects. The overall mAP "gain" is thus a mix of one big noisy gain and one loss. Person mAP rests on 103 objects in 35 images.
   - **What would address it**
     - Report bootstrap CIs over test images.
     - Run multiple seeds.
     - Report class-balanced selection or a vehicle-aware variant.

5. **Issue** — The statistics are uninformative. `[Evidence — statistical rigor]`
   - **Where** — Table 1; limitations paragraph.
   - **Why it matters**
     - There is one seed, one test split of 100 images from the same video, and no intervals.
     - A +2.38 pp mAP50–95 change and a +0.48 pp mAP50 change with batch size 2 are well inside typical YOLO seed-to-seed variance on tiny data. mAP50 is flat. Recall of 98.06% for person on 103 objects means roughly 2 additional objects matter.
     - The test frames are chronologically after the training region but within the same video and scene, so leakage by scene similarity is still likely, and the "temporal buffer" size is never given.
   - **What would address it**
     - Run ≥5 seeds with paired bootstrap.
     - Use a held-out second video.

6. **Issue** — The abstract and title overclaim. `[Narrative — overclaiming]`
   - **Where** — Title; abstract ("establish the feasibility of the selection pipeline"); Conclusion ("strongest supported conclusion…").
   - **Why it matters**
     - "Feasibility" here just means "the script runs and labeled data helped". The title promises XAI-based frame selection for "person and vehicle detection", but the pipeline produced no vehicle data and degraded vehicles.
     - The Conclusion's "can be used to organize candidate labeling frames" is unfalsifiable. Any ranking can organize frames.
     - Reading the abstract's last sentence at face value, the disclaimers are excellent, but the first 90% of the abstract is written like a positive result.
   - **What would address it**
     - Retitle to something like "A pilot of occlusion-drift frame ranking: no comparison to random selection", or run the missing experiment.

7. **Issue** — Weak novelty and missing literature. `[Novelty]`
   - **Where** — Introduction.
   - **Why it matters**
     - The literature coverage is nine references. Only one is about active learning for detection (Yamani et al., 2024).
     - There is no mention of the standard detection active-learning literature: committee or MC-dropout uncertainty, core-set, temporal-consistency or tracking-based selection, or the video-AL work.
     - Temporal inconsistency of detections is a much cheaper signal than the occlusion-map drift here. The paper never compares to it.
     - The sound fact that saliency maps can be insensitive to the model (Adebayo et al., 2018) argues against using such maps as a selection signal at all. The authors cite it only as a caveat.
   - **What would address it**
     - Compare against a detection-uncertainty or temporal-consistency baseline using the same budget.

8. **Issue** — Reproducibility is only partly delivered. `[Reproducibility]`
   - **Where** — Conclusion ("reproducible at the level of…"); absent code link.
   - **Why it matters**
     - There is no code, weights or data link. The source video is not named and the dataset is not identified.
     - The split algorithm's buffer length is unspecified.
     - The baseline's optimizer is "default", which the Ultralytics `auto` setting resolves by iteration count, so it is not stated what it actually chose.
     - Annotation was done by "the user" (an unclear role) with no inter-annotator check or protocol.
   - **What would address it**
     - Release code, frame IDs, labels and checkpoints.
     - State the resolved optimizer and the split buffer.

### Minor concerns

- The "Ethical System" and "Concept of Intelligence" section headings are padding and have little to do with the content. The sentence "The user subsequently supplied YOLO-format box annotations" is a leftover from a chat-log draft.
- The text refers to "the previously drafted random-selection arm", which is a process leak. Run it or drop the mention.
- The selected-pair funnel (499 frames → 344 pairs → "capacity for 160" → 100) is not shown as a figure. It is also unclear why 900 frames led to 499 with a detection at ≥ 0.80.
- The 0.80 gate selects frames where the detector is already confident, which is the opposite of the usual active-learning target. It is not justified and probably explains the lack of vehicles.
- Table 1 does not give per-class precision and recall, though the text quotes them (e.g. person recall 86.56→98.06 and vehicle mAP50 93.68→92.70). Put them in the table.
- Table 1 has no CI column.
- Figure 1 is described as "illustrative; not a causal design", which is a caption admitting it carries no information. The Figure 2 caption reports a single pair with TV 0.296 vs 0.135 and no random pair is shown. This is a hand-picked example.
- "Biological or semantic significance" in the Conclusion is a strange framing for a detector.
- Annotation time was never measured, though the motivation is annotation cost.
- The 8×8 grid on an "expanded neighborhood" of small aerial targets gives cells of a few pixels. Mask value 114 is a gray that can itself be detected as a feature.
- The ORB homography assumes a planar scene. Low-altitude parallax on people and vehicles is not planar, which the paper only notes in passing.

### Belief update

Almost nothing of substance. I update only:
- **Slightly up** — 100 extra labeled frames from the same video improve a 100-image YOLO11n on a same-video holdout, which was already near-certain.
- **Not at all** — occlusion-map temporal drift is a useful acquisition signal. The one-sided disclaimers are accurate, and the only direct evidence is circular.
- **Slightly down** — the selector is not obviously class-agnostic, since it yielded zero vehicles and a vehicle drop.

The paper is a useful warning about what a pilot without a random baseline can and cannot show.

### Verdict

**Reject** — The central claim, that XAI-based temporal selection is useful, rests on a circular, post-hoc 10-pair diagnostic with unjustified thresholds and on a single-seed, optimizer-mismatched comparison with no random-selection arm, so it cannot be distinguished from "adding any 100 frames".
