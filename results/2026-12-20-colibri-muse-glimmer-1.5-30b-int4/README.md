# 2026-12-20 · colibri · colibri-muse-glimmer-1.5-30b-int4 (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-GGUF |
| 받은 파일 | Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf (예상 16 GB) |
| 엔진 옵션 | `-c 32768` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: python3 <user-home>/llm/src/colibri/c/coli import <user-home>/.cache/huggingface/hub/models--meta-models--Muse-Glimmer-1.5-30B-GGUF/snapshots/916bf4e6737f6e99751310a7d4c569f21da516aa/Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf rc=1 architecture 'muse-glimmer' is not supported yet (supported: qwen35moe, qwen35, qwen3moe, qwen3, flint, muse-spark, lfm3, deepseek4, inkling, glm5-next, glm-dsa, mistral-large4, mimo2, deepseek41, kimi-k3, olmoe, qwen4exp)


엔진 로그 끝부분:

```

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
