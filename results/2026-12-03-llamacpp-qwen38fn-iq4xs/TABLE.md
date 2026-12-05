| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.88 | 0.88 | 244.31 | 0.0 | 1.14 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 52.63 | 36.12 | 31.51 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 49.62 | 37.39 | 37.01 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 50.82 | 37.0 | 35.58 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.54 | None | 240.69 | 21.26 | 20.45 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.46 | None | 31.3 | 21.18 | 20.48 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.18 | None | 52.39 | 20.69 | 20.46 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.53 | None | 253.97 | 21.26 | 20.46 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 0.64 | None | 831.48 | 36.87 | 28.95 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 0.75 | None | 734.75 | 34.49 | 27.33 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.62 | None | 865.95 | 37.16 | 28.81 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.7 | None | 770.86 | 35.61 | 28.55 | - |
| quality-gsm8k | 100/100 | 99 | 96/99 | 1 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 99 | 96/99 | 1 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 149 | 147/149 | 15 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 52 | 48/52 | 48 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 108 | 104/108 | 32 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 21 | - | 9 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.25 | None | 208.47 | 37.48 | 33.76 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.36 | None | 52.56 | 36.5 | 34.82 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 56.78 | 36.51 | 36.09 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 52.0 | 36.51 | 36.16 | - |
