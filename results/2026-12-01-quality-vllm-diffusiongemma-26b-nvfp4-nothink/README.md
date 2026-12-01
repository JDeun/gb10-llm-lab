# 2026-12-01 · vllm · quality-vllm-diffusiongemma-26b-nvfp4-nothink (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/diffusiongemma-26B-A4B-it-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 19 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --gpu-memory-utilization 0.6 --max-num-seqs 16 --enable-prefix-caching` |
| API 별칭 | quality-vllm-diffusiongemma-26b-nvfp4-nothink |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-hrm8k-gsm8k | 100/100 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-humaneval | 164/164 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-kmmlu | 100/100 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-mmlu-pro | 140/140 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |
| quality-open-ko | 12/12 | 0 | 0/0 | 0 | None | None | None | None | None | None | HTTPError: HTTP Error 400: Bad Request |

- 품질 `gsm8k-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 0.0 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 0.0 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 0/164, 잘림 0, 평균 출력 0.0 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 0.0 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 0/140, 잘림 0, 평균 출력 0.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/12, 잘림 0, 평균 출력 0.0 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
