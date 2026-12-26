# Dataset access and audit register

As of 2026-12-26, **none of the four datasets is present in the inspected workspace**. No download, annotation audit, integrity verification, license review or permission grant was performed. Access/permission outside the inspected scope is unknown, not denied and not assumed. Historical LaPa usage does not establish present access or reuse permission. Expected formats below come from the supplied blueprint and are audit expectations, not verified release schemas.

| Dataset | Intended role | Acquisition in this workspace | Permission evidence | Exact release/checksums |
| --- | --- | --- | --- | --- |
| DeepFashion Category and Attribute Prediction | Clothing classifier comparison | NOT ACQUIRED | UNVERIFIED; no terms/access evidence | UNKNOWN / NOT VERIFIED |
| Polyvore Outfits | Independent compatibility learning | NOT ACQUIRED | UNVERIFIED; image/source restrictions need review | UNKNOWN / NOT VERIFIED |
| LaPa | Primary train/validation/in-domain facial test | NOT ACQUIRED | UNVERIFIED for current thesis | UNKNOWN / NOT VERIFIED |
| CelebAMask-HQ | Harmonized external generalization evaluation only | NOT ACQUIRED | UNVERIFIED, including upstream image terms | UNKNOWN / NOT VERIFIED |

## DeepFashion Category and Attribute Prediction

**Purpose:** compare MobileNetV3-Large and EfficientNet-B0 on an audited subset. Initial 30–50k images is a planning range only; actual eligible counts are unknown.

**Expected annotations:** image paths/IDs with category names/IDs and attribute annotations, possible boxes and release-defined split lists. Validate actual delimiters, headers, indexing, path case and image/annotation joins; do not publish a concrete parser schema before inspection.

**Required taxonomy:** proposed 15 clothing classes (T-shirt, shirt, blouse, sweater, hoodie, cardigan, blazer, jacket, coat, jeans, trousers, shorts, skirt, dress, jumpsuit). This is a target proposal, **not an audited mapping**. The blueprint's candidate source labels and review/exclude list are examples, not verified category names. Inspect actual annotations and representative/ambiguous images, record exclusions, then obtain approval before freezing a versioned mapping. Shoes/accessories are manually categorized; no invented classifier coverage.

**Split strategy:** inspect official partitions and garment identity metadata, group the same item/identity where available, audit exact/perceptual duplicates across splits, and document deviations before adopting any revised split. Split before augmentation; select on validation only; lock test IDs and deterministic subsets.

**Known limitations:** source-to-target ambiguity, class imbalance, backgrounds/domain differences from personal wardrobe photos, imperfect identity metadata and near duplicates. Attribute labels do not establish warmth/formality/comfort ground truth. No acquired records or distributions have been verified.

**Required integrity/access checks:** confirm release/source and research use terms, download authorization and redistribution restrictions; checksum archives and individual files as appropriate; detect corruption, missing/extra image records, invalid labels/boxes, repeated paths/IDs and conflicting labels; review class counts and audit proposed mapping with samples. Acquisition and permission status remain as in the register.

## Polyvore Outfits

**Purpose:** learn independent visual compatibility and evaluate ranking/classification. Initial 10–30k positive outfits and 20–30 compatibility epochs are provisional planning ranges, not observed counts or authorization.

**Expected annotations:** outfit records linking item/image IDs, categories/types, split membership, and possibly provided compatibility/FITB tasks. Verify actual JSON/text structure, unavailable image links, duplicate IDs and type semantics for the acquired release.

**Required taxonomy:** audited type IDs mapped to valid outfit slots; independent support for manually categorized shoes/bags/accessories. Classifier labels and Polyvore types are different spaces. The cardigan `layer`/outerwear issue must be reviewed before freezing a slot schema.

**Split strategy:** prefer verified item-disjoint splits; audit set intersections explicitly. Generate category-preserving negatives independently within each split. Do not sample negative components across split boundaries. Record seeds, negative ratios and provenance; lock evaluation tasks before model fitting/calibration.

**Known limitations:** curated fashion sets differ from real wardrobe photographs; image availability and usage rights may be incomplete; repeated item identities can leak; synthetic negatives are not comprehensive human compatibility labels. Pairwise compatibility is not complete outfit–makeup ground truth.

**Required integrity/access checks:** exact release and terms for metadata/images; positive set/image joins, type counts, item ID uniqueness, missing/invalid records, disjointness and duplicate images; reproducible negatives and FITB task construction; detect invalid slots. Acquisition and permission remain unverified/not acquired.

## LaPa

**Purpose:** sole primary training supervision, validation and in-domain locked testing for the three facial parsers. Initial 15–25k total face images is a planning range; **15,912 clean training images is historical evidence only**, not a verified current subset.

**Expected annotations:** face images, integer semantic masks and landmark annotations where provided, with release-defined splits. Confirm actual file organization, channel interpretation, mask size/alignment and whether anatomical left/right agrees with the established target schema.

**Required target schema:** 0 background; 1 skin; 2 left eyebrow; 3 right eyebrow; 4 left eye; 5 right eye; 6 nose; 7 upper lip; 8 inner mouth; 9 lower lip; 10 hair; ignore 255. Verify source IDs instead of assuming they match. Landmark-derived lipstick/blush/eyeshadow regions are separate from annotated semantics.

**Split strategy:** audit official train/validation/test partitions, identity information if available, exact/perceptual overlap and subject/capture grouping. Preserve official splits unless an evidence-backed revision is approved. Record excluded corrupted/ambiguous data in derived manifests; never edit originals. Freeze clean subset hashes before comparable training.

**Known limitations:** lip-boundary ambiguity, hair/occlusion and anatomical orientation errors, duplicate images/identities, historical cleaning decisions that have not been recovered. Historical checkpoints/loss weights/clean lists are not authorized or present.

**Required integrity/access checks:** permission/release evidence, checksum/decoding, mask dtype/values including 255, one-to-one joins, matching dimensions/landmarks, per-class counts, sparse/missing labels, orientation and duplicate/conflicting supervision audit. No verification has yet occurred.

## CelebAMask-HQ

**Purpose:** external generalization evaluation with harmonized labels. No training, fine-tuning, hyperparameter tuning, padding selection or winner selection on this dataset.

**Expected annotations:** high-quality face images with semantic-region mask files and image/identity index metadata. Confirm actual release's per-region encoding and merge order. Do not assume its schema equals LaPa.

**Required taxonomy:** map supported source regions into the established 11-class schema using an explicit versioned harmonization plan. Ambiguous, absent or incompatible supervision needs a documented ignore/coverage policy; do not invent or merge conflicting labels. Report supported classes and ignored pixels in every external metric.

**Split strategy:** define a locked external evaluation cohort and exclude overlap with LaPa at exact/perceptual and available identity levels. If overlap metadata is incomplete, disclose residual risk. Resolve mapping from annotations/specifications, not by optimizing external model metrics. Do not mix external examples into LaPa training.

**Known limitations:** dataset-domain shifts, region definitions and annotation boundaries differ; missing/overlapping per-region labels can bias metrics; external images may share identities/content with primary data. Human image terms and privacy obligations still apply to research.

**Required integrity/access checks:** release/upstream image terms, checksums, valid region filenames/IDs, image/mask joins, merge conflicts, missing parts, dimensions, label harmonization review and cross-dataset duplicate audit. Acquisition and usage permission remain unverified.

## Common provenance and leakage policy

Future raw and processed data bodies live in ignored locations (or an approved external disk), while small reviewed manifests/schemas remain trackable. Raw data is immutable. A manifest should record dataset/release, source, permission evidence reference, relative file IDs, checksums, annotation schema/mapping version, split/group IDs, exclusions/reasons and deterministic subset seed/hash. Do not include private facial material or participant identifiers in public manifests. Release licensing may also restrict redistribution of metadata; review before staging.

Audit before augmentation. Fit preprocessing statistics/calibration/weights on training/validation as specified, never locked test/external sets. Quarantine exclusions through manifests rather than moving/deleting originals. Near-duplicate thresholds need sampled human review because historical duplicate detection failed; exact equality alone is insufficient. Record audit limitations rather than asserting leakage-free data without evidence.

The four datasets provide no comprehensive joint outfit–makeup relevance labels. Later deterministic scenarios test constraints; independent voluntary ratings are needed for perceived suitability claims. See [EXPERIMENTS.md](EXPERIMENTS.md).

## Phase 0B readiness work only after approval

The approved closeout places datasets on the owner-approved volume with repository-relative raw/processed directories. Exact roots/disk readings remain local. See [STORAGE_PLAN.md](STORAGE_PLAN.md). Verify releases/access terms and archive/extraction/derived/checkpoint headroom before acquisition. After Phase 0B.1 approval only, acquire authorized material, preserve hashes and audit mappings/splits. No permission, manifest or mapping is verified by relocation/publication.
