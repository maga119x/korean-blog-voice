# AGENTS.md

이 저장소는 공개 스킬 `korean-blog-voice`의 원본이다. 관리 규칙은 [CONTRIBUTING.md](CONTRIBUTING.md)를 따른다.

- 배포 대상은 `skills/korean-blog-voice/`뿐이다. 수치를 바꾸면 SKILL.md·patterns.md·README.md를 함께 맞춘다.
- 수집한 블로그 원문·주소·닉네임, 특정 회사·고객 정보는 커밋하지 않는다.
- 변경 뒤 `python -m unittest discover -s tests`를 실행한다.
- 버전을 올릴 때 CHANGELOG.md와 `.claude-plugin/*.json`의 version을 함께 바꾼다.
