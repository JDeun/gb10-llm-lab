| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 180 | None | None | 329.78 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 180 | 0.56 | None | 3.48 | 12.18 | 9.34 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 180 | 0.63 | None | 2.78 | 12.3 | 12.03 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 180 | 0.58 | None | 3.3 | 12.3 | 11.4 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 180 | 1.35 | None | 1.65 | 11.35 | 10.83 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 180 | 1.29 | None | 4.17 | 11.01 | 10.84 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 180 | 1.35 | None | 1.94 | 11.35 | 10.83 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 180 | 1.34 | None | 1.94 | 11.35 | 10.83 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2900 | 4.19 | 4.29 | 724.36 | 11.93 | 10.39 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45253 | 1.41 | 68.19 | 241.04 | 9.7 | 9.3 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 776 | 0.75 | 1.27 | 38.89 | 12.1 | 11.85 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11330 | 5.26 | 13.2 | 633.74 | 11.42 | 7.88 | - |
| quality-gsm8k | 100/100 | 97 | 94/97 | 3 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 107 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 156 | 156/156 | 8 | 163 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 91 | 75/91 | 9 | 154 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 99 | 92/99 | 41 | 195 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 71 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 494 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 51 | 0.4 | 0.48 | 368.48 | 12.36 | 12.11 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 180 | 0.67 | 0.67 | 465.48 | 12.26 | 11.98 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 180 | 0.48 | None | 4.94 | 12.26 | 12.08 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 180 | 0.49 | None | 4.54 | 12.26 | 12.07 | - |
