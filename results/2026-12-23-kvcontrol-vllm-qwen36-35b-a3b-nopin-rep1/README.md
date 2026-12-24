# 2026-12-23 · vllm · kvcontrol-vllm-qwen36-35b-a3b-nopin-rep1 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 23 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --kv-cache-dtype fp8 --attention-backend flashinfer --moe-backend marlin --gpu-memory-utilization 0.6 --max-num-seqs 16 --max-num-batched-tokens 8192 --enable-chunked-prefill --async-scheduling --enable-prefix-caching --reasoning-parser qwen3 --speculative-config {"method":"mtp","num_speculative_tokens":3,"moe_backend":"triton"} --enable-auto-tool-choice --tool-call-parser qwen3_xml` |
| API 별칭 | kvcontrol-vllm-qwen36-35b-a3b-nopin-rep1 |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "capacity-cap1": "ok",
 "capacity-cap16": "ok",
 "capacity-cap64": "ok",
 "capacity-cap256": "ok",
 "sanity-512": "ok",
 "throughput-1": "ok",
 "throughput-2": "ok",
 "throughput-3": "ok",
 "concurrency1": "ok",
 "concurrency4": "ok",
 "concurrency8": "ok",
 "concurrency16": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 168 | 0.46 | None | None | None | 2.18 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 168 | 0.65 | None | None | None | 21.73 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 168 | 0.15 | None | None | None | 96.44 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 168 | 0.11 | None | None | None | 84.93 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 168 | 0.13 | None | None | None | 50.89 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 168 | 0.51 | None | None | None | 24.08 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 168 | 0.54 | None | None | None | 23.87 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 168 | 0.66 | None | None | None | 23.71 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 168 | 0.51 | None | None | None | 24.14 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 168 | 0.69 | None | None | None | 23.42 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 168 | 0.67 | None | None | None | 24.92 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 168 | 0.63 | None | None | None | 23.82 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 168 | 0.65 | None | None | None | 23.76 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 168 | 0.53 | None | None | None | 24.01 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 168 | 0.48 | None | None | None | 24.22 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 168 | 0.65 | None | None | None | 23.43 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 168 | 0.55 | None | None | None | 24.14 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 168 | 0.44 | None | None | None | 23.57 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 168 | 0.41 | None | None | None | 25.07 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 168 | 0.71 | None | None | None | 23.84 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 168 | 0.51 | None | None | None | 24.39 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 168 | 0.37 | None | None | None | 35.12 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 35.38 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 168 | 0.37 | None | None | None | 35.24 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 168 | 0.39 | None | None | None | 36.04 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 168 | 0.44 | None | None | None | 29.83 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 168 | 0.46 | None | None | None | 30.03 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 168 | 0.44 | None | None | None | 28.59 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 168 | 0.51 | None | None | None | 30.48 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 168 | 0.47 | None | None | None | 28.3 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 168 | 0.41 | None | None | None | 29.91 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 168 | 0.43 | None | None | None | 29.19 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 168 | 0.5 | None | None | None | 28.11 | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 44 | 0.1 | None | None | None | 90.89 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 168 | 0.14 | None | None | None | 53.42 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 168 | 0.15 | None | None | None | 53.98 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 168 | 0.12 | None | None | None | 53.0 | - |

- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 10.12, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 50.61, "per_request_e2e_tokens_per_s_median": 54.67028407132485, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 22.01, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 372.22, "per_request_e2e_tokens_per_s_median": 24.030417836600158, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 14.61, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 140.22, "per_request_e2e_tokens_per_s_median": 35.4973883363455, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 18.26, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 224.31, "per_request_e2e_tokens_per_s_median": 29.586506516310845, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
