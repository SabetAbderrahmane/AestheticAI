# Relational database schema

Source: blueprint §5. PostgreSQL with SQLAlchemy 2.x and Alembic is the agreed relational baseline. **No database, tables, ORM models, migrations or credentials were created.** This register transcribes the blueprint's logical fields and relationships; physical types, nullability, indices and unlisted fields require later review rather than silently becoming accepted decisions.

## Logical tables

| Table | Agreed key fields from v0.2 | Relationship and purpose |
| --- | --- | --- |
| `users` | `id, email, password_hash, created_at, is_active` | Owner of user resources; unique email, password hash only |
| `user_preferences` | `user_id, preferred_colors, excluded_colors, style_weights, makeup_intensity, version` | One content-based profile per user |
| `wardrobe_items` | `id, user_id, image_key, category, outfit_slot, confidence, warmth_level, formality, style_tags, is_available, processing_status` | Owned garment metadata and private image reference |
| `wardrobe_colors` | `id, item_id, hex, lab_l, lab_a, lab_b, proportion, rank` | Multiple ordered dominant colors per item |
| `wardrobe_embeddings` | `id, item_id, model_version, dimension, embedding, created_at` | Independent compatibility embeddings, unique per item/model |
| `outfits` | `id, user_id, name, created_at` | Owned saved garment grouping |
| `outfit_items` | `outfit_id, wardrobe_item_id, slot` | Outfit–garment association with slot |
| `makeup_variants` | `id, region, hex, lab_values, default_intensity, style_tags, occasion_tags, catalog_version` | Versioned digital lipstick/blush/eyeshadow variant |
| `makeup_palettes` | `id, owner_user_id, name, style_category, catalog_version` | Catalog or user palette; catalog ownership/nullability policy pending |
| `palette_components` | `palette_id, variant_id, region, intensity, color_override` | Palette–variant association and optional override |
| `saved_looks` | `id, user_id, outfit_id, palette_id, context_snapshot, score_snapshot, created_at` | Reproducible non-facial styling settings/context/score |
| `favorites` | `id, user_id, saved_look_id, created_at` | Owned favorite of a saved look |
| `recommendation_runs` | `id, user_id, mode, context, algorithm_version, created_at` | Owned recommendation request/context provenance |
| `recommendation_results` | `id, run_id, outfit_snapshot, palette_snapshot, rank, total_score, score_components` | Ranked non-facial output snapshots |
| `feedback_events` | `id, user_id, result_id, event_type, value, created_at` | Bounded ranking evidence tied to an accessible result |
| `face_sessions` | `id, user_id, status, model_version, created_at, expires_at` | Metadata only, no facial content |

`lab_l/a/b` in the source shorthand is expanded here into readable component names, not a database migration. The exact physical spelling remains reviewable. IDs are logical keys; UUID is suggested by the private file layout but no ID-generation strategy is frozen in this document. PostgreSQL JSONB is appropriate for structured context/snapshots/tags, subject to later type/validation design. No vector database or pgvector dependency is assumed; 128-D independent embeddings need a versioned relational representation, physical encoding pending.

## Entity relationships

```mermaid
erDiagram
    users ||--o| user_preferences : has
    users ||--o{ wardrobe_items : owns
    wardrobe_items ||--o{ wardrobe_colors : has
    wardrobe_items ||--o{ wardrobe_embeddings : versions
    users ||--o{ outfits : owns
    outfits ||--o{ outfit_items : contains
    wardrobe_items ||--o{ outfit_items : participates
    makeup_palettes ||--o{ palette_components : contains
    makeup_variants ||--o{ palette_components : supplies
    users o|--o{ makeup_palettes : may_own
    users ||--o{ saved_looks : owns
    outfits ||--o{ saved_looks : referenced_by
    makeup_palettes ||--o{ saved_looks : referenced_by
    users ||--o{ favorites : owns
    saved_looks ||--o{ favorites : receives
    users ||--o{ recommendation_runs : starts
    recommendation_runs ||--o{ recommendation_results : produces
    recommendation_results ||--o{ feedback_events : receives
    users ||--o{ feedback_events : provides
    users ||--o{ face_sessions : owns_metadata
```

The optional catalog owner in the diagram reflects the blueprint's catalog/user distinction; exact nullability is pending. The drawing does not authorize private cross-user palette access. A preference row may be created during registration in a later phase; its lifecycle is not implemented.

## Integrity and ownership invariants

- Enforce foreign keys and unique user email. User preference `user_id` is unique. Embeddings are unique for `(item_id, model_version)` and must match their declared dimension/preprocessing/model manifest.
- Validate intensities/proportions in [0,1], supported cosmetic regions, audited outfit slots, coherent color encodings and valid item/model references. Color proportions/rank normalization, composite association keys and per-run unique rank are later constraint details to review explicitly.
- Enforce ownership through joins on every read/write, including image retrieval, outfits referencing garments, saved looks referencing palettes/outfits, favorite ownership, feedback results and face-session metadata. A valid foreign key alone is not an ownership check.
- Keep model-predicted confidence separate from user-corrected category semantics; exact provenance fields are not in the source's abbreviated schema and need explicit design before implementation.
- Avoid silent taxonomy/slot changes. `layer` versus `outerwear` is unresolved. Manual shoes/accessories need audited types without a classifier class.
- Context/score snapshots preserve algorithm/catalog/preference version and available weights as required by reproducibility; exact nested schema and any missing version columns need later approval. Saved looks store settings, not rendered faces.

## Private files, transactions and deletion

Normalized wardrobe photos and thumbnails use private keys under `storage/wardrobe/{user_uuid}/{item_uuid}/`. Never serve that directory as a public static mount. Resolve keys safely within the configured root and authorize the owning resource; prohibit path traversal and avoid storing arbitrary client paths.

Upload processing coordinates the database transaction with file creation. SQL rollback cannot remove filesystem files by itself; failure needs compensating cleanup. Deleting/replacing garments must account for embeddings/colors/files and existing outfit/saved-look references. v0.2 requires soft-delete or marking affected looks unavailable; **the exact choice and referential/cascade policy are unresolved**. Do not invent destructive cascade behavior in Phase 0A.

Account deletion must cover owned wardrobe files, relational resources, cached facial data and feedback/profile contributions. Backup retention and physical deletion timing need an approved later retention policy; facial data must not enter backups at all.

## Facial persistence prohibition

`face_sessions` may contain the listed identifiers, ownership, status/model version and timestamps only. No pixels, image keys/paths, facial embeddings, landmarks, transforms, semantic/cosmetic masks, rendered previews or image-bearing JSON blobs in any table. Runtime source arrays and masks remain in the process-local cache described in ARCHITECTURE; metadata does not make them durable. Exports return directly to the browser by default.

Expired/replaced session metadata must not imply that data can be recovered. Metadata retention/cleanup duration remains undecided; enforce cache absolute expiration regardless of database maintenance schedules. Recommendation/score/context snapshots must likewise exclude facial payloads.

## Open physical-design questions

Before migrations: agree IDs/types and nullability; JSONB/embedding representation; indexing for user/run/item lookups; email normalization; enum and catalog ownership policy; association uniqueness/region multiplicity; feedback idempotency; user-correction provenance; absent `name`, material/season fields versus API/architecture wording; deletion/retention and snapshot version schemas. These are visible schema gaps, not implemented columns. Record their resolution in DECISIONS after approval.
