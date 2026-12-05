# 2026-12-02 · vllm · vllm-gemma4-31b-qat-w4a16 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | google/gemma-4-31B-it-qat-w4a16-ct |
| 받은 파일 | 전체/엔진 기본 (예상 23 GB) |
| 엔진 옵션 | `--max-model-len 65536 --gpu-memory-utilization 0.6 --max-num-seqs 16 --enable-prefix-caching` |
| API 별칭 | vllm-gemma4-31b-qat-w4a16 |
| 측정 프로필 | full |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "capacity-cap1": "ok",
 "capacity-cap16": "ok",
 "capacity-cap64": "ok",
 "capacity-cap256": "ok",
 "sanity-512": "ok",
 "sanity-2048": "ok",
 "context-512": "ok",
 "context-2k": "ok",
 "context-8k": "ok",
 "context-32k": "ok",
 "context-60k": "ok",
 "throughput-1": "ok",
 "throughput-2": "ok",
 "throughput-3": "ok",
 "concurrency1": "ok",
 "concurrency4": "ok",
 "concurrency8": "ok",
 "concurrency16": "ok",
 "quality": "ok",
 "vision-check": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| capacity-cap1 | 1/1 | 0 | - | 1 | 177 | 0.96 | None | None | None | 1.05 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 177 | 0.12 | None | None | None | 10.66 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 177 | 0.12 | None | None | None | 10.78 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 177 | 0.12 | None | None | None | 10.8 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 177 | 0.13 | None | None | None | 10.71 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 177 | 0.23 | None | None | None | 9.61 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 177 | 0.27 | None | None | None | 9.59 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 177 | 0.44 | None | None | None | 9.58 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 177 | 0.27 | None | None | None | 9.6 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 177 | 0.43 | None | None | None | 9.58 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 177 | 0.43 | None | None | None | 9.58 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 177 | 0.27 | None | None | None | 9.6 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 177 | 0.42 | None | None | None | 9.59 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 177 | 0.45 | None | None | None | 9.58 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 177 | 0.27 | None | None | None | 9.59 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 177 | 0.28 | None | None | None | 9.59 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 177 | 0.3 | None | None | None | 9.58 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 177 | 0.42 | None | None | None | 9.59 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 177 | 0.29 | None | None | None | 9.59 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 177 | 0.42 | None | None | None | 9.59 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 177 | 0.46 | None | None | None | 9.57 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 177 | 0.55 | None | None | None | 10.61 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 177 | 0.58 | None | None | None | 10.59 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 177 | 0.62 | None | None | None | 10.57 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 177 | 0.58 | None | None | None | 10.59 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 177 | 0.25 | None | None | None | 10.2 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 177 | 0.35 | None | None | None | 10.19 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 177 | 0.34 | None | None | None | 10.2 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 177 | 0.21 | None | None | None | 10.22 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 177 | 0.36 | None | None | None | 10.19 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 177 | 0.21 | None | None | None | 10.22 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 177 | 0.34 | None | None | None | 10.2 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 177 | 0.37 | None | None | None | 10.18 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2897 | 3.84 | None | None | None | 1.75 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 45250 | 94.3 | None | None | None | 0.09 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 773 | 0.21 | None | None | None | 9.18 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11327 | 0.24 | None | None | None | 8.43 | - |
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 86 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 104 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 159/164 | 0 | 160 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 100 | 72/100 | 0 | 151 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 140 | 120/140 | 0 | 192 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 62 | None | None | None | None | None | - |
| sanity-2048 | 12/12 | 12 | 11/12 | 0 | 48 | 0.19 | None | None | None | 8.62 | - |
| sanity-512 | 12/12 | 12 | 11/12 | 0 | 48 | 0.19 | None | None | None | 8.54 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 177 | 0.12 | None | None | None | 10.69 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 177 | 0.13 | None | None | None | 10.69 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 177 | 0.13 | None | None | None | 10.69 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 199.1 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 180.6 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 159/164, 잘림 0, 평균 출력 236.6 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 72/100, 잘림 0, 평균 출력 358.3 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 120/140, 잘림 0, 평균 출력 518.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 556.2 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 47.83, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 10.71, "per_request_e2e_tokens_per_s_median": 10.71332426781499, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 53.69, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 152.59, "per_request_e2e_tokens_per_s_median": 9.582149087148933, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 48.45, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 42.27, "per_request_e2e_tokens_per_s_median": 10.72129324022219, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 50.31, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 81.42, "per_request_e2e_tokens_per_s_median": 10.185075787953664, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `vision-check.json`: `{"cases": 3, "passed": 3, "errors": 0}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
