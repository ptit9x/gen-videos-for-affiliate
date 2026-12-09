#!/usr/bin/env python3
"""Build ep027 v2 captions.json (Remotion word captions) + SRT from script lines.

Caption TEXT comes from the script (episode.yaml dialogue), never from a
transcript. Word TIMINGS come from Whisper base word timestamps on the
selected takes, shifted into the master timeline by (shot offset - trim_in).
First-word timestamps Whisper reports as 0.00 are unreliable; they are
replaced by RMS-measured onsets (sh010 0.80, sh020 0.25, sh040 0.35) or the
dub alignment (sh050 2.70, sh060 0.68). sh050 caption starts at "Day"
(2.70, energy onset of the clone dub) — the leading "Hoi" (1.50) is gone
entirely in v2 (native muted, clone reads only the scripted line).

Reads edit/build-v2/build-report-v2.json for offsets. Writes:
- edit/build-v2/captions.json (Remotion format)
- delivery/ep027-master-v2.srt (UTF-8, one cue per line, max 2 lines/cue)
"""
import json, pathlib

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep027-nhan-chung")
WORK = EP / "edit" / "build-v2"
TRIM_IN = {"sh010": 0.50, "sh020": 0.10, "sh030": 0.30,
           "sh040": 0.20, "sh050": 2.30, "sh060": 0.00}
LINE_END = {"sh010": 4.94, "sh020": 4.84, "sh030": 4.70,
            "sh040": 5.60, "sh050": 5.60, "sh060": 6.26}

# (script word, clip-local start) per shot, in spoken order
WORDS = {
    "sh010": [("Bị", 0.80), ("mất", 0.90), ("đồ", 1.14), ("bốn", 1.42),
              ("lần", 1.66), ("trong", 1.90), ("tháng.", 2.04),
              ("Trộm", 3.10), ("là", 4.22), ("người", 4.30),
              ("trong", 4.46), ("nhà.", 4.62)],
    "sh020": [("Một", 0.25), ("dép,", 0.46), ("hai", 1.30), ("tất,", 1.48),
              ("ba", 2.16), ("cái", 2.38), ("lược.", 2.52), ("Mày", 2.88),
              ("mở", 3.72), ("cửa", 3.90), ("hàng", 4.08), ("đồ", 4.24),
              ("cũ", 4.42), ("à?", 4.66)],
    "sh030": [("Trả", 0.50), ("đủ", 0.72), ("đi.", 0.98), ("Tối", 2.45),
              ("nay", 2.70), ("chị", 2.90), ("vẫn", 3.12), ("tính", 3.28),
              ("phần", 3.52), ("gân", 3.76), ("bò", 3.92), ("cho", 4.20),
              ("mày.", 4.34)],
    "sh040": [("Chiếc", 0.35), ("này", 0.50), ("mới", 0.64), ("mua", 0.84),
              ("hôm", 1.10), ("qua.", 1.26), ("Một.", 2.45), ("Hai.", 4.92)],
    "sh050": [("…Đây", 2.70), ("là", 2.88), ("dép", 3.18), ("rách", 3.44),
              ("chị", 4.12), ("định", 4.24), ("vứt", 4.50), ("tuần", 4.68),
              ("trước", 4.90), ("mà.", 5.12)],
    "sh060": [("Ờ.", 0.68), ("Kho", 1.32), ("này", 1.52), ("phê", 1.70),
              ("duyệt.", 2.06), ("Đồ", 2.36), ("của", 2.68), ("chị", 2.90),
              ("bị", 3.12), ("chó", 3.36), ("giữ", 3.78), ("bạn", 4.16),
              ("lấy", 4.24), ("lại,", 4.52), ("hay", 5.14), ("cho", 5.28),
              ("hẳn", 5.54), ("nó?", 5.70)],
}
# SRT cues: (shot, line 1, line 2 or None)
SRT_LINES = {
    "sh010": ("Bị mất đồ bốn lần trong tháng.", "Trộm là người trong nhà."),
    "sh020": ("Một dép, hai tất, ba cái lược.", "Mày mở cửa hàng đồ cũ à?"),
    "sh030": ("Trả đủ đi. Tối nay chị vẫn tính", "phần gân bò cho mày."),
    "sh040": ("Chiếc này mới mua hôm qua.", "Một. Hai."),
    "sh050": ("…Đây là dép rách chị định vứt", "tuần trước mà."),
    "sh060": ("Ờ. Kho này phê duyệt.",
               "Đồ của chị bị chó giữ — bạn lấy lại, hay cho hẳn nó?"),
}

report = json.loads((WORK / "build-report-v2.json").read_text())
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
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    # cue spans the line; end +100ms tail, start -50ms lead, no overlaps
    s2 = max(0, s - 50)
    e2 = e + 100
    text = "\n".join([ln for ln in lines if ln])
    out.append(f"{i}\n{srt_ts(s2)} --> {srt_ts(e2)}\n{text}\n")
srt_path = EP / "delivery" / "ep027-master-v2.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path} ({len(srt_cues)} cues)")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0,s-50))} --> {srt_ts(e+100)} | {' '.join(lines)}")
