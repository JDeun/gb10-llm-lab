# 용도별 추천 (자동 생성)

`automation/tools/recommend.py`가 결과 폴더에서 계산합니다. 품질은 객관식·수학·코드·툴 호출 부분집합의 평균 정답률(zero-shot 부분집합, 공식 점수 아님)이고, 문항 수가 100~140개라 약 ±5~9%p 차이는 같은 수준으로 봅니다. 파레토 최적은 두 축 모두에서 더 나은 대안이 없는 조합입니다. 최종 추천은 confirm 프로필(3배 문항, 5회 반복)로 확인한 뒤 확정합니다.

품질 데이터가 있는 결과: 75개 / 전체 107개

## 대화·API 상시 서빙 (품질 × 단일 요청 속도)

| 결과 | 품질 | 단일 tok/s | 파레토 최적 |
|---|---|---|---|
| `issue14-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.927 | 54.0 | **예** |
| `sweep-strata-qwen38fn-iq3s-kvq4` | 0.926 | 53.8 |  |
| `llamacpp-gemma4-31b-qat-q4_0` | 0.925 | 12.0 |  |
| `issue14-strata-qwen38fn-iq3s-tune-quick` | 0.921 | 50.8 |  |
| `sweep-strata-qwen38fn-iq3s-quality` | 0.921 | 49.9 |  |
| `issue14-strata-qwen38fn-iq3s-tune-thorough` | 0.921 | 47.6 |  |
| `ikllama-gemma4-31b-qat-q4_0` | 0.920 | 11.4 |  |
| `confirm-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.919 | 54.3 | **예** |
| `vllm-qwen38-27b-qad-mtp-refpin` | 0.903 | 10.3 |  |
| `vllm-qwen38-27b-qad-mtp-nothink-matched` | 0.894 | 10.2 |  |
| `vllm-gemma4-31b-qat-w4a16` | 0.891 | 10.7 |  |
| `nariq-qwen38-27b-2.5bpw` | 0.890 | 17.7 |  |
| `vllm-qwen38-27b-nvfp4-mtp-nothink-matched` | 0.890 | 15.9 |  |
| `sweep-vllm-qwen36-nothink` | 0.889 | 95.9 | **예** |
| `confirm-vllm-qwen36-nothink` | 0.889 | 95.2 |  |
| `llamacpp-qwen4-35b-udq4kxl` | 0.883 | 51.9 |  |
| `magnitude-qwen38fn-iq4xs` | 0.879 | 40.4 |  |
| `strata-qwen36-35b-udq4kxl` | 0.874 | 65.5 |  |
| `ikllama-gpt-oss-120b-mxfp4` | 0.873 | 56.2 |  |
| `vllm-qwen38-27b-nvfp4-mtp-refpin` | 0.870 | 16.6 |  |
| `nariq-qwen38-27b-2.0bpw` | 0.869 | 19.3 |  |
| `magnitude-qwen4-35b-udq4kxl` | 0.867 | 59.8 |  |
| `magnitude-qwen36-35b-udq4kxl` | 0.866 | 68.5 |  |
| `llamacpp-gpt-oss-120b-mxfp4` | 0.864 | 55.2 |  |
| `vllm-diffusiongemma-26b-nvfp4` | 0.862 | 139.5 | **예** |
| `llamacpp-inkling2mini-udq4kxl` | 0.862 | 36.9 |  |
| `llamacpp-raon1-mini-preview-q4km` | 0.861 | 47.8 |  |
| `ikllama-ling-3.0-flash-q4km` | 0.861 | 50.1 |  |
| `ikllama-qwen38fn-iq4xs` | 0.855 | 38.1 |  |
| `magnitude-qwen38fn-gsqrco-iq3s` | 0.846 | 34.5 |  |
| `llamacpp-qwen38fn-gsqrco-iq3s` | 0.844 | 32.8 |  |
| `ikllama-raon1-mini-preview-q4km` | 0.843 | 34.1 |  |
| `llamacpp-qwen38fn-iq4xs` | 0.840 | 36.5 |  |
| `nariq-qwen38-27b-3.0bpw` | 0.824 | 14.8 |  |
| `prism-bonsai2-27b-ternary-ptq1_0` | 0.820 | 32.8 |  |
| `sweep-vllm-qwen36-mtp-conc16` | 0.802 | 114.2 |  |
| `colibri-qwen38fn-gsqrco-iq3s` | 0.801 | 16.0 |  |
| `sweep-vllm-qwen36-kvauto` | 0.797 | 109.4 |  |
| `magnitude-inkling2mini-udq4kxl` | 0.773 | 40.7 |  |
| `vllm-inkling2mini-nvfp4` | 0.769 | 36.9 |  |
| `prism-bonsai2-27b-ternary-pq2_0` | 0.757 | 27.3 |  |
| `llamacpp-bonsai2-27b-ternary-q2_0` | 0.755 | 26.6 |  |
| `ikllama-gemma4-26b-udq4kxl` | 0.693 | 54.4 |  |
| `llamacpp-gemma4-26b-udq4kxl` | 0.689 | 54.4 |  |
| `ikllama-gemma4-26b-qat-q4_0` | 0.628 | 74.1 |  |
| `llamacpp-gemma4-26b-qat-q4_0` | 0.625 | 71.9 |  |
| `quality-llamacpp-kr-solar-open-100b-q4km-nothink` | 0.614 | 24.3 |  |
| `magnitude-bonsai2-27b-ternary-q2_0` | 0.000 | 27.6 |  |
| `ikllama-bonsai2-27b-ternary-q2_0` | 0.000 | 25.6 |  |
| `colibri-bonsai2-27b-ternary-q2_0` | 0.000 | 22.6 |  |

## 여러 사용자·배치 (품질 × 동시 처리 합계)

| 결과 | 품질 | 동시 합계 tok/s | 파레토 최적 |
|---|---|---|---|
| `issue14-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.927 | 81.0 | **예** |
| `sweep-strata-qwen38fn-iq3s-kvq4` | 0.926 | 79.3 |  |
| `llamacpp-gemma4-31b-qat-q4_0` | 0.925 | 42.6 |  |
| `sweep-strata-qwen38fn-iq3s-quality` | 0.921 | 77.3 |  |
| `issue14-strata-qwen38fn-iq3s-tune-quick` | 0.921 | 77.1 |  |
| `issue14-strata-qwen38fn-iq3s-tune-thorough` | 0.921 | 67.9 |  |
| `ikllama-gemma4-31b-qat-q4_0` | 0.920 | 11.4 |  |
| `confirm-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.919 | 82.6 | **예** |
| `vllm-qwen38-27b-qad-mtp-refpin` | 0.903 | 62.9 |  |
| `vllm-qwen38-27b-qad-mtp-nothink-matched` | 0.894 | 98.5 | **예** |
| `vllm-gemma4-31b-qat-w4a16` | 0.891 | 152.6 | **예** |
| `nariq-qwen38-27b-2.5bpw` | 0.890 | 49.8 |  |
| `vllm-qwen38-27b-nvfp4-mtp-nothink-matched` | 0.890 | 178.0 | **예** |
| `sweep-vllm-qwen36-nothink` | 0.889 | 239.2 | **예** |
| `confirm-vllm-qwen36-nothink` | 0.889 | 483.6 | **예** |
| `llamacpp-qwen4-35b-udq4kxl` | 0.883 | 131.8 |  |
| `strata-qwen36-35b-udq4kxl` | 0.874 | 151.8 |  |
| `ikllama-gpt-oss-120b-mxfp4` | 0.873 | 55.8 |  |
| `vllm-qwen38-27b-nvfp4-mtp-refpin` | 0.870 | 111.8 |  |
| `nariq-qwen38-27b-2.0bpw` | 0.869 | 60.0 |  |
| `magnitude-qwen4-35b-udq4kxl` | 0.867 | 145.4 |  |
| `magnitude-qwen36-35b-udq4kxl` | 0.866 | 176.4 |  |
| `llamacpp-gpt-oss-120b-mxfp4` | 0.864 | 106.4 |  |
| `vllm-diffusiongemma-26b-nvfp4` | 0.862 | 287.6 |  |
| `llamacpp-inkling2mini-udq4kxl` | 0.862 | 74.9 |  |
| `llamacpp-raon1-mini-preview-q4km` | 0.861 | 120.9 |  |
| `ikllama-ling-3.0-flash-q4km` | 0.861 | 49.4 |  |
| `ikllama-qwen38fn-iq4xs` | 0.855 | 37.6 |  |
| `magnitude-qwen38fn-gsqrco-iq3s` | 0.846 | 96.1 |  |
| `llamacpp-qwen38fn-gsqrco-iq3s` | 0.844 | 82.3 |  |
| `ikllama-raon1-mini-preview-q4km` | 0.843 | 33.8 |  |
| `llamacpp-qwen38fn-iq4xs` | 0.840 | 81.6 |  |
| `nariq-qwen38-27b-3.0bpw` | 0.824 | 48.6 |  |
| `prism-bonsai2-27b-ternary-ptq1_0` | 0.820 | 87.5 |  |
| `sweep-vllm-qwen36-mtp-conc16` | 0.802 | 544.6 | **예** |
| `colibri-qwen38fn-gsqrco-iq3s` | 0.801 | 16.4 |  |
| `sweep-vllm-qwen36-kvauto` | 0.797 | 272.8 |  |
| `magnitude-inkling2mini-udq4kxl` | 0.773 | 101.7 |  |
| `vllm-inkling2mini-nvfp4` | 0.769 | 85.7 |  |
| `prism-bonsai2-27b-ternary-pq2_0` | 0.757 | 78.8 |  |
| `llamacpp-bonsai2-27b-ternary-q2_0` | 0.755 | 78.6 |  |
| `ikllama-gemma4-26b-udq4kxl` | 0.693 | 54.2 |  |
| `llamacpp-gemma4-26b-udq4kxl` | 0.689 | 129.2 |  |
| `ikllama-gemma4-26b-qat-q4_0` | 0.628 | 73.8 |  |
| `llamacpp-gemma4-26b-qat-q4_0` | 0.625 | 177.7 |  |
| `quality-llamacpp-kr-solar-open-100b-q4km-nothink` | 0.614 | 61.4 |  |
| `magnitude-bonsai2-27b-ternary-q2_0` | 0.000 | 87.5 |  |
| `ikllama-bonsai2-27b-ternary-q2_0` | 0.000 | 25.5 |  |
| `colibri-bonsai2-27b-ternary-q2_0` | 0.000 | 22.4 |  |

## 코딩·에이전트 (코드+툴 정답률 × 단일 요청 속도)

| 결과 | 코드·툴 정답률 | 단일 tok/s | 파레토 최적 |
|---|---|---|---|
| `llamacpp-gemma4-31b-qat-q4_0` | 0.991 | 12.0 | **예** |
| `ikllama-gemma4-31b-qat-q4_0` | 0.988 | 11.4 |  |
| `llamacpp-gpt-oss-120b-mxfp4` | 0.985 | 55.2 | **예** |
| `ikllama-gpt-oss-120b-mxfp4` | 0.982 | 56.2 | **예** |
| `issue14-strata-qwen38fn-iq3s-tune-quick` | 0.982 | 50.8 |  |
| `sweep-strata-qwen38fn-iq3s-quality` | 0.982 | 49.9 |  |
| `issue14-strata-qwen38fn-iq3s-tune-thorough` | 0.982 | 47.6 |  |
| `vllm-qwen38-27b-nvfp4-mtp-nothink-matched` | 0.982 | 15.9 |  |
| `confirm-vllm-qwen36-nothink` | 0.979 | 95.2 | **예** |
| `confirm-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.979 | 54.3 |  |
| `issue14-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.979 | 54.0 |  |
| `sweep-strata-qwen38fn-iq3s-kvq4` | 0.979 | 53.8 |  |
| `vllm-qwen38-27b-qad-mtp-nothink-matched` | 0.979 | 10.2 |  |
| `sweep-vllm-qwen36-nothink` | 0.976 | 95.9 | **예** |
| `llamacpp-qwen4-35b-udq4kxl` | 0.976 | 51.9 |  |
| `ikllama-ling-3.0-flash-q4km` | 0.976 | 50.1 |  |
| `llamacpp-raon1-mini-preview-q4km` | 0.973 | 47.8 |  |
| `magnitude-qwen38fn-iq4xs` | 0.970 | 40.4 |  |
| `vllm-gemma4-31b-qat-w4a16` | 0.970 | 10.7 |  |
| `ikllama-qwen38fn-iq4xs` | 0.960 | 38.1 |  |
| `magnitude-qwen38fn-gsqrco-iq3s` | 0.960 | 34.5 |  |
| `vllm-qwen38-27b-nvfp4-mtp-refpin` | 0.957 | 16.6 |  |
| `strata-qwen36-35b-udq4kxl` | 0.952 | 65.5 |  |
| `magnitude-qwen36-35b-udq4kxl` | 0.949 | 68.5 |  |
| `llamacpp-qwen38fn-iq4xs` | 0.948 | 36.5 |  |
| `llamacpp-qwen38fn-gsqrco-iq3s` | 0.948 | 32.8 |  |
| `vllm-diffusiongemma-26b-nvfp4` | 0.945 | 139.5 | **예** |
| `ikllama-raon1-mini-preview-q4km` | 0.945 | 34.1 |  |
| `magnitude-qwen4-35b-udq4kxl` | 0.943 | 59.8 |  |
| `prism-bonsai2-27b-ternary-ptq1_0` | 0.942 | 32.8 |  |
| `colibri-qwen38fn-gsqrco-iq3s` | 0.933 | 16.0 |  |
| `sweep-vllm-qwen36-kvauto` | 0.918 | 109.4 |  |
| `sweep-vllm-qwen36-mtp-conc16` | 0.915 | 114.2 |  |
| `ikllama-gemma4-26b-udq4kxl` | 0.909 | 54.4 |  |
| `magnitude-inkling2mini-udq4kxl` | 0.902 | 40.7 |  |
| `llamacpp-gemma4-26b-udq4kxl` | 0.887 | 54.4 |  |
| `ikllama-gemma4-26b-qat-q4_0` | 0.797 | 74.1 |  |
| `llamacpp-gemma4-26b-qat-q4_0` | 0.797 | 71.9 |  |
| `quality-llamacpp-kr-solar-open-100b-q4km-nothink` | 0.271 | 24.3 |  |
| `magnitude-bonsai2-27b-ternary-q2_0` | 0.000 | 27.6 |  |

## 긴 문서 (정답 낸 최대 입력 × 단일 요청 속도, 품질 무관)

| 결과 | 최대 입력 토큰 | 단일 tok/s | 파레토 최적 |
|---|---|---|---|
| `vllm-qwen36-35b-a3b-nvfp4` | 164,204 | 114.5 | **예** |
| `vllm-gemma4-26b-a4b` | 82,574 | 24.3 |  |
| `strata-qwen38fn-iq3s-128k` | 82,071 | 49.7 |  |
| `magnitude-qwen38fn-gsqrco-iq3s` | 82,071 | 34.5 |  |
| `vllm-qwen38-27b-nvfp4-mtp-refpin` | 82,071 | 16.6 |  |
| `nariq-qwen38-27b-3.0bpw` | 82,071 | 14.8 |  |
| `vllm-qwen38-27b-qad-mtp-refpin` | 82,071 | 10.3 |  |
| `vllm-qwen38-27b-fp8` | 82,071 | 8.0 |  |
| `magnitude-qwen4-35b-udq4kxl` | 82,041 | 59.8 |  |
| `llamacpp-qwen4-35b-udq4kxl` | 82,041 | 51.9 |  |
| `magnitude-qwen36-35b-udq4kxl` | 82,029 | 68.5 |  |
| `vllm-ornith-1.0-35b-reasoning-parser` | 82,029 | 30.2 |  |
| `vllm-qwen36-27b-fp8` | 82,029 | 8.0 |  |
| `magnitude-inkling2mini-udq4kxl` | 72,170 | 40.7 |  |
| `strata-deepseek-v41-flash-200bpw` | 67,104 | 15.3 |  |
| `strata-deepseek-v41-flash-225bpw` | 67,104 | 10.7 |  |
| `ikllama-gemma4-26b-qat-q4_0` | 45,253 | 74.1 |  |
| `llamacpp-gemma4-26b-qat-q4_0` | 45,253 | 71.9 |  |
| `ikllama-gemma4-26b-udq4kxl` | 45,253 | 54.4 |  |
| `llamacpp-gemma4-26b-udq4kxl` | 45,253 | 54.4 |  |
| `llamacpp-gemma4-31b-qat-q4_0` | 45,250 | 12.0 |  |
| `ikllama-gemma4-31b-qat-q4_0` | 45,250 | 11.4 |  |
| `vllm-gemma4-31b-qat-w4a16` | 45,250 | 10.7 |  |
| `strata-qwen38fn-iq3s-64k` | 44,945 | 53.4 |  |
| `magnitude-qwen38fn-iq4xs` | 44,945 | 40.4 |  |
| `ikllama-qwen38fn-iq4xs` | 44,945 | 38.1 |  |
| `llamacpp-qwen38fn-iq4xs` | 44,945 | 36.5 |  |
| `llamacpp-qwen38fn-gsqrco-iq3s` | 44,945 | 32.8 |  |
| `prism-bonsai2-27b-ternary-ptq1_0` | 44,945 | 32.8 |  |
| `prism-bonsai2-27b-ternary-pq2_0` | 44,945 | 27.3 |  |
| `llamacpp-bonsai2-27b-ternary-q2_0` | 44,945 | 26.6 |  |
| `nariq-qwen38-27b-2.0bpw` | 44,945 | 19.3 |  |
| `nariq-qwen38-27b-2.5bpw` | 44,945 | 17.7 |  |
| `colibri-qwen38fn-gsqrco-iq3s` | 44,945 | 16.0 |  |
| `confirm-vllm-qwen36-nothink` | 44,905 | 95.2 |  |
| `colibri-qwen36-35b-udq4kxl` | 44,905 | 29.1 |  |
| `ikllama-qwen36-35b-udq4kxl` | 44,903 | 66.7 |  |
| `llamacpp-qwen36-35b-udq4kxl-ctx64k` | 44,903 | 65.9 |  |
| `strata-qwen36-35b-udq4kxl` | 44,903 | 65.5 |  |
| `vllm-kr-exaone-4.5-33b-awq` | 43,551 | 12.5 |  |
| `llamacpp-inkling2mini-udq4kxl` | 39,544 | 36.9 |  |
| `llamacpp-raon1-mini-preview-q4km` | 37,172 | 47.8 |  |
| `confirm-strata-qwen38fn-iq3s-ctx32k-kvq4` | 11,311 | 54.3 |  |
| `issue14-strata-qwen38fn-iq3s-ctx32k-kvq4` | 11,311 | 54.0 |  |
| `issue14-strata-qwen38fn-iq3s-tune-quick` | 11,311 | 50.8 |  |
| `issue14-strata-qwen38fn-iq3s-tune-thorough` | 11,311 | 47.6 |  |
| `llamacpp-qwen36-35b-udq4kxl` | 11,269 | 64.0 |  |
| `ikllama-ling-3.0-flash-q4km` | 11,251 | 50.1 |  |
| `vllm-nemotron3-super-120b-nvfp4-reasoning-parser` | 11,089 | 15.7 |  |
| `vllm-mistral-medium-3.5-128b-nvfp4` | 11,088 | 2.5 |  |
| `ikllama-glm53-flash-udq2kxl` | 9,349 | 6.6 |  |
| `llamacpp-glm53-flash-udq2kxl` | 9,349 | 3.8 |  |
| `ikllama-raon1-mini-preview-q4km` | 9,309 | 34.1 |  |
| `ikllama-gpt-oss-120b-mxfp4` | 9,254 | 56.2 |  |
| `llamacpp-gpt-oss-120b-mxfp4` | 9,254 | 55.2 |  |
| `vllm-gpt-oss-120b` | 9,254 | 35.1 |  |
| `vllm-kr-hyperclovax-seed-think-32b-transformers-64k` | 2,911 | 3.7 |  |
| `inferssd-qwen36-35b-udq4kxl` | 2,864 | 25.9 |  |
| `inferssd-deepseek-v41-flash-q8` | 2,369 | 8.0 |  |
| `vllm-kr-exaone-4.5-33b-awq-vision4k` | 733 | 12.4 |  |

## 최대 품질 순위

| 순위 | 결과 | 품질 | 세트별 정답률 |
|---|---|---|---|
| 1 | `issue14-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.927 | gsm8k 0.96, hrm8k-gsm8k 0.97, humaneval 0.96, kmmlu 0.76, mmlu-pro 0.91, tools-ko 1.00 |
| 2 | `sweep-strata-qwen38fn-iq3s-kvq4` | 0.926 | gsm8k 0.96, hrm8k-gsm8k 0.97, humaneval 0.96, kmmlu 0.76, mmlu-pro 0.91, tools-ko 1.00 |
| 3 | `llamacpp-gemma4-31b-qat-q4_0` | 0.925 | gsm8k 0.95, hrm8k-gsm8k 0.96, humaneval 0.98, kmmlu 0.77, mmlu-pro 0.89, tools-ko 1.00 |
| 4 | `sweep-strata-qwen38fn-iq3s-quality` | 0.921 | gsm8k 0.96, hrm8k-gsm8k 0.97, humaneval 0.96, kmmlu 0.74, mmlu-pro 0.89, tools-ko 1.00 |
| 5 | `issue14-strata-qwen38fn-iq3s-tune-quick` | 0.921 | gsm8k 0.96, hrm8k-gsm8k 0.97, humaneval 0.96, kmmlu 0.74, mmlu-pro 0.89, tools-ko 1.00 |
| 6 | `issue14-strata-qwen38fn-iq3s-tune-thorough` | 0.921 | gsm8k 0.96, hrm8k-gsm8k 0.97, humaneval 0.96, kmmlu 0.74, mmlu-pro 0.89, tools-ko 1.00 |
| 7 | `ikllama-gemma4-31b-qat-q4_0` | 0.920 | gsm8k 0.95, hrm8k-gsm8k 0.96, humaneval 0.98, kmmlu 0.75, mmlu-pro 0.89, tools-ko 1.00 |
| 8 | `confirm-strata-qwen38fn-iq3s-ctx32k-kvq4` | 0.919 | gsm8k 0.98, hrm8k-gsm8k 0.95, humaneval 0.96, kmmlu 0.78, mmlu-pro 0.85, tools-ko 1.00 |
| 9 | `quality-llamacpp-gemma4-26b-nothink` | 0.905 | gsm8k 0.96, hrm8k-gsm8k 0.94, humaneval 0.98, kmmlu 0.71, mmlu-pro 0.84, tools-ko 1.00 |
| 10 | `vllm-qwen38-27b-qad-mtp-refpin` | 0.903 | gsm8k 0.97, hrm8k-gsm8k 0.96, mmlu-pro 0.78 |
| 11 | `quality-llamacpp-qwen4-35b-udq4kxl-think32k` | 0.895 | gsm8k 0.95, hrm8k-gsm8k 0.97, humaneval 0.95, kmmlu 0.63, mmlu-pro 0.87, tools-ko 1.00 |
| 12 | `vllm-qwen38-27b-qad-mtp-nothink-matched` | 0.894 | gsm8k 0.96, hrm8k-gsm8k 0.93, humaneval 0.96, kmmlu 0.65, mmlu-pro 0.86, tools-ko 1.00 |
| 13 | `quality-vllm-qwen36-27b-fp8-nothink` | 0.891 | gsm8k 0.95, hrm8k-gsm8k 0.93, humaneval 0.98, kmmlu 0.73, mmlu-pro 0.87 |
| 14 | `vllm-gemma4-31b-qat-w4a16` | 0.891 | gsm8k 0.95, hrm8k-gsm8k 0.96, humaneval 0.97, kmmlu 0.72, mmlu-pro 0.86 |
| 15 | `nariq-qwen38-27b-2.5bpw` | 0.890 | gsm8k 0.95, hrm8k-gsm8k 0.95, mmlu-pro 0.77 |
| 16 | `vllm-qwen38-27b-nvfp4-mtp-nothink-matched` | 0.890 | gsm8k 0.95, hrm8k-gsm8k 0.94, humaneval 0.96, kmmlu 0.65, mmlu-pro 0.84, tools-ko 1.00 |
| 17 | `quality-vllm-gemma4-26b-a4b` | 0.890 | gsm8k 0.96, hrm8k-gsm8k 0.94, humaneval 0.97, kmmlu 0.75, mmlu-pro 0.83 |
| 18 | `sweep-vllm-qwen36-nothink` | 0.889 | gsm8k 0.95, hrm8k-gsm8k 0.94, humaneval 0.95, kmmlu 0.68, mmlu-pro 0.81, tools-ko 1.00 |
| 19 | `confirm-vllm-qwen36-nothink` | 0.889 | gsm8k 0.97, hrm8k-gsm8k 0.92, humaneval 0.96, kmmlu 0.71, mmlu-pro 0.78, tools-ko 1.00 |
| 20 | `llamacpp-qwen4-35b-udq4kxl` | 0.883 | gsm8k 0.96, hrm8k-gsm8k 0.96, humaneval 0.95, kmmlu 0.59, mmlu-pro 0.84, tools-ko 1.00 |
| 21 | `llamacpp-bonsai2-27b-ternary-q2_0-effort-medium` | 0.881 | gsm8k 0.96, hrm8k-gsm8k 0.95, humaneval 0.98, kmmlu 0.60, mmlu-pro 0.80, tools-ko 1.00 |
| 22 | `quality-prism-bonsai2-27b-ternary-ptq1_0-effort-medium` | 0.881 | gsm8k 0.96, hrm8k-gsm8k 0.95, humaneval 0.98, kmmlu 0.60, mmlu-pro 0.79, tools-ko 1.00 |
| 23 | `magnitude-qwen38fn-iq4xs` | 0.879 | gsm8k 0.95, hrm8k-gsm8k 0.97, humaneval 0.94, kmmlu 0.58, mmlu-pro 0.84, tools-ko 1.00 |
| 24 | `strata-qwen36-35b-udq4kxl` | 0.874 | gsm8k 0.95, hrm8k-gsm8k 0.92, humaneval 0.99, kmmlu 0.66, mmlu-pro 0.81, tools-ko 0.92 |
| 25 | `ikllama-gpt-oss-120b-mxfp4` | 0.873 | gsm8k 0.96, hrm8k-gsm8k 0.93, humaneval 0.96, kmmlu 0.63, mmlu-pro 0.76, tools-ko 1.00 |
| 26 | `quality-llamacpp-inkling2mini-effort05` | 0.872 | gsm8k 0.96, hrm8k-gsm8k 0.93, humaneval 0.88, kmmlu 0.61, mmlu-pro 0.85, tools-ko 1.00 |
| 27 | `vllm-qwen38-27b-nvfp4-mtp-refpin` | 0.870 | gsm8k 0.96, hrm8k-gsm8k 0.96, humaneval 0.91, kmmlu 0.59, mmlu-pro 0.79, tools-ko 1.00 |
| 28 | `nariq-qwen38-27b-2.0bpw` | 0.869 | gsm8k 0.90, hrm8k-gsm8k 0.95, mmlu-pro 0.76 |
| 29 | `magnitude-qwen4-35b-udq4kxl` | 0.867 | gsm8k 0.95, hrm8k-gsm8k 0.95, humaneval 0.97, kmmlu 0.55, mmlu-pro 0.86, tools-ko 0.92 |
| 30 | `magnitude-qwen36-35b-udq4kxl` | 0.866 | gsm8k 0.94, hrm8k-gsm8k 0.91, humaneval 0.98, kmmlu 0.72, mmlu-pro 0.73, tools-ko 0.92 |
| 31 | `quality-llamacpp-raon1-mini-preview-effort-medium` | 0.864 | gsm8k 0.95, hrm8k-gsm8k 0.96, humaneval 0.95, kmmlu 0.66, mmlu-pro 0.67, tools-ko 1.00 |
| 32 | `llamacpp-gpt-oss-120b-mxfp4` | 0.864 | gsm8k 0.96, hrm8k-gsm8k 0.94, humaneval 0.97, kmmlu 0.57, mmlu-pro 0.74, tools-ko 1.00 |
| 33 | `vllm-diffusiongemma-26b-nvfp4` | 0.862 | gsm8k 0.96, hrm8k-gsm8k 0.92, humaneval 0.95, kmmlu 0.68, mmlu-pro 0.81 |
| 34 | `llamacpp-inkling2mini-udq4kxl` | 0.862 | gsm8k 0.96, hrm8k-gsm8k 0.92, mmlu-pro 0.71 |
| 35 | `quality-llamacpp-bonsai2-27b-ternary-q2_0-nothink` | 0.862 | gsm8k 0.95, hrm8k-gsm8k 0.91, humaneval 0.94, kmmlu 0.57, mmlu-pro 0.80, tools-ko 1.00 |
| 36 | `quality-vllm-diffusiongemma-26b-nvfp4-nothink` | 0.861 | gsm8k 0.96, hrm8k-gsm8k 0.93, humaneval 0.95, kmmlu 0.63, mmlu-pro 0.84 |
| 37 | `llamacpp-raon1-mini-preview-q4km` | 0.861 | gsm8k 0.95, hrm8k-gsm8k 0.95, humaneval 0.95, kmmlu 0.68, mmlu-pro 0.64, tools-ko 1.00 |
| 38 | `ikllama-ling-3.0-flash-q4km` | 0.861 | gsm8k 0.95, hrm8k-gsm8k 0.96, humaneval 0.95, kmmlu 0.64, mmlu-pro 0.66, tools-ko 1.00 |
| 39 | `quality-llamacpp-raon1-mini-preview-nothink` | 0.855 | gsm8k 0.94, hrm8k-gsm8k 0.91, humaneval 0.87, kmmlu 0.65, mmlu-pro 0.76, tools-ko 1.00 |
| 40 | `ikllama-qwen38fn-iq4xs` | 0.855 | gsm8k 0.96, hrm8k-gsm8k 0.97, humaneval 0.92, kmmlu 0.52, mmlu-pro 0.76, tools-ko 1.00 |
| 41 | `quality-vllm-gpt-oss-120b` | 0.853 | gsm8k 0.96, hrm8k-gsm8k 0.93, humaneval 0.96, kmmlu 0.62, mmlu-pro 0.79 |
| 42 | `sweep-vllm-qwen36-think-budget16k` | 0.852 | gsm8k 0.94, hrm8k-gsm8k 0.93, humaneval 0.95, kmmlu 0.73, mmlu-pro 0.71 |
| 43 | `quality-prism-bonsai2-27b-ternary-ptq1_0-nothink` | 0.849 | gsm8k 0.95, hrm8k-gsm8k 0.92, humaneval 0.93, kmmlu 0.52, mmlu-pro 0.78, tools-ko 1.00 |
| 44 | `quality-llamacpp-qwen4-35b-udq4kxl-nothink` | 0.848 | gsm8k 0.97, hrm8k-gsm8k 0.91, humaneval 0.94, kmmlu 0.59, mmlu-pro 0.76, tools-ko 0.92 |
| 45 | `quality-llamacpp-inkling2mini-effort00` | 0.847 | gsm8k 0.95, hrm8k-gsm8k 0.93, humaneval 0.88, kmmlu 0.58, mmlu-pro 0.82, tools-ko 0.92 |
| 46 | `magnitude-qwen38fn-gsqrco-iq3s` | 0.846 | gsm8k 0.95, hrm8k-gsm8k 0.96, humaneval 0.92, kmmlu 0.50, mmlu-pro 0.74, tools-ko 1.00 |
| 47 | `llamacpp-qwen38fn-gsqrco-iq3s` | 0.844 | gsm8k 0.96, hrm8k-gsm8k 0.95, humaneval 0.90, kmmlu 0.51, mmlu-pro 0.75, tools-ko 1.00 |
| 48 | `ikllama-raon1-mini-preview-q4km` | 0.843 | gsm8k 0.95, hrm8k-gsm8k 0.96, humaneval 0.89, kmmlu 0.62, mmlu-pro 0.64, tools-ko 1.00 |
| 49 | `quality-vllm-kr-hyperclovax-seed-think-32b-transformers-64k` | 0.841 | gsm8k 0.88, hrm8k-gsm8k 0.93, mmlu-pro 0.71 |
| 50 | `llamacpp-qwen38fn-iq4xs` | 0.840 | gsm8k 0.96, hrm8k-gsm8k 0.96, humaneval 0.90, kmmlu 0.48, mmlu-pro 0.74, tools-ko 1.00 |
| 51 | `quality-ikllama-glm53-flash-udq2kxl` | 0.833 | gsm8k 0.97, hrm8k-gsm8k 0.93, humaneval 0.90, kmmlu 0.50, mmlu-pro 0.70, tools-ko 1.00 |
| 52 | `nariq-qwen38-27b-3.0bpw` | 0.824 | gsm8k 0.97, hrm8k-gsm8k 0.96, kmmlu 0.58, mmlu-pro 0.79 |
| 53 | `prism-bonsai2-27b-ternary-ptq1_0` | 0.820 | gsm8k 0.93, hrm8k-gsm8k 0.95, humaneval 0.88, kmmlu 0.42, mmlu-pro 0.74, tools-ko 1.00 |
| 54 | `sweep-vllm-qwen36-mtp-conc16` | 0.802 | gsm8k 0.95, hrm8k-gsm8k 0.90, humaneval 0.83, kmmlu 0.61, mmlu-pro 0.52, tools-ko 1.00 |
| 55 | `colibri-qwen38fn-gsqrco-iq3s` | 0.801 | gsm8k 0.96, hrm8k-gsm8k 0.97, humaneval 0.87, kmmlu 0.37, mmlu-pro 0.64, tools-ko 1.00 |
| 56 | `sweep-vllm-qwen36-kvauto` | 0.797 | gsm8k 0.95, hrm8k-gsm8k 0.86, humaneval 0.84, kmmlu 0.61, mmlu-pro 0.53, tools-ko 1.00 |
| 57 | `quality-vllm-qwen38-27b-fp8` | 0.787 | gsm8k 0.96, hrm8k-gsm8k 0.94, humaneval 0.84, kmmlu 0.48, mmlu-pro 0.71 |
| 58 | `quality-nariq-qwen38-27b-2.0bpw-rest` | 0.787 | humaneval 0.89, kmmlu 0.47, tools-ko 1.00 |
| 59 | `quality-vllm-qwen36-27b-fp8` | 0.778 | gsm8k 0.91, hrm8k-gsm8k 0.88, mmlu-pro 0.54 |
| 60 | `quality-llamacpp-inkling2mini-rest` | 0.777 | humaneval 0.89, kmmlu 0.44, tools-ko 1.00 |
| 61 | `magnitude-inkling2mini-udq4kxl` | 0.773 | gsm8k 0.95, hrm8k-gsm8k 0.90, humaneval 0.80, kmmlu 0.37, mmlu-pro 0.61, tools-ko 1.00 |
| 62 | `vllm-inkling2mini-nvfp4` | 0.769 | gsm8k 0.95, hrm8k-gsm8k 0.92, kmmlu 0.50, mmlu-pro 0.71 |
| 63 | `prism-bonsai2-27b-ternary-pq2_0` | 0.757 | gsm8k 0.94, hrm8k-gsm8k 0.95, kmmlu 0.38, mmlu-pro 0.76 |
| 64 | `llamacpp-bonsai2-27b-ternary-q2_0` | 0.755 | gsm8k 0.94, hrm8k-gsm8k 0.95, kmmlu 0.38, mmlu-pro 0.75 |
| 65 | `quality-vllm-kr-exaone-4.5-33b-awq` | 0.744 | gsm8k 0.95, hrm8k-gsm8k 0.91, humaneval 0.74, kmmlu 0.56, mmlu-pro 0.56 |
| 66 | `quality-vllm-ornith-1.0-35b-reasoning-parser` | 0.735 | gsm8k 0.95, hrm8k-gsm8k 0.86, humaneval 0.84, kmmlu 0.60, mmlu-pro 0.43 |
| 67 | `ikllama-gemma4-26b-udq4kxl` | 0.693 | gsm8k 0.54, hrm8k-gsm8k 0.92, humaneval 0.82, kmmlu 0.64, mmlu-pro 0.24, tools-ko 1.00 |
| 68 | `llamacpp-gemma4-26b-udq4kxl` | 0.689 | gsm8k 0.52, hrm8k-gsm8k 0.93, humaneval 0.77, kmmlu 0.61, mmlu-pro 0.30, tools-ko 1.00 |
| 69 | `ikllama-gemma4-26b-qat-q4_0` | 0.628 | gsm8k 0.52, hrm8k-gsm8k 0.84, humaneval 0.68, kmmlu 0.56, mmlu-pro 0.26, tools-ko 0.92 |
| 70 | `llamacpp-gemma4-26b-qat-q4_0` | 0.625 | gsm8k 0.55, hrm8k-gsm8k 0.83, humaneval 0.68, kmmlu 0.56, mmlu-pro 0.21, tools-ko 0.92 |
| 71 | `quality-llamacpp-kr-solar-open-100b-q4km-nothink` | 0.614 | gsm8k 0.94, hrm8k-gsm8k 0.94, humaneval 0.54, kmmlu 0.50, mmlu-pro 0.76, tools-ko 0.00 |
| 72 | `ikllama-bonsai2-27b-ternary-q2_0` | 0.000 | gsm8k 0.00 |
| 73 | `colibri-bonsai2-27b-ternary-q2_0` | 0.000 | gsm8k 0.00, hrm8k-gsm8k 0.00 |
| 74 | `magnitude-bonsai2-27b-ternary-q2_0` | 0.000 | gsm8k 0.00, hrm8k-gsm8k 0.00, humaneval 0.00, kmmlu 0.00, mmlu-pro 0.00, tools-ko 0.00 |
| 75 | `quality-vllm-kr-exaone-4.5-33b-awq-nothink` | 0.000 | gsm8k 0.00, hrm8k-gsm8k 0.00, humaneval 0.00, kmmlu 0.00, mmlu-pro 0.00 |
