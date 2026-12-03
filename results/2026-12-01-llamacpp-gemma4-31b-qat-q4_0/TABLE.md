| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 177 | 0.45 | 0.45 | 408.14 | 0.0 | 2.22 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 177 | 0.25 | None | 21.15 | 12.13 | 10.74 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 177 | 0.26 | None | 20.83 | 12.07 | 11.97 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 177 | 0.26 | None | 20.61 | 12.13 | 11.74 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 177 | 0.87 | None | 15.06 | 11.05 | 10.69 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 177 | 0.87 | None | 13.45 | 11.05 | 10.68 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 177 | 0.78 | None | 12.41 | 10.99 | 10.68 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 177 | 0.63 | 0.8 | 304.19 | 10.89 | 10.65 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2897 | 0.58 | 3.9 | 39.84 | 11.52 | 6.73 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45250 | 0.64 | 71.08 | 38.59 | 9.85 | 5.92 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 773 | 0.97 | 1.2 | 554.19 | 11.74 | 5.18 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11327 | 0.57 | 14.54 | 42.48 | 11.17 | 6.69 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 86 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 104 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 161/164 | 0 | 160 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 100 | 77/100 | 0 | 151 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 140 | 124/140 | 0 | 192 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 62 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 496 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 11/12 | 0 | 48 | 0.31 | 0.32 | 171.75 | 12.02 | 7.5 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 177 | 0.44 | 0.44 | 422.55 | 12.01 | 11.81 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 177 | 0.31 | None | 22.01 | 12.01 | 11.88 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 177 | 0.31 | None | 21.78 | 12.01 | 11.88 | - |
