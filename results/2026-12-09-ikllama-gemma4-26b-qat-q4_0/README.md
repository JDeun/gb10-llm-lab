# 2026-12-10 · ikllama · ikllama-gemma4-26b-qat-q4_0 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | google/gemma-4-26B-A4B-it-qat-q4_0-gguf |
| 받은 파일 | gemma-4-26B_q4_0-it.gguf (예상 14 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | ikllama-gemma4-26b-qat-q4_0 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 180 | None | None | 1358.34 | 1000000.0 | 6.69 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 180 | 0.07 | None | 59.99 | 79.33 | 68.17 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 180 | 0.07 | None | 73.23 | 73.75 | 73.12 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 180 | 0.07 | None | 73.46 | 76.2 | 73.48 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 180 | 5.27 | None | 58.36 | 74.2 | 45.94 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 180 | 8.73 | None | 59.01 | 74.2 | 21.53 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 180 | 10.45 | None | 59.32 | 74.21 | 18.47 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 180 | 6.99 | None | 59.46 | 74.21 | 27.67 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2900 | 0.12 | None | 375.57 | 69.13 | 67.17 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45253 | 0.22 | None | 264.73 | 52.37 | 49.06 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 776 | 0.11 | None | 380.16 | 70.93 | 69.81 | - |
| context-60k | 3/3 | 3 | 1/3 | 0 | 49810 | 28.91 | None | 1734.16 | 52.98 | 0.48 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11330 | 0.14 | None | 347.64 | 64.59 | 60.8 | - |
| quality-gsm8k | 100/100 | 53 | 52/53 | 47 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 87 | 84/87 | 13 | 107 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 111 | 111/111 | 53 | 163 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 68 | 56/68 | 32 | 154 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 37 | 36/37 | 103 | 195 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 71 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 494 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 51 | 0.13 | None | 748.08 | 75.71 | 73.27 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 180 | 2.64 | None | 1911.37 | 74.12 | 42.28 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 180 | 0.56 | None | 54.07 | 74.11 | 64.43 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 180 | 0.09 | None | 59.52 | 74.12 | 73.02 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 52/100, 잘림 47, 평균 출력 2518.4 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 84/100, 잘림 13, 평균 출력 1264.7 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 111/164, 잘림 53, 평균 출력 2605.2 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 56/100, 잘림 32, 평균 출력 2421.7 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 36/140, 잘림 103, 평균 출력 3454.1 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 1650.3 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 11/12, 잘림 0, 평균 출력 136.7 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 27.76, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 73.78, "per_request_e2e_tokens_per_s_median": 18.479499223112068, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
