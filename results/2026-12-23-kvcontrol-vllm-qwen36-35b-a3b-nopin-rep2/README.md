# 2026-12-23 · vllm · kvcontrol-vllm-qwen36-35b-a3b-nopin-rep2 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 23 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --kv-cache-dtype fp8 --attention-backend flashinfer --moe-backend marlin --gpu-memory-utilization 0.6 --max-num-seqs 16 --max-num-batched-tokens 8192 --enable-chunked-prefill --async-scheduling --enable-prefix-caching --reasoning-parser qwen3 --speculative-config {"method":"mtp","num_speculative_tokens":3,"moe_backend":"triton"} --enable-auto-tool-choice --tool-call-parser qwen3_xml` |
| API 별칭 | kvcontrol-vllm-qwen36-35b-a3b-nopin-rep2 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 168 | 0.41 | None | None | None | 2.47 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 168 | 0.47 | None | None | None | 29.02 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 108.6 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 101.29 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 168 | 0.13 | None | None | None | 99.34 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 168 | 0.57 | None | None | None | 30.18 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 168 | 0.54 | None | None | None | 29.23 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 168 | 0.5 | None | None | None | 30.07 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 168 | 0.58 | None | None | None | 29.11 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 168 | 0.49 | None | None | None | 28.65 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 168 | 0.57 | None | None | None | 28.78 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 168 | 0.48 | None | None | None | 29.16 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 168 | 0.55 | None | None | None | 28.69 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 168 | 0.52 | None | None | None | 29.67 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 168 | 0.57 | None | None | None | 29.02 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 168 | 0.57 | None | None | None | 29.77 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 168 | 0.56 | None | None | None | 29.58 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 168 | 0.57 | None | None | None | 30.15 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 168 | 0.31 | None | None | None | 29.1 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 168 | 0.55 | None | None | None | 28.81 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 168 | 0.49 | None | None | None | 29.21 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 168 | 0.24 | None | None | None | 61.55 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 168 | 0.22 | None | None | None | 65.19 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 168 | 0.23 | None | None | None | 61.93 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 168 | 0.23 | None | None | None | 61.85 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 168 | 0.37 | None | None | None | 44.22 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 168 | 0.24 | None | None | None | 45.46 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 168 | 0.33 | None | None | None | 44.84 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 168 | 0.26 | None | None | None | 42.49 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 168 | 0.28 | None | None | None | 42.14 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 168 | 0.25 | None | None | None | 43.82 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 168 | 0.28 | None | None | None | 43.77 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 168 | 0.32 | None | None | None | 44.73 | - |
| sanity-512 | 12/12 | 11 | 11/11 | 1 | 44 | 0.08 | None | None | None | 132.71 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 168 | 0.1 | None | None | None | 113.2 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 168 | 0.12 | None | None | None | 103.55 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 168 | 0.1 | None | None | None | 103.46 | - |

- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 5.16, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 99.29, "per_request_e2e_tokens_per_s_median": 101.26967195151818, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 18.04, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 454.14, "per_request_e2e_tokens_per_s_median": 29.275780618671188, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 8.37, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 244.59, "per_request_e2e_tokens_per_s_median": 65.02938469183796, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 12.3, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 333.09, "per_request_e2e_tokens_per_s_median": 46.37974143317456, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
