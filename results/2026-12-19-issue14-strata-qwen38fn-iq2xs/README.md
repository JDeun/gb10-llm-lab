# 2026-12-19 · strata · issue14-strata-qwen38fn-iq2xs (자동 실행)

**상태:** 실패 (`command_failed`)  
**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.

| 항목 | 값 |
|---|---|
| 저장소 | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (IQ2_XS) |
| 받은 파일 | 전체/엔진 기본 (예상 70 GB) |
| 엔진 옵션 | `--family qwen --model iq2_xs --vision off --drafting mtp --context 64k --tune skip` |
| API 별칭 | None |
| 측정 프로필 | standard |
| 공간 확보로 지운 모델 | - |

## 결과

(측정 결과 없음)


## 실패 정보

- 종류: `command_failed`
- 내용: <user-home>/.local/bin/strata launch --family qwen rc=6 strata: The engine stopped while it was loading the model (exit code 1): strata serve: mtp: writing the draft head. Run it again; if it repeats, report the log. The engine's log: <user-home>/.local/state/strata/launch/iq2_xs-64k.engine.log


엔진 로그 끝부분:

```

strata generate: every expert is in the GPU caches (24576 of 24576): the file tier's Linux defaults (io prefetch, the decode gate) are off, the decode reads nothing from it (STRATA_IO_PREFETCH=1 keeps them)
strata generate: routing-aware prefetch off (every expert is in the GPU caches; STRATA_LOOKAHEAD=1 runs it)
strata generate: R4 hit path ON - resident experts are computed on the GPU
strata generate: 18 expert-pool workers + the host thread
strata generate: session is up (engine 0.1.59)
strata generate: token graph hit path: 24576 resident experts, decided on the device
strata serve: every expert is in the GPU cache (24576 of 24576): the CPU prefill share has nothing to take, so it is not armed by default (STRATA_PREFILL_CPU_SHARE=auto forces it)
strata serve: the prompt path allocates its own buffers (too few cache slots to borrow)
strata serve: a 8192-token chunk's prompt buffers need 3929 MiB on CUDA0, 3532 MiB free: 4096-token chunks
prefill: the GGUF experts are 100% in the page cache; the stager takes the RAM profile
strata hc: CUDA0: the hyper-connection read runs as staged (the norm per token and stream, the down projection's activations staged ahead by cp.async); checked bit for bit against the plain read on this card (STRATA_HC_SPLIT=1 or 0 for the earlier ones)
strata verify: window up to 6 tokens, 57.2 MiB of device buffers (100% VRAM resident: zero-doorbell graph)
strata mtp: draft head over 106299 tokens (137.9 MiB)
strata serve: mtp: writing the draft head

```

측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다.
