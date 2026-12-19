| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 1.0 | 1.0 | 223.3 | 37.0 | 1.0 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 95.8 | 83.4 | 60.71 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 86.5 | 58.0 | 57.04 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 82.4 | 67.1 | 61.95 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.19 | None | 82.8 | 22.25 | 21.94 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.31 | None | 82.0 | 22.45 | 21.91 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.12 | None | 81.8 | 22.2 | 21.99 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.37 | None | 81.6 | 22.6 | 21.9 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 1.62 | 1.63 | 1851.9 | 71.8 | 19.54 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 1.07 | 1.09 | 787.6 | 73.4 | 27.14 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 5.48 | 5.5 | 2082.9 | 75.1 | 14.14 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 163 | 159/163 | 1 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 100 | 76/100 | 0 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 140 | 124/140 | 0 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 20 | - | 10 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 740 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.56 | 0.59 | 169.7 | 76.9 | 51.87 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.7 | 0.7 | 317.8 | 59.1 | 51.09 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 82.6 | 58.8 | 57.66 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 84.0 | 59.5 | 58.3 | - |
