# 2026-12-11 · llamacpp · llamacpp-qwen38fn-gsqrco-iq3s (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| 받은 파일 | IQ3_S/* (예상 84 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | llamacpp-qwen38fn-gsqrco-iq3s |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 210 | 0.76 | 0.76 | 282.07 | 0.0 | 1.31 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 56.09 | 31.98 | 28.72 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 54.17 | 32.98 | 32.73 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 210 | 0.1 | None | 55.01 | 32.84 | 31.72 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 210 | 0.55 | None | 222.67 | 21.55 | 20.74 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 210 | 0.48 | None | 30.21 | 21.45 | 20.75 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 210 | 0.55 | None | 242.75 | 21.55 | 20.73 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 210 | 0.18 | None | 52.25 | 20.99 | 20.73 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2906 | 0.65 | None | 816.96 | 31.7 | 25.7 | - |
| context-32k | 3/3 | 3 | 3/3 | 0 | 44945 | 0.77 | None | 718.65 | 30.47 | 24.52 | - |
| context-512 | 3/3 | 3 | 3/3 | 0 | 805 | 0.64 | None | 834.71 | 32.69 | 22.45 | - |
| context-60k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-8k | 3/3 | 3 | 3/3 | 0 | 11311 | 0.7 | None | 758.49 | 31.45 | 25.57 | - |
| quality-gsm8k | 100/100 | 100 | 96/100 | 0 | 124 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 97 | 95/97 | 3 | 140 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 149 | 147/149 | 15 | 194 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 54 | 51/54 | 46 | 177 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 110 | 105/110 | 30 | 227 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 21 | - | 9 | 102 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 794 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 86 | 0.25 | None | 205.89 | 32.91 | 30.1 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 210 | 0.12 | None | 53.92 | 32.79 | 32.41 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 210 | 0.11 | None | 57.3 | 32.8 | 32.48 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 210 | 0.09 | None | 53.06 | 32.78 | 32.52 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 266.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 95/100, 잘림 3, 평균 출력 497.9 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 147/164, 잘림 15, 평균 출력 901.1 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 51/100, 잘림 46, 평균 출력 2404.0 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 105/140, 잘림 30, 평균 출력 1414.1 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 9, 평균 출력 2016.0 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 83.1 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 24.88, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 82.32, "per_request_e2e_tokens_per_s_median": 22.018447990008244, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
