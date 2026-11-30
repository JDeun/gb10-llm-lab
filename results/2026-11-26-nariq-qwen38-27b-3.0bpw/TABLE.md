| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.47 | 0.47 | 468.64 | 0.0 | 2.15 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 34.65 | 14.99 | 14.12 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.14 | None | 32.16 | 14.97 | 14.9 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.14 | None | 32.75 | 15.03 | 14.78 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.36 | None | 17.13 | 12.37 | 12.21 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.72 | 1.07 | 202.23 | 12.54 | 12.17 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.72 | 1.07 | 218.82 | 12.54 | 12.16 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.36 | None | 19.87 | 12.37 | 12.21 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 0.84 | None | 638.34 | 14.17 | 12.37 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 1.09 | None | 538.13 | 12.47 | 10.95 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.8 | None | 662.81 | 14.26 | 11.95 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82071 | 1.22 | None | 455.56 | 11.14 | 9.81 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.9 | None | 603.92 | 13.71 | 12.13 | - |
| quality-gsm8k | 100/100 | 100 | 97/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 140 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 129 | 109/129 | 11 | 227 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.3 | None | 172.41 | 14.28 | 13.79 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 1.95 | None | 482.68 | 14.67 | 13.25 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.16 | None | 36.26 | 14.82 | 14.74 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 34.28 | 14.85 | 14.79 | - |
