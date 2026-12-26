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

Review current capacity and archive/extraction/derived-data/checkpoint headroom before acquisition. Release sizes and dependency footprints remain unknown. No deletion, download, installation or Phase 0B.1 work is authorized by this plan. Preserve source/relocation snapshots; retained-original deletion needs separate approval.
