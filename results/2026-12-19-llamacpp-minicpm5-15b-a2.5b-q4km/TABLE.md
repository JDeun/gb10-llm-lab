| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 189 | 0.35 | 0.35 | 568.08 | 0.0 | 2.84 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 189 | 0.03 | None | 67.65 | 98.43 | 86.02 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 189 | 0.03 | None | 96.11 | 100.91 | 100.03 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 189 | 0.03 | None | 99.21 | 100.21 | 96.74 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 189 | 0.1 | 0.14 | 1621.62 | 65.45 | 64.21 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 189 | 0.05 | None | 83.91 | 64.66 | 64.12 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 189 | 0.05 | None | 81.37 | 64.64 | 64.15 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 189 | 0.09 | 0.14 | 1619.91 | 65.45 | 64.27 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2367 | 0.05 | 0.68 | 573.16 | 103.15 | 95.41 | - |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-512 | 3/3 | 3 | 3/3 | 0 | 633 | 0.05 | 0.24 | 569.21 | 100.58 | 94.13 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9275 | 0.07 | 2.82 | 547.08 | 93.9 | 86.52 | - |
| quality-gsm8k | 100/100 | 96 | 93/96 | 4 | 79 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 96 | 92/96 | 4 | 106 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 141 | 140/141 | 23 | 148 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 93 | 52/93 | 7 | 149 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 111 | 102/111 | 29 | 163 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 14 | - | 16 | 67 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 720 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 44 | 0.08 | 0.1 | 970.42 | 100.79 | 90.2 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 189 | 0.03 | None | 91.17 | 106.79 | 105.72 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 189 | 0.03 | None | 90.78 | 106.51 | 105.41 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 189 | 0.04 | None | 91.22 | 106.62 | 105.18 | - |
