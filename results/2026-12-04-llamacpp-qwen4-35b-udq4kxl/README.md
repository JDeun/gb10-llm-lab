# 2026-12-04 · llamacpp · llamacpp-qwen4-35b-udq4kxl (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/Qwen4-35B-A3B-GGUF |
| 받은 파일 | UD-Q4_K_XL/* (예상 36 GB) |
| 엔진 옵션 | `` |
| API 별칭 | llamacpp-qwen4-35b-udq4kxl |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 181 | 0.71 | 0.71 | 268.02 | 0.0 | 1.42 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 88.68 | 50.56 | 44.56 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 86.73 | 52.92 | 52.45 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 181 | 0.06 | None | 87.88 | 53.11 | 51.29 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 181 | 0.31 | 0.44 | 494.72 | 34.24 | 33.02 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 181 | 0.31 | 0.44 | 495.1 | 34.24 | 33.02 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 181 | 0.13 | None | 75.63 | 33.59 | 33.15 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 181 | 0.13 | None | 56.51 | 33.59 | 33.15 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2876 | 0.32 | None | 1728.86 | 51.41 | 31.42 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44915 | 0.38 | 22.11 | 1535.63 | 48.25 | 37.32 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 775 | 0.32 | None | 1749.98 | 52.07 | 32.76 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82041 | 0.4 | 42.33 | 1417.31 | 45.87 | 34.69 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11281 | 0.33 | None | 1653.73 | 52.58 | 32.73 | - |
| quality-gsm8k | 100/100 | 100 | 96/100 | 0 | 94 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 110 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 162 | 156/162 | 2 | 165 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 76 | 59/76 | 24 | 147 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 134 | 117/134 | 6 | 197 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 72 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 654 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 56 | 0.16 | None | 344.4 | 52.48 | 40.2 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 181 | 0.44 | None | 85.2 | 52.31 | 48.15 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 92.72 | 51.94 | 51.36 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 181 | 0.07 | None | 81.95 | 51.91 | 51.33 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 274.8 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 302.2 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 156/164, 잘림 2, 평균 출력 699.9 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 59/100, 잘림 24, 평균 출력 5820.0 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 117/140, 잘림 6, 평균 출력 1663.9 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 2629.3 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 64.8 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 15.54, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 131.79, "per_request_e2e_tokens_per_s_median": 33.46993873104812, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
