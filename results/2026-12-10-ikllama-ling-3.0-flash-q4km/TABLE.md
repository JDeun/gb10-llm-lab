| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 223 | 0.57 | 0.57 | 418.11 | 1000000.0 | 1.74 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 89.08 | 51.05 | 39.95 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 89.46 | 49.69 | 48.85 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 89.63 | 49.96 | 46.77 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 223 | 13.0 | None | 89.06 | 50.16 | 14.43 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 223 | 7.84 | None | 89.98 | 50.16 | 30.86 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 223 | 15.59 | None | 89.02 | 50.15 | 12.37 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 223 | 10.43 | None | 88.76 | 50.16 | 18.53 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2878 | 1.02 | 3.15 | 843.4 | 49.59 | 24.62 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 774 | 0.99 | 1.03 | 805.21 | 49.85 | 24.31 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11251 | 1.29 | 11.98 | 811.27 | 48.42 | 21.99 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 93 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 121 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 161 | 156/161 | 3 | 167 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 84 | 64/84 | 16 | 167 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 120 | 93/120 | 20 | 194 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 28 | - | 2 | 80 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 747 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 54 | 0.27 | 0.31 | 253.21 | 51.15 | 37.86 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 223 | 0.6 | 0.6 | 537.7 | 50.18 | 44.9 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 90.16 | 50.12 | 49.25 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 223 | 0.08 | None | 90.24 | 50.14 | 49.35 | - |
