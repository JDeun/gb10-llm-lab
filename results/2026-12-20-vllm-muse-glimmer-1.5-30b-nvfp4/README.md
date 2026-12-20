# 2026-12-20 · vllm · vllm-muse-glimmer-1.5-30b-nvfp4 (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 17 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --gpu-memory-utilization 0.6 --kv-cache-memory-bytes 28000000000 --max-num-seqs 16 --enable-chunked-prefill --enable-prefix-caching` |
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
20T12:24:09.798761211Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
--- last lines ---
2026-12-20T12:24:09.798501982Z            ^^^^^^^^^^^^^^
2026-12-20T12:24:09.798503246Z   File "/usr/local/lib/python3.12/dist-packages/vllm/tracing/otel.py", line 175, in sync_wrapper
2026-12-20T12:24:09.798504238Z     return func(*args, **kwargs)
2026-12-20T12:24:09.798505150Z            ^^^^^^^^^^^^^^^^^^^^^
2026-12-20T12:24:09.798505918Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 1120, in __init__
2026-12-20T12:24:09.798507006Z     super().__init__(
2026-12-20T12:24:09.798507806Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 682, in __init__
2026-12-20T12:24:09.798508781Z     with launch_core_engines(
2026-12-20T12:24:09.798509613Z   File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
2026-12-20T12:24:09.798510573Z     next(self.gen)
2026-12-20T12:24:09.798511293Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1351, in launch_core_engines
2026-12-20T12:24:09.798748076Z     wait_for_engine_startup(
2026-12-20T12:24:09.798758971Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1431, in wait_for_engine_startup
2026-12-20T12:24:09.798760347Z     raise RuntimeError(
2026-12-20T12:24:09.798761211Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
