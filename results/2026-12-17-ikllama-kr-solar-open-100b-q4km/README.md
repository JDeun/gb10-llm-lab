# 2026-12-17 · ikllama · ikllama-kr-solar-open-100b-q4km (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | mradermacher/Solar-Open-100B-GGUF |
| 받은 파일 | Solar-Open-100B.Q4_K_M.gguf (예상 62 GB) |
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
iB
Layer 39:   1130.97,    256.00,   1386.97      120.00  MiB
Layer 40:   1130.97,    256.00,   1386.97      120.00  MiB
Layer 41:   1298.29,    256.00,   1554.29      120.00  MiB
Layer 42:   1298.29,    256.00,   1554.29      120.00  MiB
Layer 43:   1298.29,    256.00,   1554.29      120.00  MiB
Layer 44:   1298.29,    256.00,   1554.29      120.00  MiB
Layer 45:   1298.29,    256.00,   1554.29      120.00  MiB
Layer 46:   1298.29,    256.00,   1554.29      120.00  MiB
Layer 47:   1298.29,    256.00,   1554.29      120.00  MiB
Layer 48:    630.00,    264.00,    894.00 MiB (output layer)
--------------------------------------------------------------------------
Total   :  58302.21,  12552.00,  70854.21 MiB
Memory required for model tensors + cache: 71484 MiB
Memory available on all devices - compute: 34108 MiB
llm_load_tensors: ggml ctx size =    0.65 MiB
llama_model_load: error loading model: check_tensor_dims: tensor 'blk.0.attn_q.bias' not found
llama_model_load_from_file: failed to load model
llama_init_from_gpt_params: error: failed to load model '<user-home>/.cache/huggingface/hub/models--mradermacher--Solar-Open-100B-GGUF/snapshots/246791d34801f26e406ef33a02601dc301f83a76/Solar-Open-100B.Q4_K_M.gguf'
 ERR [              load_model] unable to load model | tid="248637021010112" timestamp=1797479751 model="<user-home>/.cache/huggingface/hub/models--mradermacher--Solar-Open-100B-GGUF/snapshots/246791d34801f26e406ef33a02601dc301f83a76/Solar-Open-100B.Q4_K_M.gguf"

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
