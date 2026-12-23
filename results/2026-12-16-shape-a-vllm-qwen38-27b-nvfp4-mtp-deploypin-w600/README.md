# 2026-12-16 · vllm · shape-a-vllm-qwen38-27b-nvfp4-mtp-deploypin-w600 (자동 실행)

**상태:** 완료  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | RedHatAI/Qwen3.8-27B-NVFP4 |
| 받은 파일 | 전체/엔진 기본 (예상 25 GB) |
| 엔진 옵션 | `--max-model-len 131072 --gpu-memory-utilization 0.45 --max-num-seqs 8 --enable-prefix-caching --tool-call-parser qwen3_xml --enable-auto-tool-choice --reasoning-parser qwen3 --speculative-config {"method":"mtp","num_speculative_tokens":3}` |
| API 별칭 | shape-a-vllm-qwen38-27b-nvfp4-mtp-deploypin-w600 |
| 측정 프로필 | shape-a |
| 공간 확보로 지운 모델 | - |

단계 결과: `{
 "shape-a": "ok"
}`

## 결과

| part | attempted/planned | complete | correct/graded | truncated | prompt tok (med) | TTFT s (med) | TTFT cold s (max, no cache reuse) | prefill tok/s (engine) | decode tok/s (engine) | e2e tok/s | errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| shape-a-sessions-16 | None/None | None | - | None | 6487 | None | None | None | None | None | - |
| shape-a-sessions-32 | None/None | None | - | None | 6487 | None | None | None | None | None | - |
| shape-a-sessions-64 | None/None | None | - | None | 6487 | None | None | None | None | None | - |
| shape-a-sessions-8 | None/None | None | - | None | 6487 | None | None | None | None | None | - |


측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
