# 2026-12-22 · llamacpp · llamacpp-muse-glimmer-1.5-30b-int4-draft (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-GGUF |
| 받은 파일 | Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf, dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf (예상 18 GB) |
| 엔진 옵션 | `-c 32768 --spec-draft-n-max 3 --spec-draft-n-min 1` |
| API 별칭 | llamacpp-muse-glimmer-1.5-30b-int4-draft |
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
| capacity-cap1 | 1/1 | 0 | - | 1 | 304 | None | None | 291.24 | 0.0 | 0.93 | - |
| capacity-cap16 | 1/1 | 0 | - | 1 | 304 | 0.7 | None | 15.06 | 17.23 | 12.95 | - |
| capacity-cap256 | 1/1 | 0 | - | 1 | 304 | 0.54 | None | 15.6 | 19.2 | 18.78 | - |
| capacity-cap64 | 1/1 | 0 | - | 1 | 304 | 0.55 | None | 15.05 | 21.78 | 19.59 | - |
| concurrency4-client1 | 2/2 | 0 | - | 2 | 304 | 0.83 | None | 193.23 | 26.34 | 24.78 | - |
| concurrency4-client2 | 2/2 | 0 | - | 2 | 304 | 0.83 | None | 192.75 | 26.68 | 25.09 | - |
| concurrency4-client3 | 2/2 | 0 | - | 2 | 304 | 0.83 | None | 192.27 | 26.91 | 25.24 | - |
| concurrency4-client4 | 2/2 | 0 | - | 2 | 304 | 0.69 | None | 25.16 | 25.95 | 25.22 | - |
| context-2k | 3/3 | 3 | 3/3 | 0 | 2479 | 0.65 | None | 34.04 | 19.32 | 18.58 | - |
| context-32k | 1/3 | 0 | 0/0 | 0 | None | None | None | None | None | None | {'kind': 'http_error', 'status': 400, 'detail': '{"error":{" |
| context-512 | 3/3 | 3 | 3/3 | 0 | 767 | 1.68 | None | 357.06 | 21.99 | 20.89 | - |
| context-8k | 3/3 | 3 | 3/3 | 0 | 9312 | 0.37 | None | 64.94 | 40.95 | 39.74 | - |
| quality-gsm8k | 100/100 | 98 | 93/98 | 2 | 218 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 235 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 148 | 144/148 | 16 | 286 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 61 | 53/61 | 39 | 272 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 111 | 104/111 | 29 | 303 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 25 | - | 5 | 203 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 1121 | None | None | None | None | None | - |
| sanity-512 | 12/12 | 12 | 12/12 | 0 | 184 | 0.89 | None | 58.55 | 18.8 | 17.86 | - |
| throughput-1 | 1/1 | 0 | - | 1 | 304 | 0.44 | None | 479.98 | 42.1 | 39.91 | - |
| throughput-2 | 1/1 | 0 | - | 1 | 304 | 0.29 | None | 30.39 | 39.78 | 38.69 | - |
| throughput-3 | 1/1 | 0 | - | 1 | 304 | 0.28 | None | 31.49 | 39.71 | 38.72 | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 93/100, 잘림 2, 평균 출력 905.1 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 0, 평균 출력 857.6 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 144/164, 잘림 16, 평균 출력 1604.5 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 53/100, 잘림 39, 평균 출력 2650.9 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 104/140, 잘림 29, 평균 출력 2197.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 5, 평균 출력 2429.0 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 221.2 토큰
- `concurrency4-summary.json`: `{"clients": 4, "requests": 8, "errors": 0, "wall_s": 20.74, "completion_tokens_total": 2048, "aggregate_completion_tokens_per_s": 98.73, "per_request_e2e_tokens_per_s_median": 25.799971831412307, "note": "Aggregate = all completion tokens / wall time from first start to last end; includes prefill."}`

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
