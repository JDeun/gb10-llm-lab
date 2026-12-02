# 정성 평가 리그전

Codex가 한국어 자유 답변 12문항을 A/B 위치를 바꿔가며 비교한 결과입니다.
무승부는 0.5승으로 셉니다. **공식 벤치마크 점수가 아닙니다.**

## 순위 (Bradley-Terry)

| # | 조합 | BT 강도 | 총 판정 | 상대 수 |
|---|---|---|---|---|
| 1 | llamacpp-inkling2mini-effort05 | 3.33 | 24 | 1 |
| 2 | strata-qwen38fn-iq3s-kvq4 | 2.85 | 24 | 1 |
| 3 | strata-qwen38fn-iq3s-quality | 2.16 | 24 | 1 |
| 4 | llamacpp-raon1-mini-preview-effort-medium | 1.71 | 24 | 1 |
| 5 | llamacpp-raon1-mini-preview-q4km | 1.53 | 24 | 1 |
| 6 | llamacpp-raon1-mini-preview-nothink | 1.38 | 24 | 1 |
| 7 | vllm-qwen38-27b-fp8 | 0.95 | 24 | 1 |
| 8 | vllm-qwen36-kvauto | 0.87 | 24 | 1 |
| 9 | llamacpp-gemma4-26b-nothink | 0.80 | 24 | 1 |
| 10 | vllm-gemma4-26b-a4b | 0.62 | 24 | 1 |
| 11 | prism-bonsai2-27b-ternary-ptq1_0-effort-medium | 0.57 | 24 | 1 |
| 12 | llamacpp-gemma4-31b-qat-q4_0 | 0.57 | 24 | 1 |
| 13 | vllm-qwen36-mtp-conc16 | 0.57 | 456 | 19 |
| 14 | ikllama-gemma4-26b-udq4kxl | 0.41 | 24 | 1 |
| 15 | strata-qwen36-35b-udq4kxl | 0.41 | 24 | 1 |
| 16 | vllm-qwen36-nothink | 0.37 | 24 | 1 |
| 17 | vllm-diffusiongemma-26b-nvfp4 | 0.34 | 24 | 1 |
| 18 | vllm-qwen38-27b-nvfp4-mtp-nothink-matched | 0.28 | 24 | 1 |
| 19 | vllm-gpt-oss-120b | 0.15 | 24 | 1 |
| 20 | vllm-kr-exaone-4.5-33b-awq | 0.13 | 24 | 1 |

## 상대 전적 (행이 열에게 거둔 승률)

| | llamacpp-inkling2m | strata-qwen38fn-iq | strata-qwen38fn-iq | llamacpp-raon1-min | llamacpp-raon1-min | llamacpp-raon1-min | vllm-qwen38-27b-fp | vllm-qwen36-kvauto | llamacpp-gemma4-26 | vllm-gemma4-26b-a4 | prism-bonsai2-27b- | llamacpp-gemma4-31 | vllm-qwen36-mtp-co | ikllama-gemma4-26b | strata-qwen36-35b- | vllm-qwen36-nothin | vllm-diffusiongemm | vllm-qwen38-27b-nv | vllm-gpt-oss-120b | vllm-kr-exaone-4.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **llamacpp-inkling2m** | · |  |  |  |  |  |  |  |  |  |  |  | 0.85 |  |  |  |  |  |  |  |
| **strata-qwen38fn-iq** |  | · |  |  |  |  |  |  |  |  |  |  | 0.83 |  |  |  |  |  |  |  |
| **strata-qwen38fn-iq** |  |  | · |  |  |  |  |  |  |  |  |  | 0.79 |  |  |  |  |  |  |  |
| **llamacpp-raon1-min** |  |  |  | · |  |  |  |  |  |  |  |  | 0.75 |  |  |  |  |  |  |  |
| **llamacpp-raon1-min** |  |  |  |  | · |  |  |  |  |  |  |  | 0.73 |  |  |  |  |  |  |  |
| **llamacpp-raon1-min** |  |  |  |  |  | · |  |  |  |  |  |  | 0.71 |  |  |  |  |  |  |  |
| **vllm-qwen38-27b-fp** |  |  |  |  |  |  | · |  |  |  |  |  | 0.62 |  |  |  |  |  |  |  |
| **vllm-qwen36-kvauto** |  |  |  |  |  |  |  | · |  |  |  |  | 0.60 |  |  |  |  |  |  |  |
| **llamacpp-gemma4-26** |  |  |  |  |  |  |  |  | · |  |  |  | 0.58 |  |  |  |  |  |  |  |
| **vllm-gemma4-26b-a4** |  |  |  |  |  |  |  |  |  | · |  |  | 0.52 |  |  |  |  |  |  |  |
| **prism-bonsai2-27b-** |  |  |  |  |  |  |  |  |  |  | · |  | 0.50 |  |  |  |  |  |  |  |
| **llamacpp-gemma4-31** |  |  |  |  |  |  |  |  |  |  |  | · | 0.50 |  |  |  |  |  |  |  |
| **vllm-qwen36-mtp-co** | 0.15 | 0.17 | 0.21 | 0.25 | 0.27 | 0.29 | 0.38 | 0.40 | 0.42 | 0.48 | 0.50 | 0.50 | · | 0.58 | 0.58 | 0.60 | 0.62 | 0.67 | 0.79 | 0.81 |
| **ikllama-gemma4-26b** |  |  |  |  |  |  |  |  |  |  |  |  | 0.42 | · |  |  |  |  |  |  |
| **strata-qwen36-35b-** |  |  |  |  |  |  |  |  |  |  |  |  | 0.42 |  | · |  |  |  |  |  |
| **vllm-qwen36-nothin** |  |  |  |  |  |  |  |  |  |  |  |  | 0.40 |  |  | · |  |  |  |  |
| **vllm-diffusiongemm** |  |  |  |  |  |  |  |  |  |  |  |  | 0.38 |  |  |  | · |  |  |  |
| **vllm-qwen38-27b-nv** |  |  |  |  |  |  |  |  |  |  |  |  | 0.33 |  |  |  |  | · |  |  |
| **vllm-gpt-oss-120b** |  |  |  |  |  |  |  |  |  |  |  |  | 0.21 |  |  |  |  |  | · |  |
| **vllm-kr-exaone-4.5** |  |  |  |  |  |  |  |  |  |  |  |  | 0.19 |  |  |  |  |  |  | · |

빈 칸은 아직 맞붙지 않은 대진입니다.
