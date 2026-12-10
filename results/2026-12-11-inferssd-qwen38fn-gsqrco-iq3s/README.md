# 2026-12-11 · inferssd · inferssd-qwen38fn-gsqrco-iq3s (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| 받은 파일 | IQ3_S/* (예상 84 GB) |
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
subprocess.CalledProcessError: Command '['<user-home>/.local/share/inferssd/releases/source.ws3vVcGZ/venv/bin/python', '-I', '-m', 'inferssd.source.gguf_alias', '--out', '<user-home>/.local/share/inferssd/state/runs/fd1bfff9ef7842ed83cf6cbc01a7a89a/artifacts/.index-z4gijgti/index.tsv', '--summary-json', '<user-home>/.local/share/inferssd/state/runs/fd1bfff9ef7842ed83cf6cbc01a7a89a/artifacts/.index-z4gijgti/summary.json', '--model-glob', '<user-home>/.cache/huggingface/hub/blobs/69/692a40d0341816e7a902267bb139f4efd00e047aa132d07490a14d75f8620fb3']' returned non-zero exit status 1.

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
