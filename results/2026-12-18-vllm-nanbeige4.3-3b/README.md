# 2026-12-18 · vllm · vllm-nanbeige4.3-3b (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | Nanbeige/Nanbeige4.3-3B |
| 받은 파일 | 전체/엔진 기본 (예상 8 GB) |
| 엔진 옵션 | `--max-model-len 32768 --trust-remote-code --gpu-memory-utilization 0.3 --max-num-seqs 16 --enable-chunked-prefill --enable-prefix-caching` |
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
18T14:38:55.301460438Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
--- last lines ---
2026-12-18T14:38:55.300622207Z            ^^^^^^^^^^^^^^
2026-12-18T14:38:55.300623407Z   File "/usr/local/lib/python3.12/dist-packages/vllm/tracing/otel.py", line 175, in sync_wrapper
2026-12-18T14:38:55.300624527Z     return func(*args, **kwargs)
2026-12-18T14:38:55.300625439Z            ^^^^^^^^^^^^^^^^^^^^^
2026-12-18T14:38:55.300626351Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 1120, in __init__
2026-12-18T14:38:55.300924456Z     super().__init__(
2026-12-18T14:38:55.300935752Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 682, in __init__
2026-12-18T14:38:55.300936968Z     with launch_core_engines(
2026-12-18T14:38:55.300938024Z   File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
2026-12-18T14:38:55.301004874Z     next(self.gen)
2026-12-18T14:38:55.301006026Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1351, in launch_core_engines
2026-12-18T14:38:55.301220447Z     wait_for_engine_startup(
2026-12-18T14:38:55.301228656Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1431, in wait_for_engine_startup
2026-12-18T14:38:55.301452118Z     raise RuntimeError(
2026-12-18T14:38:55.301460438Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
