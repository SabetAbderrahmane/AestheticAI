# Project storage plan

All project-managed datasets, environments, caches, temporary files, weights, checkpoints and outputs belong on the owner-approved project volume. Exact absolute roots remain private configuration. Public `.env.example` values are portable examples resolved against an explicit repository base; no dotenv interpolation or runtime loader is assumed.

| Purpose | Relative path | Configuration / Git policy |
| --- | --- | --- |
| Private academic references | Owner-held location outside Git | `REFERENCE_DOCUMENT_ROOT`; local checksum provenance only |
| Raw/processed datasets | `ml/datasets/raw/`, `ml/datasets/processed/` | `DATASET_ROOT`; ignored bodies; raw data immutable |
| Reviewed manifests/schemas | `ml/datasets/manifests/`, `ml/datasets/schemas/` | Small non-sensitive records trackable subject to source terms |
| Environment | `.venv/`, approved `.venv-*/` | `PROJECT_PYTHON_ENV_ROOT`; ignored; none created yet |
| Model caches | `.cache/huggingface/`, `.cache/huggingface/hub/`, `.cache/torch/` | `HF_HOME`, `HF_HUB_CACHE`, `TORCH_HOME`; ignored |
| Package/general caches | `.cache/pip/`, `.cache/npm/`, `.cache/` | `PIP_CACHE_DIR`, `NPM_CONFIG_CACHE`, `XDG_CACHE_HOME`; ignored |
| Bytecode/temp | `.cache/pycache/`, `.cache/tmp/` | `PYTHONPYCACHEPREFIX`, process-local `TEMP`/`TMP`/`TMPDIR`; ignored |
| Exported weights | `ml/exported_weights/` | `MODEL_WEIGHTS_ROOT`; ignored payloads |
| Runs/checkpoints | `ml/runs/<run_id>/` | `TRAINING_RUNS_ROOT`; binary/large artifacts ignored; reviewed small summaries/configs/metrics trackable |
| Benchmarks | `benchmarks/results/`, `benchmarks/reports/` | `BENCHMARK_OUTPUT_ROOT`; reviewed small reports/results trackable |
| Private wardrobe | `storage/wardrobe/` | `WARDROBE_STORAGE_ROOT`; ignored, owned access |
| Internal governance/evidence | `docs/private/`, `docs/evidence/` | Ignored original records and raw audit details |

Runtime facial pixels, landmarks, transforms, masks and previews remain memory-only. An ignored directory is not permission to persist them. Research datasets and publication/volunteer material require separate access/consent rules.

## Local configuration and later execution

The original absolute path template is retained in ignored `.env.local`; the owner-held helper configures process-local paths without installing packages or creating/activating an environment. Do not commit machine-specific configuration/helper output. Other checkouts supply their own approved volume. pip/npm/model hubs do not automatically read `.env.example`; apply explicit process environment before later authorized use. Never change global settings or silently fall back to profile caches.

Existing global software/database/container services remain unchanged. Future project database files or container volumes require explicit placement on the approved volume; host defaults must not silently place them elsewhere. No database/container infrastructure is introduced here.

## Phase 0B.1 budget, reviewed 2026-12-26

Source metadata and historical headers were inspected without acquiring datasets. Actual compressed sizes are known from provider metadata for LaPa (about 2.20 GiB) and CelebAMask-HQ (about 2.94 GiB). Selected Polyvore disjoint shards plus supporting metadata are about 1.51 GiB; file selection/gated access remains conditional. DeepFashion archive totals and most expanded totals are UNKNOWN. Historical Celeb ZIP central-directory payload is about 3.12 GiB; allocated disk usage can be larger, especially for many small masks. These are not newly acquired archive integrity checks.

The following are conservative **planning allowances in GiB**, not verified dataset requirements. Optional DeepFashion high-resolution archives, duplicated Polyvore representations and redundant image copies are excluded. Reforecast before each acquisition; if actual manifests exceed allowances, stop and revise the plan.

| Dataset | Retained compressed archives | Expanded raw | Derived/processed |
| --- | ---: | ---: | ---: |
| DeepFashion | 8 | 12 | 8 |
| Polyvore, selected item-disjoint representation | 2 | 6 | 2 |
| LaPa | 3 | 10 | 4 |
| CelebAMask-HQ | 3 | 6 | 4 |
| Total | 16 | 34 | 18 |

| Other allocation | GiB | Policy |
| --- | ---: | --- |
| Manifests/indexes | 1 | Relative references; no duplicate image bodies |
| Python environments | 10 | Isolated, project-volume placement; none created in 0B.1 |
| Package/model caches | 12 | Bounded; avoid cache + raw + decoded duplicate copies |
| Checkpoints/exported models | 16 | Shared allowance; later reviewed retention, no automatic downloads |
| Training logs | 1 | Small summaries; bound verbose logs |
| Evaluation outputs | 4 | Reviewed aggregates; no runtime facial persistence |
| Future database | 4 | Explicit project-volume data/volume location |
| Contingency | 12 | Includes allocation overhead/uncertainty; not permission to exceed headroom |
| Temporary extraction/preprocessing (peak only) | 20 | One dataset/bounded batch at a time |

**Steady state: 128 GiB additional allocation**, including retained archives, raw and processed data, environments/caches, checkpoints, logs, evaluation, database and contingency. **Peak: 148 GiB**, including 20 GiB transient workspace. The minimum free-space floor is **50 GiB**, so acquisition requires at least **198 GiB available before this full planned peak**. Owner-local before/after disk readings and calculations are recorded in ignored evidence; the current capacity check passes this planning inequality. This is a conditional forecast, not guaranteed capacity for unknown releases or future larger experiments.

Keep archives immutable and use manifest-based references to a canonical raw item store. Do not unpack duplicate formats/splits unnecessarily or store unbounded float32 image arrays/per-class mask stacks. Favor bounded processing and compact integer masks; any later cleanup policy needs approval and must preserve provenance. Do not count deletion of retained originals or historical assets as available capacity. Reusing old archives needs separate permission and SHA-256/license review; no copying occurs in this phase.

All project-managed storage stays on the approved project volume under the workspace; exact local roots and readings remain private. Recheck free space and selected archive/expanded/temporary estimates before every future operation, maintaining 50 GiB at all times. Preserve relocation snapshots and retained originals. Phase 0B.2 acquisition, environments, installs, weights and deletion remain separately gated.
