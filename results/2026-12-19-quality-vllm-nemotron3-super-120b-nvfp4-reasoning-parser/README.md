# 2026-12-19 · vllm · quality-vllm-nemotron3-super-120b-nvfp4-reasoning-parser (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 80 GB) |
| 엔진 옵션 | `--max-model-len 131072 --gpu-memory-utilization 0.85 --max-num-seqs 4 --trust-remote-code --reasoning-parser deepseek_r1` |
| API 별칭 | quality-vllm-nemotron3-super-120b-nvfp4-reasoning-parser |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 99 | 96/99 | 1 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 98 | 76/98 | 2 | 106 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 160 | 156/160 | 4 | 154 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 67 | 51/67 | 33 | 149 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 111 | 99/111 | 29 | 181 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 26 | - | 4 | 69 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 1, 평균 출력 341.1 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 76/100, 잘림 2, 평균 출력 426.3 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 156/164, 잘림 4, 평균 출력 723.7 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 51/100, 잘림 33, 평균 출력 2177.4 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 99/140, 잘림 29, 평균 출력 1591.8 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 4, 평균 출력 1641.7 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
