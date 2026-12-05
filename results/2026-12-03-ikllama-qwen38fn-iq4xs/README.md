# 2026-12-03 · ikllama · ikllama-qwen38fn-iq4xs (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | bartowski/Qwen3.8-Flash-Next-GGUF |
| 받은 파일 | Qwen3.8-Flash-Next-IQ4_XS/* (예상 98 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | ikllama-qwen38fn-iq4xs |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.57 | 0.57 | 394.99 | 1000000.0 | 1.76 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 74.71 | 39.39 | 31.92 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 75.39 | 37.96 | 37.35 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 74.9 | 38.39 | 36.17 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 17.12 | None | 74.47 | 38.1 | 10.96 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 13.72 | None | 74.92 | 38.11 | 14.09 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 20.52 | None | 74.53 | 38.11 | 9.4 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 10.31 | None | 74.67 | 38.11 | 23.48 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 1.22 | 3.82 | 727.78 | 36.72 | 23.75 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 2.99 | 61.19 | 671.39 | 34.25 | 16.21 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 1.17 | 1.17 | 707.62 | 37.95 | 23.84 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 1.63 | 14.47 | 682.95 | 35.45 | 22.21 | - |
| quality-gsm8k | 100/100 | 99 | 96/99 | 1 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 99 | 97/99 | 1 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 154 | 151/154 | 10 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 57 | 52/57 | 43 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 110 | 106/110 | 30 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 21 | - | 9 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.37 | 0.46 | 260.0 | 38.51 | 31.91 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 1.32 | 1.32 | 385.59 | 38.09 | 31.83 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 74.46 | 38.11 | 37.57 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 73.61 | 38.11 | 37.52 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 1, 평균 출력 306.9 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 1, 평균 출력 423.2 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 151/164, 잘림 10, 평균 출력 783.0 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 52/100, 잘림 43, 평균 출력 2379.6 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 106/140, 잘림 30, 평균 출력 1418.7 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 9, 평균 출력 1998.0 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 87.3 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 54.5, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 37.58, "per_request_e2e_tokens_per_s_median": 9.403340470954303, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
