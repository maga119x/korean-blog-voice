#!/usr/bin/env python3
"""블로그 초안의 말투 지표를 세어 사람 블로그 기준선과 비교한다.

표준 라이브러리만 쓴다. 사용:
  python check_voice.py 초안.md [--genre info|review|diary] [--json]
기준선(references/baselines.json)은 2019~2022년 네이버 블로그 사람 글(19개 주제)과
GPT·Claude·DeepSeek 대조 글을 이 스크립트와 같은 함수로 센 값이다.
"""
import argparse, json, math, os, re, sys

ADVICE = [
    r"(하시면|시면|으면|면) (돼요|됩니다|되세요|된답니다)",
    r"(어|아|해) ?보(세요|시길|시기 바랍니다|시는 걸|시는 것을)",
    r"(추천|권장|권해)(드려요|드립니다|해요|합니다|드리고)",
    r"(는|은|하는) ?(게|것이|편이) (좋아요|좋습니다|좋겠|나아요|낫습니다)",
    r"(어야|아야|해야) (해요|합니다|돼요|됩니다)",
    r"(하세요|으세요|세요|십시오)[.!~ ]*$",
]
REASON = r"(니까|어서|아서|해서|때문|거든|라서|이라서|므로|덕분|그래야)"
CAN = r"(ㄹ|을|할|볼|갈|쓸|될|줄|올|살|만들|받을|찾을|고를|느낄|즐길|얻을|줄일|막을|높일|나눌) 수(도)? (있어요|있습니다|있죠|있답니다|있거든요|있으니|있는데요|있겠죠|있을 거예요)"
IMPORTANT = r"(중요|필요)(해요|합니다|하죠|하답니다|할 수 있어요)"
WORTH = r"(살펴|고려해|확인해|비교해|따져|챙겨|체크해|알아|시도해|참고해|눈여겨|생각해|활용해|사용해|이용해|도전해|노려) ?볼 ?만(해요|합니다|하다|하죠)"
PREVIEW = r"((오늘은|이번에는|이번 글에서는|이번 포스팅에서는|이번 포스팅은|오늘 포스팅은|이 글에서는|오늘 글은).{0,70}(게요|겠습니다|려고 해요|려고 합니다|려 합니다|봅니다|드려요|드립니다|합니다))|(알아볼게요|알아보겠습니다|소개해 ?드릴게요|소개할게요|소개하겠습니다|정리해 ?볼게요|정리할게요|정리해 ?보겠습니다|정리해 ?드릴게요|알려 ?드릴게요|알려 ?드리겠습니다|살펴볼게요|살펴보겠습니다|공유해 ?드릴게요|이야기해 ?볼게요|포스팅해 ?볼게요)"
REPORT_CONN = ["나아가", "아울러", "더욱이", "결론적으로", "요약하면", "이를 통해", "이처럼"]
DAILY_CONN = ["그리고", "그래서", "그런데", "근데", "그래도", "또", "일단", "그럼", "그러면", "하지만", "다만", "물론", "참고로", "사실", "그냥", "이제", "아무튼", "혹시", "게다가", "특히", "또한"]
AI_WORDS = r"(확인(해|하|합)|중요(해|합|하)|먼저|(해|아|어) ?두(면|세요|시면|는 게)|기보다|도움이 (돼|됩|될)|면 좋(아요|습니다|겠)|게 좋(아요|습니다)|줄일 수|고르(는|기)|고를 때|다양한|효과적|꼼꼼하게|꼼꼼히|핵심은|포인트는|필수적|최적의)"
HUMAN_MARK = r"(네요|는데요|것 같|거 같|정말|진짜|역시|생각보다|꽤|\.\.|…|\()"

def clean(text):
    text = re.sub(r"(?m)^#{1,6}\s.*$", "", text)          # 소제목 줄 제외
    text = re.sub(r"(?m)^\s*[-*•]\s+", "", text)
    text = re.sub(r"(?m)^\s*\d+[.)]\s+", "", text)
    text = text.replace("**", "")
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)       # 마크다운 이미지
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)   # 링크 글자만
    text = re.sub(r"(?m)^\[(사진|스티커|구분선|지도|링크|영상|표|기타|/글)[^\]]*\]$", "", text)
    return text

def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]

END_LINE = re.compile(r"(요|다|죠|까|네|니다|ㅎ+|ㅋ+|ㅠ+|ㅜ+|[.!?~…]|[🌀-🫿♡♥^])[\s\"'”’)]*$")

def sentences(text):
    """줄 끝이 문장 끝 어미·기호면 문장을 끊고, 아니면 다음 줄과 잇는다(블로거의 줄바꿈 대응)."""
    out = []
    for para in paragraphs(text):
        chunks, cur = [], ""
        for line in para.splitlines():
            line = line.strip()
            if not line:
                continue
            cur = (cur + " " + line).strip()
            if END_LINE.search(line):
                chunks.append(cur); cur = ""
        if cur:
            chunks.append(cur)
        for ch in chunks:
            for s in re.split(r"(?<=[.!?…])\s+", ch):
                s = s.strip()
                if len(s) >= 2:
                    out.append(s)
    return out

def level(s):
    t = re.sub(r"[\s.!?~^;:)(ㅎㅋㅠㅜ♡♥\U0001F300-\U0001FAFF☀-➿,\"'”’]+$", "", s)
    if re.search(r"(니다|니까|십시오|답니다|랍니다)$", t): return "합니다체"
    if re.search(r"(요|죠|지요)$", t): return "해요체"
    if re.search(r"(다|라|냐|자|구나|군|더라|느냐)$", t): return "해라체"
    if re.search(r"(어|아|지|네|야|거든|잖아|는데|던데|걸|게|래)$", t): return "해체"
    return None

def metrics(raw):
    text = clean(raw)
    flat = re.sub(r"\s+", " ", text)
    chars = len(re.sub(r"\s", "", text)) or 1
    ss = sentences(text)
    n = len(ss) or 1
    lv = [level(s) for s in ss]
    core = [x for x in lv if x]
    cnt = {k: core.count(k) for k in ["해요체", "합니다체", "해라체", "해체"]}
    tot = len(core) or 1
    runs, run = [], 1
    for a, b in zip(core, core[1:]):
        if a == b: run += 1
        else: runs.append(run); run = 1
    runs.append(run if core else 0)
    adv = [i for i, s in enumerate(ss) if any(re.search(p, s) for p in ADVICE)]
    with_reason = 0
    for i in adv:
        nxt = ss[i + 1] if i + 1 < len(ss) else ""
        if re.search(REASON, ss[i]) or re.search(r"(거든요|때문|그래야|그러면|그럼)", nxt):
            with_reason += 1
    starts = [s.split(" ")[0].rstrip(",") for s in ss]
    daily = sum(1 for w in starts if w in DAILY_CONN)
    lens = [len(s) for s in ss] or [0]
    mean = sum(lens) / len(lens)
    sd = math.sqrt(sum((x - mean) ** 2 for x in lens) / len(lens)) if lens else 0
    paras = paragraphs(text)
    spp = n / (len(paras) or 1)
    first3 = " ".join(ss[:3])
    return {
        "글자 수": chars,
        "문장 수": len(ss),
        "권유 문장(1,000자당)": round(len(adv) * 1000 / chars, 2),
        "권유 중 근거 동반 비율": round(with_reason / len(adv), 2) if adv else None,
        "'~할 수 있어요'(1,000자당)": round(len(re.findall(CAN, flat)) * 1000 / chars, 2),
        "'중요·필요해요'(1,000자당)": round(len(re.findall(IMPORTANT, flat)) * 1000 / chars, 2),
        "'~해 볼 만해요' 맺음말(개)": len(re.findall(WORTH, flat)),
        "예고형 도입(첫 3문장)": bool(re.search(PREVIEW, first3)) or bool(re.search(r"^(오늘은|이번 글에서는|이번 포스팅에서는)", first3)),
        "문두 일상 접속어(10문장당)": round(daily * 10 / n, 2),
        "보고서형 접속어(개)": sum(flat.count(w) for w in REPORT_CONN),
        "AI 안내 어휘(1,000자당)": round(len(re.findall(AI_WORDS, flat)) * 1000 / chars, 2),
        "생활어 표지(1,000자당)": round(len(re.findall(HUMAN_MARK, flat)) * 1000 / chars, 2),
        "'-더라고요'(1,000자당)": round(len(re.findall(r"더라고요|더라구요", flat)) * 1000 / chars, 2),
        "'~거든요'(개)": len(re.findall(r"거든요", flat)),
        "최다 화계 비율": round(max(cnt.values()) / tot, 2) if core else None,
        "화계 비율": {k: round(v / tot, 2) for k, v in cnt.items()},
        "화계 전환(10문장당)": round(sum(1 for a, b in zip(core, core[1:]) if a != b) * 10 / max(1, len(core) - 1), 2),
        "같은 화계 최장 연속": max(runs) if runs else 0,
        "문장 평균 길이(자)": round(mean, 1),
        "문장 길이 변동계수": round(sd / mean, 2) if mean else None,
        "문단당 문장": round(spp, 2),
        "쉼표 포함 문장 비율": round(sum(1 for x in ss if "," in x) / n, 2),
        "1인칭(1,000자당)": round(len(re.findall(r"(^|\s)(저는|제가|저도|저희|나는|내가|우리)", flat)) * 1000 / chars, 2),
        "질문 문장 비율": round(sum(1 for x in ss if x.rstrip(" ~!.ㅎㅋ").endswith("?")) / n, 2),
    }

CHECK = [   # (지표, 방향) 방향: high=클수록 AI 쪽, low=작을수록 AI 쪽
    ("권유 문장(1,000자당)", "high"), ("'~할 수 있어요'(1,000자당)", "high"), ("'중요·필요해요'(1,000자당)", "high"),
    ("'~해 볼 만해요' 맺음말(개)", "high"), ("보고서형 접속어(개)", "high"), ("AI 안내 어휘(1,000자당)", "high"),
    ("생활어 표지(1,000자당)", "low"), ("'-더라고요'(1,000자당)", "high"),
    ("'~거든요'(개)", "high"), ("문두 일상 접속어(10문장당)", "low"), ("최다 화계 비율", "high"),
    ("같은 화계 최장 연속", "high"), ("문단당 문장", "high"), ("문장 길이 변동계수", "low"), ("권유 중 근거 동반 비율", "low"), ("쉼표 포함 문장 비율", "high"),
]

def judge(m, base, genre):
    h = base["human"][genre]; a = base["ai"]
    res = []
    for k, d in CHECK:
        v = m.get(k)
        if v is None or k not in h: continue
        p = h[k]  # [p10,p25,p50,p75,p90]
        aim = a.get(k, [None] * 5)[2]
        if d == "high":
            st = "AI 쪽" if v > p[4] else "주의" if v > p[3] else "정상"
        else:
            st = "AI 쪽" if v < p[0] else "주의" if v < p[1] else "정상"
        res.append({"지표": k, "값": v, "사람 25~75%": [p[1], p[3]], "사람 중앙값": p[2], "AI 중앙값": aim, "판정": st})
    if m["예고형 도입(첫 3문장)"]:
        res.append({"지표": "예고형 도입", "값": True, "판정": "AI 쪽"})
    if m["'~해 볼 만해요' 맺음말(개)"]:
        res.append({"지표": "'~해 볼 만해요' 사용", "값": m["'~해 볼 만해요' 맺음말(개)"], "판정": "고칠 것"})
    return res

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--genre", default="info", choices=["info", "review", "diary", "all"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raw = open(a.file, encoding="utf-8").read()
    m = metrics(raw)
    bp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "baselines.json")
    base = json.load(open(bp, encoding="utf-8")) if os.path.exists(bp) else None
    out = {"metrics": m, "checks": judge(m, base, a.genre) if base else []}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1)); return
    print(f"글자 {m['글자 수']}(공백 제외) · 문장 {m['문장 수']} · 화계 {m['화계 비율']}")
    if m["글자 수"] < 600:
        print("※ 600자 미만이라 1,000자당 지표가 한두 문장에 크게 흔들립니다. 판정은 참고만 하세요.")
    for c in out["checks"]:
        rng = f" (사람 {c['사람 25~75%'][0]}~{c['사람 25~75%'][1]}, AI 중앙 {c['AI 중앙값']})" if "사람 25~75%" in c else ""
        print(f"[{c['판정']}] {c['지표']}: {c['값']}{rng}")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
