# REST API contracts

Source: blueprint §6, cross-referenced to §§2–5. This is a documentation contract only; **no endpoints, schemas, generated clients or server have been implemented**. Paths/fields below preserve v0.2. Unspecified transport details are open questions, not silently frozen behavior. Examples are design illustrations, not observed outputs or experiment results.

## Common transport and security

Base path: `/api/v1`. The browser calls the same-origin Next.js proxy; the proxy forwards to the private FastAPI service. Preserve cookies, multipart/binary bodies, response content types and `Cache-Control: no-store`. Do not buffer/spool facial uploads or render bodies to disk. Authenticate using secure HttpOnly cookies; origin validation and CSRF tokens protect mutations. Same-origin proxying alone does not prevent CSRF.

Authorize by owner on every resource, including nested IDs and image retrieval. Do not trust a caller-supplied user ID. Missing/inaccessible IDs must not leak another user's data; exact externally indistinguishable 403/404 policy remains to be specified. IDs shown in v0.2 such as `item_001` and `face_001` are illustrative; UUID/ID wire syntax is not defined by those examples.

| Status | v0.2 meaning |
| --- | --- |
| 200 / 201 / 204 | Success / creation / no response body |
| 400 | Invalid operation |
| 401 / 403 | Authentication / authorization |
| 404 | Missing resource |
| 409 | Conflict, including a documented revision conflict policy |
| 410 | Expired facial session |
| 413 / 415 | Upload size / unsupported media |
| 422 | Validation failure |
| 429 | Rate/concurrency rejection |
| 503 | Required model/service unavailable |

Structured errors follow:

```json
{
  "error": {
    "code": "FACE_NOT_DETECTED",
    "message": "No valid face was detected.",
    "request_id": "req_8f2c",
    "details": {}
  }
}
```

Error codes beyond the example, retry semantics and timeout/queue settings require a later reviewed specification. Never include image bodies, landmarks, masks, credentials, local paths or stack traces in errors/logs. Validate signatures and decoded media, initial 10 MB upload limit, decoded pixel limit (numeric policy pending), EXIF orientation and region/intensity fields.

## Endpoint inventory

All paths below are relative to `/api/v1` and are planned only.

| Method | Path | Contract responsibility |
| --- | --- | --- |
| POST | `/auth/register` | Register user; unique email and hashed password |
| POST | `/auth/login` | Authenticate and establish protected session cookie |
| POST | `/auth/logout` | End session and evict owned active facial data |
| GET | `/users/me` | Authenticated user metadata, no password hash |
| GET / PATCH | `/preferences` | Read/update owned versioned content-based profile |
| POST / GET | `/wardrobe/items` | Multipart upload / owned item listing |
| GET / PATCH / DELETE | `/wardrobe/items/{id}` | Read/correct/delete owned item and attributes |
| GET | `/wardrobe/items/{id}/image` | Authorized private image response, no public filesystem exposure |
| POST | `/recommendations/outfits` | Valid outfit generation/contextual ranking |
| POST | `/recommendations/makeup` | Makeup suggestions with applicable context/preferences |
| POST | `/recommendations/joint` | Discriminated three-mode shared joint ranking |
| GET | `/makeup/catalog` | Versioned digital variants |
| GET | `/makeup/palettes` | Accessible catalog/owned palettes |
| POST | `/face-sessions` | Consented snapshot processing and cache creation/replacement |
| POST | `/face-sessions/{id}/render` | Owned live revision render from cached original/masks |
| DELETE | `/face-sessions/{id}` | Evict facial data; return 204 |
| POST / GET | `/looks` | Save non-facial outfit/palette/context settings / list owned looks |
| DELETE | `/looks/{id}` | Delete owned saved look |
| POST / DELETE | `/looks/{id}/favorite` | Add/remove favorite with bounded reversible feedback |
| POST | `/feedback` | Owned result event, deduplicated and capped |
| GET | `/context/weather` | Actual live/cache/manual weather metadata or unavailability |
| GET | `/health/live` | Process liveness, no sensitive details |
| GET | `/health/ready` | Required model/database readiness; no silent weight download |

The blueprint does not define full DTOs for auth, list pagination, standalone recommendation, catalog filtering, saved-look updates, weather query parameters or feedback idempotency. These remain later contract work; endpoint names do not imply an implemented or fully frozen body schema. No extra endpoints were added to fill those gaps.

## Wardrobe upload and correction

`POST /wardrobe/items`: multipart `image`, optional `name` and `category_override`. Validate/normalize → unmasked classifier and independent compatibility embedding → color-only foreground clustering → save private normalized image → metadata transaction. Compensating cleanup removes orphaned files if a later step fails. Low confidence or unreliable colors require review; users can correct category/attributes. Correcting category must not silently alter the trained taxonomy or model output history.

Blueprint response field structure (values are illustrative):

```json
{
  "id": "item_001",
  "status": "ready",
  "category": "blouse",
  "outfit_slot": "top",
  "classification": {
    "confidence": 0.91,
    "model_version": "clothing_v1",
    "requires_review": false
  },
  "colors": [
    {"hex": "#E5D6BD", "proportion": 0.72},
    {"hex": "#A58C70", "proportion": 0.28}
  ],
  "attributes": {
    "warmth_level": 1,
    "formality": "smart_casual",
    "is_available": true
  },
  "image_url": "/api/v1/wardrobe/items/item_001/image"
}
```

Shoes/bags/manual accessories do not need a classifier label to have a valid audited compatibility type. Patchable fields, confidence/color review thresholds, pending states, pagination and exact deletion effects remain to be specified. Ownership, safe image paths and saved-look invalidation are invariants.

## Joint recommendation modes

`POST /recommendations/joint`: discriminant `mode`, contextual inputs and `limit`. The three v0.2 bodies are separate requests:

```json
{
  "mode": "outfit_to_makeup",
  "outfit_item_ids": ["item_001", "item_002"],
  "limit": 5
}
```

```json
{
  "mode": "makeup_to_outfit",
  "makeup": {
    "lipstick": {"hex": "#A83250", "intensity": 0.65},
    "blush": {"hex": "#D87991", "intensity": 0.3},
    "eyeshadow": {"hex": "#9975B5", "intensity": 0.35}
  },
  "limit": 5
}
```

```json
{
  "mode": "automatic_joint",
  "context": {
    "occasion": "casual",
    "weather": {"source": "manual", "temperature_c": 22, "condition": "clear"}
  },
  "limit": 5
}
```

Context is available to every mode; the first two source examples omit repeated context for brevity. Validate the discriminated input, ownership, availability, colors/intensities and context; build mode-specific bounded candidates; compute shared `J`; rank with truthful explanations; return top K. Exact limit bounds and unknown/missing context validation remain protocol details, not defaults invented here.

Response fields in v0.2: `recommendation_id`, `mode`, `algorithm_version`, `results`, `warnings`. Each result has `result_id`, `rank`, `outfit_item_ids`, `makeup`, `score`, `components`, `explanations`. The complete score includes available fixed-input constants; do not renormalize fixed terms. If actual information is missing, report active weights and missingness. Transport field names for that additional weight metadata are to be finalized before implementation. No numeric complete-score example is supplied here because the source four-component/0.835 example is underspecified (U03).

The three modes share component semantics, not independently invented coefficients. Occasion/preferences enter once. Render only a selected result through the face API; do not include facial pixels/masks/landmarks in recommendation records.

## Face snapshot, render and eviction

`POST /face-sessions`: multipart `snapshot` binary, `capture_mode` (`manual` or `automatic`), `processing_consent: true`. Explicit consent is required before processing. Ensure the multipart implementation cannot spill a face upload to disk. Normalize upright unmirrored pixels, detect one valid face, crop/parse/inverse-transform/construct masks once, and cache by owner/session/revision/model/pipeline. One active session per user; replacement invalidates old data. Exact ID/revision allocation is a later implementation detail.

Blueprint response structure (illustrative):

```json
{
  "face_session_id": "face_001",
  "status": "ready",
  "snapshot_revision": 1,
  "cache_status": "created",
  "expires_in_seconds": 900,
  "available_regions": ["lipstick", "blush", "eyeshadow"],
  "model_version": "face_parser_v1"
}
```

`POST /face-sessions/{id}/render` uses JSON:

```json
{
  "snapshot_revision": 1,
  "lipstick": {"hex": "#A83250", "intensity": 0.65},
  "blush": {"hex": "#D87991", "intensity": 0.3},
  "eyeshadow": {"hex": "#9975B5", "intensity": 0.35}
}
```

Return `200 image/webp`, `Cache-Control: no-store`, `X-Mask-Cache: HIT` and measured `X-Render-Time-Ms`. The source's “42 ms” is illustrative, not a target or observation. Verify owner/revision, absolute expiry and model/mask versions; render from cached original only. Adjustments do not rerun segmentation. A cache miss/expiry requires recapture, never silent restoration from disk; expired sessions return 410. Define exact stale-revision conflict codes before implementation.

`DELETE /face-sessions/{id}` returns 204 and evicts source, masks, landmarks and transforms, including safe handling of in-flight rendering. Logout, replacement, deletion, memory pressure and process exit also invalidate data. Face-session database rows contain metadata only; browser downloads are direct, no server export files. Browser teardown revokes object URLs and stops camera tracks.

## Remaining contract gates

Before endpoint implementation, review exact DTO validation/nullability, pagination, secure cookie lifetime, upload decoded-pixel/memory limits, race/timeout/error policies, preference/feedback versioning and idempotency, image/file transaction compensation and resource deletion semantics. No approval is inferred from the illustrative payloads. Align all changes with the decision register and preserve privacy/ownership and the agreed endpoint inventory.
