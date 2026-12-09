| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 114.02 | 114.02 | 607.17 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 11.85 | 25.97 | 21.01 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.14 | None | 9.93 | 27.48 | 26.9 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 12.99 | 27.22 | 25.41 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.26 | None | 8.57 | 22.41 | 21.9 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.25 | None | 6.88 | 22.41 | 21.91 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.08 | None | 26.83 | 22.16 | 21.93 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.25 | None | 8.58 | 22.41 | 21.9 | - |
| context-2k | 3/3 | 0 | 0/0 | 3 | 2906 | 2.55 | 2.56 | 1147.18 | 27.34 | 25.61 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 44945 | 34.41 | 34.42 | 1309.68 | 23.02 | 12.97 | - |
| context-512 | 3/3 | 0 | 0/0 | 3 | 805 | 0.6 | 0.66 | 1275.02 | 27.54 | 27.05 | - |
| context-8k | 3/3 | 0 | 0/0 | 3 | 11311 | 7.88 | 7.89 | 1440.74 | 26.37 | 21.9 | - |
| quality-gsm8k | 100/100 | 0 | 0/0 | 100 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 0 | 0/0 | 88 | 139 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-humaneval | 164/164 | 0 | 0/0 | 140 | 195 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-kmmlu | 100/100 | 0 | 0/0 | 92 | 184 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-mmlu-pro | 140/140 | 0 | 0/0 | 128 | 224 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-open-ko | 30/30 | 0 | - | 30 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 0 | 0/0 | 12 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 0 | 0/0 | 12 | 86 | 0.17 | 0.17 | 603.42 | 27.58 | 27.24 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.24 | 0.24 | 984.86 | 27.61 | 26.74 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 12.72 | 27.61 | 27.12 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 13.96 | 27.61 | 27.23 | - |
