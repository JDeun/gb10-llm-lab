# 2026-12-02 · llamacpp · llamacpp-raon1-mini-preview-q4km (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | KRAFTON/Raon-1-mini-preview-gguf |
| 받은 파일 | raon-1-mini-preview-Q4_K_M.gguf (예상 20 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | llamacpp-raon1-mini-preview-q4km |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 117 | 0.29 | 0.29 | 432.53 | 0.0 | 3.44 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 117 | 0.06 | None | 89.01 | 48.91 | 43.38 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 117 | 0.07 | None | 88.54 | 50.02 | 49.51 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 117 | 0.06 | None | 88.2 | 49.97 | 48.37 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 117 | 0.26 | 0.33 | 407.77 | 31.12 | 30.29 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 117 | 0.23 | None | 58.94 | 31.0 | 30.3 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 117 | 0.09 | None | 89.27 | 30.54 | 30.32 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 117 | 0.26 | 0.34 | 408.87 | 31.12 | 30.28 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2358 | 0.35 | 1.31 | 1581.35 | 46.86 | 37.08 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 37172 | 0.62 | 26.66 | 926.89 | 36.18 | 26.32 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 627 | 0.34 | 0.46 | 1638.78 | 48.18 | 39.35 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9309 | 0.4 | 5.14 | 1393.42 | 46.84 | 36.15 | - |
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 65 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 95/100 | 0 | 73 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 159 | 155/159 | 5 | 122 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 87 | 68/87 | 13 | 110 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 115 | 90/115 | 25 | 148 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 41 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 699 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 38 | 0.14 | 0.15 | 330.54 | 49.08 | 44.36 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 117 | 0.07 | None | 87.72 | 47.84 | 47.41 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 117 | 0.07 | None | 95.36 | 47.97 | 47.54 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 117 | 0.06 | None | 89.75 | 47.75 | 47.39 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 1, 평균 출력 374.3 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 397.7 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 155/164, 잘림 5, 평균 출력 1195.1 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 68/100, 잘림 13, 평균 출력 3762.4 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 90/140, 잘림 25, 평균 출력 4077.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 492.6 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 64.3 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 16.95, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 120.86, "per_request_e2e_tokens_per_s_median": 30.603652261452755, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
