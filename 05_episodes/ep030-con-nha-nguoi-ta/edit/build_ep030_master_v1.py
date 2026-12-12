#!/usr/bin/env python3
"""Build ep030 master v1 nocap + captions + SRT + title overlay.

Treatment ep029 v4: crop equivalent on 1080 source (ep029 crop=598:1064:56:0
on 720x1280 -> crop=897:1596:84:0 on 1080x1920; sparkle top measured
y~1620, Veo text y~1860 on all 6 sources, crop bottom 1596 removes both),
scale 1080x1920 lanczos, fps30. Boxed captions bottomInset 144 (Remotion),
cue sh060 removed, question box final 3s over frozen last frame.
Title pill #FFD400 black Noto Sans Black 132px y172-375, t<2s (overlay PNG,
composited in final pass). Music Gymnopedie No.1 Kevin MacLeod CC BY from
sh040, swell after sh050 line, fade out. No laugh track.
Trims from energy envelopes + Whisper base word times (first-word smear
replaced by energy onsets): speech sh010 .7-6.8, sh020 .6-4.8,
sh030 3.1-6.9, sh040 .7-4.3, sh050 dub 0-7.05, sh060 1.1-5.3.
"""
import hashlib, json, pathlib, struct, subprocess
import numpy as np

EP = pathlib.Path(__file__).resolve().parents[1]
WORK = EP / "edit" / "build-v1"
SR = 48000
CROP = "crop=897:1596:84:0"
SEGMENTS = [
    ("sh010", "generated/sh010/sh010-take001-1080p.mp4", 0.40, 7.10),
    ("sh020", "generated/sh020/sh020-take001-1080p.mp4", 0.30, 5.30),
    ("sh030", "generated/sh030/sh030-take001-1080p.mp4", 1.00, 7.20),
    ("sh040", "generated/sh040/sh040-take001-1080p.mp4", 0.40, 4.80),
    ("sh050", "generated/sh050/sh050-take001-dubbed.mp4", 0.00, 7.50),
    ("sh060", "generated/sh060/sh060-take001-1080p.mp4", 0.80, 5.80),
]
FREEZE = 2.50
SPEECH = {"sh010": (0.70, 6.80), "sh020": (0.60, 4.80), "sh030": (3.10, 6.90),
          "sh040": (0.70, 4.30), "sh050": (0.04, 7.05), "sh060": (1.10, 5.30)}
WORDS = {
 "sh010": [("mỗi",.70),("tháng",.88),("tôi",1.22),("gửi",1.42),("mẹ",1.66),("3",1.82),("triệu,",2.22),("con",3.06),("hàng",3.18),("xóm",3.50),("gửi",3.98),("10",4.34),("triệu,",4.60),("mẹ",5.64),("kể",5.78),("cả",6.10),("tuần.",6.26)],
 "sh020": [("mẹ",.60),("còn",.76),("kể",.94),("nó",1.68),("mua",1.76),("xe",2.00),("máy",2.12),("mới",2.30),("cho",2.50),("mẹ",2.68),("nó,",2.88),("đúng",3.50),("lúc",3.68),("tôi",3.88),("đang",4.04),("ăn",4.16),("cơm.",4.38)],
 "sh030": [("tháng",3.10),("này",3.30),("tôi",3.40),("không",3.52),("gửi",3.68),("nữa,",3.94),("nhắn",4.50),("mẹ",4.74),("sang",4.94),("nhận",5.52),("con",5.62),("bà",5.84),("ấy",5.98),("làm",6.12),("con",6.26),("đi.",6.50)],
 "sh040": [("mẹ",.70),("im",.92),("ba",1.14),("hôm,",1.38),("rồi",2.30),("gửi",2.54),("tôi",2.84),("ảnh",2.94),("một",3.18),("cuốn",3.34),("sổ",3.52),("tiết",3.78),("kiệm.",4.04)],
 "sh050": [("tên",.04),("tôi.",.30),("đủ",1.78),("từng",2.06),("tháng",2.36),("3",2.56),("triệu,",2.84),("chưa",3.52),("rút",3.80),("đồng",4.05),("nào.",4.30),("để",5.42),("dành",5.70),("cho",5.95),("mày",6.15),("lấy",6.35),("chồng.",6.60)],
}
SRT_LINES = {
 "sh010": ("mỗi tháng tôi gửi mẹ 3 triệu,", "con hàng xóm gửi 10 triệu, mẹ kể cả tuần."),
 "sh020": ("mẹ còn kể nó mua xe máy mới cho mẹ nó,", "đúng lúc tôi đang ăn cơm."),
 "sh030": ("tháng này tôi không gửi nữa,", "nhắn mẹ sang nhận con bà ấy làm con đi."),
 "sh040": ("mẹ im ba hôm, rồi gửi tôi", "ảnh một cuốn sổ tiết kiệm."),
 "sh050": ("tên tôi. đủ từng tháng 3 triệu,", "chưa rút đồng nào. để dành cho mày lấy chồng."),
}
MUSIC = EP / "edit/music/gymnopedie-no1-kevin-macleod.mp3"
MUSIC_SRC_START = 8.0

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print("FAILED", " ".join(map(str, cmd))); print(r.stderr[-3000:]); raise SystemExit(1)
    return r

def read_f32(path, ch=2):
    r = subprocess.run(["ffmpeg","-v","error","-i",str(path),"-vn","-ac",str(ch),
                        "-ar",str(SR),"-f","f32le","-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, ch)

def wav_write_f32(p, d):
    data = np.clip(d, -1.5, 1.5).astype(np.float32).tobytes()
    header = struct.pack("<4sI4s4sIHHIIHH4sI", b"RIFF", 36+len(data), b"WAVE",
                         b"fmt ", 16, 3, 2, SR, SR*8, 8, 32, b"data", len(data))
    pathlib.Path(p).write_bytes(header + data)

WORK.mkdir(parents=True, exist_ok=True)
offsets, t = {}, 0.0
for shot, _f, a, b in SEGMENTS:
    offsets[shot] = round(t, 3); t += b - a
TOTAL = round(t + FREEZE, 3)
print("offsets", offsets, "total", TOTAL)

# --- video segments ---
seg_files = []
for shot, fn, a, b in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    run(["ffmpeg","-y","-v","error","-i",str(EP/fn),
         "-vf", f"trim=start={a}:end={b},setpts=PTS-STARTPTS,{CROP},"
                "scale=1080:1920:flags=lanczos,fps=30,setsar=1",
         "-an","-c:v","libx264","-crf","18","-preset","medium",
         "-pix_fmt","yuv420p",str(out)])
    seg_files.append(out); print(shot, "seg ok")
# frozen last frame of sh060 segment
run(["ffmpeg","-y","-v","error","-sseof","-0.1","-i",str(seg_files[-1]),
     "-frames:v","1",str(WORK/"last-frame.png")])
freeze = WORK / "seg-freeze.mp4"
run(["ffmpeg","-y","-v","error","-loop","1","-framerate","30","-t",str(FREEZE),
     "-i",str(WORK/"last-frame.png"),"-vf","scale=1080:1920,setsar=1",
     "-an","-c:v","libx264","-crf","18","-preset","medium",
     "-pix_fmt","yuv420p",str(freeze)])
seg_files.append(freeze)
inputs = []
for p in seg_files: inputs += ["-i", str(p)]
fc = "".join(f"[{i}:v]" for i in range(len(seg_files))) + \
     f"concat=n={len(seg_files)}:v=1:a=0[v]"
cut = WORK / "cut.mp4"
run(["ffmpeg","-y","-v","error"] + inputs +
    ["-filter_complex", fc, "-map","[v]","-c:v","libx264","-crf","18",
     "-preset","medium","-pix_fmt","yuv420p","-r","30",str(cut)])
print("cut ok")

# --- audio mix (numpy, sample placement; no adelay) ---
N = int(round(TOTAL * SR))
mix = np.zeros((N, 2), dtype=np.float32)
TARGET_RMS_DB = -18.0
gains = {}
for shot, fn, a, b in SEGMENTS:
    audio = read_f32(EP / fn)
    s0, s1 = SPEECH[shot]
    sp = audio[int(s0*SR):int(s1*SR)]
    rms = float(np.sqrt(np.mean(sp.astype(np.float64)**2)))
    gain = 10 ** ((TARGET_RMS_DB - 20*np.log10(rms)) / 20)
    peak = float(np.abs(audio[int(a*SR):int(b*SR)]).max()) * gain
    if peak > 0.95: gain *= 0.95 / peak
    gains[shot] = round(float(gain), 3)
    seg = audio[int(a*SR):int(b*SR)] * np.float32(gain)
    start = int(round(offsets[shot] * SR))
    mix[start:start+len(seg)] += seg
    print(shot, f"speechRMS {20*np.log10(rms):.1f}dB gain {gain:.3f}")

# music: from sh040 start, -22dB under dialogue RMS, swell after sh050 line
music = read_f32(MUSIC)
m_start_tl = offsets["sh040"]
m_len = TOTAL - m_start_tl
m_seg = music[int(MUSIC_SRC_START*SR):int((MUSIC_SRC_START+m_len)*SR)].copy()
if len(m_seg) < int(m_len*SR):
    m_seg = np.pad(m_seg, ((0, int(m_len*SR)-len(m_seg)), (0,0)))
m_rms = float(np.sqrt(np.mean(m_seg.astype(np.float64)**2)))
m_gain = 10 ** (((TARGET_RMS_DB - 22) - 20*np.log10(m_rms)) / 20)
env = np.ones(len(m_seg), dtype=np.float64)
fi = int(2.0*SR); env[:fi] = np.linspace(0, 1, fi)
swell_t = (offsets["sh050"] + SPEECH["sh050"][1]) - m_start_tl  # line end
s0 = int(swell_t*SR); s1 = s0 + int(1.5*SR)
env[s0:s1] = np.linspace(1, 1.8, s1-s0); env[s1:] = 1.8
fo = int(2.5*SR); env[-fo:] *= np.linspace(1, 0, fo)
m_seg = (m_seg * np.float32(m_gain) * env[:, None].astype(np.float32))
start = int(round(m_start_tl * SR))
mix[start:start+len(m_seg)] += m_seg[:N-start]
print(f"music RMS {20*np.log10(m_rms):.1f}dB gain {m_gain:.4f} "
      f"start {m_start_tl}s swell at {offsets['sh050']+SPEECH['sh050'][1]:.2f}s")

wav_write_f32(WORK/"mix.wav", mix)
# loudnorm two-pass-ish single pass (ep029 spec I=-15.5 TP=-1 LRA=11)
nocap = EP / "edit/master-v1-nocap.mp4"
run(["ffmpeg","-y","-v","error","-i",str(cut),"-i",str(WORK/"mix.wav"),
     "-map","0:v","-map","1:a","-c:v","copy",
     "-af","loudnorm=I=-15.5:TP=-1.0:LRA=11",
     "-c:a","aac","-b:a","192k","-ar","48000","-ac","2",
     "-t",str(TOTAL),str(nocap)])
print("nocap", nocap)

# --- captions.json (cues 1-5) + SRT (5 cues) ---
captions, srt = [], []
for shot, _f, a, _b in SEGMENTS[:5]:
    words = WORDS[shot]; off = offsets[shot]
    end_ms = round((off + SPEECH[shot][1] - a) * 1000)
    for i, (text, wt) in enumerate(words):
        s = round((off + wt - a) * 1000)
        e = round((off + words[i+1][1] - a) * 1000) if i+1 < len(words) else end_ms
        captions.append({"text": text, "startMs": s, "endMs": e,
                         "timestampMs": s, "confidence": 0.0})
    srt.append((round((off + words[0][1] - a)*1000) - 50, end_ms + 100, SRT_LINES[shot]))
(WORK/"captions.json").write_text(json.dumps(captions, indent=1, ensure_ascii=False), encoding="utf-8")
def ts(ms):
    ms = int(ms); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000); return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
out = [f"{i}\n{ts(s)} --> {ts(e)}\n" + "\n".join(lines) + "\n"
       for i, (s, e, lines) in enumerate(srt, 1)]
(EP/"delivery").mkdir(exist_ok=True)
(EP/"delivery/ep030-master-v1.srt").write_text("\n".join(out), encoding="utf-8")
print(f"captions {len(captions)} words, SRT {len(srt)} cues")

# --- title overlay (ep029 make_title treatment, text ep030) ---
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, text = 1080, 1920, "Con nhà người ta"
font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansDisplay-ExtraCondensedBlack.ttf", 132)  # title dai hon ep029: ban thuong 132px tran khung (1182px), ban ExtraCondensed 910px vua pill
img = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(img)
bbox = d.textbbox((0,0), text, font=font)
tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
pad_x, pad_y, top = 44, 32, 172
x0 = (W-tw)//2 - pad_x; x1 = x0 + tw + pad_x*2; y0, y1 = top, top + th + pad_y*2
shadow = Image.new("RGBA", (W,H), (0,0,0,0))
ImageDraw.Draw(shadow).rounded_rectangle([x0,y0+10,x1,y1+10], radius=46, fill=(0,0,0,100))
img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(9)))
d = ImageDraw.Draw(img)
d.rounded_rectangle([x0,y0,x1,y1], radius=46, fill=(255,212,0,255))
d.text(((W-tw)/2-bbox[0], y0+pad_y-bbox[1]), text, font=font, fill=(18,18,18,255))
img.save(WORK/"title-overlay.png")
print(f"title pill x{x0}-{x1} y{y0}-{y1}")

report = {"offsets": offsets, "total": TOTAL, "crop": CROP, "gains": gains,
          "music_gain": float(m_gain), "music_start": m_start_tl,
          "swell_at": offsets["sh050"] + SPEECH["sh050"][1],
          "question_box": [round(offsets["sh060"]+SPEECH["sh060"][1]-0.80,2), TOTAL],
          "frames": round(TOTAL*30)}
(WORK/"build-report-v1.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
print(json.dumps(report, indent=1))
