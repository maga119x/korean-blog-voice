# 관리 방법

## 구조

```
skills/korean-blog-voice/      배포되는 스킬 (이 폴더만 에이전트가 읽음)
  SKILL.md                     작업 순서·핵심 규칙·하지 않을 것
  references/patterns.md       지표별 수치와 바꿔 쓰기 예시
  references/research.md       분석 방법·학술 근거·한계
  references/baselines.json    점검 스크립트 기준선(분위수)
  scripts/check_voice.py       말투 점검기(표준 라이브러리만)
.claude-plugin/                Claude Code 플러그인·마켓플레이스 정의
scripts/install.*              로컬 스킬 폴더에 링크로 설치
tests/                         점검기 회귀 시험
```

## 바꿀 때 지킬 것

- 규칙을 고치면 `SKILL.md`, `patterns.md`, `README.md`의 수치가 서로 맞는지 확인합니다.
- 점검기 지표를 바꾸면 `baselines.json`도 같은 함수로 다시 계산해야 합니다. 기준선과 세는 방식이 다르면 판정이 틀어집니다.
- 수집한 블로그 원문, 블로그 주소·닉네임은 저장소에 넣지 않습니다. 예시 문장은 새로 씁니다.
- 경험·후기를 지어내게 하는 규칙은 넣지 않습니다.

## 시험

```
python -m unittest discover -s tests
```

## 배포

1. `CHANGELOG.md`에 변경 내용을 적고 `.claude-plugin/plugin.json`, `marketplace.json`의 `version`을 올립니다.
2. 커밋하고 `main`에 push합니다. 태그 `vX.Y.Z`를 붙입니다.
3. 링크 방식으로 설치한 로컬 스킬은 `git pull`만 하면 갱신됩니다.
