# 2026-11-26 · llamacpp · quality-llamacpp-inkling2mini-effort00 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | ggml-org/Inkling-2-Mini-GGUF |
| 받은 파일 | Inkling-2-Mini-IQ4_NL.gguf (예상 18 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | quality-llamacpp-inkling2mini-effort00 |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 100 | 95/100 | 0 | 87 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 93/100 | 0 | 136 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 160 | 145/160 | 4 | 166 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 76 | 58/76 | 24 | 189 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 132 | 115/132 | 8 | 191 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 78 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 11/12 | 0 | 797 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 0, 평균 출력 320.0 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 93/100, 잘림 0, 평균 출력 469.7 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 145/164, 잘림 4, 평균 출력 1202.3 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 58/100, 잘림 24, 평균 출력 4953.3 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 115/140, 잘림 8, 평균 출력 2019.0 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 610.6 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 11/12, 잘림 0, 평균 출력 109.2 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
