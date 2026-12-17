# 2026-12-17 · magnitude · magnitude-kr-solar-open-100b-q4km (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | mradermacher/Solar-Open-100B-GGUF |
| 받은 파일 | Solar-Open-100B.Q4_K_M.gguf (예상 62 GB) |
| 엔진 옵션 | `` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: <user-home>/.magnitude/bin/magnitude models load hf:mradermacher/Solar-Open-100B-GGUF/Solar-Open-100B.Q4_K_M.gguf rc=1 Magnitude can't run hf:mradermacher/Solar-Open-100B-GGUF/Solar-Open-100B.Q4_K_M.gguf: no registered model family recognizes architecture "glm4moe"; unsupported GGUF tokenizer: tokenizer model "gpt2", pre-tokenizer Some("solar-open"); the chat template's default reasoning is not exactly one of its efforts


엔진 로그 끝부분:

```
] INFO (#62): Model store resolved
  root: <user-home>/.magnitude/models
  source: Default
Magnitude is ready.
On this computer:   http://127.0.0.1:10100
Only this computer can reach it. To use it from other devices, turn on network access in the browser app
(http://127.0.0.1:10100, Settings → Network), or set "network": { "enabled": true } in <user-home>/.magnitude/config.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.
Stopping the service to install the downloaded update; clients reconnect when it is back.
Installed Magnitude 0.3.35. Restarting.
[12:56:50.833] INFO (#12): Network access resolved
  remoteApp: false
  bind: 127.0.0.1
  requireApiKey: true
[12:56:50.872] INFO (#61): Model store resolved
  root: <user-home>/.magnitude/models
  source: Default
[12:56:59.709] INFO (#12): Network access resolved
  remoteApp: false
  bind: 127.0.0.1
  requireApiKey: true
[12:56:59.753] INFO (#61): Model store resolved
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
