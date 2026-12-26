# Architecture decision register

Accepted here means authorized by the current Phase 0A instruction and consistent with the academic scope/v0.2; it does not mean implemented, validated or approved for immediate execution. Proposed numerical settings remain subject to controlled experiments. Sources and locators are in [SOURCES.md](SOURCES.md). No source document is changed.

## Accepted decisions

| ID | Decision and status | Rationale | Alternatives excluded or deferred |
| --- | --- | --- | --- |
| D01 | **ACCEPTED:** modular monolith, Next.js/TypeScript and FastAPI/Python | Six integrated research modules with limited engineering burden; blueprint §1 | Microservices, Kubernetes, Kafka/Celery/Redis excluded |
| D02 | **ACCEPTED:** PostgreSQL, SQLAlchemy 2.x, Alembic | Relational integrity and versioned metadata; current request explicitly freezes database | Vector DB and alternative relational engines deferred; no migrations yet |
| D03 | **ACCEPTED:** same-origin Next.js `/api/v1` proxy, React state/Context and manually typed client | Consistent cookie/binary/no-store handling with simple frontend | Zustand, generated OpenAPI client, mandatory Playwright excluded; CSRF still required |
| D04 | **ACCEPTED:** compare MobileNetV3-Large/EfficientNet-B0; allow corrections | Academic model comparison and real wardrobe uncertainty | No preselected winner, no audited 15-class mapping yet |
| D05 | **ACCEPTED:** independent compatibility encoder; initial EfficientNet-B0/128-D/type-aware symmetric MLP | Compatibility differs from clothing categorization; blueprint §3 | Reusing wardrobe classifier as compatibility encoder excluded; fine-tuning remains experimental |
| D06 | **ACCEPTED:** unmasked classifier/compatibility inputs; u2netp primary candidate/GrabCut fallback for CIELAB colors only | Avoid background color contamination without changing model inputs | Masked classifier/encoder inputs excluded; whole-image clustering retained comparison |
| D07 | **ACCEPTED:** three facial parsers, LaPa primary and harmonized CelebAMask-HQ external only | Controlled architecture/generalization comparison | Merged conflicting supervision and external fine-tuning excluded |
| D08 | **ACCEPTED:** established 11 target labels, ignore 255; crop/inverse transform and anatomical/unmirrored coordinates | Consistent semantic/landmark rendering alignment | Source label mappings still need audit; resolution/batch not frozen |
| D09 | **ACCEPTED:** memory-only original/landmarks/transforms/uint8 masks; render changes from original without reparse | Privacy and efficient interactive rendering | Persistent facial caches/files/DB fields excluded; TTL/budget defaults provisional |
| D10 | **ACCEPTED:** one backend worker initially, bounded inference, MediaPipe lock and thread-safe TTL/LRU | Prevent duplicate weights and inconsistent process-local state | Multiple workers/distributed caches deferred pending architectural approval |
| D11 | **ACCEPTED:** shared v0.2 `J` across three modes, complete constants, single occasion/personalization entry | Comparable coordinated scoring without duplicated context | Reusing standalone `S_o`, renormalizing fixed inputs and greedy makeup attachment excluded |
| D12 | **ACCEPTED:** independent/conventional/proposed joint baselines and independent relevance assessment | Primary contribution needs non-circular evaluation | Self-generated relevance labels cannot establish superiority |
| D13 | **ACCEPTED:** content-based preferences and bounded/deduplicated feedback | Sparse-history personalization within scope | Collaborative filtering and online neural retraining deferred |
| D14 | **ACCEPTED:** Phase 0A only; manual owner-started training/GPU/smoke runs; initial public release expressly authorized | Current owner authorization and reproducibility | Phase advancement, installs, checkpoint reuse and future publishing need separate approval; no force-push |
| D15 | **ACCEPTED:** preserve historical evidence separately, immutable raw data and locked splits | Honest thesis claims and leakage control | Treating old metrics/current targets as new results excluded |
| D16 | **ACCEPTED:** data/environments/caches/outputs use the approved project volume; exact roots are private | Checksum-verified relocation and portable public configuration | Retained-original deletion needs approval; Phase 0B.1 remains pending |
| D17 | **ACCEPTED:** source-available MITNC-1.0 from the pinned historical revision; public release excludes private records | Explicit owner licensing/publication instruction; LICENSE_PROVENANCE pins source | No MIT/MITNC-1.1 substitution, third-party relicensing, visibility change or phase advancement |

## Provisional choices requiring later evidence

| ID | Choice retained as a proposal | Evidence/approval needed before freeze |
| --- | --- | --- |
| P01 | 15 clothing labels and proposed source-label mapping | Actual DeepFashion release/annotation/image audit, coverage/exclusions and owner review |
| P02 | 256² baseline vs 384² candidate, batch sizes, initial 30 epochs | Manual readiness measurements, validation mIoU/cosmetic boundary assessment and compute forecast |
| P03 | Weighted CE + 0.25 Dice, optimizer/AMP details | Historical implementation/class weights and ignore behavior verified; safe manual pilots |
| P04 | Standalone/joint/feedback heuristic weights | Registered validation-only tuning, component/missingness/ablation definitions and honest evidence |
| P05 | 180 cosmetic variants, 100–200 palettes and styles | Deterministic catalog specification and review; no commercial product claims |
| P06 | 15-minute TTL, 128 MiB cache, 1024 px snapshot, 150 ms debounce, capture thresholds | Privacy-safe measured memory/usability/latency and race testing |
| P07 | Candidate bounds, neutral one-item compatibility, pair-logit aggregation details | Validation quality/runtime study and approved explicit algorithms |
| P08 | Weather provider, cache freshness and live terms | Terms review, source provenance, timeout/offline behavior; manual fallback retained |
| P09 | 95 compute hours and 12-week schedule | Actual data access, measured throughput, university deadline and owner approval |
| P10 | 20–30 volunteers × 10–15 scenarios | Applicable approval/consent, independent ratings, feasibility and preregistered analysis |

The blueprint §11 ending calls PostgreSQL and the 11 labels “proposed”; the current request explicitly accepts those choices. This is existing owner authorization, not a new agent-made resolution. Experimental coefficients/mappings/targets remain provisional.

## Source inconsistencies and open questions

No conflict between v0.2 and the official academic **functional scope** was detected. The following internal discrepancies or incomplete contracts remain visible. No correction or disputed choice has been made. Request owner/advisor approval **before resolving** any affected requirement; unrelated Phase 0A documentation can be completed while they remain flagged.

| ID | Finding and evidence | Treatment now | Decision needed / effect |
| --- | --- | --- | --- |
| U01 | Private academic identity metadata differs between source sections | **UNRESOLVED:** identifiers/details remain in ignored local provenance | Owner/advisor confirms metadata before academic forms; no values published or source correction inferred |
| U02 | Blueprint §9 prose proposes P0–P6 weeks `0.5,1.5,2,2,2.5,1.5,2`; old embedded timeline image15 instead shows `1,2,2,2,2,2,1`. Added image22 groups align with prose | **UNRESOLVED:** both noted; prose allocation documented only as provisional, no calendar adopted | Approve official schedule/corrected figure before planning commitments/defense figures |
| U03 | Blueprint §6.2 P249 gives four component values and total 0.835 without weights/component names; §4.2 defines seven terms | **UNRESOLVED:** no numeric score fixture inferred, no source total “corrected” | Approve a complete seven-component example before score test fixtures/API examples |
| U04 | Historical durations sum to 43h 53m 24s; reported total is 43h 53m 25s | **UNRESOLVED:** preserve both with one-second caveat | Check archived raw timing logs if later supplied; no exact active-compute inference |
| U05 | Blueprint full Phase 0 gate includes backend/database/auth/frontend build and smoke evidence; current Phase 0A explicitly prohibits implementation | **OPEN ALLOCATION:** no work beyond 0A; original full Phase 0 gate retained in PHASE_PLAN | Explicitly approve precise 0C runtime foundation scope/0D manual evidence; repository completion does not satisfy complete Phase 0 |
| U06 | Cardigan candidate slot is `layer` in blueprint taxonomy, but primary outfit templates list outerwear and no `layer` rule; manual accessory coverage broader than classifier | **UNRESOLVED:** no slot enum or mapping frozen | Audit actual annotations/types and approve supported slots/templates before dataset mapping/DB enums |
| U07 | Abbreviated relational list lacks upload `name`, material/season/user-correction provenance and some version/idempotency fields implied elsewhere | **OPEN CONTRACT:** logical source fields preserved; absent columns not silently added | Agree physical schema/DTO fields, ownership and deletion/cascade policy before migrations |
| U08 | Exact loss class weights, preprocessing/crop convention and old clean subset are unavailable | **UNVERIFIED:** baseline explicitly subject to verification; no old code copied | Owner may provide authorized historical references in a later phase; otherwise register new transparent protocol |
| U09 | Comprehensive joint relevance ground truth absent in all four proposed datasets | **METHODOLOGICAL BLOCKER** for perceived-superiority claims, not foundation | Independent approved ratings or functional-only claim scope; never self-label using the proposed score |
| U10 | Dataset releases, licenses/access and volumes unknown; project-volume placement approved | **BLOCKER for acquisition/readiness:** relocation completed only; no downloads | Approve 0B.1 and verify release terms, required headroom and split/mapping audit before acquisition; placement is in STORAGE_PLAN |
| U11 | Multiple global Python environments; runtime package compatibility/project locks not established | **NOT READY:** inventory only, no installed environment selected or modified | Isolated environment/dependency design in approved 0C; manual workload verification in 0D |
| U12 | Session/cookie lifetime, decoded-pixel cap, queue limits, metadata/backup retention and detailed missingness/feedback semantics unspecified | **OPEN CONTRACT:** privacy/security invariants documented, no fabricated numeric policy | Review before handling real private data or exposing endpoints |

## Change protocol

Record new evidence, affected source/decision IDs, alternatives and reason. Obtain explicit approval before a source inconsistency is resolved, frozen architecture changes or a new phase begins. Append the outcome/date/authority rather than silently rewriting the history; update architecture/contracts/phase status together. Negative experiment results can justify a proposed change, not an unapproved substitution. No approval request in this file is itself a granted approval.
