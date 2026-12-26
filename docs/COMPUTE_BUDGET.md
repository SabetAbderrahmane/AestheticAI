# Compute budget and readiness

The **95-hour total is a provisional planning allocation**, not a reservation, benchmark or measured current-project training duration. No compute budget has been spent on training/GPU benchmarks/smoke tests in Phase 0A. Lightweight metadata, driver and CUDA-availability queries are environment inspection, not model workload measurements.

## Provisional allocation from v0.2

| Work package | Planned hours | Planned scope, not completed work |
| --- | ---: | --- |
| Clothing classification | 14 | MobileNetV3-Large and EfficientNet-B0 comparison |
| Facial segmentation | 36 | Three initial 256² architecture comparisons |
| Higher-resolution experiments | 12 | Controlled 256²/384² trials and resolution assessment |
| Compatibility learning | 14 | Independent encoder/projection/type-aware model and comparison |
| GPU optimization benchmarks | 3 | Owner-initiated resource/device investigations |
| Contingency | 16 | Failures, justified reruns and overruns |
| **Total** | **95** | Planning allocations only |

This sum is 14 + 36 + 12 + 14 + 3 + 16 = 95 hours. If 384² becomes the selected training resolution, reforecast all full runs; do not assume the 36-hour 256² allocation remains valid. Cloud L4/A100 is a contingency concept only: account access, availability, cost, privacy and authorization are unconfirmed. No purchase, cloud use or upload is approved here.

## Historical evidence, separate from the forecast

| Architecture | Historical recorded duration (30 epochs) | Peak allocated VRAM | Historical validation mIoU |
| --- | --- | ---: | ---: |
| U-Net/ResNet-18 | 4h 34m 48s | 1,276.2 MiB | 83.72% |
| DeepLabV3+/ResNet-18 | 27h 42m 51s, sleep affected | 1,055.0 MiB | 81.89% |
| SegFormer-B0 | 11h 35m 45s | 1,323.6 MiB | 81.28% |

The reported total is 43h 53m 25s; duration components sum to 43h 53m 24s. DeepLabV3+'s approximately 21h 11m interrupted epoch prevents estimating exact active compute. Do not compare efficiency using these totals or silently subtract sleep as known active time. CPU RAM was not recorded. Historical total device usage of about 3.0–3.1 GiB is distinct from allocated/reserved VRAM. See [HISTORICAL_ENGINEERING.md](HISTORICAL_ENGINEERING.md) for provenance, test figures, preliminary runs and limitations.

## Present machine constraints

The inspected laptop has a 16 GiB GPU and approximately 16 GiB host RAM. Multiple Python/PyTorch builds differ; availability alone proves no model/AMP readiness. Host/device usage varied. Exact install paths, driver/disk readings and raw observations remain private; ENVIRONMENT is the public summary.

Project data/environments/caches/temp/outputs use the approved volume under [STORAGE_PLAN.md](STORAGE_PLAN.md). Sizes and simultaneous-memory needs remain unknown. Review archive/extraction/processed-data/checkpoint/temp headroom before later authorized acquisition/training. Relocation/publication establishes no readiness or activity permission.

## Later manual measurement plan

After 0B/0C authorization and reviewed data/environment, Phase 0D owner-initiated smoke/benchmark candidates are 256² batches 16/32/64 and 384² batches 8/16/32 where feasible. Optional 512² batch 8 is justified only by research need. These are candidate settings, not safe preapproved allocations. Use sequential architecture runs on the laptop, measure smaller configurations first, and stop/review OOM, non-finite gradients or thermal instability. The owner defines approved thresholds and power/sleep conditions; Phase 0A changes none.

Record images/s and effective steps, loading/training/validation/export timing, active versus wall duration, allocated and reserved PyTorch memory, device memory via monitoring/NVML, process RSS, system committed/available RAM, thermals/clocks, loss/scaler failures and checkpoint/recovery state. Extrapolate from representative measured runs with validation/export overhead included, disclose uncertainty and obtain budget approval before full training. Do not infer training RSS from batch VRAM.

## Unmeasured application targets

| Operation | CPU target | GPU target |
| --- | --- | --- |
| Clothing classification | ≤500 ms | ≤150 ms |
| Complete wardrobe upload | ≤3 s | ≤2 s |
| Initial facial snapshot | ≤3 s | ≤1 s |
| Cached render | ≤150 ms | ≤150 ms |
| Outfit ranking | ≤1 s | ≤1 s |
| Joint ranking | ≤2 s | ≤2 s |
| Extra segmentation calls per adjustment | 0 | 0 |

These come from blueprint §10 and are **targets, not results**. Foreground-estimation initial target is 500 ms. Report cold start separately from warm paths; measure median, p95, mean/std and component timing including preprocessing, inference, mask construction, rendering/encoding and browser/proxy overhead. Test wardrobe sizes 20/50/100/200 and cache pressure. The 6 MiB uint8 vs 15 MiB float-mask storage example excludes overhead; actual peaks require measurement. The hypothetical cache example (650 ms parsing, 60 ms rendering, 20 updates) yields 14.2 s versus 1.85 s, approximately 7.7×; it supplies no experimental evidence.

## Readiness decision

Compute readiness is **NOT VERIFIED**. Gate requirements: approved data/permissions, audited taxonomies and splits, compatible isolated dependencies, manual smoke evidence for candidates, measured RAM/VRAM/throughput, finite AMP behavior, recovery procedures and an approved revised forecast. CUDA availability alone, historical results or the documentation foundation cannot close Phase 0D. No new training is authorized.
