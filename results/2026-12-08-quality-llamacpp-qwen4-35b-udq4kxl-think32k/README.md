# 2026-12-08 · llamacpp · quality-llamacpp-qwen4-35b-udq4kxl-think32k (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/Qwen4-35B-A3B-GGUF |
| 받은 파일 | UD-Q4_K_XL/* (예상 36 GB) |
| 엔진 옵션 | `` |
| API 별칭 | quality-llamacpp-qwen4-35b-udq4kxl-think32k |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 94 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 97/100 | 0 | 110 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 164 | 156/164 | 0 | 165 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 91 | 63/91 | 9 | 147 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 137 | 122/137 | 3 | 197 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 29 | - | 1 | 72 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 654 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 268.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 97/100, 잘림 0, 평균 출력 249.2 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 156/164, 잘림 0, 평균 출력 602.0 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 63/100, 잘림 9, 평균 출력 7487.4 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 122/140, 잘림 3, 평균 출력 1811.2 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 1, 평균 출력 3583.2 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 74.8 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
