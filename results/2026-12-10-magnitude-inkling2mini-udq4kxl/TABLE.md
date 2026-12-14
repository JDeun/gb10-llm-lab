| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 262 | None | None | 808.3 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 262 | 0.2 | None | 8.9 | 38.82 | 28.27 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 262 | 0.15 | None | 14.19 | 40.53 | 39.82 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 262 | 0.14 | None | 17.4 | 40.43 | 38.08 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 262 | 0.33 | None | 28.16 | 25.73 | 25.44 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 262 | 0.34 | None | 7.75 | 26.11 | 25.44 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 262 | 0.34 | None | 6.93 | 26.11 | 25.43 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 262 | 0.33 | None | 7.77 | 26.11 | 25.46 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2523 | 1.3 | 1.41 | 1909.8 | 38.27 | 23.22 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 39544 | 14.0 | 14.17 | 2826.59 | 28.74 | 4.32 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 676 | 0.44 | 0.63 | 1270.99 | 39.74 | 32.1 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 72170 | 27.83 | 28.04 | 2600.81 | 23.63 | 2.29 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9914 | 3.31 | 3.41 | 3000.8 | 35.78 | 14.0 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 96 | 90/96 | 4 | 138 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 147 | 132/147 | 17 | 168 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 41 | 37/41 | 59 | 191 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 92 | 86/92 | 48 | 193 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 25 | - | 5 | 88 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 799 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 53 | 0.33 | 0.44 | 216.2 | 41.0 | 36.47 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 262 | 0.19 | None | 10.19 | 40.66 | 39.76 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | 27.43 | 40.68 | 40.17 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | 24.41 | 40.69 | 40.15 | - |
