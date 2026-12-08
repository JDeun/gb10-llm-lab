| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.42 | 0.42 | 540.94 | 1000000.0 | 2.35 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 82.46 | 26.97 | 23.19 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 80.41 | 25.9 | 25.64 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 81.9 | 26.12 | 25.12 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 20.19 | None | 75.49 | 25.83 | 9.58 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 30.21 | None | 74.79 | 25.76 | 6.38 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 15.18 | None | 74.59 | 25.78 | 15.99 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 25.17 | None | 75.83 | 25.69 | 7.44 | - |
| context-2k | 3/3 | 0 | 0/0 | 3 | 2906 | 1.08 | 3.44 | 829.66 | 24.67 | 23.9 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 44945 | 2.76 | 53.86 | 726.7 | 17.34 | 16.54 | - |
| context-512 | 3/3 | 0 | 0/0 | 3 | 805 | 1.21 | 1.21 | 836.99 | 25.38 | 24.67 | - |
| context-8k | 3/3 | 0 | 0/0 | 3 | 11311 | 1.41 | 12.68 | 798.27 | 22.89 | 22.2 | - |
| quality-gsm8k | 100/100 | 0 | 0/0 | 100 | 124 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 0 | 0/0 | 12 | 86 | 0.38 | 0.43 | 389.87 | 25.67 | 25.18 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 2.16 | 2.16 | 431.64 | 25.56 | 21.03 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.21 | None | 72.92 | 25.56 | 25.02 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 77.12 | 25.45 | 25.19 | - |
