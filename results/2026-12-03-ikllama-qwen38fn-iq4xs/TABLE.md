| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.57 | 0.57 | 394.99 | 1000000.0 | 1.76 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 74.71 | 39.39 | 31.92 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 75.39 | 37.96 | 37.35 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 74.9 | 38.39 | 36.17 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 17.12 | None | 74.47 | 38.1 | 10.96 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 13.72 | None | 74.92 | 38.11 | 14.09 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 20.52 | None | 74.53 | 38.11 | 9.4 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 10.31 | None | 74.67 | 38.11 | 23.48 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 1.22 | 3.82 | 727.78 | 36.72 | 23.75 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 2.99 | 61.19 | 671.39 | 34.25 | 16.21 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 1.17 | 1.17 | 707.62 | 37.95 | 23.84 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 1.63 | 14.47 | 682.95 | 35.45 | 22.21 | - |
| quality-gsm8k | 100/100 | 99 | 96/99 | 1 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 99 | 97/99 | 1 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 154 | 151/154 | 10 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 57 | 52/57 | 43 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 110 | 106/110 | 30 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 21 | - | 9 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.37 | 0.46 | 260.0 | 38.51 | 31.91 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 1.32 | 1.32 | 385.59 | 38.09 | 31.83 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 74.46 | 38.11 | 37.57 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 73.61 | 38.11 | 37.52 | - |
