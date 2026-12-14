# 구조 분류 (자동 생성)

`python3 automation/tools/make_architecture.py` 가 만듭니다. 손으로 고치지 마십시오.

모델을 크기만으로 줄 세우면 실제 거동이 안 보입니다. 거동을 가르는 축은 셋이고, 서로 독립입니다.

| 축 | 무엇을 정하나 |
|---|---|
| 총 파라미터 | 121.6 GiB 에 들어가는가. **MoE 라고 줄지 않습니다** — 전문가 전부가 상주합니다 |
| 활성 파라미터 | 디코드 속도. 273 GB/s 대역폭이 지배합니다 |
| head / head_kv | 토큰당 KV 비용 → 128k 에서 몇 개를 동시에 무는가 |

`출처` 가 `config.json` 인 행은 텐서 색인이 없어 **활성 파라미터를 비워 둡니다** — 추정값을 측정값 자리에 넣지 않기 위해서입니다.

| 모델 | 구조 | 총 | 활성 | 활성비 | 전문가 | head/kv | 디코드 tok/s (중앙값) | 출처 |
|---|---|---|---|---|---|---|---|---|
| `mrfakename/DeepSeek-V4.1-Flash-1017-GGUF` | deepseek41 | 748B | 213B | 28% | 6/384 | 64/1 | 8.0 | gguf header (10 shard) |
| `qtum/Kimi-K3-GGUF` | kimi-k3 | 2.78T | 104B | 4% | 16/896 | 레이어별 가변 | - | gguf header (34 shard) |
| `unsloth/Qwen3.8-2.4T-A95B-GGUF` | qwen35moe | 2.45T | 94B | 4% | 10/512 | 64/4 | - | gguf header (12 shard) |
| `unsloth/NVIDIA-Nemotron-3-Ultra-550B-A55B-GGUF` | nemotron_h_moe | 549B | 55B | 10% | 22/512 | 레이어별 가변 | - | gguf header (5 shard) |
| `unsloth/Mistral-Large-4-1T-A52B-GGUF` | mistral-large4 | 1.05T | 51B | 5% | 4/128 | 64/1 | - | gguf header (6 shard) |
| `unsloth/Muse-Spark-Open-816B-A42B-GGUF` | muse-spark | 820B | 44B | 5% | 8/256 | 128/16 | - | gguf header (12 shard) |
| `AesSedai/MiMo-V2.6-Pro-MOPD-GGUF` | mimo2 | 1.02T | 43B | 4% | 8/384 | 레이어별 가변 | - | gguf header (7 shard) |
| `unsloth/GLM-5.3-GGUF` | glm-dsa | 754B | 41B | 5% | 8/256 | 64/1 | - | gguf header (6 shard) |
| `unsloth/inkling-GGUF` | inkling | 947B | 40B | 4% | 6/256 | 레이어별 가변 | - | gguf header (7 shard) |
| `skt/A.X-K2-GGUF` | axk2 | 690B | 33B | 5% | 8/256 | 64/1 | - | gguf header (1 shard) |
| `google/gemma-4-31B-it-qat-q4_0-gguf` | gemma4 | 31B | 31B | 100% | dense | 레이어별 가변 | 11.7 | gguf header (1 shard) |
| `nari-labs/Qwen3.8-27B-NariQ-GGUF` | qwen35 | 27B | 26B | 95% | dense | 24/4 | 19.1 | gguf header (1 shard) |
| `prism-ml/Ternary-Bonsai-2-27B-gguf` | qwen35 | 27B | 26B | 95% | dense | 24/4 | 27.3 | gguf header (1 shard) |
| `unsloth/MiniMax-M3.1-Flash-GGUF` | minimax-m3 | 426B | 25B | 6% | 4/128 | 64/4 | - | gguf header (4 shard) |
| `unsloth/GLM-5.3-Flash-GGUF` | glm5-next | 321B | 17B | 5% | 8/288 | 레이어별 가변 | 5.2 | gguf header (4 shard) |
| `ggml-org/MiMo-V2.6-Flash-RL-GGUF` | mimo2 | 309B | 15B | 5% | 8/256 | 레이어별 가변 | - | gguf header (2 shard) |
| `prometheusAIR/Solar-Open2-250B-GGUF` | solar-open2 | 250B | 14B | 6% | 8/320 | 레이어별 가변 | - | gguf header (3 shard) |
| `mradermacher/Solar-Open-100B-GGUF` | glm4moe | 103B | 11B | 11% | 8/128 | 64/8 | 24.1 | gguf header (1 shard) |
| `bartowski/Qwen3.8-Flash-Next-GGUF` | qwen4exp | 177B | 7B | 4% | 10/512 | 24/2 | 38.1 | gguf header (2 shard) |
| `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF` | qwen4exp | 177B | 7B | 4% | 10/512 | 24/2 | 33.6 | gguf header (2 shard) |
| `ggml-org/gpt-oss-120b-GGUF` | gpt-oss | 117B | 5B | 4% | 4/128 | 64/8 | 55.7 | gguf header (1 shard) |
| `AtomicChat/Ling-3.0-flash-GGUF` | bailingmoe3 | 124B | 5B | 4% | 8/512 | 레이어별 가변 | 50.1 | gguf header (2 shard) |
| `unsloth/gemma-4-26B-A4B-it-GGUF` | gemma4 | 25B | 4B | 15% | 8/128 | 레이어별 가변 | 54.4 | gguf header (1 shard) |
| `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` | gemma4 | 25B | 4B | 15% | 8/128 | 레이어별 가변 | 73.0 | gguf header (1 shard) |
| `KRAFTON/Raon-1-mini-gguf` | raon1 | 29B | 4B | 13% | 6/128 | 레이어별 가변 | - | gguf header (1 shard) |
| `KRAFTON/Raon-1-mini-preview-gguf` | raon1 | 29B | 4B | 13% | 6/128 | 레이어별 가변 | 41.0 | gguf header (1 shard) |
| `unsloth/Qwen4-35B-A3B-GGUF` | qwen4exp | 56B | 3B | 6% | 8/256 | 16/2 | 55.9 | gguf header (2 shard) |
| `unsloth/Qwen3.6-35B-A3B-GGUF` | qwen35moe | 35B | 3B | 9% | 8/256 | 16/2 | 65.9 | gguf header (1 shard) |
| `unsloth/Inkling-2-Mini-GGUF` | inkling2_loop | 26B | 3B | 10% | 8/128 | 레이어별 가변 | - | gguf header (1 shard) |
| `ggml-org/Inkling-2-Mini-GGUF` | inkling2_loop | 26B | 3B | 10% | 8/128 | 레이어별 가변 | 38.8 | gguf header (1 shard) |
| `nvidia/Qwen3.6-35B-A3B-NVFP4` | qwen3_5_moe_text | 19B | - | - | 8/256 | 16/2 | - | config.json |
| `openai/gpt-oss-120b` | gpt_oss | 117B | - | - | 4/128 | 64/8 | - | config.json |
| `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-NVFP4` | nemotron_h | 67B | - | - | 22/512 | 32/2 | - | config.json |
| `Qwen/Qwen3.8-27B-FP8` | qwen3_5_text | 28B | - | - | dense | 24/4 | - | config.json |
| `google/gemma-4-26B-A4B-it` | gemma4_text | 26B | - | - | None/128 | 16/8 | - | config.json |
| `LGAI-EXAONE/EXAONE-4.5-33B-AWQ` | exaone4 | 8B | - | - | dense | 40/8 | - | config.json |
| `trillionlabs/Gravity-30B-A5B-Preview` | gravity_moe | 30B | - | - | 8/64 | 16/16 | - | config.json |
| `naver-hyperclovax/HyperCLOVAX-SEED-Think-32B` | hyperclovax | 33B | - | - | dense | 40/8 | - | config.json |
| `ornith-ai/Ornith-1.0-35B` | qwen3_5_moe_text | 0B | - | - | 8/256 | 16/2 | - | config.json |
| `Qwen/Qwen3.6-27B-FP8` | qwen3_5_text | 28B | - | - | dense | 24/4 | - | config.json |
| `nvidia/Mistral-Medium-3.5-128B-NVFP4` | ministral3 | 84B | - | - | dense | 96/8 | - | config.json |
| `RedHatAI/Qwen3.8-27B-NVFP4` | qwen3_5_text | 20B | - | - | dense | 24/4 | - | config.json |
| `thinkingmachines/Inkling-2-Mini` | inkling2_loop_text | 26B | - | - | 8/128 | 24/8 | - | config.json |
| `nvidia/Qwen3.8-27B-NVFP4-QAD` | qwen3_5_text | 28B | - | - | dense | 24/4 | - | config.json |
| `nvidia/diffusiongemma-26B-A4B-it-NVFP4` | diffusion_gemma_text | 14B | - | - | None/128 | 16/8 | - | config.json |
| `google/gemma-4-31B-it-qat-w4a16-ct` | gemma4_text | 33B | - | - | dense | 32/16 | - | config.json |
| `MemTensor/MemT-1.0-Nano` | memt_qwen3_5_moe | 35B | - | - | dense | - | - | config.json |

## 계산이 맞는지 — 벤더 표기와 대조

활성 파라미터는 텐서 색인에서 계산한 값이라 검산이 필요합니다. 모델 이름에 활성 파라미터를 명시한 제조사가 있어(`A4B`, `A52B` 같은 표기) 독립적인 정답지로 씁니다.

| 모델 | 계산 | 벤더 표기 | 오차 |
|---|---|---|---|
| `unsloth/Qwen4-35B-A3B-GGUF` | 3.4B | 3B | +13.4% |
| `unsloth/Muse-Spark-Open-816B-A42B-GGUF` | 44.4B | 42B | +5.8% |
| `unsloth/gemma-4-26B-A4B-it-GGUF` | 3.8B | 4B | -4.4% |
| `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` | 3.8B | 4B | -4.4% |
| `unsloth/Qwen3.6-35B-A3B-GGUF` | 2.9B | 3B | -1.8% |
| `unsloth/Mistral-Large-4-1T-A52B-GGUF` | 51.1B | 52B | -1.8% |
| `unsloth/Qwen3.8-2.4T-A95B-GGUF` | 94.4B | 95B | -0.7% |
| `unsloth/NVIDIA-Nemotron-3-Ultra-550B-A55B-GGUF` | 55.0B | 55B | -0.0% |

최대 오차 13.4%. 양자화된 GGUF 라 제조사가 센 기준과 완전히 같을 수 없고, 이 정도면 계산이 맞다고 봅니다.

> 이 대조가 실제로 오류를 하나 잡았습니다. 처음 계산에서 Qwen4-35B-A3B 가 **+713%** 로 어긋났는데, 원인은 `per_layer_token_embd` 였습니다 — 토큰마다 한 행만 읽는 조회 테이블(20.5B)을 행렬곱 가중치로 세고 있었습니다. 지금은 gather 버킷으로 분리합니다.

## 이 분류가 실제로 예측하는가

디코드 속도를 **엔진이 직접 보고한 값으로만** 짝지었습니다 (모델 16개). end-to-end 값은 prefill 을 포함하는데 prefill 은 총 가중치를 따라가므로, 섞으면 지금 가리려는 구분이 바로 뭉개집니다.

| 예측 변수 | Spearman 순위상관 (속도와) |
|---|---|
| 총 파라미터 | -0.42 |
| **활성 파라미터** | **-0.82** |

둘 다 음수여야 정상입니다 — 클수록 느려야 하니까요. 활성 파라미터가 총 크기보다 속도를 잘 설명합니다.

**표본은 16개입니다.** 방향은 반복해서 같게 나오지만 이 크기로 "확정" 이라고 읽으면 안 됩니다. 두 예측 변수가 서로 상관돼 있기도 합니다 — 큰 모델이 대체로 활성 파라미터도 큽니다. 그래서 위 차이는 **시사적이지 결정적이지 않습니다.** 엔진이 디코드 속도를 보고하지 않는 조합이 많아 짝이 이만큼만 나왔고, 짝을 늘리는 것이 이 축을 확정하는 가장 싼 방법입니다.

> 이 표는 **어느 모델이 어느 역할에 맞는가** 를 고르는 입력이지, 합격 판정이 아닙니다. 합격 기준은 아직 없습니다 — 벤치마크 구성이 정해지면 그 위에서 다시 잰다.
