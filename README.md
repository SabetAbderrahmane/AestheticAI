# AestheticAI

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

AestheticAI is a **source-available undergraduate research project** investigating joint fashion–makeup recommendation with context-aware outfit suggestions and snapshot-based virtual makeup try-on.

The planned system combines intelligent wardrobe management, learned outfit compatibility, personalized makeup, facial segmentation/rendering, three joint recommendation modes and content-based feedback. Computer vision supports the primary contribution: coordinating outfit and makeup choices within one recommendation mechanism.

**Current state: Phase 0B.1 conditional pass accepted; controlled Phase 0B.2 acquisition authorized subject to dataset-specific gates.** Source, permission, technical and storage findings are documented. Dataset payloads and operational evidence are excluded from this public repository; no application, trained model or current-project experimental result is provided. Polyvore acquisition remains on hold and is a critical-path dependency. Anatomical left/right is the intended canonical facial convention pending actual mask verification. Dataset auditing/preprocessing, environments and training require later authorization. Model training and GPU tests are always initiated manually by the project owner.

## Documentation

- [Architecture](docs/ARCHITECTURE.md), [API contracts](docs/API_CONTRACTS.md), [database schema](docs/DATABASE_SCHEMA.md) and [privacy](docs/PRIVACY.md).
- [Phase plan](docs/PHASE_PLAN.md), [current status](docs/PHASE_STATUS.md), [decisions](docs/DECISIONS.md) and [source governance](docs/SOURCES.md).
- [Experiments](docs/EXPERIMENTS.md), [dataset status](docs/DATASETS.md), [compute budget](docs/COMPUTE_BUDGET.md) and [historical engineering](docs/HISTORICAL_ENGINEERING.md).
- [Storage plan](docs/STORAGE_PLAN.md), [environment summary](docs/ENVIRONMENT.md), [validation](docs/VALIDATION.md) and [Phase 0A report](docs/PHASE_0A_REPORT.md).
- [Phase 0B.1 report](docs/PHASE_0B1_REPORT.md), [dataset access/permission register](docs/DATASET_ACCESS_REGISTER.md) and [historical asset verification](docs/HISTORICAL_ASSET_REGISTER.md).

## Repository layout

```text
.
├── AGENTS.md, README.md, LICENSE, .gitignore, .gitattributes, .env.example
├── docs/                         technical and research governance
├── tools/                        standard-library static validation only
├── frontend/                     reserved for Next.js and TypeScript
├── backend/                      reserved for FastAPI and Python
├── ml/
│   ├── configs/
│   ├── datasets/{raw,processed,manifests,schemas}/
│   ├── src/, scripts/, tests/
│   └── runs/, exported_weights/
├── benchmarks/{scenarios,results,reports}/
├── storage/                      future private wardrobe storage
└── tests/
```

Run the dependency-free foundation checks:

```text
python -B tools/validate_foundation.py
```

This checks documentation, structure and Git hygiene. It performs no installs, acquisition, model imports or GPU workloads. Owner-only source/relocation checks require private records; a fresh public checkout reports them unavailable rather than claiming verification. Use `--require-local-evidence` for the complete owner-workspace gate.

`.env.example` contains portable examples and non-working credential placeholders. Exact paths belong in ignored local configuration. Private academic documents, identifiers, raw inspection evidence, datasets, weights and personal images are withheld from Git. No application installation/run command is supplied because implementation is outside the current authorized scope.

## License

Project-owned material is source-available under [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE), identifier **`LicenseRef-MITNC-1.0`**, copyright (c) 2026 SabetAbderrahmane. The complete LICENSE controls, including exclusions and flow-down provisions. This is a custom source-available license, not standard MIT or an OSI open-source license.

The license is pinned to the December 19, 2026 upstream revision. See [license provenance](docs/LICENSE_PROVENANCE.md) for the commit/hashes and [third-party obligations](THIRD_PARTY_NOTICES.md). Dependencies, datasets, pretrained weights and other third-party material retain their own terms; the project license grants no rights to those resources.
