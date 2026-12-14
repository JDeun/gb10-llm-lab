# 2026-12-11 · colibri · colibri-qwen38fn-gsqrco-iq3s (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| 받은 파일 | IQ3_S/* (예상 84 GB) |
| 엔진 옵션 | `` |
| API 별칭 | colibri-qwen38fn-gsqrco-iq3s |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 2.11 | None | None | None | 0.47 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | None | None | 14.08 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.02 | None | None | None | 15.28 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.02 | None | None | None | 16.95 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 27.66 | None | None | None | 9.46 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 46.82 | None | None | None | 4.14 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 34.52 | None | None | None | 5.83 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 40.47 | None | None | None | 4.74 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 7.27 | None | None | None | 6.54 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 282.55 | None | None | None | 0.29 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 2.78 | None | None | None | 8.81 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 33.03 | None | None | None | 2.48 | - |
| quality-gsm8k | 100/100 | 99 | 96/99 | 1 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 146 | 142/146 | 11 | 194 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-kmmlu | 100/100 | 40 | 37/40 | 29 | 165 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-mmlu-pro | 140/140 | 94 | 90/94 | 18 | 224 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-open-ko | 30/30 | 17 | 0/0 | 6 | 100 | None | None | None | None | None | HTTPError: HTTP Error 429: Too Many Requests |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 1.44 | None | None | None | 14.19 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 2.17 | None | None | None | 16.0 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.86 | None | None | None | 18.5 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 1.67 | None | None | None | 15.11 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 1, 평균 출력 310.8 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 0, 평균 출력 459.9 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 142/164, 잘림 11, 평균 출력 821.9 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 37/100, 잘림 29, 평균 출력 1559.2 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 90/140, 잘림 18, 평균 출력 980.7 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/7, 잘림 6, 평균 출력 1563.7 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 79.7 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 125.07, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 16.38, "per_request_e2e_tokens_per_s_median": 4.566237803897837, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
