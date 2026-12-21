#!/usr/bin/env python3
"""ep036 v1 captions.json + SRT from script lines (never transcript),
offsets from build-report-v1.json. sh070 closing question goes in the
QuestionHold box only (ep034/035 pattern), still in SRT."""
import json, pathlib, shutil

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep036-thuong-tet-hai-tram")
WORK = EP / "edit" / "build-v1"
TRIM_IN = {"sh010": 0.30, "sh020": 0.30, "sh030": 0.35, "sh040": 1.50,
           "sh050": 0.30, "sh060": 0.30, "sh070": 0.15}
LINE_START = {"sh010": 0.76, "sh020": 0.70, "sh030": 0.80, "sh040": 2.60,
              "sh050": 0.70, "sh060": 0.70, "sh070": 0.60}
LINE_END = {"sh010": 5.42, "sh020": 5.20, "sh030": 6.10, "sh040": 6.50,
            "sh050": 4.30, "sh060": 3.80, "sh070": 5.00}
LINES = {
    "sh010": "tăng ca cả năm không lương, sáng nay sếp báo công ty lỗ, thưởng tết hai trăm nghìn.",
    "sh020": "công ty mình là một gia đình, cuối năm các em đừng đặt nặng chuyện tiền bạc.",
    "sh030": "tôi nhếch mép nghe muốn cảm động, tới chiều thấy vợ sếp đăng ảnh nhận xe hai tỷ.",
    "sh040": "tôi vào bình luận thẳng: xe đẹp quá chị, có cả thưởng tết bọn em trong đấy ạ.",
    "sh050": "bài vợ anh vừa phải xóa rồi đấy, tám giờ sáng mai em lên phòng gặp anh!",
    "sh060": "người một nhà chúc mừng cái xe hai tỷ của gia đình mình cũng không được ạ?",
    "sh070": "sếp cắt thưởng tết mà khoe xe mới — bạn nhịn cho êm hay vào chúc mừng?",
}
SRT_LINES = {
    "sh010": ("tăng ca cả năm không lương, sáng nay sếp báo công ty lỗ,",
              "thưởng tết hai trăm nghìn."),
    "sh020": ("công ty mình là một gia đình,",
              "cuối năm các em đừng đặt nặng chuyện tiền bạc."),
    "sh030": ("tôi nhếch mép nghe muốn cảm động,",
              "tới chiều thấy vợ sếp đăng ảnh nhận xe hai tỷ."),
    "sh040": ("tôi vào bình luận thẳng: xe đẹp quá chị,",
              "có cả thưởng tết bọn em trong đấy ạ."),
    "sh050": ("bài vợ anh vừa phải xóa rồi đấy,",
              "tám giờ sáng mai em lên phòng gặp anh!"),
    "sh060": ("người một nhà chúc mừng cái xe hai tỷ",
              "của gia đình mình cũng không được ạ?"),
    "sh070": ("sếp cắt thưởng tết mà khoe xe mới —",
              "bạn nhịn cho êm hay vào chúc mừng?"),
}
CAPTION_SHOTS = ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060"]

def spread(line, start, end):
    words = line.split()
    step = (end - start) / len(words)
    return [(w, round(start + i * step, 2)) for i, w in enumerate(words)]

report = json.loads((WORK / "build-report-v1.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}
TOTAL = report["total_s"]; FRAMES = report["frames"]

captions, srt_cues = [], []
for shot in LINES:
    off = offsets[shot]
    end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
    start_ms = round((off + LINE_START[shot] - TRIM_IN[shot]) * 1000)
    if shot in CAPTION_SHOTS:
        words = spread(LINES[shot], LINE_START[shot], LINE_END[shot])
        for i, (text, t) in enumerate(words):
            s = round((off + t - TRIM_IN[shot]) * 1000)
            e = (round((off + words[i + 1][1] - TRIM_IN[shot]) * 1000)
                 if i + 1 < len(words) else end_ms)
            e = min(e, s + 700)
            captions.append({"text": text, "startMs": s, "endMs": e,
                             "timestampMs": s, "confidence": 0.0})
    srt_cues.append((shot, start_ms, end_ms, SRT_LINES[shot]))

(WORK / "captions.json").write_text(
    json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
pub = EP / "edit" / "remotion" / "public"
pub.mkdir(parents=True, exist_ok=True)
shutil.copyfile(WORK / "captions.json", pub / "captions.json")
shutil.copyfile(EP / "edit" / "master-v1-nocap.mp4", pub / "video.mp4")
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
srt_path = EP / "delivery" / "ep036-master-v1.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path}")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0, s - 50))} --> {srt_ts(e + 100)}")

box_start_s = offsets["sh070"] + LINE_START["sh070"] - TRIM_IN["sh070"]
box_from = round(box_start_s * 30)
card_from = round((offsets["sh040"] + 0.30) * 30)
card_to = round(offsets["sh050"] * 30)
print(f"QUESTION_BOX from frame {box_from} ({box_start_s:.2f}s) "
      f"duration {FRAMES - box_from} frames, total {FRAMES}")
print(f"CAR_CARD from frame {card_from} to {card_to} "
      f"duration {card_to - card_from} frames")
