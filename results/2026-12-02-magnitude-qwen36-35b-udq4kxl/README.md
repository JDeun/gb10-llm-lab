# 2026-12-02 · magnitude · magnitude-qwen36-35b-udq4kxl (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/Qwen3.6-35B-A3B-GGUF |
| 받은 파일 | Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf (예상 22 GB) |
| 엔진 옵션 | `` |
| API 별칭 | hf:unsloth/Qwen3.6-35B-A3B-GGUF/Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 168 | 140.59 | 140.59 | 1086.13 | 0.0 | 0.01 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 168 | 0.06 | None | 39.8 | 64.23 | 50.86 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 168 | 0.06 | None | 40.58 | 67.94 | 66.22 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 168 | 0.06 | None | 41.0 | 67.81 | 63.28 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 168 | 0.11 | None | 37.31 | 45.15 | 44.19 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 168 | 0.06 | None | 50.18 | 45.05 | 44.36 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 168 | 0.1 | None | 25.14 | 45.15 | 44.22 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 168 | 0.1 | None | 37.39 | 45.15 | 44.18 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2864 | 1.03 | 1.1 | 2667.8 | 67.82 | 49.8 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44903 | 14.14 | 14.14 | 3196.17 | 59.51 | 14.23 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 763 | 0.33 | 0.39 | 2087.64 | 68.35 | 60.27 | - |
| context-60k | 3/3 | 3 | 3/3 | 0 | 82029 | 30.26 | 30.3 | 2717.77 | 54.28 | 7.14 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11269 | 3.22 | 3.27 | 3491.28 | 65.83 | 36.94 | - |
| quality-gsm8k | 100/100 | 100 | 94/100 | 0 | 82 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 95 | 91/95 | 5 | 98 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 161/164 | 0 | 152 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 99 | 72/99 | 1 | 135 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 113 | 102/113 | 27 | 185 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 52 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 756 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 11 | 11/11 | 1 | 44 | 0.12 | 0.13 | 438.04 | 68.63 | 65.84 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 168 | 0.17 | 0.17 | 1129.15 | 68.59 | 64.78 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 168 | 0.04 | None | 52.56 | 68.54 | 66.94 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 168 | 0.05 | None | 41.67 | 68.53 | 66.81 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 94/100, 잘림 0, 평균 출력 1356.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 91/100, 잘림 5, 평균 출력 2135.8 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 161/164, 잘림 0, 평균 출력 2631.3 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 72/100, 잘림 1, 평균 출력 2885.7 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 102/140, 잘림 27, 평균 출력 7038.2 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 1875.3 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 11/12, 잘림 0, 평균 출력 340.8 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 11.61, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 176.37, "per_request_e2e_tokens_per_s_median": 44.27185188930768, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
