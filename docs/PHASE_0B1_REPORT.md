# Phase 0B.1 verification and planning report

Review date: **2026-12-26**. Project: **AestheticAI**. This report concerns source/permission/technical/storage verification only. It is not an acquisition authorization, a dataset audit certificate or a new experimental result.

## 1. Executive summary

Official sources and small metadata for all four intended datasets were inspected. The owner-identified historical facial-segmentation workspace was located and inspected read-only. Access/release/rights uncertainties and a facial left/right conflict remain explicit. No dataset payload, historical code/results, checkpoint or pretrained weight was acquired/copied into AestheticAI; no install, environment creation, model/GPU execution, training or application implementation occurred. No additional commit/tag/push was made. All 16 experiments remain NOT STARTED.

## 2. Phase status

**CONDITIONAL PASS for Phase 0B.1 verification/planning.** Deliverables are complete, with unresolved acquisition/mapping conditions recorded. This does not pass the complete Phase 0 data/compute gate. Phase 0B.2 and all later work remain NOT AUTHORIZED. Frozen architecture, runtime facial-memory policy, source documents, MITNC-1.0 license and initial release are unchanged.

## 3. Official dataset sources

| Dataset | Primary source and research citation |
| --- | --- |
| DeepFashion original Category and Attribute Prediction | [CUHK benchmark](https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion/AttributePrediction.html), [terms](https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion.html); Liu et al., CVPR 2016, *DeepFashion: Powering Robust Clothes Recognition and Retrieval With Rich Annotations* |
| Polyvore Outfits | [Vasileva author project](https://mariya.fyi/polyvore), [author distribution](https://huggingface.co/datasets/mvasil/polyvore-outfits), [author code](https://github.com/mvasil/fashion-compatibility); Vasileva et al., ECCV 2018, *Learning Type-Aware Embeddings for Fashion Compatibility* |
| LaPa | [official repository](https://github.com/jd-opensource/lapa-dataset), [paper](https://cdn.aaai.org/ojs/6832/6832-13-10061-1-10-20200524.pdf); Yinglu Liu et al., AAAI 2020, *A New Dataset and Boundary-Attention Semantic Segmentation for Face Parsing* |
| CelebAMask-HQ | [official project](https://github.com/switchablenorms/CelebAMask-HQ), [CelebA terms](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html); Lee et al., CVPR 2020, *MaskGAN: Towards Diverse and Interactive Facial Image Manipulation* |

All sources were reviewed on the date above. Ignored local evidence records retrieval timestamps, URLs, available provider hashes and source snapshot hashes. Full source pins and distribution links appear in [DATASET_ACCESS_REGISTER.md](DATASET_ACCESS_REGISTER.md).

## 4. Dataset release verification

DeepFashion is the original 2016 category/attribute benchmark, not DeepFashion2; exact selected archives/version remain unverified. Its inspected 50-name dictionary still needs official archive reconciliation and comparison with later 46-category protocols. Polyvore author metadata is pinned to revision `22cc0c748c293a598e1df561a76abe96273cb76a`; original paper versus current author item totals differ and gated payloads were not inspected. LaPa source is pinned to `c0e269befa162791c8fe05ecf6c250393bd9f9f5` with provider archive metadata dated 2020-10-26. CelebAMask-HQ source is pinned to `3f6c45df5e67130568f9459f24f8d6a5ff836d30` with provider archive metadata dated 2019-05-15. No semantic version is invented for either face archive. Provider hashes are not verified local archive SHA-256 values.

## 5. Licensing comparison

| Dataset | Status for intended role | Finding |
| --- | --- | --- |
| DeepFashion | CONDITIONAL | Noncommercial research; no public redistribution; confirm agreement applicability to unencrypted benchmark |
| Polyvore | CONDITIONAL | CC BY 4.0 language conflicts with academic/nonprofit access restrictions; underlying image ownership disclaimed |
| LaPa | CONDITIONAL | Noncommercial dataset README; repository Apache-style text does not establish image rights or redistribution clearance |
| CelebAMask-HQ | VERIFIED FOR INTENDED ACADEMIC USE | Published terms support internal noncommercial research, including external evaluation; inherited CelebA restrictions remain |

Statuses concern published evidence and compliance, not automatic permission to proceed. No dataset is relicensed under project MITNC-1.0. Public results must omit restricted images, raw annotations and private identities.

## 6. Access requirements

Owner must review DeepFashion's parent agreement and confirm whether institutional-email/form steps apply despite the benchmark's unencrypted release. Polyvore requires owner institutional/research access and clarification of conflicting terms; anonymous gated access failed and was not bypassed. LaPa/Celeb archives are author-linked; no extra registration requirement was stated in the inspected documentation, but account/link access and terms must be checked before an approved download. The DeepFashion official folder could not be reliably enumerated through the connector; no claim of absence follows. No email, request submission or acceptance of an agreement was performed for the owner.

## 7. Annotation format comparison

DeepFashion advertises image/category/attribute/bbox/landmark/partition text annotations; actual full headers, indices and joins await audit. Polyvore lists JSON outfit/item metadata, binary compatibility text, FITB JSON and split Parquet files; current image/Parquet schema remains uninspected. LaPa supplies variable-resolution images, matching semantic masks and 106-landmark text (historical header observations only). Celeb uses per-region binary masks at 512-square indexed by image; official merge order is known, while final overlap/ignore/association policies require review. See [DATASETS.md](DATASETS.md) for limits and technical details.

## 8. Provisional clothing taxonomy mapping

The proposed 15 targets are T-shirt, shirt, blouse, sweater, hoodie, cardigan, blazer, jacket, coat, jeans, trousers, shorts, skirt, dress and jumpsuit. [DATASETS.md](DATASETS.md) maps observed source-name candidates and flags ambiguous merges. Literal source Shirt, Trousers, T-shirt and Sweatshirt must not be fabricated: candidates include Button-Down, Chinos and Tee. A complete 50-row observation/disposition ledger remains private. No actual per-image mapping, class counts, coverage or taxonomy freeze exists.

## 9. Polyvore wardrobe slots

Provisional conceptual roles map upper/lower/one-piece/outerwear/footwear to top/bottom/full_body/outerwear/shoes. Bags/accessories and cardigan/layer require schema review. These are not verified literal Polyvore type IDs/tokens and are separate from DeepFashion's classifier taxonomy. Prefer selected item-disjoint data; inspect actual categories after access approval before approving slots.

## 10. Facial class harmonization

Eleven target labels plus ignore 255 remain approved. Nonsided skin/nose/lip/mouth/hair candidates are documented; unsupported Celeb glasses, ears, hat, jewelry, neck and clothes become ignore candidates rather than background. Historical LaPa uses viewer-left/right while blueprint targets anatomical left/right. The dual-convention table explicitly preserves this unresolved U13 conflict. Source mask review and owner approval must precede freezing side swaps, coverage or overlap handling. Celeb remains external-only, with no metric-driven mapping/model selection.

## 11. Leakage risks

Required later audits cover exact/perceptual duplicates, garment/item identities across official splits, duplicate images under different IDs, face identity/capture overlap and LaPa/Celeb cross-source duplication. No current data are certified leakage-free. Preserve official tasks/splits, split before augmentation, derive class weights/statistics from training and calibration from validation only; generate any new negatives within splits. Test/external data remain locked. None of these datasets establishes joint outfit–makeup relevance; independent assessment remains necessary.

## 12. Historical asset availability

Preparation/leakage/mapping/loss/model/evaluation/recovery utilities, configurations, histories and resource records were found. Three managed configurations support U-Net/ResNet18, DeepLabV3+/ResNet18 and SMP SegFormer/mit_b0 at 256-square, batch 16, 30 epochs and FP16 AMP. RTX 3080 Laptop is recorded; no new GPU probe occurred. Historical source shows weighted CE + 0.25 present-class Dice, ignore 255 and train-derived clipped weights. Pretraining/first-resume provenance, source reuse rights, historical count discrepancies and orientation remain open. All 69 indexed small artifacts matched before/after hashes. See [HISTORICAL_ASSET_REGISTER.md](HISTORICAL_ASSET_REGISTER.md); nothing was ported or reproduced as an AestheticAI result.

## 13. Peak and steady-state storage

Planning allowance: **128 GiB steady / 148 GiB peak additional storage**, including archives, expanded/processed data, manifests, environments, caches, checkpoints, logs, evaluation, future database and contingency. A **50 GiB free floor** requires **198 GiB initially available** for that full peak. Current owner-local disk readings satisfy the inequality; raw before/after readings remain private. Measured metadata and unknown expanded sizes are separated in [STORAGE_PLAN.md](STORAGE_PLAN.md). All project-managed storage remains on the approved volume; no retained-original deletion or old-archive copying is assumed. Reforecast selected files before acquisition.

## 14. Files and validation

Created `DATASET_ACCESS_REGISTER.md`, `HISTORICAL_ASSET_REGISTER.md` and this report. Updated `DATASETS.md`, `STORAGE_PLAN.md`, `HISTORICAL_ENGINEERING.md`, `DECISIONS.md`, `PHASE_STATUS.md`, `PHASE_PLAN.md`, root `AGENTS.md` and `README.md` (11 public documentation files total). Workspace-level local instructions were aligned with the current authorization. Ignored local evidence contains source snapshots/metadata, access failures, category observations, read-only hash index, capacity and validation records. Public documentation contains no raw images/annotations, historical private source/results, student IDs, credentials or unnecessary absolute machine paths.

The existing dependency-free foundation suite passed **22 checks, zero failures/skips**, with required local evidence and 47 public candidate files. Supplemental scope/disclosure checks and results are recorded in [PHASE_STATUS.md](PHASE_STATUS.md) and ignored evidence. Git exclusions/integrity, unchanged reference/retained-source hashes and exact MITNC-1.0 preservation passed. Static success is not dataset/application/GPU readiness. No files are staged, committed or pushed by this phase.

## 15. Blockers, owner actions and Phase 0B.2 recommendation

| Dataset | Acquisition recommendation after separate authorization |
| --- | --- |
| DeepFashion | **Conditional:** confirm agreement/access and exact original-benchmark archive/annotation manifest, compressed/expanded forecast and category/partition audit plan; omit optional high-res unless justified |
| Polyvore | **Hold:** owner obtains gated access and resolves contradictory terms; reconcile selected-release counts/types, inspect file manifest, then approve only item-disjoint representation and required tasks |
| LaPa | **Conditional:** owner accepts noncommercial/source-image obligations and selects archive; acquire only for an approved audit, then resolve orientation/counts before mapping freeze or training |
| CelebAMask-HQ | **Conditional operational approval:** published terms support the intended internal noncommercial role, but separate acquisition authorization, inherited-term acknowledgement, selected archive/headroom and external-only audit protocol are still required |

Cross-cutting actions: approve actual source-derived mappings and cardigan slots after annotations are audited; resolve U13 explicitly; reforecast unknown expanded sizes and maintain 50 GiB free; approve historical reuse separately if desired; preserve independent joint-evaluation limitations. Do not start Phase 0B.2, acquisition, environments, training, GPU tests or another publication automatically. **Stop here and wait for explicit owner authorization.**
