| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.45 | 0.45 | 491.7 | 0.0 | 2.24 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.12 | None | 37.61 | 17.49 | 16.3 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 36.05 | 17.81 | 17.72 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 36.62 | 17.59 | 17.26 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.67 | None | 199.48 | 12.83 | 12.45 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.25 | None | 37.69 | 12.59 | 12.49 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.68 | None | 220.2 | 12.83 | 12.45 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.54 | None | 20.44 | 12.79 | 12.49 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 0.74 | None | 720.56 | 17.27 | 14.93 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 0.97 | None | 566.15 | 14.42 | 12.25 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.73 | None | 734.04 | 17.47 | 14.02 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.79 | None | 681.13 | 16.41 | 14.28 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 95/100 | 0 | 140 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 122 | 108/122 | 18 | 227 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.26 | None | 202.51 | 17.77 | 16.87 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.39 | None | 518.63 | 17.6 | 17.21 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.17 | None | 40.14 | 17.73 | 17.59 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.12 | None | 37.66 | 17.83 | 17.75 | - |
