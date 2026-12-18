# 2026-12-19 · ikllama · ikllama-minicpm5-15b-a2.5b-q4km (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | openbmb/MiniCPM5-15B-A2.5B-GGUF |
| 받은 파일 | MiniCPM5-15B-A2.5B-Q4_K_M.gguf (예상 9 GB) |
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
str              = {{- bos_token }}{%- if tools %}\n    {...
llama_model_loader: - kv  40:               general.quantization_version u32              = 2
llama_model_loader: - kv  41:                          general.file_type u32              = 15
llama_model_loader: - kv  42:                      quantize.imatrix.file str              = /user/xuchengyang/models/16B-A3B-quan...
llama_model_loader: - kv  43:                   quantize.imatrix.dataset str              = /user/xuchengyang/work/runs/15b-opd12...
llama_model_loader: - kv  44:             quantize.imatrix.entries_count u32              = 332
llama_model_loader: - kv  45:              quantize.imatrix.chunks_count u32              = 92
llama_model_loader: - type  f32:  111 tensors
llama_model_loader: - type q4_K:  265 tensors
llama_model_loader: - type q6_K:   42 tensors
llama_model_load: error loading model: error loading model architecture: unknown model architecture: 'minicpm5_moe'
llama_model_load_from_file: failed to load model
llama_init_from_gpt_params: error: failed to load model '<user-home>/.cache/huggingface/hub/models--openbmb--MiniCPM5-15B-A2.5B-GGUF/snapshots/b88a7997e986940c7c55bb6f584ff73d2322ae66/MiniCPM5-15B-A2.5B-Q4_K_M.gguf'
 ERR [              load_model] unable to load model | tid="272023900698816" timestamp=1797619095 model="<user-home>/.cache/huggingface/hub/models--openbmb--MiniCPM5-15B-A2.5B-GGUF/snapshots/b88a7997e986940c7c55bb6f584ff73d2322ae66/MiniCPM5-15B-A2.5B-Q4_K_M.gguf"

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
