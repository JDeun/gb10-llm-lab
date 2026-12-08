# 2026-12-08 · inferssd · inferssd-qwen4-35b-udq4kxl (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/Qwen4-35B-A3B-GGUF |
| 받은 파일 | UD-Q4_K_XL/* (예상 36 GB) |
| 엔진 옵션 | `` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `server_exited`
- 내용: server process ended before answering

엔진 로그 끝부분:

```
local/share/inferssd/releases/source.ws3vVcGZ/venv/lib/python3.12/site-packages/inferssd/launch/live.py", line 118, in __call__
    return self.artifacts(fact)
           ^^^^^^^^^^^^^^^^^^^^
  File "<user-home>/.local/share/inferssd/releases/source.ws3vVcGZ/venv/lib/python3.12/site-packages/inferssd/launch/recorded.py", line 187, in __call__
    generate_alias(
  File "<user-home>/.local/share/inferssd/releases/source.ws3vVcGZ/venv/lib/python3.12/site-packages/inferssd/launch/recorded.py", line 109, in generate_alias
    run(command)
  File "<user-home>/.local/share/inferssd/releases/source.ws3vVcGZ/venv/lib/python3.12/site-packages/inferssd/launch/recorded.py", line 124, in run_indexer
    subprocess.run(command, check=True, stdout=sys.stderr.fileno())
  File "/usr/lib/python3.12/subprocess.py", line 571, in run
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['<user-home>/.local/share/inferssd/releases/source.ws3vVcGZ/venv/bin/python', '-I', '-m', 'inferssd.source.gguf_alias', '--out', '<user-home>/.local/share/inferssd/state/runs/7a9189f8a9674cd38d76e332d8c95580/artifacts/.index-fo1hknse/index.tsv', '--summary-json', '<user-home>/.local/share/inferssd/state/runs/7a9189f8a9674cd38d76e332d8c95580/artifacts/.index-fo1hknse/summary.json', '--model-glob', '<user-home>/.cache/huggingface/hub/blobs/a0/a0192870d6689fe81c6ffe8d2789aa44880e56b600226ca1616dd1764e8b0a4c']' returned non-zero exit status 1.

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
