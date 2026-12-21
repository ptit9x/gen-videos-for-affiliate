#!/usr/bin/env python3
"""ep033 v1 captions.json + SRT from script lines (lowercase + digits).
Word starts: Whisper base on approved clips, first-word smear replaced
by energy onsets. sh070 line SRT-only; on screen once in QuestionHold
box over freeze (ep032 precedent)."""
import json, pathlib

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep033-hop-lop-chia-deu")
WORK = EP / "edit" / "build-v1"
TRIM_IN = {"sh010": 0.30, "sh020": 0.00, "sh030": 0.10, "sh040": 0.30,
           "sh050": 0.40, "sh060": 0.00, "sh070": 0.30}
LINE_END = {"sh010": 4.84, "sh020": 4.35, "sh030": 5.46, "sh040": 4.63,
            "sh050": 5.88, "sh060": 4.94, "sh070": 5.70}

WORDS = {
    "sh010": [("đi", 0.60), ("họp", 0.78), ("lớp", 1.16), ("uống", 1.38),
              ("đúng", 1.64), ("chai", 1.86), ("nước", 2.06), ("lọc,", 2.18),
              ("lúc", 2.46), ("tính", 2.98), ("tiền", 3.18), ("bị", 3.48),
              ("bổ", 3.68), ("đều", 3.92), ("1", 4.12), ("triệu", 4.30),
              ("2.", 4.56)],
    "sh020": [("thôi", 0.02), ("my", 0.20), ("ơi,", 0.44), ("lâu", 1.12),
              ("không", 1.32), ("gặp,", 1.56), ("tính", 2.60), ("toán", 2.90),
              ("chia", 3.14), ("bill", 3.40), ("mất", 3.76), ("vui!", 4.06)],
    "sh030": [("tôi", 0.80), ("nhếch", 0.90), ("mép", 1.12), ("cười,", 1.36),
              ("thử", 1.78), ("xin", 2.46), ("tách", 2.78), ("riêng", 2.96),
              ("tiền", 3.30), ("bia", 3.50), ("xem", 3.86), ("nó", 4.42),
              ("nói", 4.64), ("câu", 4.86), ("gì.", 5.20)],
    "sh040": [("đi", 0.70), ("làm", 0.94), ("cả", 1.12), ("năm", 1.36),
              ("rồi", 1.64), ("mà", 1.90), ("chi", 2.18), ("li", 2.36),
              ("mấy", 2.46), ("đồng", 2.72), ("lẻ,", 2.86), ("sống", 3.46),
              ("bủn", 3.54), ("xỉn", 3.82), ("thế", 4.22), ("em?", 4.38)],
    "sh050": [("tôi", 0.83), ("chuyển", 0.92), ("đủ", 1.26), ("1", 1.50),
              ("triệu", 1.70), ("2,", 2.00), ("rồi", 2.80), ("gọi", 2.92),
              ("phục", 3.12), ("vụ", 3.34), ("gói", 3.56), ("4", 3.92),
              ("con", 4.14), ("tôm", 4.40), ("hùm", 4.72), ("mang", 4.98),
              ("về.", 5.46)],
    "sh060": [("sáng", 0.09), ("ra", 0.24), ("tôi", 0.38), ("bay", 0.62),
              ("khỏi", 0.98), ("nhóm", 1.28), ("lớp,", 1.52), ("còn", 2.20),
              ("báo", 2.28), ("ăn", 2.60), ("tôm", 2.84), ("xong", 3.10),
              ("nhìn", 3.32), ("tôi", 3.88), ("đầy", 4.14), ("tôn", 4.50),
              ("trọng.", 4.66)],
}
SRT_LINES = {
    "sh010": ("đi họp lớp uống đúng chai nước lọc,",
              "lúc tính tiền bị bổ đều 1 triệu 2."),
    "sh020": ("thôi my ơi, lâu không gặp,",
              "tính toán chia bill mất vui!"),
    "sh030": ("tôi nhếch mép cười,",
              "thử xin tách riêng tiền bia xem nó nói câu gì."),
    "sh040": ("đi làm cả năm rồi mà chi li mấy đồng lẻ,",
              "sống bủn xỉn thế em?"),
    "sh050": ("tôi chuyển đủ 1 triệu 2,",
              "rồi gọi phục vụ gói 4 con tôm hùm mang về."),
    "sh060": ("sáng ra tôi bay khỏi nhóm lớp,",
              "còn báo ăn tôm xong nhìn tôi đầy tôn trọng."),
    "sh070": ("đi ăn không nhậu mà bị chia đều —",
              "bạn ngậm ngùi trả hay gói đồ mang về?"),
}
CAPTION_SHOTS = ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060"]

report = json.loads((WORK / "build-report-v1.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}

captions, srt_cues = [], []
for shot in ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060", "sh070"]:
    off = offsets[shot]
    if shot in CAPTION_SHOTS:
        words = WORDS[shot]
        end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
        for i, (text, t) in enumerate(words):
            s = round((off + t - TRIM_IN[shot]) * 1000)
            e = (round((off + words[i + 1][1] - TRIM_IN[shot]) * 1000)
                 if i + 1 < len(words) else end_ms)
            captions.append({"text": text, "startMs": s, "endMs": e,
                             "timestampMs": s, "confidence": 0.0})
        start_ms = round((off + words[0][1] - TRIM_IN[shot]) * 1000)
    else:
        start_ms = round((off + 0.70 - TRIM_IN[shot]) * 1000)
        end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
    srt_cues.append((shot, start_ms, end_ms, SRT_LINES[shot]))

(WORK / "captions.json").write_text(
    json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"captions.json: {len(captions)} words (sh010-sh060)")

def srt_ts(ms):
    ms = int(round(ms))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

out, prev_end = [], 0
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    s2 = max(prev_end, s - 50)
    e2 = e + 100
    out.append(f"{i}\n{srt_ts(s2)} --> {srt_ts(e2)}\n" + "\n".join(lines) + "\n")
    prev_end = e2
srt_path = EP / "delivery" / "ep033-master-v1.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path} ({len(srt_cues)} cues)")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0, s - 50))} --> {srt_ts(e + 100)} | {' '.join(lines)}")
