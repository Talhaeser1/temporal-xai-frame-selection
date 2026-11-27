SEED: d2abab1476d0a6bd29e5f769dc91659f

LENS: Statistical methodology (0xd2 = 210, 210 mod 6 = 0)
STANCE: Skeptical-but-fair (0xab = 171, 171 mod 3 = 0)

### Summary
This pilot asks whether a camera-motion-compensated, occlusion-sensitivity "temporal XAI" score can pick drone-video frames worth annotating. A YOLO11n baseline was trained on 100 labeled frames. A pool of 900 frames from the same video was scored. The score is a 70/30 blend of percentile ranks of map drift D and outside-box sensitivity O, with 0.75 s spacing. The 100 selected frames were annotated, adding 529 person boxes and no vehicle boxes. A second detector was trained on the 200 images. On a 100-image chronological holdout (450 objects), mAP50–95 rose from 0.6679 to 0.6917 and recall from 0.8466 to 0.9057. Person mAP50–95 rose from 66.43% to 74.43%, and vehicle mAP50–95 fell from 67.16% to 63.91%. A 10-pair exploratory check found higher object-aligned TV distance for high-drift cases than low-drift cases (median 0.279 vs 0.153). The authors say this does not show superiority over random selection or a causal XAI effect. I agree. The evidence supports little beyond "adding 100 more labeled frames changed the metrics."

### Major concerns

1. **Issue** — The headline gains are single-run point estimates, with no variance, confidence intervals or significance testing. Differences of this size are well within plausible seed-to-seed and checkpoint-selection noise on a tiny test set.
   - **Where** — Table 1; the Conclusion and Discussion paragraph on "modest overall gain"; limitation 2 admits "no multiple-seed replication or confidence interval."
   - **Why it matters**
     - The +0.48 pp mAP50 and +0.93 pp precision changes are almost certainly indistinguishable from noise.
     - The +2.38 pp mAP50–95 is likely also within noise. Training used batch size 2 and 50 epochs on 100–200 images, which is a high-variance regime.
     - The test set has only 103 person instances (35 images). The person +8.00 pp and the vehicle −3.25 pp are each computed from one training run.
     - The paper treats the vehicle drop as possibly "optimization and sampling variation" but treats the person gain as real. Neither can be told apart from noise with the data given.
   - **What would address it**
     - Run at least 5–10 seeds per arm and report mean ± SD or bootstrap CIs.
     - Use a paired bootstrap over test images (or instances) for the metric differences.
     - Report per-image or per-instance paired comparisons.
     - Call a difference an improvement only if it clears this variability.

2. **Issue** — Selection method and training recipe are confounded, and there is no control arm that could attribute anything to the method. The baseline and augmented runs differ in optimizer (trainer default vs. explicit AdamW at lr 0.001667), training-set size and class composition.
   - **Where** — "Model of the Research"; the Abstract concedes no superiority over random selection.
   - **Why it matters**
     - The mAP change is a sum of four effects: more data, the optimizer change, the class shift, and the selection method.
     - Only the last is claimed as the paper's contribution, yet it cannot be isolated.
     - Doubling the data from 100 to 200 images would be expected to raise performance anyway, so the observed gain may be unremarkable.
     - The title and framing, "XAI Frame Selection," imply a selection benefit the design cannot show. The random-selection arm was drafted but not run.
   - **What would address it**
     - Run matched-hyperparameter arms: random, uniform-in-time, confidence-uncertainty (least-confidence / entropy), and a motion-only or drift-only variant.
     - Run an equal-budget random 100-frame arm with identical optimizer and seeds.
     - Compare against active-learning baselines for detection such as Yamani et al. (2024).
     - Plot a learning curve at 100, 150, 200 and more labels, with multiple seeds.
     - Rerun the baseline with AdamW at the same lr, or fix both to one explicitly stated optimizer.

3. **Issue** — The test set is too small and class-unbalanced for the per-class claims, and there is no multiplicity control over the many reported metrics.
   - **Where** — Methodology, evaluation-set description (100 images, 450 objects, 103 person / 347 vehicle); Table 1.
   - **Why it matters**
     - Person mAP50–95 is computed from 103 boxes in 35 images. These frames are temporally adjacent and highly correlated, so the effective sample size is far smaller than 103.
     - The person recall of 98.06% is near ceiling with only a few misses separating the models.
     - Six metrics in Table 1 are interpreted individually and selectively. Only the favourable ones are emphasised, with no correction.
     - mAP50–95 is the headline metric, but the baseline and XAI models were not otherwise compared, e.g. by AP at fixed IoU.
   - **What would address it**
     - Report the per-class counts of true and false positives and false negatives.
     - Use clustered (by scene/temporal block) bootstrapping for CIs.
     - Pre-specify one primary metric, state it before the results, and label the rest as secondary.
     - Enlarge the test set, ideally with held-out flights.

4. **Issue** — The "exploratory control" does not support what is claimed for it and is partly circular. Groups are defined by the very drift score D whose magnitude is then compared, so the separation is largely guaranteed by construction.
   - **Where** — "Exploratory verification" and the matched-control discussion in the Conclusion.
   - **Why it matters**
     - With n = 10 pairs, "high exceeded low in all 10" corresponds to an exact sign-test p ≈ 0.002 (one-sided 2^-10 ≈ 0.001). No test is reported, and by construction it would be inflated anyway.
     - Matching covered IoU, confidence, area and lag, but the high-drift groups still had lower matching IoU (0.609 vs 0.695). Lower IoU alone could yield larger TV.
     - It does not examine whether D tracks anything useful, such as detector errors, novelty, or marginal training value. It therefore says nothing about the selection's utility.
     - The first diagnostic (10 vs 10, mixed classes) was set aside as uncontrolled. This looks like an iterative path of forking, and the paper does not say how many diagnostics were tried.
   - **What would address it**
     - Validate the score against an independent outcome. Examples: correlation of D with detection error or FN/FP on held-out labeled frames, or with the loss reduction a frame brings when added.
     - Report effect sizes with intervals.
     - Disclose how many diagnostic configurations were tried.
     - Replace the circular comparison with null baselines: random-frame-pair drift under the same alignment, and pure-image-difference or optical-flow baselines.

5. **Issue** — Nothing in the paper shows that the XAI component, rather than simple covariates, drives selection. In particular, the extreme class imbalance of the selection (529 person boxes, 0 vehicle boxes) indicates the ranking is picking up something unrelated to informativeness.
   - **Where** — "Temporal explanation change and ranking"; the "Selection safeguards" paragraph; the ethics paragraph on imbalance.
   - **Why it matters**
     - The score is a percentile-rank mix of D and O with weights 0.70/0.30 chosen with no justification or ablation (acknowledged in limitation 4).
     - Occlusion maps for small, low-resolution persons have few high-variance cells, so D may be driven by object size, count or confidence rather than by informativeness.
     - The score is computed only for frames with a ≥ 0.80-confidence detection and a stable matched pair (499 frames, 344 pairs). That filter excludes exactly the hard, uncertain frames that standard active learning prefers.
     - Where the test person-AP gain comes from, whether a few persons or many, is unreported.
     - Since the headline gain is at least partly explained by the person-only content, a trivial "pick frames containing persons" rule is an equally plausible explanation.
   - **What would address it**
     - Ablate D alone, O alone, and different weights.
     - Compare to an equally sized random sample drawn from the same 344 eligible pairs.
     - Report how many persons per frame were selected vs the pool average.
     - Correlate D with box count, box area and confidence.
     - Include a pool-wide check of what share of the pool contains vehicles.

6. **Issue** — Internal validity of the data split. All images come from one video. The 100 labeled training frames, the 900 pool frames (from an "earlier training-time region") and the test frames are all from the same flight, with only a temporal buffer.
   - **Where** — "Data collection" paragraph; "No independent second-video test."
   - **Why it matters**
     - The buffer size is not stated.
     - The pool frames come from the same segment as the training images, so adding them is close to in-distribution augmentation. The gain may reflect near-duplicate neighbours of the training frames rather than informative selection.
     - The test set is consecutive frames, and the person test subset consists of only 35 images.
     - External validity is thus very limited. There is one source video, one scene, and no cross-flight, altitude or lighting variation.
   - **What would address it**
     - Report the buffer length and the frame-index ranges of each partition.
     - Evaluate on at least one separate video or flight.
     - Also report a gain measured against a "neighbour-of-training-frame" control.

7. **Issue** — Reproducibility and reporting gaps. The paper calls the workflow "reproducible" but gives no code or data link and omits many specifics.
   - **Where** — Methodology generally; the Conclusion's reproducibility paragraph.
   - **Why it matters**
     - There is no code, weights, frame-ID list, annotation or dataset release.
     - The source video, its licence, altitude and camera are not described.
     - The occlusion expansion factor for the "expanded region" and the "tighter target-centered box" is not specified.
     - The mask value 114, the homography RANSAC threshold, the ORB feature count and the inlier cutoff are not all specified.
     - Annotation protocol is not stated: who labeled, with what tool, with any inter-annotator check.
     - The paper says "the user subsequently supplied YOLO-format box annotations," which reads like draft text from a tooling workflow rather than a scientific description.
   - **What would address it**
     - Release code, frame IDs, labels, the checkpoints and the video (or its derived frames).
     - Document all numeric parameters.
     - Describe the annotator's identity and process, and any QA performed.

8. **Issue** — Claims drift past the evidence in places. The abstract says the observations "establish the feasibility of the selection pipeline," and the Conclusion claims the strongest conclusion is that the score "can be used to organize candidate labeling frames" and the augmented set "yielded higher overall and person test scores."
   - **Where** — Abstract; Conclusion; the title.
   - **Why it matters**
     - "Feasibility" of running a pipeline is trivially shown; usefulness is not.
     - "Higher scores" is stated as a result without any noise estimate.
     - The vehicle regression is attributed to composition, with no analysis.
     - There is no annotation-time measurement, even though the Introduction motivates the work by annotation effort. The abstract's framing of annotation savings is unsupported.
     - The paper's own limitations list effectively negates the title and most of its framing.
   - **What would address it**
     - Retitle and reframe it as a case study or negative/null-result report.
     - Move the limitations into the abstract's core claim.
     - Remove any implied efficiency claim, or measure it.

### Minor concerns
- The related work is thin: only one active-learning-for-detection paper (Yamani et al., 2024) plus Settles (2010). The paper omits detection AL work (e.g. committee/uncertainty-based, MI-AOD-style, consistency-based), tracking-by-detection, temporal-sampling baselines, and keyframe selection methods. It also omits drone benchmarks such as VisDrone. Novelty relative to those is never argued.
- Occlusion sensitivity for detectors is a well-established idea (e.g. D-RISE-type detector explanations). The paper should cite detector-specific XAI work, not only Zeiler & Fergus and RISE.
- The use of Adebayo et al. (2018) is limited to a caution. Sanity checks, such as randomising model weights to test whether the maps change, were not run on this occlusion pipeline.
- The confidence threshold of 0.80 for admission is arbitrary, and no sensitivity analysis to it, to IoU ≥ 0.35 matching, or to the 8×8 grid is given. The 0.75 s spacing is also unjustified.
- Equations are given in prose. The warped-map notation H₁₂₈₀ = S·H₆₄₀·S⁻¹ is correct for scaling, but the paper does not say how invalid warps or border regions are handled when computing D.
- The Ethics section contains statements that are not ethical analysis (for example, that "the user supplied" annotations). The first-person software-process wording should be removed. The paper also states no consent or ethics approval, and aerial imagery of people raises privacy and data-release questions that go unaddressed.
- Table 1 and Figures 1–2 have uninformative captions. Figure 1 is described as "illustrative" without enough content for the reader to follow. The table lacks a count of instances and images per row. Percent units mix with "pp" labels.
- Reported results use 4-decimal precision in the abstract and 2-decimal percentage in the table; these should be consistent. The roughly +0.48 pp mAP50 difference should not be shown as a result at all without CIs.
- The computing details (RTX 3050 laptop GPU, batch size 2 at 1280 px) are fine, but batch size 2 interacts with BatchNorm and may add instability. This is one more reason for multi-seed reporting.
- Author contact details (personal phone numbers) in the manuscript are unusual for publication.
- The "Conceptual Framework" headings ("The Concept of Intelligence and Artificial Intelligence", "Ethical System and Ethical Behavior") are generic and do not match their contents.

### Verdict
**Reject** — The central claim of benefit from XAI-guided selection rests on a single-seed, confounded comparison (different optimizer, no random-selection or other baseline) with no uncertainty estimates on a tiny, correlated test set. The one XAI-specific check is circular, so the paper's own caveats leave little supported beyond "more labeled data helped person detection." The work could be resubmitted as a properly controlled study.
