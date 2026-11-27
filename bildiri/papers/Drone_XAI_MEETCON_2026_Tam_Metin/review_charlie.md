SEED: 8e98a00f41f9dc23268893cea6920c58

LENS: 8e mod 6 = 142 mod 6 = 4 → **Related work and novelty attribution**
STANCE: 98 mod 3 = 152 mod 3 = 2 → **Steelman-then-press**

### Summary
The paper tests a pipeline for choosing drone-video frames to annotate. A YOLO11n detector, trained on 100 labeled images, scores 900 unlabeled frames from one video. Pairs of frames are aligned with ORB/RANSAC homographies. An 8×8 occlusion-sensitivity map is computed for each matched object. Frames are ranked by 0.7·rank(temporal map drift) + 0.3·rank(off-center sensitivity), with a 0.75 s spacing constraint. One hundred frames were annotated, adding 529 person boxes and no vehicle boxes. A second detector, trained on the 200 images, was evaluated on a 100-image holdout from the same video. Overall mAP50–95 rose from 0.668 to 0.692 and recall from 0.847 to 0.906. Person mAP50–95 rose from 0.664 to 0.744, while vehicle mAP50–95 fell from 0.672 to 0.639. A 10-pair "exploratory control" shows higher object-aligned TV distance for high-drift pairs than for low-drift pairs. The authors say the results do not show superiority over random selection or a causal role for XAI.

**Steelman.** The strongest version of the paper is an honest feasibility study. Its method has one real novel idea: a camera-motion-compensated temporal change in perturbation-based explanation maps, used as an acquisition signal. The authors openly disclose the missing random baseline, the mismatched optimizers, the single video, and the class imbalance. Under that framing the headline "the pipeline runs and produces a labeling queue" is defensible.

**Press.** Even that narrow claim does not hold up. The paper never compares against any alternative selection signal, including plain detector uncertainty, the baseline every active-learning paper is measured against. Without such a comparison, the XAI-based design and the title's framing are unsupported.

### Major concerns

1. **Novelty is asserted against almost no prior art, and the key comparison class is missing.**
   - **Issue:** The "different selection signal" is positioned only against Yamani et al. (2024) and Settles (2010). The paper never engages with detection-specific active learning (uncertainty, diversity, or cost-aware acquisition), with explanation-guided or XAI-driven active learning, or with video/keyframe selection for annotation. The single-video setup also invites comparison to temporal-consistency and tracking-based selection.
   - **Where:** Introduction ("Conceptual Framework"); References (8 entries, only one on active learning for detection, none on XAI-based acquisition).
   - **Why it matters:** The reader cannot tell what is new. Camera-motion compensation plus occlusion maps may be a genuinely new combination, but the paper never shows that this combination adds anything over simpler signals. Detection-AL benchmarks routinely use entropy, margin, MC-dropout, and core-set baselines against random selection. Rendering "temporal change of a saliency map" as a selection criterion without a justification, or a comparison to the confidence-based measures the pipeline itself already computes, is a gap in novelty attribution. The paper also states that Yamani et al.'s comparisons "cannot be treated as a random-selection baseline" but never reproduces the strongest of their strategies on this data. (I could not retrieve a literature search result in this session, so I cite no further arXiv papers. The reviewer should expect the authors to survey this literature themselves.)
   - **What would address it:** Add a related-work section covering (a) active learning for object detection, (b) explanation-guided data selection, and (c) keyframe or redundancy-aware video annotation. Include at minimum these baselines on the same pool: random, uniform temporal subsampling at 0.75 s spacing, max-entropy or low-confidence selection, and a diversity (core-set or embedding-distance) selection.

2. **The central causal story (XAI selection helps) is untested, and the title and abstract imply it anyway.**
   - **Issue:** The title promises "XAI frame selection". Yet the design confounds the selection method with data quantity, optimizer, and learning rate. The authors concede this: the baseline used the default optimizer, the augmented run used AdamW at lr 0.001667, no random arm was run, and there was a single seed and no confidence interval.
   - **Where:** "Model of the Research"; Conclusion ("four principal limits").
   - **Why it matters:** Doubling the training set from 100 to 200 images, with a different optimizer, would be expected to improve mAP50–95 and recall on its own. The +2.38 pp overall gain is therefore uninterpretable as evidence for the method. Table 1 reports gains to two decimals with no variance. On 100 test images with 103 person instances, the person subset is small enough that differences of several points plausibly fall within seed noise.
   - **What would address it:** Run random-selection, uniform-temporal, and uncertainty-selection arms of 100 frames each, with identical optimizer settings, across at least 3–5 seeds. Report mean ± SD or bootstrap CIs, and ideally paired tests over test images.

3. **The "selection" is effectively a person-only selection, so the experiment tests class-targeted data addition rather than XAI.**
   - **Issue:** All 529 added boxes are persons and none are vehicles. Vehicle performance dropped, and person performance rose.
   - **Where:** Methodology ("Selection safeguards and recorded outcomes"); Table 1; Discussion.
   - **Why it matters:** The authors note this but do not investigate its origin. Because the ranking drives the class composition, the selection signal itself, or the confidence filter, may be responsible for ignoring vehicles. If so, that is a defect of the method, not an incidental "imbalance". The test set is heavily vehicle-dominated (347 vehicle vs 103 person instances), so a method that raises the minority-class score while lowering the majority class is not an unambiguous gain. The overall mAP uplift also averages a person gain with a vehicle loss.
   - **What would address it:** Report the class histogram of the 344 candidate pairs and of the 160 pre-ranking selections to show where vehicles were lost. Add a class-balanced selection variant. Compare against a baseline that adds 100 random person-containing frames.

4. **The "exploratory control" is circular and offers no validation of the explanation signal.**
   - **Issue:** The 10 high- versus 10 low-drift pairs are grouped by the drift score D, and then drift is measured again by an object-aligned TV distance on the same maps. High > low in 10/10 pairs follows by construction. The authors partly concede this but still include it as supporting evidence in the abstract.
   - **Where:** Methodology ("Exploratory verification"); Figure 2; Abstract; Conclusion.
   - **Why it matters:** The groups also differ in matching IoU (0.609 vs 0.695), which is a plausible explanation for higher drift. So the test cannot distinguish genuine explanation change from registration or matching error. Nothing is checked about whether a high-D frame is more informative to a learner, which is the only property the pipeline needs.
   - **What would address it:** Validate the signal against something independent. Examples: correlation of D with detector errors (false negatives and localization error on pool frames after later annotation), with held-out loss, or with a measure of visual novelty. Also report a sanity check in the spirit of Adebayo et al. (cited by the authors), such as map changes under randomized weights or under pure noise masking.

5. **The ranking has several unablated design choices, so the 70/30 weights, 8×8 grid, and 0.35 IoU threshold are unexplained.**
   - **Issue:** D and O are rank-transformed within the pool. The weights, the grid, the masking value of 114, the 0.35 and 0.20 IoU thresholds, and the 0.80 confidence cutoff are not justified by any experiment. Percentile ranking also discards magnitude.
   - **Where:** "Analysis of the research problem"; Conclusion (admission that no ablation exists).
   - **Why it matters:** A confidence cutoff of 0.80 on a detector trained on 100 images biases the pool toward easy, already well-detected objects, the opposite of what an active learner should favor. Only 344 stable pairs survived from 900 frames, and the final selection of 100 is then drawn from 160 candidate slots, so the ranking has limited freedom to differ from uniform sampling. The same limited candidate set could make the selection close to random, which would explain modest gains.
   - **What would address it:** Show the overlap between the XAI-selected frames and the random or uniform samples. Report ablations: D only, O only, no motion compensation (this matters because the paper's title is "camera-motion-compensated"), and raw confidence change.

6. **Camera-motion compensation is claimed as a contribution but its benefit is never shown.**
   - **Issue:** Homography warping is used for scenes with parallax, but there is no ablation with versus without compensation. There is no quantitative report of homography quality (inlier counts, reprojection error), only that "geometrically unreliable transformations" were excluded.
   - **Where:** Title; Introduction; "Candidate detection and temporal correspondence".
   - **Why it matters:** The title, second research question, and abstract all feature compensation. Yet the map is only an object-local crop on a 8×8 grid, which can be compared in box coordinates without any global homography. Given that comparison, the homography seems to add little, and the paper offers no evidence that it changes rankings.
   - **What would address it:** Compare the rankings with and without compensation (rank correlation, selected-set overlap), and report inlier ratios and failure rates.

7. **External validity is limited to a single video, a near-adjacent chronological split, and a tiny test set.**
   - **Issue:** Everything comes from one 10,416-frame video. The test frames follow the training region chronologically, with only a temporal buffer. The test set has 100 images and 103 person instances.
   - **Where:** Methodology ("Data collection"); Conclusion.
   - **Why it matters:** The same scene, camera, altitude, and lighting appear in training and test. A model trained on 200 rather than 100 frames of that scene would be expected to improve. The result says nothing about generalisation across flights. No public aerial benchmarks (e.g., VisDrone-style data) are used, so there is no comparison to published numbers.
   - **What would address it:** Evaluate on at least one separate video, and on a public aerial video or image dataset with a standard protocol.

8. **Data, code, and annotation procedure are not available, and the annotation process is underdescribed.**
   - **Issue:** The video is not named, and no code, weights, selected frame IDs, or labels are provided, although "reproducible" is used throughout. The annotator is described only as "the user", with no information on the number of annotators, guidelines, or how annotation time was measured (explicitly not measured).
   - **Where:** "Ethical System and Ethical Behavior"; Abstract ("reproducible pilot workflow").
   - **Why it matters:** The motivation is reduced labeling effort, yet effort is not measured. The reproducibility claim is unsupported without release. Label quality for small, crowded persons directly affects mAP50–95. The source and licensing of the video, and the privacy implications of its people, are not addressed beyond a disclaimer.
   - **What would address it:** Release code, frame lists, labels, and weights. State video provenance and licence. Report annotation time per frame against random frames.

### Minor concerns
- Section headings ("The Concept of Intelligence and Artificial Intelligence", "Ethical System and Ethical Behavior", "Model of the Research") are unrelated to their content, and the Introduction is split into oddly named sections.
- The abstract reports four-decimal metrics (0.6679 vs 0.6917) with no uncertainty; elsewhere percentages are used. Use one convention. "pp" changes are given to two decimals though the test set is tiny.
- The abstract describes the 10 matched comparisons as an "exploratory control"; it is not a control in the experimental sense.
- Several statements are speculative as written ("These results are consistent with the composition…"). Phrases like "the user subsequently supplied YOLO-format annotations" read as a lab log, not a paper.
- Figure 1 is described as "illustrative … not a causal design", and Table 1 lacks the per-class precision, recall, and mAP50 that the text says were measured.
- The paper says 160 temporally spaced selections were available, but never explains how those 160 relate to the 344 pairs or to the 100 chosen. Describe the interval-scheduling objective explicitly.
- The pool of 900 frames comes from "the earlier training-time region", while the holdouts come later; state whether pool and test distributions differ.
- Citations: the XAI literature is thin (no Grad-CAM-family or detection-specific explanation methods such as D-RISE). The reference to Ultralytics is only a software link, and the YOLO11 version in use (Ultralytics 8.4.175) should be described alongside its paper-level citation if available.
- Contact phone numbers and private email addresses are included in the author block; remove these.
- The ethics section says no external ethics approval was sought. For identifiable people in aerial footage, the authors should state the data's provenance and legal basis.

### Verdict
**Reject** — the study presents a plausible idea but contains no baseline comparison (random, uniform, or uncertainty-based) and confounds the selection with data quantity and optimizer. It also relies on a circular validation on a single short video, so its core claim is unsupported and the novelty against prior active-learning and XAI work is not established.
