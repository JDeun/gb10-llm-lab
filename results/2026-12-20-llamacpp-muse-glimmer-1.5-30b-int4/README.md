# 2026-12-20 · llamacpp · llamacpp-muse-glimmer-1.5-30b-int4 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-GGUF |
| 받은 파일 | Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf (예상 16 GB) |
| 엔진 옵션 | `-c 32768` |
| API 별칭 | llamacpp-muse-glimmer-1.5-30b-int4 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 304 | None | None | 626.61 | 0.0 | 1.93 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 304 | 0.42 | None | 32.82 | 13.0 | 11.95 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 304 | 0.41 | None | 33.81 | 13.04 | 12.97 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 304 | 0.41 | None | 33.59 | 13.03 | 12.76 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 304 | 0.72 | None | 244.15 | 14.27 | 13.93 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 304 | 0.73 | None | 243.75 | 14.27 | 13.93 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 304 | 0.67 | None | 34.15 | 14.08 | 13.98 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 304 | 0.72 | None | 244.54 | 14.27 | 13.94 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2479 | 0.47 | None | 74.09 | 12.89 | 12.75 | - |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-512 | 3/3 | 3 | 3/3 | 0 | 767 | 0.9 | None | 819.33 | 12.94 | 12.8 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9312 | 0.48 | None | 79.09 | 12.71 | 12.61 | - |
| quality-gsm8k | 100/100 | 97 | 92/97 | 3 | 218 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 235 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 147 | 146/147 | 17 | 286 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 64 | 55/64 | 36 | 272 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 107 | 99/107 | 33 | 303 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 27 | - | 3 | 203 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 1121 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 184 | 0.63 | None | 111.05 | 13.0 | 12.82 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 304 | 0.59 | None | 490.18 | 12.85 | 12.67 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 304 | 0.41 | None | 33.2 | 12.86 | 12.8 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 304 | 0.42 | None | 33.51 | 12.85 | 12.78 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 92/100, 잘림 3, 평균 출력 906.9 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 0, 평균 출력 861.0 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 146/164, 잘림 17, 평균 출력 1612.3 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 55/100, 잘림 36, 평균 출력 2626.1 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 99/140, 잘림 33, 평균 출력 2161.1 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 3, 평균 출력 2418.6 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 214.6 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 36.78, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 55.69, "per_request_e2e_tokens_per_s_median": 14.118289657771847, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
