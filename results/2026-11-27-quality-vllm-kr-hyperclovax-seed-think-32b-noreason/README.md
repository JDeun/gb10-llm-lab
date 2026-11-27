# 2026-11-27 · vllm · quality-vllm-kr-hyperclovax-seed-think-32b-noreason (자동 실행)

**상태:** 실패 (`download_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | naver-hyperclovax/HyperCLOVAX-SEED-Think-32B |
| 받은 파일 | 전체/엔진 기본 (예상 67 GB) |
| 엔진 옵션 | `--max-model-len 65536 --max-num-seqs 4 --gpu-memory-utilization 0.85 --trust-remote-code --reasoning-parser deepseek_r1 --model-impl transformers` |
| API 별칭 | None |
| 측정 프로필 | quality |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `download_failed`
- 내용: <user-home>/.local/bin/uvx --from huggingface_hub[hf_xet] hf rc=2 error: Request failed after 3 retries in 46.8s
  cause: Failed to fetch: https://pypi.org/simple/huggingface-hub/
  cause: error sending request for url (https://pypi.org/simple/huggingface-hub/)
  cause: client error (Connect)
  cause: operation timed out


엔진 로그 끝부분:

```
Error response from daemon: No such container: lab-vllm
--- last lines ---
Error response from daemon: No such container: lab-vllm
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
