# 2026-12-09 · colibri · colibri-bonsai2-27b-ternary-q2_0 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | prism-ml/Ternary-Bonsai-2-27B-gguf |
| 받은 파일 | Ternary-Bonsai-2-27B-Q2_0.gguf (예상 8 GB) |
| 엔진 옵션 | `` |
| API 별칭 | colibri-bonsai2-27b-ternary-q2_0 |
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
 "quality": "step_timeout_28800s"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.78 | None | None | None | 1.28 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.71 | None | None | None | 12.11 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.71 | None | None | None | 22.78 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.7 | None | None | None | 19.5 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 17.68 | None | None | None | 14.13 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 29.19 | None | None | None | 6.57 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 34.87 | None | None | None | 5.61 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 23.46 | None | None | None | 8.47 | - |
| context-2k | 3/3 | 0 | 0/0 | 3 | 2906 | 12.16 | None | None | None | 15.17 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 44945 | 1370.46 | None | None | None | 0.64 | - |
| context-512 | 3/3 | 0 | 0/0 | 3 | 805 | 2.6 | None | None | None | 20.8 | - |
| context-8k | 3/3 | 0 | 0/0 | 3 | 11311 | 102.26 | None | None | None | 5.33 | - |
| quality-gsm8k | 100/100 | 0 | 0/0 | 44 | 123 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-hrm8k-gsm8k | 100/100 | 0 | 0/0 | 44 | 140 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| sanity-512 | 12/12 | 0 | 0/0 | 12 | 86 | 0.37 | None | None | None | 23.75 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.72 | None | None | None | 22.66 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.72 | None | None | None | 22.65 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.72 | None | None | None | 22.65 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 0/100, 잘림 44, 평균 출력 1802.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 0/100, 잘림 44, 평균 출력 1802.2 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 91.31, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 22.43, "per_request_e2e_tokens_per_s_median": 5.665100100501982, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
