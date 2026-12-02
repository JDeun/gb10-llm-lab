# 2026-12-02 · magnitude · magnitude-qwen38fn-iq4xs (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | bartowski/Qwen3.8-Flash-Next-GGUF |
| 받은 파일 | Qwen3.8-Flash-Next-IQ4_XS/* (예상 98 GB) |
| 엔진 옵션 | `` |
| API 별칭 | None |
| 측정 프로필 | slow |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: <user-home>/.magnitude/bin/magnitude models load hf:bartowski/Qwen3.8-Flash-Next-GGUF/Qwen3.8-Flash-Next-IQ4_XS-00001-of-00003.gguf rc=1 model not found: hf:bartowski/Qwen3.8-Flash-Next-GGUF/Qwen3.8-Flash-Next-IQ4_XS-00001-of-00003.gguf


엔진 로그 끝부분:

```
e browser app
(http://127.0.0.1:10100, Settings → Network), or set "network": { "enabled": true } in <user-home>/.magnitude/config.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.
[23:08:09.176] INFO (#12): Network access resolved
  bind: 127.0.0.1
  requireApiKey: true
[23:08:09.200] INFO (#62): Model store resolved
  root: <user-home>/.magnitude/models
  source: Default
Magnitude is ready.
On this computer:   http://127.0.0.1:10100
Only this computer can reach it. To use it from other devices, turn on network access in the browser app
(http://127.0.0.1:10100, Settings → Network), or set "network": { "enabled": true } in <user-home>/.magnitude/config.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.
[23:08:30.954] INFO (#12): Network access resolved
  bind: 127.0.0.1
  requireApiKey: true
[23:08:30.985] INFO (#62): Model store resolved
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
