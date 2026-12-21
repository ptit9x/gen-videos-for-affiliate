#!/usr/bin/env python3
"""ep037 v2 captions.json + SRT from script lines (never transcript),
offsets from build-report-v2.json. Bao sh065 inserted after sh060 twist;
closing question in QuestionHold box only from My freeze start, still in SRT.
This also fixes v1 nit where the extended sh060 caption page sat under the
question box: in v2 the box starts after Bao, when no dialogue caption is up."""
import json, pathlib, shutil

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep037-cuop-dep-trai")
WORK = EP / "edit" / "build-v2"
TRIM_IN = {"sh010": 0.30, "sh020": 0.20, "sh030": 0.00, "sh040": 0.60,
           "sh050": 0.10, "sh060": 0.10, "sh065": 1.20}
LINE_START = {"sh010": 0.82, "sh020": 0.50, "sh030": 0.05, "sh040": 0.96,
              "sh050": 0.34, "sh060": 0.42, "sh065": 1.43}
LINE_END = {"sh010": 3.94, "sh020": 1.56, "sh030": 0.55, "sh040": 5.02,
            "sh050": 2.92, "sh060": 4.96, "sh065": 4.33}
LINES = {
    "sh010": "khoan giật túi đã anh cướp, cho em hỏi nhanh một câu được không?",
    "sh020": "anh có người yêu chưa ạ?",
    "sh030": "chưa.",
    "sh040": "anh đẹp trai cao một mét tám thế này mà đi cướp thì phí quá anh ạ.",
    "sh050": "thế anh lấy điện thoại em đi, chìa khóa xe trong túi này luôn.",
    "sh060": "cao mét tám đi giật túi lẻ thảo nào ế, cầm hai chục ăn sáng rồi đi xin việc!",
    "sh065": "đi cướp mà bị nạn nhân cho tiền ăn sáng. nhục.",
}
SRT_LINES = {
    "sh010": ("khoan giật túi đã anh cướp,",
              "cho em hỏi nhanh một câu được không?"),
    "sh020": ("anh có người yêu chưa ạ?",),
    "sh030": ("chưa.",),
    "sh040": ("anh đẹp trai cao một mét tám thế này",
              "mà đi cướp thì phí quá anh ạ."),
    "sh050": ("thế anh lấy điện thoại em đi,",
              "chìa khóa xe trong túi này luôn."),
    "sh060": ("cao mét tám đi giật túi lẻ thảo nào ế,",
              "cầm hai chục ăn sáng rồi đi xin việc!"),
    "sh065": ("đi cướp mà bị nạn nhân cho tiền ăn sáng.", "nhục."),
    "question": ("gặp tên cướp đẹp trai cao mét tám —",
                 "bạn hô hoán chạy ngay hay đứng lại xin số?"),
}

def spread(line, start, end):
    words = line.split()
    step = (end - start) / len(words)
    return [(w, round(start + i * step, 2)) for i, w in enumerate(words)]

report = json.loads((WORK / "build-report-v2.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}
TOTAL = report["total_s"]; FRAMES = report["frames"]

captions, srt_cues = [], []
for shot in LINES:
    off = offsets[shot]
    end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
    start_ms = round((off + LINE_START[shot] - TRIM_IN[shot]) * 1000)
    if shot == "sh065":
        # clone wav: phrase 0.08-2.12, pause, "nhuc." 2.78-2.98;
        # voice placed +0.15 in segment whose source trim starts 1.20.
        first = LINES[shot].split()[:-1]
        words = spread(" ".join(first), 1.43, 3.47) + [("nhục.", 4.13)]
    else:
        words = spread(LINES[shot], LINE_START[shot], LINE_END[shot])
    for i, (text, t) in enumerate(words):
        s = round((off + t - TRIM_IN[shot]) * 1000)
        e = (round((off + words[i + 1][1] - TRIM_IN[shot]) * 1000)
             if i + 1 < len(words) else end_ms)
        e = min(e, s + 700)
        captions.append({"text": text, "startMs": s, "endMs": e,
                         "timestampMs": s, "confidence": 0.0})
    srt_cues.append((shot, start_ms, end_ms, SRT_LINES[shot]))

# question box: starts with My freeze after Bao + laugh, holds to end
box_start_s = report["freeze_start"]
box_from = round(box_start_s * 30)
srt_cues.append(("question", round(box_start_s * 1000),
                 round(TOTAL * 1000), SRT_LINES["question"]))

(WORK / "captions.json").write_text(
    json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
pub = EP / "edit" / "remotion" / "public"
pub.mkdir(parents=True, exist_ok=True)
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
    e2 = min(round(TOTAL * 1000), e + 100)
    out.append(f"{i}\n{srt_ts(s2)} --> {srt_ts(e2)}\n" + "\n".join(lines) + "\n")
    prev_end = e2
srt_path = EP / "delivery" / "ep037-master-v2.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path}")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0, s - 50))} --> {srt_ts(e + 100)}")
print(f"QUESTION_BOX from frame {box_from} ({box_start_s:.2f}s) "
      f"duration {FRAMES - box_from} frames, total {FRAMES}")
