# 2026-12-23 · vllm · kvcontrol-vllm-qwen36-35b-a3b-pin-rep1 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 23 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --kv-cache-dtype fp8 --attention-backend flashinfer --moe-backend marlin --gpu-memory-utilization 0.6 --max-num-seqs 16 --max-num-batched-tokens 8192 --enable-chunked-prefill --async-scheduling --enable-prefix-caching --reasoning-parser qwen3 --speculative-config {"method":"mtp","num_speculative_tokens":3,"moe_backend":"triton"} --enable-auto-tool-choice --tool-call-parser qwen3_xml --kv-cache-memory-bytes 28000000000` |
| API 별칭 | kvcontrol-vllm-qwen36-35b-a3b-pin-rep1 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 168 | 0.42 | None | None | None | 2.39 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 168 | 0.46 | None | None | None | 29.68 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 107.47 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 102.32 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 168 | 0.1 | None | None | None | 90.91 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 168 | 0.84 | None | None | None | 16.95 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 168 | 0.87 | None | None | None | 17.14 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 168 | 0.85 | None | None | None | 16.5 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 168 | 0.88 | None | None | None | 17.13 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 168 | 0.73 | None | None | None | 17.62 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 168 | 0.82 | None | None | None | 16.9 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 168 | 0.87 | None | None | None | 16.87 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 168 | 0.93 | None | None | None | 17.08 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 168 | 0.97 | None | None | None | 17.2 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 168 | 0.87 | None | None | None | 16.96 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 168 | 0.84 | None | None | None | 17.29 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 168 | 0.88 | None | None | None | 16.95 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 168 | 0.89 | None | None | None | 16.85 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 168 | 0.87 | None | None | None | 16.96 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 168 | 0.9 | None | None | None | 17.27 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 168 | 0.99 | None | None | None | 17.48 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 168 | 0.41 | None | None | None | 30.01 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 168 | 0.41 | None | None | None | 29.72 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 168 | 0.43 | None | None | None | 30.75 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 168 | 0.42 | None | None | None | 29.55 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 168 | 0.54 | None | None | None | 22.05 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 168 | 0.72 | None | None | None | 22.49 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 168 | 0.67 | None | None | None | 22.03 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 168 | 0.71 | None | None | None | 22.61 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 168 | 0.59 | None | None | None | 21.83 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 168 | 0.71 | None | None | None | 22.66 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 168 | 0.74 | None | None | None | 22.32 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 168 | 0.61 | None | None | None | 21.57 | - |
| sanity-512 | 12/12 | 10 | 10/10 | 2 | 44 | 0.08 | None | None | None | 139.14 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 117.26 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 111.38 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 110.37 | - |

- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 5.75, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 89.02, "per_request_e2e_tokens_per_s_median": 103.98333080495266, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 31.18, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 262.7, "per_request_e2e_tokens_per_s_median": 17.181842559424826, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 17.34, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 118.1, "per_request_e2e_tokens_per_s_median": 30.62042234125044, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 23.84, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 171.81, "per_request_e2e_tokens_per_s_median": 22.429415971416407, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
