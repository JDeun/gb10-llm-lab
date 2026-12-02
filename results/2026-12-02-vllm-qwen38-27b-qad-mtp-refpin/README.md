# 2026-12-03 · vllm · vllm-qwen38-27b-qad-mtp-refpin (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/Qwen3.8-27B-NVFP4-QAD |
| 받은 파일 | 전체/엔진 기본 (예상 20 GB) |
| 엔진 옵션 | `--max-model-len 131072 --gpu-memory-utilization 0.45 --max-num-seqs 8 --enable-prefix-caching --tool-call-parser qwen3_xml --enable-auto-tool-choice --reasoning-parser qwen3 --speculative-config {"method":"mtp","num_speculative_tokens":3} --quantization modelopt` |
| API 별칭 | vllm-qwen38-27b-qad-mtp-refpin |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "capacity-cap1": "ok",
 "capacity-cap16": "ok",
 "capacity-cap64": "ok",
 "capacity-cap256": "ok",
 "sanity-512": "ok",
 "context-512": "ok",
 "context-2k": "ok",
 "context-8k": "ok",
 "context-32k": "ok",
 "context-60k": "ok",
 "throughput-1": "ok",
 "throughput-2": "ok",
 "throughput-3": "ok",
 "concurrency1": "ok",
 "concurrency4": "ok",
 "concurrency8": "ok",
 "quality": "step_timeout_28800s"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.18 | None | None | None | 5.61 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.53 | None | None | None | 8.48 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.16 | None | None | None | 10.27 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.16 | None | None | None | 10.19 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 210 | 0.16 | None | None | None | 10.26 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.49 | None | None | None | 9.06 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.49 | None | None | None | 9.06 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.48 | None | None | None | 9.06 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.47 | None | None | None | 9.07 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 210 | 0.71 | None | None | None | 7.86 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 210 | 0.69 | None | None | None | 7.87 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 210 | 0.56 | None | None | None | 7.88 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 210 | 0.71 | None | None | None | 7.86 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 210 | 0.69 | None | None | None | 7.86 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 210 | 0.69 | None | None | None | 7.87 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 210 | 0.69 | None | None | None | 7.87 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 210 | 0.69 | None | None | None | 7.87 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 1.05 | None | None | None | 8.54 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 1.21 | None | None | None | 8.3 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.37 | None | None | None | 9.82 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82071 | 2.18 | None | None | None | 7.26 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.76 | None | None | None | 9.06 | - |
| quality-gsm8k | 100/100 | 100 | 97/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 140 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 124 | 109/124 | 15 | 227 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.23 | None | None | None | 10.16 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.16 | None | None | None | 10.23 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.16 | None | None | None | 10.25 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.16 | None | None | None | 10.26 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 97/100, 잘림 0, 평균 출력 433.3 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 437.0 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 109/140, 잘림 15, 평균 출력 3469.8 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 49.92, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 10.26, "per_request_e2e_tokens_per_s_median": 10.25745150898929, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 56.57, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 36.2, "per_request_e2e_tokens_per_s_median": 9.099194207361816, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 65.14, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 62.88, "per_request_e2e_tokens_per_s_median": 7.941573833373948, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
