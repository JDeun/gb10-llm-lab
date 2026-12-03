# 정성 평가 리그전

Codex가 한국어 자유 답변 12문항을 A/B 위치를 바꿔가며 비교한 결과입니다.
무승부는 0.5승으로 셉니다. **공식 벤치마크 점수가 아닙니다.**

## 순위 (Bradley-Terry)

| # | 조합 | BT 강도 | 총 판정 | 상대 수 |
|---|---|---|---|---|
| 1 | strata-qwen38fn-iq3s-kvq4 | 3.48 | 264 | 11 |
| 2 | llamacpp-inkling2mini-effort05 | 2.83 | 264 | 11 |
| 3 | strata-qwen38fn-iq3s-quality | 2.47 | 24 | 1 |
| 4 | llamacpp-raon1-mini-preview-q4km | 1.75 | 24 | 1 |
| 5 | llamacpp-raon1-mini-preview-effort-medium | 1.65 | 264 | 11 |
| 6 | llamacpp-raon1-mini-preview-nothink | 1.58 | 24 | 1 |
| 7 | vllm-qwen38-27b-fp8 | 1.08 | 24 | 1 |
| 8 | vllm-qwen36-kvauto | 0.99 | 24 | 1 |
| 9 | llamacpp-gemma4-31b-qat-q4_0 | 0.81 | 264 | 11 |
| 10 | llamacpp-gemma4-26b-nothink | 0.71 | 264 | 11 |
| 11 | vllm-gemma4-26b-a4b | 0.71 | 24 | 1 |
| 12 | ikllama-gemma4-31b-qat-q4_0 | 0.65 | 264 | 11 |
| 13 | prism-bonsai2-27b-ternary-ptq1_0-effort-medium | 0.65 | 24 | 1 |
| 14 | vllm-qwen36-mtp-conc16 | 0.65 | 528 | 22 |
| 15 | ikllama-gemma4-26b-udq4kxl | 0.46 | 24 | 1 |
| 16 | strata-qwen36-35b-udq4kxl | 0.41 | 264 | 11 |
| 17 | llamacpp-bonsai2-27b-ternary-q2_0-effort-medium | 0.41 | 264 | 11 |
| 18 | vllm-diffusiongemma-26b-nvfp4 | 0.39 | 24 | 1 |
| 19 | vllm-qwen36-nothink | 0.39 | 264 | 11 |
| 20 | vllm-qwen38-27b-nvfp4-mtp-nothink-matched | 0.36 | 264 | 11 |
| 21 | ikllama-gpt-oss-120b-mxfp4 | 0.27 | 264 | 11 |
| 22 | vllm-gpt-oss-120b | 0.17 | 24 | 1 |
| 23 | vllm-kr-exaone-4.5-33b-awq | 0.15 | 24 | 1 |

## 상대 전적 (행이 열에게 거둔 승률)

| | strata-qwen38fn-iq | llamacpp-inkling2m | strata-qwen38fn-iq | llamacpp-raon1-min | llamacpp-raon1-min | llamacpp-raon1-min | vllm-qwen38-27b-fp | vllm-qwen36-kvauto | llamacpp-gemma4-31 | llamacpp-gemma4-26 | vllm-gemma4-26b-a4 | ikllama-gemma4-31b | prism-bonsai2-27b- | vllm-qwen36-mtp-co | ikllama-gemma4-26b | strata-qwen36-35b- | llamacpp-bonsai2-2 | vllm-diffusiongemm | vllm-qwen36-nothin | vllm-qwen38-27b-nv | ikllama-gpt-oss-12 | vllm-gpt-oss-120b | vllm-kr-exaone-4.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **strata-qwen38fn-iq** | · | 0.62 |  |  | 0.56 |  |  |  | 0.73 | 0.88 |  | 0.79 |  | 0.83 |  | 0.96 | 0.96 |  | 0.94 | 0.96 | 0.85 |  |  |
| **llamacpp-inkling2m** | 0.38 | · |  |  | 0.60 |  |  |  | 0.75 | 0.83 |  | 0.75 |  | 0.85 |  | 0.92 | 0.96 |  | 0.88 | 0.94 | 0.85 |  |  |
| **strata-qwen38fn-iq** |  |  | · |  |  |  |  |  |  |  |  |  |  | 0.79 |  |  |  |  |  |  |  |  |  |
| **llamacpp-raon1-min** |  |  |  | · |  |  |  |  |  |  |  |  |  | 0.73 |  |  |  |  |  |  |  |  |  |
| **llamacpp-raon1-min** | 0.44 | 0.40 |  |  | · |  |  |  | 0.56 | 0.73 |  | 0.58 |  | 0.75 |  | 0.83 | 0.79 |  | 0.79 | 0.79 | 0.92 |  |  |
| **llamacpp-raon1-min** |  |  |  |  |  | · |  |  |  |  |  |  |  | 0.71 |  |  |  |  |  |  |  |  |  |
| **vllm-qwen38-27b-fp** |  |  |  |  |  |  | · |  |  |  |  |  |  | 0.62 |  |  |  |  |  |  |  |  |  |
| **vllm-qwen36-kvauto** |  |  |  |  |  |  |  | · |  |  |  |  |  | 0.60 |  |  |  |  |  |  |  |  |  |
| **llamacpp-gemma4-31** | 0.27 | 0.25 |  |  | 0.44 |  |  |  | · | 0.67 |  | 0.62 |  | 0.50 |  | 0.58 | 0.58 |  | 0.67 | 0.58 | 0.67 |  |  |
| **llamacpp-gemma4-26** | 0.12 | 0.17 |  |  | 0.27 |  |  |  | 0.33 | · |  | 0.48 |  | 0.58 |  | 0.67 | 0.62 |  | 0.77 | 0.67 | 0.79 |  |  |
| **vllm-gemma4-26b-a4** |  |  |  |  |  |  |  |  |  |  | · |  |  | 0.52 |  |  |  |  |  |  |  |  |  |
| **ikllama-gemma4-31b** | 0.21 | 0.25 |  |  | 0.42 |  |  |  | 0.38 | 0.52 |  | · |  | 0.46 |  | 0.58 | 0.58 |  | 0.67 | 0.58 | 0.62 |  |  |
| **prism-bonsai2-27b-** |  |  |  |  |  |  |  |  |  |  |  |  | · | 0.50 |  |  |  |  |  |  |  |  |  |
| **vllm-qwen36-mtp-co** | 0.17 | 0.15 | 0.21 | 0.27 | 0.25 | 0.29 | 0.38 | 0.40 | 0.50 | 0.42 | 0.48 | 0.54 | 0.50 | · | 0.58 | 0.58 | 0.62 | 0.62 | 0.60 | 0.67 | 0.75 | 0.79 | 0.81 |
| **ikllama-gemma4-26b** |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.42 | · |  |  |  |  |  |  |  |  |
| **strata-qwen36-35b-** | 0.04 | 0.08 |  |  | 0.17 |  |  |  | 0.42 | 0.33 |  | 0.42 |  | 0.42 |  | · | 0.52 |  | 0.46 | 0.48 | 0.73 |  |  |
| **llamacpp-bonsai2-2** | 0.04 | 0.04 |  |  | 0.21 |  |  |  | 0.42 | 0.38 |  | 0.42 |  | 0.38 |  | 0.48 | · |  | 0.50 | 0.58 | 0.60 |  |  |
| **vllm-diffusiongemm** |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.38 |  |  |  | · |  |  |  |  |  |
| **vllm-qwen36-nothin** | 0.06 | 0.12 |  |  | 0.21 |  |  |  | 0.33 | 0.23 |  | 0.33 |  | 0.40 |  | 0.54 | 0.50 |  | · | 0.65 | 0.54 |  |  |
| **vllm-qwen38-27b-nv** | 0.04 | 0.06 |  |  | 0.21 |  |  |  | 0.42 | 0.33 |  | 0.42 |  | 0.33 |  | 0.52 | 0.42 |  | 0.35 | · | 0.60 |  |  |
| **ikllama-gpt-oss-12** | 0.15 | 0.15 |  |  | 0.08 |  |  |  | 0.33 | 0.21 |  | 0.38 |  | 0.25 |  | 0.27 | 0.40 |  | 0.46 | 0.40 | · |  |  |
| **vllm-gpt-oss-120b** |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.21 |  |  |  |  |  |  |  | · |  |
| **vllm-kr-exaone-4.5** |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.19 |  |  |  |  |  |  |  |  | · |

빈 칸은 아직 맞붙지 않은 대진입니다.
