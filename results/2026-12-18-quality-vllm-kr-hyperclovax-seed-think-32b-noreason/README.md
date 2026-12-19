# 2026-12-18 · vllm · quality-vllm-kr-hyperclovax-seed-think-32b-noreason (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | naver-hyperclovax/HyperCLOVAX-SEED-Think-32B |
| 받은 파일 | 전체/엔진 기본 (예상 67 GB) |
| 엔진 옵션 | `--max-model-len 65536 --max-num-seqs 4 --gpu-memory-utilization 0.85 --trust-remote-code --reasoning-parser deepseek_r1 --model-impl transformers` |
| API 별칭 | quality-vllm-kr-hyperclovax-seed-think-32b-noreason |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 0 | 0/0 | 0 | 86 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 0 | 0/0 | 0 | 93 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 0 | 0/0 | 0 | 161 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 0 | 0/0 | 0 | 140 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 0 | 0/0 | 0 | 196 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 0 | - | 0 | 60 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 272.5 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 177.0 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 0/164, 잘림 0, 평균 출력 79.0 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 0/100, 잘림 0, 평균 출력 237.4 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 0/140, 잘림 0, 평균 출력 390.6 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 274.0 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
