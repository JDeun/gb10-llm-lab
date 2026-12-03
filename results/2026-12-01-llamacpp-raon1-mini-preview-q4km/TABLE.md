| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 117 | 0.29 | 0.29 | 432.53 | 0.0 | 3.44 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 117 | 0.06 | None | 89.01 | 48.91 | 43.38 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 117 | 0.07 | None | 88.54 | 50.02 | 49.51 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 117 | 0.06 | None | 88.2 | 49.97 | 48.37 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 117 | 0.26 | 0.33 | 407.77 | 31.12 | 30.29 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 117 | 0.23 | None | 58.94 | 31.0 | 30.3 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 117 | 0.09 | None | 89.27 | 30.54 | 30.32 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 117 | 0.26 | 0.34 | 408.87 | 31.12 | 30.28 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2358 | 0.35 | 1.31 | 1581.35 | 46.86 | 37.08 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 37172 | 0.62 | 26.66 | 926.89 | 36.18 | 26.32 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 627 | 0.34 | 0.46 | 1638.78 | 48.18 | 39.35 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9309 | 0.4 | 5.14 | 1393.42 | 46.84 | 36.15 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 65 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 95/100 | 0 | 73 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 159 | 155/159 | 5 | 122 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 87 | 68/87 | 13 | 110 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 115 | 90/115 | 25 | 148 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 41 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 699 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 38 | 0.14 | 0.15 | 330.54 | 49.08 | 44.36 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 117 | 0.07 | None | 87.72 | 47.84 | 47.41 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 117 | 0.07 | None | 95.36 | 47.97 | 47.54 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 117 | 0.06 | None | 89.75 | 47.75 | 47.39 | - |
