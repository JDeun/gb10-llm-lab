# 2026-12-12 · ikllama · quality-ikllama-glm53-flash-udq2kxl (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/GLM-5.3-Flash-GGUF |
| 받은 파일 | UD-Q2_K_XL/* (예상 109 GB) |
| 엔진 옵션 | `-c 32768 -ot exps=CPU` |
| API 별칭 | quality-ikllama-glm53-flash-udq2kxl |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 30/30 | 30 | 29/30 | 0 | 84 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 30/30 | 29 | 28/29 | 1 | 137 | None | None | None | None | None | - |
| quality-humaneval | 30/30 | 27 | 27/27 | 3 | 117 | None | None | None | None | None | - |
| quality-kmmlu | 30/30 | 18 | 15/18 | 12 | 136 | None | None | None | None | None | - |
| quality-mmlu-pro | 30/30 | 23 | 21/23 | 7 | 246 | None | None | None | None | None | - |
| quality-open-ko | 30/30 | 17 | - | 13 | 82 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 630 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot-first30`: 정답 29/30, 잘림 0, 평균 출력 256.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot-first30`: 정답 28/30, 잘림 1, 평균 출력 398.4 토큰
- 품질 `humaneval-subset-zeroshot-first30`: 정답 27/30, 잘림 3, 평균 출력 1685.9 토큰
- 품질 `kmmlu-subset-zeroshot-first30`: 정답 15/30, 잘림 12, 평균 출력 2336.5 토큰
- 품질 `mmlu-pro-subset-zeroshot-first30`: 정답 21/30, 잘림 7, 평균 출력 1923.5 토큰
- 품질 `open-ko-subset-zeroshot-first30`: 정답 0/0, 잘림 13, 평균 출력 2892.1 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 69.0 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
