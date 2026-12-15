# 2026-12-12 · magnitude · magnitude-glm53-flash-udq2kxl (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/GLM-5.3-Flash-GGUF |
| 받은 파일 | UD-Q2_K_XL/* (예상 109 GB) |
| 엔진 옵션 | `` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: <user-home>/.magnitude/bin/magnitude models load hf:unsloth/GLM-5.3-Flash-GGUF/UD-Q2_K_XL/GLM-5.3-Flash-UD-Q2_K_XL-00001-of-00004.gguf rc=1 Magnitude can't run hf:unsloth/GLM-5.3-Flash-GGUF/UD-Q2_K_XL/GLM-5.3-Flash-UD-Q2_K_XL-00001-of-00004.gguf: unsupported on the cuda backend: part "blk.0.attn_k.weight" of "blk.0.attn_q.weight" is Q6K [8192, 4096], not read as its tensor is to Q5K [8192, 4096]


엔진 로그 끝부분:

```
onfig.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.
Stopping the service to install the downloaded update; clients reconnect when it is back.
Installed Magnitude 0.3.27. Restarting.
[03:23:00.397] INFO (#12): Network access resolved
  bind: 127.0.0.1
  requireApiKey: true
[03:23:00.428] INFO (#62): Model store resolved
  root: <user-home>/.magnitude/models
  source: Default
Magnitude is ready.
On this computer:   http://127.0.0.1:10100
Only this computer can reach it. To use it from other devices, turn on network access in the browser app
(http://127.0.0.1:10100, Settings → Network), or set "network": { "enabled": true } in <user-home>/.magnitude/config.json and restart.
Or reach it through an SSH tunnel: ssh -N -L 10100:127.0.0.1:10100 <you>@<this machine>
Press Ctrl+C to stop.
[03:23:09.658] INFO (#12): Network access resolved
  bind: 127.0.0.1
  requireApiKey: true
[03:23:09.695] INFO (#62): Model store resolved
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
