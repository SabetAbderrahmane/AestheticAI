# Experiment registry

Derived from blueprint §7 experiment IDs, §§2–4 model/scoring protocols and §11 artifacts. **Every current-project experiment is NOT STARTED.** No run IDs, checkpoints, measurements, ratings or results exist. Hypotheses are proposals and may be rejected by evidence. Acceptance means a valid completed comparison, not a guaranteed improvement. Final sample sizes, seeds/repeats, effect thresholds, evaluation definitions and resource stop conditions must be registered before execution in an approved later phase.

## Shared controls and artifacts

Split before augmentation. Train on training only, select/tune/calibrate on validation only, and reserve locked test/external sets for the registered evaluation. Keep candidate pools/context/group splits identical across recommendation methods. Start with seed 42; repeat important comparisons when feasible and report single-run limits. Human evaluation requires applicable approval and consent. The owner manually initiates every training/GPU/smoke run; this document authorizes none.

For every run preserve: `config.yaml`, `environment.json`, `dataset_manifest_hash.txt`, `git_commit.txt`, `training_log.csv` when training, `validation_metrics.json`, `test_metrics.json` only for locked evaluation, `per_class_metrics.csv` where relevant, figures, `run_summary.md` and an ignored `best_checkpoint.pt` where training. Include initialization/pretrained provenance, seed, optimizer/LR, augmentation, batch, resolution, duration (wall/active separately), hardware, failures, exclusions and selection rule. Non-training experiments record the equivalent protocol, inputs, versions, raw observations and analysis. Figures/checkpoints/private images are not automatically suitable for Git; reviewed small aggregates/configs are.

| IDs | Experiment family | Status |
| --- | --- | --- |
| EXP-C01, EXP-C02 | Clothing classification and foreground colors | NOT STARTED |
| EXP-S01, EXP-S02, EXP-S03 | Face parsing, external generalization, cosmetic regions | NOT STARTED |
| EXP-O01, EXP-O02, EXP-O03, EXP-O04 | Compatibility, context, encoder training, calibration | NOT STARTED |
| EXP-J01, EXP-J02, EXP-J03 | Joint baselines, ablations, personalization | NOT STARTED |
| EXP-P01, EXP-P02, EXP-P03 | Cache, device/resource, uint8 masks | NOT STARTED |
| EXP-U01 | Optional voluntary suitability/usability study | NOT STARTED |

## EXP-C01 — Lightweight clothing classifiers

- **Research question:** which candidate best balances audited-category recognition and computational cost?
- **Hypothesis:** the two architectures offer different macro-F1/latency tradeoffs; no winner is assumed.
- **Independent variables:** MobileNetV3-Large vs EfficientNet-B0; identical initial 224² inputs, initialization source, augmentation, optimizer and split protocol.
- **Dependent variables:** accuracy, macro precision/recall/F1, per-class scores, confusion matrix, serialized size, latency, memory.
- **Baseline:** MobileNetV3-Large comparison arm; EfficientNet-B0 is the alternate arm, not an established superior model.
- **Dataset:** permission-verified DeepFashion Category/Attribute subset after taxonomy audit; counts unknown.
- **Metrics:** validation macro F1 for predictive selection plus cost; locked test metrics and documented tie/tradeoff rule. Cold and warm latency separate.
- **Required artifacts:** common run bundle, audited class map/split hashes, curves, confusion matrices, selection rationale and failures.
- **Acceptance criteria:** both models trained under comparable approved conditions, reproducible valid metrics, validation-only selection and complete cost/limitations report; no arbitrary accuracy claim.
- **Current status:** NOT STARTED. Dependencies: Phase 0 readiness, dataset permissions/mapping and manual runs.

## EXP-C02 — Foreground-aware color extraction

- **Research question:** does foreground estimation reduce background-contaminated clothing palettes?
- **Hypothesis:** u2netp improves color fidelity on suitable photographs; GrabCut/fallback may be preferable on failures.
- **Independent variables:** u2netp at initial 320², GrabCut max dimension 512, whole-image clustering; fixed color-space/clustering protocol and reviewed images.
- **Dependent variables:** palette discrepancy, foreground/color failures, manual-review frequency, latency and memory.
- **Baseline:** unmasked whole-image CIELAB clustering; GrabCut is a second baseline/fallback.
- **Dataset:** independently verified garment palettes from a later consented/permission-verified subset; none exists yet.
- **Metrics:** preregistered palette matching/Lab-distance and region-quality measures, failure rate and cost; matching rules/thresholds pending.
- **Required artifacts:** reviewed reference protocol, image IDs/provenance, method/config versions, aggregate errors, failure categories and timing breakdown.
- **Acceptance criteria:** same inputs/reference palettes across methods; color clustering alone receives masks; failure/manual-review policy supported by evidence. The 500 ms target remains unmeasured.
- **Current status:** NOT STARTED. No ONNX weights acquired or code executed.

## EXP-S01 — Three facial parsers and resolution

- **Research question:** how do the three parsers compare on in-domain segmentation and cosmetic boundaries within available compute?
- **Hypothesis:** architecture and 256²/384² framing create measurable quality/resource tradeoffs; improvement is not assumed.
- **Independent variables:** U-Net/ResNet-18, DeepLabV3+/ResNet-18, SegFormer-B0; controlled resolution trials with batch changes recorded, not silently confounded.
- **Dependent variables:** mIoU, Dice, per-class IoU/Dice, cosmetic boundary F1, latency, allocated/reserved/device VRAM, process/system RAM and active duration.
- **Baseline:** newly trained U-Net/ResNet-18 at 256²; historical models are engineering context only.
- **Dataset:** clean audited LaPa train/validation/locked in-domain test; no CelebAMask-HQ training.
- **Metrics:** validation mIoU checkpoint selection; report ignored-pixel/absent-class conventions, boundary definitions and test metrics once protocol is locked.
- **Required artifacts:** full bundle, verified weighted CE + 0.25 Dice/class weights/ignore 255, shared crop specification, resource logs and failed attempts.
- **Acceptance criteria:** comparable initial 30-epoch protocols, finite-loss/gradient handling, no test-selected winner, independent evidence for resolution/batch choice and honest budget reforecast.
- **Current status:** NOT STARTED. Higher-resolution experiments are planned, not an instruction to run.

## EXP-S02 — External facial generalization

- **Research question:** how well do LaPa-trained parsers generalize under harmonized external annotations?
- **Hypothesis:** external performance differs from in-domain performance because appearance and labeling differ.
- **Independent variables:** frozen selected/compared LaPa-trained models and evaluation domains; mapping is fixed before metrics, not tuned per result.
- **Dependent variables:** external mIoU/Dice/per-class scores and the in-domain-to-external gap, supported-class coverage and ignored pixels.
- **Baseline:** each model's locked LaPa test result under the same applicable metric definitions.
- **Dataset:** permission-verified, overlap-audited CelebAMask-HQ external cohort and LaPa test.
- **Metrics:** harmonized mIoU/Dice and per-class metrics; report mapping exclusions and residual overlap uncertainty.
- **Required artifacts:** source/target label schema, harmonization version, overlap audit, frozen checkpoint hashes and external evaluation logs.
- **Acceptance criteria:** no external training/tuning/model selection; conflicting labels handled explicitly; valid comparable classes and limitations documented, including negative results.
- **Current status:** NOT STARTED. External mappings and permissions unverified.

## EXP-S03 — Landmark-assisted cosmetic masks

- **Research question:** do semantic and landmark intersections improve usable lipstick/blush/eyeshadow regions?
- **Hypothesis:** region constraints reduce leakage relative to coarse semantic/geometric constructions.
- **Independent variables:** preregistered semantics-only or geometry-only baselines versus combined region rules, crop/padding controls and difficult-pose cases.
- **Dependent variables:** alignment, boundary leakage, texture preservation and failure/recapture frequency.
- **Baseline:** explicitly documented coarse region construction without the combined landmark/semantic restrictions; no false claim that datasets annotate blush/eyeshadow.
- **Dataset:** permission-verified independent region-reference/consented examples plus audited facial samples; references do not yet exist.
- **Metrics:** preregistered region-overlap/boundary measures against independent references, leakage/failure rates and qualitative review; exact criteria pending.
- **Required artifacts:** region/coordinate specification, anatomical orientation and round-trip checks, asymmetric/rotated/edge-clipped cases and approved non-private illustrations.
- **Acceptance criteria:** source-coordinate masks verified, inner mouth/eyes/brows excluded correctly, independent reference assessment and no persistent runtime facial snapshots.
- **Current status:** NOT STARTED.

## EXP-O01 — Learned outfit compatibility

- **Research question:** does independent visual compatibility improve compatible-outfit discrimination/ranking over conventional features?
- **Hypothesis:** type-aware learned pair interactions add information beyond a fixed conventional compatibility baseline.
- **Independent variables:** learned independent EfficientNet-B0/128-D/symmetric type-aware MLP versus a preregistered conventional color/type baseline.
- **Dependent variables:** compatibility classification/ranking quality, latency and invalid combinations.
- **Baseline:** conventional color/type compatibility without learned pair embeddings; precise rule implementation must be locked before comparison.
- **Dataset:** audited Polyvore item-disjoint splits and split-local category-preserving negatives/FITB tasks.
- **Metrics:** ROC-AUC, average precision, FITB accuracy, Recall@K only where genuine relevance labels exist.
- **Required artifacts:** split/item intersections, type mapping, negative-generation seeds, independent checkpoint/projection manifest, ROC/PR plots and errors.
- **Acceptance criteria:** no classifier reuse/leakage; identical tasks across methods; model/negative construction reproducible; claims limited to available labels/domain.
- **Current status:** NOT STARTED.

## EXP-O02 — Context-aware ranking and pruning

- **Research question:** do weather/occasion/preferences improve constraint satisfaction while bounded search retains useful candidates?
- **Hypothesis:** contextual reranking reduces invalid/context-inappropriate outcomes; aggressive pruning may reduce coverage.
- **Independent variables:** standalone visual/color ranking vs context-aware `S_o`, weather availability, wardrobe sizes 20/50/100/200 and candidate/beam limits.
- **Dependent variables:** constraint violations, coverage, ranking consistency, context sensitivity, candidate count and runtime.
- **Baseline:** compatibility/color ranking without context under the same input wardrobe/candidates; compare a wider feasible search on small cases to characterize pruning.
- **Dataset:** deterministic grouped wardrobe/context scenarios with provenance, no acquired scenario set yet.
- **Metrics:** violations, coverage, candidate retention and latency; independent suitability only if independently rated.
- **Required artifacts:** scenario/group hashes, actual/manual weather provenance, active weights, contribution traces, pruning settings and failures.
- **Acceptance criteria:** ownership/availability/valid slots enforced, truthful missing-weather behavior and explanations, runtime bounds disclosed without asserting exhaustive optimality.
- **Current status:** NOT STARTED.

## EXP-O03 — Frozen versus partially fine-tuned encoder

- **Research question:** is partial compatibility-backbone fine-tuning worth the additional resources?
- **Hypothesis:** partial fine-tuning may improve validation quality at higher cost and overfit risk.
- **Independent variables:** frozen independent EfficientNet-B0 versus preregistered partially unfrozen layers; controlled projection/MLP/data protocol.
- **Dependent variables:** validation/test compatibility metrics, convergence, resource use and duration.
- **Baseline:** frozen independent backbone with trained 128-D projection and pairwise MLP.
- **Dataset:** the same audited Polyvore item-disjoint protocol as EXP-O01.
- **Metrics:** ROC-AUC/AP/FITB, validation-to-test gap and cost; repeat/seed limits disclosed.
- **Required artifacts:** layer-freeze specification, parameter counts, initializations, shared splits and learning/resource curves.
- **Acceptance criteria:** changes isolated/documented, validation-only selection, total compatibility compute within reviewed budget or reapproved.
- **Current status:** NOT STARTED.

## EXP-O04 — Validation-only calibration

- **Research question:** does Platt calibration make aggregated visual compatibility more interpretable without using test labels for fitting?
- **Hypothesis:** validation-fitted scaling improves reliability over raw sigmoid scores; the outcome is empirical.
- **Independent variables:** uncalibrated `sigmoid(z)` versus `sigmoid(a z + b)` fitted on validation only.
- **Dependent variables:** calibration error, Brier loss, ranking discrimination and score distribution.
- **Baseline:** same frozen model and aggregate logits with uncalibrated sigmoid.
- **Dataset:** separated Polyvore validation fitting and locked test evaluation records from EXP-O01/O03.
- **Metrics:** Brier score, ECE with preregistered bins, reliability diagrams, ROC-AUC/AP; handle class prevalence explicitly.
- **Required artifacts:** checkpoint/logit hashes, fitting split, calibration coefficients/version, bin definition and calibration plots.
- **Acceptance criteria:** no test fitting, identical comparison logits/tasks, preserved provenance and no claim that heuristic joint weights are learned by calibration.
- **Current status:** NOT STARTED.

## EXP-J01 — Independent, conventional and proposed joint ranking

- **Research question:** does shared joint scoring improve coordinated styling suitability relative to two required baselines?
- **Hypothesis:** the proposed method may improve independently perceived suitability; functional consistency alone cannot establish that claim.
- **Independent variables:** independent recommendations without cross-domain coupling, conventional color-based joint recommendation, proposed seven-component `J`; all three modes.
- **Dependent variables:** constraints/coverage, rank consistency and independently rated suitability/preferences where available.
- **Baseline:** both independent and conventional color-based joint methods with locked definitions, identical candidate pools/context and fixed-input constraints.
- **Dataset:** 100–200 proposed deterministic grouped scenarios; optional independent voluntary ratings under EXP-U01. None prepared.
- **Metrics:** violations/coverage; NDCG@K only with independent graded relevance, Recall@K only with real labels, mean suitability and pairwise preference with uncertainty where rated.
- **Required artifacts:** candidate/scenario/group hashes, method/weight versions, availability/constant handling, randomized rating protocol and raw/aggregate rating provenance if approved.
- **Acceptance criteria:** no labels produced solely by the proposed score; constants restored; occasion once; group-held-out evaluation; independently supported claims or explicit functional-only conclusion.
- **Current status:** NOT STARTED. Missing independent joint ground truth is a methodological blocker.

## EXP-J02 — Joint component ablations

- **Research question:** which joint components contribute to measured suitability and constraints?
- **Hypothesis:** cross-domain harmony/style and context may contribute distinct signals; duplicated occasion must not inflate apparent gains.
- **Independent variables:** preregistered removal of individual terms or defined groups from the full score, with active-weight treatment specified before evaluation.
- **Dependent variables:** changes in independent suitability/ranking, violations, coverage and score consistency.
- **Baseline:** full proposed `J` and the same two EXP-J01 comparison methods where relevant.
- **Dataset:** locked scenario groups/candidates and independent ratings from the shared joint protocol.
- **Metrics:** paired differences/uncertainty, NDCG@K if independently labeled, violation/coverage changes; no self-label relevance metric.
- **Required artifacts:** exact ablation formulas, weight/missingness versions, split hashes and paired result tables.
- **Acceptance criteria:** only registered components change; fixed constants are not treated as missing; weights not tuned against held-out ratings; limited or negative conclusions retained.
- **Current status:** NOT STARTED. Ablation normalization policy remains to be approved.

## EXP-J03 — Content-based personalization

- **Research question:** do explicit preferences and bounded feedback improve individual relevance without unstable repeated-event effects?
- **Hypothesis:** preferences/feedback improve adherence to stated choices; sparse history limits claims.
- **Independent variables:** neutral/no-feedback profile versus explicit profile and deduplicated capped feedback; fixed candidate/context groups.
- **Dependent variables:** preference adherence, exclusions, ranking change, repeat-event stability and independent suitability if rated.
- **Baseline:** same recommender with personalization neutral/disabled under the registered ablation policy.
- **Dataset:** deterministic preference/event scenarios and optionally consented participant profiles; no history exists.
- **Metrics:** exclusion violations, profile-consistent rank changes, idempotence/reversal checks, paired rated suitability only where available.
- **Required artifacts:** profile/version, event sequence, deduplication/cap policy, before/after contributions and anonymized aggregates.
- **Acceptance criteria:** like/favorite/save/dislike effects traceable, unfavorite reversible, views neutral, no repeated-event amplification or neural-weight updates; privacy preserved.
- **Current status:** NOT STARTED.

## EXP-P01 — Cached versus repeated segmentation

- **Research question:** how much work and latency does one-time parsing avoid during makeup adjustments?
- **Hypothesis:** caching reduces repeated segmentation overhead with equivalent region use.
- **Independent variables:** resegment each update versus cache once/render-only for the same snapshot and adjustment sequence.
- **Dependent variables:** segmentation-call counts, end-to-end/render timings, cache bytes and output consistency.
- **Baseline:** repeated parsing of the same permitted snapshot, using the same model/render/encoding settings.
- **Dataset:** consented snapshot sequences under later privacy-approved measurements; no persisted runtime facial corpus.
- **Metrics:** call counts, cold/warm median/p95/mean/std, speedup and memory; instrument preprocessing/parsing/mask/render/encode separately.
- **Required artifacts:** sequence/protocol/model versions, non-private timing/counter logs, memory observations and lifecycle results.
- **Acceptance criteria:** zero additional segmentation per cached adjustment, complete constants/overhead accounting, no privacy persistence, expiry/replacement tests. The blueprint's 14.2 s/1.85 s example is hypothetical only.
- **Current status:** NOT STARTED.

## EXP-P02 — CPU/GPU inference and resources

- **Research question:** which approved device/batch/resolution configurations fit the local machine and latency needs?
- **Hypothesis:** device and batch affect throughput/memory; laptop thermal/sleep behavior can distort wall time.
- **Independent variables:** CPU vs GPU, models, 256² batches 16/32/64, 384² batches 8/16/32 where safe, optional useful 512² batch 8; inference/training contexts kept separate.
- **Dependent variables:** throughput, latency, allocated/reserved/device VRAM, RSS/committed RAM, thermals/clocks and active/wall duration.
- **Baseline:** approved CPU/smallest feasible configuration and historical references clearly separated.
- **Dataset:** approved representative fixed subsets with hashes, not downloaded for Phase 0A.
- **Metrics:** cold/warm median/p95/mean/std, images/s and peak memory; no allocation/device-memory conflation.
- **Required artifacts:** environment/driver/runtime, manual run commands, timing synchronization policy, resource traces, power/sleep context and OOM/failed attempts.
- **Acceptance criteria:** owner manually initiates all runs, no unsafe assumed batch, RAM/thermal stop criteria reviewed, measured budget forecast and CPU/offline feasibility reported.
- **Current status:** NOT STARTED. Availability queries in Phase 0A do not count as this experiment.

## EXP-P03 — Uint8 masks and rendering equivalence

- **Research question:** does uint8 cached alpha reduce memory with acceptable output differences?
- **Hypothesis:** uint8 reduces persistent mask memory, with quantization effects that require measurement.
- **Independent variables:** cached float32 versus uint8 masks, identical source/region/renderer and encoding protocol.
- **Dependent variables:** cache bytes, actual process peak memory, rendering time and pixel/boundary differences.
- **Baseline:** float32 mask cache comparison arm; production candidate is uint8 converted only during rendering.
- **Dataset:** permitted fixed snapshots/regions under memory-only handling; no current examples.
- **Metrics:** explicit array bytes plus RSS/overhead, preregistered pixel-error/perceptual measures and zero-intensity exactness before encoding.
- **Required artifacts:** mask encoding/scaling specification, tolerance approved before comparison, aggregate differences and resource traces.
- **Acceptance criteria:** measured effects/tolerance reported; 6 MiB vs 15 MiB at 1024² identified as arithmetic excluding overhead; quantization not falsely called lossless; no persisted facial masks.
- **Current status:** NOT STARTED.

## EXP-U01 — Optional voluntary suitability and usability

- **Research question:** how do independent volunteers perceive suitability/usability across the three joint methods?
- **Hypothesis:** the proposed method may receive different ratings/preferences; no expected win or statistical power is asserted.
- **Independent variables:** randomized method presentation on matched scenarios; participant/scenario repeated-measures structure preserved.
- **Dependent variables:** suitability ratings, pairwise preference and usability responses under an approved instrument.
- **Baseline:** independent and conventional color-based joint recommendations on identical candidate pools/context.
- **Dataset:** proposed 20–30 volunteers × 10–15 scenarios each if approved/feasible, with consent and independent ratings. Not recruited; no approval or dataset exists.
- **Metrics:** mean/paired suitability, preference rate and uncertainty with participant/scenario dependence; preregister scale, analysis and exclusions. Do not treat repeated ratings as independent users.
- **Required artifacts:** approval/consent protocol, randomized/counterbalanced schedule, anonymous rating instrument, secured raw records and reviewed aggregate analysis/limitations.
- **Acceptance criteria:** voluntary participation, data minimization/withdrawal rules, independent labels, no test-rating tuning and honest uncertainty. If infeasible, mark not conducted and restrict perceived-superiority claims.
- **Current status:** NOT STARTED. Optional study is not a graduation requirement inferred by this repository.

## Interpretation limits

The four named datasets do not provide comprehensive fashion–makeup relevance labels. Protocol A's deterministic scenarios establish functional/rule consistency, not perceived superiority. Protocol B's independent ratings can support only the claims its design/data justify. Keep research metrics, historical engineering numbers, arithmetic illustrations and unmeasured performance targets distinct. No result field has been pre-populated with an expected value.
