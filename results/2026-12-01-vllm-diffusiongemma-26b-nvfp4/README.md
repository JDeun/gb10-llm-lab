# 2026-12-01 · vllm · vllm-diffusiongemma-26b-nvfp4 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/diffusiongemma-26B-A4B-it-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 19 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --gpu-memory-utilization 0.6 --max-num-seqs 16 --enable-prefix-caching` |
| API 별칭 | vllm-diffusiongemma-26b-nvfp4 |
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
| capacity-cap1 | 1/1 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| capacity-cap16 | 1/1 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| capacity-cap256 | 1/1 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| capacity-cap64 | 1/1 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency1-client1 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client1 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client10 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client11 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client12 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client13 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client14 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client15 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client16 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client2 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client3 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client4 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client5 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client6 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client7 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client8 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency16-client9 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency4-client1 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency4-client2 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency4-client3 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency4-client4 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client1 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client2 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client3 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client4 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client5 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client6 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client7 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| concurrency8-client8 | 1/2 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| context-2k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| context-512 | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| quality-gsm8k | 100/100 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-hrm8k-gsm8k | 100/100 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-humaneval | 164/164 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-kmmlu | 100/100 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-mmlu-pro | 140/140 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-open-ko | 12/12 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| sanity-2048 | 1/12 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| sanity-512 | 1/12 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| throughput-1 | 1/1 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| throughput-2 | 1/1 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |
| throughput-3 | 1/1 | 0 | - | 0 | None | None | None | None | None | None | {'kind': 'ValueError', 'detail': 'Server SSE error: {"messag |

- 품질 `gsm8k-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 0.0 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 0.0 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 0/164, 잘림 0, 평균 출력 0.0 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 0.0 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 0/140, 잘림 0, 평균 출력 0.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/12, 잘림 0, 평균 출력 0.0 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 1, "errors": 1, "wall_s": 0.02, "completion_tokens_total": 0, "aggregate_completion_tokens_per_s": 0.0, "per_request_e2e_tokens_per_s_median": null, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 16, "errors": 16, "wall_s": 0.15, "completion_tokens_total": 0, "aggregate_completion_tokens_per_s": 0.0, "per_request_e2e_tokens_per_s_median": null, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 4, "errors": 4, "wall_s": 0.05, "completion_tokens_total": 0, "aggregate_completion_tokens_per_s": 0.0, "per_request_e2e_tokens_per_s_median": null, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 8, "errors": 8, "wall_s": 0.07, "completion_tokens_total": 0, "aggregate_completion_tokens_per_s": 0.0, "per_request_e2e_tokens_per_s_median": null, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `vision-check.json`: `{"cases": 3, "passed": 0, "errors": 3}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
