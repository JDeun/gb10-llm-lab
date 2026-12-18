# 2026-12-18 · magnitude · magnitude-nanbeige4.3-3b-q4km (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | Nanbeige/Nanbeige4.3-3B-GGUF |
| 받은 파일 | Nanbeige4.3-3B-Q4_K_M.gguf (예상 3 GB) |
| 엔진 옵션 | `-c 32768` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: <user-home>/.magnitude/bin/magnitude models load hf:Nanbeige/Nanbeige4.3-3B-GGUF/Nanbeige4.3-3B-Q4_K_M.gguf rc=1 Magnitude can't run hf:Nanbeige/Nanbeige4.3-3B-GGUF/Nanbeige4.3-3B-Q4_K_M.gguf: no registered model family recognizes architecture "nanbeige"; unsupported GGUF tokenizer: metadata "tokenizer.ggml.metaspace.prepend_scheme", metadata "tokenizer.ggml.add_space_prefix", tokenizer model "llama", pre-tokenizer Some("default")


엔진 로그 끝부분:

```
8] WARN (#4614): ICN inference event stream terminated
  cause: GeneratedClientIncompleteStreamError: An error has occurred
    at <anonymous> (/$bunfs/root/magnitude-service:241493:58)
Installed Magnitude 0.3.38. Restarting.
[23:33:36.049] INFO (#12): Network access resolved
  remoteApp: false
  bind: 127.0.0.1
  requireApiKey: true
[23:33:36.076] INFO (#61): Model store resolved
  root: <user-home>/.magnitude/models
  source: Default
Magnitude is ready.
On this computer:   http://127.0.0.1:10100
Only this computer can reach it. To use it from other devices, turn on network access in the browser app
(http://127.0.0.1:10100, Settings → Network), or set "network": { "enabled": true } in <user-home>/.magnitude/config.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.
[23:33:43.391] INFO (#12): Network access resolved
  remoteApp: false
  bind: 127.0.0.1
  requireApiKey: true
[23:33:43.420] INFO (#61): Model store resolved
  root: <user-home>/.magnitude/models
  source: Default
Magnitude is ready.
On this computer:   http://127.0.0.1:10100
Only this computer can reach it. To use it from other devices, turn on network access in the browser app
(http://127.0.0.1:10100, Settings → Network), or set "network": { "enabled": true } in <user-home>/.magnitude/config.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
