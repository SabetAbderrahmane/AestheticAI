# Historical facial segmentation engineering

These are **previous-project engineering references**, supplied by the owner and summarized in blueprint §9's compute gate. They are not current-thesis experiments. At Phase 0A the old project was not located or inspected. During authorized Phase 0B.1, the owner identified it and source/configuration/history/audit artifacts were inspected read-only. See [HISTORICAL_ASSET_REGISTER.md](HISTORICAL_ASSET_REGISTER.md) for the dated verification, scope limits and newly identified orientation conflict. No prior-project file or environment was modified and no checkpoint was reused.

## Historical environment and protocol

NVIDIA RTX 3080 Laptop GPU, 16 GiB dedicated VRAM; Windows 11; PyTorch 2.11.0; CUDA runtime 12.6; FP16 automatic mixed precision; batch 16; 256 × 256 inputs; two data loader workers; 15,912 clean LaPa training images; 30 epochs per architecture. These are historical settings, not automatically selected project dependencies or safe batch sizes. Current observations are separate in [ENVIRONMENT.md](ENVIRONMENT.md).

## Historical predictive and allocated-memory measurements

| Architecture | Validation mIoU | Test mIoU | Peak PyTorch allocated VRAM |
| --- | ---: | ---: | ---: |
| U-Net / ResNet-18 | 83.72% | 84.3551% | 1,276.2 MiB |
| DeepLabV3+ / ResNet-18 | 81.89% | 82.5416% | 1,055.0 MiB |
| SegFormer-B0 | 81.28% | 81.9337% | 1,323.6 MiB |

The test figures originally came from the user-supplied historical summary; the v0.2 compute table records validation values and allocated VRAM. Phase 0B.1 inspection found archived reports/history records consistent with that historical account; no run was reproduced or independently re-evaluated. None is inserted into the new experiment registry as a result or used to select the new production model.

## Historical recorded durations and caveats

| Architecture | Recorded duration | Interpretation |
| --- | --- | --- |
| U-Net | 4h 34m 48s | Recorded 30-epoch history; blueprint notes a failed epoch-24 attempt was excluded |
| DeepLabV3+ | 27h 42m 51s | Includes a sleep-interrupted epoch of approximately 21h 11m; not reliable active compute |
| SegFormer-B0 | 11h 35m 45s | Recorded 30-epoch history; variable epoch timing remains a caveat |
| Reported total | 43h 53m 25s | Source-reported; individual durations sum to 43h 53m 24s (one-second discrepancy) |

There were 23 preliminary training histories. The blueprint additionally reports 26m 36s training-loop time for those histories, excluding validation; that active-time total was not independently reconstructed during the read-only Phase 0B.1 inspection. It describes approximately 22h 42m across 89 epochs after excluding the entire sleep-affected epoch. That is an exclusion-based historical summary, **not an estimate of the active time within the interrupted epoch**. Exact total active computation is unknown; do not rank architectural efficiency from these wall-clock totals.

Peak **allocated** VRAM differs from PyTorch reserved memory and total GPU device usage. Monitoring screenshots were reported around 3.0–3.1 GiB total device usage. CPU RAM was not recorded; do not infer it from VRAM. The previous device-memory readings are not present-day idle memory observations.

## Failure modes and future design obligations

| Historical issue | Reusable methodology to build in an authorized later phase | Required later evidence |
| --- | --- | --- |
| Non-finite AMP gradients | Check finite losses/gradients, instrument scaler/skip behavior, record affected batches/steps and review numerical stability; never silently count failed updates as successful | Non-finite counters, failure/recovery logs and validated checkpoint integrity |
| Laptop sleep interruption | Owner-controlled power/sleep preparation, atomic checkpoints and resumable state (optimizer/scaler/scheduler/seed), separate active/wall timing | Controlled recovery procedure and interruption annotations |
| Variable epoch durations | Separate loading/training/validation/export timing, record stalls and warmup | Per-stage durations and throughput distributions |
| Thermal throttling | Record temperatures/clocks/power context and define manual stop conditions | Sustained-load resource traces, not a single idle observation |
| Near-duplicate detection problems | Combine exact/perceptual checks with sampled manual review and identity/item grouping | Auditable thresholds, reviewed examples and split-intersection report |
| Cross-dataset annotation inconsistencies | Train on LaPa; harmonize CelebAMask-HQ only for external evaluation, ignore unsupported supervision | Versioned source/target schema, ambiguous-boundary policy and overlap audit |
| Weak lip boundaries | Inspect upper/lower lip and inner-mouth boundaries; validate landmark intersections and resolution on validation | Cosmetic boundary F1, leakage/failure analysis and approved qualitative references |

All infrastructure and verification in the table is planned, not implemented. Do not change system power settings automatically in Phase 0A. Do not launch a benchmark to fill absent RAM/thermal measurements.

## Permitted knowledge versus restricted reuse

Retain reproducibility practices, metrics definitions, split/leakage safeguards, checkpointing lessons and failure analysis. Phase 0B.1 verified historical source behavior for weighted CE + 0.25 Dice, class-weight derivation and ignore 255, without execution or copying. Reuse still needs separate permission, provenance review and independent new-project validation. The established facial label contract is preserved, but release mappings and anatomical orientation still need audit.

Do not copy old utilities, alter the earlier project, import its raw data/clean lists or reuse model checkpoints without explicit authorization and provenance/access review. If later authorized, preserve old artifacts, document copied source/license/commit and distinguish the new runs. Historical elapsed time or accuracy is neither a new training budget measurement nor evidence that today's environment is ready.
