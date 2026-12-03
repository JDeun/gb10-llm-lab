# 2026-11-30 · magnitude · magnitude-gemma4-26b-udq4kxl (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/gemma-4-26B-A4B-it-GGUF |
| 받은 파일 | gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf (예상 16 GB) |
| 엔진 옵션 | `` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: <user-home>/.magnitude/bin/magnitude models load hf:unsloth/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf rc=1 Magnitude can't run hf:unsloth/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf: Has parts Magnitude doesn't recognize (blk.0.ffn_gate_inp.scale).


엔진 로그 끝부분:

```
Another `magnitude serve` command is already running. Stop it before starting another.

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
