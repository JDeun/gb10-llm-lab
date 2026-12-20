# 2026-12-20 · magnitude · magnitude-muse-glimmer-1.5-30b-int4 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-GGUF |
| 받은 파일 | Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf (예상 16 GB) |
| 엔진 옵션 | `-c 32768` |
| API 별칭 | hf:google/gemma-4-31B-it-qat-q4_0-gguf/gemma-4-31B_q4_0-it.gguf |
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
 "throughput-1": "ok",
 "throughput-2": "ok",
 "throughput-3": "ok",
 "concurrency4": "ok",
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 180 | None | None | 329.78 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 180 | 0.56 | None | 3.48 | 12.18 | 9.34 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 180 | 0.63 | None | 2.78 | 12.3 | 12.03 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 180 | 0.58 | None | 3.3 | 12.3 | 11.4 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 180 | 1.35 | None | 1.65 | 11.35 | 10.83 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 180 | 1.29 | None | 4.17 | 11.01 | 10.84 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 180 | 1.35 | None | 1.94 | 11.35 | 10.83 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 180 | 1.34 | None | 1.94 | 11.35 | 10.83 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2900 | 4.19 | 4.29 | 724.36 | 11.93 | 10.39 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45253 | 1.41 | 68.19 | 241.04 | 9.7 | 9.3 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 776 | 0.75 | 1.27 | 38.89 | 12.1 | 11.85 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11330 | 5.26 | 13.2 | 633.74 | 11.42 | 7.88 | - |
| quality-gsm8k | 100/100 | 97 | 94/97 | 3 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 107 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 156 | 156/156 | 8 | 163 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 91 | 75/91 | 9 | 154 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 99 | 92/99 | 41 | 195 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 71 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 494 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 51 | 0.4 | 0.48 | 368.48 | 12.36 | 12.11 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 180 | 0.67 | 0.67 | 465.48 | 12.26 | 11.98 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 180 | 0.48 | None | 4.94 | 12.26 | 12.08 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 180 | 0.49 | None | 4.54 | 12.26 | 12.07 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 94/100, 잘림 3, 평균 출력 849.4 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 537.3 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 156/164, 잘림 8, 평균 출력 1363.1 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 75/100, 잘림 9, 평균 출력 1429.7 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 92/140, 잘림 41, 평균 출력 2435.4 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 1343.6 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 121.8 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 47.28, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 43.32, "per_request_e2e_tokens_per_s_median": 10.878263280945761, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
