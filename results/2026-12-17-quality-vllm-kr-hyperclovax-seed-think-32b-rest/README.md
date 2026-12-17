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
17T12:26:43.027202138Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
--- last lines ---
2026-12-17T12:26:43.026773707Z            ^^^^^^^^^^^^^^
2026-12-17T12:26:43.026774539Z   File "/usr/local/lib/python3.12/dist-packages/vllm/tracing/otel.py", line 175, in sync_wrapper
2026-12-17T12:26:43.026821949Z     return func(*args, **kwargs)
2026-12-17T12:26:43.026823005Z            ^^^^^^^^^^^^^^^^^^^^^
2026-12-17T12:26:43.026823949Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 1120, in __init__
2026-12-17T12:26:43.027066389Z     super().__init__(
2026-12-17T12:26:43.027090806Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/core_client.py", line 682, in __init__
2026-12-17T12:26:43.027092054Z     with launch_core_engines(
2026-12-17T12:26:43.027093046Z   File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
2026-12-17T12:26:43.027093942Z     next(self.gen)
2026-12-17T12:26:43.027106423Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1351, in launch_core_engines
2026-12-17T12:26:43.027199194Z     wait_for_engine_startup(
2026-12-17T12:26:43.027200234Z   File "/usr/local/lib/python3.12/dist-packages/vllm/v1/engine/utils.py", line 1431, in wait_for_engine_startup
2026-12-17T12:26:43.027201322Z     raise RuntimeError(
2026-12-17T12:26:43.027202138Z RuntimeError: Engine core initialization failed. See root cause above. Failed core proc(s): {}
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
