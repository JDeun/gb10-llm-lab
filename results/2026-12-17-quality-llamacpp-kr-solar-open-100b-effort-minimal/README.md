# 2026-12-17 · llamacpp · quality-llamacpp-kr-solar-open-100b-effort-minimal (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | mradermacher/Solar-Open-100B-GGUF |
| 받은 파일 | Solar-Open-100B.Q4_K_M.gguf (예상 62 GB) |
| 엔진 옵션 | `-c 32768 --reasoning-budget 0` |
| API 별칭 | quality-llamacpp-kr-solar-open-100b-effort-minimal |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "quality": "step_timeout_28800s"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quality-gsm8k | 100/100 | 98 | 81/98 | 1 | 143 | None | None | None | None | None | HTTPError: HTTP Error 500: Internal Server Error |
| quality-hrm8k-gsm8k | 100/100 | 99 | 92/99 | 1 | 142 | None | None | None | None | None | - |
| quality-kmmlu | 100/100 | 90 | 56/90 | 10 | 167 | None | None | None | None | None | - |
| quality-mmlu-pro | 140/140 | 119 | 104/119 | 21 | 234 | None | None | None | None | None | - |

- 품질 `gsm8k-subset-zeroshot`: 정답 81/100, 잘림 1, 평균 출력 444.2 토큰
- 품질 `hrm8k-gsm8k-subset-zeroshot`: 정답 92/100, 잘림 1, 평균 출력 469.6 토큰
- 품질 `kmmlu-subset-zeroshot`: 정답 56/100, 잘림 10, 평균 출력 1086.3 토큰
- 품질 `mmlu-pro-subset-zeroshot`: 정답 104/140, 잘림 21, 평균 출력 1599.2 토큰

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
