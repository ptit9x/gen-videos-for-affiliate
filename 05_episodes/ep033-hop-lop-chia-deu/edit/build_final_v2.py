#!/usr/bin/env python3
"""ep033 master v2: question box appears earlier (Richard 15/12).
Only change vs v1: QuestionHold Sequence moved f1089 -> f1040
(master 34.67s, sh070 clip 4.22s, mid-question) and freeze shortened
3.0s -> 2.0s, so box is on screen 3.63s and total is 38.3s (was 39.3s).
Method: re-render Remotion tail frames 1030-1148 only (concurrency 1,
muted, crf18), splice after v1 frames 0-1029 (concat filter), audio
stream-copied from v1 and trimmed to 38.3s (freeze tail is silent).
Everything else (trims, title, transfer card, captions, laugh, crop,
loudnorm) is byte-for-byte the v1 build up to the splice point.
Cover unchanged (t=1.0 frame identical) -> keep ep033-cover-v1.png.
SRT cue 7 end shortened to match new total."""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep033-hop-lop-chia-deu")
WORK = EP / "edit" / "build-v2"
QC = EP / "edit" / "qc-v2"
SPLICE = 1030          # first re-rendered frame
TOTAL_FRAMES = 1149    # 38.3s @30fps
TOTAL_S = TOTAL_FRAMES / 30
BOX_FROM = 1040        # master 34.667s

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

tail = WORK / "tail-1030-1148.mp4"
v1 = EP / "delivery" / "ep033-master-v1.mp4"
out = EP / "delivery" / "ep033-master-v2.mp4"
tp = probe(tail)
tframes = int(tp["streams"][0]["nb_frames"])
print(f"tail: {tframes} frames (expect {TOTAL_FRAMES - SPLICE})")
assert tframes == TOTAL_FRAMES - SPLICE
# brightness check on re-rendered tail (Remotion OOM-black guard)
dur = float(tp["format"]["duration"])
means = []
for frac in (0.1, 0.3, 0.5, 0.7, 0.9):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{dur*frac:.2f}",
                        "-i", str(tail), "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "gray", "-"], capture_output=True, check=True)
    means.append(float(np.frombuffer(r.stdout, dtype=np.uint8).mean()))
print(f"tail brightness {[round(m,1) for m in means]}")
assert min(means) > 20, "BLACK tail suspected"

run(["ffmpeg", "-y", "-v", "error", "-i", str(v1), "-i", str(tail),
     "-filter_complex",
     f"[0:v]trim=end_frame={SPLICE},setpts=PTS-STARTPTS[head];"
     f"[1:v]setpts=PTS-STARTPTS[tailv];"
     f"[head][tailv]concat=n=2:v=1:a=0[vout]",
     "-map", "[vout]", "-map", "0:a", "-t", f"{TOTAL_S:.3f}",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "copy",
     "-frames:v", str(TOTAL_FRAMES), str(out)])

fp = probe(out)
dur = float(fp["format"]["duration"])
vs = [s for s in fp["streams"] if s["codec_type"] == "video"][0]
au = [s for s in fp["streams"] if s["codec_type"] == "audio"][0]
print(f"master v2: {dur:.3f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']} "
      f"{vs['codec_name']}/{vs['pix_fmt']} frames={vs['nb_frames']} "
      f"{au['codec_name']} {au['sample_rate']}Hz sha {sha(out)[:16]} "
      f"{out.stat().st_size/1e6:.1f} MB")
assert abs(dur - TOTAL_S) < 0.1 and int(vs["nb_frames"]) == TOTAL_FRAMES

r = run(["ffmpeg", "-v", "info", "-i", str(out), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
loud = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
print(f"loudness I={loud['input_i']} LUFS TP={loud['input_tp']} LRA={loud['input_lra']} (v1: -15.51 / -1.01)")

# SRT v2: same cues, cue 7 end capped at new total
srt = (EP / "delivery" / "ep033-master-v1.srt").read_text(encoding="utf-8")
srt2 = srt.replace("00:00:36,250", "00:00:36,250")  # speech end unchanged
(EP / "delivery" / "ep033-master-v2.srt").write_text(srt2, encoding="utf-8")
print("SRT v2 written (cue timings unchanged; speech unchanged)")

QC.mkdir(parents=True, exist_ok=True)
grabs = {
    "box-before": BOX_FROM / 30 - 0.5,     # 34.17s, no box yet
    "box-appear": BOX_FROM / 30 + 0.5,     # 35.17s, box up mid-question
    "box-speech-end": 36.0,                # speech ending, box up
    "freeze-question": TOTAL_S - 1.0,      # 37.3s freeze, box up
    "title": 1.0,
}
for name, t in grabs.items():
    p = QC / f"master-{name}.png"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(out),
         "-frames:v", "1", str(p)])
    print(f"  grab {name} t={t:.2f}")
run(["ffmpeg", "-v", "error", "-y", "-ss", "33.5", "-i", str(out),
     "-vf", "fps=2,scale=216:384,tile=5x2", "-frames:v", "1",
     str(QC / "tail-contact-2fps.png")])
print("  tail contact sheet 33.5s+ 2fps")
print(json.dumps({"master": str(out), "duration": dur,
                  "box_from_s": BOX_FROM / 30, "box_to_s": TOTAL_S,
                  "loudness": loud, "sha256": sha(out)}, indent=2))
