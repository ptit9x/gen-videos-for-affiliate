#!/usr/bin/env python3
"""Build ep031 master v2 (nocap) — CROP instead of inpaint.

Richard 12/12 on v1: "vá không đẹp, vẫn crop thì hơn" (inpaint patch
near Bao/rug ugly; crop like ep028 v8). Plus: invitation cards must
track the phone per-frame with tilt/perspective + screen realism
(warm dim, glare, rounded corners, slight blur/noise), not a flat
static white card. Transfer card moved up in Remotion (TransferCard).

Sparkle measured on disk (strict white core scan, all 6 shots):
core x>=816, y>=1600; glow extent ~x771, y1583 (v1 manifest).
A 90% top-left crop still includes the sparkle, so the window must
end above it: crop 882x1568 at x=92,y=0 (81.7% width, bottom 1568,
15px above glow / 32px above core), lanczos upscale to 1080x1920
(x1.2245). Keeps face/body/arms/phone/Bao's face; clips Bao's
rump/paws, dress below hip, lowered phone in sh020/sh040 tails.
No inpaint/delogo anywhere.

Everything else identical to v1: same trims (sh010 0-6.50,
sh020 0.45-5.75, sh030 0-6.80, sh040 0.55-6.35, sh050 0-5.50,
sh060 0-5.00 + freeze 3.0s = 37.90s/1137 frames), same audio
(stream-copied from master-v1-nocap.mp4, loudness unchanged),
same captions/title/question in Remotion stage.

Invitation tracking: LK optical flow on phone border/fingers/hand
features from ref frame t=2.0s (forward+backward), affine partial
per source frame, smoothed; card art warped (perspective) onto the
tracked screen quad, transformed into cropped 1080x1920 coords.

RUN: PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages \
     python3 edit/build_ep031_master_v2.py
OUT: edit/master-v2-nocap.mp4 + edit/build-v2/ intermediates + report
"""
import hashlib, json, pathlib, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep031-thiep-cuoi")
WORK = EP / "edit" / "build-v2"
CROP_X, CROP_W, CROP_H = 92, 882, 1568
SCALE = 1080 / CROP_W
FREEZE_S = 3.0
SEGMENTS = [  # shot, src, trim_in, trim_out
    ("sh010", "generated/sh010/sh010-take001-1080p.mp4", 0.00, 6.50),
    ("sh020", "generated/sh020/sh020-take001-1080p.mp4", 0.45, 5.75),
    ("sh030", "generated/sh030/sh030-take001-1080p.mp4", 0.00, 6.80),
    ("sh040", "generated/sh040/sh040-take001-1080p.mp4", 0.55, 6.35),
    ("sh050", "generated/sh050/sh050-take001-1080p.mp4", 0.00, 5.50),
    ("sh060", "generated/sh060/sh060-take001-1080p.mp4", 0.00, 5.00),
]
# master-frame windows for invitation cards (same as v1 Remotion)
CARD_WINDOWS = {  # master frame range, variant, shot, clip offset frames
    "sh010": (15, 194, "wedding", 0),
    "sh050": (747, 896, "baby", 732),
}
# phone screen quad at ref t=2.0s, source 1080x1920 coords (measured
# on zoom grid: screen x~770-950 y~730-1085, slight -2deg tilt;
# card inset ~6px inside screen so thumb/fingers stay uncovered)
QUAD_REF = np.array([[778, 740], [942, 733], [944, 1076], [780, 1083]],
                    dtype=np.float64)
# per-shot quad correction (source px): sh050 LK affine sat ~14px right
# of the actual screen on QC grabs (black strip left of card) — shift back
QUAD_OFFSET = {"sh010": (0, 0), "sh050": (-24, 8)}
REF_T = 2.0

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

WORK.mkdir(parents=True, exist_ok=True)

print("=== STEP A: segments (trim + crop 882x1568@92,0 + lanczos upscale) ===")
seg_inputs = []
for shot, src, a, b in SEGMENTS:
    frames = int(round((b - a) * 30))
    out = WORK / f"seg-{shot}.mp4"
    if out.exists() and abs(float(probe(out)["format"]["duration"]) - (b-a)) < 0.05:
        print(f"  {shot}: cached"); seg_inputs.append(out); continue
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.2f}", "-i", str(EP / src),
         "-vf", f"crop={CROP_W}:{CROP_H}:{CROP_X}:0,"
                f"scale=1080:1920:flags=lanczos,fps=30,setsar=1",
         "-frames:v", str(frames), "-an",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    got = float(probe(out)["format"]["duration"])
    print(f"  {shot}: {frames} frames {got:.3f}s")
    seg_inputs.append(out)
# freeze tail from last frame of sh060 segment (still, not tpad)
last_png = WORK / "sh060-last.png"
run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.1",
     "-i", str(WORK / "seg-sh060.mp4"), "-frames:v", "1", str(last_png)])
freeze = WORK / "seg-freeze.mp4"
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30",
     "-i", str(last_png), "-frames:v", str(int(FREEZE_S * 30)), "-an",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(freeze)])
seg_inputs.append(freeze)
print(f"  freeze: {int(FREEZE_S*30)} frames")

print("=== STEP A2: concat filter ===")
inputs = []
for p in seg_inputs:
    inputs += ["-i", str(p)]
fc = "".join(f"[{i}:v]" for i in range(len(seg_inputs))) + \
     f"concat=n={len(seg_inputs)}:v=1:a=0[v]"
cut = WORK / "cut.mp4"
if not cut.exists():
  run(["ffmpeg", "-y", "-v", "error"] + inputs +
    ["-filter_complex", fc, "-map", "[v]", "-r", "30",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(cut)])
cut_dur = float(probe(cut)["format"]["duration"])
print(f"  cut.mp4 {cut_dur:.3f}s")
assert abs(cut_dur - 37.90) < 0.05

# ---- phone tracking (LK affine from ref frame, fwd + bwd) ----
def track_phone(shot, src, t_start, t_end):
    """Return (times[], affines[]) mapping ref-frame coords -> frame t."""
    cap = cv2.VideoCapture(str(EP / src))
    fps = cap.get(cv2.CAP_PROP_FPS)
    ref_i = int(round(REF_T * fps))
    cap.set(cv2.CAP_PROP_POS_FRAMES, ref_i)
    ok, ref = cap.read(); assert ok
    gray0 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
    mask = np.zeros(gray0.shape, np.uint8)
    mask[690:1140, 735:1005] = 255      # phone + fingers + hand
    mask[760:1060, 795:925] = 0         # punch uniform screen interior
    pts = cv2.goodFeaturesToTrack(gray0, 300, 0.01, 8, mask=mask, blockSize=5)
    assert pts is not None and len(pts) > 30, shot
    print(f"  {shot}: {len(pts)} features @ref t={REF_T}")
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    affines = {ref_i: np.array([[1, 0, 0], [0, 1, 0]], dtype=np.float64)}
    # forward
    prev, prev_pts, alive = gray0, pts.copy(), np.ones(len(pts), bool)
    cap.set(cv2.CAP_PROP_POS_FRAMES, ref_i + 1)
    for i in range(ref_i + 1, total):
        ok, fr = cap.read()
        if not ok: break
        gray = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        nxt, st, _ = cv2.calcOpticalFlowPyrLK(
            prev, gray, prev_pts, None, winSize=(21, 21), maxLevel=3,
            criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
        good = (st.ravel() == 1) & alive
        if good.sum() >= 12:
            M, inl = cv2.estimateAffinePartial2D(
                pts[good].reshape(-1, 2), nxt[good].reshape(-1, 2),
                method=cv2.RANSAC, ransacReprojThreshold=3)
            if M is not None:
                affines[i] = M
        prev, prev_pts, alive = gray, nxt, good
        if i / fps > t_end + 0.2: break
    # backward (read frames into list from start to ref)
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
    frames = []
    for i in range(ref_i):
        ok, fr = cap.read()
        frames.append(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY) if ok else None)
    prev, prev_pts, alive = gray0, pts.copy(), np.ones(len(pts), bool)
    for i in range(ref_i - 1, -1, -1):
        if frames[i] is None: break
        gray = frames[i]
        nxt, st, _ = cv2.calcOpticalFlowPyrLK(
            prev, gray, prev_pts, None, winSize=(21, 21), maxLevel=3,
            criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
        good = (st.ravel() == 1) & alive
        if good.sum() >= 12:
            M, inl = cv2.estimateAffinePartial2D(
                pts[good].reshape(-1, 2), nxt[good].reshape(-1, 2),
                method=cv2.RANSAC, ransacReprojThreshold=3)
            if M is not None:
                affines[i] = M
        prev, prev_pts, alive = gray, nxt, good
        if i / fps < t_start - 0.2: break
    cap.release()
    idx = sorted(affines)
    times = np.array([i / fps for i in idx])
    mats = np.stack([affines[i] for i in idx])  # Nx2x3
    # smooth each element: median3 then gaussian sigma=2 samples
    sm = mats.copy()
    for k in range(2):
        for j in range(3):
            v = mats[:, k, j].copy()
            med = np.array([np.median(v[max(0, i-1):i+2]) for i in range(len(v))])
            ker = np.exp(-0.5 * (np.arange(-6, 7) / 2.0) ** 2); ker /= ker.sum()
            sm[:, k, j] = np.convolve(np.pad(med, 6, mode="edge"), ker, "valid")
    # stats: quad center travel + rotation range in window
    centers, rots = [], []
    for M in sm:
        q = (M[:, :2] @ QUAD_REF.T).T + M[:, 2]
        centers.append(q.mean(axis=0))
        rots.append(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    centers = np.array(centers)
    print(f"  {shot}: tracked {len(idx)} frames t={times[0]:.2f}-{times[-1]:.2f} "
          f"center x {centers[:,0].min():.0f}-{centers[:,0].max():.0f} "
          f"y {centers[:,1].min():.0f}-{centers[:,1].max():.0f} "
          f"rot {min(rots):+.2f}..{max(rots):+.2f}deg")
    return times, sm

def affine_at(times, mats, t):
    if t <= times[0]: return mats[0]
    if t >= times[-1]: return mats[-1]
    i = np.searchsorted(times, t)
    w = (t - times[i-1]) / (times[i] - times[i-1])
    return mats[i-1] * (1 - w) + mats[i] * w

# ---- invitation card art (warm-dimmed, screen-like) ----
def card_art(variant):
    W, H = 520, 1040
    wedding = variant == "wedding"
    top = (243, 230, 207) if wedding else (246, 227, 232)
    bot = (232, 211, 174) if wedding else (217, 230, 242)
    accent = (168, 124, 32) if wedding else (190, 96, 138)
    ink = (112, 82, 26) if wedding else (146, 58, 98)
    grad = np.zeros((H, W, 3), np.float32)
    for y in range(H):
        w = y / (H - 1)
        grad[y, :, :] = np.array(top) * (1 - w) + np.array(bot) * w
    # warm room tint + dim (screen in warm light, not flat white)
    grad *= np.array([0.94, 0.90, 0.82], np.float32)
    # vignette: edges fall off like a real screen
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W/2) / (W*0.72)) ** 2 + ((yy - H/2) / (H*0.62)) ** 2)
    grad *= (1 - 0.16 * np.clip(d - 0.55, 0, 1) ** 1.5)[..., None]
    img = Image.fromarray(np.clip(grad, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d_ = ImageDraw.Draw(img)
    # double border
    d_.rounded_rectangle([26, 26, W-27, H-27], radius=34, outline=accent + (235,), width=5)
    d_.rounded_rectangle([44, 44, W-45, H-45], radius=26, outline=accent + (200,), width=2)
    serif = "/usr/share/fonts/truetype/noto/NotoSerif-ExtraBoldItalic.ttf"
    lines = ["Thiệp", "Cưới"] if wedding else ["Thiệp", "Đầy Tháng"]
    # ornament: small diamond + rules
    cy = 300
    d_.line([W//2 - 90, cy, W//2 - 26, cy], fill=accent + (220,), width=3)
    d_.line([W//2 + 26, cy, W//2 + 90, cy], fill=accent + (220,), width=3)
    d_.polygon([(W//2, cy-16), (W//2+13, cy), (W//2, cy+16), (W//2-13, cy)],
               fill=accent + (235,))
    y = 360
    for ln in lines:
        size = 118 if len(ln) <= 5 else 88
        font = ImageFont.truetype(serif, size)
        bb = d_.textbbox((0, 0), ln, font=font)
        d_.text(((W - (bb[2]-bb[0]))/2 - bb[0], y - bb[1]), ln, font=font,
                fill=ink + (255,))
        y += int(size * 1.32)
    d_.line([W//2 - 56, y + 26, W//2 + 56, y + 26], fill=accent + (220,), width=4)
    # heart / star motif (DejaVu has the glyphs)
    motif = "♥" if wedding else "★"
    mfont = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 54)
    bb = d_.textbbox((0, 0), motif, font=mfont)
    d_.text(((W - (bb[2]-bb[0]))/2 - bb[0], y + 52 - bb[1]), motif,
            font=mfont, fill=accent + (235,))
    # diagonal screen glare (soft white band, stronger top-left)
    glare = np.zeros((H, W), np.float32)
    band = (xx * 0.55 + yy * 0.30) / (W * 0.55 + H * 0.30)  # 0..1 diag
    glare += 0.13 * np.exp(-0.5 * ((band - 0.30) / 0.16) ** 2)
    glare += 0.07 * np.exp(-0.5 * ((band - 0.62) / 0.10) ** 2)
    arr = np.asarray(img).astype(np.float32)
    arr[..., :3] = arr[..., :3] * (1 - glare[..., None]) + 255 * glare[..., None]
    # rounded screen corners alpha
    alpha = Image.new("L", (W, H), 0)
    ImageDraw.Draw(alpha).rounded_rectangle([0, 0, W-1, H-1], radius=64, fill=255)
    arr[..., 3] = np.asarray(alpha)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    # slight softness like a photographed screen
    img = img.filter(ImageFilter.GaussianBlur(1.1))
    img.save(WORK / f"card-{variant}.png")
    return cv2.cvtColor(np.asarray(img), cv2.COLOR_RGBA2BGRA)

print("=== STEP B: track phone + composite invitation cards ===")
tracks = {}
for shot, (f0, f1, variant, off) in CARD_WINDOWS.items():
    src = dict((s, p) for s, p, a, b in SEGMENTS)[shot]
    tracks[shot] = track_phone(shot, src, (f0 - off) / 30, (f1 - off) / 30)
arts = {v: card_art(v) for v in ("wedding", "baby")}
rng = np.random.default_rng(31)

cap = cv2.VideoCapture(str(cut))
enc = subprocess.Popen(
    ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
     "-s", "1080x1920", "-r", "30", "-i", "-",
     "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(WORK / "cut-cards.mp4")],
    stdin=subprocess.PIPE)
n = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    for shot, (f0, f1, variant, off) in CARD_WINDOWS.items():
        if f0 <= n <= f1:
            times, mats = tracks[shot]
            M = affine_at(times, mats, (n - off) / 30)
            quad_src = (M[:, :2] @ QUAD_REF.T).T + M[:, 2] \
                + np.array(QUAD_OFFSET[shot], dtype=np.float64)
            quad_out = np.stack([(quad_src[:, 0] - CROP_X) * SCALE,
                                 quad_src[:, 1] * SCALE], axis=1)
            art = arts[variant]
            ah, aw = art.shape[:2]
            # warp only the card ROI (full-frame warp+noise was slow)
            x0 = max(0, int(quad_out[:, 0].min()) - 8)
            x1 = min(1080, int(quad_out[:, 0].max()) + 9)
            y0 = max(0, int(quad_out[:, 1].min()) - 8)
            y1 = min(1920, int(quad_out[:, 1].max()) + 9)
            Hm = cv2.getPerspectiveTransform(
                np.array([[0, 0], [aw-1, 0], [aw-1, ah-1], [0, ah-1]], np.float32),
                (quad_out - [x0, y0]).astype(np.float32))
            warped = cv2.warpPerspective(art, Hm, (x1 - x0, y1 - y0),
                                         flags=cv2.INTER_LINEAR)
            alpha = warped[..., 3:4].astype(np.float32) / 255.0
            alpha = cv2.GaussianBlur(alpha, (0, 0), 0.8)[..., None]
            fade = min(1.0, (n - f0 + 1) / 9)  # screen-on fade ~0.3s
            alpha *= fade
            card = warped[..., :3].astype(np.float32)
            # sensor-ish noise on the card only, matched to video grain
            card += rng.normal(0, 2.2, card.shape[:2])[..., None]
            roi = fr[y0:y1, x0:x1].astype(np.float32)
            fr[y0:y1, x0:x1] = np.clip(
                card * alpha + roi * (1 - alpha), 0, 255).astype(np.uint8)
    enc.stdin.write(fr.tobytes())
    n += 1
cap.release(); enc.stdin.close(); enc.wait()
assert enc.returncode == 0 and n == 1137, (enc.returncode, n)
print(f"  cut-cards.mp4 {n} frames")

print("=== STEP C: mux audio copy from v1 nocap -> master-v2-nocap ===")
nocap = EP / "edit" / "master-v2-nocap.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(WORK / "cut-cards.mp4"),
     "-i", str(EP / "edit" / "master-v1-nocap.mp4"),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy",
     "-t", "37.90", str(nocap)])
fp = probe(nocap)
print(f"  nocap {fp['format']['duration']}s sha {sha(nocap)[:16]} "
      f"{nocap.stat().st_size/1e6:.1f} MB")
# Remotion input
import shutil
shutil.copy(nocap, EP / "edit" / "remotion" / "public" / "video.mp4")
print("  copied to remotion/public/video.mp4")

report = {
    "episode": "ep031", "version": "v2-nocap",
    "crop": {"x": CROP_X, "y": 0, "w": CROP_W, "h": CROP_H,
             "scale": SCALE, "out": "1080x1920 lanczos"},
    "sparkle_measured": "core x>=816 y>=1600, glow ~x771 y1583; crop bottom 1568",
    "trims": {s: [a, b] for s, _p, a, b in SEGMENTS},
    "freeze_s": FREEZE_S, "total_s": 37.90, "frames": 1137,
    "audio": "stream copy from master-v1-nocap.mp4 (identical loudness)",
    "card_windows_master_frames": {k: list(v) for k, v in CARD_WINDOWS.items()},
    "quad_ref_source": QUAD_REF.tolist(), "ref_t": REF_T,
    "sha256": sha(nocap),
}
(WORK / "build-report-v2.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("  report edit/build-v2/build-report-v2.json")
