# 2026-12-17 · vllm · quality-vllm-kr-hyperclovax-seed-think-32b-rest (자동 실행)

**상태:** 실패 (`server_exited`)  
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

- 종류: `server_exited`
- 내용: server process ended before answering

엔진 로그 끝부분:

```
17T12:25:22.443473085Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
--- last lines ---
2026-12-17T12:25:22.443115151Z            ^^^^^^^^^^^^^^
2026-12-17T12:25:22.443117471Z   File "/usr/local/lib/python3.12/dist-packages/vllm/tracing/otel.py", line 175, in sync_wrapper
2026-12-17T12:25:22.443119439Z     return func(*args, **kwargs)
2026-12-17T12:25:22.443121007Z            ^^^^^^^^^^^^^^^^^^^^^
2026-12-17T12:25:22.443122511Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 1120, in __init__
2026-12-17T12:25:22.443210691Z     super().__init__(
2026-12-17T12:25:22.443216691Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 682, in __init__
2026-12-17T12:25:22.443218003Z     with launch_core_engines(
2026-12-17T12:25:22.443219011Z   File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
2026-12-17T12:25:22.443220163Z     next(self.gen)
2026-12-17T12:25:22.443221091Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1351, in launch_core_engines
2026-12-17T12:25:22.443458045Z     wait_for_engine_startup(
2026-12-17T12:25:22.443468845Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1431, in wait_for_engine_startup
2026-12-17T12:25:22.443471437Z     raise RuntimeError(
2026-12-17T12:25:22.443473085Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
