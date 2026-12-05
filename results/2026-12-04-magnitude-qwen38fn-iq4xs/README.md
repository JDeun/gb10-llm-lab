# 2026-12-04 · magnitude · magnitude-qwen38fn-iq4xs (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | bartowski/Qwen3.8-Flash-Next-GGUF |
| 받은 파일 | Qwen3.8-Flash-Next-IQ4_XS/* (예상 98 GB) |
| 엔진 옵션 | `` |
| API 별칭 | hf:bartowski/Qwen3.8-Flash-Next-GGUF/Qwen3.8-Flash-Next-IQ4_XS/Qwen3.8-Flash-Next-IQ4_XS-00001-of-00003.gguf |
| 측정 프로필 | slow |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "capacity-cap1": "ok",
 "capacity-cap16": "ok",
 "capacity-cap64": "ok",
 "sanity-512": "ok",
 "context-512": "ok",
 "context-2k": "ok",
 "context-8k": "ok",
 "context-32k": "ok",
 "throughput-1": "ok",
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 223.97 | 223.97 | 192.02 | 0.0 | 0.0 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.41 | None | 14.76 | 36.51 | 23.24 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.13 | None | 24.12 | 38.62 | 34.25 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 2.96 | 3.08 | 970.62 | 38.76 | 16.86 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 48.32 | 52.93 | 931.96 | 38.08 | 2.02 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 1.01 | 1.03 | 856.17 | 40.29 | 26.2 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 9.27 | 9.35 | 1225.26 | 38.56 | 8.13 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 159 | 154/159 | 5 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 71 | 58/71 | 29 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 126 | 117/126 | 14 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 27 | - | 3 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.4 | 0.51 | 240.62 | 39.77 | 32.24 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.05 | None | 36.53 | 40.4 | 39.75 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 333.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 0, 평균 출력 529.9 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 154/164, 잘림 5, 평균 출력 1501.7 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 58/100, 잘림 29, 평균 출력 6517.8 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 117/140, 잘림 14, 평균 출력 3120.7 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 3, 평균 출력 3645.3 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 89.3 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
