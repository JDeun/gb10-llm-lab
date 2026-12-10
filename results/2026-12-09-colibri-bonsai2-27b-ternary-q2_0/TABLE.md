| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.78 | None | None | None | 1.28 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.71 | None | None | None | 12.11 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.71 | None | None | None | 22.78 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.7 | None | None | None | 19.5 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 17.68 | None | None | None | 14.13 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 29.19 | None | None | None | 6.57 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 34.87 | None | None | None | 5.61 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 23.46 | None | None | None | 8.47 | - |
| context-2k | 3/3 | 0 | 0/0 | 3 | 2906 | 12.16 | None | None | None | 15.17 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 44945 | 1370.46 | None | None | None | 0.64 | - |
| context-512 | 3/3 | 0 | 0/0 | 3 | 805 | 2.6 | None | None | None | 20.8 | - |
| context-8k | 3/3 | 0 | 0/0 | 3 | 11311 | 102.26 | None | None | None | 5.33 | - |
| quality-gsm8k | 100/100 | 0 | 0/0 | 44 | 123 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-hrm8k-gsm8k | 100/100 | 0 | 0/0 | 44 | 140 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| sanity-512 | 12/12 | 0 | 0/0 | 12 | 86 | 0.37 | None | None | None | 23.75 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.72 | None | None | None | 22.66 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.72 | None | None | None | 22.65 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.72 | None | None | None | 22.65 | - |
