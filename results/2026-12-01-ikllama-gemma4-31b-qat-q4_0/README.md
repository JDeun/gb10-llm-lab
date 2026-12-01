# 2026-12-01 · ikllama · ikllama-gemma4-31b-qat-q4_0 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | google/gemma-4-31B-it-qat-q4_0-gguf |
| 받은 파일 | gemma-4-31B_q4_0-it.gguf (예상 19 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | ikllama-gemma4-31b-qat-q4_0 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 177 | 0.28 | 0.28 | 669.16 | 1000000.0 | 3.54 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 177 | 0.12 | None | 11.22 | 12.19 | 11.21 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 177 | 0.11 | None | 11.3 | 11.38 | 11.33 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 177 | 0.1 | None | 11.39 | 11.63 | 11.41 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 177 | 56.35 | None | 11.4 | 11.42 | 3.32 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 177 | 45.1 | None | 11.41 | 11.42 | 4.27 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 177 | 33.86 | None | 11.41 | 11.42 | 7.1 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 177 | 67.59 | None | 11.41 | 11.42 | 2.84 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2897 | 0.14 | None | 171.42 | 12.36 | 10.1 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45250 | 0.25 | None | 123.36 | 10.32 | 7.78 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 773 | 0.14 | None | 176.26 | 12.6 | 10.38 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11327 | 0.16 | None | 162.05 | 11.72 | 9.58 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 86 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 104 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 160/164 | 0 | 160 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 100 | 75/100 | 0 | 151 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 140 | 124/140 | 0 | 192 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 62 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 496 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 11/12 | 0 | 48 | 0.16 | None | 342.0 | 15.2 | 9.58 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 177 | 43.03 | None | 543.29 | 11.35 | 3.9 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 177 | 2.18 | None | 11.21 | 11.39 | 10.38 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 177 | 0.2 | None | 11.31 | 11.42 | 11.32 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 192.6 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 172.4 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 160/164, 잘림 0, 평균 출력 243.3 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 75/100, 잘림 0, 평균 출력 356.1 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 124/140, 잘림 0, 평균 출력 523.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 567.2 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 26.1 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 180.06, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 11.37, "per_request_e2e_tokens_per_s_median": 2.8446415113170893, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
