# 2026-12-01 · llamacpp · llamacpp-raon1-mini-q4km (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | KRAFTON/Raon-1-mini-gguf |
| 받은 파일 | raon-1-mini-Q4_K_M.gguf (예상 20 GB) |
| 엔진 옵션 | `-c 65536` |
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
n  common_param: common_params_print_info: verbosity = 3 (adjust with the `-lv N` CLI arg)
0.00.235.216 W srv  server_setup: security: no API key is set and CORS allows all origins (see https://github.com/ggml-org/llama.cpp/pull/25655)
0.00.237.744 I srv    load_model: loading model '<user-home>/.cache/huggingface/hub/models--KRAFTON--Raon-1-mini-gguf/snapshots/5369b6d7a035fb68a6122297cbf2fa56d9dd3a6d/raon-1-mini-Q4_K_M.gguf'
0.00.484.448 E llama_model_load: error loading model: done_getting_tensors: wrong number of tensors; expected 736, got 731
0.00.484.462 E llama_model_load_from_file_impl: failed to load model
0.00.485.412 E common_fit_params: encountered an error while trying to fit params to free device memory: failed to load model
0.00.707.129 E llama_model_load: error loading model: done_getting_tensors: wrong number of tensors; expected 736, got 731
0.00.707.137 E llama_model_load_from_file_impl: failed to load model
0.00.707.145 E cmn  common_init_: failed to load model '<user-home>/.cache/huggingface/hub/models--KRAFTON--Raon-1-mini-gguf/snapshots/5369b6d7a035fb68a6122297cbf2fa56d9dd3a6d/raon-1-mini-Q4_K_M.gguf'
0.00.707.150 E srv    load_model: failed to load model, '<user-home>/.cache/huggingface/hub/models--KRAFTON--Raon-1-mini-gguf/snapshots/5369b6d7a035fb68a6122297cbf2fa56d9dd3a6d/raon-1-mini-Q4_K_M.gguf'
0.00.707.175 I srv    operator(): operator(): cleaning up before exit...
0.00.709.968 E srv  server_run_i: exiting due to model loading error

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
