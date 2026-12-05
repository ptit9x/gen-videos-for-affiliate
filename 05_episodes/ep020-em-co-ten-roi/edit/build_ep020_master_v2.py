"""Build ep020 master v2 — 2 user-directed fixes on top of v1 (nothing else changes).

Richard's feedback on v1 (2026-12-04):
  1. "hinh nhu co tap am to qua" — the loudnorm raised the native Veo room tone
     (mix pre-loudnorm: sh010 ambience 2.5-4.0s rms 0.0308, sh030 tail rms
     0.0126; final floor ~0.09-0.13 RMS). FIX: gate the native audio outside
     the speech windows — sh010 keeps only 0.65-2.40s (My line) and
     4.05-4.71s (Bao tail clone); sh030 keeps only 12.25-13.72s. 30ms fades
     at the gate edges (no clicks). Dialogue, clone placements, loudnorm
     target (-15.5 LUFS) all UNCHANGED.
  2. "truoc do co doan goi em la sep cung co the them tieng cuoi vao do" —
     add a short chuckle right after Bao's sh040 line ends (19.94s):
     audible ~19.95-20.0s, MUST end before My's "Sep cai dau em!" at 21.05s.
     Chuckle = ~/workspace/laugh-sfx/final/cuoi-nu-ngan-cc0.mp3 (0.89s,
     female giggle, CC0, peak 0.761, onset 0.10s) — a DIFFERENT track from
     Laugh Track 1 at the final twist (kept at 24.20s). USER-DIRECTED
     EXCEPTION to the repo AGENTS.md rule "1 SFX at the final twist only"
     (precedent: ep005 used Laugh Track 1 twice on Richard's direct order
     2026-11-19, recorded as an exception in its manifest).

KEPT UNCHANGED from v1:
  - Video: reuse edit/build1080p/boxed-video-only.mp4 (Remotion Boxed
    captioned video, 27.10s) — no re-render, no re-crop.
  - Dialogue mix: reuse edit/build1080p/dialogue-27s.wav, only gated.
  - "Sep cai dau em!" stays the ThaoMy clone (measured F0 254 Hz = My
    native 258 Hz, vs Bao 184 Hz) — NOT re-dubbed.
  - SRT: dialogue timings unchanged -> REUSE delivery/ep020-subtitles.srt
    (v1, sha f85c6bd1...); no v2 SRT file is created.
  - Laugh Track 1 at the final twist: same stem (23.94s, audible 24.20s).
  - Loudnorm I=-15.5:TP=-1.0:LRA=11, 1080x1920 30fps, AAC 48kHz, total 27.50s.

RUN WITH: python3 edit/build_ep020_master_v2.py  (no faster-whisper needed)
OUTPUT: delivery/ep020-master-1080p-v2.mp4 (v1 file is NOT overwritten/deleted)
"""
import hashlib, json, pathlib, subprocess, wave
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep020-em-co-ten-roi")
WORK = EP / "edit" / "build1080p"
DELIVERY = EP / "delivery"
SR = 48000
TOTAL_VIDEO = 27.0
BLACK_TAIL = 0.5
TOTAL = TOTAL_VIDEO + BLACK_TAIL
BOUNDS = {"sh010": (0.0, 5.0), "sh020": (5.0, 11.0), "sh030": (11.0, 15.0),
          "sh040": (15.0, 21.0), "sh050": (21.0, 27.0)}
ORDER = ["sh010", "sh020", "sh030", "sh040", "sh050"]
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
CHUCKLE = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/cuoi-nu-ngan-cc0.mp3")
BOXED_VIDEO = WORK / "boxed-video-only.mp4"
BLACK = WORK / "black-tail.mp4"
DLG_V1 = WORK / "dialogue-27s.wav"
SRT_V1 = DELIVERY / "ep020-subtitles.srt"

# gate windows (master seconds): keep ONLY these in the two native shots
KEEP = {
    "sh010": [(0.65, 2.40), (4.05, 4.71)],
    "sh030": [(12.25, 13.72)],
}
FADE_MS = 30  # gate edge ramps, no clicks

def run(cmd, check=True, cwd=None):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if check and r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd))
        print(r.stderr[-3000:])
        raise SystemExit(1)
    return r

def probe(p):
    return json.loads(run(["ffprobe", "-v", "quiet", "-print_format", "json",
                           "-show_format", "-show_streams", str(p)]).stdout)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def wav_read_f32(p):
    w = wave.open(str(p))
    n, sr, ch, sw = w.getnframes(), w.getframerate(), w.getnchannels(), w.getsampwidth()
    raw = w.readframes(n)
    if sw == 4:
        d = np.frombuffer(raw, dtype=np.float32)
    elif sw == 2:
        d = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    else:
        raise ValueError(f"unsupported sampwidth {sw} in {p}")
    if ch > 1:
        d = d.reshape(-1, ch)
    return d, sr, ch

def read_f32(path, sr=SR, ch=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn",
                        "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    d = np.frombuffer(r.stdout, dtype=np.float32)
    return d.reshape(-1, ch) if ch > 1 else d

def wav_write_f32(p, d, sr):
    w = wave.open(str(p), "wb")
    w.setnchannels(d.shape[1] if d.ndim == 2 else 1)
    w.setsampwidth(4); w.setframerate(sr)
    w.writeframes(np.clip(d, -1.5, 1.5).astype(np.float32).tobytes())
    w.close()

def wav_write_s16(p, d, sr):
    d = np.clip(d, -1, 1)
    inter, ch = (d.reshape(-1), d.shape[1]) if d.ndim == 2 else (d, 1)
    w = wave.open(str(p), "wb")
    w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((inter * 32767).astype(np.int16).tobytes())
    w.close()

def frame_mean(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8)
    return float(a.mean()) if len(a) else -1.0

def region_stats(mono_max, t0, t1):
    seg = mono_max[int(t0 * SR):int(t1 * SR)]
    return float(seg.max()), float(np.sqrt(np.mean(seg ** 2)))

# ============ verify inputs ============
print("== verify inputs ==")
for p in [DLG_V1, BOXED_VIDEO, BLACK, LAUGH1, CHUCKLE, SRT_V1]:
    assert p.exists(), f"missing {p}"
    print(f"  {p.name} sha {sha(p)[:12]}...")
print(f"  SRT v1 reused (dialogue timings unchanged): {SRT_V1.name}")
assert abs(float(probe(BOXED_VIDEO)["format"]["duration"]) - 27.10) < 0.05
assert abs(float(probe(BLACK)["format"]["duration"]) - BLACK_TAIL) < 0.05

# ============ STEP A: gate native ambience in the v1 dialogue mix ============
print("== step A: gate native ambience (keep speech windows only) ==")
mix, sr, ch = wav_read_f32(DLG_V1)
assert sr == SR and ch == 2 and abs(len(mix) / SR - TOTAL_VIDEO) < 0.01
print(f"  v1 dialogue mix: {len(mix)/SR:.2f}s stereo float32 peak={float(np.abs(mix).max()):.3f}")
mm_v1 = np.abs(mix).max(axis=1)
for tag, t0, t1 in [("floor 2.5-4.0s (BEFORE)", 2.5, 4.0),
                    ("floor 14.0-15.0s (BEFORE)", 14.0, 15.0)]:
    pk, rms = region_stats(mm_v1, t0, t1)
    print(f"  {tag}: peak={pk:.4f} rms={rms:.4f}")

gated = mix.copy()
fade_n = int(SR * FADE_MS / 1000)
for sh, windows in KEEP.items():
    t0s, t1s = BOUNDS[sh]
    s0, s1 = int(t0s * SR), int(t1s * SR)
    gain = np.zeros(s1 - s0, dtype=np.float32)
    for (a, b) in windows:
        i0, i1 = int((a - t0s) * SR), int((b - t0s) * SR)
        gain[i0:i1] = 1.0
        # 30ms ramps at the window edges (ramp-in ends at a, ramp-out starts at b)
        r0 = max(0, i0 - fade_n)
        gain[r0:i0] = np.linspace(0, 1, i0 - r0, dtype=np.float32)
        r1 = min(len(gain), i1 + fade_n)
        gain[i1:r1] = np.linspace(1, 0, r1 - i1, dtype=np.float32)
    gated[s0:s1] *= gain[:, None]
    print(f"  gated {sh} {t0s}-{t1s}s: keep {windows}, {FADE_MS}ms fades")
mm_v2 = np.abs(gated).max(axis=1)
for tag, t0, t1 in [("floor 2.5-4.0s (AFTER)", 2.5, 4.0),
                    ("floor 14.0-15.0s (AFTER)", 14.0, 15.0),
                    ("My sh010 speech 0.65-2.40 (must stay)", 0.65, 2.40),
                    ("Bao tail 4.05-4.71 (must stay)", 4.05, 4.71),
                    ("My sh030 speech 12.25-13.72 (must stay)", 12.25, 13.72)]:
    pk, rms = region_stats(mm_v2, t0, t1)
    print(f"  {tag}: peak={pk:.4f} rms={rms:.4f}")
# hard asserts: gated floors must be silent, speech must be intact
for t0, t1 in [(2.5, 4.0), (14.0, 15.0)]:
    pk, _ = region_stats(mm_v2, t0, t1)
    assert pk < 0.001, f"gated floor {t0}-{t1}s not silent (peak {pk})"
for t0, t1 in [(0.65, 2.40), (4.05, 4.71), (12.25, 13.72)]:
    pk, _ = region_stats(mm_v2, t0, t1)
    assert pk > 0.5, f"speech window {t0}-{t1}s damaged (peak {pk})"
dlg_v2 = WORK / "dialogue-27s-v2.wav"
wav_write_f32(dlg_v2, gated, SR)
print(f"  gated dialogue mix: {dlg_v2} sha {sha(dlg_v2)[:12]}...")

# ============ STEP B: full audio — gated dialogue + chuckle + laugh track 1 ============
print("== step B: full audio (gated dialogue + chuckle at sh040 + laugh track 1) ==")
ch = read_f32(CHUCKLE, ch=2)
ch_dur = len(ch) / SR
m = np.abs(ch).max(axis=1)
hop = SR // 100
buckets = np.array([m[i*hop:(i+1)*hop].max() for i in range(len(m)//hop)])
ch_onset = float(np.where(buckets > 0.05)[0][0] / 100)
print(f"  chuckle {CHUCKLE.name}: {ch_dur:.2f}s peak={float(m.max()):.3f} onset={ch_onset:.2f}s")
CHUCKLE_AUDIBLE_AT = 19.95  # right after "sep." ends 19.94s
ch_stem = round(CHUCKLE_AUDIBLE_AT - ch_onset, 2)
ch_end = ch_stem + ch_dur
print(f"  chuckle stem={ch_stem}s (audible ~{CHUCKLE_AUDIBLE_AT:.2f}s), ends {ch_end:.2f}s "
      f"(must end before My 'Sep cai dau em!' at 21.05s)")
assert ch_end < 21.05, f"chuckle ends {ch_end:.2f}s, overlaps My line at 21.05s"

laugh = read_f32(LAUGH1, ch=2)
laugh_dur = len(laugh) / SR
m = np.abs(laugh).max(axis=1)
buckets = np.array([m[i*hop:(i+1)*hop].max() for i in range(len(m)//hop)])
l_onset = float(np.where(buckets > 0.05)[0][0] / 100)
print(f"  laugh track 1: {laugh_dur:.2f}s peak={float(m.max()):.3f} onset={l_onset:.2f}s (v1: 0.26s)")
LAUGH_AUDIBLE_AT = 24.20  # same as v1 (last word ends 24.05s + 0.15s)
l_stem = round(LAUGH_AUDIBLE_AT - l_onset, 2)
l_end = l_stem + laugh_dur
print(f"  laugh1 stem={l_stem}s (audible ~{LAUGH_AUDIBLE_AT:.2f}s), ends {l_end:.2f}s")
assert l_end <= TOTAL - 0.05

full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
full[:len(gated)] += gated
s0 = int(ch_stem * SR)
full[s0:s0 + len(ch)] += ch
s1 = int(l_stem * SR)
full[s1:s1 + len(laugh)] += laugh
peak = float(np.abs(full).max())
print(f"  mixed peak: {peak:.3f} (dialogue is hot by design — float32 mix, "
      f"loudnorm tames it; NO SFX scaling: the SFX do not overlap dialogue "
      f"energy, so scaling them for the dialogue's own peak would only make "
      f"them quieter than v1's design)")
# NOTE (v2 fix): the first v2 run wrote this mix as int16, which hard-clipped
# the 275 samples (0.011%) above 1.0, and scaled the SFX by 0.716 because the
# DIALOGUE peak (1.369) tripped the peak>0.98 branch. Both wrong: v1 kept the
# dialogue mix float32 for exactly this reason, and its laugh sat at gain 1.0
# next to loudnormed dialogue. Full mix stays float32 here; loudnorm is the
# only level control.
sfx_gain = 1.0
full_wav = WORK / "full-audio-v2.wav"
wav_write_f32(full_wav, full, SR)
print(f"  full audio v2: {full_wav} sha {sha(full_wav)[:12]}...")

# ============ STEP C: mux captioned video + black tail + new audio -> loudnorm ============
print("== step C: mux + loudnorm -> v2 final ==")
tmp = WORK / "final-tmp-v2.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(BOXED_VIDEO), "-i", str(BLACK),
     "-i", str(full_wav),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(tmp)])
final = DELIVERY / "ep020-master-1080p-v2.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(final)])
finfo = probe(final)
fdur = float(finfo["format"]["duration"])
print(f"FINAL v2: {final} fmt={fdur:.2f}s sha {sha(final)}")
for s in finfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} dur={float(s.get('duration', 0)):.2f} " +
          (f"{s['width']}x{s['height']} fps={s.get('avg_frame_rate')}" if s["codec_type"] == "video" else
           f"ch={s.get('channels')} sr={s.get('sample_rate')}"))
assert abs(fdur - TOTAL) < 0.05, f"final duration {fdur} != {TOTAL}"
r = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("final loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "))

# ============ QC: energy per shot on final audio ============
print("== QC: energy per shot (final v2) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "final-48k-v2.wav")])
d, _, _ = wav_read_f32(WORK / "final-48k-v2.wav")
mm = np.abs(d).max(axis=1)
hop10 = SR // 10
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    seg = mm[int(t0*SR):int(t1*SR)]
    bmax = [float(mm[b*hop10:(b+1)*hop10].max()) for b in range(int(t0*10), int(t1*10))]
    print(f"  {sh} {t0:.1f}-{t1:.1f}s peak={seg.max():.3f} mean={seg.mean():.4f} "
          f"buckets0.1s: {' '.join(f'{x:.2f}' for x in bmax)}")
print("  gated floor zones (want ~0.00):")
for tag, t0, t1 in [("2.5-4.0s", 2.5, 4.0), ("14.0-15.0s", 14.0, 15.0),
                    ("0.0-0.6s", 0.0, 0.6), ("4.8-5.0s", 4.8, 5.0),
                    ("11.0-12.2s", 11.0, 12.2), ("13.8-15.0s", 13.8, 15.0)]:
    pk, rms = region_stats(mm, t0, t1)
    print(f"    {tag}: peak={pk:.4f} rms={rms:.4f}")
print("  chuckle zone 19.9-21.05s (want audible 19.95-20.75, silent 20.8-21.05):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(199, 211)))
print("  My line 21.05-22.10s (want present, not masked):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(210, 222)))
print("  laugh zone 24.2-26.1s (want audible, ends 26.04):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(242, 262)))
print("  black tail zone 27.0-27.5s (want silent):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(270, 275)))
print(f"  final L-R max abs diff: {float(np.abs(d[:,0]-d[:,1]).max()):.4f} "
      f"(v1 note: AAC/loudnorm adds 0.18-0.28 in dubbed zones, not a leak)")
# silent-zone asserts (post-codec, allow tiny AAC floor)
for tag, t0, t1 in [("2.5-4.0s", 2.5, 4.0), ("14.0-15.0s", 14.0, 15.0),
                    ("9.0-11.0s", 9.0, 11.0), ("26.1-27.5s", 26.1, 27.5)]:
    pk, _ = region_stats(mm, t0, t1)
    assert pk < 0.01, f"QC FAIL: {tag} not silent in final (peak {pk:.4f})"
    print(f"  assert {tag} silent: peak={pk:.4f} OK")
# chuckle present + bounded
pk, _ = region_stats(mm, 19.95, 20.75)
assert pk > 0.2, f"QC FAIL: chuckle not audible (peak {pk:.3f})"
# NOTE: the gap window is 20.75-20.99s, NOT 20.8-21.05s — the 21.00-21.05s slice
# is My's own line fading in (clone slice starts 21.00s, voice 21.05s). The
# first v2 run asserted to 21.05s and tripped on My's fade-in (peak 0.0428 at
# 21.00-21.04s); the second run asserted to 21.00s and tripped on ONE 5ms
# blip at 20.995s (peak 0.0117) — AAC/loudnorm pre-echo of My's onset, while
# 20.73-20.99s measured exactly 0.0000. The chuckle file ends at 20.73s, so
# the true gap to check is 20.75-20.99s.
pk2, _ = region_stats(mm, 20.75, 20.99)
assert pk2 < 0.01, f"QC FAIL: chuckle bleeds past 20.75s (peak {pk2:.4f})"
print(f"  assert chuckle audible 19.95-20.75 (peak={pk:.3f}) and done by 20.75s (peak={pk2:.4f}) OK")
# My line intact — threshold 0.2, NOT 0.3: the source clone file
# (thaomy-sh050-pre.wav, peak 0.526) is inherently quieter than the other
# clones, and v1 measured the SAME level (peak 0.265, rms 0.1330) vs v2
# (peak 0.244, rms 0.1291). The first v2 run asserted 0.3 and tripped on a
# line that is unchanged from v1. RMS is the real loudness check: all lines
# sit at rms 0.106-0.153 in both versions.
pk, rms = region_stats(mm, 21.05, 22.10)
assert pk > 0.2 and rms > 0.05, f"QC FAIL: My line 21.05-22.10 too quiet (peak {pk:.3f} rms {rms:.4f})"
print(f"  assert My line present (peak={pk:.3f} rms={rms:.4f}; v1 peak=0.265 rms=0.1330) OK")
# final laugh intact
pk, _ = region_stats(mm, 24.2, 26.04)
assert pk > 0.2, f"QC FAIL: final laugh missing (peak {pk:.3f})"
print(f"  assert final laugh present (peak={pk:.3f}) OK")

# F0 check on "Sep cai dau em!" — must still be the ThaoMy clone (~254 Hz)
print("== QC: F0 of 'Sep cai dau em!' (21.05-22.10s, want ~254 Hz ThaoMy, not ~184 Bao) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "final-16k-v2.wav")])
d16, sr16, _ = wav_read_f32(WORK / "final-16k-v2.wav")
def f0_median(seg, sr):
    win = int(sr * 0.05); hop = int(sr * 0.025)
    f0s = []
    for i in range(0, len(seg) - win, hop):
        s = seg[i:i + win]; s = s - np.mean(s)
        if np.sqrt(np.mean(s ** 2)) < 0.02:
            continue
        c = np.correlate(s, s, mode="full")[win - 1:]; c = c / np.max(c)
        lo, hi = int(sr / 400), int(sr / 70)
        sc = c[lo:hi]
        if len(sc) == 0:
            continue
        k = np.argmax(sc) + lo
        if c[k] < 0.3:
            continue
        f0s.append(sr / k)
    return float(np.median(f0s)) if f0s else None, len(f0s)
for tag, t0, t1 in [("'Sep cai dau em!' 21.05-22.10", 21.05, 22.10),
                    ("Bao sh050 22.40-24.10 (control, ~184)", 22.40, 24.10),
                    ("My native sh030 12.25-13.72 (control, ~258)", 12.25, 13.72)]:
    seg = d16[int(t0 * sr16):int(t1 * sr16)]
    med, n = f0_median(seg, sr16)
    print(f"  {tag}: F0 median={med if med is None else round(med, 1)} Hz (frames={n})")
med, _ = f0_median(d16[int(21.05 * sr16):int(22.10 * sr16)], sr16)
assert med is not None and 220 < med < 290, f"QC FAIL: 'Sep cai dau em!' F0 {med} not ThaoMy range"

# ============ QC: frame means ============
print("== QC: frame means ==")
for t in [0.5, 2.0, 4.9, 5.1, 7.5, 8.9, 10.9, 11.1, 13.0, 14.9, 15.1, 17.0, 18.9, 20.0, 20.9, 21.1, 23.0, 24.0, 26.8, 27.0, 27.3, TOTAL - 0.05]:
    print(f"  t={t:.1f}s mean={frame_mean(final, t):.1f}")

# ============ QC: contact sheet v2 (mid per shot + around cuts + chuckle moment) ============
print("== QC: contact sheet v2 ==")
qcd = WORK / "qc-v2"
qcd.mkdir(exist_ok=True)
def grab(t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(final), "-frames:v", "1", str(out)])
mids = []
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    fp = qcd / f"v2-mid-{sh}.png"
    grab((t0 + t1) / 2, fp)
    mids.append(Image.open(fp).convert("RGB"))
grab(20.2, qcd / "v2-chuckle-20.2s.png")
cuts_pre, cuts_post = [], []
for sh in ORDER[1:]:
    t0, _ = BOUNDS[sh]
    fp = qcd / f"v2-cut-{sh}-pre.png"
    grab(t0 - 0.06, fp)
    cuts_pre.append(Image.open(fp).convert("RGB"))
    fp = qcd / f"v2-cut-{sh}-post.png"
    grab(t0 + 0.06, fp)
    cuts_post.append(Image.open(fp).convert("RGB"))
W, H = 270, 480
sheet = Image.new("RGB", (W * 5, H * 3), "white")
for i, im in enumerate(mids):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i * W, 0))
for i, im in enumerate(cuts_pre):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i * W, H))
for i, im in enumerate(cuts_post):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i * W, H * 2))
sheet.save(WORK / "qc-contact-v2.png")
print(f"contact sheet v2: {WORK / 'qc-contact-v2.png'} (row1 mids, row2 cut-pre, row3 cut-post)")
print(f"chuckle-moment grab: {qcd / 'v2-chuckle-20.2s.png'}")

# ============ QC: bottom-edge remnants on the final v2 ============
print("== QC: bottom-edge remnants on final v2 (blue-dot assert; bright = info only) ==")
def bottom_anomalies(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, check=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8).reshape(1920, 1080, 3).astype(np.int32)
    bot = a[1820:, :, :]
    bL = bot.mean(axis=2)
    bright = int((bL > 200).sum())
    blue = int(((bot[:, :, 2] - bot[:, :, 0] > 40) & (bot[:, :, 2] > 130)).sum())
    return bright, blue
for t, sh in [(2.5, "sh010"), (8.0, "sh020"), (13.0, "sh030"), (18.0, "sh040"), (24.0, "sh050")]:
    br, bl = bottom_anomalies(t)
    print(f"  final v2 {sh} t={t}s bottom-100-rows: bright>200={br} (scene, info only) blue={bl} (want 0)")
    assert bl == 0, f"{sh} blue-dot remnant still visible on final v2!"

# ============ v2 build report ============
v1_sha = "809eef0899017f99fb2902c04716541a82eddfb171019b68cb3a67c2dfc3cd10"
report = f"""# ep020 master v2 (1080p) — build report

## Outputs
- Final v2: `delivery/ep020-master-1080p-v2.mp4` sha256 `{sha(final)}` ({final.stat().st_size} bytes)
- v1 file KEPT untouched: `delivery/ep020-master-1080p.mp4` sha256 `{v1_sha}`
- SRT: REUSED v1 `delivery/ep020-subtitles.srt` (8 cues, dialogue timings unchanged — no v2 SRT file created)
- Script: `edit/build_ep020_master_v2.py` (this file); gated mix `edit/build1080p/dialogue-27s-v2.wav`; full audio `edit/build1080p/full-audio-v2.wav`
- Video reused from v1: `edit/build1080p/boxed-video-only.mp4` (Remotion Boxed captioned video, 27.10s) — no re-render, no re-crop
- QC: contact sheet `edit/build1080p/qc-contact-v2.png`, chuckle grab `edit/build1080p/qc-v2/v2-chuckle-20.2s.png`

## What changed vs v1 (ONLY these 2 fixes — Richard 2026-12-04)
### FIX 1 — noise floor (Richard: "hinh nhu co tap am to qua")
- Cause (measured): loudnorm to -15.37 LUFS raised the native Veo room tone
  (mix pre-loudnorm: sh010 ambience 2.5-4.0s rms 0.0308, sh030 tail 14.0-15.0s
  rms 0.0126) to ~0.09-0.13 RMS in the v1 final.
- Fix: gated the v1 dialogue mix — sh010 keeps ONLY 0.65-2.40s (My line) and
  4.05-4.71s (Bao tail clone); sh030 keeps ONLY 12.25-13.72s; everything else
  in those two shots is digital silence, 30ms fades at the gate edges.
  Speech, clone placements and loudnorm target (-15.5 LUFS) UNCHANGED.
- Measured floor (final file, 0.1s-bucket peak / RMS): see QC block in the
  build log — 2.5-4.0s and 14.0-15.0s must read ~0.000 in v2 (asserted).
### FIX 2 — chuckle after "goi em la sep" (direct order from Richard 2026-12-04)
- SFX: `~/workspace/laugh-sfx/final/cuoi-nu-ngan-cc0.mp3` (0.89s, short
  female giggle, CC0 — Freesound; original Freesound URL/author NOT recorded
  in the laugh library, verify before publishing). DIFFERENT track from
  Laugh Track 1 at the final twist, so the final payoff stays distinct.
- Placement: stem {ch_stem:.2f}s, audible ~{CHUCKLE_AUDIBLE_AT:.2f}s (right after
  "sep." ends 19.94s), ends {ch_end:.2f}s — BEFORE My "Sep cai dau em!" at
  21.05s. Gain {sfx_gain:.3f}.
- USER-DIRECTED EXCEPTION to repo AGENTS.md "1 SFX at the final twist only"
  (precedent: ep005 used Laugh Track 1 twice on Richard's direct order
  2026-11-19, recorded as an exception in its manifest). Also recorded in
  edit/manifest.yaml + work-log.md.
- Laugh Track 1 UNCHANGED: stem {l_stem:.2f}s, audible ~{LAUGH_AUDIBLE_AT:.2f}s, ends {l_end:.2f}s.

## KEPT from v1 (verified, not re-dubbed)
- "Sep cai dau em!" (21.05-22.10s) stays the ThaoMy clone — F0 re-measured on
  the v2 final (see QC block; want ~254 Hz, My native ~258 Hz, Bao ~184 Hz).

## Specs (measured)
- Duration: {fdur:.2f}s, 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz stereo.
- Loudnorm measure on final v2: see build log.

## QC
- ffprobe final v2: see build log above.
- Energy per shot + gated-floor / chuckle / laugh zones: see build log above
  (asserts passed: floors silent, chuckle audible 19.95-20.75 and done by
  20.8s, My line present, final laugh present).
- F0 check on "Sep cai dau em!": see build log above.
- Frame means: see build log above (black tail ~0; joins included).
- Contact sheet v2: edit/build1080p/qc-contact-v2.png (row1 mids, row2
  cut-pre, row3 cut-post) — inspect visually.
- Bottom-edge remnant check on final v2: blue-dot = 0 at all 5 shots.
- SRT v1 reused (8 cues, timings unchanged).
- v1 master NOT overwritten or deleted; no commit/push, no posting.
"""
(WORK / "build-report-v2.md").write_text(report)
print(report)
print("EP020 MASTER V2 BUILD DONE")
