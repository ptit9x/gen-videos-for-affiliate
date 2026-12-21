#!/usr/bin/env python3
"""Build ep031 v1 captions.json + SRT from script lines.

Caption text from script, lowercase + digits (Richard 10/12):
"7 năm", "4 đám", "500 nghìn" (spoken "năm trăm"; Richard 12/12 reads
it as 500 nghìn, overlay shows 500.000đ), "trăm năm" stays words.
Timings: Whisper base word timestamps on final audio sources, first-word
smear replaced by cluster/energy onsets (sh030 clusters A0.04 B2.22
C4.55; sh040 A0.90 B3.24; sh050 0.04; sh010 0.10; sh020 0.82).
sh060 line is SRT-only; on screen it appears once in the QuestionHold
box over the freeze (ep029 precedent).
Reads edit/build-v1/build-report-v1.json offsets.
Writes edit/build-v1/captions.json + delivery/ep031-master-v1.srt.
"""
import json, pathlib

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep031-thiep-cuoi")
WORK = EP / "edit" / "build-v1"
TRIM_IN = {"sh010": 0.00, "sh020": 0.45, "sh030": 0.00,
           "sh040": 0.55, "sh050": 0.00, "sh060": 0.00}
LINE_END = {"sh010": 5.12, "sh020": 5.30, "sh030": 6.60,
            "sh040": 6.08, "sh050": 4.85, "sh060": 4.61}

WORDS = {
    "sh010": [("7", 0.10), ("năm", 0.88), ("không", 1.08), ("nói", 1.30),
              ("chuyện,", 1.44), ("tin", 2.36), ("đầu", 2.50), ("tiên", 2.66),
              ("nó", 2.90), ("gửi", 3.02), ("tôi:", 3.28), ("ảnh", 4.42),
              ("thiệp", 4.52), ("cưới.", 4.84)],
    "sh020": [("kèm", 0.82), ("câu", 1.26), ("nhớ", 1.48), ("đến", 1.74),
              ("nha,", 1.90), ("không", 2.30), ("đến", 2.64), ("là", 2.86),
              ("giận", 3.06), ("đấy", 3.40), ("tháng", 3.70), ("này", 4.32),
              ("tôi", 4.42), ("có", 4.52), ("4", 4.66), ("đám.", 4.88)],
    "sh030": [("tôi", 0.04), ("không", 0.14), ("đi,", 0.46),
              ("chuyển", 2.22), ("khoản", 2.42), ("500", 2.74),
              ("nghìn", 2.95), ("ghi:", 3.14), ("chúc", 4.55), ("hai", 4.70),
              ("bạn", 4.98), ("trăm", 5.34), ("năm", 5.64), ("hạnh", 5.96),
              ("phúc.", 6.26)],
    "sh040": [("nó", 0.90), ("xem", 1.06), ("rồi", 1.28), ("im", 1.60),
              ("luôn,", 1.92), ("hôm", 3.24), ("sau", 3.34), ("tôi", 3.74),
              ("bị", 4.20), ("xóa", 4.46), ("khỏi", 4.84), ("danh", 5.10),
              ("sách", 5.32), ("bạn", 5.54), ("bè.", 5.76)],
    "sh050": [("hôm", 0.04), ("nay", 0.24), ("nó", 0.46), ("kết", 0.92),
              ("bạn", 1.34), ("lại,", 1.50), ("tin", 1.86), ("đầu", 2.70),
              ("tiên", 2.96), ("là", 3.28), ("thiệp", 3.88), ("đầy", 4.14),
              ("tháng", 4.40), ("con.", 4.62)],
    "sh060": [("bạn", 0.10), ("cũ", 0.38), ("chỉ", 0.88), ("nhắn", 0.98),
              ("khi", 1.28), ("có", 1.80), ("thiệp", 2.10), ("mừng", 2.46),
              ("hay", 3.18), ("seen", 3.58), ("rồi", 3.98), ("để", 4.08),
              ("đó?", 4.24)],
}
SRT_LINES = {
    "sh010": ("7 năm không nói chuyện, tin đầu tiên nó gửi tôi:",
              "ảnh thiệp cưới."),
    "sh020": ("kèm câu nhớ đến nha, không đến là giận đấy —",
              "tháng này tôi có 4 đám."),
    "sh030": ("tôi không đi, chuyển khoản 500 nghìn ghi:",
              "chúc hai bạn trăm năm hạnh phúc."),
    "sh040": ("nó xem rồi im luôn,",
              "hôm sau tôi bị xóa khỏi danh sách bạn bè."),
    "sh050": ("hôm nay nó kết bạn lại,",
              "tin đầu tiên là thiệp đầy tháng con."),
    "sh060": ("bạn cũ chỉ nhắn khi có thiệp —",
              "mừng hay seen rồi để đó?"),
}
CAPTION_SHOTS = ["sh010", "sh020", "sh030", "sh040", "sh050"]  # sh060 = QuestionHold only

report = json.loads((WORK / "build-report-v1.json").read_text())
offsets = {k: float(v) for k, v in report["offsets"].items()}

captions, srt_cues = [], []
for shot in ["sh010", "sh020", "sh030", "sh040", "sh050", "sh060"]:
    off = offsets[shot]
    words = WORDS[shot]
    start_ms = round((off + words[0][1] - TRIM_IN[shot]) * 1000)
    end_ms = round((off + LINE_END[shot] - TRIM_IN[shot]) * 1000)
    if shot in CAPTION_SHOTS:
        for i, (text, t) in enumerate(words):
            s = round((off + t - TRIM_IN[shot]) * 1000)
            e = (round((off + words[i + 1][1] - TRIM_IN[shot]) * 1000)
                 if i + 1 < len(words) else end_ms)
            captions.append({"text": text, "startMs": s, "endMs": e,
                             "timestampMs": s, "confidence": 0.0})
    srt_cues.append((shot, start_ms, end_ms, SRT_LINES[shot]))

(WORK / "captions.json").write_text(
    json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"captions.json: {len(captions)} words (sh010-sh050)")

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
srt_path = EP / "delivery" / "ep031-master-v1.srt"
srt_path.parent.mkdir(parents=True, exist_ok=True)
srt_path.write_text("\n".join(out), encoding="utf-8")
print(f"SRT: {srt_path} ({len(srt_cues)} cues)")
for i, (shot, s, e, lines) in enumerate(srt_cues, 1):
    print(f"  cue {i} {shot}: {srt_ts(max(0, s - 50))} --> {srt_ts(e + 100)} | {' '.join(lines)}")
