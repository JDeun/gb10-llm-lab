# 2026-12-03 · llamacpp · llamacpp-qwen38fn-iq4xs (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | bartowski/Qwen3.8-Flash-Next-GGUF |
| 받은 파일 | Qwen3.8-Flash-Next-IQ4_XS/* (예상 98 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | llamacpp-qwen38fn-iq4xs |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.88 | 0.88 | 244.31 | 0.0 | 1.14 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 52.63 | 36.12 | 31.51 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 49.62 | 37.39 | 37.01 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 50.82 | 37.0 | 35.58 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.54 | None | 240.69 | 21.26 | 20.45 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.46 | None | 31.3 | 21.18 | 20.48 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.18 | None | 52.39 | 20.69 | 20.46 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.53 | None | 253.97 | 21.26 | 20.46 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 0.64 | None | 831.48 | 36.87 | 28.95 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 0.75 | None | 734.75 | 34.49 | 27.33 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.62 | None | 865.95 | 37.16 | 28.81 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.7 | None | 770.86 | 35.61 | 28.55 | - |
| quality-gsm8k | 100/100 | 99 | 96/99 | 1 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 99 | 96/99 | 1 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 149 | 147/149 | 15 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 52 | 48/52 | 48 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 108 | 104/108 | 32 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 21 | - | 9 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.25 | None | 208.47 | 37.48 | 33.76 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.36 | None | 52.56 | 36.5 | 34.82 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 56.78 | 36.51 | 36.09 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 52.0 | 36.51 | 36.16 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 1, 평균 출력 317.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 1, 평균 출력 485.5 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 147/164, 잘림 15, 평균 출력 879.7 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 48/100, 잘림 48, 평균 출력 2475.9 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 104/140, 잘림 32, 평균 출력 1462.2 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 9, 평균 출력 2020.7 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 83.0 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 25.11, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 81.57, "per_request_e2e_tokens_per_s_median": 20.924593593207856, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
