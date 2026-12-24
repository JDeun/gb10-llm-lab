# 2026-12-24 · vllm · vllm-kr-kanana-2-o-1.3b (자동 실행)

**상태:** 실패 (`server_exited`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | kakaocorp/kanana-2-o-1.3b |
| 받은 파일 | 전체/엔진 기본 (예상 3 GB) |
| 엔진 옵션 | `--max-model-len 32768 --trust-remote-code --gpu-memory-utilization 0.25 --max-num-seqs 16 --enable-chunked-prefill` |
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
95362Z   File "/usr/local/lib/python3.14/dist-packages/vllm/entrypoints/launchers/frontend_selection.py", line 96, in lookup_model_facts
2026-12-23T20:18:38.971396306Z     model_config = AsyncEngineArgs.from_cli_args(args).create_model_config()
2026-12-23T20:18:38.971397122Z   File "/usr/local/lib/python3.14/dist-packages/vllm/engine/arg_utils.py", line 2115, in create_model_config
2026-12-23T20:18:38.971398082Z     return ModelConfig(
2026-12-23T20:18:38.971398834Z         model=self.model,
2026-12-23T20:18:38.971399666Z     ...<74 lines>...
2026-12-23T20:18:38.971400578Z         renderer_num_workers=self.renderer_num_workers,
2026-12-23T20:18:38.971401362Z     )
2026-12-23T20:18:38.971402178Z   File "/usr/local/lib/python3.14/dist-packages/pydantic/_internal/_dataclasses.py", line 121, in __init__
2026-12-23T20:18:38.971403026Z     s.__pydantic_validator__.validate_python(ArgsKwargs(args, kwargs), self_instance=s)
2026-12-23T20:18:38.971404018Z     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
2026-12-23T20:18:38.971419682Z pydantic_core._pydantic_core.ValidationError: 1 validation error for ModelConfig
2026-12-23T20:18:38.971420642Z   Value error, Unsupported Kanana2OProcessor.from_pretrained argument(s): ['tokenizer']. [type=value_error, input_value=ArgsKwargs((), {'model': ...rer_num_workers': None}), input_type=ArgsKwargs]
2026-12-23T20:18:38.971421538Z     For further information visit https://errors.pydantic.dev/2.14/v/value_error
```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
