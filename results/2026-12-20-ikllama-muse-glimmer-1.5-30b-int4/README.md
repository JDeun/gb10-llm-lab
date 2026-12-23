# 2026-12-20 · ikllama · ikllama-muse-glimmer-1.5-30b-int4 (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | meta-models/Muse-Glimmer-1.5-30B-GGUF |
| 받은 파일 | Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf (예상 16 GB) |
| 엔진 옵션 | `-c 32768` |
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
hat_template str              = {%- set tools = tools | default(none)...
llama_model_loader: - kv  33:                      general.sampling.temp f32              = 1.000000
llama_model_loader: - kv  34:                     general.sampling.top_p f32              = 0.950000
llama_model_loader: - kv  35:                     general.sampling.top_k i32              = 64
llama_model_loader: - kv  36:                               general.name str              = Muse Glimmer 1.5 30B INT4 (Q4_K)
llama_model_loader: - kv  37:                           general.basename str              = Muse-Glimmer-1.5
llama_model_loader: - kv  38:                        general.description str              = Muse Glimmer 1.5 30B text model. INT4...
llama_model_loader: - type  f32:  313 tensors
llama_model_loader: - type q4_K:  418 tensors
llama_model_load: error loading model: error loading model vocabulary: unknown pre-tokenizer type: 'inkling2'
llama_model_load_from_file: failed to load model
llama_init_from_gpt_params: error: failed to load model '<user-home>/.cache/huggingface/hub/models--meta-models--Muse-Glimmer-1.5-30B-GGUF/snapshots/916bf4e6737f6e99751310a7d4c569f21da516aa/Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf'
 ERR [              load_model] unable to load model | tid="269837566064832" timestamp=1797746204 model="<user-home>/.cache/huggingface/hub/models--meta-models--Muse-Glimmer-1.5-30B-GGUF/snapshots/916bf4e6737f6e99751310a7d4c569f21da516aa/Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf"

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
