# 2026-12-11 · magnitude · magnitude-qwen38fn-gsqrco-iq3s (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| 받은 파일 | IQ3_S/* (예상 84 GB) |
| 엔진 옵션 | `` |
| API 별칭 | hf:ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF/IQ3_S/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 215.46 | 215.46 | 359.21 | 0.0 | 0.0 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.07 | None | 23.7 | 32.66 | 27.23 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.07 | None | 23.76 | 33.61 | 33.16 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.07 | None | 25.04 | 33.53 | 31.81 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.17 | None | 18.2 | 24.45 | 24.04 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.07 | None | 24.41 | 24.32 | 24.09 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.16 | None | 16.36 | 24.45 | 24.06 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.15 | None | 18.28 | 24.45 | 24.08 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 2.84 | 2.94 | 998.62 | 33.11 | 13.69 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 41.34 | 41.38 | 1089.7 | 32.28 | 1.99 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.81 | 0.93 | 894.17 | 34.36 | 20.5 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82071 | 87.39 | 87.71 | 936.99 | 31.68 | 1.01 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 9.13 | 9.18 | 1236.83 | 33.09 | 8.63 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 99 | 96/99 | 1 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 153 | 151/153 | 11 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 56 | 50/56 | 44 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 108 | 104/108 | 32 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 23 | - | 7 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.34 | 0.35 | 274.03 | 34.21 | 29.86 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.05 | None | 30.9 | 34.47 | 34.06 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.06 | None | 27.81 | 34.47 | 34.03 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.07 | None | 21.09 | 34.48 | 33.86 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 1, 평균 출력 347.0 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 1, 평균 출력 446.3 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 151/164, 잘림 11, 평균 출력 885.4 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 50/100, 잘림 44, 평균 출력 2367.2 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 104/140, 잘림 32, 평균 출력 1428.4 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 7, 평균 출력 1965.3 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 79.9 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 21.3, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 96.14, "per_request_e2e_tokens_per_s_median": 24.07142876352258, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
