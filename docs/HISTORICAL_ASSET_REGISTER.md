# Historical facial-segmentation asset register

Inspection date: **2026-12-26**. The owner identified the previous project's final-paper package; its enclosing historical workspace was inspected read-only. Exact local paths, filenames/hashes and operational evidence are private. No historical script was executed, environment activated, model imported or checkpoint loaded. No historical source, dataset, checkpoint or experimental-result file was copied into AestheticAI. Derived verification notes and file/hash metadata are retained locally.

## Availability and verified scope

| Asset class | Availability / observation | Reuse boundary |
| --- | --- | --- |
| Dataset preparation and leakage utilities | Preparation, overlap audit, exact/perceptual duplicate/refinement and model-data audit utilities found | Availability is not correctness; no execution, copying or porting authorized |
| Semantic mapping / visualization | Source schemas, label mapping notes, dataset configuration and visualizers found | Viewer-left/right convention conflicts with blueprint; U13 blocks mapping freeze |
| Model implementations | Historical factory uses segmentation_models_pytorch U-Net/ResNet18, DeepLabV3+/ResNet18 and SegFormer/mit_b0 | Historical library choice does not replace approved new-project tool boundaries |
| Managed training configurations | Three final managed configs and run metadata inspected | 256 x 256, batch 16, 30 epochs each, CUDA FP16 AMP, two train/evaluation workers, deterministic settings |
| Loss and class balance | Weighted CE with ignore 255 plus Dice weight 0.25; train-derived square-root median-frequency weights clipped 0.25–4.0 | Verified source behavior, not a new-project implementation or numerical validation |
| Evaluation/history | Metric utilities, managed histories, audit and final-test reports present | Historical reports are not independently reproduced results |
| Recovery/resource instrumentation | Atomic checkpoint temporary-write/replace, previous backups, optimizer/scaler/config/data-fingerprint checks, allocation/reservation recording | Checkpoints not loaded; recovery not tested; copying requires separate permission |
| Old data/environments/checkpoints | Existing archives, prepared cohorts, environment and run artifacts observed | No acquisition/reuse permission inferred; remain outside AestheticAI |

A metadata/hash index covers **69 small inspected artifacts**; all before/after SHA-256 comparisons matched. This is a scoped read-only check, not an inventory or integrity certificate for every historical file. A few image/mask headers, landmark structure and ZIP central-directory totals were inspected without extracting datasets or retaining image pixels/landmark coordinates. No historical source license was established, so source reuse remains unapproved even if technically suitable.

## Configuration comparison

The three managed runs agree with the documented model families, 256-square input, batch 16, 30 epochs and FP16 AMP. Run metadata identifies an RTX 3080 Laptop GPU and PyTorch 2.11.0+cu126. The historical 16 GiB device capacity remains an engineering reference; this inspection did not probe a GPU or establish new-project memory readiness. Historical seed is 20261121, not the new proposal's seed 42. Managed configs select LaPa-only training and LaPa validation.

Model construction sets encoder weights to none; managed configs have no encoder checkpoint. Do not describe those runs as proven ImageNet-pretrained runs. First-start/resume provenance still needs review before any approved reuse. The historical DeepLab pooled branch replaces singleton-sensitive batch normalization with GroupNorm. These are observations, not authorization to adopt historical modifications.

Loss source uses float32 logits for weighted CE, masks ignore 255 and normalizes by valid weighted support. Soft multiclass Dice includes target-present classes; ignored pixels are masked. Class weights derive from training counts. Experiment code contains autocast/GradScaler, nonfinite-loss/gradient handling, skipped-step records, clipping and resume consistency checks. This narrows the old loss-provenance uncertainty but does not validate a new training pipeline.

## Dataset and result caveats

- Official LaPa paper train count is 18,176; an older prepared report has 18,168. Historical cleaned LaPa training is 15,912 with a cleaned selection-validation cohort of 1,692; these are distinct from official and current-project counts. No discrepancy is silently corrected.
- An earlier combined LaPa/CelebAMask-HQ preparation exists. Final managed configs are LaPa-only. The new project continues to prohibit CelebAMask-HQ training/model selection.
- Historical LaPa mapping uses image/viewer left/right and swaps Celeb l/r facial suffixes into that convention. The approved blueprint calls for anatomical coordinates. Neither historic notes nor matching numeric label names resolve this conflict; see [DATASETS.md](DATASETS.md) and U13 in [DECISIONS.md](DECISIONS.md).
- Audit records describe 90 completed managed epochs and auxiliary histories. Previously documented historical metrics remain historical, not rerun or newly measured here. Wall duration may include sleep/interruption and is not active compute time; CPU process RSS was not recorded. Historical VRAM counters do not substitute for future owner-initiated readiness measurements.
- Existing archives match official provider-reported byte sizes, but byte-size equality alone is not checksum identity. No large archive/checkpoint was loaded to establish equivalence.

## Recommendation

Historical assets are available as read-only engineering references. Before any reuse, obtain separate approval, establish source/image permissions, review first/resume provenance, independently validate preprocessing and orientation, and register new-project tests/splits/environment. Reuse of datasets, code, weights or results is not authorized by Phase 0B.1. All AestheticAI experiments remain NOT STARTED.
