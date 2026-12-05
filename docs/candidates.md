# 후보와 근거

검토일: 2026-11-12. **여기에는 사용자 GB10의 실측 결과가 없습니다.** 파일 크기는 확인 당시 배포 문서의 추정값이며 다운로드 전에 실제 선택 파일 목록을 합산해야 합니다. 같은 저장소의 모든 양자화 버전을 다운로드하지 않습니다.

| 후보 | 파일 용량 추정 | 근거와 현재 판단 |
|---|---:|---|
| 현재 Qwen3.6-35B-A3B-NVFP4 | 미확인 | 사용자가 이미 실행 중. 기준 측정부터 수행 |
| DeepSeek V4.1 Flash 2.25bpw | 274GB | Engram/drafter 포함. Strata의 GB10 실험 PR을 대조 후보로 검토 |
| DeepSeek V4 Pro IQ1_S | 337GB | 단일 GX10 CPU+mmap 개인 사례. 단문 결과이며 일반 품질 미평가 |
| Kimi K3 IQ1_S-XS | 539.7GiB ≈ 579.5GB | 모든 896 전문가 유지. 단일 GB10 실행 미확인 |
| Kimi K3 Unsloth UD-IQ1_S | 594GB | 대체 저비트 후보. 단일 GB10 실행 미확인 |
| Kimi K3 NVFP4/FP8 FTW | 1,610,936,311,808bytes | 단일 GB10 capacity 보고는 있으나 1TB SSD 범위에서 제외 |

## Kimi 저비트 후보

[qtum/6block 카드](https://huggingface.co/qtum/Kimi-K3-GGUF)의 IQ1_S-XS는 전체 전문가를 보존합니다. 제작자 실측은 대용량 RAM을 갖춘 다른 장비에서 수행됐으므로 해당 속도를 GB10 예상값으로 사용하지 않습니다. 같은 카드의 832-expert 버전은 일부 전문가를 제거하므로 전체 모델 비교에서 제외합니다.

[Unsloth UD-IQ1_S 파일 목록](https://huggingface.co/unsloth/Kimi-K3-GGUF/tree/main/UD-IQ1_S)은 다른 후보입니다. 두 파일을 동시에 보관할 계획은 아닙니다. 엔진의 Kimi 지원, ARM64/GB10 빌드, dense/KV/전문가의 메모리 배치부터 확인해야 합니다.

## 실행 재현 후보

[DeepSeek V4 Pro GX10 보고](https://github.com/epappas/gx10-cluster/blob/main/workspaces/inference/llamacpp-deepseek-v4-pro-gguf/README.md)는 CPU+mmap 경로를 사용했습니다. GPU 가속 성공으로 해석하지 않습니다. 문서 안에 오래된 미실행 표현과 뒤의 실행 기록이 함께 있으므로 제한된 개인 사례로 취급합니다.

[Strata DeepSeek 문서](https://github.com/Niko1221/Strata/blob/main/docs/DEEPSEEK41.md)와 [GB10 UMA PR #5453](https://github.com/Niko1221/Strata/pull/5453)은 대형 모델 runtime 비교 근거입니다. 미병합 코드의 결과를 기본 release 결과로 간주하지 않습니다. 전체 6 expert, 동일 정밀도·프로필을 고정합니다.

## 범위 밖 참고 결과

[Kimi FTW 카드](https://huggingface.co/oakmindai/Kimi-K3-NVFP4-FTW)와 [원시 결과](https://github.com/sixteen-miles-labs/sparklab/blob/main/benchmarks/gb10/results/GB10-KIMI-001.json)의 0.1613tok/s는 1.61TB NVFP4/FP8 artifact를 사용한 별도 실험입니다. 이를 580GB GGUF 속도로 옮겨 쓰지 않습니다. 출력 정확성 미평가와 greedy 일관성 한계를 포함한 capacity 근거입니다.

## 추가 후보와 실행 순서 (2026-11-12 추가)

저장소 초기 목록 외에 실사용·비교 축을 채우는 후보를 `configs/models.json`에 추가했습니다. 크기는 HF 파일 목록 합계이며 다운로드 전에 다시 확인합니다.

| 순서 | 후보 | 크기 | 엔진 | 비교 축 |
|---|---|---:|---|---|
| 완료 | Qwen3.6-35B-A3B NVFP4 | 23 GB | vLLM | 현재 상시 서빙 기준선 |
| 완료 | Qwen3.8-Flash-Next IQ3_S | 84 GB | Strata | 64K / 이미지 / 128K |
| 진행 중 | DeepSeek-V4.1-Flash 2.00bpw (전문가 6개) | 257 GB | Strata | 대형 모델 대조군 |
| 1 | gpt-oss-120b MXFP4 | 65 GB | vLLM | 안정적인 텍스트 대조군 (Apache 2.0) |
| 2 | Nemotron-3-Super-120B-A12B NVFP4 | 80 GB | vLLM | NVIDIA 최적화 중형 |
| 3 | Qwen3.8-27B FP8 | 31 GB | vLLM | dense 품질 기준 |
| 4 | GLM-5.3-Flash UD-Q2_K_XL | 109 GB | llama.cpp | 321B, MIT 라이선스 |
| 5 | MiniMax-M3.1-Flash UD-IQ2_XXS | 135 GB | llama.cpp | 최신 대형 |
| 6 | Qwen3.8-Flash-Next UD-Q4_K_XL / Q8_0 | 111 / 188 GB | Strata | 같은 모델의 정밀도 비교 |
| 7 | Qwen3.8-2.4T-A95B UD-IQ1_S | 508 GB | llama.cpp | 2T급 최대 후보 (Kimi보다 작음) |
| 8 | Kimi K3 IQ1_S-XS | 580 GB | llama.cpp (v0.9.0, PR #26185로 정식 지원) | 최대 파라미터 후보 |

운영 원칙:
- 디스크 785 GiB 안에서 한 번에 대형 후보 하나만 둡니다. 측정을 마친 후보의 파일은 결과 커밋 후 삭제하고, 상시 서빙용 두 모델(Qwen3.6, Qwen3.8 IQ3_S)은 유지합니다. 7·8번 전에는 Qwen3.8 IQ3_S도 임시로 지울 수 있습니다.
- 다운로드는 Wi-Fi로 받으며 실측 약 10~35 MB/s입니다. 500 GB급 후보는 다운로드만 4~14시간이 걸릴 수 있습니다.
- 다운로드 중 측정한 run은 결과 README에 그 사실을 적습니다.

## 2차 추가 후보 (2026-11-12): 범용·한국 모델·극한 규모

무인 실행기 큐(`~/llm/queue.json`, 23개)에 추가한 후보입니다. 크기는 HF 파일 목록 합계입니다.

| 구분 | 후보 | 크기 | 엔진 |
|---|---|---:|---|
| 범용 | Gemma 4 26B-A4B (이미지) | 52 GB | vLLM |
| 범용 | Ornith-1.0-35B | 70 GB | vLLM |
| 범용 | Qwen3.6-27B FP8 (dense, 이미지) | 31 GB | vLLM |
| 범용 | Ling-3.0-flash 127.5B Q4_K_M (MIT) | 75 GB | llama.cpp |
| 범용 | Mistral-Medium-3.5 128B dense NVFP4 | 95 GB | vLLM |
| 한국 | LG EXAONE-4.5-33B AWQ (이미지) | 23 GB | vLLM |
| 한국 | NAVER HyperCLOVAX-SEED-Think-32B (이미지) | 67 GB | vLLM |
| 한국 | Trillion Labs Gravity-30B-A5B | 59 GB | vLLM |
| 한국 | Upstage Solar-Open-100B Q4_K_M | 62 GB | llama.cpp |
| 한국 | Upstage Solar-Open2-250B Q2_K | 95 GB | llama.cpp |
| 한국·극한 | **SKT A.X-K2 692B IQ4_XS (공식 GGUF)** | 370 GB | llama.cpp (mmap) |
| 극한·Strata | **DeepSeek-V4.1-Flash 2.25bpw** (최고 품질 세트, 전문가 6개) | 274 GB | Strata |
| 극한·Strata | Qwen3.8-Flash-Next Q8_0 (메모리 초과분 SSD) | 188 GB | Strata |
| 극한 | Nemotron-3-Ultra 550B-A55B UD-IQ2_XXS | 194 GB | llama.cpp (mmap) |
| 극한 | Qwen3.8-2.4T-A95B UD-IQ1_S | 508 GB | llama.cpp (mmap) |
| 극한 | Kimi K3 2.8T IQ1_S-XS | 580 GB | llama.cpp (mmap) |

### 극한 규모를 두 경로로 나눈 이유

- **Strata**는 Qwen3.8-Flash-Next·Qwen3.6·DeepSeek-V4.1-Flash 계열만 지원합니다. Kimi K3 지원 요청(이슈 #1954)은 "계획 없음"으로 닫혔고, GLM-5.3-Flash는 커뮤니티 포크에서만 동작합니다. 그래서 Strata 극한은 **지원 모델의 최대 정밀도·최대 크기 세트**(DeepSeek 2.25bpw, Qwen3.8 Q8_0)로 측정합니다.
- Strata가 지원하지 않는 초대형 모델은 **llama.cpp v0.9.0(Kimi-K3 정식 지원, PR #26185)**에서 전문가 가중치를 SSD mmap으로 두고(`--cpu-moe`) 실행 가능 여부·속도를 측정합니다.

### 제외한 후보와 이유

| 후보 | 이유 |
|---|---|
| LG K-EXAONE-2.0-750B-A37B (Apache 2.0) | NVFP4 526 GB는 vLLM 메모리 한도 초과, 커뮤니티 GGUF는 제작자가 "NOT_WORKING"으로 표시 |
| NC AI VAETKI 112B | 양자화 파일 없음 (BF16 약 224 GB) |
| Kakao kanana-2 | 공개 모델이 3B 이하 |
| DeepSeek-V4-Pro | GGUF가 UD-Q4/Q8뿐이라 1 TB 범위 초과 |

## 엔진 비교 세트 (2026-11-12 추가)

같은 GGUF 파일을 한 번만 받아 여러 엔진이 이어서 사용합니다(앞 항목이 `keep_for`로 파일을 남김). 엔진만 바뀌는 비교입니다.

| 세트 | 공유 파일 | 엔진 |
|---|---|---|
| A | Qwen3.6-35B-A3B UD-Q4_K_XL (22 GB) | llama.cpp · ik_llama.cpp · InferSSD · colibri (+ vLLM NVFP4 기준) |
| B | GLM-5.3-Flash UD-Q2_K_XL (109 GB) | llama.cpp · ik_llama.cpp · colibri |
| C | Muse-Spark-Open 816B UD-Q4_K_XL (505 GB) | InferSSD · colibri · llama.cpp |
| Kimi | Kimi K3 IQ1_S-XS (580 GB) | llama.cpp · ik_llama.cpp · colibri |
| 2.4T | Qwen3.8-2.4T UD-IQ1_S (508 GB) | llama.cpp · ik_llama.cpp |

colibri 전용 극한 후보: Mistral-Large-4 1T (233 GB), GLM-5.3 744B (217 GB), Inkling 975B UD-IQ1_M (285 GB), MiMo-V2.6 Pro 1.02T 2.0bpw (256 GB), MiMo-V2.6 Flash 309B Q2_K (126 GB).

엔진은 InferSSD 0.1.4, ik_llama.cpp(ARM에서 `-DGGML_NATIVE=OFF -DGGML_ARCH_FLAGS=-mcpu=native`, 이슈 #2651), colibri(`coli import` → `build` → `serve`)를 GB10에 설치했습니다.

## 현재 실행 큐 전체 (`configs/queue.json`, 2026-11-12)

무인 실행기가 이 순서로 처리합니다. 이 표는 `configs/queue.json`에서 생성했으며, 큐가 바뀌면 함께 갱신합니다. 측정 단계와 프로필 정의는 [automation.md](automation.md)에 있습니다.

| # | 항목 ID | 엔진 | 프로필 | 받는 파일 | 크기 | 이미지 검사 | 입력 길이 단계 |
|---|---|---|---|---|---:|---|---|
| 1 | `strata-deepseek-v41-flash-200bpw` | strata | standard | ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (IST-DAS 2.00bpw) · 엔진 기본 | 257 GB | O | 512 / 2k / 8k / 32k / 60k |
| 2 | `vllm-gpt-oss-120b` | vllm | full | openai/gpt-oss-120b · 엔진 기본 | 65 GB | - | 512 / 2k / 8k / 32k / 60k |
| 3 | `vllm-nemotron3-super-120b-nvfp4` | vllm | full | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-NVFP4 · 엔진 기본 | 80 GB | - | 512 / 2k / 8k / 32k / 60k |
| 4 | `vllm-qwen38-27b-fp8` | vllm | full | Qwen/Qwen3.8-27B-FP8 · 엔진 기본 | 31 GB | O | 512 / 2k / 8k / 32k / 60k |
| 5 | `vllm-nemotron3-super-120b-nvfp4-reasoning-parser` | vllm | full | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-NVFP4 · 엔진 기본 | 80 GB | - | 512 / 2k / 8k / 32k / 60k |
| 6 | `vllm-gemma4-26b-a4b` | vllm | full | google/gemma-4-26B-A4B-it · 엔진 기본 | 52 GB | O | 512 / 2k / 8k / 32k / 60k |
| 7 | `vllm-ornith-1.0-35b` | vllm | full | ornith-ai/Ornith-1.0-35B · 엔진 기본 | 70 GB | - | 512 / 2k / 8k / 32k / 60k |
| 8 | `vllm-qwen36-27b-fp8` | vllm | full | Qwen/Qwen3.6-27B-FP8 · 엔진 기본 | 31 GB | O | 512 / 2k / 8k / 32k / 60k |
| 9 | `llamacpp-qwen36-35b-udq4kxl` | llamacpp | standard | unsloth/Qwen3.6-35B-A3B-GGUF · Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf | 22 GB | - | 512 / 2k / 8k / 32k |
| 10 | `ikllama-qwen36-35b-udq4kxl` | ikllama | standard | unsloth/Qwen3.6-35B-A3B-GGUF · Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf | 22 GB | - | 512 / 2k / 8k / 32k |
| 11 | `inferssd-qwen36-35b-udq4kxl` | inferssd | standard | unsloth/Qwen3.6-35B-A3B-GGUF · Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf | 22 GB | - | 512 / 2k / 8k / 32k |
| 12 | `vllm-ornith-1.0-35b-reasoning-parser` | vllm | full | ornith-ai/Ornith-1.0-35B · 엔진 기본 | 70 GB | - | 512 / 2k / 8k / 32k / 60k |
| 13 | `llamacpp-qwen36-35b-udq4kxl-ctx64k` | llamacpp | standard | unsloth/Qwen3.6-35B-A3B-GGUF · Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf | 22 GB | - | 512 / 2k / 8k / 32k |
| 14 | `inferssd-qwen36-35b-udq4kxl-ctx64k` | inferssd | standard | unsloth/Qwen3.6-35B-A3B-GGUF · Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf | 22 GB | - | 512 / 2k / 8k / 32k |
| 15 | `colibri-qwen36-35b-udq4kxl` | colibri | standard | unsloth/Qwen3.6-35B-A3B-GGUF · Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf | 22 GB | - | 512 / 2k / 8k / 32k |
| 16 | `vllm-kr-exaone-4.5-33b-awq` | vllm | full | LGAI-EXAONE/EXAONE-4.5-33B-AWQ · 엔진 기본 | 23 GB | O | 512 / 2k / 8k / 32k / 60k |
| 17 | `vllm-kr-hyperclovax-seed-think-32b` | vllm | full | naver-hyperclovax/HyperCLOVAX-SEED-Think-32B · 엔진 기본 | 67 GB | O | 512 / 2k / 8k / 32k / 60k |
| 18 | `vllm-kr-gravity-30b-a5b` | vllm | full | trillionlabs/Gravity-30B-A5B-Preview · 엔진 기본 | 59 GB | - | 512 / 2k / 8k / 32k / 60k |
| 19 | `llamacpp-kr-solar-open-100b-q4km` | llamacpp | slow | mradermacher/Solar-Open-100B-GGUF · Solar-Open-100B.Q4_K_M.gguf | 62 GB | - | 512 / 2k / 8k |
| 20 | `vllm-kr-exaone-4.5-33b-awq-vision4k` | vllm | capacity | LGAI-EXAONE/EXAONE-4.5-33B-AWQ · 엔진 기본 | 23 GB | O | 512 |
| 21 | `vllm-kr-hyperclovax-seed-think-32b-transformers-impl` | vllm | full | naver-hyperclovax/HyperCLOVAX-SEED-Think-32B · 엔진 기본 | 67 GB | O | 512 / 2k / 8k / 32k / 60k |
| 22 | `vllm-kr-gravity-30b-a5b-transformers-impl` | vllm | full | trillionlabs/Gravity-30B-A5B-Preview · 엔진 기본 | 59 GB | - | 512 / 2k / 8k / 32k / 60k |
| 23 | `vllm-kr-hyperclovax-seed-think-32b-transformers-64k` | vllm | full | naver-hyperclovax/HyperCLOVAX-SEED-Think-32B · 엔진 기본 | 67 GB | O | 512 / 2k / 8k / 32k |
| 24 | `llamacpp-ling-3.0-flash-q4km` | llamacpp | slow | AtomicChat/Ling-3.0-flash-GGUF · Q4_K_M_STOCK/* | 75 GB | - | 512 / 2k / 8k |
| 25 | `llamacpp-glm53-flash-udq2kxl` | llamacpp | slow | unsloth/GLM-5.3-Flash-GGUF · UD-Q2_K_XL/* | 109 GB | - | 512 / 2k / 8k |
| 26 | `ikllama-glm53-flash-udq2kxl` | ikllama | slow | unsloth/GLM-5.3-Flash-GGUF · UD-Q2_K_XL/* | 109 GB | - | 512 / 2k / 8k |
| 27 | `colibri-glm53-flash-udq2kxl` | colibri | slow | unsloth/GLM-5.3-Flash-GGUF · UD-Q2_K_XL/* | 109 GB | - | 512 / 2k / 8k |
| 28 | `sweep-vllm-qwen36-mtp-conc16` | vllm | standard | nvidia/Qwen3.6-35B-A3B-NVFP4 · 엔진 기본 | 23 GB | - |  |
| 29 | `sweep-vllm-qwen36-nomtp-conc16` | vllm | standard | nvidia/Qwen3.6-35B-A3B-NVFP4 · 엔진 기본 | 23 GB | - |  |
| 30 | `sweep-vllm-qwen36-kvauto` | vllm | standard | nvidia/Qwen3.6-35B-A3B-NVFP4 · 엔진 기본 | 23 GB | - |  |
| 31 | `sweep-vllm-qwen36-nothink` | vllm | standard | nvidia/Qwen3.6-35B-A3B-NVFP4 · 엔진 기본 | 23 GB | - |  |
| 32 | `sweep-strata-qwen38fn-iq3s-quality` | strata | standard | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (IQ3_S) · 엔진 기본 | 84 GB | - |  |
| 33 | `sweep-strata-qwen38fn-iq3s-parallel4` | strata | standard | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (IQ3_S) · 엔진 기본 | 84 GB | - |  |
| 34 | `sweep-strata-qwen38fn-iq3s-kvq4` | strata | standard | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (IQ3_S) · 엔진 기본 | 84 GB | - |  |
| 35 | `sweep-strata-qwen38fn-iq3s-dflash2` | strata | standard | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (IQ3_S) · 엔진 기본 | 84 GB | - |  |
| 36 | `quality-vllm-gpt-oss-120b` | vllm | quality | openai/gpt-oss-120b · 엔진 기본 | 65 GB | - |  |
| 37 | `quality-vllm-gemma4-26b-a4b` | vllm | quality | google/gemma-4-26B-A4B-it · 엔진 기본 | 52 GB | - |  |
| 38 | `quality-vllm-ornith-1.0-35b-reasoning-parser` | vllm | quality | ornith-ai/Ornith-1.0-35B · 엔진 기본 | 70 GB | - |  |
| 39 | `quality-vllm-nemotron3-super-120b-nvfp4-reasoning-parser` | vllm | quality | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-NVFP4 · 엔진 기본 | 80 GB | - |  |
| 40 | `quality-vllm-qwen38-27b-fp8` | vllm | quality | Qwen/Qwen3.8-27B-FP8 · 엔진 기본 | 31 GB | - |  |
| 41 | `quality-vllm-qwen36-27b-fp8` | vllm | quality | Qwen/Qwen3.6-27B-FP8 · 엔진 기본 | 31 GB | - |  |
| 42 | `quality-vllm-kr-exaone-4.5-33b-awq` | vllm | quality | LGAI-EXAONE/EXAONE-4.5-33B-AWQ · 엔진 기본 | 23 GB | - |  |
| 43 | `quality-vllm-kr-hyperclovax-seed-think-32b-transformers-64k` | vllm | quality | naver-hyperclovax/HyperCLOVAX-SEED-Think-32B · 엔진 기본 | 67 GB | - |  |
| 44 | `quality-vllm-mistral-medium-3.5-128b-nvfp4` | vllm | quality | nvidia/Mistral-Medium-3.5-128B-NVFP4 · 엔진 기본 | 95 GB | - |  |
| 45 | `quality-ikllama-glm53-flash-udq2kxl` | ikllama | quality | unsloth/GLM-5.3-Flash-GGUF · UD-Q2_K_XL/* | 109 GB | - |  |
| 46 | `quality-llamacpp-kr-solar-open-100b-q4km-nothink` | llamacpp | standard | mradermacher/Solar-Open-100B-GGUF · Solar-Open-100B.Q4_K_M.gguf | 62 GB | - | 512 / 2k / 8k |
| 47 | `strata-qwen36-35b-udq4kxl` | strata | standard | unsloth/Qwen3.6-35B-A3B-GGUF (UD-Q4_K_XL via Strata) · 엔진 기본 | 22 GB | - | 512 / 2k / 8k / 32k |
| 48 | `llamacpp-qwen38fn-iq4xs` | llamacpp | standard | bartowski/Qwen3.8-Flash-Next-GGUF · Qwen3.8-Flash-Next-IQ4_XS/* | 98 GB | - | 512 / 2k / 8k / 32k |
| 49 | `ikllama-qwen38fn-iq4xs` | ikllama | standard | bartowski/Qwen3.8-Flash-Next-GGUF · Qwen3.8-Flash-Next-IQ4_XS/* | 98 GB | - | 512 / 2k / 8k / 32k |
| 50 | `colibri-qwen38fn-iq4xs` | colibri | standard | bartowski/Qwen3.8-Flash-Next-GGUF · Qwen3.8-Flash-Next-IQ4_XS/* | 98 GB | - | 512 / 2k / 8k / 32k |
| 51 | `vllm-qwen38fn-nvfp4-official` | vllm | capacity | nvidia/Qwen3.8-Flash-Next-NVFP4 · 엔진 기본 | 133 GB | - | 512 |
| 52 | `vllm-qwen38fn-razor-65b-nvfp4` | vllm | standard | cleyesode/Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4 · 엔진 기본 | 99 GB | - | 512 / 2k / 8k / 32k |
| 53 | `llamacpp-gpt-oss-120b-mxfp4` | llamacpp | standard | ggml-org/gpt-oss-120b-GGUF · gpt-oss-120b-MXFP4.gguf | 63 GB | - | 512 / 2k / 8k / 32k / 60k |
| 54 | `ikllama-gpt-oss-120b-mxfp4` | ikllama | standard | ggml-org/gpt-oss-120b-GGUF · gpt-oss-120b-MXFP4.gguf | 63 GB | - | 512 / 2k / 8k / 32k / 60k |
| 55 | `inferssd-gpt-oss-120b-mxfp4` | inferssd | standard | ggml-org/gpt-oss-120b-GGUF · gpt-oss-120b-MXFP4.gguf | 63 GB | - | 512 / 2k / 8k / 32k / 60k |
| 56 | `llamacpp-gemma4-26b-udq4kxl` | llamacpp | standard | unsloth/gemma-4-26B-A4B-it-GGUF · gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf | 16 GB | - | 512 / 2k / 8k / 32k / 60k |
| 57 | `ikllama-gemma4-26b-udq4kxl` | ikllama | standard | unsloth/gemma-4-26B-A4B-it-GGUF · gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf | 16 GB | - | 512 / 2k / 8k / 32k / 60k |
| 58 | `inferssd-gemma4-26b-udq4kxl` | inferssd | standard | unsloth/gemma-4-26B-A4B-it-GGUF · gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf | 16 GB | - | 512 / 2k / 8k / 32k / 60k |
| 59 | `llamacpp-deepseek-v41-flash-q8` | llamacpp | slow | mrfakename/DeepSeek-V4.1-Flash-1017-GGUF · Q8_0/* | 505 GB | - | 512 / 2k / 8k / 32k |
| 60 | `ikllama-deepseek-v41-flash-q8` | ikllama | slow | mrfakename/DeepSeek-V4.1-Flash-1017-GGUF · Q8_0/* | 505 GB | - | 512 / 2k / 8k / 32k |
| 61 | `colibri-deepseek-v41-flash-q8` | colibri | slow | mrfakename/DeepSeek-V4.1-Flash-1017-GGUF · Q8_0/* | 505 GB | - | 512 / 2k / 8k / 32k |
| 62 | `llamacpp-minimax-m31-flash-udiq2xxs` | llamacpp | slow | unsloth/MiniMax-M3.1-Flash-GGUF · UD-IQ2_XXS/* | 135 GB | - | 512 / 2k / 8k |
| 63 | `llamacpp-kr-solar-open2-250b-q2k` | llamacpp | slow | prometheusAIR/Solar-Open2-250B-GGUF · Q2_K/* | 95 GB | - | 512 / 2k / 8k |
| 64 | `vllm-mistral-medium-3.5-128b-nvfp4` | vllm | slow | nvidia/Mistral-Medium-3.5-128B-NVFP4 · 엔진 기본 | 95 GB | - | 512 / 2k / 8k |
| 65 | `strata-qwen38fn-udq4kxl` | strata | standard | unsloth/Qwen3.8-Flash-Next-GGUF (UD-Q4_K_XL) · 엔진 기본 | 111 GB | - | 512 / 2k / 8k / 32k |
| 66 | `strata-qwen38fn-q8` | strata | standard | unsloth/Qwen3.8-Flash-Next-GGUF (Q8_0) · 엔진 기본 | 188 GB | - | 512 / 2k / 8k / 32k |
| 67 | `strata-deepseek-v41-flash-225bpw` | strata | standard | ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (IST-DAS 2.25bpw) · 엔진 기본 | 274 GB | O | 512 / 2k / 8k / 32k / 60k |
| 68 | `llamacpp-nemotron3-ultra-550b-udiq2xxs` | llamacpp | capacity | unsloth/NVIDIA-Nemotron-3-Ultra-550B-A55B-GGUF · UD-IQ2_XXS/* | 194 GB | - | 512 |
| 69 | `llamacpp-kr-ax-k2-iq4xs` | llamacpp | capacity | skt/A.X-K2-GGUF · A.X-K2-IQ4_XS.gguf | 370 GB | - | 512 |
| 70 | `inferssd-qwen38fn-iq4xs` | inferssd | standard | bartowski/Qwen3.8-Flash-Next-GGUF · 엔진 기본 | 100 GB | - | 512 / 2k / 8k / 32k |
| 71 | `inferssd-deepseek-v41-flash-q8` | inferssd | slow | mrfakename/DeepSeek-V4.1-Flash-1017-GGUF · 엔진 기본 | 505 GB | - | 512 / 2k / 8k |
| 72 | `inferssd-muse-spark-open-816b` | inferssd | slow | unsloth/Muse-Spark-Open-816B-A42B-GGUF · UD-Q4_K_XL/* | 505 GB | - | 512 / 2k / 8k |
| 73 | `colibri-muse-spark-open-816b-udq4kxl` | colibri | slow | unsloth/Muse-Spark-Open-816B-A42B-GGUF · UD-Q4_K_XL/* | 505 GB | - | 512 / 2k / 8k |
| 74 | `llamacpp-muse-spark-open-816b-udq4kxl` | llamacpp | slow | unsloth/Muse-Spark-Open-816B-A42B-GGUF · UD-Q4_K_XL/* | 505 GB | - | 512 / 2k / 8k |
| 75 | `ikllama-muse-spark-open-816b-udq4kxl` | ikllama | slow | unsloth/Muse-Spark-Open-816B-A42B-GGUF · UD-Q4_K_XL/* | 505 GB | - | 512 / 2k / 8k |
| 76 | `llamacpp-qwen38-24t-udiq1s` | llamacpp | capacity | unsloth/Qwen3.8-2.4T-A95B-GGUF · UD-IQ1_S/* | 508 GB | - | 512 |
| 77 | `ikllama-qwen38-24t-udiq1s` | ikllama | capacity | unsloth/Qwen3.8-2.4T-A95B-GGUF · UD-IQ1_S/* | 508 GB | - | 512 |
| 78 | `llamacpp-mistral-large-4-1t-udiq1s` | llamacpp | capacity | unsloth/Mistral-Large-4-1T-A52B-GGUF · UD-IQ1_S/* | 233 GB | - | 512 |
| 79 | `ikllama-mistral-large-4-1t-udiq1s` | ikllama | capacity | unsloth/Mistral-Large-4-1T-A52B-GGUF · UD-IQ1_S/* | 233 GB | - | 512 |
| 80 | `colibri-mistral-large-4-1t-udiq1s` | colibri | capacity | unsloth/Mistral-Large-4-1T-A52B-GGUF · UD-IQ1_S/* | 233 GB | - | 512 |
| 81 | `llamacpp-glm-5.3-744b-udiq1s` | llamacpp | capacity | unsloth/GLM-5.3-GGUF · UD-IQ1_S/* | 217 GB | - | 512 |
| 82 | `ikllama-glm-5.3-744b-udiq1s` | ikllama | capacity | unsloth/GLM-5.3-GGUF · UD-IQ1_S/* | 217 GB | - | 512 |
| 83 | `colibri-glm-5.3-744b-udiq1s` | colibri | capacity | unsloth/GLM-5.3-GGUF · UD-IQ1_S/* | 217 GB | - | 512 |
| 84 | `colibri-mimo-v2.6-flash-q2k` | colibri | slow | ggml-org/MiMo-V2.6-Flash-RL-GGUF · MiMo-V2.6-Flash-RL-Q2_K.gguf | 126 GB | - | 512 / 2k / 8k |
| 85 | `colibri-inkling-975b-udiq1m` | colibri | capacity | unsloth/inkling-GGUF · UD-IQ1_M/* | 285 GB | - | 512 |
| 86 | `colibri-mimo-v2.6-pro-1t-bpw2` | colibri | capacity | AesSedai/MiMo-V2.6-Pro-MOPD-GGUF · BPW2.0/* | 256 GB | - | 512 |
| 87 | `llamacpp-kimi-k3-iq1s-xs` | llamacpp | capacity | qtum/Kimi-K3-GGUF · Kimi-K3-IQ1_S-XS-* | 579 GB | - | 512 |
| 88 | `ikllama-kimi-k3-iq1s-xs` | ikllama | capacity | qtum/Kimi-K3-GGUF · Kimi-K3-IQ1_S-XS-* | 579 GB | - | 512 |
| 89 | `colibri-kimi-k3-iq1s-xs` | colibri | capacity | qtum/Kimi-K3-GGUF · Kimi-K3-IQ1_S-XS-* | 579 GB | - | 512 |

## 모델 × 엔진 매트릭스 (2026-11-16)

같은 모델을 GB10에서 지원 가능성이 있는 모든 엔진으로 측정합니다. ✅ 완료 · ❌ 실패(기록) · ⏳ 대기 · · 해당 없음/미지원. 같은 칸에 여러 기호가 있으면 양자화·설정이 다른 실행입니다. 엔진 간 비교는 같은 GGUF를 이어서 쓰는 항목(`keep_for`)끼리만 직접 비교합니다.

| 모델 | vllm | strata | llamacpp | ikllama | inferssd | colibri |
|---|---|---|---|---|---|---|
| qwen3.6-35b | ✅ (수동·조건 비교 ⏳) | ⏳ | ✅✅ | ✅ | ✅❌ | ✅ |
| qwen3.8-flash-next | ⏳⏳ | ✅ IQ3_S (수동), ❌❌ UD-Q4·Q8 미제공 | ⏳ | ⏳ | ❌ | ⏳ |
| deepseek-v4.1-flash | · | ✅✅ | ⏳ | ⏳ | ✅ | ⏳ |
| gpt-oss-120b | ✅ | · | ⏳ | ⏳ | ⏳ | · |
| gemma-4-26b | ✅ | · | ⏳ | ⏳ | ⏳ | · |
| glm-5.3-flash | · | · | ✅ | ✅ | · | ❌ |
| glm-5.3-744b | · | · | ⏳ | ⏳ | · | ⏳ |
| mistral-large-4-1t | · | · | ⏳ | ⏳ | · | ⏳ |
| muse-spark-open-816b | · | · | ⏳ | ⏳ | ⏳ | ⏳ |
| kimi-k3-2.8t | · | · | ⏳ | ⏳ | · | ⏳ |
| qwen3.8-2.4t | · | · | ⏳ | ⏳ | · | ⏳ |
| nemotron-3-super | ✅✅ | · | · | · | · | · |

- 2026-11-18: Qwen3.8-2.4T-A95B는 `qwen3_5_moe_text`(Qwen3.5/3.6 MoE 계열) 구조라 colibri(qwen36 엔진, GGUF `qwen35moe`)로도 측정하도록 추가. 라이선스 `qwen3.8-max`.

- 2026-11-20: **Ternary-Bonsai-2-27B** (prism-ml, Apache 2.0) 추가. Qwen3.8-27B를 3진 가중치(1.58비트, g128, Hadamard 회전)로 압축한 모델로, 일반 llama.cpp용 `Q2_0`(7.63 GB)을 출력 한도 16K로 측정하고 `reasoning_effort: medium` 변형도 함께 잽니다. 비교 기준은 Qwen3.8-27B FP8(vLLM, 27 GB, 약 8 tok/s). 더 작은 `PTQ1_0`(5.95 GB)·`PQ2_0`(7.21 GB)은 Prism ML의 llama.cpp 포크가 필요합니다.
- 2026-11-23: **Inkling 2 Small** (Thinking Machines, Apache 2.0) 추가. MoE 594B(활성 17B, 전문가 384개 중 8개)입니다. 원본 NVFP4는 393.5 GB라 GB10 한 대로는 vLLM 실행이 불가능합니다. 가장 작은 GGUF `IQ1_S`(bartowski, 127.5 GB)도 runner 메모리 한도(108 GB)보다 커서, 전문가 가중치를 CPU/SSD에서 읽는 한계 측정(capacity)으로 llama.cpp와 colibri에서 잽니다. 서비스 후보가 아니라 '돌아가는가' 확인용입니다.
- 2026-11-24: **Qwen3.8-27B NariQ**(Nari Labs, Apache 2.0) 추가. Qwen3.8-27B를 트렐리스 부호화 방식으로 3.0·2.5·2.0비트(10.1·8.4·6.8 GB)로 압축한 파일입니다. 코딩 에이전트 기록으로 보정했고, 제조사는 3.0·2.5비트가 원본 BF16(53.8 GB)과 같은 수준이라고 밝혔습니다. 전용 `nari-llama.cpp` 포크가 있어야 읽히고(일반 llama.cpp 불가), arm64 공개 빌드가 없어 GB10에서는 직접 빌드해야 합니다(제조사도 DGX Spark 미검증). 세 항목 모두 `hold` 상태이고, 빌드가 되어야 실행됩니다. 비전(mmproj)은 runner가 `--mmproj`를 넘기지 않아 이번 범위에서 제외했습니다.
- 2026-11-25: **Qwen3.8-27B NVFP4-QAD**(NVIDIA) 추가. 같은 Qwen3.8-27B를 양자화 인식 증류로 NVFP4화한 것으로, 제조사는 6개 벤치마크에서 원본 BF16과 거의 같다고 밝혔습니다(GPQA 87.9 대 88.2). 용량은 19.9 GB로 납품에 쓰는 RedHatAI NVFP4(24.7 GB)보다 작습니다. 납품 설정과 생각 끔 설정 두 가지로 재서 직접 비교합니다. 두 가지 주의점이 있습니다. ① 라이선스가 기반 모델의 Apache 2.0이 아니라 NVIDIA Open Model Agreement입니다(상업적 사용은 허용). ② 제조사는 vLLM nightly로 시험했는데 우리는 v0.32.0이라 실패할 수 있습니다.

- 2026-12-03: **Amazon Ergo**(Amazon Ergo Open-Weights License) 추가, **capacity 등급**으로.
  MoE 1,105.6B(활성 55B, 전문가 256개 중 8개), 문맥 1M, 64층, hidden 8,192 입니다. 공식
  mxfp4 는 622 GB, 가장 작은 공개 양자화가 `Firworks/Ergo-IQ2_S` 361.2 GB 입니다.
  **어떤 양자화로도 메모리에 못 들어갑니다** — 1.0 bpw 로 눌러도 약 138 GB 라 러너 한도
  108 GB 를 넘습니다. 그래서 서비스 후보가 아니라 전문가 가중치를 NVMe 에서 읽는 한계
  측정입니다. 다만 361 GB 는 이미 큐에 있는 `llamacpp-kr-ax-k2-iq4xs`(370 GB)·
  `llamacpp-deepseek-v41-flash-q8`(505 GB) 보다 **작으므로** 그 등급 안에서는 정상 후보입니다.
  선행 조건 두 가지: ① `ergo` 아키텍처는 llama.cpp **build 521(ee4671584)** 부터 지원하므로
  빌드 교체가 끝나야 합니다(현행 build 347 에는 없음). ② 361 GB 다운로드는 주간 500 GB
  예산의 72% 를 씁니다. 디스크는 12-03 기준 여유 425 GB 라 들어가지만 64 GB 밖에 안 남습니다.
  속도는 **측정 전 추정 1 t/s 내외**입니다(토큰당 전문가 약 34B×2.6bpw ≈ 11 GB 를 읽어야 하고
  캐시에 다 못 올라감). 같은 등급의 505 GB 항목들이 아직 하나도 측정되지 않아 실측 기준점이
  없으므로, 이 추정은 근거가 약합니다. `Ergo-dspark`(3.2B)는 추측 디코딩용 드래프트 모델로
  보이며 단독 후보가 아닙니다.

> **라이선스:** 모델별 라이선스와 출처 URL은 [licenses.md](licenses.md)에 정리했습니다. EXAONE 4.5는 상업적 사용이 금지돼 납품 후보가 아닙니다.
- 2026-11-26: **Raon-1 mini**(KRAFTON, Apache 2.0) 추가. 크래프톤이 처음부터 학습한 한국어 중심 MoE입니다(총 28.8B, 활성 4.3B, 컨텍스트 262K). 제조사 표에서 자체 한국어 대화 평가 92.7로, Qwen3.6-35B(74.5)와 Inkling 2 Mini(81.9)를 크게 앞섭니다. 다만 MMLU-Pro는 82.7로 Qwen3.6(85.9)보다 낮습니다. GGUF Q4_K_M(19.7 GB)로 llama.cpp에서 재고, 생각 끔·중간 변형도 함께 넣었습니다. llama.cpp 지원이 11-25에 들어가서(PR #32176) 우리 빌드(11-21)보다 최신이라 모두 `hold` 상태입니다. 원본 NVFP4(17.6 GB)는 크래프톤 vLLM 포크가 필요해 따로 대기합니다.
- 2026-11-30: **MemT-1.0-Nano**(MemTensor, Apache 2.0) 추가. **Qwen3.6-35B-A3B에 기억(memory) 블록을 더한** 모델로, 기반이 우리 현 추천 조합과 같아 기억 구조의 효과만 분리해 볼 수 있습니다. 크기가 고정된 기억 상태로 128K 기록 기준 KV 캐시의 약 1/66만 쓴다고 주장합니다(70.3 GB). Transformers 전용이라 vLLM `--model-impl transformers`로 돌리며 속도는 느릴 것으로 봅니다. 목적은 품질 비교입니다. 같은 계열 **MemT-1.0-Pro는 1,129 GB로 GB10의 메모리와 디스크를 모두 넘어 제외**했고, Flash(288B)도 범위 밖입니다.
- 2026-11-30: **Magnitude 엔진**(magnitudedev, Apache 2.0, CLI 0.3.8) 추가. 모델을 GPU → RAM → SSD 세 단계로 나눠 올리고 다음에 쓸 전문가를 미리 끌어올리는 엔진으로, 제조사 벤치마크에 **DGX Spark(=GB10)**가 직접 포함돼 있습니다. **GGUF를 그대로 쓰고 OpenAI 호환 API**(`:10100/inference/v1`)를 제공해, 이미 받아둔 파일에 엔진만 붙이면 됩니다(추가 다운로드 없음). 지원 패밀리는 Qwen 3.5–3.8, Gemma 4, Nemotron 3, DeepSeek V4.1, GLM-5.3 Flash, Muse Glimmer, LFM이며 **gpt-oss·Inkling·Bonsai·Kimi·Solar·HyperCLOVAX·Raon은 미지원**입니다. 첫 항목 4개(Gemma 4, Qwen3.6-35B, Qwen3.8-FN IQ4_XS, Nemotron-3-Ultra 550B)를 넣었고, 특히 193.8 GB짜리 Nemotron은 colibri와 **SSD 스트리밍 정면 비교**가 됩니다.
- 2026-11-30: **Gemma 4 31B (dense)** 추가. 이미 측정한 **26B-A4B(MoE)의 dense 형제**로, MoE가 토큰당 4B만 쓰는 것과 달리 31B 전체가 동작합니다. 구글이 직접 **QAT(양자화 인식 학습) 양자화**를 배포해 4비트 품질이 BF16에 가깝습니다. GGUF q4_0(18.9 GB)로 llama.cpp·ik_llama.cpp·Magnitude에서, compressed-tensors W4A16(23.3 GB)으로 vLLM에서 잽니다. Apache 2.0이고 **모든 항목 생각 끔**입니다(26B-A4B에서 같은 설정이 0.689 → 0.905). 같은 계열의 12B와 E2B·E4B는 더 작아 당장 범위 밖으로 두었습니다.
- 2026-11-30: **DiffusionGemma 26B-A4B**(Google DeepMind, Apache 2.0) 추가. **크기가 아니라 생성 방식이 다른 후보**입니다. Gemma 4 26B-A4B와 같은 MoE 뼈대를 쓰지만 한 토큰씩 내놓는 대신 **256토큰 블록을 병렬로 복원**해, 한 번의 연산으로 15~20 토큰을 만듭니다. 구글은 H100 기준 사용자당 1100 tok/s 이상을 주장하는데, 이는 **우리 모든 조합이 가장 약한 단일 요청 속도 축**입니다(현재 16~95 tok/s). 대신 품질은 구글 자체 표에서도 Gemma 4 26B-A4B보다 전 항목 낮습니다(MMLU-Pro 77.6 대 82.6, AIME 69.1 대 88.3). **속도를 얼마나 얻고 품질을 얼마나 잃는가**를 재는 것이 목적입니다. NVFP4(18.9 GB)가 우리 vLLM v0.32.0에서 바로 돌아갑니다.
- 2026-12-01: **Step-5-Preview**(StepFun, StepFun Community License) 추가. 에이전트 코딩과 1M 컨텍스트를 내세운 MoE(95블록, 전문가 352개 중 8개 활성)입니다. **초대형 한계 측정**으로 넣었습니다. GGUF `Q3_K_M`이 7조각 286 GB라 메모리(121.6 GiB)를 크게 넘고, 대부분을 SSD에서 읽게 됩니다(Kimi K3·Qwen3.8-2.4T와 같은 성격). 286 GB를 받기 전에 **GGUF 헤더 256 KB만 범위 요청으로 읽어** 아키텍처가 `step35`임을 확인했고, llama.cpp·ik_llama.cpp·Prism·Nari 포크가 **모두 이미 지원**하는 것을 확인했습니다. BF16(1,215 GB)과 공식 NVFP4(394 GB)는 디스크·메모리를 넘어 제외했습니다. 라이선스가 조건부라 납품 후보는 아니고, 우선순위도 제약 없는 모델 뒤입니다.

- 2026-12-04: **Qwen4-35B-A3B**(Qwen, Apache 2.0, 12-03 공개) 추가. 현 결선 12개 중 3개가
  Qwen3.6-35B-A3B(`strata-qwen36-35b-udq4kxl`, `vllm-qwen36-mtp-conc16`, `vllm-qwen36-nothink`)
  이므로 **같은 크기 등급의 세대 비교**가 그대로 됩니다. MoE 56.8B(활성 3B, 전문가 256개 중 8개),
  40층, hidden 2,048, 어휘 248,320, 문맥 1M 입니다. BF16 원본은 113.7 GB 로 러너 한도 108 GB 를
  넘어 양자화만 잽니다.

  엔진별 상황을 실측으로 확인했습니다.

  | 엔진 | 상태 | 근거 |
  |------|------|------|
  | llama.cpp | ✅ 바로 가능 | build 545(59b716523)로 교체 완료, `libllama.so` 에 `qwen4exp` 존재 |
  | vLLM | ❌ 대기 | 우리 이미지 v0.32.0(10-18). 레시피는 12-03/04 에 올라왔고 최신 릴리스 v0.34.0(11-16)도 그보다 이전이라 nightly 이미지(약 35 GB)가 필요 |
  | Strata | ❌ 대기 | terminal 0.1.59 모델 피드에 없음 |
  | ik_llama.cpp | ❌ 불가 | 빌드가 11-13 에 묶여 있음(`iqk_mul_mat.cpp` 의 `barrier_t` 컴파일 실패) |

  **아키텍처 이름 주의:** `qwen4moe` 가 아니라 **`qwen4exp`** 입니다. 커밋
  `74e7f4465 model: qwen4 (#33626)` 가 새 아키텍처를 만들지 않고 기존 `LLM_ARCH_QWEN4EXP` 와
  `src/models/qwen4exp.cpp` 를 확장하는 방식으로 넣었습니다(`models/templates/Qwen4-35B-A3B.jinja` 추가).
  `qwen4moe` 로 지원 여부를 확인하면 지원이 있는데도 없다고 나옵니다 — 실제로 한 번 그렇게 잘못 읽었습니다.

  측정 파일은 `unsloth/Qwen4-35B-A3B-GGUF` 의 `UD-Q4_K_XL`(36.2 GB, 2조각)입니다. 결선 항목
  `strata-qwen36-35b-udq4kxl` 과 **양자화 등급을 일부러 맞춰** 세대 차이에 양자화 차이가 섞이지
  않게 했습니다. vLLM 항목은 Qwen 공식 FP8(60.2 GB)을 쓰는데, Qwen3.6 쪽 vLLM 기준선이 NVFP4 라
  이쪽은 양자화 차이가 남습니다(제3자 Qwen4 NVFP4 는 12-04 기준 다운로드 0 회라 검증되지 않음).
  비전(`Qwen4MoeForConditionalGeneration`)은 러너가 `--mmproj` 를 넘기지 않아 이번에도 범위 밖입니다.

  세 항목 모두 **다운로드는 주간 예산이 회복되는 2026-12-08 14:00 이후**에 시작됩니다.

- 2026-12-04: **Ergo 선행 조건 ① 해소.** llama.cpp 를 build 545(59b716523)로 교체해
  `ergo` 아키텍처가 들어왔습니다(`libllama.so` 확인). 남은 조건은 디스크(약 430 GB 필요,
  12-04 기준 여유 410 GB)와 주간 예산(361 GB = 72%)입니다.

- 2026-12-05: **Qwen4-35B-A3B 첫 측정 결과와 재측정 항목 2개.** 12-04 측정(llama.cpp build 545,
  UD-Q4_K_XL)에서 한국어 수학이 뚜렷하게 올랐다. 결선 `strata-qwen36-35b-udq4kxl` 과 비교하면
  hrm8k-gsm8k 92 → **96**, mmlu-pro 84.3% → **87.3%**, tools-ko 11/12 → **12/12**, gsm8k 95 → 96.
  humaneval 은 98.8% → 96.3% 로 내려갔다. 속도는 짧은 문맥에서 57–59 → **52 tok/s** 로 약 10%
  느리지만(총 56.8B 대 35B), **60k 문맥을 45.9 tok/s 로 통과**했고 동시 256요청에서도 52.5 tok/s 로
  단일과 거의 같다.

  **kmmlu 는 비교가 성립하지 않는다.** 100문항 중 **24개가 출력 한도(16384)에서 잘렸다**.
  잘린 것을 오답으로 치면 59%, 채점된 것만 보면 77.6% 로, Qwen3.6 의 66% 보다 낮기도 하고
  높기도 하다. mmlu-pro 6개, humaneval 2개도 같은 이유로 잘렸다.

  원인 후보가 둘이라 **한 번에 하나씩만 바꾸는 품질 전용 항목 2개**를 넣었다.

  | 항목 | 바꾼 것 | 가설 |
  |------|---------|------|
  | `quality-llamacpp-qwen4-35b-udq4kxl-nothink` | `enable_thinking: false` 만 | llama.cpp 가 생각을 기본으로 켠다 |
  | `quality-llamacpp-qwen4-35b-udq4kxl-think32k` | `quality_max_tokens` 16384 → 32768 만 | 생각이 길 뿐 한도가 모자랐다 |

  전례가 있다. `quality-llamacpp-gemma4-26b-nothink` 의 기록은 "llama.cpp 는 생각을 기본으로
  켠다(35% 잘림), 템플릿 기본이 꺼진 vLLM 은 0%" 였다. 가설 A 가 유력하다.

  둘은 같은 파일(36.2 GB)을 쓰므로 앞 항목에 `keep_for` 를 걸어 뒤 항목이 재다운로드 없이
  이어받게 했다. 12-04 에 `magnitude-qwen38fn-iq4xs` 가 먼저 돌며 공유 파일을 지워
  `colibri-qwen38fn-iq4xs` 재시도가 97.7 GB 재다운로드로 막힌 일이 있었다. 같은 실수를
  반복하지 않기 위한 것이다.
