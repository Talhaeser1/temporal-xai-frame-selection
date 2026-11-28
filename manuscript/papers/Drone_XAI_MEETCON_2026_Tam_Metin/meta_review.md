# Meta-review — "Camera-Motion-Compensated Temporal XAI Frame Selection for Person and Vehicle Detection in Drone Videos"

## Per-reviewer verdicts

- **alfa** — Reject: The central claim rests on two weak supports. One is a circular, post-hoc 10-pair diagnostic with unjustified thresholds. The other is a single-seed, optimizer-mismatched comparison with no random-selection arm. Neither can be told apart from "adding any 100 frames".
- **bravo** — Reject: The benefit claim rests on a single-seed, confounded comparison with no uncertainty estimates on a tiny, correlated test set. The only XAI-specific check is circular. This leaves little supported beyond "more labeled data helped person detection" (resubmission as a controlled study is encouraged).
- **charlie** — Reject: The idea is plausible, but there is no baseline (random, uniform or uncertainty-based). Selection is confounded with data quantity and optimizer, and the validation is circular. Novelty against prior active-learning and XAI work is not established.

## Common concerns

1. **No control arm; selection is confounded with data quantity and optimizer.** There is no random, uniform-temporal or uncertainty arm. The baseline (default optimizer) and augmented run (AdamW, lr 0.001667) also differ in training recipe and gradient-step count. — *alfa, bravo, charlie*
   > "The mAP change is a sum of four effects: more data, the optimizer change, the class shift, and the selection method. Only the last is claimed as the paper's contribution, yet it cannot be isolated." (bravo)

2. **Single-run point estimates with no variance on a tiny, correlated test set.** There is one seed, no CIs and no paired tests. Person mAP rests on 103 instances in 35 temporally adjacent images. — *alfa, bravo, charlie*
   > "The paper treats the vehicle drop as possibly 'optimization and sampling variation' but treats the person gain as real. Neither can be told apart from noise with the data given." (bravo); "The authors cannot invoke noise only for the inconvenient number." (alfa)

3. **The "exploratory control" is circular.** Groups are defined by drift D, and the outcome is TV distance on the same maps. High-drift pairs also have lower matching IoU (0.609 vs 0.695), which offers an alternative explanation. — *alfa, bravo, charlie*
   > "TV is a close cousin of D, so the outcome is nearly guaranteed by construction." (alfa). All three ask for validation against an independent outcome: detector errors, loss reduction, or a null-drift baseline.

4. **Post-hoc / forking-path diagnostic design.** The first diagnostic was discarded. The matching thresholds for the second (IoU ≥ 0.50, ΔIoU ≤ 0.12, Δconf ≤ 0.10, …) are unjustified. The paper does not report how many eligible pairs existed or how the 10 were chosen. — *alfa, bravo*
   > "These numbers have no stated justification and read as chosen after seeing data." (alfa)

5. **Selection yielded 529 person and 0 vehicle boxes, and vehicle mAP fell.** This points to a defect in the score or in the ≥0.80 confidence gate, not an incidental imbalance. — *alfa, bravo, charlie*
   > "If so, that is a defect of the method, not an incidental 'imbalance'." (charlie). Also: a trivial "pick frames containing persons" rule is an equally plausible explanation (bravo).

6. **The ≥0.80 confidence gate keeps exactly the easy frames that active learning should avoid.** — *alfa (minor), bravo, charlie*
   > "That filter excludes exactly the hard, uncertain frames that standard active learning prefers." (bravo)

7. **Unablated hyperparameters.** This covers the 0.70/0.30 weights, 8×8 grid, 0.75 s spacing, IoU thresholds and mask value 114. There are no D-only, O-only or weight-sweep results. — *alfa, bravo, charlie*
   > "If any variant of the weights was tried on the test set, the 100-image test set is contaminated by researcher degrees of freedom." (alfa)

8. **Thin related work and unargued novelty.** There are only 8 references, with one on detection active learning (Yamani et al., 2024). Missing are uncertainty, core-set and consistency-based detection AL, detector-specific XAI (D-RISE type), video/keyframe selection, and drone benchmarks such as VisDrone. — *alfa, bravo (minor), charlie*
   > "The paper never compares against any alternative selection signal, including plain detector uncertainty, the baseline every active-learning paper is measured against." (charlie)

9. **Single video and same-flight split.** The temporal buffer length is unspecified. The pool comes from the training region, so added frames may be near-duplicates. Generalisation is not shown. — *alfa, bravo, charlie*
   > "The gain may reflect near-duplicate neighbours of the training frames rather than informative selection." (bravo)

10. **"Reproducible" is claimed, but nothing is released.** There is no code, weights, frame IDs, labels or video provenance. Key parameters are missing (buffer, expansion factor, ORB/RANSAC settings, the optimizer that "auto" resolved to). The annotation protocol covers only "the user". — *alfa, bravo, charlie*

11. **Title and abstract overclaim relative to the paper's own limitations.** "Feasibility" is trivial, and "can be used to organize candidate labeling frames" is unfalsifiable. The title promises person *and* vehicle benefit, but vehicles degraded. Annotation-cost savings are implied but annotation time was never measured. — *alfa, bravo, charlie*
   > "The paper's own limitations list effectively negates the title and most of its framing." (bravo)

12. **Draft/process artefacts and presentation issues.** These include "the user subsequently supplied YOLO-format box annotations", "the previously drafted random-selection arm" and generic section headings ("Concept of Intelligence", "Ethical System"). Table 1 lacks the per-class P/R/mAP50 quoted in the text. Personal phone numbers appear in the author block. — *alfa, bravo, charlie* (minor)

## Unique concerns

- **Camera-motion compensation, a headline contribution in the title, is never ablated.** There is no with/without-compensation ranking comparison and no homography quality report (inlier ratio, reprojection error). Object-local 8×8 maps could be compared in box coordinates without any global warp. — *charlie*
- **Limited ranking freedom.** Only 344 stable pairs and 160 spaced slots fed the 100-frame selection, so the chosen set may barely differ from uniform sampling. Report overlap with random/uniform samples. — *charlie*
- **Gradient-step mismatch.** At batch size 2 and 50 epochs, the 200-image run gets twice as many optimizer steps as the 100-image run. A step-matched baseline is needed. — *alfa*
- **Planar-homography assumption.** Low-altitude parallax on people and vehicles violates it, and the gray mask value (114) can itself act as a feature on few-pixel cells. — *alfa*
- **No multiplicity control or pre-specified primary metric** across the six reported metrics, with favourable metrics emphasised selectively. — *bravo*
- **No saliency sanity check (Adebayo et al.) on the paper's own pipeline.** Model-weight randomisation was not run, even though the paper cites that work. — *bravo* (charlie raises it as a suggested fix)
- **Ethics and privacy.** The footage contains identifiable people, yet there is no statement of consent or legal basis and no plan for data release. — *bravo, charlie* (minor; listed here because neither ranks it major)

## Ranking

1. **bravo** — Gives the most rigorous statistical diagnosis of why the result is uninterpretable: noise regime, effective sample size, multiplicity and circularity. It also supplies the most concrete, executable remediation plan (paired/clustered bootstrap, learning curves, matched-hyperparameter arms).
2. **alfa** — Best at exposing the forking-path history of the diagnostic and the asymmetric treatment of noise (vehicle drop vs person gain). It adds the step-count confound no one else saw. It slightly misstates the reference count (nine; the paper lists 8).
3. **charlie** — Provides the clearest novelty analysis and the only critique of the untested motion-compensation contribution. Much of the rest overlaps with the other two, and it ran no prior-art lookup.

## Verdict synthesis

**Reject.** The panel is unanimous (3 × Reject), and the reasons converge rather than conflict. The paper's own limitations paragraph concedes every gap that would be needed to support its title:
- There is no random or uncertainty baseline.
- The optimizers are mismatched.
- There is a single seed with no CIs.
- There is one video.
- The parameters are unablated.

The only XAI-specific evidence is a 10-pair diagnostic that all three reviewers judge circular. What remains supported is that adding 100 labeled same-video frames changed a 100-image YOLO11n's scores, with person up and vehicle down. That is not a contribution about XAI frame selection. The selection's 0-vehicle output and the vehicle regression also count against the method rather than being neutral.

All reviewers note that the candid limitations are a strength. Two of them (bravo, charlie) see a viable resubmission if the authors do two things. The first is to run equal-budget random, uniform-temporal and uncertainty arms with identical training settings over ≥3–5 seeds with bootstrap CIs. The second is to validate the drift score against an independent outcome such as detector errors. Alternatively, the paper could be reframed honestly as a negative or pilot case study with a retitled claim.
