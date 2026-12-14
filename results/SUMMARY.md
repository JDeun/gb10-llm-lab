# 결과 요약표 (자동 생성)

`python3 automation/tools/make_summary.py` 가 각 결과 폴더의 `runs/` 에서 계산합니다. 손으로 고치지 마십시오 -- 다음 생성에서 지워집니다.

단일 속도는 엔진이 decode 속도를 주면 그 값, 아니면 요청 전체 기준(e2e)입니다. 이미지 검사는 이 하네스 밖에서 돌아 결과 폴더의 README 에만 남으므로 `-` 는 "검사 안 함"이지 "실패"가 아닙니다. 해석과 한계는 각 결과의 README 와 [automation.md](../docs/automation.md) 를 보십시오. 측정 전에 실패해 `runs/` 가 없는 항목은 표에 나오지 않습니다(2026-12-07 기준 155개 중 59개).

첫 열은 날짜까지 붙은 폴더 이름 그대로입니다. 같은 항목을 여러 날 다시 잰 것이 8건 있어 (`nariq-qwen38-27b-*`, `sweep-strata-qwen38fn-iq3s-dflash2`) 날짜를 떼면 구분되지 않습니다.

| 결과 폴더 | 엔진 | sanity 512 (2048) | 단일 tok/s (중앙값) | 4동시 합계 tok/s | 이미지 | 3/3 통과한 최대 입력 |
|---|---|---|---|---|---|---|
| `2026-11-12-stage0-1-pilot` | - | - | - | - | - | - |
| `2026-11-12-strata-deepseek-v41-flash-200bpw` | strata | 12/12 | 15.3 | 19 | 3/3 | 67K |
| `2026-11-12-strata-qwen38fn-iq3s-128k` | Strata | - | 49.7 | - | - | 82K |
| `2026-11-12-strata-qwen38fn-iq3s-64k` | Strata | 12/12 (12/12@2048) | 53.4 | 81 | - | 45K |
| `2026-11-12-strata-qwen38fn-iq3s-64k-vision` | Strata | 12/12 | 53.4 | - | 3/3 | - |
| `2026-11-12-vllm-gpt-oss-120b` | vllm | 12/12 (12/12@2048) | 35.1 | 126 | - | 9K |
| `2026-11-12-vllm-nemotron3-super-120b-nvfp4` | vllm | 0/12 (0/12@2048) | 15.8 | 44 | - | - |
| `2026-11-12-vllm-nemotron3-super-120b-nvfp4-reasoning-parser` | vllm | 12/12 (12/12@2048) | 15.7 | 43 | - | 11K |
| `2026-11-12-vllm-qwen36-35b-a3b-nvfp4` | vLLM | 12/12 (12/12@2048) | 114.5 | 270 | 3/3 | 164K |
| `2026-11-12-vllm-qwen38-27b-fp8` | vllm | 12/12 (12/12@2048) | 8.0 | 31 | 3/3 | 82K |
| `2026-11-13-colibri-qwen36-35b-udq4kxl` | colibri | 11/12 | 29.1 | 35 | - | 45K |
| `2026-11-13-ikllama-qwen36-35b-udq4kxl` | ikllama | 10/12 | 66.7 | 66 | - | 45K |
| `2026-11-13-inferssd-qwen36-35b-udq4kxl` | inferssd | 10/12 | 25.9 | 26 | - | 3K |
| `2026-11-13-inferssd-qwen36-35b-udq4kxl-ctx64k` | inferssd | 10/12 | - | - | - | 11K |
| `2026-11-13-llamacpp-kr-solar-open-100b-q4km` | llamacpp | 0/12 | 23.9 | - | - | - |
| `2026-11-13-llamacpp-qwen36-35b-udq4kxl` | llamacpp | 10/12 | 64.0 | 152 | - | 11K |
| `2026-11-13-llamacpp-qwen36-35b-udq4kxl-ctx64k` | llamacpp | 10/12 | 65.9 | 152 | - | 45K |
| `2026-11-13-vllm-gemma4-26b-a4b` | vllm | 11/12 (11/12@2048) | 24.3 | 91 | 3/3 | 83K |
| `2026-11-13-vllm-kr-exaone-4.5-33b-awq` | vllm | 6/12 (11/12@2048) | 12.5 | 50 | 0/3 | 44K |
| `2026-11-13-vllm-kr-exaone-4.5-33b-awq-vision4k` | vllm | - | 12.4 | - | 1/3 | 1K |
| `2026-11-13-vllm-kr-hyperclovax-seed-think-32b-transformers-64k` | vllm | 10/12 (10/12@2048) | 3.7 | 14 | 3/3 | 3K |
| `2026-11-13-vllm-ornith-1.0-35b` | vllm | 0/12 (0/12@2048) | 30.3 | 105 | - | - |
| `2026-11-13-vllm-ornith-1.0-35b-reasoning-parser` | vllm | 9/12 (12/12@2048) | 30.2 | 104 | - | 82K |
| `2026-11-13-vllm-qwen36-27b-fp8` | vllm | 10/12 (12/12@2048) | 8.0 | 31 | 3/3 | 82K |
| `2026-11-14-ikllama-glm53-flash-udq2kxl` | ikllama | 12/12 | 6.6 | - | - | 9K |
| `2026-11-14-llamacpp-glm53-flash-udq2kxl` | llamacpp | 12/12 | 3.8 | - | - | 9K |
| `2026-11-14-strata-deepseek-v41-flash-225bpw` | strata | 12/12 | 10.7 | 11 | 3/3 | 67K |
| `2026-11-14-vllm-mistral-medium-3.5-128b-nvfp4` | vllm | 11/12 | 2.5 | - | - | 11K |
| `2026-11-15-inferssd-deepseek-v41-flash-q8` | inferssd | 12/12 | 8.0 | - | - | 2K |
| `2026-11-16-sweep-strata-qwen38fn-iq3s-dflash2` | strata | 12/12 | 50.1 | 49 | - | - |
| `2026-11-16-sweep-strata-qwen38fn-iq3s-kvq4` | strata | 12/12 | 53.8 | 79 | - | - |
| `2026-11-16-sweep-strata-qwen38fn-iq3s-parallel4` | strata | 12/12 | 49.1 | 75 | - | - |
| `2026-11-16-sweep-strata-qwen38fn-iq3s-quality` | strata | 12/12 | 49.9 | 77 | - | - |
| `2026-11-16-sweep-vllm-qwen36-kvauto` | vllm | 10/12 | 109.4 | 273 | - | - |
| `2026-11-16-sweep-vllm-qwen36-mtp-conc16` | vllm | 11/12 | 114.2 | 266 | - | - |
| `2026-11-16-sweep-vllm-qwen36-nomtp-conc16` | vllm | 10/12 | 75.6 | 199 | - | - |
| `2026-11-16-sweep-vllm-qwen36-nothink` | vllm | 12/12 | 95.9 | 239 | - | - |
| `2026-11-17-ikllama-gemma4-26b-udq4kxl` | ikllama | 12/12 | 54.4 | 54 | - | 45K |
| `2026-11-17-llamacpp-gemma4-26b-udq4kxl` | llamacpp | 12/12 | 54.4 | 129 | - | 45K |
| `2026-11-17-quality-vllm-kr-exaone-4.5-33b-awq` | vllm | - | - | - | - | - |
| `2026-11-17-quality-vllm-qwen38-27b-fp8` | vllm | - | - | - | - | - |
| `2026-11-17-strata-qwen36-35b-udq4kxl` | strata | 9/12 | 65.5 | 152 | - | 45K |
| `2026-11-17-sweep-strata-qwen38fn-iq3s-dflash2` | strata | 12/12 | 49.7 | 47 | - | - |
| `2026-11-17-sweep-vllm-qwen36-think-budget16k` | vllm | - | - | - | - | - |
| `2026-11-18-quality-llamacpp-kr-solar-open-100b-q4km-nothink` | llamacpp | 0/12 | 24.3 | 61 | - | - |
| `2026-11-18-quality-vllm-gemma4-26b-a4b` | vllm | - | - | - | - | - |
| `2026-11-18-quality-vllm-qwen36-27b-fp8` | vllm | - | - | - | - | - |
| `2026-11-19-ikllama-gpt-oss-120b-mxfp4` | ikllama | 12/12 | 56.2 | 56 | - | 9K |
| `2026-11-19-issue14-strata-qwen38fn-iq3s-ctx32k-kvq4` | strata | 12/12 | 54.0 | 81 | - | 11K |
| `2026-11-19-issue14-strata-qwen38fn-iq3s-tune-quick` | strata | 12/12 | 50.8 | 77 | - | 11K |
| `2026-11-19-issue14-strata-qwen38fn-iq3s-tune-thorough` | strata | 12/12 | 47.6 | 68 | - | 11K |
| `2026-11-19-llamacpp-gpt-oss-120b-mxfp4` | llamacpp | 12/12 | 55.2 | 106 | - | 9K |
| `2026-11-19-quality-vllm-gpt-oss-120b` | vllm | - | - | - | - | - |
| `2026-11-20-llamacpp-bonsai2-27b-ternary-q2_0` | llamacpp | 12/12 | 26.6 | 79 | - | 45K |
| `2026-11-21-confirm-strata-qwen38fn-iq3s-ctx32k-kvq4` | strata | - | 54.3 | 83 | - | 11K |
| `2026-11-21-llamacpp-bonsai2-27b-ternary-q2_0-effort-medium` | llamacpp | - | - | - | - | - |
| `2026-11-21-prism-bonsai2-27b-ternary-pq2_0` | prism | 12/12 | 27.3 | 79 | - | 45K |
| `2026-11-21-prism-bonsai2-27b-ternary-ptq1_0` | prism | 12/12 | 32.8 | 87 | - | 45K |
| `2026-11-22-confirm-vllm-qwen36-nothink` | vllm | - | 95.2 | 238 | - | 45K |
| `2026-11-23-llamacpp-inkling2mini-udq4kxl` | llamacpp | 12/12 | 36.9 | 75 | - | 40K |
| `2026-11-23-quality-vllm-kr-hyperclovax-seed-think-32b-transformers-64k` | vllm | - | - | - | - | - |
| `2026-11-24-nariq-qwen38-27b-2.0bpw` | nariq | 12/12 | 19.3 | 60 | - | 45K |
| `2026-11-24-quality-prism-bonsai2-27b-ternary-ptq1_0-effort-medium` | prism | - | - | - | - | - |
| `2026-11-24-quality-prism-bonsai2-27b-ternary-ptq1_0-nothink` | prism | - | - | - | - | - |
| `2026-11-24-vllm-qwen38-27b-nvfp4-mtp-nothink-matched` | vllm | 12/12 | 15.9 | 60 | - | - |
| `2026-11-24-vllm-qwen38-27b-nvfp4-mtp-refpin` | vllm | 12/12 | 16.6 | 62 | - | 82K |
| `2026-11-25-nariq-qwen38-27b-2.5bpw` | nariq | 12/12 | 19.3 | 60 | - | 45K |
| `2026-11-25-nariq-qwen38-27b-3.0bpw` | nariq | 12/12 | 19.1 | 60 | - | 45K |
| `2026-11-25-quality-llamacpp-bonsai2-27b-ternary-q2_0-nothink` | llamacpp | - | - | - | - | - |
| `2026-11-25-quality-nariq-qwen38-27b-2.0bpw-rest` | nariq | - | - | - | - | - |
| `2026-11-26-nariq-qwen38-27b-3.0bpw` | nariq | 12/12 | 14.8 | 49 | - | 82K |
| `2026-11-26-quality-llamacpp-gemma4-26b-nothink` | llamacpp | - | - | - | - | - |
| `2026-11-26-quality-llamacpp-inkling2mini-effort00` | llamacpp | - | - | - | - | - |
| `2026-11-27-nariq-qwen38-27b-2.5bpw` | nariq | 12/12 | 19.3 | 60 | - | 45K |
| `2026-11-27-nariq-qwen38-27b-3.0bpw` | nariq | 12/12 | 14.8 | 49 | - | 82K |
| `2026-11-30-nariq-qwen38-27b-2.5bpw` | nariq | 12/12 | 17.7 | 50 | - | 45K |
| `2026-11-30-quality-llamacpp-inkling2mini-rest` | llamacpp | - | - | - | - | - |
| `2026-12-01-ikllama-gemma4-31b-qat-q4_0` | ikllama | 11/12 | 11.4 | 11 | - | 45K |
| `2026-12-01-llamacpp-gemma4-31b-qat-q4_0` | llamacpp | 11/12 | 12.0 | 43 | - | 45K |
| `2026-12-01-llamacpp-raon1-mini-preview-q4km` | llamacpp | 12/12 | 47.8 | 121 | - | 37K |
| `2026-12-01-quality-llamacpp-inkling2mini-effort05` | llamacpp | - | - | - | - | - |
| `2026-12-01-quality-vllm-diffusiongemma-26b-nvfp4-nothink` | vllm | - | - | - | - | - |
| `2026-12-01-vllm-diffusiongemma-26b-nvfp4` | vllm | 0/12 (0/12@2048) | 139.5 | 148 | 0/3 | - |
| `2026-12-01-vllm-inkling2mini-nvfp4` | vllm | 0/12 (0/12@2048) | 36.9 | 86 | 0/3 | - |
| `2026-12-02-magnitude-qwen36-35b-udq4kxl` | magnitude | 11/12 | 68.5 | 176 | - | 82K |
| `2026-12-02-quality-llamacpp-raon1-mini-preview-effort-medium` | llamacpp | - | - | - | - | - |
| `2026-12-02-quality-llamacpp-raon1-mini-preview-nothink` | llamacpp | - | - | - | - | - |
| `2026-12-02-quality-vllm-ornith-1.0-35b-reasoning-parser` | vllm | - | - | - | - | - |
| `2026-12-02-quality-vllm-qwen36-27b-fp8-nothink` | vllm | - | - | - | - | - |
| `2026-12-02-vllm-gemma4-31b-qat-w4a16` | vllm | 11/12 (11/12@2048) | 10.7 | 42 | 3/3 | 45K |
| `2026-12-02-vllm-qwen38-27b-qad-mtp-refpin` | vllm | 12/12 | 10.3 | 36 | - | 82K |
| `2026-12-03-ikllama-qwen38fn-iq4xs` | ikllama | 12/12 | 38.1 | 38 | - | 45K |
| `2026-12-03-llamacpp-qwen38fn-iq4xs` | llamacpp | 12/12 | 36.5 | 82 | - | 45K |
| `2026-12-03-vllm-qwen38-27b-qad-mtp-nothink-matched` | vllm | 11/12 | 10.2 | 37 | - | - |
| `2026-12-04-llamacpp-qwen4-35b-udq4kxl` | llamacpp | 12/12 | 51.9 | 132 | - | 82K |
| `2026-12-04-magnitude-qwen38fn-iq4xs` | magnitude | 12/12 | 40.4 | - | - | 45K |
| `2026-12-08-ikllama-bonsai2-27b-ternary-q2_0` | ikllama | 0/12 | 25.6 | 26 | - | - |
| `2026-12-08-magnitude-qwen4-35b-udq4kxl` | magnitude | 12/12 | 59.8 | 145 | - | 82K |
| `2026-12-08-quality-llamacpp-qwen4-35b-udq4kxl-nothink` | llamacpp | - | - | - | - | - |
| `2026-12-08-quality-llamacpp-qwen4-35b-udq4kxl-think32k` | llamacpp | - | - | - | - | - |
| `2026-12-09-colibri-bonsai2-27b-ternary-q2_0` | colibri | 0/12 | 22.6 | 22 | - | - |
| `2026-12-09-ikllama-gemma4-26b-qat-q4_0` | ikllama | 12/12 | 74.1 | 74 | - | 45K |
| `2026-12-09-magnitude-bonsai2-27b-ternary-q2_0` | magnitude | 0/12 | 27.6 | 88 | - | - |
| `2026-12-10-ikllama-ling-3.0-flash-q4km` | ikllama | 12/12 | 50.1 | 49 | - | 11K |
| `2026-12-10-ikllama-raon1-mini-preview-q4km` | ikllama | 12/12 | 34.1 | 34 | - | 9K |
| `2026-12-10-llamacpp-gemma4-26b-qat-q4_0` | llamacpp | 12/12 | 71.9 | 178 | - | 45K |
| `2026-12-10-llamacpp-qwen38fn-gsqrco-iq3s` | llamacpp | 12/12 | 32.8 | 82 | - | 45K |
| `2026-12-10-magnitude-inkling2mini-udq4kxl` | magnitude | 12/12 | 40.7 | 102 | - | 72K |
| `2026-12-11-colibri-qwen38fn-gsqrco-iq3s` | colibri | 12/12 | 16.0 | 16 | - | 45K |
| `2026-12-11-magnitude-qwen38fn-gsqrco-iq3s` | magnitude | 12/12 | 34.5 | 96 | - | 82K |
| `2026-12-11-quality-ikllama-glm53-flash-udq2kxl` | ikllama | - | - | - | - | - |
| `2026-12-12-quality-vllm-kr-exaone-4.5-33b-awq-nothink` | vllm | - | - | - | - | - |
