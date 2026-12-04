# 표준 벤치마크 도입 조사 (2026-12-03)

자작 평가 세트를 표준 벤치마크로 바꾸기 위한 조사 기록이다. 저장소 메타데이터와 README 는
2026-12-03 에 직접 조회했다.

## 왜 바꾸는가

1. **자작 세트는 비교 불가능하다.** `tools-ko` 12문항은 결선 12조합 전원이 12/12 를 받았다.
   문항이 쉬웠다는 뜻이고, 이 숫자로는 아무것도 못 고른다.
2. **공개 수치와 나란히 놓을 수 없다.** 우리 KMMLU 0.71 이 표준 lm-eval-harness 로는 0.56 이다.
   채점 방식이 달라서인데, 표준 하네스를 쓰면 이 간극 자체가 사라진다.
3. **객관 세트가 천장에 붙었다.** HumanEval 0.957~0.982, GSM8K 0.95~0.967 로 변별력이 없다.

## 채택

### 1. lm-evaluation-harness — 한 번에 가장 많이 덮는다

| | |
|---|---|
| 라이선스 | MIT |
| 상태 | 2026-11-04 갱신 · 14,572 ⭐ |
| 연결 | `--model local-chat-completions --model_args base_url=http://127.0.0.1:8000/v1/...` |

227개 태스크 중 우리에게 필요한 것이 이미 들어 있다.

| 태스크 | 쓰임 |
|---|---|
| `ifeval` | 지시 준수 (프로그램 검증) |
| `ruler` | 긴 문맥 13개 과제 |
| `kmmlu` (default/hard/direct/cot_hard) | 한국어 지식 — 현재 자작 채점 대체 |
| `haerae` | 한국어 고유 지식 5개 서브태스크 |
| `click` · `kobest` · `kormedmcqa` | 한국어 추가 |
| `mmlu_pro` · `gsm8k` · `humaneval` | 현재 쓰는 것과 동일, 표준 채점 |

**RULER 설정.** 토크나이저가 필요하고, 기본 길이는 4096 이다. 길이는
`--metadata='{"max_seq_lengths":[4096,8192,32768,65536]}'` 로 지정한다. 우리 context 단계
(512 / 2k / 8k / 32k / 60k)와 그대로 맞물린다.

> **측정 완료 (2026-12-04): loglikelihood 는 vLLM 에서만 된다.** 아래 "엔진별 채점 방식"
> 참조. `local-chat-completions` 는 `generate_until` 만 지원한다. 객관식을 loglikelihood 로
> 채점하려면 `/v1/completions` 를 쓰는 `local-completions` 가 필요한데, 시험한 네 엔진 중
> vLLM 만 된다.

### 2. BFCL (Berkeley Function Calling Leaderboard) — `tools-ko` 대체

| | |
|---|---|
| 라이선스 | Apache-2.0 |
| 상태 | 2026-10-17 갱신 · 13,090 ⭐ |
| 설치 | `pip install bfcl-eval` (PyPI 의 무관한 `bfcl` 패키지와 혼동 주의) |
| 연결 | `bfcl generate --skip-server-setup` — 이미 떠 있는 OpenAI 호환 서버에 붙는다 |

쓸 카테고리:

- `multi_turn_base` · `multi_turn_miss_func` · `multi_turn_miss_param` · `multi_turn_long_context`
  — 멀티턴·멀티스텝. **여기가 핵심이다.**
- `simple_*` · `parallel` · `multiple` · `irrelevance` — 단발 정확도
- `live_*` — 사용자 기여 문항

**제외할 카테고리:**

- `web_search*` — SerpAPI(외부 유료 서비스) 키가 필요하다.
- `memory_vector` — 벡터 DB 백엔드가 필요하다. 설치 비용 확인 전까지 보류.

채점은 AST 매칭 + 실행 검증이라 심판이 필요 없다. 다만 한 2026년 논문은 BFCL 이
*장기 행동이 아니라 호출 구조의 정밀도를 주로 측정한다*고 지적한다. 그래서 멀티턴 과제 완수는
아래 τ-bench 가 따로 필요하다.

### 3. τ-bench 2.0 (`tau2-bench`) — 한국어 에이전트 평가

| | |
|---|---|
| 라이선스 | MIT |
| 상태 | **2026-12-01 갱신** · 2,565 ⭐ |
| 요구 | Python ≥3.12 <3.14 · `uv` · LiteLLM |

**한국어 팩이 있다.** `--language` 로 영어·스페인어·포르투갈어·힌디어·중국어·**한국어**를 고른다.
각 팩이 과제·데이터베이스·발신자 페르소나를 전부 현지화한다. 도메인은 airline · retail ·
telecom 이고 언어마다 도메인당 50문항이 고정돼 있다.

LiteLLM 기반이라 `--agent-llm`(평가 대상)과 `--user-llm`(사용자 시뮬레이터)을 우리 로컬
엔드포인트로 돌릴 수 있다.

> **비싸다.** 사용자 시뮬레이터가 LLM 이라 호출이 배로 들고, 실행 편차가 커서 논문들이
> avg@4(4회 평균)를 쓴다. 12조합 × 4회는 감당이 안 된다. **상위 3~4개 조합에만 2단계로
> 돌린다.**
>
> 또한 2026년 논문 중에는 *LLM 이 연기한 사용자는 실제 사용자의 신뢰할 만한 대리가 아니다*
> 라고 반박하는 것이 있다. 결과를 절대적으로 읽지 않는다.

구버전 `sierra-research/tau-bench` 는 2026-03-18 이후 멈췄다. 2.0 을 쓴다.

### 4. Terminal-Bench — 채택했다가 **GB10 에서 못 돌린다는 것을 확인**했다 (2026-12-04)

| | |
|---|---|
| 라이선스 | Apache-2.0 |
| 상태 | 2026-12-02 갱신 · 1,179 ⭐ (실행기 Harbor 는 2026-12-03 · 7,679 ⭐) |
| 과제 수 | **66개** (설치해서 직접 셈. 조사 때 66 과 74 로 갈렸던 것) |
| 결론 | **GB10 단독으로는 쓸 수 없다.** 아래 참조 |

왜 넣으려 했는가는 그대로 유효하다. BFCL 은 함수 호출 구조의 정밀도를, τ-bench 는 대화형 과제
완수를 잰다. **실제 셸에서 여러 단계를 밟아 일을 끝내는 능력**은 둘 다 재지 않는다.

#### 막힌 지점: 과제 이미지가 x86_64 전용이다

2026-12-03 조사에서 *"기본 실행이 로컬 Docker 라 GB10 에서 오프라인으로 돌아간다"* 고 적었다.
**이것은 Harbor README 를 읽고 내린 추론이었고, 아키텍처를 확인하지 않은 잘못이다.**
2026-12-04 에 실제로 돌려 보니 oracle 3/3 이 실패했다.

```
docker image inspect <과제 이미지>      -> linux/amd64
docker run --entrypoint /bin/sh <이미지> -> exec /bin/sh: exec format error
container <task>__env-main-1 exited (255)
```

GB10 은 aarch64(Grace)다. Harbor Hub 가 배포하는 과제 환경 이미지는 amd64 로만 올라와 있어
컨테이너가 즉시 죽는다. 로그 수집 단계에서 보이던 `RuntimeError: Engine cp failed ... /logs/agent`
는 증상이지 원인이 아니다.

#### 우회를 세 가지 시도했고 전부 막혔다

Harbor 의 분기 조건은 `environments/definition.py` 에 있다.

```python
if not docker_image: return False    # 로컬 빌드
if not force_build:  return True     # prebuilt (amd64)
return not (environment_dir / "Dockerfile").exists()
```

| 시도 | 결과 |
|---|---|
| `-d <데이터셋> --force-build` | 무시된다. 여전히 `docker-compose-prebuilt.yaml` 을 쓴다 |
| `-p <과제 디렉터리>` (force-build 없음) | prebuilt. 1초 만에 실패 |
| `-p <과제 디렉터리> --force-build` | **환경 컨테이너는 arm64 로 빌드돼 돌았다.** 그러나 실패 지점이 `__env-main-1` 에서 `__verifier__trial-main-1` 로 옮겨갔을 뿐이다 — 검증기 이미지는 계속 prebuilt amd64 다 |

설령 검증기까지 빌드하게 만들어도, 과제 Dockerfile 이 `FROM ubuntu:24.04@sha256:008173...` 처럼
베이스를 **다이제스트로 고정**한다. 과제 66개를 전부 로컬 arm64 로 빌드해 돌리는 것은 깨지기 쉽고,
무엇보다 **공개 리더보드와 다른 조건**이 된다. 표준 벤치마크를 쓰는 이유 자체를 잃는다.

#### 남은 선택지

1. **x86 리눅스 머신에서 Harbor 를 돌리고 `--model` 로 GB10 엔드포인트를 가리킨다.**
   과제 컨테이너는 GPU 가 필요 없고 모델을 HTTP 로 부를 뿐이므로 구조적으로 성립한다.
   **의미 있는 경로는 이것뿐이다.** 사내에 x86 리눅스 장비가 있는지가 관건이다.
2. qemu 에뮬레이션 — 돌더라도 느리고 불안정하다. 에이전트 작업의 시간 측정이 무의미해진다.
3. 채택 철회.

판단이 날 때까지 **보류**로 둔다. BFCL 과 τ-bench 2.0 은 영향이 없다.

> **디스크.** 과제 3개를 받는 데 이미지가 10 GB 들었다(424 → 414 GB). 66개 전체는 훨씬 크다.
> 주간 500 GB 모델 예산과는 별개 트래픽이다.

## 엔진별 채점 방식 (2026-12-04 측정)

같은 요청을 네 엔진에 보내 원본 응답을 비교했다. 요청은
`{"prompt": "The capital of France is Paris", "max_tokens": 1, "echo": true, "logprobs": 1}`
이고 프롬프트는 6토큰이다. loglikelihood 채점은 **프롬프트 토큰의 logprob** 을 받아야 가능하다.

| 엔진 | `/v1/completions` 응답 | loglikelihood |
|---|---|---|
| vLLM | 토큰 7개 · logprob 6개 (프롬프트가 echo 됨) | **가능** |
| llama.cpp (build 521) | `echo` 무시, 생성 토큰 1개의 logprob 만 | 불가 |
| ik_llama (2026-11-13 빌드) | `500 Only no echo is supported` | 불가 |
| Magnitude 0.1.x | `404` — 레거시 엔드포인트 자체가 없다 | 불가 |

llama.cpp 는 문제가 하나 더 있다. 돌려주는 형식이 채팅 스타일 `logprobs.content` 배열이라
lm-eval `local-completions` 가 기대하는 레거시 형식(`token_logprobs`·`tokens`·`text_offset`)과
다르다. 생성 토큰의 logprob 조차 그대로는 못 읽는다.

Strata · colibri · InferSSD 는 서버를 띄우지 않아 확인하지 않았다.

### lm-eval 실행 설정 (2026-12-04 확정)

vLLM 에 붙여 실제로 돌려 확정한 설정이다.

```
lm_eval --model local-completions \
  --model_args "model=<served-model-name>,base_url=http://127.0.0.1:8001/v1/completions,\
tokenizer=<HF 레포>,num_concurrent=4,max_retries=1" \
  --apply_chat_template --tasks <과제>
```

- **`tokenizer=` 는 필수다.** 빠뜨리면 served-model-name 을 HF 레포로 조회하다
  `OSError: ... is not a local folder and is not a valid model identifier` 로 죽는다.
- **`--apply_chat_template` 는 `local-completions` 에서도 동작한다.** `--log_samples` 로 전송된
  프롬프트를 확인했다 — 붙이면 `<|im_start|>user\n...`, 안 붙이면 원문 그대로다. 채팅 튜닝된
  모델을 템플릿 없이 재는 일을 피하려면 붙인다(ifeval 5문항에서는 점수가 같았으나 표본이 작다).
- **ifeval 의 null content 문제는 이 경로에서 일어나지 않는다.** `--reasoning-parser qwen3` 가
  출력을 `reasoning_content` 로 돌리는 것은 채팅 경로에서만이고, `/v1/completions` 는 그 경로를
  거치지 않는다. 벤치마크용 별도 thinking 제어가 필요 없다.

스모크 결과(`nvidia/Qwen3.6-35B-A3B-NVFP4`, 납품 설정인 `--reasoning-parser qwen3` +
MTP 추측 디코딩을 그대로 켠 채):

| 과제 | 종류 | 값 | limit |
|---|---|---|---|
| `kmmlu` | loglikelihood | 0.4667 | 1 |
| `kmmlu_direct` | 생성형 | 0.3556 | 1 |
| `kobest_copa` | loglikelihood | 0.600 | 5 |
| `ifeval` | 생성형 | inst 0.5 / prompt 0.2 | 5 |

> **이 숫자들은 점수가 아니다.** limit 1~5 의 스모크이며 동작 확인용이다.

추측 디코딩을 켜고 끈 두 번의 `kmmlu` 가 하위 그룹까지 **같은 값**을 냈다. loglikelihood 채점이
결정적이어야 한다는 전제가 지켜진다는 확인이다.

> **2026-12-03 의 `400 Bad Request` 는 재현되지 않았다.** 당시 의심했던 vLLM 인자
> (`--reasoning-parser`, `--speculative-config`)는 그대로 켜고 돌려도 loglikelihood·생성형 모두
> 정상이었으므로 범인이 아니다. 남은 차이는 모델(`nvidia/Qwen3.8-27B-NVFP4-QAD`)과 당시
> `tokenizer=` 지정 여부뿐이다. 그 모델은 캐시에서 지워져 재현에 20 GB 재다운로드가 필요하다.
> 주간 예산이 회복되는 2026-12-08 이후로 미룬다.

### 그래서 어떻게 채점하는가

객관식(KMMLU · HAE-RAE · CLIcK · KoBEST · MMLU-Pro)을 **엔진 간 같은 방식으로 채점할 수 없다.**
두 가지로 나눠 쓴다.

1. **공개 수치와 비교할 점수는 vLLM 에서 loglikelihood 로** 낸다. 리그전에서 *엔진은 품질을
   바꾸지 않는다* 는 결론이 나왔으므로(같은 모델·다른 엔진 대진이 전부 노이즈 0.604 안),
   모델당 한 엔진에서만 재면 된다.
2. **엔진 비교는 생성형 채점으로** 한다(`kmmlu_direct` 같은 `generate_until` 과제). 공개 수치와
   직접 비교할 수는 없지만 엔진끼리는 공정하다.

둘을 한 표에 섞지 않는다.

## 폐기

### LogicKor — 쓸 수 없다

| | |
|---|---|
| 라이선스 | **없음** |
| 상태 | **2024-10-17 이후 갱신 없음 (2년 방치)** |

MT-Bench 한국어판이고 분야별 점수가 나와서 후보 1순위였으나, **라이선스가 명시돼 있지 않다.**
사내 납품 근거 문서의 출처로 쓸 수 없다. 2판이 준비 중이라는 언급이 있었으나 공개되지 않았고,
포화됐다는 평도 있다. 2026년 논문들이 아직 쓰고는 있다.

→ **한국어 자유 서술의 분야별 평가는 대체재 없이 공백으로 남는다.**

### Artificial Analysis 계열 — 우리가 돌릴 수 없다

Amazon 이 Ergo 발표에서 인용한 AutomationBench-AA · AA-Briefcase · GDPval-AA 다.
셋 다 Artificial Analysis 가 직접 운영하고 **과제 집합이 비공개 홀드아웃**이다. 남의 리더보드에
실린 점수를 인용할 수는 있어도 우리 조합을 같은 조건으로 올릴 방법이 없다.

(AutomationBench-AA 는 Zapier 가 만들고 AA 가 독립 실행한다. GDPval-AA 는 OpenAI GDPval
데이터셋의 AA 판이다. 순위는 조회 시점마다 달라 보였으므로 수치는 인용하지 않는다.)

### 자작 세트

`tools-ko`, `open-ko`(30문항) 는 순위 근거에서 내린다. 다만 open-ko 리그전으로 얻은 두 결론은
유효하므로 남긴다 — 엔진은 품질을 바꾸지 않는다, 객관 점수로 한국어 서술을 대신 잴 수 없다.

## 보류

| 대상 | 이유 |
|---|---|
| HELMET (MIT, 2026-09-19) | RULER 가 합성이라 실제 성능을 예측 못 한다는 지적의 답이다. 128k 에서 GPT-4o 가 RULER 93.3 / HELMET 63.8 로 갈린다. 다만 판정이 필요하고 세팅이 무겁다. RULER 를 먼저 돌리고 판단한다. |
| LongBench-v2 | Long split 이 128K~2M 인데 우리는 최대 65k 를 띄운다. 맞지 않는다. |

## 한국어 공백 — 조사로 확인된 것

| 영역 | 한국어 표준 | 비고 |
|---|---|---|
| 지식·추론 | KMMLU · HAE-RAE · CLIcK · KoBEST | 2026-11 KLEAR 논문이 CLIcK · KMMLU-Pro · KMMLU-Redux 가 *대부분 사실 회상만으로 풀린다*고 지적 |
| 에이전트 | **τ-bench 2.0 한국어 팩** | 있다 |
| 지시 준수 | **없다** | lm-eval `ifeval/multilingual` 은 카탈루냐어·스페인어뿐. 일본어판(J-tau)은 있으나 한국어 IFEval 은 못 찾았다 |
| 긴 문맥 | **없다** | RULER 는 영어 합성 |
| 자유 서술 분야별 | **없다** | LogicKor 가 유일했으나 라이선스 문제로 폐기 |

## 다음에 할 일

1. ~~엔진별 loglikelihood 지원 확인~~ **끝났다(2026-12-04).** 위 표 참조. 남은 것은
   vLLM 로 loglikelihood 스모크를 돌려 lm-eval 쪽 400 오류를 재현하는 일이다
   (`tokenizer=` 를 반드시 명시해야 한다).
2. 되는 세트만 추려 큐 항목 스키마에 반영한다.
3. **결선 12조합 재측정은 2026-12-09 이후.** 전부 가중치 재다운로드가 필요하고(약 298 GB),
   주간 500 GB 예산이 12-03 기준 464 GB 차 있다. 12-09 17시경 여유가 312 GB 로 회복된다.
   open-ko 30문항 재측정과 **한 번에 묶어 1회 패스로** 돌린다.
4. τ-bench 2.0 은 1~3 이 끝난 뒤 상위 3~4개 조합에만.
5. ~~Terminal-Bench 스모크~~ **막혔다(2026-12-04).** 과제 이미지가 x86_64 전용이라 GB10 에서
   oracle 이 3/3 실패한다. 위 4절 참조. x86 리눅스 장비를 쓸 수 있는지부터 정해야 한다.
   `uv`(0.13.12)와 `harbor`(0.28.0)는 설치해 뒀다.

## 출처

- lm-evaluation-harness — <https://github.com/EleutherAI/lm-evaluation-harness>
- BFCL / Gorilla — <https://github.com/ShishirPatil/gorilla>
- τ-bench 2.0 — <https://github.com/sierra-research/tau2-bench>
- Terminal-Bench — <https://github.com/harbor-framework/terminal-bench>
- Harbor (Terminal-Bench 실행기) — <https://github.com/harbor-framework/harbor>
- Artificial Analysis 평가 — <https://artificialanalysis.ai/evaluations/automationbench-aa>
- RULER — <https://github.com/NVIDIA/RULER>
- HELMET — <https://github.com/princeton-nlp/HELMET> · 논문 <https://arxiv.org/pdf/2410.02694v2>
- LogicKor — <https://github.com/instructkr/LogicKor>
- KLEAR (한국어 벤치마크 비판) — <https://arxiv.org/pdf/2611.09223>
- J-tau (일본어 현지화 선례) — <https://arxiv.org/pdf/2610.19638>

## 실패 22건 분류 (2026-12-04)

완료 기록 105건 중 **22건이 실패**였다(21%). 엔진별 실패율은 strata·nariq·prism 0%,
vLLM 13%, ik_llama 14%, llama.cpp 17%, colibri 67%, **InferSSD 71%, Magnitude 75%** 로
크게 갈린다. 상태 파일의 `detail` 은 대부분 "server process ended before answering" 뿐이라,
`~/llm/logs/<id>.server.log` 를 직접 읽어 원인을 갈랐다.

### A. 고칠 수 있다 — 고쳤고 재측정 대기 (다운로드 0, 파일이 디스크에 있다)

| 항목 | 진짜 원인 | 조치 |
|------|-----------|------|
| `magnitude-qwen38fn-iq4xs` | `model not found: hf:.../Qwen3.8-Flash-Next-IQ4_XS-00001-of-00003.gguf`. 샤드 저장소는 하위 폴더에 조각을 두는데 모델 id 에 그 폴더를 빼먹었다 | 2026-12-03 10:47 에 이미 고쳐졌다(실패는 12-02 23:08). 재시도만 하면 된다 |
| `colibri-qwen38fn-iq4xs` | 아래 colibri 샤드 버그 | `staged_shards()` 로 고쳤다 |

**colibri 샤드 버그.** `coli import` 는 건네받은 파일의 *해소된* 경로를 기록하는데, HF 스냅샷
항목은 내용 해시 blob 으로 해소된다. blob 이름에는 `-00001-of-00003` 같은 조각 번호가 없으니
나머지 조각을 이름으로 찾을 방법이 사라진다. 그래서 **모든 분할 GGUF 가 1조각만 import 된다.**
실제로 `colibri-qwen38fn-iq4xs` 의 manifest 는 `"parts": 1, "size": 39.7 GB` 였고 전체는
97.7 GB 3조각이다. 엔진은 뒤 조각에 있는 텐서를 못 찾고 죽었다
(`no tensor for model.layers.7.attn_hyper_connection.hc_norm.weight`).
`colibri-glm53-flash-udq2kxl` 의 `GGUF has no token_embd.weight` 도 같은 원인이다(4조각).

고침은 **조각들을 제 이름으로 하드링크**한 스테이징 폴더를 만들어 거기서 import 하는 것이다.
같은 파일시스템이라 추가 용량이 0 이다. 시험 결과 `"parts": 1 → 3`, `size: 39.7 → 97.7 GB` 로
바뀌는 것을 확인하고 패치했다. 추측으로 고치지 않았다.

덤으로 `if not model_dir.exists()` 가드도 고쳤다. 망가진 import 결과가 남아 있으면 영원히
재사용되기 때문에, manifest 의 `parts` 가 실제 조각 수보다 적으면 다시 import 한다.

### B. 고칠 수 있다 — 재다운로드가 필요하다

| 항목 | 진짜 원인 | 필요 |
|------|-----------|------|
| `llamacpp-ling-3.0-flash-q4km` | `tensor 'blk.0.ssm_f_a.weight' not found` — **구 빌드(347) 문제**. build 545 에 `LLM_TENSOR_SSM_F_A` 가 있다 | 75.3 GB |
| `colibri-glm53-flash-udq2kxl` | 위 colibri 샤드 버그 | 108.7 GB |
| `magnitude-gemma4-31b-qat-q4_0` | `No Magnitude service is running` — **모델을 시험조차 못 했다** | 18.9 GB |
| `inferssd-gemma4-26b-udq4kxl` | `invalid Gemma4 RAM metadata: attention.head_count_kv`. `gemma4` 프로파일은 있으니 다른 Gemma 4 GGUF 로 1회 시도할 가치가 있다 | 14.4 GB |

> **잘못 기록돼 있던 결론을 고쳤다.** `magnitude-gemma4-31b-qat-q4_0` 의 hold 문구는
> "Magnitude 가 **모든** Gemma 4 GGUF 를 거부한다(blk.0.ffn_gate_inp.scale), 구글 공식 QAT 빌드
> 포함" 이었다. 그런데 31B 의 실패는 서비스가 떠 있지 않아서였고 모델은 시험된 적이 없다.
> 텐서 거부를 실제로 당한 것은 26B 뿐이다. hold 문구를 사실에 맞게 고쳤다.

### C. 엔진 한계 — 확정, 재시도는 낭비다

| 항목 | 근거 |
|------|------|
| `llamacpp-kr-ax-k2-iq4xs` | `unknown model architecture: 'axk2'`. **build 545 에도 없다**(상류 미지원) |
| `llamacpp-kr-solar-open2-250b-q2k` | `unknown model architecture: 'solar-open2'`. build 545 에도 없다 |
| `magnitude-gemma4-26b-udq4kxl` | `Has parts Magnitude doesn't recognize (blk.0.ffn_gate_inp.scale)` — 진짜 거부 |
| `ikllama-inkling2mini-udq4kxl` | `unknown model architecture: 'inkling2_loop'`. ik_llama 빌드가 2026-11-13 에 묶여 있다(`iqk_mul_mat.cpp` 의 `barrier_t` 컴파일 실패). llama.cpp 545 에는 있다 |
| `inferssd-gpt-oss-120b-mxfp4` | `no model profile for the GGUF architecture gpt-oss`. InferSSD 가 가진 프로파일은 `dsv, muse, qwen4exp, qwen35moe, gemma4` 뿐이다 |
| `inferssd-inkling2mini-udq4kxl` | `the model has no routed gate or up expert tensors` |
| `strata-qwen38fn-q8`, `strata-qwen38fn-udq4kxl` | **큐 설정 오류였다.** `Qwen3.8-Flash-Next has no size Q8_0. It offers: Q2_0, IQ2_XS, IQ3_XXS, IQ3_S`. 이미 큐에서 빠졌다 |

> **부수 소득:** InferSSD 프로파일 목록에 **`qwen4exp`** 가 있다. Qwen4-35B-A3B 를
> InferSSD 로도 잴 수 있을 가능성이 있다(미확인).

### D. 원인 불명 — 추가 조사가 필요하다

- `inferssd-qwen38fn-iq4xs`, `inferssd-qwen36-35b-udq4kxl-ctx64k`: 둘 다
  `server_context_impl::load_model` 에서 세그폴트(스택 트레이스만 남았다).
- `llamacpp-nemotron3-ultra-550b-udiq2xxs`: 로그에 오류 없이 로딩 중 끝났다. 193.8 GB 라
  메모리 초과로 보이지만 확증이 없다. capacity 라 deferred 상태다.
- **vLLM 5건**: 로그는 `engine_log_tail` 이 `docker logs` 로 받아두고 있었다
  (처음에 `logs/*.server.log` 만 보고 "로그가 없다" 고 적었던 것은 틀렸다). 읽어보니 셋은
  원인이 분명하다.

  | 항목 | 원인 |
  |------|------|
  | `vllm-kr-hyperclovax-seed-think-32b-transformers-impl` | `max seq len 131072 에 KV 캐시 36.0 GiB 가 필요한데 쓸 수 있는 것은 34.16 GiB`. **설정 문제이고 이미 해결돼 있다** — 같은 모델의 64k 변형(`--max-model-len 65536 --gpu-memory-utilization 0.85`)은 8.57시간 돌아 성공했고, 대기 중인 `quality-vllm-kr-hyperclovax-*` 3개도 모두 64k 설정이다. 이 실패 자체가 **GB10 에서 32B 모델의 문맥 상한을 알려주는 측정값**이다 |
  | `vllm-kr-gravity-30b-a5b-transformers-impl` | `Unrecognized configuration class ... configuration_gravity`. transformers 가 Gravity 설정 클래스를 모른다 |
  | `vllm-memt-1.0-nano-transformers` | `Invalid type of HuggingFace processor. Expected ProcessorMixin, but found Qwen2Tokenizer`. vLLM 이 멀티모달로 보고 프로세서를 요구한다 |

  나머지 둘(`vllm-kr-gravity-30b-a5b`, `vllm-kr-hyperclovax-seed-think-32b` 네이티브)은
  **근본 원인이 안 잡혔다.** 여기에 진짜 구멍이 있었다.

> **구멍과 고침 (2026-12-04).** `engine_log_tail` 은 vLLM 에 대해 `docker logs --tail 400` 만
> 봤는데, vLLM 은 진짜 원인을 그보다 훨씬 앞에 찍는다. 위 두 건은 트레이스백 프레임만 남고
> 원인 줄이 잘려나갔다. 게다가 다음 항목의 `docker rm -f` 가 컨테이너와 함께 로그를 지운다.
> 고침: `docker run -d` 직후 `docker logs -f` 를 띄워 **다른 엔진과 똑같이
> `logs/<id>.server.log` 에 전체 로그를 남기고**, `engine_log_tail` 은 그 파일 전체에서
> 원인 줄을 고른다(파일이 비었을 때만 `docker logs` 로 되돌아간다).
