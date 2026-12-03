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
| capacity-cap1 | 1/1 | 0 | - | 1 | 173 | None | None | None | None | 0.58 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 173 | 1.74 | None | None | None | 9.17 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 173 | 1.38 | None | None | None | 185.83 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 173 | 1.66 | None | None | None | 38.58 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 173 | 1.77 | None | None | None | 145.45 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 173 | 13.61 | None | None | None | 20.8 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 173 | 10.39 | None | None | None | 26.15 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 173 | 16.41 | None | None | None | 16.07 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 173 | 17.52 | None | None | None | 14.84 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 173 | 13.62 | None | None | None | 19.32 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 173 | 9.74 | None | None | None | 28.35 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 173 | 16.08 | None | None | None | 16.36 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 173 | 16.41 | None | None | None | 15.92 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 173 | 14.34 | None | None | None | 19.31 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 173 | 13.94 | None | None | None | 19.9 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 173 | 14.39 | None | None | None | 20.11 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 173 | 14.1 | None | None | None | 18.44 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 173 | 10.95 | None | None | None | 24.09 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 173 | 16.72 | None | None | None | 16.48 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 173 | 14.31 | None | None | None | 18.22 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 173 | 15.66 | None | None | None | 16.35 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 173 | 6.91 | None | None | None | 49.19 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 173 | 5.58 | None | None | None | 51.26 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 173 | 6.67 | None | None | None | 50.97 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 173 | 6.47 | None | None | None | 40.09 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 173 | 6.49 | None | None | None | 39.46 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 173 | 6.84 | None | None | None | 37.42 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 173 | 6.32 | None | None | None | 40.67 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 173 | 6.88 | None | None | None | 37.89 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 173 | 6.72 | None | None | None | 38.7 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 173 | 6.48 | None | None | None | 39.49 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 173 | 7.08 | None | None | None | 36.55 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 173 | 6.84 | None | None | None | 37.73 | - |
| context-2k | 3/3 | 3 | 0/3 | 0 | 2893 | 0.79 | None | None | None | 14.06 | - |
| context-32k | 3/3 | 3 | 0/3 | 0 | 45246 | 1.99 | None | None | None | 6.03 | - |
| context-512 | 3/3 | 3 | 0/3 | 0 | 769 | 0.39 | None | None | None | 31.21 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 0/3 | 0 | 11323 | 0.7 | None | None | None | 17.39 | - |
| quality-gsm8k | 100/100 | 100 | 96/100 | 0 | 82 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 92/100 | 0 | 100 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 155/164 | 0 | 156 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 100 | 68/100 | 0 | 147 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 140 | 113/140 | 0 | 188 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 58 | None | None | None | None | None | - |
| sanity-2048 | 12/12 | 12 | 0/12 | 0 | 44 | 0.35 | None | None | None | 22.55 | - |
| sanity-512 | 12/12 | 12 | 0/12 | 0 | 44 | 0.37 | None | None | None | 22.48 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 173 | 1.83 | None | None | None | 139.5 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 173 | 2.03 | None | None | None | 126.21 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 173 | 1.75 | None | None | None | 146.41 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 236.5 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 92/100, 잘림 0, 평균 출력 215.1 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 155/164, 잘림 0, 평균 출력 244.6 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 68/100, 잘림 0, 평균 출력 324.2 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 113/140, 잘림 0, 평균 출력 527.4 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 522.5 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 3.55, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 144.37, "per_request_e2e_tokens_per_s_median": 157.93620878449914, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 35.3, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 232.06, "per_request_e2e_tokens_per_s_median": 18.815657610411222, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 13.82, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 148.21, "per_request_e2e_tokens_per_s_median": 44.66316446529755, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 14.24, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 287.58, "per_request_e2e_tokens_per_s_median": 39.30919570379512, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `vision-check.json`: `{"cases": 3, "passed": 0, "errors": 3}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
