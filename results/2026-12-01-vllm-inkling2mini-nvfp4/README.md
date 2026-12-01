# 2026-12-01 · vllm · vllm-inkling2mini-nvfp4 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | thinkingmachines/Inkling-2-Mini |
| 받은 파일 | 전체/엔진 기본 (예상 20 GB) |
| 엔진 옵션 | `--max-model-len 131072 --max-num-seqs 4 --gpu-memory-utilization 0.7` |
| API 별칭 | vllm-inkling2mini-nvfp4 |
| 측정 프로필 | full |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "capacity-cap1": "ok",
 "capacity-cap16": "ok",
 "capacity-cap64": "ok",
 "capacity-cap256": "ok",
 "sanity-512": "ok",
 "sanity-2048": "ok",
 "context-512": "ok",
 "context-2k": "ok",
 "context-8k": "ok",
 "context-32k": "ok",
 "context-60k": "ok",
 "throughput-1": "ok",
 "throughput-2": "ok",
 "throughput-3": "ok",
 "concurrency4": "ok",
 "quality": "step_timeout_28800s",
 "vision-check": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 262 | None | None | None | None | 0.11 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 262 | 1.2 | None | None | None | 10.33 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 262 | 0.13 | None | None | None | 37.13 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.59 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 262 | 2.14 | None | None | None | 22.12 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 262 | 2.14 | None | None | None | 22.13 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 262 | 2.14 | None | None | None | 22.14 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 262 | 2.17 | None | None | None | 22.09 | - |
| context-2k | 3/3 | 3 | 0/3 | 0 | 2523 | 1.83 | None | None | None | 18.18 | - |
| context-32k | 3/3 | 3 | 0/3 | 0 | 39544 | 2.13 | None | None | None | 16.14 | - |
| context-512 | 3/3 | 3 | 0/3 | 0 | 676 | 1.84 | None | None | None | 19.57 | - |
| context-60k | 3/3 | 3 | 0/3 | 0 | 72170 | 2.18 | None | None | None | 14.88 | - |
| context-8k | 3/3 | 3 | 0/3 | 0 | 9914 | 0.29 | None | None | None | 31.59 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 97 | 92/97 | 3 | 138 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 56 | 50/56 | 44 | 191 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 105 | 99/105 | 35 | 193 | None | None | None | None | None | - |
| sanity-2048 | 12/12 | 12 | 0/12 | 0 | 53 | 0.18 | None | None | None | 34.73 | - |
| sanity-512 | 12/12 | 12 | 0/12 | 0 | 53 | 1.76 | None | None | None | 23.59 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.93 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.95 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 262 | 0.12 | None | None | None | 36.95 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 436.9 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 92/100, 잘림 3, 평균 출력 1145.6 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 50/100, 잘림 44, 평균 출력 8551.0 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 99/140, 잘림 35, 평균 출력 5441.4 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 23.89, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 85.74, "per_request_e2e_tokens_per_s_median": 25.632827585605874, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `vision-check.json`: `{"cases": 3, "passed": 0, "errors": 0}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
