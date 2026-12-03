# 2026-12-03 · vllm · vllm-qwen38-27b-qad-mtp-nothink-matched (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/Qwen3.8-27B-NVFP4-QAD |
| 받은 파일 | 전체/엔진 기본 (예상 20 GB) |
| 엔진 옵션 | `--max-model-len 65536 --kv-cache-dtype fp8 --gpu-memory-utilization 0.6 --max-num-seqs 16 --max-num-batched-tokens 8192 --enable-chunked-prefill --async-scheduling --enable-prefix-caching --reasoning-parser qwen3 --speculative-config {"method":"mtp","num_speculative_tokens":3} --enable-auto-tool-choice --tool-call-parser qwen3_xml --quantization modelopt` |
| API 별칭 | vllm-qwen38-27b-qad-mtp-nothink-matched |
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
 "concurrency16": "ok",
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 170 | 0.16 | None | None | None | 6.14 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 170 | 0.51 | None | None | None | 8.5 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 170 | 0.16 | None | None | None | 10.22 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 170 | 0.15 | None | None | None | 10.16 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 170 | 0.15 | None | None | None | 10.24 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 170 | 0.96 | None | None | None | 6.17 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 170 | 0.98 | None | None | None | 6.17 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 170 | 0.96 | None | None | None | 6.17 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 170 | 0.96 | None | None | None | 6.17 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 170 | 0.99 | None | None | None | 6.16 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 170 | 0.96 | None | None | None | 6.17 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 170 | 0.92 | None | None | None | 6.17 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 170 | 1.0 | None | None | None | 6.16 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 170 | 0.95 | None | None | None | 6.17 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 170 | 0.95 | None | None | None | 6.17 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 170 | 0.96 | None | None | None | 6.17 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 170 | 0.93 | None | None | None | 6.17 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 170 | 0.55 | None | None | None | 6.18 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 170 | 0.97 | None | None | None | 6.17 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 170 | 0.91 | None | None | None | 6.18 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 170 | 0.91 | None | None | None | 6.18 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 170 | 0.39 | None | None | None | 9.16 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 170 | 0.39 | None | None | None | 9.14 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 170 | 0.39 | None | None | None | 9.14 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 170 | 0.39 | None | None | None | 9.13 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 170 | 0.6 | None | None | None | 7.96 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 170 | 0.49 | None | None | None | 7.97 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 170 | 0.58 | None | None | None | 7.97 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 170 | 0.6 | None | None | None | 7.96 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 170 | 0.59 | None | None | None | 7.96 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 170 | 0.6 | None | None | None | 7.96 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 170 | 0.59 | None | None | None | 7.96 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 170 | 0.58 | None | None | None | 7.97 | - |
| quality-gsm8k | 100/100 | 100 | 96/100 | 0 | 84 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 93/100 | 0 | 100 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 157/164 | 0 | 154 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 100 | 65/100 | 0 | 137 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 140 | 121/140 | 0 | 187 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 62 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 758 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 11/12 | 0 | 46 | 0.22 | None | None | None | 8.61 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 170 | 0.15 | None | None | None | 10.24 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 170 | 0.15 | None | None | None | 10.24 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 170 | 0.15 | None | None | None | 10.25 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 337.8 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 93/100, 잘림 0, 평균 출력 241.1 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 157/164, 잘림 0, 평균 출력 253.4 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 65/100, 잘림 0, 평균 출력 796.7 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 121/140, 잘림 0, 평균 출력 1382.5 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 1047.3 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 43.4 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 49.98, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 10.24, "per_request_e2e_tokens_per_s_median": 10.24702857263139, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 83.19, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 98.47, "per_request_e2e_tokens_per_s_median": 6.169662306383606, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 56.05, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 36.54, "per_request_e2e_tokens_per_s_median": 9.138958983236407, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 64.33, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 63.67, "per_request_e2e_tokens_per_s_median": 7.965066768332995, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
