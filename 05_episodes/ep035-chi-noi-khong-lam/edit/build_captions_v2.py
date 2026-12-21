#!/usr/bin/env python3
"""ep035 v2 captions.json + SRT: same words as v1, offsets from
build-report-v2.json (crossfade timeline). sh060 line end = clone
speech end 4.59. Question box frame printed for CaptionedVideo."""
import json, pathlib, shutil

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep035-chi-noi-khong-lam")
WORK = EP / "edit" / "build-v2"
TRIM_IN = {"sh010": 0.45, "sh020": 0.90, "sh030": 0.10,
           "sh040": 0.30, "sh050": 0.40, "sh060": 0.25}
LINE_END = {"sh010": 3.84, "sh020": 3.68, "sh030": 2.81,
            "sh040": 3.20, "sh050": 3.90, "sh060": 4.59}
LINE_START = {"sh010": 0.90, "sh020": 1.38, "sh030": 0.45,
              "sh040": 0.70, "sh050": 0.80, "sh060": 0.65}

def spread(words, start, end):
    step = (end - start) / len(words)
    return [(w, round(start + i * step, 2)) for i, w in enumerate(words)]

WORDS = {
    "sh010": spread(["hẹn", "hò", "buổi", "thứ", "năm", "rồi,", "cho",
                     "anh", "xin", "phép", "được", "nắm", "tay", "em",
                     "nhé?"], 0.90, 3.84),
    "sh020": spread(["thế", "em", "có", "thể", "cấp", "phép", "cho",
                     "anh", "ôm", "một", "cái", "không?"], 1.38, 3.68),
    "sh030": spread(["vậy", "cho", "anh", "xin", "duyệt", "nốt", "bước",
                     "hôn", "má", "một", "cái", "được", "không?"],
                    0.45, 2.81),
    "sh040": spread(["ơ", "kìa,", "sao", "anh", "hỏi", "nãy", "giờ",
                     "mà", "em", "cứ", "im", "thin", "thít?"],
                    0.70, 3.20),
    "sh050": [("em", 0.80), ("im", 0.94), ("là", 1.14), ("để", 1.26),
              ("anh", 1.38), ("làm", 1.56), ("đấy,", 1.72),
              ("ai", 2.38), ("bảo", 2.50), ("anh", 2.68), ("đọc", 2.82),
              ("hết", 3.00), ("quy", 3.10), ("trình", 3.30),
              ("hành", 3.46), ("chính?", 3.60)],
}
SRT_LINES = {
    "sh010": ("hẹn hò buổi thứ năm rồi,",
              "cho anh xin phép được nắm tay em nhé?"),
    "sh020": ("thế em có thể cấp phép",
              "cho anh ôm một cái không?"),
    "sh030": ("vậy cho anh xin duyệt nốt bước hôn má",
              "một cái được không?"),
    "sh040": ("ơ kìa, sao anh hỏi nãy giờ",
              "mà em cứ im thin thít?"),
    "sh050": ("em im là để anh làm đấy,",
              "ai bảo anh đọc hết quy trình hành chính?"),
    "sh060": ("gặp người cái gì cũng xin phép —",
              "bật đèn xanh hay cho nghỉ luôn?"),
}
CAPTION_SHOTS = ["sh010", "sh020", "sh030", "sh040", "sh050"]

report = json.loads((WORK / "build-report-v2.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}
TOTAL = report["total_s"]; FRAMES = report["frames"]

captions, srt_cues = [], []
for shot in ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060"]:
    off = offsets[shot]
    end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
    if shot in CAPTION_SHOTS:
        words = WORDS[shot]
        for i, (text, t) in enumerate(words):
            s = round((off + t - TRIM_IN[shot]) * 1000)
            e = (round((off + words[i + 1][1] - TRIM_IN[shot]) * 1000)
                 if i + 1 < len(words) else end_ms)
            e = min(e, s + 700)
            captions.append({"text": text, "startMs": s, "endMs": e,
                             "timestampMs": s, "confidence": 0.0})
        start_ms = round((off + words[0][1] - TRIM_IN[shot]) * 1000)
    else:
        start_ms = round((off + LINE_START[shot] - TRIM_IN[shot]) * 1000)
    srt_cues.append((shot, start_ms, end_ms, SRT_LINES[shot]))

(WORK / "captions.json").write_text(
    json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
pub = EP / "edit" / "remotion" / "public"
shutil.copyfile(WORK / "captions.json", pub / "captions.json")
shutil.copyfile(EP / "edit" / "master-v2-nocap.mp4", pub / "video.mp4")
(pub / "meta.json").write_text(json.dumps(
    {"width": 1080, "height": 1920, "fps": 30,
     "duration": round(FRAMES / 30, 4), "src": "video.mp4"}))
print(f"captions.json: {len(captions)} words; meta duration {FRAMES/30:.4f}")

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
srt_path = EP / "delivery" / "ep035-master-v2.srt"
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path}")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0, s - 50))} --> {srt_ts(e + 100)}")

box_start_s = offsets["sh060"] + LINE_START["sh060"] - TRIM_IN["sh060"]
box_from = round(box_start_s * 30)
print(f"QUESTION_BOX from frame {box_from} ({box_start_s:.2f}s) "
      f"duration {FRAMES - box_from} frames, total {FRAMES}")
