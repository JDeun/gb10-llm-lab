# 2026-11-27 · llamacpp · quality-llamacpp-kr-solar-open-100b-effort-minimal (자동 실행)

**상태:** 실패 (`download_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | mradermacher/Solar-Open-100B-GGUF |
| 받은 파일 | Solar-Open-100B.Q4_K_M.gguf (예상 62 GB) |
| 엔진 옵션 | `-c 32768 --reasoning-budget 0` |
| API 별칭 | None |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `download_failed`
- 내용: <user-home>/.local/bin/uvx --from huggingface_hub[hf_xet] hf rc=2 error: Request failed after 3 retries in 50.5s
  cause: Failed to fetch: https://pypi.org/simple/huggingface-hub/
  cause: error sending request for url (https://pypi.org/simple/huggingface-hub/)
  cause: client error (Connect)
  cause: operation timed out


엔진 로그 끝부분:

```

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
