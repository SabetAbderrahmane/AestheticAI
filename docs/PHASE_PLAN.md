# Development phases and approval gates

Source: blueprint §9 and the academic document's six-stage schedule. Seven engineering phases map to those academic stages. Phase 0A is complete and Phase 0B.1 conditional pass is accepted. Phase 0B.2 controlled acquisition is conditionally authorized for three datasets; Polyvore remains on hold. Each later subphase/phase needs explicit owner approval; training, fine-tuning, GPU benchmarks and smoke tests are always manually initiated by the owner. A deliverable named below is planned unless [PHASE_STATUS.md](PHASE_STATUS.md) says otherwise.

The blueprint proposes 12 weeks: Phase 0 0.5, Phase 1 1.5, Phase 2 2, Phase 3 2, Phase 4 2.5, Phase 5 1.5 and Phase 6 2. Their sum is 12. The older timeline figure allocates these differently (U02 in DECISIONS). No calendar/deadline is frozen; follow the official university schedule when supplied. The blueprint suggests about 80% research/models/rendering/writing and 20% application engineering. Dataset delays extend the readiness gate rather than justify skipping it.

## Phase 0 — Foundation and datasets

Academic Stage 1. Objective: establish architecture, provenance, data access and measured readiness before full model training. Dependencies: authoritative sources, owner phase authorization and verified dataset access for data-dependent work. Deliverables: the four subphase outputs below. Acceptance: all subphase gates reviewed, leakage controls and permissions recorded, and manual readiness evidence approved. Prohibited: full training before the complete Phase 0 gate, assumed permission, invented throughput or application features outside an authorized foundation scope.

### Phase 0A — Repository foundation

- **Objectives:** read both sources; inventory workspace/environment; preserve historical knowledge; establish minimal monorepo, technical contracts and persistent governance.
- **Deliverables:** root governance/hygiene files; all 11 requested technical documents; source/environment/workspace evidence; acceptance checklist and report; local Git initialization.
- **Dependencies:** sources available; Phase 0A instruction. No runtime dependency installation required.
- **Acceptance:** all user criteria in PHASE_STATUS are satisfied or explicitly conditional; sources unchanged; ignore rules verified; no implementation, downloads or training. Unresolved source discrepancies are recorded without correction.
- **Prohibited premature activities:** Phase 0B acquisition/audit code, Phase 0C training infrastructure, smoke tests, migrations, endpoints, framework scaffolding, remote pushes and global installs.

### Phase 0B — Dataset acquisition and audit

**0B.1 — verification/planning:** inspect original sources and small metadata; record permissions/access/release uncertainties, provisional mappings, scoped read-only historical availability and steady/peak storage. No complete datasets, historical copying/execution, installs, environments, model weights, GPU tests, training or additional commits/pushes. This authorized subphase concludes with the report and a stop for review.

**0B.2 — controlled acquisition, CONDITIONALLY AUTHORIZED:** original DeepFashion Category and Attribute Prediction, LaPa and external-only CelebAMask-HQ only, after dataset-specific terms/access and selected-file storage checks. Hash/test archives, reject unsafe paths/unexpected executable content, extract native contents into isolated ignored raw directories and record completeness/preliminary inventory. Polyvore download and historical copying remain prohibited. Publish the approved documentation closeout once; preserve the foundation tag. No dataset auditing, cleaning/balancing, preprocessing, harmonization, new splits, mapping freeze, installs/environments, weights or training.

**0B.3 — dataset auditing/preprocessing, NOT AUTHORIZED:** later review actual annotations/images/splits, orientation, overlap and mapping proposals within a separately approved scope. Acquisition is not data-quality/leakage certification or complete readiness approval. Polyvore is a critical-path dependency until owner access/terms and later acquisition approval are obtained.

- **Objectives:** establish legal/research access, exact releases, reproducible inventory, annotation validity and leakage-safe candidate splits.
- **Deliverables:** access/terms evidence, disk-placement plan, immutable raw checksums, dataset manifests/schema definitions, corruption/duplicate and identity/item overlap reports, class distributions, inspected DeepFashion mapping proposal and harmonized face label specification. Future `audit_datasets.py` and `prepare_{deepfashion,polyvore,lapa,celebamask}.py` belong here, after authorization.
- **Dependencies:** approved 0A; explicit 0B approval; release access and sufficient storage. Ownership/permissions must precede acquisition. Actual download sizes remain unknown.
- **Acceptance:** no unapproved redistribution; hashes and file/annotation joins verified; official splits respected/audited; cross-dataset overlap addressed; deterministic subset definitions reviewed; mapping uncertainties resolved by evidence and owner review.
- **Prohibited premature activities:** training, pretrained checkpoint reuse/download without authorization, GPU testing, raw-file rewriting, silently freezing the 15-class mapping, tuning on test data, implementing recommendation/application modules.

### Phase 0C — Training infrastructure

- **Objectives:** prepare reproducible manual-run research infrastructure and the narrowly reviewed runtime foundation required by the complete Phase 0 gate.
- **Deliverables:** project-local environment/manifests and version locking after compatibility review, configs, deterministic loaders/preprocessing, metrics and artifact schema, atomic checkpoints/resume, AMP non-finite handling, resource/timing instrumentation and safe manual-run instructions. The original blueprint also places basic backend config, database/auth/ownership foundation, frontend build and optional local database composition in Phase 0; their exact allocation requires an explicit approved 0C scope before implementation.
- **Dependencies:** approved 0B audits/taxonomies and explicit 0C authorization. Inspect current interpreters; do not upgrade globals. Verify historical loss code/class weights before adopting it.
- **Acceptance:** static/unit checks and CPU-only functional checks appropriate to approved scope pass; raw data remains immutable; loaders respect split groups/ignore 255; runs record config/environment/hash/commit; recovery and manual execution instructions reviewed. No training claimed by infrastructure tests.
- **Prohibited premature activities:** automatic training/GPU tests, full runs, test-set optimization, broad application implementation or unreviewed infrastructure dependencies.

### Phase 0D — Compute verification and readiness gate

- **Objectives:** obtain owner-initiated evidence of candidate architecture viability, memory use and throughput, then approve a realistic compute plan.
- **Deliverables:** manual smoke/benchmark evidence for all candidate architectures and data pipelines; CPU/CUDA, database, auth/ownership and frontend-build gate evidence from the approved foundation scope; batch/resolution measurements, revised compute/storage plan and signed readiness review.
- **Dependencies:** explicit 0D authorization, 0C infrastructure and approved data access. The owner starts every GPU/smoke run manually. Historical measurements do not satisfy this gate.
- **Acceptance:** measured active/wall timing, throughput, allocated/reserved/device VRAM, process RSS/committed RAM and thermal stability; loss/gradient finiteness, checkpoint recovery, no leakage and no secrets/raw data in Git. Final resolution remains subject to later controlled validation comparisons; approve feasible candidates and budgets, not invented final winners.
- **Prohibited premature activities:** unattended agent-started runs, complete 30-epoch training, treating `cuda.is_available()` as a compute readiness test, advancing to Phase 1 without approval.

## Phase 1 — Wardrobe and classification

Academic Stage 2; provisional 1.5 weeks.

- **Objectives:** compare both classifiers; implement corrected wardrobe upload, private storage, foreground colors and CRUD.
- **Deliverables:** clothing configs/training/evaluation, selected classifier manifest, backend wardrobe/inference/color services, wardrobe UI and ownership validation. Learning curves, confusion matrices, per-class metrics, model size/latency and consented examples.
- **Dependencies:** complete Phase 0 readiness gate and explicit Phase 1 approval; audited DeepFashion mapping and datasets.
- **Acceptance:** owner-run smoke evidence; comparable full runs share splits/protocol; validation selection is reproducible; colors tested against independently checked palettes; category correction and private-image ownership work. Independent compatibility embeddings remain versioned and are completed with the Phase 3 model; do not substitute classifier features to close this dependency.
- **Prohibited premature activities:** automatic full training, test-driven winner selection, joint-system claims, historical checkpoint reuse or later-phase features used to mask incomplete classification evidence.

## Phase 2 — Face parsing and virtual try-on

Academic Stage 2; provisional 2 weeks.

- **Objectives:** compare three parsers; implement crop transforms, landmark cosmetic masks, manual/automatic capture, texture-preserving rendering and cache.
- **Deliverables:** segmentation protocols/configs, selected parser/model card, aligned masks, camera/capture/render UI, memory-only face service/cache; mIoU/Dice/per-class tables, cosmetic region figures and cache evidence.
- **Dependencies:** explicit Phase 2 approval and Phase 0; audited LaPa/external label harmonization; owner-run controlled resolution trials. Wardrobe work must remain stable if development overlaps by later approval.
- **Acceptance:** all three architectures evaluated consistently; checkpoints selected on validation; external evaluation untouched by tuning; asymmetric/rotated/edge/multiple-face cases handled; zero intensity preserves pre-encoding source; changes cause zero segmentation calls; expiry/logout/deletion remove cache data.
- **Prohibited premature activities:** persistent facial artifacts, mirrored server coordinates, mixing conflicting supervision, selecting models on external/test results, automatic GPU execution or claims of makeup quality without independent assessment.

## Phase 3 — Outfit compatibility and context

Academic Stage 2; provisional 2 weeks.

- **Objectives:** train the independent Polyvore compatibility model and implement bounded valid outfit search with context.
- **Deliverables:** versioned independent encoder/projection/type-aware MLP, frozen-vs-fine-tuned comparison, validation calibration, candidate generator/weather adapter and outfit UI; ROC/PR/calibration plots and contextual failure analysis.
- **Dependencies:** explicit Phase 3 approval, item-disjoint audited Polyvore splits, wardrobe items and verified compatibility type mapping. Owner-run training only.
- **Acceptance:** category-preserving split-local negatives; learned vs conventional comparison; calibrated validation scores; owned/available items and valid templates; bounded candidates; timestamped/manual offline weather; explanations match score contributions.
- **Prohibited premature activities:** reuse of classifier as compatibility model, test-fitted calibration, assumed live weather, unknown accessory categories treated as verified, joint-system superiority claims.

## Phase 4 — Joint recommendation and personalization

Academic Stage 3; provisional 2.5 weeks.

- **Objectives:** construct digital catalog, shared joint score, all modes, saved looks and bounded feedback.
- **Deliverables:** deterministic catalog/palettes, harmony/style/context functions, joint services and UI, versioned scenarios, independent and conventional joint baselines, feedback/saved-look integration.
- **Dependencies:** explicit Phase 4 approval; wardrobe/outfit/face outputs from preceding phases; approved component definitions, missingness policy and evaluation protocol.
- **Acceptance:** fixed inputs preserved; constants restored without renormalizing fixed terms; occasion counted once; automatic mode scores pairs; manual overrides and preferences work; saved settings reproducible; both baselines use identical candidate pools/context; no self-generated relevance labels.
- **Prohibited premature activities:** inventing validated weights/participant results, introducing collaborative filtering on sparse history, scoring with a duplicate standalone contextual score or rendering every candidate.

## Phase 5 — Integration, privacy and evaluation

Academic Stages 3–4; provisional 1.5 weeks.

- **Objectives:** harden six integrated modules, execute locked comparisons/ablations and measure consumer hardware performance.
- **Deliverables:** security/integration evidence, manual browser matrix, final experiments/calibration/ablation artifacts, measured p50/p95/mean/std latency and resources, model cards, privacy/failure analysis and CPU/offline demonstration.
- **Dependencies:** explicit Phase 5 approval; stable integrated system; frozen candidate pools/protocol/test sets. Voluntary human evaluation requires applicable approval, consent and recruitment feasibility; it is optional, not assumed.
- **Acceptance:** cross-user authorization, upload limits, no face persistence/logging, proxy/CSRF, cache races/expiry and stale revisions verified; 100 consecutive adjustments show cleanup and zero extra segmentation; locked evaluations traceable to artifacts; measured limitations disclosed.
- **Prohibited premature activities:** test/participant feedback tuning, unsupported perceived-superiority claims, fabricated timings or unattended GPU benchmarks. Without independent ratings, restrict joint conclusions to functional/rule comparisons.

## Phase 6 — Thesis and defense

Academic Stages 5–6; provisional 2 weeks.

- **Objectives:** turn verified evidence into the thesis, documentation and reliable 8–10 minute demonstration.
- **Deliverables:** thesis figures/tables generated from logs, installation/user guide, limitations, demo script, presentation and reproducible local release materials. Demo: upload/correct garment, context/outfits, outfit-to-makeup, capture/adjust without reparse, makeup-to-outfit, automatic pair, save/feedback and honest evidence.
- **Dependencies:** explicit Phase 6 approval; verified Phase 5 evidence and official university schedule/templates.
- **Acceptance:** claims trace to real artifacts; fresh installation and consented demo material; all modes/caching/offline fallback demonstrated; limitations and defense questions documented.
- **Prohibited premature activities:** source-document corrections without approval, invented academic requirements/results, public release/push without authorization or hiding failed/limited experiments.

## Gate record

For each authorized stage: specify → implement within scope → appropriate static/unit validation → owner-initiated smoke/full runs where applicable → verify evidence → owner acceptance → separately authorized commit/tag/release. Suggested future tags from v0.2 are milestones, not tags created in Phase 0A. No transition happens automatically.
