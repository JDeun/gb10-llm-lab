# 2026-12-22 · vllm · vllm-muse-glimmer-1.5-30b-nvfp4 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 17 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --gpu-memory-utilization 0.6 --kv-cache-memory-bytes 28000000000 --max-num-seqs 16 --enable-chunked-prefill --enable-prefix-caching` |
| API 별칭 | vllm-muse-glimmer-1.5-30b-nvfp4 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 304 | 0.15 | None | None | None | 6.56 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 14.16 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 14.37 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 14.29 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 304 | 0.1 | None | None | None | 14.57 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 304 | 0.17 | None | None | None | 13.24 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 304 | 0.3 | None | None | None | 13.21 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 304 | 0.32 | None | None | None | 13.2 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 304 | 0.29 | None | None | None | 13.22 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 304 | 0.31 | None | None | None | 13.2 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 304 | 0.23 | None | None | None | 13.22 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 304 | 0.29 | None | None | None | 13.22 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 304 | 0.24 | None | None | None | 13.21 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 304 | 0.26 | None | None | None | 13.2 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 304 | 0.26 | None | None | None | 13.19 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 304 | 0.26 | None | None | None | 13.2 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 304 | 0.25 | None | None | None | 13.2 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 304 | 0.3 | None | None | None | 13.21 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 304 | 0.31 | None | None | None | 13.2 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 304 | 0.31 | None | None | None | 13.21 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 304 | 0.24 | None | None | None | 13.22 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 304 | 0.16 | None | None | None | 14.31 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 304 | 0.23 | None | None | None | 14.27 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 304 | 0.24 | None | None | None | 14.26 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 304 | 0.21 | None | None | None | 14.29 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 304 | 0.25 | None | None | None | 13.89 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 304 | 0.17 | None | None | None | 13.93 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 304 | 0.21 | None | None | None | 13.9 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 304 | 0.21 | None | None | None | 13.9 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 304 | 0.24 | None | None | None | 13.9 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 304 | 0.21 | None | None | None | 13.91 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 304 | 0.26 | None | None | None | 13.89 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 304 | 0.25 | None | None | None | 13.9 | - |
| quality-gsm8k | 100/100 | 100 | 94/100 | 0 | 218 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 235 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 152 | 146/152 | 12 | 286 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 57 | 54/57 | 43 | 272 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 112 | 112/112 | 28 | 303 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 25 | - | 5 | 203 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 0/12 | 0 | 184 | 0.15 | None | None | None | 14.54 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 14.57 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 14.57 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 304 | 0.1 | None | None | None | 14.57 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 94/100, 잘림 0, 평균 출력 872.6 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 0, 평균 출력 889.2 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 146/164, 잘림 12, 평균 출력 1495.8 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 54/100, 잘림 43, 평균 출력 2685.9 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 112/140, 잘림 28, 평균 출력 2136.6 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 5, 평균 출력 2409.3 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 35.14, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 14.57, "per_request_e2e_tokens_per_s_median": 14.57421973408319, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 39.05, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 209.76, "per_request_e2e_tokens_per_s_median": 13.204774210132346, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 35.91, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 57.03, "per_request_e2e_tokens_per_s_median": 14.272318464378621, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 36.9, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 111.01, "per_request_e2e_tokens_per_s_median": 13.890497595505593, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
