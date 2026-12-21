#!/usr/bin/env python3
"""ep034 v1 captions.json + SRT (lowercase + digits).
Native shots: Whisper base word starts, first-word smear replaced by
energy onsets. Dubbed shots: phrase onsets from dub plan, words spread
evenly across each phrase span. sh070 SRT-only; on screen once in
QuestionHold box from mid-question through freeze."""
import json, pathlib

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep034-doi-qua-chia-tay")
WORK = EP / "edit" / "build-v2"
TRIM_IN = {"sh010": 0.25, "sh020": 1.45, "sh030": 0.35, "sh040": 1.65,
           "sh050": 0.35, "sh060": 0.60, "sh065": 1.90, "sh070": 0.30}
LINE_END = {"sh010": 6.52, "sh020": 5.06, "sh030": 5.32, "sh040": 6.38,
            "sh050": 5.08, "sh060": 4.56, "sh065": 4.50, "sh070": 5.16}

def spread(words, start, end):
    step = (end - start) / len(words)
    return [(w, round(start + i * step, 2)) for i, w in enumerate(words)]

WORDS = {
    "sh010": [("vừa", 0.54), ("chia", 0.80), ("tay", 0.96), ("hôm", 1.16),
              ("qua,", 1.36), ("nó", 2.28), ("gửi", 2.38), ("bảng", 2.74),
              ("đòi", 2.98), ("3", 3.38), ("triệu", 3.66), ("8,", 3.92),
              ("tính", 4.96), ("cả", 5.14), ("5", 5.44), ("nghìn", 5.64),
              ("gửi", 5.82), ("xe.", 6.08)],
    "sh020": spread(["hết", "yêu", "thì", "tính", "cho", "sòng", "phẳng",
                     "em", "ạ,"], 1.80, 3.30)
             + spread(["anh", "không", "nuôi", "không", "vợ", "thằng",
                       "khác."], 3.84, 5.06),
    "sh030": [("tôi", 0.66), ("nhếch", 0.86), ("mép", 1.06), ("không", 1.28),
              ("thèm", 1.50), ("cãi,", 1.78), ("chuyển", 2.40), ("trả", 2.58),
              ("đủ", 2.84), ("từng", 3.04), ("đồng", 3.34), ("rồi", 4.08),
              ("làm", 4.16), ("thêm", 4.38), ("đúng", 4.68), ("một", 4.90),
              ("việc.", 5.10)],
    "sh040": [("tôi", 2.00), ("gửi", 2.14), ("nguyên", 2.42), ("bảng", 2.60),
              ("tính", 2.80), ("cho", 3.04), ("người", 3.20), ("yêu", 3.36),
              ("mới", 3.50), ("của", 3.68), ("nó,", 3.82), ("dặn", 4.62),
              ("đi", 4.82), ("chơi", 4.92), ("nhớ", 5.50), ("giữ", 5.62),
              ("vé", 5.82), ("xe.", 6.00)],
    "sh050": [("my", 0.65), ("ơi", 0.86), ("em", 1.00), ("sống", 1.26),
              ("thất", 1.46), ("đức", 1.70), ("vừa", 1.84), ("thôi,", 2.20),
              ("người", 2.94), ("yêu", 3.04), ("mới", 3.22), ("hủy", 3.42),
              ("chuyến", 3.66), ("đà", 3.94), ("lạt", 4.12), ("của", 4.30),
              ("anh", 4.54), ("rồi!", 4.70)],
    "sh060": spread(["ủa,", "tôi", "chỉ", "giúp", "hai", "người"], 0.96, 2.76)
             + spread(["sống", "sòng", "phẳng", "từ", "đầu", "thôi", "mà."],
                      2.78, 4.56),
    "sh065": spread(["chị", "tôi", "số", "hai"], 2.20, 3.04)
             + spread(["thì", "đúng", "không", "ai", "số", "một."],
                      3.40, 4.50),
}
SRT_LINES = {
    "sh010": ("vừa chia tay hôm qua, nó gửi bảng đòi 3 triệu 8,",
              "tính cả 5 nghìn gửi xe."),
    "sh020": ("hết yêu thì tính cho sòng phẳng em ạ,",
              "anh không nuôi không vợ thằng khác."),
    "sh030": ("tôi nhếch mép không thèm cãi,",
              "chuyển trả đủ từng đồng rồi làm thêm đúng một việc."),
    "sh040": ("tôi gửi nguyên bảng tính cho người yêu mới của nó,",
              "dặn đi chơi nhớ giữ vé xe."),
    "sh050": ("my ơi em sống thất đức vừa thôi,",
              "người yêu mới hủy chuyến đà lạt của anh rồi!"),
    "sh060": ("ủa, tôi chỉ giúp hai người",
              "sống sòng phẳng từ đầu thôi mà."),
    "sh065": ("chị tôi số hai thì đúng không ai số một.",),
    "sh070": ("bị đòi tình phí từng đồng —",
              "bạn trả cho êm hay gửi bảng giá cho người mới?"),
}
CAPTION_SHOTS = ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060", "sh065"]

report = json.loads((WORK / "build-report-v2.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}

captions, srt_cues = [], []
for shot in ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060", "sh065", "sh070"]:
    off = offsets[shot]
    if shot in CAPTION_SHOTS:
        words = WORDS[shot]
        end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
        for i, (text, t) in enumerate(words):
            s = round((off + t - TRIM_IN[shot]) * 1000)
            e = (round((off + words[i + 1][1] - TRIM_IN[shot]) * 1000)
                 if i + 1 < len(words) else end_ms)
            e = min(e, s + 700)  # don't hang captions in native pauses
            captions.append({"text": text, "startMs": s, "endMs": e,
                             "timestampMs": s, "confidence": 0.0})
        start_ms = round((off + words[0][1] - TRIM_IN[shot]) * 1000)
    else:
        start_ms = round((off + 0.60 - TRIM_IN[shot]) * 1000)
        end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
    srt_cues.append((shot, start_ms, end_ms, SRT_LINES[shot]))

(WORK / "captions.json").write_text(
    json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"captions.json: {len(captions)} words (sh010-sh065)")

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
srt_path = EP / "delivery" / "ep034-master-v2.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path} ({len(srt_cues)} cues)")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0, s - 50))} --> {srt_ts(e + 100)} | {' '.join(lines)}")
