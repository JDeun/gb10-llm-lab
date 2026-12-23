| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 304 | None | None | 291.24 | 0.0 | 0.93 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 304 | 0.7 | None | 15.06 | 17.23 | 12.95 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 304 | 0.54 | None | 15.6 | 19.2 | 18.78 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 304 | 0.55 | None | 15.05 | 21.78 | 19.59 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 304 | 0.83 | None | 193.23 | 26.34 | 24.78 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 304 | 0.83 | None | 192.75 | 26.68 | 25.09 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 304 | 0.83 | None | 192.27 | 26.91 | 25.24 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 304 | 0.69 | None | 25.16 | 25.95 | 25.22 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2479 | 0.65 | None | 34.04 | 19.32 | 18.58 | - |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-512 | 3/3 | 3 | 3/3 | 0 | 767 | 1.68 | None | 357.06 | 21.99 | 20.89 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9312 | 0.37 | None | 64.94 | 40.95 | 39.74 | - |
| quality-gsm8k | 100/100 | 98 | 93/98 | 2 | 218 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 235 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 148 | 144/148 | 16 | 286 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 61 | 53/61 | 39 | 272 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 111 | 104/111 | 29 | 303 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 25 | - | 5 | 203 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 1121 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 184 | 0.89 | None | 58.55 | 18.8 | 17.86 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 304 | 0.44 | None | 479.98 | 42.1 | 39.91 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 304 | 0.29 | None | 30.39 | 39.78 | 38.69 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 304 | 0.28 | None | 31.49 | 39.71 | 38.72 | - |
