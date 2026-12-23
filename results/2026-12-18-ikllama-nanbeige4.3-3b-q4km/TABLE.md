| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 350 | 0.21 | 0.21 | 1900.62 | 1000000.0 | 4.77 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 39.75 | 45.63 | 40.08 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 41.45 | 43.31 | 42.91 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 42.78 | 43.54 | 42.18 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 350 | 14.94 | None | 41.25 | 43.11 | 12.51 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 350 | 11.97 | None | 41.22 | 43.09 | 16.06 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 350 | 8.99 | None | 41.3 | 43.07 | 26.69 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 350 | 17.93 | None | 41.33 | 43.12 | 10.73 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2917 | 0.07 | None | 564.49 | 39.48 | 38.18 | - |
| context-32k | 3/3 | 3 | 1/3 | 0 | 28932 | 14.85 | None | 1958.22 | 20.21 | 8.79 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 795 | 0.06 | None | 584.4 | 43.02 | 41.03 | - |
| context-8k | 3/3 | 3 | 2/3 | 0 | 11346 | 0.09 | None | 478.66 | 30.25 | 29.64 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 108 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 93 | 85/93 | 7 | 193 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 146 | 140/146 | 18 | 186 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 39 | 30/39 | 61 | 249 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 106 | 91/106 | 34 | 212 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 11 | - | 19 | 121 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 854 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 70 | 0.08 | None | 1225.86 | 44.05 | 42.43 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 350 | 0.97 | None | 39.97 | 42.95 | 36.92 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 40.41 | 42.98 | 42.62 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 40.75 | 42.99 | 42.62 | - |
