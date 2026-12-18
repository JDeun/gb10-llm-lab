# 2026-12-19 · magnitude · magnitude-minicpm5-15b-a2.5b-q4km (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | openbmb/MiniCPM5-15B-A2.5B-GGUF |
| 받은 파일 | MiniCPM5-15B-A2.5B-Q4_K_M.gguf (예상 9 GB) |
| 엔진 옵션 | `-c 32768` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: <user-home>/.magnitude/bin/magnitude models load hf:openbmb/MiniCPM5-15B-A2.5B-GGUF/MiniCPM5-15B-A2.5B-Q4_K_M.gguf rc=1 Magnitude can't run hf:openbmb/MiniCPM5-15B-A2.5B-GGUF/MiniCPM5-15B-A2.5B-Q4_K_M.gguf: no registered model family recognizes architecture "minicpm5_moe"


엔진 로그 끝부분:

```
8] WARN (#3655): ICN inference event stream terminated
  cause: GeneratedClientIncompleteStreamError: An error has occurred
    at <anonymous> (/$bunfs/root/magnitude-service:241493:58)
Installed Magnitude 0.3.39. Restarting.
[03:40:48.375] INFO (#12): Network access resolved
  remoteApp: false
  bind: 127.0.0.1
  requireApiKey: true
[03:40:48.408] INFO (#61): Model store resolved
  root: <user-home>/.magnitude/models
  source: Default
Magnitude is ready.
On this computer:   http://127.0.0.1:10100
Only this computer can reach it. To use it from other devices, turn on network access in the browser app
(http://127.0.0.1:10100, Settings → Network), or set "network": { "enabled": true } in <user-home>/.magnitude/config.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.
[03:40:54.392] INFO (#12): Network access resolved
  remoteApp: false
  bind: 127.0.0.1
  requireApiKey: true
[03:40:54.420] INFO (#61): Model store resolved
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
