# 2026-12-19 · vllm · vllm-kr-zoro-1 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | trillionlabs/Zoro-1 |
| 받은 파일 | 전체/엔진 기본 (예상 9 GB) |
| 엔진 옵션 | `--max-model-len 32768 --trust-remote-code --gpu-memory-utilization 0.3 --max-num-seqs 16 --enable-chunked-prefill --enable-prefix-caching` |
| API 별칭 | vllm-kr-zoro-1 |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 168 | 0.09 | None | None | None | 11.6 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 168 | 0.08 | None | None | None | 20.38 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 168 | 0.08 | None | None | None | 21.17 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 168 | 0.08 | None | None | None | 21.04 | - |
| concurrency1-client1 | 2/2 | 0 | - | 2 | 168 | 0.08 | None | None | None | 21.12 | - |
| concurrency16-client1 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 21.31 | - |
| concurrency16-client10 | 2/2 | 0 | - | 2 | 168 | 0.19 | None | None | None | 21.33 | - |
| concurrency16-client11 | 2/2 | 0 | - | 2 | 168 | 0.21 | None | None | None | 21.34 | - |
| concurrency16-client12 | 2/2 | 0 | - | 2 | 168 | 0.21 | None | None | None | 21.3 | - |
| concurrency16-client13 | 2/2 | 0 | - | 2 | 168 | 0.33 | None | None | None | 21.33 | - |
| concurrency16-client14 | 2/2 | 0 | - | 2 | 168 | 0.16 | None | None | None | 21.31 | - |
| concurrency16-client15 | 2/2 | 0 | - | 2 | 168 | 0.32 | None | None | None | 21.34 | - |
| concurrency16-client16 | 2/2 | 0 | - | 2 | 168 | 0.32 | None | None | None | 21.34 | - |
| concurrency16-client2 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 21.32 | - |
| concurrency16-client3 | 2/2 | 0 | - | 2 | 168 | 0.17 | None | None | None | 21.31 | - |
| concurrency16-client4 | 2/2 | 0 | - | 2 | 168 | 0.22 | None | None | None | 21.32 | - |
| concurrency16-client5 | 2/2 | 0 | - | 2 | 168 | 0.22 | None | None | None | 21.28 | - |
| concurrency16-client6 | 2/2 | 0 | - | 2 | 168 | 0.32 | None | None | None | 21.34 | - |
| concurrency16-client7 | 2/2 | 0 | - | 2 | 168 | 0.13 | None | None | None | 21.35 | - |
| concurrency16-client8 | 2/2 | 0 | - | 2 | 168 | 0.32 | None | None | None | 21.34 | - |
| concurrency16-client9 | 2/2 | 0 | - | 2 | 168 | 0.34 | None | None | None | 21.32 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 168 | 0.11 | None | None | None | 25.03 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 168 | 0.15 | None | None | None | 25.01 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 168 | 0.13 | None | None | None | 25.04 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 168 | 0.15 | None | None | None | 24.99 | - |
| concurrency8-client1 | 2/2 | 0 | - | 2 | 168 | 0.19 | None | None | None | 23.55 | - |
| concurrency8-client2 | 2/2 | 0 | - | 2 | 168 | 0.14 | None | None | None | 23.58 | - |
| concurrency8-client3 | 2/2 | 0 | - | 2 | 168 | 0.21 | None | None | None | 23.57 | - |
| concurrency8-client4 | 2/2 | 0 | - | 2 | 168 | 0.17 | None | None | None | 23.59 | - |
| concurrency8-client5 | 2/2 | 0 | - | 2 | 168 | 0.2 | None | None | None | 23.6 | - |
| concurrency8-client6 | 2/2 | 0 | - | 2 | 168 | 0.11 | None | None | None | 23.61 | - |
| concurrency8-client7 | 2/2 | 0 | - | 2 | 168 | 0.21 | None | None | None | 23.58 | - |
| concurrency8-client8 | 2/2 | 0 | - | 2 | 168 | 0.19 | None | None | None | 23.56 | - |
| quality-gsm8k | 100/100 | 98 | 93/98 | 2 | 82 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 92 | 86/92 | 8 | 98 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 137 | 128/137 | 27 | 152 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 48 | 42/48 | 52 | 135 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 85 | 79/85 | 55 | 185 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 27 | - | 3 | 60 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 0/12 | 0 | 44 | 0.1 | None | None | None | 20.95 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 168 | 0.08 | None | None | None | 21.12 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 168 | 0.08 | None | None | None | 21.12 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 168 | 0.08 | None | None | None | 21.12 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 93/100, 잘림 2, 평균 출력 561.7 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 86/100, 잘림 8, 평균 출력 755.0 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 128/164, 잘림 27, 평균 출력 1363.1 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 42/100, 잘림 52, 평균 출력 2659.8 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 79/140, 잘림 55, 평균 출력 2101.2 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 3, 평균 출력 1046.1 토큰
- `concurrency1-summary.json`: `{"clients": 1, "requests": 2, "errors": 0, "wall_s": 24.25, "completion_tokens_total": 512, "aggregate_completion_tokens_per_s": 21.12, "per_request_e2e_tokens_per_s_median": 21.123074478490878, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency16-summary.json`: `{"clients": 16, "requests": 32, "errors": 0, "wall_s": 24.16, "completion_tokens_total": 8192, "aggregate_completion_tokens_per_s": 339.08, "per_request_e2e_tokens_per_s_median": 21.317414838343012, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 20.49, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 99.94, "per_request_e2e_tokens_per_s_median": 25.020078459242665, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`
- `concurrency8-summary.json`: `{"clients": 8, "requests": 16, "errors": 0, "wall_s": 21.8, "completion_tokens_total": 4096, "aggregate_completion_tokens_per_s": 187.86, "per_request_e2e_tokens_per_s_median": 23.562502020779274, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
