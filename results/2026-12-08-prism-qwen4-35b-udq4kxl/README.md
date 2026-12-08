# 2026-12-08 · prism · prism-qwen4-35b-udq4kxl (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | unsloth/Qwen4-35B-A3B-GGUF |
| 받은 파일 | UD-Q4_K_XL/* (예상 36 GB) |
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
238 W srv  server_setup: security: no API key is set and CORS allows all origins (see https://github.com/ggml-org/llama.cpp/pull/25655)
0.00.202.665 I srv    load_model: loading model '<user-home>/.cache/huggingface/hub/models--unsloth--Qwen4-35B-A3B-GGUF/snapshots/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf'
0.00.303.662 E llama_model_load: error loading model: error loading model vocabulary: unknown pre-tokenizer type: 'qwen4'
0.00.303.669 E llama_model_load_from_file_impl: failed to load model
0.00.304.625 E common_fit_params: encountered an error while trying to fit params to free device memory: failed to load model
0.00.399.395 E llama_model_load: error loading model: error loading model vocabulary: unknown pre-tokenizer type: 'qwen4'
0.00.399.400 E llama_model_load_from_file_impl: failed to load model
0.00.399.406 E cmn  common_init_: failed to load model '<user-home>/.cache/huggingface/hub/models--unsloth--Qwen4-35B-A3B-GGUF/snapshots/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf'
0.00.399.410 E srv    load_model: failed to load model, '<user-home>/.cache/huggingface/hub/models--unsloth--Qwen4-35B-A3B-GGUF/snapshots/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf'
0.00.399.412 I srv    operator(): operator(): cleaning up before exit...
0.00.401.212 E srv  server_run_i: exiting due to model loading error

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
