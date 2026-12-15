# GB10 LLM Lab

**GB10 한 대(통합 메모리 121.6 GiB, NVMe 1 TB)에서 "돌아가는가"와 "쓸 만한가"를 함께 측정합니다.** 모델과 엔진 조합별로 속도·품질·컨텍스트·메모리를 재고, 용도별로 가장 효율적인 조합을 찾습니다.

측정은 GB10에서 자동으로 진행됩니다. 큐에 쌓인 조합을 하나씩 실행하고, 결과를 정리해 저장소에 커밋합니다.

**결과를 그림으로 보기 → [jdeun.github.io/gb10-llm-lab](https://jdeun.github.io/gb10-llm-lab/)**

| 현황 (2026-12-07) | |
|---|---|
| 측정 완료 / 실패 | 85 / 20 |
| 결과 묶음 | 155개 (품질 측정 포함 59개) |
| 큐에 남은 조합 | 64개 |
| 후보 저장소 | 61개 |
| 엔진 | vLLM, llama.cpp, ik_llama.cpp, Strata, InferSSD, colibri, Prism, NariQ 포크 |

## 먼저 볼 문서

| 무엇을 알고 싶은가 | 문서 |
|---|---|
| **그림으로 훑어보기** | [결과 사이트](https://jdeun.github.io/gb10-llm-lab/) — [리그](https://jdeun.github.io/gb10-llm-lab/league.html) · [측정 방법](https://jdeun.github.io/gb10-llm-lab/method.html) |
| **용도별 추천 조합** (파레토 최적) | [`results/RECOMMENDATION.md`](results/RECOMMENDATION.md) |
| 전체 측정 결과 표 | [`results/SUMMARY.md`](results/SUMMARY.md) |
| **모델별 라이선스와 출처 URL** | [`docs/licenses.md`](docs/licenses.md) |
| 후보 모델 목록과 선정 근거 | [`docs/candidates.md`](docs/candidates.md) |
| 품질 평가 방법 | [`docs/quality.md`](docs/quality.md) |
| 자동화 구조와 사고 기록 | [`docs/automation.md`](docs/automation.md) |
| 서버 운영 (서빙·복구) | [`docs/operations.md`](docs/operations.md) |
| 측정 지표 정의 | [`docs/metrics.md`](docs/metrics.md) · [`docs/protocol.md`](docs/protocol.md) |

## 지금까지의 결론

품질은 객관식·수학·코드·툴 호출 부분집합의 평균 정답률입니다. **공식 벤치마크 점수가 아닙니다.** 문항이 100~420개라 ±5%p 안팎 차이는 같은 수준으로 봅니다.

| 용도 | 추천 | 품질 | 단일 | 동시 합계 | 라이선스 |
|---|---|---|---|---|---|
| **여러 명이 쓰는 서비스** | Qwen3.6-35B-A3B NVFP4 · vLLM · 생각 끔 | 0.889 | 95 tok/s | 484 tok/s (16명) | Apache 2.0 |
| **품질 최우선** | Qwen3.8-Flash-Next IQ3_S · Strata (ctx32k·KV q4) | 0.927 | 54 tok/s | 81 tok/s (4명) | Qwen Community 1.0 (조건부) |
| **코딩·에이전트** | gpt-oss-120b · llama.cpp | 코드·툴 0.985 | 55 tok/s | — | Apache 2.0 |

전체 순위는 [`results/RECOMMENDATION.md`](results/RECOMMENDATION.md)에 있습니다(`automation/tools/recommend.py`가 생성).

> **품질 1위 조합은 동시 4명까지만 재봤습니다.** Strata 쪽에 16명 측정이 없어 위 표의 동시 수치는 서로 다른 조건입니다. 나란히 놓고 읽으면 안 됩니다.
>
> **코딩에서 Gemma 4 31B QAT(llama.cpp)가 0.991로 gpt-oss-120b(0.985)보다 높게 나왔지만 추천을 바꾸지 않았습니다.** 이 저장소의 기준으로 ±5%p 안쪽은 같은 수준이고, 단일 속도는 12 tok/s 대 55 tok/s로 4.5배 차이가 납니다. 품질이 동급이면 속도를 택합니다.

**측정하면서 반복해서 확인된 것**

- **생각(추론)을 끄거나 줄이면 품질이 올라가는 경우가 많습니다.** 생각이 길면 답이 출력 한도에 걸려 잘리고, 잘린 답은 오답이 됩니다. 모델마다 최적점이 달라서(완전히 끔 / 중간 / 켬) 조합마다 따로 재야 합니다. → [`docs/quality.md`](docs/quality.md)
- **같은 모델도 엔진에 따라 크게 달라집니다.** Gemma 4는 vLLM에서 잘림 0%, llama.cpp에서 35%였습니다. 엔진 기본값이 달라서입니다.
- **작게 압축한 모델이 의외로 강합니다.** 27B를 3진 압축한 6 GB 파일이 원본 FP8(27 GB)보다 품질과 속도 모두 앞섰습니다.
- **잘린 답이 순위를 왜곡합니다 — 그렇다고 채점분만 보면 과대평가입니다.** 품질 평균은 잘린 답을 오답으로 셉니다. Qwen4-35B-A3B는 kmmlu 100문항 중 24개가 출력 한도에 걸려 0.59로 집계됐고, 그 때문에 전체 19위(0.883)에 머물렀습니다. 출력 한도를 32k로 늘려 다시 재니 잘림은 24개에서 9개로 줄었지만 점수는 0.59에서 0.63에 그쳤습니다(채점된 91문항 기준 63/91 = 0.692). **잘리는 문항은 무작위 표본이 아니라 어려운 문항입니다** — 잘림을 0으로 만들어도 0.65~0.67 부근으로 보입니다. 순위를 읽기 전에 잘림 수를 먼저 보되, 잘린 문항을 빼고 계산한 값을 실력으로 읽지 마십시오.
- **크기 말고 활성 파라미터를 보십시오.** 디코드 속도는 총 크기가 아니라 토큰마다 실제로 읽는 가중치에 지배됩니다. 순위상관이 활성 파라미터 -0.82 대 총 크기 -0.42 입니다. MoE 는 속도를 주지 **메모리를 아껴주지 않습니다** — 전문가 전부가 상주합니다. → [`results/ARCHITECTURE.md`](results/ARCHITECTURE.md)
- **라이선스를 먼저 봐야 합니다.** 품질 1위 모델은 Apache 2.0이 아니고, 후보 중 하나는 상업적 사용이 금지돼 있습니다.

## 결과 페이지

`docs/` 에 정적 사이트가 있습니다 — 개요·리그·측정 방법 세 장이고, 숫자는 전부
`results/` 에서 생성됩니다. 표보다 그림을 앞에 둔 구성입니다.

```bash
python3 automation/tools/make_site_data.py   # results/ → docs/data/site.json
cd docs && python3 -m http.server 8777       # http://localhost:8777
```

새 측정이 들어오면 생성기를 다시 돌려야 사이트 숫자가 따라옵니다. 사이트는 계산을
스스로 하지 않고 생성된 JSON 만 읽습니다 — 자바스크립트에서 다시 계산하면 표와 사이트가
서로 다른 숫자를 내놓게 되고, 그러면 어느 쪽이 맞는지 알 방법이 없습니다.

공개 주소는 <https://jdeun.github.io/gb10-llm-lab/> 이고, `main` 의 `/docs` 에서 서빙합니다.
main 에 병합된 내용만 사이트에 반영됩니다.

## 공개 저장소 규칙

이 저장소는 공개입니다. 커밋 전에 검사를 돌리십시오.

```bash
python3 automation/tools/check_public_leak.py               # 추적 파일 전체 검사
python3 automation/tools/check_public_leak.py selftest      # 패턴 자체를 검증
python3 automation/tools/check_public_leak.py install-hook  # pre-commit 훅으로 건다
```

**조직 고유 패턴은 이 저장소에 두지 않습니다.** 호스트명·도메인·그룹 경로·사람 식별자·
문서명 같은 것은 `~/.config/gb10-lab/leak-patterns.txt`(또는 `LAB_LEAK_PATTERNS`)에서
읽습니다. 찾아야 할 문자열을 품은 검사기를 공개 저장소에 올리면 그 검사기가 곧 유출원이
되기 때문입니다. 저장소에 남는 것은 형태만 기술하는 일반 패턴(키 모양, 주소 대역)입니다.

새 클론에서는 패턴 파일이 없다고 경고가 뜹니다. 조용히 통과하는 검사는 없는 검사보다
나쁘기 때문에 일부러 시끄럽게 했습니다.

`results/` 는 모델이 실제로 낸 출력이라 **다른 규칙으로 봅니다** — 명백한 비밀만 찾고,
모델이 스스로 썼을 수 있는 말은 보지 않습니다. 측정 기록은 증거라 검사를 통과시키려고
고치지 않습니다.

## 측정 방식

### 자동 실행

GB10의 user systemd 서비스(`lab-runner`)가 큐를 읽어 한 번에 하나씩 실행합니다.

```
큐에서 다음 항목 선택 → 가중치 다운로드 → 엔진 기동 → 측정 → 결과 커밋 → 모델 삭제
```

- **선택 순서:** ① 이미 받아둔 파일이 있는 항목(엔진 체인 유지) → ② 라이선스 등급(`free` → `conditional` → `non_commercial`) → ③ 다운로드 크기
- **다운로드 예산:** 주당 500 GB. 회사 네트워크 제한 때문이며, 저장소당 주 1회만 차감합니다.
- GB10은 **로컬 커밋까지만** 합니다. 원격 푸시와 PR은 사람이 확인한 뒤 진행합니다.
- 측정이 끝난 모델 파일은 자동으로 지웁니다. 다음 엔진이 같은 파일을 쓰면 남겨둡니다(`keep_for`).

### 측정 항목

| 단계 | 무엇을 재나 |
|---|---|
| capacity | 출력 길이를 늘려가며 한계 확인 |
| context | 512 / 2K / 8K / 32K / 60K 입력에서 정답을 내는지 |
| throughput | 단일 요청 생성 속도 (5회 반복) |
| concurrency | 동시 1·4·8·16명일 때 합계 처리량과 첫 응답 시간 |
| quality | MMLU-Pro, KMMLU, GSM8K, HRM8K, HumanEval, 툴 호출, 한국어 자유 답변 |

- **잘린 답은 오답과 따로 셉니다.** 생각이 길어 출력 한도에 걸린 것과 틀린 것은 다른 문제입니다.
- HumanEval은 네트워크를 끊은 도커 샌드박스에서 채점합니다.
- 한국어 자유 답변은 Mac의 Codex CLI가 모델 이름을 가리고 A/B 위치를 바꿔가며 비교합니다.
- 최종 후보는 `confirm` 프로필(문항 3배, 속도 5회 반복)로 다시 확인합니다.

### 결과 구조

```
results/<날짜>-<항목id>/
  README.md      측정 조건과 결과 표
  manifest.json  모델·엔진 리비전, 체크섬
  steps.json     단계별 성공/실패
  runs/          단계별 원시 응답과 집계
  concurrency*-summary.json
```

## 모델을 새로 추가할 때

**측정보다 라이선스 확인이 먼저입니다.**

1. Hugging Face에서 라이선스를 확인합니다. `other`로 나오면 LICENSE 원문을 읽습니다.
2. 재배포본이면 원본 모델의 라이선스도 봅니다. 재배포자가 원본보다 느슨한 조건을 붙일 수는 없습니다.
3. [`docs/licenses.md`](docs/licenses.md)에 모델명·라이선스·URL·확인한 조항을 적습니다.
4. 큐에 항목을 넣고 등급을 부여합니다.
   ```bash
   python3 automation/tools/tag_licenses.py configs/queue.json
   ```

절차 상세는 [`docs/licenses.md` §6](docs/licenses.md)에 있습니다.

## 저장소 구조

```
automation/tools/   실행기와 측정 도구 (lab_runner, lab_suite, quality_eval, judge_codex, recommend ...)
automation/systemd/ GB10 서비스 정의
automation/netwatch/ 네트워크 끊김 복구 watchdog
configs/queue.json  측정할 조합 (GB10 큐의 사본)
configs/models.json 후보 모델 목록
docs/               방법론·라이선스·후보·사고 기록
results/            측정 결과 묶음과 종합 표
benchmarks/         수동 측정용 CLI (초기 도구)
```

## 읽을 때 주의할 점

- 품질 점수는 **부분집합 zero-shot 정답률**입니다. 공식 리더보드 점수와 비교하면 안 됩니다.
- 속도는 짧은 프롬프트와 짧은 출력 기준입니다. 실제 사용 패턴(긴 문맥, 긴 답변)에서는 달라집니다.
- 외부에서 공개한 수치는 우리 측정과 구분해 표기합니다.
- `results/SUMMARY.md`와 `results/RECOMMENDATION.md`는 **생성물입니다.** 손으로 고치지 말고 `automation/tools/make_summary.py`·`recommend.py`를 다시 돌리십시오. `make_summary.py --check`는 표가 낡았으면 0이 아닌 값으로 끝납니다.
- 공개 저장소이므로 IP·호스트명·API 키는 들어가지 않습니다. 결과 공개 전에 자동으로 걸러냅니다.

## 개발 검증

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/validate_project.py
```

로컬 모의 HTTP/SSE와 예산 계산만 검사합니다. **CI 통과는 측정 결과의 정확성을 보증하지 않습니다.**
