# 2026-12-10 · ikllama · ikllama-ling-3.0-flash-q4km (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | AtomicChat/Ling-3.0-flash-GGUF |
| 받은 파일 | Q4_K_M_STOCK/* (예상 75 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | ikllama-ling-3.0-flash-q4km |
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
 "throughput-1": "ok",
 "throughput-2": "ok",
 "throughput-3": "ok",
 "concurrency4": "ok",
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 223 | 0.57 | 0.57 | 418.11 | 1000000.0 | 1.74 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 89.08 | 51.05 | 39.95 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 89.46 | 49.69 | 48.85 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 89.63 | 49.96 | 46.77 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 223 | 13.0 | None | 89.06 | 50.16 | 14.43 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 223 | 7.84 | None | 89.98 | 50.16 | 30.86 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 223 | 15.59 | None | 89.02 | 50.15 | 12.37 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 223 | 10.43 | None | 88.76 | 50.16 | 18.53 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2878 | 1.02 | 3.15 | 843.4 | 49.59 | 24.62 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 774 | 0.99 | 1.03 | 805.21 | 49.85 | 24.31 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11251 | 1.29 | 11.98 | 811.27 | 48.42 | 21.99 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 93 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 121 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 161 | 156/161 | 3 | 167 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 84 | 64/84 | 16 | 167 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 120 | 93/120 | 20 | 194 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 28 | - | 2 | 80 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 747 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 54 | 0.27 | 0.31 | 253.21 | 51.15 | 37.86 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 223 | 0.6 | 0.6 | 537.7 | 50.18 | 44.9 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 223 | 0.09 | None | 90.16 | 50.12 | 49.25 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 223 | 0.08 | None | 90.24 | 50.14 | 49.35 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 1, 평균 출력 382.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 292.7 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 156/164, 잘림 3, 평균 출력 788.9 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 64/100, 잘림 16, 평균 출력 1445.2 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 93/140, 잘림 20, 평균 출력 1349.5 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 2, 평균 출력 1454.1 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 80.6 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 41.42, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 49.44, "per_request_e2e_tokens_per_s_median": 12.377381592310304, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
