# 2026-12-23 · vllm · kvcontrol-vllm-qwen36-35b-a3b-pin-rep2 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/Qwen3.6-35B-A3B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 23 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --kv-cache-dtype fp8 --attention-backend flashinfer --moe-backend marlin --gpu-memory-utilization 0.6 --max-num-seqs 16 --max-num-batched-tokens 8192 --enable-chunked-prefill --async-scheduling --enable-prefix-caching --reasoning-parser qwen3 --speculative-config {"method":"mtp","num_speculative_tokens":3,"moe_backend":"triton"} --enable-auto-tool-choice --tool-call-parser qwen3_xml --kv-cache-memory-bytes 28000000000` |
| API 별칭 | kvcontrol-vllm-qwen36-35b-a3b-pin-rep2 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 168 | 0.39 | None | None | None | 2.55 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 168 | 0.5 | None | None | None | 27.78 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 168 | 0.1 | None | None | None | 104.7 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 102.73 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 168 | 0.1 | None | None | None | 107.12 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 34.7 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 168 | 0.33 | None | None | None | 34.92 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 168 | 0.31 | None | None | None | 34.69 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 168 | 0.4 | None | None | None | 34.77 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 35.5 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 168 | 0.4 | None | None | None | 34.98 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 168 | 0.31 | None | None | None | 34.32 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 168 | 0.3 | None | None | None | 34.6 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 168 | 0.37 | None | None | None | 35.24 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 168 | 0.38 | None | None | None | 34.76 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 168 | 0.37 | None | None | None | 34.66 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 168 | 0.33 | None | None | None | 34.5 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 34.99 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 168 | 0.38 | None | None | None | 34.79 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 35.69 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 168 | 0.36 | None | None | None | 34.35 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 168 | 0.21 | None | None | None | 66.42 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 168 | 0.2 | None | None | None | 67.08 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 168 | 0.2 | None | None | None | 67.7 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 168 | 0.22 | None | None | None | 67.65 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 168 | 0.27 | None | None | None | 50.05 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 168 | 0.29 | None | None | None | 46.91 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 168 | 0.28 | None | None | None | 48.15 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 48.02 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 168 | 0.28 | None | None | None | 48.66 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 168 | 0.19 | None | None | None | 50.11 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 168 | 0.31 | None | None | None | 47.78 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 168 | 0.26 | None | None | None | 48.91 | - |
| sanity-512 | 12/12 | 10 | 10/10 | 2 | 44 | 0.07 | None | None | None | 134.67 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 168 | 0.1 | None | None | None | 116.32 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 107.88 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 103.66 | - |

- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 4.79, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 106.85, "per_request_e2e_tokens_per_s_median": 112.39357561051567, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 15.08, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 543.08, "per_request_e2e_tokens_per_s_median": 34.8936217770413, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 7.73, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 264.91, "per_request_e2e_tokens_per_s_median": 69.21738464676153, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 10.93, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 374.68, "per_request_e2e_tokens_per_s_median": 47.85142320218027, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
