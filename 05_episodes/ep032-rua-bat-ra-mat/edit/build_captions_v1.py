#!/usr/bin/env python3
"""ep032 v1 captions.json + SRT from script lines (lowercase + digits).
Word starts: Whisper base on approved clips, first-word smear replaced
by energy onsets (sh010 0.15, sh030 0.50). sh070 line SRT-only; on
screen once in QuestionHold box over freeze (ep031 precedent)."""
import json, pathlib

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep032-rua-bat-ra-mat")
WORK = EP / "edit" / "build-v1"
TRIM_IN = {"sh010": 0.00, "sh020": 0.45, "sh030": 0.10, "sh040": 0.00,
           "sh050": 0.25, "sh060": 0.40, "sh070": 0.00}
LINE_END = {"sh010": 5.10, "sh020": 4.40, "sh030": 4.66, "sh040": 5.02,
            "sh050": 6.10, "sh060": 5.64, "sh070": 4.80}

WORDS = {
    "sh010": [("4", 0.15), ("mâm", 0.38), ("bát", 1.02), ("ngày", 1.18),
              ("ra", 1.36), ("mắt,", 1.62), ("3", 2.18), ("bà", 2.34),
              ("cô", 2.54), ("ngồi", 2.74), ("bấm", 3.04), ("điện", 3.30),
              ("thoại", 3.48), ("để", 3.74), ("mình", 4.22), ("tôi", 4.44),
              ("rửa.", 4.72)],
    "sh020": [("mẹ", 0.84), ("anh", 1.16), ("chỉ", 1.30), ("thử", 1.46),
              ("con", 1.62), ("dâu", 1.76), ("tương", 1.92), ("lai", 2.08),
              ("tí", 2.32), ("thôi,", 2.46), ("em", 2.66), ("chịu", 3.28),
              ("khó", 3.48), ("rửa", 3.62), ("lấy", 3.88), ("điểm", 3.98),
              ("nhé.", 4.18)],
    "sh030": [("tôi", 0.50), ("nhếch", 0.74), ("mép", 0.94), ("cười", 1.16),
              ("vâng", 1.44), ("ạ,", 1.64), ("rồi", 2.18), ("mở", 2.28),
              ("điện", 2.48), ("thoại", 2.68), ("thuê", 2.88), ("luôn", 3.14),
              ("thợ", 3.32), ("dọn", 3.56), ("theo", 3.84), ("giờ", 4.04),
              ("tới", 4.26), ("rửa.", 4.42)],
    "sh040": [("ơ", 0.05), ("kìa", 0.68), ("my,", 0.86), ("sao", 1.88),
              ("em", 2.12), ("gọi", 2.20), ("người", 2.38), ("ngoài", 2.56),
              ("vào", 2.86), ("rửa", 2.98), ("rồi", 3.26), ("bắt", 3.66),
              ("anh", 3.84), ("trả", 3.98), ("250", 4.18), ("nghìn?", 4.46)],
    "sh050": [("tôi", 0.58), ("bảo", 1.16), ("em", 1.38), ("lấy", 1.66),
              ("điểm", 1.90), ("con", 2.12), ("dâu", 2.28), ("biết", 2.60),
              ("quản", 2.74), ("lý,", 3.00), ("còn", 3.76), ("anh", 4.06),
              ("trả", 4.30), ("tiền", 4.62), ("lấy", 4.92), ("điểm", 5.26),
              ("rể", 5.52), ("hiền.", 5.74)],
    "sh060": [("tối", 0.72), ("anh", 1.16), ("ấy", 1.34), ("đòi", 1.52),
              ("chia", 1.72), ("tay,", 1.90), ("sáng", 2.80), ("ra", 3.02),
              ("chị", 3.18), ("dâu", 3.38), ("anh", 3.60), ("ấy", 3.76),
              ("lén", 4.02), ("nhắn", 4.34), ("xin", 4.60), ("tên", 4.90),
              ("ứng", 5.02), ("dụng.", 5.24)],
}
SRT_LINES = {
    "sh010": ("4 mâm bát ngày ra mắt,", "3 bà cô ngồi bấm điện thoại để mình tôi rửa."),
    "sh020": ("mẹ anh chỉ thử con dâu tương lai tí thôi,",
              "em chịu khó rửa lấy điểm nhé."),
    "sh030": ("tôi nhếch mép cười vâng ạ,", "rồi mở điện thoại thuê luôn thợ dọn theo giờ tới rửa."),
    "sh040": ("ơ kìa my, sao em gọi người ngoài vào rửa",
              "rồi bắt anh trả 250 nghìn?"),
    "sh050": ("tôi bảo em lấy điểm con dâu biết quản lý,",
              "còn anh trả tiền lấy điểm rể hiền."),
    "sh060": ("tối anh ấy đòi chia tay,",
              "sáng ra chị dâu anh ấy lén nhắn xin tên ứng dụng."),
    "sh070": ("ra mắt gặp 4 mâm bát —", "bạn xắn tay rửa hay thuê thợ như tôi?"),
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
        start_ms = round((off + 0.10) * 1000)
        end_ms = round((off + LINE_END[shot]) * 1000)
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
srt_path = EP / "delivery" / "ep032-master-v1.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path} ({len(srt_cues)} cues)")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0, s - 50))} --> {srt_ts(e + 100)} | {' '.join(lines)}")
