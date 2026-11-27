| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.47 | 0.47 | 467.46 | 0.0 | 2.14 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 34.85 | 14.77 | 13.93 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.14 | None | 32.87 | 14.82 | 14.76 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.14 | None | 32.45 | 14.88 | 14.63 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.38 | None | 20.08 | 12.4 | 12.23 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.78 | 1.18 | 203.32 | 12.58 | 12.17 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.78 | 1.18 | 196.46 | 12.58 | 12.17 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.26 | None | 34.42 | 12.33 | 12.22 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 0.75 | None | 707.62 | 14.6 | 12.85 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 0.99 | None | 556.65 | 12.58 | 11.17 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.75 | None | 710.11 | 14.79 | 12.45 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82071 | 1.19 | None | 468.97 | 11.13 | 9.86 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.8 | None | 672.17 | 14.09 | 12.58 | - |
| quality-gsm8k | 100/100 | 100 | 97/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 140 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 71 | 58/71 | 29 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 127 | 110/127 | 13 | 227 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.29 | None | 183.59 | 14.8 | 14.24 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 1.79 | None | 486.76 | 14.77 | 13.44 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.16 | None | 36.48 | 14.78 | 14.7 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 34.12 | 14.72 | 14.66 | - |
