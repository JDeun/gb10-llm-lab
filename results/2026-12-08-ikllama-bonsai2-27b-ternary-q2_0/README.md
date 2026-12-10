# 2026-12-09 · ikllama · ikllama-bonsai2-27b-ternary-q2_0 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | prism-ml/Ternary-Bonsai-2-27B-gguf |
| 받은 파일 | Ternary-Bonsai-2-27B-Q2_0.gguf (예상 8 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | ikllama-bonsai2-27b-ternary-q2_0 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.42 | 0.42 | 540.94 | 1000000.0 | 2.35 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 82.46 | 26.97 | 23.19 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 80.41 | 25.9 | 25.64 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 81.9 | 26.12 | 25.12 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 20.19 | None | 75.49 | 25.83 | 9.58 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 30.21 | None | 74.79 | 25.76 | 6.38 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 15.18 | None | 74.59 | 25.78 | 15.99 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 25.17 | None | 75.83 | 25.69 | 7.44 | - |
| context-2k | 3/3 | 0 | 0/0 | 3 | 2906 | 1.08 | 3.44 | 829.66 | 24.67 | 23.9 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 44945 | 2.76 | 53.86 | 726.7 | 17.34 | 16.54 | - |
| context-512 | 3/3 | 0 | 0/0 | 3 | 805 | 1.21 | 1.21 | 836.99 | 25.38 | 24.67 | - |
| context-8k | 3/3 | 0 | 0/0 | 3 | 11311 | 1.41 | 12.68 | 798.27 | 22.89 | 22.2 | - |
| quality-gsm8k | 100/100 | 0 | 0/0 | 100 | 124 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 0 | 0/0 | 12 | 86 | 0.38 | 0.43 | 389.87 | 25.67 | 25.18 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 2.16 | 2.16 | 431.64 | 25.56 | 21.03 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.21 | None | 72.92 | 25.56 | 25.02 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 77.12 | 25.45 | 25.19 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 0/100, 잘림 100, 평균 출력 4096.0 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 80.33, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 25.5, "per_request_e2e_tokens_per_s_median": 6.381119867960016, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
