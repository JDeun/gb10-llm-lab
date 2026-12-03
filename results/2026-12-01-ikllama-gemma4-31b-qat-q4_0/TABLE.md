| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 177 | 0.28 | 0.28 | 669.16 | 1000000.0 | 3.54 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 177 | 0.12 | None | 11.22 | 12.19 | 11.21 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 177 | 0.11 | None | 11.3 | 11.38 | 11.33 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 177 | 0.1 | None | 11.39 | 11.63 | 11.41 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 177 | 56.35 | None | 11.4 | 11.42 | 3.32 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 177 | 45.1 | None | 11.41 | 11.42 | 4.27 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 177 | 33.86 | None | 11.41 | 11.42 | 7.1 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 177 | 67.59 | None | 11.41 | 11.42 | 2.84 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2897 | 0.14 | None | 171.42 | 12.36 | 10.1 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45250 | 0.25 | None | 123.36 | 10.32 | 7.78 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 773 | 0.14 | None | 176.26 | 12.6 | 10.38 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11327 | 0.16 | None | 162.05 | 11.72 | 9.58 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 86 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 104 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 160/164 | 0 | 160 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 100 | 75/100 | 0 | 151 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 140 | 124/140 | 0 | 192 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 62 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 496 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 11/12 | 0 | 48 | 0.16 | None | 342.0 | 15.2 | 9.58 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 177 | 43.03 | None | 543.29 | 11.35 | 3.9 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 177 | 2.18 | None | 11.21 | 11.39 | 10.38 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 177 | 0.2 | None | 11.31 | 11.42 | 11.32 | - |
