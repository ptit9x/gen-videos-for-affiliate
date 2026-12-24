#!/usr/bin/env python3
"""ep039 master v1 final: title pill overlay first 2s + remotion chunks
concat + nocap audio -> delivery/ep039-master-v1.mp4; cover from frame
with title; QC grabs + brightness check."""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep039-tra-sua-350k-nuoc-loc")
WORK = EP / "edit" / "build-v1"
QC = EP / "edit" / "qc-v1"
report = json.loads((WORK / "build-report-v1.json").read_text())
TOTAL = report["total_s"]; FRAMES = report["frames"]

def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd)); print(r.stderr[-3000:])
        raise SystemExit(1)
    return r

def probe(p):
    return json.loads(run(["ffprobe", "-v", "quiet", "-print_format", "json",
                           "-show_format", "-show_streams", str(p)]).stdout)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# title overlay: one line, pill clear of My's face
W, H = 1080, 1920
lines = ["Trà sữa 350k", "nước lọc 2k"]
pad_x, pad_y, top, line_gap, size = 44, 28, 130, 10, 118
while size > 40:
    font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Black.ttf", size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (W, H)))
    widths, heights = [], []
    for ln in lines:
        bbox = d0.textbbox((0, 0), ln, font=font)
        widths.append(bbox[2] - bbox[0]); heights.append(bbox[3] - bbox[1])
    if max(widths) + pad_x * 2 <= 980:
        break
    size -= 4
tw = max(widths); th = sum(heights) + line_gap * (len(lines) - 1)
x0 = (W - tw) // 2 - pad_x; x1 = x0 + tw + pad_x * 2
y0, y1 = top, top + th + pad_y * 2
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).rounded_rectangle([x0, y0 + 10, x1, y1 + 10], radius=46, fill=(0, 0, 0, 100))
img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(9)))
d = ImageDraw.Draw(img)
d.rounded_rectangle([x0, y0, x1, y1], radius=46, fill=(255, 212, 0, 255))
y = y0 + pad_y
for ln, w_ln, h_ln in zip(lines, widths, heights):
    bbox = d.textbbox((0, 0), ln, font=font)
    d.text(((W - w_ln) / 2 - bbox[0], y - bbox[1]), ln, font=font, fill=(18, 18, 18, 255))
    y += h_ln + line_gap
title = WORK / "title-overlay.png"; img.save(title)
print(f"title font {size}px pill x{x0}-{x1} y{y0}-{y1}")

chunks = sorted(WORK.glob("chunk-*.mp4"))
assert len(chunks) >= 4, chunks
for c in chunks:
    dur = float(probe(c)["format"]["duration"])
    means = []
    for frac in (0.1, 0.3, 0.5, 0.7, 0.9):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{dur*frac:.2f}",
                            "-i", str(c), "-frames:v", "1", "-f", "rawvideo",
                            "-pix_fmt", "gray", "-"], capture_output=True, check=True)
        means.append(float(np.frombuffer(r.stdout, dtype=np.uint8).mean()))
    print(f"  {c.name}: {dur:.2f}s brightness {[round(m,1) for m in means]}")
    assert min(means) > 20, f"BLACK chunk: {c.name}"

nocap = EP / "edit" / "master-v1-nocap.mp4"
out = EP / "delivery" / "ep039-master-v1.mp4"
out.parent.mkdir(parents=True, exist_ok=True)
cmd = ["ffmpeg", "-y", "-v", "error"]
for c in chunks:
    cmd += ["-i", str(c)]
cmd += ["-framerate", "30", "-loop", "1", "-t", f"{TOTAL:.2f}", "-i", str(title),
        "-i", str(nocap), "-filter_complex",
        "".join(f"[{i}:v]" for i in range(len(chunks))) +
        f"concat=n={len(chunks)}:v=1:a=0[base];"
        f"[base][{len(chunks)}:v]overlay=0:0:enable='between(t,0,2)'[vout]",
        "-map", "[vout]", "-map", f"{len(chunks) + 1}:a",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium",
        "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "copy", "-frames:v", str(FRAMES), str(out)]
run(cmd)
fp = probe(out); dur = float(fp["format"]["duration"])
vs = [s for s in fp["streams"] if s["codec_type"] == "video"][0]
au = [s for s in fp["streams"] if s["codec_type"] == "audio"][0]
print(f"master: {dur:.3f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']} "
      f"{vs['codec_name']}/{vs['pix_fmt']} {au['codec_name']} {au['sample_rate']}Hz "
      f"sha {sha(out)} {out.stat().st_size/1e6:.1f} MB")
assert abs(dur - FRAMES / 30) < 0.1
r = run(["ffmpeg", "-v", "info", "-i", str(out), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
loud = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
print(f"loudness I={loud['input_i']} LUFS TP={loud['input_tp']} LRA={loud['input_lra']}")

cover = EP / "delivery" / "ep039-cover-v1.png"
run(["ffmpeg", "-y", "-v", "error", "-ss", "1.0", "-i", str(out),
     "-frames:v", "1", str(cover)])
print(f"cover: {cover} sha {sha(cover)[:16]}")

QC.mkdir(parents=True, exist_ok=True)
off = report["offsets"]
grabs = {"title": 1.0, "sh010-cap": off["sh010"] + 2.0, "sh020-cap": off["sh020"] + 2.0,
         "sh030-ledger": off["sh030"] + 2.5, "sh040-star": off["sh040"] + 2.0,
         "sh050-cap": off["sh050"] + 2.0, "sh055-bao": off["sh055"] + 2.0,
         "sh055-laugh": off["sh055"] + 4.5,
         "sh060-box-start": off["sh060"] + 0.4,
         "sh060-box-mid": off["sh060"] + 2.7, "freeze": TOTAL - 0.4}
for name, t in grabs.items():
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(out),
         "-frames:v", "1", str(QC / f"master-{name}.png")])
    print(f"  grab {name} @{t:.2f}s")
report["final"] = {"file": str(out), "duration": dur, "sha256": sha(out),
                   "cover": str(cover), "cover_sha256": sha(cover),
                   "loudness": loud, "title_pill_y": [y0, y1]}
(WORK / "build-report-v1.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
print("DONE")
