# Architecture v0.2 technical baseline

Status: documentation of agreed boundaries and proposed experimental defaults; no modules are implemented. Sources: blueprint §§1–6, 10–11 and the current Phase 0A instruction, indexed in [SOURCES.md](SOURCES.md). The undergraduate contribution is a shared joint fashion–makeup recommendation mechanism. Snapshot caching is a secondary engineering contribution. Performance and superiority are research questions, not current claims.

## System boundary and stack

One Next.js frontend communicates through a same-origin `/api/v1` proxy with one modular FastAPI backend. PostgreSQL holds relational metadata; private local files hold normalized wardrobe photographs and thumbnails. Facial material exists only in a bounded process-local memory cache. Offline data preparation, training and evaluation are separate from online inference.

```mermaid
flowchart TD
    Browser[Next.js TypeScript browser interface] --> Proxy[Same-origin Next.js API proxy]
    Proxy --> API[FastAPI authentication validation ownership]
    API --> Wardrobe[Wardrobe and color services]
    API --> Rank[Outfit makeup joint ranking and feedback]
    API --> Face[Face sessions masks and rendering]
    Wardrobe --> Models[Selected classifier and independent compatibility encoder]
    Rank --> Models
    Face --> Parser[Selected parser and MediaPipe]
    Wardrobe --> Files[Private wardrobe filesystem]
    Wardrobe --> DB[(PostgreSQL)]
    Rank --> DB
    Face --> Metadata[Face session metadata only]
    Metadata --> DB
    Face --> Cache[Memory-only TTL LRU cache]
    Offline[Manual offline research workflow] -. versioned approved exports .-> Models
    Offline -. versioned approved exports .-> Parser
```

| Layer | Baseline and responsibility |
| --- | --- |
| Frontend | Next.js App Router, TypeScript, Tailwind; React state/Context; manually typed API client. Dashboard, wardrobe, styling, makeup, camera/try-on, saved looks and preferences/privacy. |
| API and persistence | FastAPI/Pydantic validation, domain services, repositories, SQLAlchemy 2.x and Alembic over PostgreSQL. No migrations in Phase 0A. |
| Learned inference | PyTorch/Torchvision; segmentation-models-pytorch and Transformers for candidate parsers. Share preprocessing/model definitions through a future local `styling_ml` package. |
| Image/geometry | OpenCV/NumPy, MediaPipe detection/landmarks; ONNX Runtime CPU for u2netp color foreground estimation. |
| Storage and cache | Private wardrobe filesystem; thread-safe byte-budgeted absolute TTL/LRU memory cache for facial data. |
| Verification, later phases | Pytest, targeted frontend unit tests and documented manual browser acceptance. No mandatory Playwright or generated OpenAPI client. A single lightweight CI workflow is a later blueprint option, not a Phase 0A deliverable. |

No microservices, Kubernetes, Kafka, Redis, Celery, vector database, diffusion models or LLM recommender. No commercial cosmetic inventory, identity recognition or inference of race, ethnicity, gender or attractiveness.

## Six domain responsibilities

1. **Wardrobe:** validate uploads, normalize photographs, classify, compute independent compatibility embeddings and foreground colors, flag unreliable predictions and accept user corrections. Manage availability and user attributes.
2. **Outfit recommendation:** generate valid combinations from available owned garments, score visual compatibility and color harmony, then apply weather, occasion and preferences with truthful explanations.
3. **Makeup recommendation:** maintain reproducible digital shades and coordinated palettes; support lipstick, blush, eyeshadow and manual overrides using harmony, styles, occasion and preferences.
4. **Facial segmentation and try-on:** process consented snapshots once, align semantic/landmark regions in source coordinates, cache masks and render changes from the original.
5. **Joint recommendation:** use one shared score and its component definitions for all three modes. Automatic mode searches outfit–palette pairs.
6. **Personalization/feedback:** derive a bounded content-based profile from explicit preferences and deduplicated events; preserve saved look settings. Feedback changes ranking, not neural weights.

## Model boundaries and wardrobe flow

Six trainable candidates span three tasks: two clothing classifiers, three face parsers and one independent compatibility model. Production loads selected models, not every research candidate. Foreground estimation and landmarks are enabling models with separately approved provenance and terms.

```mermaid
flowchart LR
    Upload[Owned garment upload] --> Normalize[Validate decode orient resize strip EXIF]
    Normalize --> Classify[Unmasked classifier input]
    Normalize --> Embed[Unmasked independent compatibility input]
    Normalize --> Foreground[u2netp or GrabCut foreground]
    Foreground --> Colors[CIELAB clustering only]
    Classify --> Review[User confirmation and corrections]
    Embed --> Review
    Colors --> Review
    Review --> Persist[Private files and relational transaction]
```

Clothing: compare MobileNetV3-Large and EfficientNet-B0 at initial 224 × 224, ImageNet initialization, identical splits/augmentation, AdamW and an initial 30-epoch protocol. Select using validation macro F1 and computational efficiency. The 15 target labels are provisional: T-shirt, shirt, blouse, sweater, hoodie, cardigan, blazer, jacket, coat, jeans, trousers, shorts, skirt, dress and jumpsuit. Actual DeepFashion annotation auditing precedes any frozen mapping. Shoes, bags and supported accessories are manually categorized and have independent compatibility embeddings.

Foreground: primary candidate u2netp ONNX Runtime CPU at 320 × 320; compare GrabCut (maximum dimension 512) and whole-image clustering. Cluster foreground pixels in CIELAB into 3–5 colors; store HEX, Lab, proportions and rank. Failed/implausible masks or low color confidence must trigger a conservative fallback and manual review. Neither classifier nor compatibility input is foreground-masked. The initial 500 ms foreground budget is unmeasured. Style, material and availability are user-managed; warmth, season and formality start as correctable rules, not learned physiological judgments. Additional schema fields for all such attributes remain a later contract question (U06).

Normalize and validate before writing; enforce file signatures, decoded dimensions and the initial 10 MB upload cap. On failure, roll back metadata and compensate orphaned wardrobe files. The confirmation screen is a user experience step; exact pending/ready persistence states remain to be specified before implementation.

## Independent outfit compatibility and context

Use an independent ImageNet-pretrained EfficientNet-B0 candidate, normalized 128-dimensional projection and garment types. A symmetric type-aware pairwise MLP produces logits; aggregate pair logits, then fit Platt calibration `V = sigmoid(a z + b)` on validation data only. Freeze the backbone initially and compare partial fine-tuning. Train with BCE and category-preserving negatives generated within item-disjoint splits. Do not reuse the wardrobe classifier weights as the compatibility encoder. A one-item outfit needs an explicitly reviewed neutral compatibility policy; do not invent one in Phase 0A.

Templates include top + bottom, or dress/jumpsuit, with optional outerwear/shoes; cold-weather candidates add warm outerwear. Enforce ownership, availability and valid slots before scoring. Cardigan `layer` versus template `outerwear` terminology is unresolved (U06). Initial bounds: 30 items per slot, beam width 50, at most 300 completed outfits, top 20–50 passed to joint ranking. These are pruning defaults to benchmark, not guarantees of exact global optimality.

Standalone outfit scoring, kept separate from joint scoring:

```text
S_o = 0.35 V + 0.20 C + 0.20 W + 0.15 E + 0.10 P
```

`V` is calibrated visual compatibility, `C` intrinsic outfit color harmony, `W` weather suitability, `E` occasion suitability and `P` personalization. Report ROC-AUC/AP and calibration Brier score, ECE and reliability plots. Define calibration binning and aggregation in the later experiment protocol before execution.

Weather is live provider data (initial Open-Meteo candidate, terms unverified), a recent timestamped cached observation, or explicit manual temperature/conditions. Never fabricate conditions. If unavailable, request manual input or omit weather and report renormalized active weights. Warmth heuristics are not medical/physiological comfort predictions. Weather cache age policy remains unapproved.

## Digital makeup and content-based personalization

Provisional catalog: 24 lipstick colors × 3 intensities = 72 variants, 12 blush × 3 = 36, 24 eyeshadow × 3 = 72, for 180 digital variants. Generate 100–200 valid coordinated palettes. Store region, HEX/RGB/Lab, intensity, style/occasion tags, color family, catalog version and finish approximation. Supported style candidates: natural, minimalist, soft glam, formal, evening, bold and creative. These are digital shades, not calibrated claims about physical cosmetic products.

Harmony features use circular hue distance, saturation, lightness contrast, Lab distance, neutral handling, analogous/complementary/monochromatic relationships and weighted garment color areas. Near-neutral colors must not be judged by hue alone. Exact feature functions are proposed and require validation; no fabricated fitted coefficients.

Preferences include preferred/excluded colors, style, intensity, formality and garment preferences. Proposed feedback increments: like +2, favorite +3, save +3, dislike −3; removing a favorite reverses its contribution; viewing is neutral; manual override is weak evidence. Deduplicate and cap updates. Event idempotency, decay/caps and aggregation remain protocol details to settle later. Do not introduce collaborative filtering with sparse history.

## Unified joint recommendation

Preserve v0.2 §4.2 exactly at the formulation level:

```text
Q_o = 0.65 V + 0.35 C_o
Q_m = C_m
J(O,M | X,U) = 0.25 Q_o + 0.10 Q_m + 0.25 H + 0.10 A
               + 0.10 W + 0.10 E + 0.10 P
```

All components lie in [0,1]. `C_o` is intrinsic outfit color quality and `C_m` intrinsic makeup coherence. `H` measures cross-domain color harmony; `A` measures intrinsic outfit–makeup style alignment **without occasion**. `W` is weather suitability, `E` joint occasion suitability and `P` the shared personalization contribution. Occasion and personal preferences enter once; neither belongs inside `Q_o`, `Q_m`, `H` or `A`. Do not insert `S_o` into `J`, because that would double-count context/preferences. All numerical weights are proposed heuristic defaults, not experimentally validated coefficients. Tune only on validation scenarios and version every change after approval.

| Mode | Fixed input | Search | Constant treatment |
| --- | --- | --- | --- |
| `outfit_to_makeup` | Owned selected outfit | Valid candidate palettes | `Q_o` and outfit-only `W` are constant at fixed context. Other components may still depend on the palette. Preserve each complete joint score. |
| `makeup_to_outfit` | Selected/custom palette | Eligible wardrobe outfits | `Q_m` is constant. Weather varies with outfit. Joint occasion/style/preferences must not be assumed constant solely because makeup is fixed. |
| `automatic_joint` | Context and user profile | Bounded outfit–palette pairs | Neither intrinsic quality is fixed across pairs. Score coordinated pairs rather than attaching makeup to the independently best outfit. |

For a fixed request, if `K` indexes truly candidate-invariant components, ranking may use `J_rank = sum(i not in K, w_i s_i)`; returned `J_full = J_rank + sum(i in K, w_i s_i)`. Do **not** renormalize because a term is fixed. Compute/report all available constants, even when ranking omits them.

If genuinely required information is unavailable, use active set `I`, weights `w'_i = w_i / sum(j in I, w_j)` and report the missing components, active weights and warnings. Fixed-input terms remain in `I`. With no information available, return an explicit unavailable/validation outcome; no arbitrary score. Missing weather does not justify dropping known occasion or style evidence. Active-weight score comparisons require the same availability context; different missingness profiles are disclosed. Exact missingness policies and independent component functions are later reviewed protocol work, not approved new algorithms.

Explanations must match actual component contributions. Show original wardrobe images and palette swatches; render only the user's selected result on a selected snapshot, never every candidate. The blueprint's four-number example total is underspecified for this seven-term formula (U03); it is not an acceptance fixture.

## Facial parsing and coordinate contract

Required sequence: **face detection → padded square crop → selected-resolution semantic parsing → inverse coordinate transformation → landmark-assisted cosmetic masks → uint8 mask caching → texture-preserving rendering**.

Train U-Net/ResNet-18, DeepLabV3+/ResNet-18 and SegFormer-B0/MiT-B0 on clean LaPa only. Harmonize CelebAMask-HQ for external generalization evaluation only, with overlap auditing and no fine-tuning or selection on that set. Labels: 0 background; 1 skin; 2/3 anatomical left/right eyebrow; 4/5 left/right eye; 6 nose; 7 upper lip; 8 inner mouth; 9 lower lip; 10 hair; ignore 255. The established taxonomy is retained; each release's source-to-target mapping must still be audited.

Historical 256 × 256 is the baseline; 384 × 384 is a candidate. Initial 30 epochs per architecture, AdamW/cosine and FP16 AMP. Weighted cross-entropy + 0.25 Dice is a historical baseline **subject to verifying class weights, ignore handling and implementation**. Select checkpoints by validation mIoU; compare cosmetic boundary F1 before selecting resolution/batch. No choice is justified by historical test scores alone.

Normalize EXIF to upright snapshot pixels first. The server's authoritative coordinate system has origin at the upright image's top left, x right and y down. Browser preview CSS mirroring must not modify uploaded pixels or authoritative coordinates; left/right labels are anatomical, not viewer-side. Browser landmarks/captures stay unmirrored, and server-computed landmarks are authoritative.

Let a square crop have stored top-left `(x0,y0)` and side `L` in upright snapshot coordinates, and parser resolution `R`. At continuous-coordinate level the crop affine is:

```text
u = (x - x0) R/L,   v = (y - y0) R/L
x = x0 + u L/R,     y = y0 + v L/R
```

This describes the inverse-transform requirement, not a frozen pixel-center convention. Store the actual affine/inverse, crop/padding offsets and source dimensions; match the eventual resize/warp library's pixel-center convention in round-trip tests. Begin with 25% padding per side and square the face crop. Edge clipping/padding must preserve the stored transform; do not silently stretch a clipped rectangle. Padding strategy and rotation handling need explicit tests before being finalized. Use bilinear interpolation for RGB/soft alpha and nearest neighbor for categorical masks. Map masks back to full upright snapshot coordinates before constructing/rendering cosmetic regions. Keep training/evaluation crop framing consistent.

Lipstick combines upper/lower lip classes and excludes inner mouth. Blush uses landmark cheek polygons intersected with skin and excludes nose/lips/eyes/hair. Eyeshadow uses eyelid-to-eyebrow polygons intersected with skin, excluding eyes and eyebrows. LaPa/CelebAMask-HQ do not directly annotate these cosmetic regions. Validate asymmetric faces, rotations, anatomical left/right, edge-clipped crops, missing/occluded landmarks and invalid/multiple faces. Low-confidence geometry requires recapture/review, not invented regions.

## Cache lifecycle, rendering and concurrency

| Property | Proposed v0.2 default or invariant |
| --- | --- |
| Key | Owner user ID, face session ID, snapshot revision, parser/model version and mask-pipeline version |
| Lifetime | 15 minutes absolute, not sliding on render; one active session per user |
| Budget | Initial 128 MiB global; maximum snapshot dimension 1024 px; count real array bytes and overhead |
| Payload | RGB uint8 source, landmarks, transforms, three uint8 alpha masks; optional uint8 semantic mask |
| Invalidations | Absolute expiry, replacement, logout, explicit deletion, account deletion or memory pressure; process exit loses cache |
| Persistence | No facial pixels, landmarks, masks or transforms in database, files, request spools, logs or backups |

At 1024², RGB plus three uint8 masks are 6 MiB, versus 15 MiB if the three masks are float32, excluding landmarks, optional semantic mask and runtime overhead. This is arithmetic, not a measured peak. Store soft alpha as uint8 in [0,255], convert only for rendering. Metadata alone cannot resurrect a lost cache entry; return expiry/unavailable and request recapture.

Rendering uses feathered soft masks, CIELAB chromatic blending and conservative luminance changes:

```text
I_out = (1 - alpha M) I + alpha M T(I,c)
```

Render each change from original `I`, never from a previous output. Zero intensity reproduces source pixels before lossy encoding; compare decoded images only under an appropriate encoding protocol. Color/intensity updates cause zero additional segmentation calls. Expired sessions return 410; owner/revision/version mismatch never renders another snapshot.

```mermaid
sequenceDiagram
    participant B as Browser
    participant A as FastAPI
    participant M as Parser and landmarks
    participant C as Memory cache
    B->>A: Consented snapshot
    A->>M: Detect crop parse inverse transform once
    M-->>A: Source-aligned regions
    A->>C: Replace session revision atomically
    A-->>B: Session revision expiry
    B->>A: Color and intensity update
    A->>C: Check owner revision absolute expiry
    C-->>A: Original and uint8 masks
    A-->>B: Rendered binary image no-store
    B->>A: Delete or logout
    A->>C: Evict all session facial data
```

Load selected production weights once at startup or controlled first use; `eval()` and `inference_mode()` for inference. CPU is supported; GPU optional. Use bounded execution off the async API event loop. Start with **one backend worker**, a bounded GPU semaphore (initially serialized), a lock around MediaPipe and synchronized cache replacement/deletion by session/revision. Avoid cache races that let an in-flight render revive or return a superseded snapshot. Reject overload with a documented 429/503 outcome; queue length/timeouts remain later measured settings. No weight downloads at runtime.

Browser render requests are debounced by initial 150 ms, obsolete requests aborted and out-of-order revisions rejected. Revoke obsolete object URLs, stop camera tracks and abort requests on teardown/logout. Face responses use `Cache-Control: no-store`; proxy and browser image handling must preserve this policy.

Opt-in automatic capture tracks browser landmarks at initial 10 FPS, requires one valid face, first capture or significant movement (8% face-width center movement, 12% scale change, 10° rotation), 600 ms stability and a 2-second cooldown. These are calibration defaults. Manual capture remains available; live frames never stream to the server.

## Privacy, interfaces and research boundaries

Ownership applies to every wardrobe, image, outfit, look, result, feedback and face-session operation. Use secure HttpOnly cookies, Argon2id, origin/CSRF checks, validated inputs, bounded concurrency and redacted structured errors. The same-origin proxy preserves cookies, binary bodies and no-store headers but does not replace CSRF protection. See [PRIVACY.md](PRIVACY.md), [API_CONTRACTS.md](API_CONTRACTS.md) and [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md).

Model manifests must identify architecture/version, approved checkpoint hash, input size, label schema, preprocessing version and training run. No historical checkpoint is authorized. No independent relevance ground truth exists in the four proposed datasets for comprehensive joint styling: [EXPERIMENTS.md](EXPERIMENTS.md) defines comparative protocols and limits claims absent independent ratings. Every latency and budget target in this repository remains unmeasured until owner-initiated later experiments.
