# Agent instructions

## Authority and current authorization

This is an undergraduate research application, not a commercial product. The primary contribution is joint fashion–makeup recommendation; computer vision enables that research.

Read [PHASE_STATUS.md](docs/PHASE_STATUS.md) before acting. **Only Phase 0A, its relocation closeout and the explicitly authorized initial public Git release are authorized.** Public repository name: AestheticAI. The approved release targets only `SabetAbderrahmane/AestheticAI`, branch `main`, tag `v0.0.1-foundation`; public visibility is expressly approved. Do not change visibility, create another repository or force-push. Do not begin Phase 0B.1, downloads, installs, training or GPU tests. Request explicit approval before advancing phases. A roadmap, installed dependency, available GPU or successful check is not permission to advance. Retained source workspaces/reference documents must not be deleted or changed without separate approval.

The owner-held technical blueprint v0.2 is the technical source of truth; the university proposal and assignment define academic scope. [SOURCES.md](docs/SOURCES.md) describes this authority without publishing private documents. Resolve their locations through ignored local configuration/provenance. Read both before architectural changes; if unavailable, report a blocker rather than inventing details. Explicit current owner instructions govern phase authorization and freeze the stated choices; they do not resolve unrelated source contradictions. Record inconsistencies in [DECISIONS.md](docs/DECISIONS.md) and request approval before resolving them. Never silently substitute an older blueprint, alter academic scope or edit the originals.

## Non-negotiable research rules

- Never automatically start model training, fine-tuning, GPU benchmarks or training/GPU smoke tests. The owner initiates every such run manually, even after a later phase is authorized.
- Never fabricate metrics, logs, timings, experiment outputs or participant ratings. All current experiments are NOT STARTED. Separate historical engineering evidence, proposed targets and measured current-project results.
- Never modify raw datasets, introduce leakage, silently change splits or class mappings, or tune on held-out tests. Audit annotations before freezing the provisional DeepFashion taxonomy. CelebAMask-HQ is harmonized external evaluation only; do not merge conflicting supervision.
- Preserve reproducibility: version configs, seeds, manifests and hashes, environment, source commit, preprocessing, taxonomies, selection rules and run artifacts. Report failed attempts, interruptions and exclusions honestly.
- Never commit secrets, raw/processed datasets, weights, checkpoints, large artifacts, private wardrobe photographs, facial images, landmarks or masks. Review staged content; `.gitignore` does not protect already tracked files. Lightweight non-sensitive manifests, configs, metrics and documentation should remain trackable.
- Do not download datasets or pretrained weights in Phase 0A. Never silently download weights at startup/demo time. Do not install or upgrade global dependencies automatically.
- Do not modify the previous facial segmentation project or reuse its checkpoints. Reuse of historical utilities also needs explicit authorization and provenance review.
- Git publishing requires explicit authorization. The current instruction authorizes only the reviewed initial Phase 0A commit/tag/push to the named public repository, authenticated as `SabetAbderrahmane`. Use a verified account-associated no-reply author address rather than publishing a personal email. Recheck identity/target, review staged bytes and never force-push. This does not authorize future releases, unrelated repositories or messages to others.
- Keep student identifiers, personal metadata, private academic documents and unnecessary machine paths out of public files and commit metadata. Preserve internal records under ignored `docs/private/` or owner-held storage; raw inspection evidence under `docs/evidence/` is local-only. A private archive does not authorize retention of runtime facial material.

## Architectural invariants

- Modular monolith: Next.js/TypeScript, FastAPI/Python, PostgreSQL, SQLAlchemy/Alembic, PyTorch, OpenCV, MediaPipe and ONNX Runtime. Use the same-origin Next.js `/api/v1` proxy, React state/Context and a manually typed client.
- Keep the clothing classifier and outfit compatibility encoder independent. Both receive unmasked inputs. Foreground estimation is for CIELAB color clustering only. Preserve correction workflows and manually categorized shoes/accessories.
- Preserve the v0.2 unified score, three recommendation modes, single occasion contribution, fixed-input constants, complete reported scores and renormalization only for missing information. Weights remain proposed heuristics until validated.
- Facial pixels, landmarks, transforms and masks are memory-only. Preserve the crop/inverse transform contract, anatomical left/right and unmirrored authoritative coordinates. Render from the original snapshot; makeup adjustments must not rerun segmentation.
- Use one backend worker initially, bounded inference, a MediaPipe lock and a thread-safe TTL/LRU cache. Enforce ownership on every resource; no facial request-body logging or persistent face artifacts.
- Preserve independent, conventional color-based and proposed joint baselines. Do not use labels generated solely by the proposed score to claim relevance or superiority.

Prefer simple, maintainable implementations. Do not add Kubernetes, Redis, microservices, Kafka, Celery, Zustand, mandatory Playwright, generated OpenAPI clients, vector databases, diffusion/LLM recommendation or unnecessary CI. No endpoints, migrations, frontend scaffolding or training infrastructure in Phase 0A. Record future work as plans, not completed functionality.

Update phase status, decisions and evidence when facts change. Run checks appropriate to the authorized change and disclose their limits. Do not treat documentation checks as application, data or compute readiness.

All future project datasets, virtual environments, model/package caches, temporary files, weights, checkpoints and outputs belong on the owner-approved project volume. The exact local root is private configuration. Follow [STORAGE_PLAN.md](docs/STORAGE_PLAN.md), configure paths before future authorized tools and never silently fall back to a system/profile cache. Do not move global software or existing database/service data. Facial snapshots/landmarks/masks remain memory-only. Run `python -B tools/validate_foundation.py` for static checks only; never treat it as compute/data/application readiness.
