| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.76 | 0.76 | 282.07 | 0.0 | 1.31 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 56.09 | 31.98 | 28.72 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 54.17 | 32.98 | 32.73 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 55.01 | 32.84 | 31.72 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.55 | None | 222.67 | 21.55 | 20.74 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.48 | None | 30.21 | 21.45 | 20.75 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.55 | None | 242.75 | 21.55 | 20.73 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.18 | None | 52.25 | 20.99 | 20.73 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 0.65 | None | 816.96 | 31.7 | 25.7 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 0.77 | None | 718.65 | 30.47 | 24.52 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.64 | None | 834.71 | 32.69 | 22.45 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.7 | None | 758.49 | 31.45 | 25.57 | - |
| quality-gsm8k | 100/100 | 100 | 96/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 97 | 95/97 | 3 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 149 | 147/149 | 15 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 54 | 51/54 | 46 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 110 | 105/110 | 30 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 21 | - | 9 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.25 | None | 205.89 | 32.91 | 30.1 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.12 | None | 53.92 | 32.79 | 32.41 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 57.3 | 32.8 | 32.48 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 53.06 | 32.78 | 32.52 | - |
