# Privacy and data lifecycle

Source: blueprint §§2, 5, 6, 10 and current frozen restrictions. These are requirements for later implementation; Phase 0A has not processed any user facial image, captured camera content, created wardrobe storage or implemented privacy controls. Public research conclusions must not imply completed security verification.

## Data classes and permitted storage

| Data | Permitted location | Lifecycle requirement |
| --- | --- | --- |
| Wardrobe photographs/thumbnails | Private local filesystem and relational image keys | Owned, normalized, EXIF-stripped; authenticated retrieval and deletion/affected-look handling |
| Wardrobe categories/colors/compatibility embeddings | PostgreSQL | Owned resources, versioned models and corrected attributes |
| Preferences, non-facial looks and feedback | PostgreSQL | Content-based minimal data, ownership and reversible bounded updates |
| Face-session IDs/status/model/timestamps | PostgreSQL metadata only | No image paths or facial payloads; retention duration pending |
| Selected facial snapshot, landmarks, crop transforms and masks | Bounded server memory only | Absolute TTL, replacement/logout/deletion/pressure eviction; never persisted |
| Live camera frames | Browser only | Do not upload continuous frames; stop camera tracks on teardown |
| Rendered facial preview/export | Memory/browser response only | No-store; direct browser download by user, no permanent server export |

No identity, race, ethnicity, gender or attractiveness inference. Do not use facial material for personalization embeddings or future training without a separate explicitly approved research protocol. Color previews are approximate under changing illumination/display calibration, not physical product guarantees.

## Consent and capture

Ask for camera access through the browser and explicit `processing_consent: true` for the selected snapshot. Automatic capture is opt-in; manual capture remains available. Browser live landmark tracking and preview do not authorize server frame streaming. CSS preview mirroring never changes uploaded pixels or server-authoritative coordinates. Normalize EXIF and discard metadata before processing.

Validate file signatures and decoded image content. The blueprint initial upload cap is 10 MB and snapshot maximum dimension 1024 px; decoded-pixel/memory limits and accepted encodings need reviewed numeric settings. Reject invalid/multiple faces and unreliable geometry with a useful recapture outcome. Apply limits before allocations; resizing a decompression bomb after fully decoding it is not an adequate limit.

## Server memory and cache expiration

Initial defaults: one active face session per user, absolute TTL 15 minutes, global 128 MiB TTL/LRU budget. Keys include owner, session, snapshot revision, parser/model version and mask-pipeline version. Keep RGB uint8, landmark/transform metadata and three uint8 alpha masks; optional uint8 semantic mask. The budget includes actual arrays and runtime overhead, not only a nominal image count. Float conversion occurs during rendering only.

Expire at the absolute deadline regardless of renders; a cache lookup also checks expiry so periodic cleanup delays cannot extend access. Replacement evicts previous data. Logout, explicit session deletion, account deletion, pressure eviction and process exit also invalidate access. Database metadata cannot restore an evicted snapshot. Return expiry/recapture behavior rather than retain indefinitely or silently reprocess old data. Synchronize owner/revision deletion with in-flight work so a completed obsolete render cannot revive deleted content.

The prohibition covers temporary files and request spools as well as permanent storage: later multipart middleware, reverse proxy buffers, exception reporters, debug dump tools and image encoders must be configured/reviewed for memory-only face handling. Do not create an upload or cache directory for faces. Application-level eviction releases references; secure zeroization of every OS/runtime copy is not claimed. Avoid diagnostic/process dumps containing facial buffers and document any OS-level limitations in later deployment review.

## Browser and proxy lifecycle

Facial snapshot/render responses are `Cache-Control: no-store`; preserve it across Next.js and any proxy. Do not route private facial images through persistent image optimization caches, service-worker caches, localStorage or IndexedDB. Object URLs are ephemeral and must be revoked on replacement/teardown. Abort obsolete requests, reject out-of-order revisions, clear previews on logout/delete/expiry and stop camera tracks. Camera permission revocation and tab closure must be handled safely; server TTL is still required because teardown requests may never arrive.

Any user-initiated export is a direct browser response/download with no server file. Saving a look stores outfit IDs, palette/intensity overrides, non-facial context and score snapshot, never the facial preview. Do not log facial URLs containing sensitive data or embed images in analytics.

## Authentication, ownership and deletion

Use Argon2id password hashing and secure HttpOnly cookies; session lifetime and cookie scope/SameSite details remain later decisions. Mutations require origin/CSRF protection. SQLAlchemy parameterization and strict schema validation avoid ad hoc SQL and unsafe fields. Bound inference/rate/concurrency so large uploads/camera actions cannot exhaust memory or bypass authorization.

Every object lookup checks owner: wardrobe items/images, outfits/item references, palettes, saved looks, favorites, runs/results/feedback and face sessions. Never trust request ownership fields alone. Cross-user requests must not reveal whether private images exist. Deleting a resource must invalidate its cache/access and account for references, not just remove the UI entry.

Wardrobe deletion removes private assets/derived records through reviewed transaction/cleanup policy and marks affected saved looks unavailable or uses an approved soft-delete policy. Account deletion includes owned files, profile/events/look resources and cache. No exact backup/metadata-retention promise is invented here; agree the policy before production-like data is stored. Facial data is excluded from every permanent backup.

## Logging and research reporting

Structured operational logs may contain request correlation, operation category, non-sensitive status, timing and aggregate counters as needed. Never log snapshot or render bodies, base64 data, landmarks, masks, crop transforms, credentials/session tokens or private image paths. Redact validation errors and suppress automatic request-body capture/debug exceptions. Document whether opaque user/session identifiers are necessary and minimize their retention.

Research artifacts may contain permission-verified public dataset references and reviewed non-private aggregate metrics. Do not commit raw/processed datasets, checkpoints, participant identities, private wardrobe images or facial examples. Use diagrams or explicitly approved/consented publication material for thesis figures. `.gitignore` is a secondary safeguard; staged review is mandatory. A generic image filename outside a protected directory can still leak data.

Optional volunteer studies require applicable approval and informed consent, minimal/anonymized ratings and a withdrawal/retention policy agreed before recruitment. Runtime processing consent is not blanket permission for screenshots, recruitment, publication or model training.

## Later verification obligations

Test owner isolation, upload/decoded-pixel limits, no request spool files, no sensitive logs, fixed absolute TTL, eviction/revision races, logout/delete/pressure behavior, process restart, proxy/no-store/CSRF, object URL cleanup, stale response rejection and camera teardown. Benchmark 100 consecutive adjustments in the later browser matrix. These checks are **NOT STARTED**; Phase 0A validates documentation/hygiene only.
