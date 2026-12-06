# 규칙의 근거와 한계

규칙의 1차 근거는 우리 말뭉치 비교다. 학술 자료는 방향이 같은지 확인하는 보강 근거로 쓴다. 한국어 블로그 문체를 직접 다룬 국어학 연구와 LLM의 권유 과다·예고형 도입을 측정한 연구는 2026-12-06 조사에서 찾지 못했다.

## 목차

1. 우리 말뭉치와 분석 방법
2. 규칙별 근거
3. 참고문헌
4. 한계

## 1. 우리 말뭉치와 분석 방법

- 사람 글: 2019~2022년 네이버 블로그 988편(19개 주제, 블로그당 최대 3편). 광고 의심 38편과 너무 짧은 글 2편을 빼고 948편(정보형 449·후기형 396·일기·감상 103)을 기준선으로 썼다. 본문은 SmartEditor 구성 순서(글·사진·소제목·굵게·빈 줄)를 살려 수집했고 분석 뒤 지웠다. 첫 수집은 727번째 글에서 멈췄는데, 정상 글 화면의 `로그인이 필요합니다` 문구를 차단으로 잘못 판정한 것이었다. 판정을 고쳐 나머지 262편을 2026-12-06에 모두 읽었다(삭제·비공개·작성일 불일치 0편, 대체 글 0편).
- AI 글: GPT 76편·Claude 76편·DeepSeek 38편(모두 190편), 같은 19개 주제, 요청문 네 가지(P1 자연스럽게 1,200~1,800자, P2 짧은 요청, P3 "AI가 쓴 티가 나지 않게, 실제 네이버 블로거가 쓴 것처럼", P4 정보성 포스팅).
- 형태소 분석: kiwipiepy 0.25. 문장마다 종결어미로 화계(해요체·합니다체·해라체·해체·명사형 조각)를 나눴다.
- 판별력: 지표별 순위 AUC(0.5=구분 못 함, 1=완전 구분), 로지스틱 회귀 5겹 교차검증, 요청문 하나를 빼고 학습해 빠진 요청문 글을 맞히는 검증(leave-prompt-out).
- 특징어: Monroe 외(2008)의 정보적 디리클레 사전분포 로그 오즈 z점수로 형태소·어미·문두 접속어를 비교했다. 글 단위 등장 비율을 함께 봐서 몇 편에 몰린 표현을 걸렀다.

## 2. 규칙별 근거

| 규칙 | 우리 말뭉치 | 학술 근거 | 강도 |
|---|---|---|---|
| 권유 줄이기 | 1,000자당 사람 0 vs AI 5.0, AUC 0.96, P3에서도 0.94 | 직접 연구 없음. 간접: ChatGPT 논설문은 독자 관여 표지·개인적 여담이 적음(Jiang & Hyland 2025), 지시 조정 모델은 정보 밀집 문체(Reinhart 외 2025) | 말뭉치 강함, 학술 약함 |
| 안내문 어휘 밀도 | 묶음 1,000자당 사람 0.4 vs AI 8.5, 단어별 3~38배 | LLM 이후 특정 문체 어휘 급증(Kobak 외 2025), 지시 조정 모델의 명사화 1.5~2배(Reinhart 외 2025) | 중간~강함 |
| 어미 섞기 | 명사형 조각 36% vs 11%, 최다 화계 사람 0.73 vs Claude 0.94·DeepSeek 0.93(GPT는 해요·합니다 번갈기 0.63) | LLM은 한 격식 화계로 몰림(Kim & Lee 2026, 프리프린트), 게시글은 해요체·하십시오체 혼용이 기본(이정복 2003), 합니다체는 격식 제시 태도(Brown 2015) | 강함 |
| 문장 길이 분산 | 변동계수 0.63 vs 0.43, 짧은 문장 18.4% vs 6% | LLM 문장 길이가 더 균일(Kim & Lee 2026; Muñoz-Ortiz 외 2024) | 강함 |
| 쉼표 줄이기 | 쉼표 포함 문장 14% vs 23% | 사람 에세이 26% vs LLM 61%(Park 외 2025 KatFishNet). Kim & Lee(2026)는 쉼표 차이가 지름길 편향일 수 있다고 지적 | 중간 |
| 짧은 문단 | 문단당 1.9 vs 2.8문장, 줄 22자 vs 118자 | 직접 연구 없음. 네이버 모바일 편집 관행 | 말뭉치만 |
| 생활어·감탄·추측 표지 | 표지 묶음 9.4 vs 0.9, `~네요` 30% vs 1% 글 | 통신 언어는 글말이면서 입말(이정복 2003), 관여성 차원(Biber 1988, 1993), ChatGPT 글은 질문·여담 적음(Jiang & Hyland 2025) | 중간~강함 |
| 일상 접속어 | `근데` 21% vs 0, `그래서` 36% vs 11% | 구어에서 접속부사가 담화표지로 쓰임(김미선 2008; 김한그린 2020), LLM은 격식 담화표지 과다(Kim & Lee 2026) | 강함 |
| `-더라고요` 뿌리기 금지 | DeepSeek은 사람의 3배 넘게 쓰며 경험을 지어냄(GPT는 0), 다른 짜임은 그대로 | `-더라고요`는 화자가 직접 새로 깨달은 경험을 나눌 때 씀(김서형 2013; Chung 2007; Lee 2013). 경험이 없는 글에서는 의미상 맞지 않음 | 중간 |
| 예고형 도입 피하기 | 사람 4% vs AI 31%(Claude 57%) | 직접 연구 없음. 글마다 도입을 바꾸라는 균질화 연구(Padmakumar & He 2024; Agarwal 외 2025)가 간접 근거 | 말뭉치만 |
| 이모티콘·`ㅎㅎ` 조절 | 사람 35~42% 글, AI 0 | 반복 개수가 감정 해석을 바꿈(Kang 외 2022) | 중간 |

## 3. 참고문헌

- Agarwal, D., Naaman, M., & Vashistha, A. (2025). AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances. CHI 2025. doi:10.1145/3706598.3713564
- Biber, D. (1988). Variation across Speech and Writing. Cambridge University Press. doi:10.1017/CBO9780511621024
- Biber, D. (1993). Using Register-Diversified Corpora for General Language Studies. Computational Linguistics 19(2), 219–241.
- Brown, L. (2015). Revisiting "polite" -yo and "deferential" -supnita speech style shifting in Korean from the viewpoint of indexicality. Journal of Pragmatics 79, 43–59.
- Chung, K.-S. (2007). Spatial deictic tense and evidentials in Korean. Natural Language Semantics 15(3), 187–219.
- Jiang, F. K., & Hyland, K. (2025). Does ChatGPT write like a student? Engagement markers in argumentative essays. Written Communication 42(3), 463–492. doi:10.1177/07410883251328311
- Kang, C. 외 (2022). Korean Emoticons: Understanding How Subtle Emotional Differences Are Evoked Online. CSCW '22 Companion. doi:10.1145/3500868.3559463
- Kim, S., & Lee, S. (2026). Beyond Surface Cues: Robust LLM-Generated Korean Text Detection. arXiv:2610.22940 (프리프린트, 심사 전).
- Kobak, D. 외 (2025). Delving into LLM-assisted writing in biomedical publications through excess vocabulary. Science Advances 11(27). doi:10.1126/sciadv.adt3813
- Lee, J. (2013). Temporal constraints on the meaning of evidentiality. Natural Language Semantics 21(1), 1–41.
- Lijffijt, J. 외 (2016). Significance testing of word frequencies in corpora. Digital Scholarship in the Humanities 31(2), 374–397. doi:10.1093/llc/fqu064
- Monroe, B. L., Colaresi, M. P., & Quinn, K. M. (2008). Fightin' Words. Political Analysis 16(4), 372–403. doi:10.1093/pan/mpn018
- Muñoz-Ortiz, A., Gómez-Rodríguez, C., & Vilares, D. (2024). Contrasting Linguistic Patterns in Human and LLM-Generated News Text. Artificial Intelligence Review 57, 265. doi:10.1007/s10462-024-10903-2
- Padmakumar, V., & He, H. (2024). Does Writing with Language Models Reduce Content Diversity? ICLR 2024.
- Park, S. 외 (2025). KatFishNet: Detecting LLM-Generated Korean Text through Linguistic Feature Analysis. ACL 2025, 21189–21222. doi:10.18653/v1/2025.acl-long.1030
- Reinhart, A. 외 (2025). Do LLMs write like humans? Variation in grammatical and rhetorical styles. PNAS 122, e2422455122. doi:10.1073/pnas.2422455122
- 김미선 (2008). 접속부사의 화용 기능 연구. 화법연구 13, 97–122. doi:10.18625/jsc.2008..13.97
- 김서형 (2013). '-더라고요'의 의미와 그 기능. 한어문교육 28, 465–487.
- 김한그린 (2020). 구어 말뭉치에서의 담화 표지 '그런데'의 담화 기능 연구. 언어와 문화 16(3), 31–52. doi:10.18842/klaces.2020.16.3.002
- 이정복 (2003). 통신 언어의 표준 화법. 새국어생활 13(1), 국립국어원.

## 4. 한계

- 사람 글은 2019~2022년(2022년이 절반 이상) 네이버 블로그다. 일기·감상 기준선은 103편으로 정보·후기형보다 작다.
- 첫 수집 원문은 분석 뒤 지웠으므로, 점검 스크립트 기준선의 전체·정보형·후기형은 주제 1~14 분위수와 주제 15~19 새 글 값을 혼합분포로 합친 근사값이다(`baselines.json`의 `human_old_topics1_14`에 합치기 전 값). 형태소 분석 수치는 글별 결과를 보관해 두어 정확히 합쳤다. 구절 빈도(1,000자당)는 글자 수 가중으로 합친 근사값이다.
- AI 글은 2026년 모델 세 종류, 요청문 네 가지다. 모델마다 버릇이 달라(예: GPT는 `-더라고요` 0, DeepSeek은 사람의 3배) 모델 하나만 보고 규칙을 정하면 틀린다. 다른 모델·요청문에서는 수치가 달라질 수 있다. DeepSeek 글은 분량을 맞추려고 문단을 덧붙인 두 단계 결과물이고 P1에 지어낸 1인칭 경험이 들어 있다.
- 사람 글에는 사진이 있고 AI 글에는 없다. 사진·굵게 같은 서식 지표는 말투 판정에서 빼고 참고로만 쓴다.
- 점검 스크립트는 표준 라이브러리 정규식으로 센다. 형태소 분석 결과와 세는 방식이 달라 같은 지표라도 절댓값이 조금 다르다. 기준선은 스크립트와 같은 함수로 계산했으므로 판정에는 문제가 없다.
- 사람 기준선 범위 안이라고 좋은 글은 아니다. 사실, 독자 질문에 대한 답, 제목은 따로 본다.
