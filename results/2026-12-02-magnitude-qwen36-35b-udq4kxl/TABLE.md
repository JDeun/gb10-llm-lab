| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 168 | 140.59 | 140.59 | 1086.13 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 168 | 0.06 | None | 39.8 | 64.23 | 50.86 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 168 | 0.06 | None | 40.58 | 67.94 | 66.22 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 168 | 0.06 | None | 41.0 | 67.81 | 63.28 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 168 | 0.11 | None | 37.31 | 45.15 | 44.19 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 168 | 0.06 | None | 50.18 | 45.05 | 44.36 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 168 | 0.1 | None | 25.14 | 45.15 | 44.22 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 168 | 0.1 | None | 37.39 | 45.15 | 44.18 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2864 | 1.03 | 1.1 | 2667.8 | 67.82 | 49.8 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44903 | 14.14 | 14.14 | 3196.17 | 59.51 | 14.23 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 763 | 0.33 | 0.39 | 2087.64 | 68.35 | 60.27 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82029 | 30.26 | 30.3 | 2717.77 | 54.28 | 7.14 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11269 | 3.22 | 3.27 | 3491.28 | 65.83 | 36.94 | - |
| quality-gsm8k | 100/100 | 100 | 94/100 | 0 | 82 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 95 | 91/95 | 5 | 98 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 161/164 | 0 | 152 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 99 | 72/99 | 1 | 135 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 113 | 102/113 | 27 | 185 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 52 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 756 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 11 | 11/11 | 1 | 44 | 0.12 | 0.13 | 438.04 | 68.63 | 65.84 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 168 | 0.17 | 0.17 | 1129.15 | 68.59 | 64.78 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 168 | 0.04 | None | 52.56 | 68.54 | 66.94 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 168 | 0.05 | None | 41.67 | 68.53 | 66.81 | - |
