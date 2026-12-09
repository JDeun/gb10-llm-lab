# 2026-12-09 · magnitude · magnitude-bonsai2-27b-ternary-q2_0 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | prism-ml/Ternary-Bonsai-2-27B-gguf |
| 받은 파일 | Ternary-Bonsai-2-27B-Q2_0.gguf (예상 8 GB) |
| 엔진 옵션 | `` |
| API 별칭 | hf:prism-ml/Ternary-Bonsai-2-27B-gguf/Ternary-Bonsai-2-27B-Q2_0.gguf |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 114.02 | 114.02 | 607.17 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 11.85 | 25.97 | 21.01 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.14 | None | 9.93 | 27.48 | 26.9 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 12.99 | 27.22 | 25.41 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.26 | None | 8.57 | 22.41 | 21.9 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.25 | None | 6.88 | 22.41 | 21.91 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.08 | None | 26.83 | 22.16 | 21.93 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.25 | None | 8.58 | 22.41 | 21.9 | - |
| context-2k | 3/3 | 0 | 0/0 | 3 | 2906 | 2.55 | 2.56 | 1147.18 | 27.34 | 25.61 | - |
| context-32k | 3/3 | 0 | 0/0 | 3 | 44945 | 34.41 | 34.42 | 1309.68 | 23.02 | 12.97 | - |
| context-512 | 3/3 | 0 | 0/0 | 3 | 805 | 0.6 | 0.66 | 1275.02 | 27.54 | 27.05 | - |
| context-8k | 3/3 | 0 | 0/0 | 3 | 11311 | 7.88 | 7.89 | 1440.74 | 26.37 | 21.9 | - |
| quality-gsm8k | 100/100 | 0 | 0/0 | 100 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 0 | 0/0 | 88 | 139 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-humaneval | 164/164 | 0 | 0/0 | 140 | 195 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-kmmlu | 100/100 | 0 | 0/0 | 92 | 184 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-mmlu-pro | 140/140 | 0 | 0/0 | 128 | 224 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-open-ko | 30/30 | 0 | - | 30 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 0 | 0/0 | 12 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 0 | 0/0 | 12 | 86 | 0.17 | 0.17 | 603.42 | 27.58 | 27.24 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.24 | 0.24 | 984.86 | 27.61 | 26.74 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 12.72 | 27.61 | 27.12 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 13.96 | 27.61 | 27.23 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 0/100, 잘림 100, 평균 출력 4096.0 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 0/100, 잘림 88, 평균 출력 3604.5 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 0/164, 잘림 140, 평균 출력 3496.6 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 0/100, 잘림 92, 평균 출력 3768.3 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 0/140, 잘림 128, 평균 출력 3744.9 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 30, 평균 출력 4096.0 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 0/12, 잘림 12, 평균 출력 4096.0 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 23.4, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 87.53, "per_request_e2e_tokens_per_s_median": 22.102362978615577, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
