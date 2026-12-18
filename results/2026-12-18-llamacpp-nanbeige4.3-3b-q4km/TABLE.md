| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 347 | 0.34 | 0.34 | 1103.61 | 0.0 | 2.96 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 347 | 0.09 | None | 14.64 | 18.74 | 18.01 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 347 | 0.07 | None | 18.94 | 18.85 | 18.82 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | 19.27 | 19.07 | 18.9 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 347 | 0.31 | 0.27 | 1411.99 | 18.88 | 18.53 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 347 | 0.5 | 0.71 | 732.8 | 19.17 | 18.54 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 347 | 0.51 | 0.71 | 734.85 | 19.17 | 18.54 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 347 | 0.31 | None | 17.61 | 18.88 | 18.52 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2914 | 0.1 | 2.01 | 278.89 | 17.45 | 17.29 | - |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-512 | 3/3 | 3 | 3/3 | 0 | 792 | 0.09 | None | 313.36 | 18.25 | 18.08 | - |
| context-8k | 3/3 | 3 | 2/3 | 0 | 11343 | 0.12 | 10.07 | 232.4 | 13.9 | 13.82 | - |
| quality-gsm8k | 100/100 | 98 | 95/98 | 2 | 105 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 93 | 86/93 | 7 | 190 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 146 | 142/146 | 18 | 183 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 33 | 26/33 | 67 | 246 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 96 | 87/96 | 44 | 209 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 11 | - | 19 | 118 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 850 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 67 | 0.13 | None | 549.78 | 19.03 | 18.76 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 347 | 0.1 | None | 17.29 | 18.81 | 18.75 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | 17.64 | 18.87 | 18.84 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 347 | 0.09 | None | 17.44 | 18.91 | 18.86 | - |
