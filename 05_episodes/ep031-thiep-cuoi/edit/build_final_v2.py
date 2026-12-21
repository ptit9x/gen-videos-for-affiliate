#!/usr/bin/env python3
"""ep031 master v2 final: join Remotion caption chunks (concat filter) +
title pill overlay t<2s + audio copy from nocap -> delivery master.
Then cover (t=1.0 frame, title visible) + QC frame grabs + brightness
check per chunk (black-frame OOM guard) + loudness/duration report.
Run after: build_ep031_master_v1.py, build_captions_v1.py, make_title.py,
and Remotion chunk renders into edit/build-v2/chunk-*.mp4.
"""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep031-thiep-cuoi")
WORK = EP / "edit" / "build-v2"
QC = EP / "edit" / "qc-v2"
report = json.loads((WORK / "build-report-v2.json").read_text())
TOTAL = report["total_s"]
FRAMES = int(round(TOTAL * 30))

def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd)); print(r.stderr[-3000:])
        raise SystemExit(1)
    return r

def probe(p):
    return json.loads(run(["ffprobe", "-v", "quiet", "-print_format", "json",
                           "-show_format", "-show_streams", str(p)]).stdout)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

chunks = sorted(WORK.glob("chunk-*.mp4"))
assert chunks, "no chunks rendered"
print(f"chunks: {[c.name for c in chunks]} total frames {FRAMES}")

# brightness check per chunk (sample 5 frames each)
for c in chunks:
    dur = float(probe(c)["format"]["duration"])
    means = []
    for frac in (0.1, 0.3, 0.5, 0.7, 0.9):
        t = dur * frac
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(c),
                            "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                           capture_output=True, check=True)
        means.append(float(np.frombuffer(r.stdout, dtype=np.uint8).mean()))
    print(f"  {c.name}: {dur:.2f}s brightness {[round(m,1) for m in means]}")
    assert min(means) > 20, f"BLACK chunk suspected: {c.name} {means}"

title = EP / "edit" / "build-v1" / "title-overlay.png"  # same pill as v1
nocap = EP / "edit" / "master-v2-nocap.mp4"
out = EP / "delivery" / "ep031-master-v2.mp4"
out.parent.mkdir(parents=True, exist_ok=True)
cmd = ["ffmpeg", "-y", "-v", "error"]
for c in chunks:
    cmd += ["-i", str(c)]
cmd += ["-framerate", "30", "-loop", "1", "-t", "2", "-i", str(title),
        "-i", str(nocap), "-filter_complex",
        "".join(f"[{i}:v]" for i in range(len(chunks))) +
        f"concat=n={len(chunks)}:v=1:a=0[base];"
        f"[base][{len(chunks)}:v]overlay=0:0:enable='lt(t,2)'[vout]",
        "-map", "[vout]", "-map", f"{len(chunks) + 1}:a",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium",
        "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "copy", "-frames:v", str(FRAMES), str(out)]
run(cmd)
fp = probe(out)
dur = float(fp["format"]["duration"])
vs, a_s = fp["streams"][0], fp["streams"][1]
print(f"master: {dur:.3f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']} "
      f"{a_s['codec_name']} {a_s['sample_rate']}Hz sha {sha(out)[:16]} "
      f"{out.stat().st_size / 1e6:.1f} MB")
assert abs(dur - TOTAL) < 0.1, f"duration drift {dur} vs {TOTAL}"

r = run(["ffmpeg", "-v", "info", "-i", str(out), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
m = re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr)
loud = json.loads(m.group(0)) if m else {}
print(f"loudness I={loud.get('input_i')} LUFS TP={loud.get('input_tp')} "
      f"LRA={loud.get('input_lra')}")

# cover at t=1.0 (title pill visible) + QC grabs per shot
QC.mkdir(parents=True, exist_ok=True)
cover = EP / "delivery" / "ep031-cover-v2.png"
run(["ffmpeg", "-v", "error", "-y", "-ss", "1.0", "-i", str(out),
     "-frames:v", "1", str(cover)])
print(f"cover: {cover} sha {sha(cover)[:16]}")
off = {"sh010":0.0,"sh020":6.50,"sh030":11.80,"sh040":18.60,"sh050":24.40,"sh060":29.90}
grabs = {
    "sh010-title-card": 1.0,
    "sh010-card-t1": 1.0,
    "sh010-card-t3": 3.0,
    "sh010-card-t5p5": 5.5,
    "sh020-caption": off["sh020"] + 2.5,
    "sh030-transfer": off["sh030"] + 3.0,
    "sh040-caption": off["sh040"] + 3.0,
    "sh050-card-t1": off["sh050"] + 1.0,
    "sh050-card-t3": off["sh050"] + 3.0,
    "sh050-card-t5": off["sh050"] + 5.0,
    "sh060-caption-freeze": TOTAL - 1.5,
}
for name, t in grabs.items():
    p = QC / f"master-{name}.png"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(out),
         "-frames:v", "1", str(p)])
    print(f"  grab {name} t={t:.2f} -> {p.name}")
# contact sheet 1fps
run(["ffmpeg", "-v", "error", "-y", "-i", str(out),
     "-vf", "fps=1,scale=180:320,tile=8x5", "-frames:v", "1",
     str(QC / "master-contact-1fps.png")])
print("contact sheet edit/qc-v2/master-contact-1fps.png")
# bottom-right corner crops per shot (sparkle-gone proof, no patch blur)
for name, t in [("sh010", 3.0), ("sh020", off["sh020"] + 2.5),
                ("sh030", off["sh030"] + 3.0), ("sh040", off["sh040"] + 3.0),
                ("sh050", off["sh050"] + 3.0), ("sh060", off["sh060"] + 2.5)]:
    p = QC / f"corner-{name}.png"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(out),
         "-frames:v", "1", "-vf", "crop=540:640:540:1280", str(p)])
    print(f"  corner {name} t={t:.2f} -> {p.name}")
print(json.dumps({"master": str(out), "duration": dur, "loudness": loud,
                  "sha256": sha(out)}, indent=2))
