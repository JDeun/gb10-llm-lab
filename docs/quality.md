# 정확성 평가 계획

## 현재 구현 범위

`benchmarks/bench.py`는 API 응답과 지정된 정답의 exact text/JSON 비교를 구현합니다. `prompts/sanity.jsonl`은 직접 만든 12개 정상 동작 검사입니다. **MMLU-Pro 등의 표준 벤치마크를 이미 수행하거나 구현한 상태가 아닙니다.**

산술·JSON·값 추출을 통과해도 일반 추론·코딩·한국어 지식 성능을 입증하지 않습니다. 현재 검사로 확인하는 것은 템플릿·종료·정답 필드·스트림·기초 응답의 정상 동작입니다.

## 다음 평가 단계

1. **탐색 세트:** 고정 ID의 작은 문제 묶음으로 시간과 채점 파이프라인 검증. tuning 문제와 확인 문제를 분리.
2. **일반 능력:** MMLU-Pro 등 공개 평가의 공식 task/채점기를 검토하고, 엔진 API가 실제 지원하는 요청 방식으로 연결.
3. **업무 성능:** 한국어 문서 QA, 정보 추출, JSON 도구 인자 같은 문제를 별도 범주로 평가.
4. **최종 확인:** 선택한 문제 ID·데이터 리비전·하네스 커밋·생성 예산·채점 규칙을 고정한 뒤 비교.

[EleutherAI API guide](https://github.com/EleutherAI/lm-evaluation-harness/blob/main/docs/API_guide.md)는 OpenAI 호환 local API 경로를 설명합니다. 모든 task가 chat 생성만으로 평가 가능한 것은 아닙니다. loglikelihood가 필요한 task와 generate-until task를 구분하고, 서버 지원을 검증한 조합만 사용합니다.

[MMLU-Pro 공식 저장소](https://github.com/TIGER-AI-Lab/MMLU-Pro)는 일반 능력 평가 후보의 기준 문서입니다. 선택 문제, 정답, prompt format, few-shot 예시, 답 추출 규칙을 임의로 바꾼 점수를 공식 점수와 동일하게 표시하지 않습니다.

작은 subset이나 zero-shot 변형은 별도의 이름으로 표시합니다. `--limit`를 쓴 개발 결과를 전체 benchmark 점수로 부르지 않습니다. 모델 공개 카드의 점수를 로컬 저비트 실행의 점수로 재사용하지 않습니다.

## 필요한 고정 정보

데이터셋 ID/리비전/라이선스, sample ID 목록과 hash, task YAML/채점기 커밋, prompt template, 모델/양자화 해시, thinking/temperature/seed, 토큰 예산, 완료율과 모든 분모를 저장합니다.

생성 답변 코드를 실행하는 평가는 격리된 실행 환경과 검증기를 준비한 뒤 별도 구현합니다. 이 초기 키트는 모델이 만든 코드를 실행하지 않습니다.

## 품질과 속도 비교

정확성용 문제와 throughput용 입력은 목적이 다릅니다. 같은 모델의 runtime 개선을 검증할 때 동일 문제에서 답변 변화도 확인합니다. 양자화 손실을 측정하려면 같은 모델의 신뢰할 수 있는 reference가 필요하며, 현재 Qwen 기준은 업무상 비교점으로 사용합니다.

## 구현한 답변 품질 평가 (2026-11-16)

`automation/tools/quality_eval.py`가 OpenAI 호환 API로 생성만 사용하는 zero-shot 평가를 수행합니다. 점수 이름은 `<set>-subset-zeroshot`이며 **공식 벤치마크 점수와 비교하지 않습니다.**

| 세트 | 데이터 (리비전, 라이선스) | 문항 | 형식 | 채점 |
|---|---|---|---|---|
| `mmlu-pro` | TIGER-Lab/MMLU-Pro `b189ec765a`, MIT | 140 (test, seed 고정 무작위) | 10지선다, 마지막 줄 `The answer is (X)` | 마지막 선택지 문자 일치 |
| `kmmlu` | HAERAE-HUB/KMMLU `d61b3f19e5`, CC-BY-ND-4.0 | 100 (20개 과목 × 5, 특허 과목 포함) | 4지선다, 마지막 줄 `정답: (X)` | 문자 일치 |
| `gsm8k` | openai/gsm8k `740312add8`, MIT | 100 (test) | 수학 서술, `The answer is <number>` | 숫자 일치 |
| `hrm8k-gsm8k` | HAERAE-HUB/HRM8K `c360cabf8d`, MIT | 100 (GSM8K 한국어) | `정답: 숫자` | 숫자 일치 |
| `open-ko` | 직접 작성 12문항 (`results/_shared/quality/open-ko.jsonl`) | 12 | 서술형 (업무 메일, 요약, 설명, 코드 리뷰, SQL, 특허 청구항 분해·대비, 뉘앙스, 불확실한 사실, 거절, 구조화) | 자동 채점 없음, 정성 비교용 응답 저장 |

- 공통 조건: `temperature 0`, 출력 예산 4,096 토큰, 동시 4요청, 모델·엔진 기본 reasoning (조건 비교 항목은 `extra_body`로 변경).
- 분모: 계획(N)·시도·완료(잘림 아님)·채점 가능·정답(K)을 모두 저장합니다. 잘림(`finish_reason=length`)은 오답과 구분해 `truncated_outputs`로 셉니다.
- 문제 본문은 커밋하지 않습니다(KMMLU 라이선스). seed와 문제 ID 목록(`results/_shared/quality/manifest.json`)으로 같은 문제를 다시 받을 수 있습니다.
- 모델이 만든 코드는 실행하지 않습니다. 코드 문항은 정성 비교만 합니다.

### 정성 평가 계획

`open-ko` 응답은 모델별 결과 폴더의 `runs/quality-open-ko/results.jsonl`에 저장됩니다. 같은 문항의 여러 모델 응답을 모델 이름을 가린 채 나란히 보고 점수를 매기는 비교 페이지를 별도로 만들 예정입니다(사람 평가). 자동 판정(LLM-as-judge)은 판정 모델·프롬프트를 고정한 뒤 별도 항목으로 추가합니다.

### 자동 판정 (LLM-as-judge, 2026-11-16)

`automation/tools/judge_codex.py`가 Mac의 Codex CLI(`codex exec`, 판정 모델 `gpt-6.1-sol`, 읽기 전용·기록 없음 모드, JSON 스키마 출력)로 `open-ko` 응답을 판정합니다.

- 방식: 기준 모델 대비 쌍대 비교. 모델 이름은 가리고 A/B 위치를 바꿔 문항마다 2회 판정, 승·무·패와 1~10점, 위치 일관성(두 판정이 같은 결과인 문항 수)을 기록합니다.
- 판정 프롬프트 sha: 결과 JSON의 `judge.template_sha`. 판정 모델이나 프롬프트가 바뀐 결과끼리는 비교하지 않습니다.
- 실행: GB10의 결과를 가져온 Mac 저장소에서 `python3 automation/tools/judge_codex.py --candidate results/<후보> --reference results/<기준>`. 결과는 `results/_shared/judgments/`에 저장합니다.
- 외부 전송: 직접 작성한 비민감 문항과 공개 모델의 응답만 판정 서비스로 보냅니다. 회사 데이터가 들어간 문항은 이 경로로 판정하지 않습니다.
- 한계: 판정 모델의 선호(길이, 문체, 자사 모델 계열)가 섞일 수 있습니다. 사람 평가와 함께 봅니다.

## 실전 과제와 최종 확인 (2026-11-16 추가)

| 세트 | 내용 | 채점 |
|---|---|---|
| `humaneval` | openai/openai_humaneval 164문항 전체 (MIT) | 응답의 마지막 ```python 블록 + 공식 테스트를 **격리 컨테이너**에서 실행해 통과 여부 (pass@1, temperature 0) |
| `tools-ko` | 직접 작성 12문항 (`results/_shared/quality/tools-ko.jsonl`): 날씨·특허 검색·일정·환율·메신저·주가 6개 도구 | 첫 tool call의 함수 이름과 필수 인자 일치(대소문자·공백·문장부호 무시, 같은 뜻 표기 허용) |

- 격리 컨테이너: `python:3.12-slim`, 네트워크 없음, 읽기 전용 루트, `/tmp` 16 MB, 메모리 512 MB, CPU 1, 프로세스 64개, 15초, 권한 없는 사용자(65534). 네트워크 차단을 실제로 확인했습니다.
- vLLM은 tool parser(`--enable-auto-tool-choice`)를 켠 항목에서만 `tools-ko`를 실행합니다.
- **confirm 프로필**(최종 후보 확인): `-l` 세트(MMLU-Pro 420, KMMLU 300, GSM8K 300, HRM8K 300) + humaneval + tools-ko + open-ko, sanity 2048, 속도 5회 반복, 동시성. 상위 후보를 고른 뒤 큐에 추가합니다.
- **용도별 추천**: `automation/tools/recommend.py`가 `results/RECOMMENDATION.md`를 만듭니다(대화·배치·코딩·긴 문서·최대 품질, 파레토 최적 표시). 결과를 가져올 때마다 다시 생성합니다.

## 생각(추론) 조절 변형 (2026-11-24)

- **언제 추가하나:** 품질 측정에서 답이 출력 한도에 걸려 잘린 비율이 5%를 넘으면, 그 모델의 생각 조절 변형을 같은 엔진 설정으로 추가합니다.
  - 잘린 답은 오답과 따로 셉니다(`truncated_outputs`).
- **어떤 키로 끄나:** 모델 템플릿마다 키가 다르므로 채팅 템플릿을 먼저 확인합니다.

  | 모델 | 끄는 방법 |
  |---|---|
  | Qwen·EXAONE·Gemma | `chat_template_kwargs.enable_thinking: false` |
  | Solar Open | `reasoning_effort: "minimal"`(`enable_thinking` 무시) |
  | HyperCLOVAX-SEED-Think | `skip_reasoning: true` |
  | Inkling 2 | `reasoning_effort` 0.0~0.99(기본 0.9, "none"=0.0) |
  | gpt-oss·Bonsai | `reasoning_effort` low/medium |

- **엔진 기본값 주의:** llama.cpp는 템플릿 기본값과 달리 생각을 켜는 경우가 있습니다. 예를 들어 Gemma 4는 vLLM에서 잘림 0%였지만 llama.cpp에서는 35%였습니다.
- **판정:** 같은 모델의 생각 끔·중간·기본을 나란히 두고, 용도(대화 서비스 vs 추론·수학)별로 고릅니다.

## 외부 구현과의 교차 검증 (2026-11-26)

네이버 D2의 [OmniEvaluator 소개](https://d2.naver.com/helloworld/4331341)가 지적한 "같은 벤치마크라도 프롬프트·파서·메트릭 구현에 따라 점수가 수십 점씩 갈라진다"를 우리 데이터로 확인했습니다.

| 구현 | KMMLU 점수 |
|---|---|
| 우리 측정 (생성형, 자체 프롬프트·채점기) | **0.71** |
| 표준 lm-eval-harness (선택지 로그확률 비교) | **0.56** |

- 조건: 같은 모델(Qwen3.6-35B-A3B NVFP4, vLLM, 생각 끔), 같은 20과목, 과목당 5문항.
- 도구: lm-eval-harness `d800e04`(OmniEvaluator가 고정한 커밋), `local-completions`로 우리 vLLM에 연결.
- 원자료: `results/_crosscheck/kmmlu-lm-eval-qwen36-nothink.json`, 실행 스크립트는 `automation/tools/run_kmmlu_crosscheck.sh`.

**해석**
- 방식 자체가 다릅니다. 우리는 모델이 답을 **생성**하게 하고 채점하지만, 표준 KMMLU는 생성 없이 **선택지별 확률**을 비교합니다.
- 실제 챗봇 사용에 가까운 것은 생성형이므로 우리 방식을 유지합니다. 다만 **공개 KMMLU 리더보드 점수와 직접 비교하면 안 된다**는 점이 수치로 확인됐습니다.
- 모델 간 상대 순위까지 뒤집히는지는 아직 모릅니다. **큐의 모든 측정이 끝난 뒤 상위 후보들을 한꺼번에 교차 검증**하기로 했습니다(사용자 결정 2026-11-26).

## 정성 평가 운영 (2026-12-02)

- 기준 모델은 **`2026-11-16-sweep-vllm-qwen36-mtp-conc16`(Qwen3.6-35B · vLLM)** 하나로 고정합니다. 모든 후보를 같은 상대와 비교해야 승률을 서로 견줄 수 있습니다.
- 대기 중인 결과를 한 번에 돌리려면 `automation/tools/run_pending_judgments.sh`를 씁니다. 이미 판정이 있는 결과와 `EXCLUDED` 표시가 있는 결과는 건너뜁니다.
- **Codex에는 일일 사용 한도가 있습니다.** 한도에 걸리면 판정이 0건인 요약 파일이 만들어지는데, 스크립트가 그 파일을 지우고 멈춥니다. 한도가 풀린 뒤 다시 실행하면 멈춘 지점부터 이어집니다.
- 답변 본문은 결과 파일의 `content` 필드입니다(`text`가 아닙니다).

## 정성 평가 리그전 (2026-12-02~)

기준 모델 하나에 전부 붙이던 방식을 리그전으로 바꿨습니다.

**왜 바꿨나.** 기준 모델 한 명만 상대하면 각 조합의 점수는 "그 기준을 얼마나 잘 이기나" 하나의
축이 됩니다. 상성(A>B>C>A)이 보이지 않고, 기준 모델이 약한 영역이 전체 순위를 왜곡합니다.
히트맵으로 그려보니 171개 대진 중 18개만 차 있었습니다(11%).

**잡음 크기.** 같은 Qwen3.6-35B를 KV 캐시 설정만 바꾼 두 묶음이 서로 0.604로 갈렸습니다.
12문항·24판정에서 승률 0.05 안팎의 차이는 구분할 수 없다고 봐야 합니다.

**결선 명단.** `configs/league-finalists.json`. 모델별로 객관 점수가 가장 좋았던 설정 하나씩,
엔진 비교가 연구 목표이므로 같은 모델의 다른 엔진은 남깁니다. 12개 → 66대진.
전체 39묶음으로 리그전을 하면 741대진(판정 17,784건)이라 Codex 한도로 몇 주가 걸리고,
대부분은 같은 모델의 설정 변형끼리 맞붙는 낭비입니다.

**실행.**

```bash
bash automation/tools/run_league.sh   # 빠진 대진만 채움, 한도에 걸리면 멈춤
python3 automation/tools/league.py    # results/LEAGUE.md 갱신
```

양방향 중 한쪽이라도 판정이 있으면 건너뛰므로 기존 기준 모델 대진이 그대로 이월됩니다.
`league.py`는 Bradley-Terry로 강도를 추정합니다. 상대가 1명뿐인 조합은 BT가 승률을 다시 쓴
값에 가까우므로, 대진이 찰 때까지 순위를 확정으로 읽으면 안 됩니다. 대진 그래프가 끊기면
(서로 맞붙은 적 없는 그룹) `LEAGUE.md` 맨 위에 경고가 붙습니다.

### open-ko 문항 확장 (12 → 30)

문항 세트가 GB10에만 있고 버전 관리되지 않았습니다. `quality/open-ko.jsonl`로 옮기고
18문항을 더했습니다. 납품 전제(사내 다중 에이전트 챗봇)에 맞춰 보강한 축:

- 주어진 자료만으로 답하기, 자료끼리 숫자가 충돌할 때 짚어내기
- 모호한 요청에 바로 착수하지 않고 확인할 것 묻기
- 형식 제약 지키기(JSON만 출력)
- 회의록·고객 응대·명세화·API 설계·쿼리 성능·파이프라인 실패 처리
- 특허 신규성/진보성, 거절이유 대응, 계약 독소조항
- 높임말 교정, 구어→문어 변환
- 과잉 거절 확인(정당한 보안 점검 요청을 거절하지 않는지)

GB10에 반영했으므로 **이후 측정은 자동으로 30문항**입니다. 결선 12개는 12문항 시절에 측정돼
`openko30-*` 항목으로 open-ko만 다시 받습니다(`automation/tools/add_openko30_reruns.py`).
객관 세트는 문항이 그대로라 다시 재지 않습니다. 본 큐를 밀어내지 않도록 `hold`로 묶어 뒀고,
`--release`로 풉니다. 다운로드는 중복 제외 약 298 GB라 주간 예산 때문에 다음 주에 돌려야 합니다.

판정은 id 교집합으로 비교하므로, 30문항 묶음과 12문항 묶음을 맞붙이면 공통 12문항만 쓰입니다.
섞여 있어도 깨지지 않지만, 두 쪽 다 30문항이어야 확장 효과가 납니다.

### 결선 표와 전체 표를 나눈 이유 (2026-12-03)

`results/LEAGUE.md` 는 판정 파일 전체를 모은 것이라, **상대가 11개인 결선 조합과 상대가 1개뿐인
이월 조합이 한 표에 섞인다.** 상대가 하나면 Bradley-Terry 강도는 그 한 승률을 다시 쓴 것에
불과한데 표에서는 결선 조합 위에 올라앉는다. 그래서 결선만 추린 표를 따로 낸다.

```
python3 automation/tools/league.py \
  --only configs/league-finalists.json \
  --out-md results/LEAGUE-FINALISTS.md \
  --out-json results/_shared/league-finalists.json
```

**순위를 읽을 때는 `LEAGUE-FINALISTS.md` 를 본다.** `LEAGUE.md` 는 어떤 대진이 아직 비어 있는지
보는 용도다.
