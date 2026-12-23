# 2026-12-18 · llamacpp · llamacpp-nanbeige4.3-3b-q4km (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | Nanbeige/Nanbeige4.3-3B-GGUF |
| 받은 파일 | Nanbeige4.3-3B-Q4_K_M.gguf (예상 3 GB) |
| 엔진 옵션 | `-c 32768` |
| API 별칭 | llamacpp-nanbeige4.3-3b-q4km |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 347 | 0.34 | 0.34 | 1103.61 | 0.0 | 2.96 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 347 | 0.09 | None | 14.64 | 18.74 | 18.01 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 347 | 0.07 | None | 18.94 | 18.85 | 18.82 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | 19.27 | 19.07 | 18.9 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 347 | 0.31 | 0.27 | 1411.99 | 18.88 | 18.53 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 347 | 0.5 | 0.71 | 732.8 | 19.17 | 18.54 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 347 | 0.51 | 0.71 | 734.85 | 19.17 | 18.54 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 347 | 0.31 | None | 17.61 | 18.88 | 18.52 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2914 | 0.1 | 2.01 | 278.89 | 17.45 | 17.29 | - |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-512 | 3/3 | 3 | 3/3 | 0 | 792 | 0.09 | None | 313.36 | 18.25 | 18.08 | - |
| context-8k | 3/3 | 3 | 2/3 | 0 | 11343 | 0.12 | 10.07 | 232.4 | 13.9 | 13.82 | - |
| quality-gsm8k | 100/100 | 98 | 95/98 | 2 | 105 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 93 | 86/93 | 7 | 190 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 146 | 142/146 | 18 | 183 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 33 | 26/33 | 67 | 246 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 96 | 87/96 | 44 | 209 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 11 | - | 19 | 118 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 850 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 67 | 0.13 | None | 549.78 | 19.03 | 18.76 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 347 | 0.1 | None | 17.29 | 18.81 | 18.75 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | 17.64 | 18.87 | 18.84 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 347 | 0.09 | None | 17.44 | 18.91 | 18.86 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 2, 평균 출력 672.1 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 86/100, 잘림 7, 평균 출력 1195.6 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 142/164, 잘림 18, 평균 출력 1522.5 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 26/100, 잘림 67, 평균 출력 3335.6 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 87/140, 잘림 44, 평균 출력 2336.2 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 19, 평균 출력 3370.7 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 11/12, 잘림 0, 평균 출력 186.0 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 27.64, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 74.09, "per_request_e2e_tokens_per_s_median": 18.758759074491014, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
