| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 223.97 | 223.97 | 192.02 | 0.0 | 0.0 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.41 | None | 14.76 | 36.51 | 23.24 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 24.12 | 38.62 | 34.25 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 2.96 | 3.08 | 970.62 | 38.76 | 16.86 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 48.32 | 52.93 | 931.96 | 38.08 | 2.02 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 1.01 | 1.03 | 856.17 | 40.29 | 26.2 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 9.27 | 9.35 | 1225.26 | 38.56 | 8.13 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 159 | 154/159 | 5 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 71 | 58/71 | 29 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 126 | 117/126 | 14 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 27 | - | 3 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.4 | 0.51 | 240.62 | 39.77 | 32.24 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.05 | None | 36.53 | 40.4 | 39.75 | - |
