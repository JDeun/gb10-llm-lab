| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 117 | 0.29 | 0.29 | 444.81 | 1000000.0 | 3.39 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 117 | 0.08 | None | 93.69 | 36.11 | 30.34 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 117 | 0.09 | None | 92.16 | 34.23 | 33.84 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 117 | 0.09 | None | 91.85 | 34.59 | 33.06 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 117 | 19.02 | None | 92.76 | 34.1 | 9.85 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 117 | 11.45 | None | 92.57 | 34.07 | 21.04 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 117 | 15.24 | None | 91.29 | 34.07 | 12.65 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 117 | 22.81 | None | 90.57 | 34.09 | 8.44 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2358 | 0.38 | 1.94 | 919.17 | 34.15 | 28.03 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 37172 | 0.87 | 43.4 | 392.63 | 27.32 | 26.7 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 627 | 0.64 | 0.65 | 1038.66 | 34.31 | 23.69 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9309 | 1.24 | 7.98 | 951.06 | 33.12 | 20.67 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 65 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 73 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 152 | 146/152 | 12 | 122 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 78 | 62/78 | 22 | 110 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 105 | 89/105 | 35 | 148 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 26 | - | 4 | 49 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 699 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 38 | 0.2 | 0.22 | 246.98 | 34.72 | 30.48 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 117 | 97.15 | 97.15 | 418.37 | 34.04 | 2.45 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 117 | 0.08 | None | 89.95 | 34.07 | 33.69 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 117 | 0.09 | None | 88.58 | 34.07 | 33.64 | - |
