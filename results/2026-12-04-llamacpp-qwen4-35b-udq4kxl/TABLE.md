| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 181 | 0.71 | 0.71 | 268.02 | 0.0 | 1.42 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 88.68 | 50.56 | 44.56 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 86.73 | 52.92 | 52.45 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 87.88 | 53.11 | 51.29 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 181 | 0.31 | 0.44 | 494.72 | 34.24 | 33.02 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 181 | 0.31 | 0.44 | 495.1 | 34.24 | 33.02 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 181 | 0.13 | None | 75.63 | 33.59 | 33.15 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 181 | 0.13 | None | 56.51 | 33.59 | 33.15 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2876 | 0.32 | None | 1728.86 | 51.41 | 31.42 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44915 | 0.38 | 22.11 | 1535.63 | 48.25 | 37.32 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 775 | 0.32 | None | 1749.98 | 52.07 | 32.76 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82041 | 0.4 | 42.33 | 1417.31 | 45.87 | 34.69 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11281 | 0.33 | None | 1653.73 | 52.58 | 32.73 | - |
| quality-gsm8k | 100/100 | 100 | 96/100 | 0 | 94 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 110 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 162 | 156/162 | 2 | 165 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 76 | 59/76 | 24 | 147 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 134 | 117/134 | 6 | 197 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 72 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 654 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 56 | 0.16 | None | 344.4 | 52.48 | 40.2 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 181 | 0.44 | None | 85.2 | 52.31 | 48.15 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 92.72 | 51.94 | 51.36 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 81.95 | 51.91 | 51.33 | - |
