# 2026-12-01 · llamacpp · quality-llamacpp-inkling2mini-effort05 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | ggml-org/Inkling-2-Mini-GGUF |
| 받은 파일 | Inkling-2-Mini-IQ4_NL.gguf (예상 18 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | quality-llamacpp-inkling2mini-effort05 |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 100 | 96/100 | 0 | 89 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 93/100 | 0 | 138 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 161 | 145/161 | 3 | 168 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 82 | 61/82 | 18 | 191 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 138 | 119/138 | 2 | 193 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 80 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 799 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 290.9 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 93/100, 잘림 0, 평균 출력 424.1 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 145/164, 잘림 3, 평균 출력 934.5 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 61/100, 잘림 18, 평균 출력 4110.1 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 119/140, 잘림 2, 평균 출력 1352.3 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 660.3 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 131.4 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
