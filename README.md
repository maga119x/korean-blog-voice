# korean-blog-voice

한국어 블로그 글(특히 네이버 블로그형 정보·후기 글)을 **사람 블로거가 쓴 듯한 말투**로 쓰거나 고치게 하는 AI 에이전트 스킬입니다. Claude Code, Codex 같은 에이전트가 읽는 `SKILL.md` 형식이며, 말투 지표를 숫자로 재는 점검 스크립트가 들어 있습니다.

> AI가 쓴 블로그 글은 단어 몇 개가 아니라 **글의 짜임**에서 티가 납니다. 권하는 문장이 많고, 해요체·합니다체만 쓰고, 문단이 길고, 생활어가 없습니다. "AI 티 안 나게 써 줘"라고 요청해도 이 짜임은 그대로 남았습니다.

## 무엇을 근거로 만들었나

2019~2022년 네이버 블로그 사람 글 948편(19개 주제: 정보형 449·후기형 396·일기·감상 103)과 GPT·Claude·DeepSeek이 요청문 네 가지로 쓴 대조 글 190편을 형태소 단위로 비교했습니다.

| 지표 (중앙값) | 사람 | AI |
|---|---|---|
| 1,000자당 권하는 문장 (`~하세요`, `~해 보세요`, `~게 좋아요`) | 0 | 5.0 |
| 1,000자당 안내문 어휘 (`확인`, `먼저`, `~해 두면`, `~기보다`, `도움이 돼요`) | 0.4 | 8.5 |
| 명사형·조각으로 끝나는 문장 | 36% | 11% |
| 15자 이하 짧은 문장 | 18% | 6% |
| 문단당 문장 수 | 1.9 | 2.8 |
| `~네요`를 쓴 글 | 30% | 1% |

권하는 문장 밀도 하나만으로 사람 글과 AI 글을 약 96% 가려냈습니다(AUC 0.96). 자세한 수치와 학술 근거는 [`references/patterns.md`](skills/korean-blog-voice/references/patterns.md), [`references/research.md`](skills/korean-blog-voice/references/research.md)에 있습니다. 수집한 블로그 원문은 분석 뒤 지웠고, 저장소에는 집계 수치와 새로 쓴 예시 문장만 들어 있습니다.

## 설치

### Claude Code (플러그인 마켓플레이스)

```
/plugin marketplace add maga119x/korean-blog-voice
/plugin install korean-blog-voice@korean-blog-voice
```

### skills CLI (Claude Code·Codex·Cursor 등)

```
npx skills add maga119x/korean-blog-voice
```

### 직접 복사

`skills/korean-blog-voice` 폴더를 에이전트의 스킬 폴더(예: `~/.claude/skills/`, `~/.codex/skills/`)에 넣습니다. 이 저장소를 받아 두고 [`scripts/install.ps1`](scripts/install.ps1)(Windows) 또는 [`scripts/install.sh`](scripts/install.sh)(macOS·Linux)를 실행하면 스킬 폴더에 링크로 연결되어, 저장소를 `git pull` 하면 스킬도 함께 갱신됩니다.

## 사용

에이전트에게 이렇게 요청합니다.

```
korean-blog-voice 스킬로 이 블로그 초안의 말투를 점검하고 자연스럽게 고쳐줘.
```

점검 스크립트만 따로 쓸 수도 있습니다(Python 3.9+, 표준 라이브러리만 사용).

```
python skills/korean-blog-voice/scripts/check_voice.py 초안.md --genre info   # info | review | diary | all
```

`[AI 쪽]`은 사람 글 90% 범위를 벗어난 값, `[주의]`는 75% 범위를 벗어난 값입니다. 수치는 증상을 찾는 도구이지 목표 점수가 아닙니다.

## 이 스킬이 하지 않는 것

- 경험·후기·빈도를 지어내 사람인 척하기(`-더라고요`, `저는 ~했어요` 뿌리기)
- 제목 고치기, 맞춤법 교정, 내용 추가·삭제
- 사실·가격·조건 바꾸기

## 한계

- 사람 글은 2019~2022년 네이버 블로그 검색 상위 글입니다(2022년 글이 절반 이상). 다른 플랫폼·시기에서는 수치가 다를 수 있습니다.
- AI 대조 글은 2026년 모델 세 종류, 요청문 네 가지입니다.
- 점검 스크립트는 정규식으로 세는 근사치입니다. 기준선 범위 안이라고 좋은 글인 것은 아닙니다.

## 기여·관리

변경 기록은 [CHANGELOG.md](CHANGELOG.md), 관리 방법은 [CONTRIBUTING.md](CONTRIBUTING.md)를 봐 주세요. 어색한 출력 사례나 새 AI 말투 패턴은 이슈로 알려 주시면 반영합니다.

## 라이선스

[MIT](LICENSE)
