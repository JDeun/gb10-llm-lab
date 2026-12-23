# 2026-12-22 · vllm · vllm-muse-glimmer-1.5-30b-nvfp4-spec (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 19 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --gpu-memory-utilization 0.6 --kv-cache-memory-bytes 28000000000 --max-num-seqs 16 --enable-chunked-prefill --enable-prefix-caching --speculative-config {"model":"meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant","num_speculative_tokens":3}` |
| API 별칭 | vllm-muse-glimmer-1.5-30b-nvfp4-spec |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 304 | 0.15 | None | None | None | 6.61 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 37.68 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 43.91 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 304 | 0.11 | None | None | None | 45.82 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 304 | 0.2 | None | None | None | 33.35 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 304 | 1.33 | None | None | None | 13.5 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 304 | 0.75 | None | None | None | 13.54 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 304 | 0.93 | None | None | None | 13.59 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 304 | 1.32 | None | None | None | 13.62 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 304 | 1.16 | None | None | None | 13.79 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 304 | 1.17 | None | None | None | 13.78 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 304 | 0.71 | None | None | None | 13.7 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 304 | 1.33 | None | None | None | 13.45 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 304 | 1.11 | None | None | None | 13.56 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 304 | 0.59 | None | None | None | 13.31 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 304 | 1.1 | None | None | None | 13.48 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 304 | 0.93 | None | None | None | 13.43 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 304 | 0.46 | None | None | None | 13.67 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 304 | 1.32 | None | None | None | 13.45 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 304 | 0.7 | None | None | None | 13.6 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 304 | 1.43 | None | None | None | 13.79 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 304 | 0.41 | None | None | None | 28.14 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 304 | 0.43 | None | None | None | 27.29 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 304 | 0.43 | None | None | None | 27.93 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 304 | 0.43 | None | None | None | 27.59 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 304 | 0.33 | None | None | None | 24.04 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 304 | 0.67 | None | None | None | 24.83 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 304 | 0.73 | None | None | None | 23.68 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 304 | 0.7 | None | None | None | 24.28 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 304 | 0.65 | None | None | None | 24.8 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 304 | 0.64 | None | None | None | 24.53 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 304 | 0.66 | None | None | None | 24.5 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 304 | 0.72 | None | None | None | 24.4 | - |
| quality-gsm8k | 100/100 | 99 | 93/99 | 1 | 218 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 99 | 97/99 | 1 | 235 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 150 | 145/150 | 14 | 286 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 62 | 60/62 | 38 | 272 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 111 | 108/111 | 29 | 303 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 27 | - | 3 | 203 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 0/12 | 0 | 184 | 0.19 | None | None | None | 36.96 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 304 | 0.15 | None | None | None | 32.75 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 304 | 0.13 | None | None | None | 34.61 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 304 | 0.12 | None | None | None | 35.37 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 93/100, 잘림 1, 평균 출력 868.1 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 1, 평균 출력 869.9 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 145/164, 잘림 14, 평균 출력 1469.9 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 60/100, 잘림 38, 평균 출력 2707.9 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 108/140, 잘림 29, 평균 출력 2112.8 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 3, 평균 출력 2476.9 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 15.35, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 33.35, "per_request_e2e_tokens_per_s_median": 33.45804259765233, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 38.51, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 212.75, "per_request_e2e_tokens_per_s_median": 13.52602532674413, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 18.79, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 109.01, "per_request_e2e_tokens_per_s_median": 27.926181802726653, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 21.64, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 189.29, "per_request_e2e_tokens_per_s_median": 24.502426488744103, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
