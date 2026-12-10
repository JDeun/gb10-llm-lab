| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 181 | 151.37 | 151.37 | 442.61 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 27.7 | 56.31 | 43.61 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 181 | 0.11 | None | 22.47 | 59.44 | 57.23 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 31.68 | 58.72 | 54.68 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 181 | 0.1 | None | 42.23 | 37.09 | 36.47 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 181 | 0.1 | None | 45.76 | 37.01 | 36.35 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 181 | 0.15 | None | 14.36 | 37.23 | 36.4 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 181 | 0.15 | None | 14.38 | 37.23 | 36.45 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2876 | 1.5 | 1.53 | 1922.67 | 54.92 | 12.1 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44915 | 22.72 | 22.73 | 1986.98 | 54.36 | 2.19 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 775 | 0.35 | 0.41 | 2167.13 | 58.15 | 31.96 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82041 | 50.11 | 50.11 | 1643.12 | 53.23 | 1.17 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11281 | 4.83 | 4.88 | 2348.24 | 55.12 | 5.02 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 94 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 95/100 | 0 | 110 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 161 | 159/161 | 3 | 165 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 68 | 55/68 | 32 | 147 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 132 | 121/132 | 8 | 197 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 24 | - | 6 | 72 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 654 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 56 | 0.13 | 0.19 | 517.69 | 58.79 | 47.06 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 181 | 0.05 | None | 47.7 | 59.79 | 58.73 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 47.47 | 59.82 | 58.29 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 181 | 0.04 | None | 47.58 | 59.82 | 58.47 | - |
