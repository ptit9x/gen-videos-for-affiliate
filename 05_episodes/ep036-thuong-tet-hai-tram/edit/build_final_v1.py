#!/usr/bin/env python3
"""ep036 master v1 final: Remotion chunks concat + title overlay
(first 2s only, Richard 18/12) + nocap v1 audio ->
delivery/ep036-master-v1.mp4 + cover from title frame. QC grabs."""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep036-thuong-tet-hai-tram")
WORK = EP / "edit" / "build-v1"
QC = EP / "edit" / "qc-v1"
report = json.loads((WORK / "build-report-v1.json").read_text())
TOTAL = report["total_s"]; FRAMES = report["frames"]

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
assert chunks, "no remotion chunks"
for c in chunks:
    dur = float(probe(c)["format"]["duration"])
    means = []
    for frac in (0.1, 0.3, 0.5, 0.7, 0.9):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{dur*frac:.2f}",
                            "-i", str(c), "-frames:v", "1", "-f", "rawvideo",
                            "-pix_fmt", "gray", "-"],
                           capture_output=True, check=True)
        means.append(float(np.frombuffer(r.stdout, dtype=np.uint8).mean()))
    print(f"  {c.name}: {dur:.2f}s brightness {[round(m,1) for m in means]}")
    assert min(means) > 20, f"BLACK chunk suspected: {c.name}"

title = WORK / "title-overlay.png"
nocap = EP / "edit" / "master-v1-nocap.mp4"
out = EP / "delivery" / "ep036-master-v1.mp4"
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
fp = probe(out)
dur = float(fp["format"]["duration"])
vs = [s for s in fp["streams"] if s["codec_type"] == "video"][0]
au = [s for s in fp["streams"] if s["codec_type"] == "audio"][0]
print(f"master: {dur:.3f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']} "
      f"{vs['codec_name']}/{vs['pix_fmt']} {au['codec_name']} {au['sample_rate']}Hz "
      f"sha {sha(out)[:16]} {out.stat().st_size/1e6:.1f} MB")
assert abs(dur - FRAMES / 30) < 0.1

r = run(["ffmpeg", "-v", "info", "-i", str(out), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
loud = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
print(f"loudness I={loud['input_i']} LUFS TP={loud['input_tp']} LRA={loud['input_lra']}")

cover = EP / "delivery" / "ep036-cover-v1.png"
run(["ffmpeg", "-v", "error", "-y", "-ss", "1.0", "-i", str(out),
     "-frames:v", "1", str(cover)])
print(f"cover: {cover} sha {sha(cover)[:16]}")

QC.mkdir(parents=True, exist_ok=True)
off = report["offsets"]
box_t = off["sh070"] + 0.45
grabs = {
    "sh010-title": 1.0,
    "sh010-caption": 3.0,
    "sh020-caption": off["sh020"] + 2.0,
    "sh030-caption": off["sh030"] + 2.5,
    "sh040-card": off["sh040"] + 2.0,
    "sh040-caption": off["sh040"] + 4.0,
    "sh050-caption": off["sh050"] + 2.0,
    "sh060-caption": off["sh060"] + 1.8,
    "sh060-laugh": report["laugh_at"] + 0.25,
    "sh070-box-firstword": box_t + 0.05,
    "sh070-box-mid": box_t + 2.2,
    "freeze-question": TOTAL - 1.0,
}
for name, t in grabs.items():
    p = QC / f"master-{name}.png"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(out),
         "-frames:v", "1", str(p)])
    print(f"  grab {name} t={t:.2f}")
run(["ffmpeg", "-v", "error", "-y", "-i", str(out),
     "-vf", "fps=1,scale=180:320,tile=8x5", "-frames:v", "1",
     str(QC / "master-contact-1fps.png")])
for name, t in [("sh010", 2.0), ("sh020", off["sh020"] + 2.0),
                ("sh030", off["sh030"] + 2.5), ("sh040", off["sh040"] + 4.0),
                ("sh050", off["sh050"] + 2.0), ("sh060", off["sh060"] + 1.8),
                ("sh070", box_t + 2.2)]:
    p = QC / f"corner-{name}.png"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(out),
         "-frames:v", "1", "-vf", "crop=540:640:540:1280", str(p)])
print(json.dumps({"master": str(out), "duration": dur, "loudness": loud,
                  "sha256": sha(out), "cover_sha256": sha(cover)}, indent=2))
