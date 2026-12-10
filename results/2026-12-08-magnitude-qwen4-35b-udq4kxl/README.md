# 2026-12-08 · magnitude · magnitude-qwen4-35b-udq4kxl (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/Qwen4-35B-A3B-GGUF |
| 받은 파일 | UD-Q4_K_XL/* (예상 36 GB) |
| 엔진 옵션 | `` |
| API 별칭 | hf:unsloth/Qwen4-35B-A3B-GGUF/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf |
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
 "concurrency4": "ok",
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 181 | 151.37 | 151.37 | 442.61 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 27.7 | 56.31 | 43.61 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 181 | 0.11 | None | 22.47 | 59.44 | 57.23 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 31.68 | 58.72 | 54.68 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 181 | 0.1 | None | 42.23 | 37.09 | 36.47 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 181 | 0.1 | None | 45.76 | 37.01 | 36.35 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 181 | 0.15 | None | 14.36 | 37.23 | 36.4 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 181 | 0.15 | None | 14.38 | 37.23 | 36.45 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2876 | 1.5 | 1.53 | 1922.67 | 54.92 | 12.1 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44915 | 22.72 | 22.73 | 1986.98 | 54.36 | 2.19 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 775 | 0.35 | 0.41 | 2167.13 | 58.15 | 31.96 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82041 | 50.11 | 50.11 | 1643.12 | 53.23 | 1.17 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11281 | 4.83 | 4.88 | 2348.24 | 55.12 | 5.02 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 94 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 95/100 | 0 | 110 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 161 | 159/161 | 3 | 165 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 68 | 55/68 | 32 | 147 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 132 | 121/132 | 8 | 197 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 24 | - | 6 | 72 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 654 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 56 | 0.13 | 0.19 | 517.69 | 58.79 | 47.06 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 181 | 0.05 | None | 47.7 | 59.79 | 58.73 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 47.47 | 59.82 | 58.29 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 181 | 0.04 | None | 47.58 | 59.82 | 58.47 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 1, 평균 출력 285.3 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 286.3 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 159/164, 잘림 3, 평균 출력 495.7 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 55/100, 잘림 32, 평균 출력 2067.5 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 121/140, 잘림 8, 평균 출력 978.2 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 6, 평균 출력 2377.7 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 11/12, 잘림 0, 평균 출력 78.6 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 14.08, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 145.41, "per_request_e2e_tokens_per_s_median": 36.4405876627208, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
