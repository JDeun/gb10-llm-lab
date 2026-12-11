| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 2.11 | None | None | None | 0.47 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | None | None | 14.08 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.02 | None | None | None | 15.28 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.02 | None | None | None | 16.95 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 27.66 | None | None | None | 9.46 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 46.82 | None | None | None | 4.14 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 34.52 | None | None | None | 5.83 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 40.47 | None | None | None | 4.74 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 7.27 | None | None | None | 6.54 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 282.55 | None | None | None | 0.29 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 2.78 | None | None | None | 8.81 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 33.03 | None | None | None | 2.48 | - |
| quality-gsm8k | 100/100 | 99 | 96/99 | 1 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 146 | 142/146 | 11 | 194 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-kmmlu | 100/100 | 40 | 37/40 | 29 | 165 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-mmlu-pro | 140/140 | 94 | 90/94 | 18 | 224 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-open-ko | 30/30 | 17 | 0/0 | 6 | 100 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 1.44 | None | None | None | 14.19 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 2.17 | None | None | None | 16.0 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.86 | None | None | None | 18.5 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 1.67 | None | None | None | 15.11 | - |
