# Dataset technical verification and provisional mappings

Phase 0B.1 review dated 2026-12-26. **At that closeout no dataset was acquired; no new-project annotation, class-distribution or image-quality audit was completed.** Official documentation, small metadata and historical artifacts were inspected. Phase 0B.2 now conditionally authorizes original DeepFashion, LaPa and external-only CelebAMask-HQ acquisition after source/access/storage gates. Polyvore remains a critical-path download hold. Permission/access/release evidence is in [DATASET_ACCESS_REGISTER.md](DATASET_ACCESS_REGISTER.md); historical claims are separate in [HISTORICAL_ASSET_REGISTER.md](HISTORICAL_ASSET_REGISTER.md). All mappings below are PROVISIONAL. No parser, preparation script or architecture change is implemented.

## Benchmark identity and formats

| Dataset | Verified published description | Format evidence / limits |
| --- | --- | --- |
| Original DeepFashion Category and Attribute Prediction | 289,222 images; 50 categories; 1,000 attributes; bounding boxes, landmarks and partitions advertised | Plaintext category dictionary inspected; expected per-image category, attribute, bbox and partition text files require header/index/join audit. Attribute groups include texture, fabric, shape, part and style. Selected image archive resolutions and actual annotation encodings are not verified |
| Vasileva Polyvore Outfits | Item-disjoint and non-disjoint; current author distribution includes Parquet plus JSON/text tasks | Author code uses outfit set IDs, item IDs/indexes and semantic categories; compatibility text has labels and outfit-item tokens; FITB uses JSON. Current Parquet schema, image decoding and exact type IDs remain uninspected behind access gate |
| LaPa | 22,176 images; 18,176 train / 2,000 validation / 2,000 test; 11 classes; 106 landmarks | Official label map verified; historical examples have variable-resolution JPEG images and matching single-channel PNG masks. Landmark text begins with 106 followed by 106 two-coordinate rows. This is historical format observation, not verification of a newly acquired archive |
| CelebAMask-HQ | 30,000 images; 19 classes including background; 512 x 512 masks | Official preprocessing code combines per-region binary PNG masks by image index. Original image geometry/joins require actual release audit; historical high-resolution image/mask observations do not establish a newly verified release |

DeepFashion's commonly reported 209,222/40,000/40,000 released split is documented in later literature, including [CVPR 2019 supplemental material](https://openaccess.thecvf.com/content_CVPR_2019/supplemental/Yu_Layout-Graph_Reasoning_for_CVPR_2019_supplemental.pdf), which uses 46 categories. It is not an audited split here, nor the different training protocol in the original CVPR 2016 paper. The inspected dictionary declares 50 names. Reconcile 50 versus 46 and the actual partition/category files before selecting a subset. Initial 30–50k classification images and 10–30k positive outfits remain planning ranges, not observed eligible counts.

Polyvore's original paper and current author page disagree on total items (365,054 versus 261,058). Keep release-specific counts separate. Non-disjoint paper counts are 53,306/5,000/10,000 outfits. Disjoint paper counts are 32,140 outfits, 175,485 items and 16,995 training outfits; do not invent separately verified validation/test counts. Do not substitute the older Maryland Polyvore benchmark.

## DeepFashion proposed 15-class mapping

A small `list_category_cloth.txt` dictionary was inspected through connected Drive metadata/text. It declares 50 names with coarse type codes 1/2/3 (20/16/14 rows). Its pointer resolves, but official archive membership and the label encoding must be reconciled after access approval; row order is not an audited class-ID contract. Complete source-name observations and a 50-row candidate/disposition ledger stay in local evidence; no restricted per-image annotations are published.

| Proposed target | Source-name candidates from inspected dictionary | Review before acceptance |
| --- | --- | --- |
| T-shirt | Tee | Jersey/Henley may differ; no source label literally T-shirt |
| shirt | Button-Down; possibly Flannel, Henley | No source label literally Shirt; inspect garments |
| blouse | Blouse; possibly Top | Top is ambiguous; Halter/Tank are not automatically blouse |
| sweater | Sweater; possibly Turtleneck | Neckline alone does not determine garment construction |
| hoodie | Hoodie | Do not invent source Sweatshirt; confirm hood/content |
| cardigan | Cardigan | Category candidate; layer versus outerwear slot remains U06 |
| blazer | Blazer | Confirm boundaries with formal jackets |
| jacket | Jacket; Bomber; possibly Anorak | Parka/Anorak boundaries with coat require review |
| coat | Coat; Peacoat; possibly Parka | Coat has source coarse type 3; do not infer wardrobe slot from coarse type |
| jeans | Jeans | Jeggings/Jodhpurs are ambiguous, not automatic jeans |
| trousers | Chinos; possibly Capris, Culottes, Gauchos | No literal Trousers; Joggers/Leggings need policy; exclude by default pending audit |
| shorts | Shorts; possibly Cutoffs, Sweatshorts | Trunks are not automatically shorts; sample-based boundaries |
| skirt | Skirt; possibly Sarong | Sarong/wrap semantics require review |
| dress | Dress; possibly Nightdress, Shirtdress, Sundress | Legacy category-merging reports do not establish selected-release IDs |
| jumpsuit | Jumpsuit; possibly Romper, Onesie | Short-leg and sleepwear boundaries need an explicit policy |

Default disposition for unmatched or ambiguous sources is **review/exclude**, never forced assignment. Cape, Poncho, Caftan/Kaftan, Kimono, Robe, Coverup and other out-of-taxonomy garments need explicit review. No reviewed sample coverage, per-class counts, class balance or final exclusions exist yet. Shoes/bags/accessories remain manual categories outside this classifier. Original source names and classifier targets are distinct from outfit slots.

DeepFashion images span shop/blog/consumer domains and may repeat garments/views. Original research describes class imbalance, but no current class histogram, corrupted-image rate or quality assessment has been measured. Attributes are not verified warmth, occasion, comfort or material ground truth. Preserve boxes in manifests; determine clipping/coordinate conventions before cropping. Do not assume optional high-resolution data are necessary.

## Polyvore slot proposal (independent taxonomy)

These are conceptual roles, **not verified literal semantic-category tokens or type IDs** from the gated selected release. Author code references `semantic_category`; the category CSV is listed but has not been inspected. Preserve original metadata/type IDs separately.

| Semantic role to verify | Proposed wardrobe slot | Conditions |
| --- | --- | --- |
| Upper-body garments | top | Map reviewed source types; no automatic DeepFashion-ID reuse |
| Lower-body garments | bottom | Verify skirt/trouser subtype coverage |
| One-piece garments | full_body | Alternative to top + bottom, not an extra mandatory slot |
| Outerwear | outerwear | Cardigan/layer decision remains open |
| Footwear | shoes | Manually categorized wardrobe items supported |
| Bags | bag or accessory, pending schema review | Do not invent a frozen slot enum |
| Hats, scarves, eyewear, jewelry and other accessories | Optional accessory / review-exclude | Do not require unsupported types to complete an outfit |

Prioritize item-disjoint data. Verify outfit-to-item/image joins, item uniqueness, category coverage, duplicate images under different IDs and real disjointness. Positive outfits do not establish every individual pair's compatibility. Preserve official compatibility and fill-in-the-blank tasks, including negative labels, rather than regenerating test negatives. Any new negatives must be type-preserving and split-local with recorded seeds/ratios; fit calibration on validation only. Never unpickle an untrusted typespace file merely to inspect it. Image availability and broken external URLs remain unmeasured; a public file listing is not proof of usable images.

## Facial schema and unresolved left/right convention

The approved blueprint target remains anatomical/unmirrored: 0 background, 1 skin, 2 left eyebrow, 3 right eyebrow, 4 left eye, 5 right eye, 6 nose, 7 upper lip, 8 inner mouth, 9 lower lip, 10 hair; **255 is project ignore**, not a semantic class. The [official LaPa label map](https://github.com/jd-opensource/lapa-dataset/blob/c0e269befa162791c8fe05ecf6c250393bd9f9f5/labelmap.txt) supplies the same numeric names, but does not establish anatomical versus image/viewer left.

**U13: historical reports/configuration interpret LaPa 2/4 as image/viewer-left and 3/5 as image/viewer-right.** This conflicts with the blueprint's anatomical target. Historical empirical notes were read, not rerun. Names alone do not resolve viewpoint. The blueprint is unchanged; no mapping is frozen. A separately authorized original-mask orientation review, including asymmetric unmirrored samples and independent source verification, must precede adoption. If anatomical targets are retained and historical interpretation is confirmed, LaPa's paired source IDs need swapping. No evidence yet establishes that decision for this project.

### Provisional source-to-target harmonization

The two columns expose the competing conventions; they are alternatives, not implemented mappings. The anatomical column assumes CelebAMask-HQ l/r suffixes are anatomical, as documented by historical engineering, and requires independent confirmation. Preserve source-native masks and mapping version.

| Source region | Blueprint anatomical target candidate | Historical viewer-based target (reference only) |
| --- | --- | --- |
| LaPa 0 / Celeb background | 0 | 0 |
| LaPa 1 / Celeb skin | 1 | 1 |
| LaPa 2 left brow | 3 if historical viewpoint confirmed; otherwise unresolved | 2 |
| LaPa 3 right brow | 2 if historical viewpoint confirmed; otherwise unresolved | 3 |
| LaPa 4 left eye | 5 if historical viewpoint confirmed; otherwise unresolved | 4 |
| LaPa 5 right eye | 4 if historical viewpoint confirmed; otherwise unresolved | 5 |
| Celeb l_brow / r_brow | 2 / 3, pending confirmation | 3 / 2 |
| Celeb l_eye / r_eye | 4 / 5, pending confirmation | 5 / 4 |
| LaPa 6 / Celeb nose | 6 | 6 |
| LaPa 7 / Celeb u_lip | 7 | 7 |
| LaPa 8 / Celeb mouth | 8 | 8 |
| LaPa 9 / Celeb l_lip | 9 | 9 |
| LaPa 10 / Celeb hair | 10 | 10 |
| Celeb eye_g, l_ear, r_ear, hat, ear_r, neck_l, neck, cloth | 255 | 255 |
| Unknown/ambiguous/conflicting supervision | 255 pending coverage policy | 255 |

Unsupported anatomy, glasses, clothes and occluders must not become scored background. Define whether unsupported occluding masks override other scored classes, how overlaps are resolved, and when uncovered pixels are genuinely background. A missing per-part mask may mean an absent region; distinguish that from incomplete/corrupt annotations. Report ignored support and supported-class metrics, not a misleading all-pixel score.

The [official Celeb mask-combining reference](https://github.com/switchablenorms/CelebAMask-HQ/blob/3f6c45df5e67130568f9459f24f8d6a5ff836d30/face_parsing/Data_preprocessing/g_mask.py) visits `skin,nose,eye_g,l_eye,r_eye,l_brow,r_brow,l_ear,r_ear,mouth,u_lip,l_lip,hair,hat,ear_r,neck_l,neck,cloth` with later masks overwriting earlier ones. Source numeric IDs depend on that construction; do not assume a third-party 19-class numbering. Image index k selects mask folder k // 2000 and five-digit filename k plus suffix; verify associations against the selected archive and mapping text. Native masks are 512-square. If resizing labels, use nearest-neighbor only; do not interpolate class IDs. No preprocessing implemented here.

LaPa images are variable-resolution, not uniformly 473-square: 473-square is a paper network input, historical runs use 256-square and 384-square is a proposed candidate. Historical header observations include differing portrait sizes and matching image/mask geometry; no new release's dimensions have been audited. The historical 15,912 cleaned training cohort is not an official or new-project count. Historical 18,168 versus official/paper 18,176 training also remains a separate discrepancy.

## Integrity, leakage and evidence gate

After explicit acquisition approval: select release/files and permissions; record archive and file hashes; verify decode/joins/unique IDs, mask dtype/range/shape, boxes/landmarks, image orientation and class counts; review ambiguous examples; register exclusions through manifests without changing raw files; obtain mapping approval. Split before augmentation. Record dataset/release/source, permission reference, relative IDs, schema/mapping version, group/split IDs, exclusion reasons and deterministic subset hashes. Restricted annotations, face identifiers and photos must remain private even in manifests.

Audit exact and perceptual duplicates within/between splits, garment/item identity, repeated photographs under new IDs and face identities/capture groups where available. Human review of near-duplicate thresholds is required; missing identity metadata leaves residual risk. Preserve official splits unless an evidence-backed revision is approved. Fit statistics/class weights on training only; select/calibrate on validation; lock tests before comparisons. CelebAMask-HQ is external only: no training, selection, calibration, hyperparameter tuning or metric-driven mapping changes. Audit LaPa/Celeb overlap before external evaluation and report limitations. Historical combined-source training is not an approved design here.

None of these four datasets supplies comprehensive joint outfit–makeup relevance labels. Independent approved ratings are needed for perceived-superiority claims; deterministic scenarios establish functional constraints only. All 16 current experiments remain NOT STARTED. Current Phase 0B.2 permits only conditional acquisition, archive safety/integrity and preliminary file inventory; no dataset auditing, preparation, taxonomy freeze, harmonization or new splits. Anatomical sides are intended canonical semantics pending actual-mask verification. Phase 0B.3 requires separate approval.
