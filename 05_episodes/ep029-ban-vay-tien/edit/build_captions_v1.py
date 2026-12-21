#!/usr/bin/env python3
"""Build ep029 v1 captions.json (Remotion word captions) + SRT from script lines.

Caption TEXT comes from the script (script.md dialogue), never from a
transcript — so the reader sees "iPhone", NEVER the TTS phonetic "ai phôn".
Rendering rule (Richard 10/12, ep028 test): lowercase + digits
("10 năm", "5 triệu", "8 tháng"; "iPhone" keeps its brand capital, like
"Báo" stayed a name in ep028). Word TIMINGS come from Whisper base word
timestamps on the selected takes, shifted into the master timeline by
(shot offset - trim_in). First-word 0.00 timestamps are Whisper smear and
are replaced by energy-measured onsets (sh010 0.03, sh030 0.70, sh040 0.45,
sh060 0.29) or the dub alignment (sh020 2.08, sh050 0.10).
sh020 cluster C words are shifted +0.35s: prompted Whisper put "tự" at
5.28s but the C cluster is placed at 5.62s (sample-accurate); the prompt
biased Whisper ~0.35s early in that cluster only.

Reads edit/build-v1/build-report-v1.json for offsets. Writes:
- edit/build-v1/captions.json (Remotion format)
- delivery/ep029-master-v1.srt (UTF-8, one cue per line, max 2 lines/cue)
"""
import json, pathlib

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep029-ban-vay-tien")
WORK = EP / "edit" / "build-v1"
TRIM_IN = {"sh010": 0.00, "sh020": 1.90, "sh030": 0.40,
           "sh040": 0.00, "sh050": 0.00, "sh060": 0.00}
LINE_END = {"sh010": 6.14, "sh020": 6.89, "sh030": 6.70,
            "sh040": 6.00, "sh050": 4.97, "sh060": 4.92}

# (caption word, clip-local start) per shot, in spoken order.
# Lowercase + digits; "iPhone" brand capital kept; quote marks dropped
# (caption tokens carry no quotes), colon kept on "ghi:".
WORDS = {
    "sh010": [("đứa", 0.05), ("bạn", 0.32), ("10", 0.46), ("năm", 0.76),
              ("vay", 1.02), ("tôi", 1.26), ("5", 1.48), ("triệu,", 1.70),
              ("hứa", 2.48), ("tuần", 2.74), ("sau", 2.96), ("trả.", 3.20),
              ("hôm", 4.26), ("qua", 4.58), ("tròn", 4.88), ("8", 5.28),
              ("tháng.", 5.62)],
    "sh020": [("tối", 2.08), ("qua", 2.18), ("nó", 2.38), ("đăng", 2.56),
              ("bài", 2.76), ("khoe", 3.02), ("iPhone", 3.46), ("mới,", 3.90),
              ("ghi:", 4.72), ("tự", 5.63), ("thưởng", 6.11), ("cho", 6.39),
              ("bản", 6.67), ("thân.", 6.85)],
    "sh030": [("tôi", 0.70), ("nhắn", 0.82), ("hỏi", 1.04), ("khéo.", 1.30),
              ("nó", 3.06), ("bảo.", 3.58), ("dạo", 4.42), ("này", 4.66),
              ("tao", 4.84), ("kẹt", 5.10), ("lắm,", 5.30), ("mày", 6.02),
              ("thông", 6.08), ("cảm.", 6.34)],
    "sh040": [("tôi", 0.45), ("vào", 0.52), ("bình", 0.70), ("luận", 0.88),
              ("thẳng", 1.08), ("dưới", 1.34), ("bài.", 1.54), ("máy", 2.40),
              ("đẹp", 2.92), ("quá.", 3.18), ("có", 4.40), ("phần", 4.64),
              ("5", 4.86), ("triệu", 5.06), ("của", 5.34), ("tao", 5.48),
              ("không?", 5.76)],
    "sh050": [("sáng", 0.10), ("nay", 0.32), ("nó", 0.48), ("trả", 0.68),
              ("đủ,", 0.98), ("ghi", 1.48), ("đúng", 1.64), ("câu,", 1.80),
              ("trả", 2.46), ("cho", 2.80), ("đứa", 3.08), ("tính", 3.36),
              ("toán,", 3.56), ("rồi", 4.06), ("chặn", 4.22), ("tôi.", 4.56)],
    "sh060": [("bạn", 0.29), ("thân", 0.44), ("nợ", 0.68), ("mà", 0.92),
              ("khoe", 1.08), ("đồ", 1.28), ("mới,", 1.48), ("bạn", 2.16),
              ("đòi", 2.24), ("công", 2.54), ("khai", 2.64), ("như", 2.90),
              ("tôi,", 3.04), ("hay", 3.82), ("nhắn", 3.90), ("riêng", 4.12),
              ("cho", 4.42), ("êm?", 4.56)],
}
# SRT cues: (shot, line 1, line 2 or None) — same lines as on screen.
SRT_LINES = {
    "sh010": ("đứa bạn 10 năm vay tôi 5 triệu, hứa tuần sau trả.",
              "hôm qua tròn 8 tháng."),
    "sh020": ("tối qua nó đăng bài khoe iPhone mới,",
              "ghi: tự thưởng cho bản thân."),
    "sh030": ("tôi nhắn hỏi khéo. nó bảo:",
              "dạo này tao kẹt lắm, mày thông cảm."),
    "sh040": ("tôi vào bình luận thẳng dưới bài:",
              "máy đẹp quá. có phần 5 triệu của tao không?"),
    "sh050": ("sáng nay nó trả đủ, ghi đúng câu:",
              "trả cho đứa tính toán, rồi chặn tôi."),
    "sh060": ("bạn thân nợ mà khoe đồ mới,",
              "bạn đòi công khai như tôi, hay nhắn riêng cho êm?"),
}

report = json.loads((WORK / "build-report-v1.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}

captions = []
srt_cues = []
for shot in ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060"]:
    off = offsets[shot]
    words = WORDS[shot]
    start_ms = round((off + words[0][1] - TRIM_IN[shot]) * 1000)
    end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
    for i, (text, t) in enumerate(words):
        s = round((off + t - TRIM_IN[shot]) * 1000)
        e = (round((off + words[i + 1][1] - TRIM_IN[shot]) * 1000)
             if i + 1 < len(words) else end_ms)
        captions.append({"text": text, "startMs": s, "endMs": e,
                         "timestampMs": s, "confidence": 0.0})
    srt_cues.append((shot, start_ms, end_ms, SRT_LINES[shot]))

(WORK / "captions.json").write_text(
    json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"captions.json: {len(captions)} words")

def srt_ts(ms):
    ms = int(round(ms))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

out = []
prev_end = 0
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    # cue spans the line; end +100ms tail, start -50ms lead, no overlaps
    s2 = max(prev_end, s - 50)
    e2 = e + 100
    text = "\n".join([ln for ln in lines if ln])
    out.append(f"{i}\n{srt_ts(s2)} --> {srt_ts(e2)}\n{text}\n")
    prev_end = e2
srt_path = EP / "delivery" / "ep029-master-v1.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path} ({len(srt_cues)} cues)")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0,s-50))} --> {srt_ts(e+100)} | {' '.join(lines)}")
