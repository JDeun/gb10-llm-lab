# 2026-12-08 · ikllama · ikllama-qwen4-35b-udq4kxl (자동 실행)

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
           quantize.imatrix.entries_count u32              = 632
llama_model_loader: - kv  66:              quantize.imatrix.chunks_count u32              = 93
llama_model_loader: - kv  67:                                   split.no u16              = 0
llama_model_loader: - kv  68:                        split.tensors.count i32              = 912
llama_model_loader: - kv  69:                                split.count u16              = 2
llama_model_loader: - type  f32:  335 tensors
llama_model_loader: - type  f16:    1 tensors
llama_model_loader: - type q8_0:  412 tensors
llama_model_loader: - type q4_K:   48 tensors
llama_model_loader: - type q5_K:   65 tensors
llama_model_loader: - type q6_K:   25 tensors
llama_model_loader: - type iq4_nl:    2 tensors
llama_model_loader: - type bf16:   24 tensors
llama_model_load: error loading model: error loading model vocabulary: unknown pre-tokenizer type: 'qwen4'
llama_model_load_from_file: failed to load model
llama_init_from_gpt_params: error: failed to load model '<user-home>/.cache/huggingface/hub/models--unsloth--Qwen4-35B-A3B-GGUF/snapshots/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf'
 ERR [              load_model] unable to load model | tid="272250724202688" timestamp=1796726980 model="<user-home>/.cache/huggingface/hub/models--unsloth--Qwen4-35B-A3B-GGUF/snapshots/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf"

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
