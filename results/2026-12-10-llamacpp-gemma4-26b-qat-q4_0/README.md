# 2026-12-10 · llamacpp · llamacpp-gemma4-26b-qat-q4_0 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | google/gemma-4-26B-A4B-it-qat-q4_0-gguf |
| 받은 파일 | gemma-4-26B_q4_0-it.gguf (예상 14 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | llamacpp-gemma4-26b-qat-q4_0 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 180 | None | None | 549.83 | 0.0 | 2.91 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 180 | 0.12 | None | 93.96 | 75.97 | 57.89 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 180 | 0.11 | None | 95.65 | 77.18 | 75.91 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 180 | 0.11 | None | 91.99 | 77.51 | 72.41 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 180 | 0.3 | 0.36 | 773.28 | 46.72 | 44.98 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 180 | 0.32 | None | 95.75 | 45.57 | 44.97 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 180 | 0.31 | None | 45.69 | 46.68 | 44.93 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 180 | 0.3 | 0.35 | 770.38 | 46.72 | 45.03 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2900 | 0.24 | 1.14 | 117.69 | 69.38 | 64.81 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45253 | 0.26 | 18.96 | 122.82 | 56.12 | 51.26 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 776 | 0.32 | 0.44 | 2066.2 | 73.74 | 70.42 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11330 | 0.22 | 3.98 | 128.24 | 65.46 | 58.64 | - |
| quality-gsm8k | 100/100 | 56 | 55/56 | 44 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 87 | 83/87 | 13 | 107 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 111 | 111/111 | 53 | 163 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 63 | 56/63 | 37 | 154 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 30 | 30/30 | 110 | 195 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 30 | - | 0 | 71 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 494 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 51 | 0.16 | None | 506.4 | 78.04 | 75.09 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 180 | 0.12 | None | 95.1 | 72.24 | 70.91 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 180 | 0.13 | None | 100.34 | 71.86 | 70.45 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 180 | 0.12 | None | 98.19 | 71.7 | 70.45 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 55/100, 잘림 44, 평균 출력 2404.3 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 83/100, 잘림 13, 평균 출력 1307.8 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 111/164, 잘림 53, 평균 출력 2567.2 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 56/100, 잘림 37, 평균 출력 2419.6 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 30/140, 잘림 110, 평균 출력 3556.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 1683.7 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 11/12, 잘림 0, 평균 출력 144.4 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 11.53, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 177.7, "per_request_e2e_tokens_per_s_median": 49.05668867323057, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
