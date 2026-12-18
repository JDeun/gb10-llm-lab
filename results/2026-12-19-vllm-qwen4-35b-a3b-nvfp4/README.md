# 2026-12-19 · vllm · vllm-qwen4-35b-a3b-nvfp4 (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | nvidia/Qwen4-35B-A3B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 47 GB) |
| 엔진 옵션 | `--max-model-len 65536 --trust-remote-code --gpu-memory-utilization 0.6 --max-num-seqs 16 --enable-chunked-prefill --enable-prefix-caching` |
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
n3.12/dist-packages/vllm/engine/arg_utils.py", line 1955, in create_model_config
2026-12-18T18:55:34.229300474Z     return ModelConfig(
2026-12-18T18:55:34.229301290Z            ^^^^^^^^^^^^
2026-12-18T18:55:34.229302170Z   File "/usr/local/lib/python3.12/dist-packages/pydantic/_internal/_dataclasses.py", line 121, in __init__
2026-12-18T18:55:34.229303034Z     s.__pydantic_validator__.validate_python(ArgsKwargs(args, kwargs), self_instance=s)
2026-12-18T18:55:34.229461875Z pydantic_core._pydantic_core.ValidationError: 1 validation error for ModelConfig
2026-12-18T18:55:34.229470595Z   Value error, The checkpoint you are trying to load has model type `qwen4_moe` but Transformers does not recognize this architecture. This could be because of an issue with the checkpoint, or because your version of Transformers is out of date.
2026-12-18T18:55:34.229474163Z 
2026-12-18T18:55:34.229476099Z You can update Transformers with the command `pip install --upgrade transformers`. If this does not work, and the checkpoint is very new, then there may not be a release version that supports this model yet. In this case, you can get the most up-to-date code by installing Transformers from source with the command `pip install git+https://github.com/huggingface/transformers.git` [type=value_error, input_value=ArgsKwargs((), {'model': ...nderer_num_workers': 1}), input_type=ArgsKwargs]
2026-12-18T18:55:34.229480212Z     For further information visit https://errors.pydantic.dev/2.14/v/value_error
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
