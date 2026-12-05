# 2026-12-02 · vllm · vllm-memt-1.0-nano-transformers (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | MemTensor/MemT-1.0-Nano |
| 받은 파일 | 전체/엔진 기본 (예상 70 GB) |
| 엔진 옵션 | `--max-model-len 32768 --trust-remote-code --gpu-memory-utilization 0.75 --max-num-seqs 4 --model-impl transformers` |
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
    raise TypeError(
TypeError: Invalid type of HuggingFace processor. Expected type: <class 'transformers.processing_utils.ProcessorMixin'>, but found type: <class 'transformers.models.qwen2.tokenization_qwen2.Qwen2Tokenizer'>
--- last lines ---
  File "/usr/local/lib/python3.12/dist-packages/vllm/multimodal/processing/context.py", line 472, in get_hf_processor
    return self.ctx.get_hf_processor(**kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/dist-packages/vllm/multimodal/processing/context.py", line 325, in get_hf_processor
    return cached_processor_from_config(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/dist-packages/vllm/transformers_utils/processor.py", line 398, in cached_processor_from_config
    return cached_get_processor_without_dynamic_kwargs(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/dist-packages/vllm/transformers_utils/processor.py", line 366, in cached_get_processor_without_dynamic_kwargs
    processor = cached_get_processor(
                ^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/dist-packages/vllm/transformers_utils/processor.py", line 274, in get_processor
    raise TypeError(
TypeError: Invalid type of HuggingFace processor. Expected type: <class 'transformers.processing_utils.ProcessorMixin'>, but found type: <class 'transformers.models.qwen2.tokenization_qwen2.Qwen2Tokenizer'>
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
