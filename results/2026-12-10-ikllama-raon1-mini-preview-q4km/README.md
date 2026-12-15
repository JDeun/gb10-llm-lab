# 2026-12-10 · ikllama · ikllama-raon1-mini-preview-q4km (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | KRAFTON/Raon-1-mini-preview-gguf |
| 받은 파일 | raon-1-mini-preview-Q4_K_M.gguf (예상 20 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | ikllama-raon1-mini-preview-q4km |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 117 | 0.29 | 0.29 | 444.81 | 1000000.0 | 3.39 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 117 | 0.08 | None | 93.69 | 36.11 | 30.34 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 117 | 0.09 | None | 92.16 | 34.23 | 33.84 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 117 | 0.09 | None | 91.85 | 34.59 | 33.06 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 117 | 19.02 | None | 92.76 | 34.1 | 9.85 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 117 | 11.45 | None | 92.57 | 34.07 | 21.04 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 117 | 15.24 | None | 91.29 | 34.07 | 12.65 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 117 | 22.81 | None | 90.57 | 34.09 | 8.44 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2358 | 0.38 | 1.94 | 919.17 | 34.15 | 28.03 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 37172 | 0.87 | 43.4 | 392.63 | 27.32 | 26.7 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 627 | 0.64 | 0.65 | 1038.66 | 34.31 | 23.69 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9309 | 1.24 | 7.98 | 951.06 | 33.12 | 20.67 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 65 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 73 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 152 | 146/152 | 12 | 122 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 78 | 62/78 | 22 | 110 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 105 | 89/105 | 35 | 148 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 26 | - | 4 | 49 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 699 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 38 | 0.2 | 0.22 | 246.98 | 34.72 | 30.48 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 117 | 97.15 | 97.15 | 418.37 | 34.04 | 2.45 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 117 | 0.08 | None | 89.95 | 34.07 | 33.69 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 117 | 0.09 | None | 88.58 | 34.07 | 33.64 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 1, 평균 출력 266.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 392.0 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 146/164, 잘림 12, 평균 출력 864.0 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 62/100, 잘림 22, 평균 출력 1733.8 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 89/140, 잘림 35, 평균 출력 1599.4 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 4, 평균 출력 1356.5 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 63.5 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 60.67, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 33.76, "per_request_e2e_tokens_per_s_median": 8.446242100621193, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
