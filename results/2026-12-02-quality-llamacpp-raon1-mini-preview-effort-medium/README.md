# 2026-12-02 · llamacpp · quality-llamacpp-raon1-mini-preview-effort-medium (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | KRAFTON/Raon-1-mini-preview-gguf |
| 받은 파일 | raon-1-mini-preview-Q4_K_M.gguf (예상 20 GB) |
| 엔진 옵션 | `-c 65536` |
| API 별칭 | quality-llamacpp-raon1-mini-preview-effort-medium |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 99 | 95/99 | 1 | 65 | None | None | None | None | None | - |
| quality-hrm8k-gsm8k | 100/100 | 100 | 96/100 | 0 | 73 | None | None | None | None | None | - |
| quality-humaneval | 164/164 | 160 | 155/160 | 4 | 122 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 85 | 66/85 | 15 | 110 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 112 | 94/112 | 28 | 148 | None | None | None | None | None | - |
| quality-open-ko | 12/12 | 12 | - | 0 | 41 | None | None | None | None | None | - |
| quality-tools-ko | 12/12 | 12 | 12/12 | 0 | 699 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 95/100, 잘림 1, 평균 출력 370.7 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 96/100, 잘림 0, 평균 출력 446.6 토큰
- 품질 `humaneval-subset-zeroshot`: 정답 155/164, 잘림 4, 평균 출력 1116.4 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 66/100, 잘림 15, 평균 출력 3865.1 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 94/140, 잘림 28, 평균 출력 4215.4 토큰
- 품질 `open-ko-subset-zeroshot`: 정답 0/0, 잘림 0, 평균 출력 492.6 토큰
- 품질 `tools-ko-subset-zeroshot`: 정답 12/12, 잘림 0, 평균 출력 63.1 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
