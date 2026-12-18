# 무인 실험 자동화 (2026-11-12)

GB10 한 대가 [실행 큐](../configs/queue.json)를 사람 개입 없이 순서대로 처리합니다. 이 문서는 모든 자동 실행 결과에 공통으로 적용되는 **실험 조건**과 **코드 구조**를 설명합니다. 실행별 세부 설정은 각 결과 폴더의 `manifest.json`에 있습니다.

## 구성

| 파일 (`automation/`) | 역할 |
|---|---|
| `tools/lab_runner.py` | 큐 실행기. 항목마다 디스크 확보 → 다운로드 → 서버 시작 → 측정 → 내보내기·로컬 커밋 → 서버 종료 → 파일 삭제 |
| `tools/lab_suite.py` | 측정 단계 계획·실행, manifest 생성, 결과 내보내기와 자동 README·로컬 커밋 |
| `tools/export_queue_public.py` | 실행기가 읽는 큐에서 사내 문자열을 치환해 `configs/queue.json`을 만듭니다. 치환 규칙은 저장소 밖 파일에서 읽습니다 |
| `tools/export_public.py` | 공개용 내보내기: 경로·호스트명·사설 IP 마스킹, 긴 프롬프트를 sha256+앞부분으로 축약, 단계별 요약표(`TABLE.md`) |
| `tools/make_manifest.py` | 장비 정보(메모리·OS·커널·드라이버·저장장치·여유 공간)와 항목 정보를 합친 manifest |
| `tools/gen_context_cases.py` | 긴 입력 검색 문제 생성기 (`results/_shared/prompts/ctx-*.jsonl`과 같은 결과) |
| `tools/vision_check.py` | 합성 이미지 3장의 정답 검사 (단색, 좌우 분할, 사각형 개수) |
| `tools/concurrency.py` | 4개 동시 클라이언트 결과 합산 |
| `tools/soak.sh` | 지속 부하 시험 (30분 시험에 사용) |
| `tools/swap_runner.sh` | 실행 중인 항목이 끝난 뒤 새 실행기로 교체 (측정 재실행 없음) |
| `tools/serve-default.sh`, `run-vllm.sh` | 큐가 끝난 뒤의 상시 서빙 (vLLM Qwen3.6, Tailscale 주소 전용) |
| `tools/admin-setup.sh` | 1회성 관리자 설정 (Wi-Fi 절전 끔, snap 갱신 시간대, apt 자동 설치·재부팅 끔) |
| `tools/run-experiment.sh`, `run-lab-suite.sh` | 자동화 이전 수동 측정에 쓴 스크립트 (기록 보존용) |
| `systemd/*.service`, `*.timer` | 사용자 systemd 단위 (linger로 부팅 시 실행) |

호스트 고유 값은 저장소에 넣지 않고 GB10의 로컬 파일에서 읽습니다.

| 로컬 파일 | 내용 |
|---|---|
| `~/llm/host.env` | `TS_IP=<Tailscale IP>` |
| `~/llm/redact-terms.txt` | 마스킹할 사용자 이름·호스트명 (한 줄에 하나) |
| `~/llm/vllm.env` | 상시 서빙 API 키 (권한 600) |
| `~/.config/gb10-lab/leak-patterns.txt` | 공개 반입 금지 문자열 (검사기 `check_public_leak.py`가 읽음) |
| `~/.config/gb10-lab/leak-redactions.txt` | 공개 스냅샷을 만들 때의 치환 규칙 (`regex<TAB>치환문`) |

## 측정 프로필

모든 요청은 `temperature 0`, 모델·엔진 기본 reasoning 설정, 동시 요청 1(동시성 단계 제외)입니다. 문제와 프롬프트는 저장소의 `prompts/`와 `results/_shared/prompts/`에 있습니다.

| 단계 | full | standard | slow | capacity |
|---|---|---|---|---|
| 출력 상한 단계 (throughput 프롬프트) | 1 / 16 / 64 / 256 | 1 / 16 / 64 / 256 | 1 / 16 / 64 | 1 / 16 / 64 |
| sanity 12문항 | 512 + 2048 예산 | 512 | 512 | 앞 4문항(`sanity-mini`), 512 |
| 긴 입력 검색 (출력 1024) | 항목의 `context` 목록 | 같음 | 같음 | 보통 512만 |
| 출력 속도 반복 | 256토큰 × 3 | 256토큰 × 3 | 256토큰 × 1 | 64토큰 × 1 |
| 4개 동시 요청 (각 2회, 256토큰) | O | O | - | - |
| 이미지 검사 | 항목의 `vision`이 참일 때 | 같음 | 같음 | 같음 |

- 긴 입력 라벨(512/2k/8k/32k/60k/120k)은 명목값입니다. 실제 입력은 라벨의 약 1.1~1.4배이고 결과표의 `prompt tok`에 실제 값이 있습니다.
- 각 ctx 파일의 3문항은 같은 레코드 목록을 공유하므로 2·3번째 요청은 캐시를 재사용할 수 있습니다. 결과표의 `TTFT cold` 열(엔진이 캐시 정보를 줄 때)이나 첫 문항을 첫 처리 값으로 봅니다.

## 형상 A — 긴 입력·짧은 출력 닫힌 루프 (`benchmarks/shape_a.py`)

위 프로필은 **짧은 입력에 출력 토큰만** 셉니다. 디코드 속도를 보는 형상입니다. 서빙 박스는 보통
**입력이 길고 출력이 짧아** 시간의 대부분을 prefill 에 쓰고, 용량도 tok/s 가 아니라 **시간당 호출 수**로
말합니다. 두 형상의 숫자는 상수배로 환산되지 않습니다 — 호출당 토큰 수가 다르기 때문입니다.
형상 A 는 그 다른 형상을 따로 잽니다.

```bash
python3 benchmarks/shape_a.py --base-url http://127.0.0.1:8000/v1 --model <별칭> \
    --output-dir <새 디렉터리> --sessions 8,16,32,64 --window-s 600
```

| 무엇 | 어떻게 |
|---|---|
| 입력 길이 | `--input-tokens`(기본 6,479)를 **서버가 돌려준 `usage.prompt_tokens` 에 맞춰 보정**합니다. 글자 수로 짐작하지 않고, 도달한 값과 탐침 기록을 결과에 남깁니다 |
| 출력 길이 | `--output-tokens`(기본 256) + `ignore_eos` — 모든 답이 정확히 그 길이입니다 |
| prefix 캐시 | **요청마다 고유 prefix.** 일부만 캐시에 맞는 측정은 엔진이 아니라 캐시를 재는 것이 됩니다. 요청별 `prompt_tokens` 를 남기므로 사후 확인이 됩니다 |
| 동시성 | 세션 N 개가 **각각 하나씩만** 물고 있는 닫힌 루프입니다. 한꺼번에 던지고 빠지기를 기다리는 것과 다른 측정입니다. admission 상한을 넘는 세션 수는 오류가 아니라 **큐잉을 재는 것**입니다 |
| 보고 단위 | **시간당 호출 수**가 주 지표, 총(입력+출력) tok/s 와 출력 전용 tok/s 를 나란히, TTFT·지연 p50/p95 를 함께 |
| 기계 상태 | 실행 내내 `nvidia-smi` 로 SM 클럭·전력·온도·드라이버 스로틀 사유를 5 초마다 적고(`--gpu-sample-s`), 세션 수마다 그 구간의 값을 요약에 붙입니다. 같은 설정의 네 실행이 322~791 호출/시간으로 갈린 뒤 넣었습니다 — 차이가 디코드에 있고 빠른 실행은 모델 적재도 빨랐는데, 기록이 없어 원인을 고를 수 없었습니다. 엔진 기동 로그에서 컴파일·CUDA 그래프·투기 디코딩·주기 처리량 줄만 추려 `shape-a-engine.json` 으로 함께 남깁니다 |
| 정상 상태 | 전체 평균과 별도로, **모든 세션이 쉬지 않고 물고 있던 구간**만 잘라 다시 집계합니다. 닫힌 루프는 올라가고 빠지는데 그 두 구간은 포화가 아니고, 호출이 길수록 비중이 커집니다 — 세션 수를 비교하는 자리가 바로 거기라 전체 평균만 보면 동시 사용이 늘수록 박스가 느려지는 것처럼 보입니다 |

요청 경로(SSE 처리 · TTFT · usage 추출 · 마스킹)는 `bench.py` 를 **가져다 씁니다**. 두 형상이 같은
클라이언트 코드로 측정돼야 비교가 성립합니다.

결과는 `<출력>/sessions-N/{results.jsonl,summary.json}` 과 전체 요약 `<출력>/shape-a-summary.json` 입니다.
프롬프트 전문은 남기지 않고 sha256 앞부분과 글자 수만 남깁니다 — 6,479 토큰짜리 본문을 요청마다
적으면 기록이 측정보다 커집니다.

## 시간 제한과 실패 처리

| 규칙 | 값 |
|---|---|
| 단계별 시간 제한 | 7,200초 (초과 시 그 단계만 `step_timeout`으로 기록하고 다음 단계 진행) |
| 소켓 무응답 제한 (bench.py) | 1,800초 |
| 서버 시작 대기 | 3,600초 기본, colibri 21,600초, 항목별 `start_timeout_s`로 변경 |
| 단계 전 서버 확인 | `/v1/models`가 응답하지 않으면 그 항목을 `server_down`으로 중단 |
| 자동 재시도 | `timeout`, `command_failed`, `server_down`, `server_exited`, `start_timeout`은 1회 재시도 (파일 유지). 그 밖의 실패와 두 번째 실패는 `failed`로 기록 |
| 엔진 미설치 | 그 항목을 건너뛰고 다음 항목 진행, 남은 항목이 모두 미설치 엔진이면 1시간마다 다시 확인 |
| 실패 기록 | 실패도 결과 폴더와 커밋으로 남김 (종류, 내용, 엔진 로그 끝부분) |

## 디스크와 파일 공유

- 시작 전 여유 공간이 `항목 크기 + 64 GiB`보다 작으면, 항목의 `may_evict`에 적힌 측정 완료 모델(Qwen3.8 IQ3_S)을 지우고, 그래도 부족하면 `storage_insufficient`로 실패 처리합니다.
- 측정이 끝나면 그 항목이 받은 파일을 지웁니다. HF 캐시는 저장소 폴더와 공용 `hub/blobs`의 실제 파일까지 지우며, 상시 서빙 모델(Qwen3.6 NVFP4)과 그 파일, 공용 폴더 자체는 삭제 대상에서 항상 제외합니다. docker(vLLM)가 root로 만든 파일은 같은 이미지 안에서 지웁니다.
- **큐에 같은 저장소를 쓸 항목(보류 아닌 것)이 남아 있으면 파일을 지우지 않습니다.** 실패하고 나가는 항목도 마찬가지입니다 — 2026-12-17 에 실패한 항목이 가중치를 지우고 나가는 바람에 다음 항목이 같은 66.6 GB 를 다시 받았습니다(주간 예산의 11%). 보류 항목은 세지 않습니다. 영영 안 돌 수도 있는데 그걸 위해 큰 파일을 쥐고 있으면 디스크가 막힙니다.
- `keep_for`에 적힌 엔진 중 하나라도 설치돼 있으면 파일을 남겨, 바로 뒤 항목이 같은 GGUF로 다른 엔진을 측정합니다. 이것이 [엔진 비교 세트](candidates.md#엔진-비교-세트-2026-11-12-추가)의 방식입니다.

## 엔진별 실행 방식

| 엔진 | 포트 | 실행 |
|---|---|---|
| vLLM v0.32.0 | 8001 | `docker run vllm/vllm-openai:v0.32.0 <repo> --served-model-name <id> <vllm_args>` |
| Strata v0.2.13 | 8080 | `strata launch <launch> --access local --restart --no-tui --yes` (다운로드 포함) |
| llama.cpp v0.9.0 | 8002 | `llama-server -m <첫 shard> -ngl 999 -fa on --jinja <llama_args>` (sm_121 CUDA 빌드) |
| ik_llama.cpp | 8003 | 같은 명령, ARM 빌드 옵션 `-DGGML_NATIVE=OFF -DGGML_ARCH_FLAGS=-march=armv8.6-a+dotprod+i8mm+bf16` (이슈 #2651; GB10의 gcc 13은 `-mcpu=native`로 dotprod를 켜지 않음) |
| InferSSD 0.1.4 | 8080 | `inferssd serve -m <HF 캐시의 첫 shard>` 또는 `-hf <repo>` |
| Prism ML llama.cpp 포크 (prism 브랜치) | 8006 | 3진 Bonsai용 `PTQ1_0`·`PQ2_0` 커널, `-DLLAMA_BUILD_UI=OFF -DLLAMA_USE_PREBUILT_UI=OFF`로 빌드(기본 빌드는 내려받은 웹 UI 자산이 기대 버전과 달라 실패, `LLAMA_BUILD_HTML=OFF`로는 해결되지 않음) |
| colibri | 8005 | `coli import <첫 shard>` → `coli build --gpu auto` → `coli serve --auto-tier <colibri_args>` |

모든 서버는 `127.0.0.1`에만 바인딩합니다. 항목 사이에는 모든 엔진과 상시 서빙 컨테이너를 멈춥니다.

## 결과 반영 흐름

1. GB10이 결과를 `results/<날짜>-<항목 ID>/`에 내보내고 `results/gb10-runs` 브랜치에 **로컬 커밋만** 합니다. 자동 README에는 표와 조건만 있고 해석은 없습니다.
2. 다른 컴퓨터에서 그 커밋을 가져와 해석을 붙이고 푸시한 뒤 PR을 엽니다. main 병합은 사람이 승인합니다.

## 운영 중 고친 문제 (2026-11-12)

| 문제 | 영향 | 조치 |
|---|---|---|
| 측정 후 파일이 지워지지 않음 (HF 캐시의 공용 blob 구조, 실행기 이전에 생긴 폴더) | 디스크 323 GB 낭비 | 항목이 받은 파일을 링크 끝까지 추적해 삭제, 수동 정리 |
| 공용 `hub/blobs`가 새 폴더로 잡힐 수 있는 구조 | 상시 서빙 모델 삭제 위험 (실제 피해 없음) | 공용 폴더와 보존 모델 파일을 삭제 대상에서 항상 제외 |
| HF 해시를 내용 저장소 이름으로 기록 | gpt-oss `artifact.sha256` 오기록 | 첫 링크 이름(LFS sha256)으로 기록, 정정 커밋 |
| docker가 만든 root 파일 | 삭제 중 권한 오류로 실행기 중단 가능 | 컨테이너 안에서 삭제, 오류가 나도 계속 진행 |
| reasoning 파서 누락 | Nemotron sanity 0/12 (정답이 생각 과정과 함께 content에 들어감) | `--reasoning-parser deepseek_r1`로 재측정 항목 추가, 생각 과정을 쓰는 한국 모델에 미리 적용 |
| manifest 엔진 버전 표에 InferSSD·ik_llama.cpp·colibri 누락 (2026-11-13) | 실행기가 `KeyError`로 죽고 systemd가 1분마다 재시작하는 반복이 02:48~08:10(약 5시간 반, 222회) 지속 | 표 보강, 예상 못한 예외는 그 항목만 `runner_error`로 실패 처리하고 다음 항목 진행 |
| ik_llama.cpp ARM 빌드 3회 실패 | ik_llama.cpp 항목 지연 | gcc 13이 Cortex-X925를 몰라 `-mcpu=native`가 dotprod를 켜지 않음, fp16 벡터 연산도 필요 → `-march=armv8.6-a+dotprod+i8mm+bf16+fp16`로 빌드 성공 (2026-11-13 09:2x) |
| ik_llama.cpp에서 `-fmoe` 옵션이 없어짐 (fused MoE 기본 켜짐) | ik Qwen3.6 항목이 `unknown argument`로 실패 | 큐의 ik 항목 4개에서 제거, 재측정 |
| colibri가 CPU 전용으로 빌드됨 (`coli build`는 Makefile 기본값 `CUDA=0`) | colibri Qwen3.6 항목이 `--gpu`에서 2회 실패 | `CUDA=1`과 강제 재빌드(`MAKEFLAGS=-B`)로 빌드, 항목 재대기 |
| 항목 종료 시 상태 파일 전체를 덮어씀 | 실행 중에 다른 항목 상태를 고쳐도 되돌아감 | 자기 항목만 병합 저장, `~/llm/queue-reset.txt`에 적은 항목은 다음 순번에서 재대기 |
| 결과 폴더의 `runs/`가 루트 `.gitignore`의 `runs/` 규칙에 걸려 한 번도 커밋되지 않음 | 공개 결과에 요청별 원본(results.jsonl, summary.json)이 없었음 | `!results/*/runs/` 예외 추가, 수동 5건·자동 10건의 원본 추가 (2026-11-13) |

### 재측정 요청 방법

GB10에서 `echo <항목 ID> >> ~/llm/queue-reset.txt`를 실행하면 실행기가 다음 순번에 그 항목의 기록을 지우고 다시 실행합니다. 설정을 바꿔 다시 재려면 큐에 새 ID로 항목을 추가하는 편이 이전 결과를 보존합니다.
| InferSSD(`-hf`)가 받은 파일이 HF 공용 저장소에 남아 삭제되지 않음 (2026-11-16) | DeepSeek Q8 약 470 GB가 남아 뒤 항목 12개가 `storage_insufficient`로 연쇄 실패 | Strata를 뺀 모든 엔진은 HF 저장소 파일까지 삭제, 12개 재대기 |
| Nemotron-3-Ultra 550B(llama.cpp `--cpu-moe`)가 시스템 메모리를 소진 (2026-11-15 18:19) | 커널 OOM, Tailscale 중계 통신 약 45분 끊김 (원격 접속 불가) | 실행기 서비스에 `MemoryMax=108G`, `MemorySwapMax=4G`: 큰 모델은 실행기 단위 안에서만 종료되고 OS·sshd·tailscaled는 유지 |
| llama.cpp v0.9.0 미지원·불일치 GGUF | Ling-3.0-flash(`ssm_f_a` 텐서), MiniMax-M3.1-Flash(텐서 수), Solar-Open2(`solar-open2`), A.X-K2(`axk2`) 로드 실패 | 실패로 기록, 미지원 구조는 제외 목록에 추가 |

## 다운로드 예산 (2026-11-16, 회사 네트워크 사용량 제한)

- 첫 4일간 약 3.3 TB를 받아 회사 네트워크 사용량 제한에 걸린 뒤 도입했습니다.
- **주당 600 GB 단일 예산**(초대형 모델 약 1개 분량, `configs/queue.json`의 `defaults.download_budget.weekly_bytes`). 2026-12-04에 500 GB에서 올렸습니다 — 500 GB에서는 남은 항목이 하나도 출발하지 못했습니다. 회사 네트워크 사용량 제한보다 높은 값이라 더 올리려면 네트워크 담당과 합의가 필요합니다. 기록은 GB10의 `~/llm/download-ledger.json`.
- 순서는 **①이미 받아 둔 파일을 쓰는 항목 → ②`priority`(기본 50, 작을수록 먼저) → ③납품 가능한 라이선스 → ④가장 작은 다운로드** 입니다. ①때문에 같은 GGUF를 쓰는 엔진 묶음이 끊기지 않고 이어집니다. ②는 2026-12-08 엔진 전개 백필이 들어오면서 생겼습니다 — 크기만으로는 "일주일치 예산을 먹는 초대형 파일"과 "이미 납품 후보인 19 GB 파일"의 순서를 정할 수 없습니다.
- 600 GB보다 큰 항목은 그 주에 다른 다운로드가 없을 때만 시작합니다. 받을 수 있는 항목이 없으면 6시간마다 다시 확인합니다.
- 일부만 받은 파일(예상 크기의 95% 미만)은 받아 둔 것으로 보지 않습니다.

### 2026-11-16 오후 사건

| 문제 | 영향 | 조치 |
|---|---|---|
| `swap_runner.sh`가 상태 파일에 남은 오래된 `running` 항목(멈춘 Muse 다운로드)을 기다림 | 실행기가 오전 코드로 계속 동작해 조건 비교 8개가 **품질 평가 없이** 끝남 | 가장 최근 시작한 `running` 항목을 기다리도록 수정, 8개 재측정 |
| 새 llama.cpp를 `llama.cpp-new`에서 빌드 후 폴더 이름 변경 | 실행 파일의 RUNPATH가 옛 경로를 가리켜 `libllama-server-impl.so`를 찾지 못함 → Ling 실패 | `llama.cpp-new` → `llama.cpp` 링크, 교체 스크립트에 반영, Ling 재대기 |
| 느린 회사 네트워크(약 1 MB/s)에서 다운로드 48시간 제한 | 500 GB 모델은 약 6일 걸려 시간 초과 후 실패 처리될 상황 | 다운로드 제한 14일, 다운로드 실패는 별도 횟수(최대 6회)로 이어받기 재시도 |
| 재시도마다 예산 장부에 같은 모델이 다시 기록 | 예산이 빨리 소진되고 재시도가 막힐 상황 | 저장소별 주 1회만 기록, 이미 기록된 저장소는 추가 예산 없이 이어받기 |

## 나중 실험 (`deferred`, 2026-11-17)

큐 항목에 `"deferred": true`를 붙이면 일반 항목이 모두 끝났거나, 남은 일반 항목이 다운로드 예산·엔진 미설치로 지금 실행할 수 없을 때만 실행합니다. GB10이 예산 대기로 쉬는 시간을 후속 실험에 씁니다. 관련 GitHub 이슈 번호는 항목의 `issue` 필드에 적습니다 (예: #14 Qwen3.8-Flash-Next 속도 개선).

- 2026-11-21: 큐 항목에 `"hold": "이유"`를 넣으면 runner가 그 항목을 고르지 않습니다(엔진 업데이트 대기 등). 필드를 지우면 다음 선택부터 실행 대상이 됩니다.

- 2026-11-23: Wi-Fi가 14시간 끊긴 채 다시 붙지 않은 사건(11-22~23, 재부팅은 없음). 절전 꺼짐과 자동 재연결 무제한 설정은 이미 돼 있었습니다. 그래서 `automation/netwatch/` watchdog을 root timer로 추가했습니다. 1분마다 게이트웨이나 1.1.1.1로 ping하고, 끊긴 상태가 이어지면 3분에 프로필 재연결, 6분에 Wi-Fi 끄고 켜기, 9분에 NetworkManager 재시작 순서로 단계를 올립니다. LAN은 되는데 Tailscale이 꺼져 있으면 tailscaled를 재시작합니다. 설치: `sudo bash ~/llm/netwatch/install.sh`, 로그: `journalctl -t net-watchdog`.

- 2026-11-24: **같은 측정을 반복하던 사고.** `keep_for`에 `vllm`처럼 실행 파일 경로가 없는 엔진을 적으면 정리 단계에서 `ENGINE_BINARIES[name]`이 KeyError를 냈습니다. 결과는 이미 커밋된 뒤라 측정은 멀쩡했지만 완료 기록이 저장되지 않아, runner가 같은 항목을 처음부터 다시 돌렸습니다(`vllm-qwen38-27b-nvfp4-mtp-refpin` 3회, 약 12시간 낭비). 고침: 실행 파일 경로가 없는 엔진(도커로 도는 vLLM)은 항상 사용 가능한 것으로 봅니다. 교훈: `keep_for` 값은 `ENGINE_BINARIES`에 있는 이름만 쓰거나, 없으면 항상 참으로 처리해야 합니다.

- 2026-11-25: **라이선스 우선순위 적용.** 큐 항목마다 `license_class`(`free`/`conditional`/`non_commercial`/`unknown`)를 두고, runner가 ① 이미 받아둔 파일 ② 라이선스 등급 ③ 다운로드 크기 순으로 다음 항목을 고릅니다. 납품 가능한 모델을 먼저 측정하고, 상업적 사용이 불가한 모델(EXAONE 4.5)은 맨 뒤로 밉니다. 등급 부여는 `automation/tools/tag_licenses.py`, 근거와 URL은 `docs/licenses.md`입니다.

- 2026-11-26: **엔진 빌드가 측정과 CPU를 다투던 문제.** llama.cpp 빌드(`-j 10`)를 측정 중에 돌렸더니 부하가 8.9까지 올라, 같은 시간에 측정 중이던 `nariq-qwen38-27b-3.0bpw`의 속도 수치가 왜곡될 수 있었습니다. 빌드 스크립트를 `nice -n 19`와 `-j 8`로 바꿔 측정이 CPU를 먼저 쓰게 했습니다. 영향을 받은 항목은 빌드가 끝난 뒤 다시 측정합니다. **앞으로 엔진 빌드는 측정 속도에 영향을 주므로, 빌드 중에 끝난 속도 수치는 신뢰하지 않습니다.**

- 2026-11-30: **네트워크 3일 단절이 큐를 태운 사고.** 11-26 20:42부터 11-30까지 GB10이 끊겼는데, runner는 그동안 **16개 항목을 다운로드 실패로 처리**했습니다(각 6회 재시도를 7분 만에 소진). 게다가 **실패한 다운로드가 주간 예산을 차감**해(478/500 GB) 복구 뒤에도 측정이 "예산 대기"로 멈췄습니다. 고침 셋: ① 예산은 바이트가 실제로 도착한 뒤에만 차감합니다 ② 다운로드 실패 시 `huggingface.co` 응답을 확인해, 망이 죽어 있으면 `network_down`으로 분류하고 30분 쉬며 **재시도 횟수를 쓰지 않습니다** ③ 사고로 실패한 16개를 재측정 예약하고 예산을 환불했습니다(478 → 66 GB). **교훈: 외부 장애가 큐 항목을 영구 실패로 만들면 안 됩니다.**

- 2026-12-01: **서버가 거부하는 요청 필드.** DiffusionGemma(확산 방식)는 vLLM에서 `temperature`·`min_p`·`seed`·`min_tokens`·`logit_bias`·`bad_words`·`allowed_token_ids`를 보내면 **HTTP 400**을 돌려줍니다. 우리 도구가 이 값들을 기본으로 보내서 **전 문항 무응답(품질 0.000)인데도 '완료'로 기록**됐습니다. 항목에 `omit_params`를 적으면 해당 필드를 빼도록 `bench.py`·`quality_eval.py`·`lab_suite.py`를 고쳤고, 무효 결과 2건을 표시한 뒤 재측정을 걸었습니다. **교훈: 품질이 0.000이면 모델이 못 푼 것이 아니라 요청이 거부됐는지 먼저 확인합니다.**

- 2026-12-04: **capacity 25개를 `deferred` 로 내렸다.** 남은 전송량 6.23 TB 중 2.84 TB(46%)가
  capacity 등급인데, 이 등급은 납품 후보가 아니라 "전문가 가중치를 SSD 에서 읽어도 돌기는
  하는가"를 보는 한계 측정이다. 서비스 결정에 기여하지 않으면서 주간 500 GB 예산의 절반을
  먹고 있었다. 내린 뒤 정규(서비스 후보) 전송량은 109개 항목 3.27 TB 로, 예산 변경 없이
  약 12.5주 → 6.5주가 됐다. `hold` 가 아니라 `deferred` 를 쓴 이유는 영구 제외가 아니라
  **정규 항목이 하나도 못 돌 때 남는 예산으로 알아서 돌게** 하기 위해서다.

  가장 큰 넷(Kimi K3 579 GB, Qwen3.8-2.4T 508 GB, DeepSeek-V4.1-Flash 505 GB,
  Muse-Spark 505 GB)은 어차피 현재 디스크 여유 440 GB 에 들어가지 않아, 예산과 무관하게
  다른 모델을 거의 다 지워야 받을 수 있다.

- 2026-12-04: **주간 다운로드 예산을 500 GB → 600 GB 로 올렸다.** 회사 네트워크 상한을
  의도적으로 넘는 결정이고, 사용자 판단이다. 근거는 러너 코드를 그대로 불러 시뮬레이션한
  결과다. 장부 사용량이 561.8 GB 라 500 GB 에서는 **실행 가능한 항목이 0개**였고, 600 GB 는
  정확히 하나(`llamacpp-qwen4-35b-udq4kxl`, 36.2 GB)를 푼다. 누적 598.0 GB 로 여유가 2 GB 밖에
  남지 않으므로, 그 다음 항목은 12-07~08 에 장부가 만료되며 창이 굴러갈 때까지 기다린다.

  참고로 700 GB 면 3개가 연달아 돈다(Qwen4 36.2 + Solar-Open-100B 62.3 + EXAONE 22.8
  = 121.3 GB). 더 올리기 전에 네트워크 담당과 합의할 것.

  시뮬레이션 방법: `lab_runner` 를 import 해 `engine_ready` / `download_allowed` /
  `order_key` 를 실제 큐·장부에 그대로 적용한다. 추정하지 말고 이 방법을 쓸 것.

- 2026-12-04: **colibri 가 분할 GGUF 를 1조각만 읽던 버그를 고쳤다.** `coli import` 가 건네받은
  경로를 해소해 기록하는데 HF 스냅샷은 내용 해시 blob 으로 해소되므로, 조각 번호가 사라져
  나머지 조각을 찾지 못한다. 조각들을 제 이름으로 하드링크한 폴더에서 import 하도록 했다
  (`staged_shards()`, 같은 파일시스템이라 추가 용량 0). 시험으로 `parts: 1 → 3` 을 확인한 뒤
  패치했다. 아울러 `if not model_dir.exists()` 가드를 `colibri_import_done()` 으로 바꿨다 —
  망가진 import 결과가 남아 있으면 영원히 재사용됐다. 자세한 내용은
  [benchmark-survey.md](benchmark-survey.md) 의 "실패 22건 분류".

- 재시도 방법: `~/llm/queue-reset.txt` 에 항목 id 를 한 줄에 하나씩 쓰면, runner 가 다음 루프
  처음에 그 항목의 완료 기록을 지우고 파일을 삭제한다(`apply_resets`). 코드를 고친 경우에는
  `systemctl --user restart lab-runner` 까지 해야 새 코드가 올라간다.

- 2026-12-04: **vLLM 컨테이너 로그를 `logs/<id>.server.log` 에 통째로 남긴다.** `docker run -d`
  직후 `docker logs -f --timestamps` 를 띄운다(컨테이너가 멈추면 알아서 끝난다). 그 전에는
  `engine_log_tail` 이 `docker logs --tail 400` 만 봤는데 vLLM 은 진짜 원인을 그보다 앞에 찍어
  실패 2건의 원인 줄이 잘려나갔고, 다음 항목의 `docker rm -f` 가 컨테이너와 함께 로그를 지웠다.
  `engine_log_tail` 도 이제 그 파일 전체를 훑는다.
