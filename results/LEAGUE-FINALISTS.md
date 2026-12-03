# 정성 평가 리그전

Codex가 한국어 자유 답변 12문항을 A/B 위치를 바꿔가며 비교한 결과입니다.
무승부는 0.5승으로 셉니다. **공식 벤치마크 점수가 아닙니다.**

## 순위 (Bradley-Terry)

| # | 조합 | BT 강도 | 총 판정 | 상대 수 |
|---|---|---|---|---|
| 1 | strata-qwen38fn-iq3s-kvq4 | 3.32 | 264 | 11 |
| 2 | llamacpp-inkling2mini-effort05 | 2.69 | 264 | 11 |
| 3 | llamacpp-raon1-mini-preview-effort-medium | 1.57 | 264 | 11 |
| 4 | llamacpp-gemma4-31b-qat-q4_0 | 0.77 | 264 | 11 |
| 5 | llamacpp-gemma4-26b-nothink | 0.67 | 264 | 11 |
| 6 | ikllama-gemma4-31b-qat-q4_0 | 0.62 | 264 | 11 |
| 7 | vllm-qwen36-mtp-conc16 | 0.62 | 264 | 11 |
| 8 | strata-qwen36-35b-udq4kxl | 0.39 | 264 | 11 |
| 9 | llamacpp-bonsai2-27b-ternary-q2_0-effort-medium | 0.39 | 264 | 11 |
| 10 | vllm-qwen36-nothink | 0.37 | 264 | 11 |
| 11 | vllm-qwen38-27b-nvfp4-mtp-nothink-matched | 0.34 | 264 | 11 |
| 12 | ikllama-gpt-oss-120b-mxfp4 | 0.26 | 264 | 11 |

## 상대 전적 (행이 열에게 거둔 승률)

| | strata-qwen38fn-iq | llamacpp-inkling2m | llamacpp-raon1-min | llamacpp-gemma4-31 | llamacpp-gemma4-26 | ikllama-gemma4-31b | vllm-qwen36-mtp-co | strata-qwen36-35b- | llamacpp-bonsai2-2 | vllm-qwen36-nothin | vllm-qwen38-27b-nv | ikllama-gpt-oss-12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **strata-qwen38fn-iq** | · | 0.62 | 0.56 | 0.73 | 0.88 | 0.79 | 0.83 | 0.96 | 0.96 | 0.94 | 0.96 | 0.85 |
| **llamacpp-inkling2m** | 0.38 | · | 0.60 | 0.75 | 0.83 | 0.75 | 0.85 | 0.92 | 0.96 | 0.88 | 0.94 | 0.85 |
| **llamacpp-raon1-min** | 0.44 | 0.40 | · | 0.56 | 0.73 | 0.58 | 0.75 | 0.83 | 0.79 | 0.79 | 0.79 | 0.92 |
| **llamacpp-gemma4-31** | 0.27 | 0.25 | 0.44 | · | 0.67 | 0.62 | 0.50 | 0.58 | 0.58 | 0.67 | 0.58 | 0.67 |
| **llamacpp-gemma4-26** | 0.12 | 0.17 | 0.27 | 0.33 | · | 0.48 | 0.58 | 0.67 | 0.62 | 0.77 | 0.67 | 0.79 |
| **ikllama-gemma4-31b** | 0.21 | 0.25 | 0.42 | 0.38 | 0.52 | · | 0.46 | 0.58 | 0.58 | 0.67 | 0.58 | 0.62 |
| **vllm-qwen36-mtp-co** | 0.17 | 0.15 | 0.25 | 0.50 | 0.42 | 0.54 | · | 0.58 | 0.62 | 0.60 | 0.67 | 0.75 |
| **strata-qwen36-35b-** | 0.04 | 0.08 | 0.17 | 0.42 | 0.33 | 0.42 | 0.42 | · | 0.52 | 0.46 | 0.48 | 0.73 |
| **llamacpp-bonsai2-2** | 0.04 | 0.04 | 0.21 | 0.42 | 0.38 | 0.42 | 0.38 | 0.48 | · | 0.50 | 0.58 | 0.60 |
| **vllm-qwen36-nothin** | 0.06 | 0.12 | 0.21 | 0.33 | 0.23 | 0.33 | 0.40 | 0.54 | 0.50 | · | 0.65 | 0.54 |
| **vllm-qwen38-27b-nv** | 0.04 | 0.06 | 0.21 | 0.42 | 0.33 | 0.42 | 0.33 | 0.52 | 0.42 | 0.35 | · | 0.60 |
| **ikllama-gpt-oss-12** | 0.15 | 0.15 | 0.08 | 0.33 | 0.21 | 0.38 | 0.25 | 0.27 | 0.40 | 0.46 | 0.40 | · |

빈 칸은 아직 맞붙지 않은 대진입니다.
