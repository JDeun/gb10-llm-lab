| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 262 | None | None | None | None | 0.11 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 262 | 1.2 | None | None | None | 10.33 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 262 | 0.13 | None | None | None | 37.13 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.59 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 262 | 2.14 | None | None | None | 22.12 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 262 | 2.14 | None | None | None | 22.13 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 262 | 2.14 | None | None | None | 22.14 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 262 | 2.17 | None | None | None | 22.09 | - |
| context-2k | 3/3 | 3 | 0/3 | 0 | 2523 | 1.83 | None | None | None | 18.18 | - |
| context-32k | 3/3 | 3 | 0/3 | 0 | 39544 | 2.13 | None | None | None | 16.14 | - |
| context-512 | 3/3 | 3 | 0/3 | 0 | 676 | 1.84 | None | None | None | 19.57 | - |
| context-60k | 3/3 | 3 | 0/3 | 0 | 72170 | 2.18 | None | None | None | 14.88 | - |
| context-8k | 3/3 | 3 | 0/3 | 0 | 9914 | 0.29 | None | None | None | 31.59 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 97 | 92/97 | 3 | 138 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 56 | 50/56 | 44 | 191 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 105 | 99/105 | 35 | 193 | None | None | None | None | None | - |
| sanity-2048 | 12/12 | 12 | 0/12 | 0 | 53 | 0.18 | None | None | None | 34.73 | - |
| sanity-512 | 12/12 | 12 | 0/12 | 0 | 53 | 1.76 | None | None | None | 23.59 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.93 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.95 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.95 | - |
