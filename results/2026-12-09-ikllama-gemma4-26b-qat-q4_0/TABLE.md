| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 180 | None | None | 1358.34 | 1000000.0 | 6.69 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 180 | 0.07 | None | 59.99 | 79.33 | 68.17 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 180 | 0.07 | None | 73.23 | 73.75 | 73.12 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 180 | 0.07 | None | 73.46 | 76.2 | 73.48 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 180 | 5.27 | None | 58.36 | 74.2 | 45.94 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 180 | 8.73 | None | 59.01 | 74.2 | 21.53 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 180 | 10.45 | None | 59.32 | 74.21 | 18.47 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 180 | 6.99 | None | 59.46 | 74.21 | 27.67 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2900 | 0.12 | None | 375.57 | 69.13 | 67.17 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45253 | 0.22 | None | 264.73 | 52.37 | 49.06 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 776 | 0.11 | None | 380.16 | 70.93 | 69.81 | - |
| context-60k | 3/3 | 3 | 1/3 | 0 | 49810 | 28.91 | None | 1734.16 | 52.98 | 0.48 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11330 | 0.14 | None | 347.64 | 64.59 | 60.8 | - |
| quality-gsm8k | 100/100 | 53 | 52/53 | 47 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 87 | 84/87 | 13 | 107 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 111 | 111/111 | 53 | 163 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 68 | 56/68 | 32 | 154 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 37 | 36/37 | 103 | 195 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 71 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 494 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 51 | 0.13 | None | 748.08 | 75.71 | 73.27 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 180 | 2.64 | None | 1911.37 | 74.12 | 42.28 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 180 | 0.56 | None | 54.07 | 74.11 | 64.43 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 180 | 0.09 | None | 59.52 | 74.12 | 73.02 | - |
