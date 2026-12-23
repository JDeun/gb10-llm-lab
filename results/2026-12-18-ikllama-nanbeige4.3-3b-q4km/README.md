# 2026-12-18 · ikllama · ikllama-nanbeige4.3-3b-q4km (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | Nanbeige/Nanbeige4.3-3B-GGUF |
| 받은 파일 | Nanbeige4.3-3B-Q4_K_M.gguf (예상 3 GB) |
| 엔진 옵션 | `-c 32768` |
| API 별칭 | ikllama-nanbeige4.3-3b-q4km |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 350 | 0.21 | 0.21 | 1900.62 | 1000000.0 | 4.77 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 39.75 | 45.63 | 40.08 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 41.45 | 43.31 | 42.91 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 42.78 | 43.54 | 42.18 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 350 | 14.94 | None | 41.25 | 43.11 | 12.51 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 350 | 11.97 | None | 41.22 | 43.09 | 16.06 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 350 | 8.99 | None | 41.3 | 43.07 | 26.69 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 350 | 17.93 | None | 41.33 | 43.12 | 10.73 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2917 | 0.07 | None | 564.49 | 39.48 | 38.18 | - |
| context-32k | 3/3 | 3 | 1/3 | 0 | 28932 | 14.85 | None | 1958.22 | 20.21 | 8.79 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 795 | 0.06 | None | 584.4 | 43.02 | 41.03 | - |
| context-8k | 3/3 | 3 | 2/3 | 0 | 11346 | 0.09 | None | 478.66 | 30.25 | 29.64 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 108 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 93 | 85/93 | 7 | 193 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 146 | 140/146 | 18 | 186 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 39 | 30/39 | 61 | 249 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 106 | 91/106 | 34 | 212 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 11 | - | 19 | 121 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 854 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 70 | 0.08 | None | 1225.86 | 44.05 | 42.43 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 350 | 0.97 | None | 39.97 | 42.95 | 36.92 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 40.41 | 42.98 | 42.62 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 350 | 0.05 | None | 40.75 | 42.99 | 42.62 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 1, 평균 출력 580.9 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 85/100, 잘림 7, 평균 출력 1229.8 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 140/164, 잘림 18, 평균 출력 1463.2 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 30/100, 잘림 61, 평균 출력 3289.4 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 91/140, 잘림 34, 평균 출력 2196.1 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 19, 평균 출력 3452.9 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 11/12, 잘림 0, 평균 출력 257.4 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 47.76, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 42.89, "per_request_e2e_tokens_per_s_median": 10.735429675683958, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
