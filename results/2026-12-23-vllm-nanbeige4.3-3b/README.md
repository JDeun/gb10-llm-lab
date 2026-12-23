# 2026-12-24 · vllm · vllm-nanbeige4.3-3b (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | Nanbeige/Nanbeige4.3-3B |
| 받은 파일 | 전체/엔진 기본 (예상 8 GB) |
| 엔진 옵션 | `--max-model-len 32768 --trust-remote-code --gpu-memory-utilization 0.3 --max-num-seqs 16 --enable-chunked-prefill --enable-prefix-caching` |
| API 별칭 | vllm-nanbeige4.3-3b |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "capacity-cap1": "ok",
 "capacity-cap16": "ok",
 "capacity-cap64": "ok",
 "capacity-cap256": "ok",
 "sanity-512": "ok",
 "throughput-1": "ok",
 "throughput-2": "ok",
 "throughput-3": "ok",
 "concurrency1": "ok",
 "concurrency4": "ok",
 "concurrency8": "ok",
 "concurrency16": "ok",
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 347 | 0.12 | None | None | None | 8.15 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 347 | 0.09 | None | None | None | 13.77 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 347 | 0.09 | None | None | None | 13.9 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | None | None | 13.89 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 347 | 0.08 | None | None | None | 13.94 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 15.59 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 347 | 0.21 | None | None | None | 15.58 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 347 | 0.21 | None | None | None | 15.59 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 15.58 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 15.6 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 347 | 0.21 | None | None | None | 15.57 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 15.6 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 15.6 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 347 | 0.21 | None | None | None | 15.59 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 347 | 0.18 | None | None | None | 15.59 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 347 | 0.18 | None | None | None | 15.59 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 347 | 0.15 | None | None | None | 15.62 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 15.59 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 347 | 0.21 | None | None | None | 15.58 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 15.59 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 347 | 0.23 | None | None | None | 15.57 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 347 | 0.21 | None | None | None | 16.24 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 347 | 0.19 | None | None | None | 16.27 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 347 | 0.14 | None | None | None | 16.3 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 347 | 0.19 | None | None | None | 16.27 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 347 | 0.18 | None | None | None | 16.03 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 347 | 0.17 | None | None | None | 16.03 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 347 | 0.18 | None | None | None | 16.04 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 347 | 0.14 | None | None | None | 16.06 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 347 | 0.19 | None | None | None | 16.03 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 347 | 0.19 | None | None | None | 16.02 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 347 | 0.2 | None | None | None | 16.01 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 347 | 0.19 | None | None | None | 16.02 | - |
| quality-gsm8k | 100/100 | 98 | 93/98 | 2 | 105 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 89 | 89/89 | 11 | 190 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 146 | 148/146 | 18 | 183 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 36 | 32/36 | 64 | 246 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 97 | 92/97 | 43 | 209 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 12 | - | 18 | 118 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 0/12 | 0 | 67 | 0.14 | None | None | None | 13.7 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | None | None | 13.93 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | None | None | 13.94 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 347 | 0.08 | None | None | None | 13.93 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 93/100, 잘림 2, 평균 출력 694.6 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 89/100, 잘림 11, 평균 출력 1271.9 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 148/164, 잘림 18, 평균 출력 1556.6 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 32/100, 잘림 64, 평균 출력 3329.5 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 92/140, 잘림 43, 평균 출력 2277.6 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 18, 평균 출력 3389.9 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 36.74, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 13.94, "per_request_e2e_tokens_per_s_median": 13.938947309538191, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 33.16, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 247.03, "per_request_e2e_tokens_per_s_median": 15.590626022335538, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 31.53, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 64.96, "per_request_e2e_tokens_per_s_median": 16.24763313176784, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 32.13, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 127.5, "per_request_e2e_tokens_per_s_median": 16.017049920527374, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
