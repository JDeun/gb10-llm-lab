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

### 4. Terminal-Bench — 실제 셸에서의 장기 작업

| | |
|---|---|
| 라이선스 | Apache-2.0 |
| 상태 | 2026-12-02 갱신 · 1,179 ⭐ (실행기 Harbor 는 2026-12-03 · 7,679 ⭐) |
| 요구 | `uv` · Docker |
| 연결 | LiteLLM 모델 문자열. τ-bench 와 같은 방식으로 로컬 엔드포인트를 붙인다 |

Harbor 프레임워크 위에서 돌고 **기본 실행이 로컬 Docker** 다. `--env modal|daytona` 는 클라우드
옵션이지 필수가 아니므로 GB10 에서 오프라인으로 돌아간다.

왜 더 필요한가. BFCL 은 함수 호출 구조의 정밀도를, τ-bench 는 대화형 과제 완수를 잰다.
**실제 셸에서 여러 단계를 밟아 일을 끝내는 능력**은 둘 다 재지 않는다. 그 자리를 메운다.

4.0 은 새 문항 묶음이 아니라 정비 판이다 — 과제별 자원(시간·CPU·메모리)을 재조정하고,
포화된 과제를 덜어냈다. 과제 수는 출처마다 66개와 74개로 갈리므로 설치 후 직접 센다.

> **주의 세 가지.**
> 1. README 가 먼저 `--agent oracle` 을 5회 돌려 샌드박스가 정상인지 확인하라고 지시한다.
>    건너뛰면 실패가 모델 탓인지 환경 탓인지 못 가린다.
> 2. **에이전트와 모델을 함께 잰다.** `--agent claude-code` 는 외부 API 가 필요하므로 우리
>    비교에는 Harbor 기본 에이전트를 고정해 쓰고, 그 이름을 결과에 같이 적는다.
> 3. 과제 컨테이너가 패키지를 내려받는다. 주간 500 GB 예산에 잡히지 않는 트래픽이므로
>    첫 실행에서 양을 재고 넘어간다.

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
5. **Terminal-Bench 는 `uv` 설치가 선행 조건**이다(τ-bench 와 공유). oracle 5회 → 기본 에이전트로
   1개 조합 스모크 → 그 다음 결선. 컨테이너 다운로드량을 먼저 잰다.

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
