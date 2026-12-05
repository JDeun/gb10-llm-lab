# 2026-12-03 · colibri · colibri-qwen38fn-iq4xs (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | bartowski/Qwen3.8-Flash-Next-GGUF |
| 받은 파일 | Qwen3.8-Flash-Next-IQ4_XS/* (예상 98 GB) |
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
[gguf] <user-home>/.cache/huggingface/hub/blobs/18/184bd049d160a5a16c36347af731c493a3e2ecd1cd67b4009297cc67b395ac0a: 1 file(s), 194 tensors, read in place (native ggml types, no conversion)
== Qwen3.8-Flash-Next native text engine | cache=512/layer | CPU ==
[tok] loaded 248320 base pieces + 33 added tokens (max id 248319) from <user-home>/llm/colibri-models/colibri-qwen38fn-iq4xs/tokenizer.json
GGUF: no tensor for model.layers.7.attn_hyper_connection.hc_norm.weight
Traceback (most recent call last):
  File "<user-home>/llm/src/colibri/c/coli", line 4295, in <module>
    main()
  File "<user-home>/llm/src/colibri/c/coli", line 4288, in main
    sys.exit(handler(a) or 0)
             ^^^^^^^^^^
  File "<user-home>/llm/src/colibri/c/coli", line 3479, in cmd_serve
    openai_server.serve(a.model,a.host,a.port,model_id,a.api_key,
  File "<user-home>/llm/src/colibri/c/openai_server.py", line 10350, in serve
    runtime = start_engine()
              ^^^^^^^^^^^^^^
  File "<user-home>/llm/src/colibri/c/openai_server.py", line 10341, in start_engine
    return Engine(engine,model,cap,max_tokens,env,kv_slots,family)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<user-home>/llm/src/colibri/c/openai_server.py", line 6918, in __init__
    raise RuntimeError(f"{error} ({engine_exit_status(status)})") from None
RuntimeError: colibri engine exited unexpectedly (exit status 1)

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
