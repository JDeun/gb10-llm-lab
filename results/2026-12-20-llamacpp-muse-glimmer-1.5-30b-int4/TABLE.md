| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 304 | None | None | 626.61 | 0.0 | 1.93 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 304 | 0.42 | None | 32.82 | 13.0 | 11.95 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 304 | 0.41 | None | 33.81 | 13.04 | 12.97 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 304 | 0.41 | None | 33.59 | 13.03 | 12.76 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 304 | 0.72 | None | 244.15 | 14.27 | 13.93 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 304 | 0.73 | None | 243.75 | 14.27 | 13.93 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 304 | 0.67 | None | 34.15 | 14.08 | 13.98 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 304 | 0.72 | None | 244.54 | 14.27 | 13.94 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2479 | 0.47 | None | 74.09 | 12.89 | 12.75 | - |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-512 | 3/3 | 3 | 3/3 | 0 | 767 | 0.9 | None | 819.33 | 12.94 | 12.8 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9312 | 0.48 | None | 79.09 | 12.71 | 12.61 | - |
| quality-gsm8k | 100/100 | 97 | 92/97 | 3 | 218 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 235 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 147 | 146/147 | 17 | 286 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 64 | 55/64 | 36 | 272 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 107 | 99/107 | 33 | 303 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 27 | - | 3 | 203 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 1121 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 184 | 0.63 | None | 111.05 | 13.0 | 12.82 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 304 | 0.59 | None | 490.18 | 12.85 | 12.67 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 304 | 0.41 | None | 33.2 | 12.86 | 12.8 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 304 | 0.42 | None | 33.51 | 12.85 | 12.78 | - |
