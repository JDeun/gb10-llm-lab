# 2026-12-02 · vllm · quality-vllm-qwen36-27b-fp8-nothink (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | Qwen/Qwen3.6-27B-FP8 |
| 받은 파일 | 전체/엔진 기본 (예상 31 GB) |
| 엔진 옵션 | `--max-model-len 131072 --max-num-seqs 4 --gpu-memory-utilization 0.6 --reasoning-parser qwen3` |
| API 별칭 | quality-vllm-qwen36-27b-fp8-nothink |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 84 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 93/100 | 0 | 100 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 160/164 | 0 | 154 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 96 | 73/96 | 4 | 137 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 137 | 122/137 | 3 | 187 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 54 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 335.8 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 93/100, 잘림 0, 평균 출력 267.1 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 160/164, 잘림 0, 평균 출력 272.4 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 73/100, 잘림 4, 평균 출력 701.0 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 122/140, 잘림 3, 평균 출력 1007.1 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 533.0 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
