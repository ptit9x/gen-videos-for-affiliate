#!/usr/bin/env python3
"""Build ep026 captions.json (Remotion word captions) + SRT from script lines.

Caption TEXT comes from the script (episode.yaml dialogue), never from a
transcript. Word TIMINGS come from Whisper base word timestamps on the
selected takes, shifted into the master timeline by (shot offset - trim_in).
First-word timestamps Whisper reports as 0.00 are unreliable; they are
replaced by RMS-measured onsets (sh010 0.40, sh030 0.50, sh050 0.10).
sh050 "ban" covers two Whisper tokens ("hau mang", 0.98-1.28); it spans
0.98 to the next word start (1.80).

Reads edit/build-v1/build-report-v1.json for offsets. Writes:
- edit/build-v1/captions.json (Remotion format)
- delivery/ep026-master-v1.srt (UTF-8, one cue per line, max 2 lines/cue)
"""
import json, pathlib

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep026-ve-muon")
WORK = EP / "edit" / "build-v1"
TRIM_IN = {"sh010": 0.10, "sh020": 0.30, "sh030": 0.10, "sh040": 0.80, "sh050": 0.00}
LINE_END = {"sh010": 4.80, "sh020": 6.30, "sh030": 6.20, "sh040": 6.28, "sh050": 4.00}

# (script word, clip-local start) per shot, in spoken order
WORDS = {
    "sh010": [("Chị", 0.40), ("làm", 0.54), ("thêm", 0.66), ("đến", 0.88),
              ("10", 0.98), ("giờ,", 1.16), ("được", 2.04), ("cộng", 2.14),
              ("450", 2.34), ("nghìn.", 2.76), ("Đừng", 3.58), ("nhìn", 3.98),
              ("chị", 4.16), ("như", 4.28), ("thế.", 4.42)],
    "sh020": [("Chị", 0.48), ("đi", 0.84), ("làm", 0.96), ("thêm,", 1.10),
              ("không", 1.90), ("phải", 2.00), ("đi", 2.12), ("chơi.", 2.22),
              ("Sao", 5.14), ("mày", 5.50), ("hỏi", 5.58), ("bằng", 5.70),
              ("mắt", 5.88), ("thế?", 6.06)],
    "sh030": [("Một", 0.50), ("là", 0.68), ("đi", 0.94), ("đâu,", 1.08),
              ("hai", 1.96), ("là", 2.52), ("với", 2.96), ("ai.", 3.12),
              ("Ba", 4.46), ("là", 5.04), ("đòi", 5.48), ("mùi", 5.74),
              ("thịt.", 5.98)],
    "sh040": [("Rồi.", 1.16), ("Tiền", 2.66), ("tăng", 3.10), ("ca", 3.32),
              ("hôm", 3.52), ("nay", 3.72), ("mua", 3.84), ("gân", 4.10),
              ("bò.", 4.24), ("Đừng", 5.18), ("nói", 5.62), ("ai", 5.78),
              ("cả.", 6.00)],
    "sh050": [("Tiền", 0.10), ("làm", 0.22), ("thêm", 0.38), ("đầu", 0.60),
              ("tiên", 0.76), ("bạn", 0.98), ("tiêu", 1.80), ("cho", 1.98),
              ("mình,", 2.12), ("hay", 2.30), ("cho", 2.90), ("đứa", 3.10),
              ("chờ", 3.24), ("mình", 3.48), ("về?", 3.64)],
}
# SRT cues: (shot, line 1, line 2 or None)
SRT_LINES = {
    "sh010": ("Chị làm thêm đến 10 giờ, được cộng 450 nghìn.", "Đừng nhìn chị như thế."),
    "sh020": ("Chị đi làm thêm, không phải đi chơi.", "Sao mày hỏi bằng mắt thế?"),
    "sh030": ("Một là đi đâu, hai là với ai.", "Ba là đòi mùi thịt."),
    "sh040": ("Rồi. Tiền tăng ca hôm nay mua gân bò.", "Đừng nói ai cả."),
    "sh050": ("Tiền làm thêm đầu tiên — bạn tiêu cho mình,", "hay cho đứa chờ mình về?"),
}

report = json.loads((WORK / "build-report-v1.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}

captions = []
srt_cues = []
for shot in ["sh010", "sh020", "sh030", "sh040", "sh050"]:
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
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    # cue spans the line; end +100ms tail, start -50ms lead, no overlaps
    s2 = max(0, s - 50)
    e2 = e + 100
    text = "\n".join([ln for ln in lines if ln])
    out.append(f"{i}\n{srt_ts(s2)} --> {srt_ts(e2)}\n{text}\n")
srt_path = EP / "delivery" / "ep026-master-v1.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path} ({len(srt_cues)} cues)")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0,s-50))} --> {srt_ts(e+100)} | {' '.join(lines)}")
