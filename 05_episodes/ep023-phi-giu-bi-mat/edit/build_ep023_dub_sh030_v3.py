"""ep023 sh030 RE-DUB v3: word-by-word rhythm match, NO atempo in the middle.

Problem (Richard 22:23): v2 still 'chua khop lam', off in the MIDDLE
('chi co lam gi sai dau'). Diagnosis: v2's middle segment B was slowed
atempo 0.8696 (1.15x) — onsets matched (<=0.12s) but every syllable ran 15%
longer than the real mouth, so the mouth had closed while the sound was still
ringing. Lesson: onset match is not enough; syllable LENGTH must match too.

v3 approach: NO stretch anywhere (atempo = 1.0). The clone's middle block
runs uniformly ~0.46-0.52s fast vs native, so it can be re-placed as BLOCKS
with different offsets — the internal rhythm is already close:
  t1.0 middle rel onsets: chi 0.86 co 0.96 lam 1.16 gi 1.38 sai 1.62 dau 1.94
  native rel onsets:      chi 1.20 co 1.42 lam 1.64 gi 1.84 sai 2.08 dau 2.46
  -> single block shift +0.46: chi +0.12 co 0.00 lam -0.02 gi 0.00 sai 0.00 dau -0.06
  -> split at lam|gi (dip 0.125, see below): B1 [chi co lam] +0.40, B2 [gi sai dau] +0.48
     chi +0.06 co -0.06 lam -0.08 gi +0.02 sai +0.02 dau -0.04 (max 0.08s)
Segments (all natural speed, cuts at energy minima, fades on joins):
  A 'Khong,'   <- t1.0 [0.10, cut1]       onset 1.50 (same as v2)
  B1 'chi co lam' <- t1.0 [cut1, cut_mid] 'chi' -> 2.68
  B2 'gi sai dau' <- t1.0 [cut_mid, cut2] 'gi'  -> 3.28 ('dau' truncated
       to 0.20s by cut2, matching native 0.21s; t1.0 natural 'dau' is 0.33s)
  C 'ma phai giau' <- t0.6 [cut3, off06+0.03] 'ma' -> 4.10 (same as v2)
Cut dips measured 22:28 (10ms env): cut1 0.81s = 0.000 true silence;
cut_mid ~1.39s = 0.125 (lam|gi, /g/ closure); cut2 2.14s = 0.064;
cut3 1.82s = 0.072. co|lam (0.213) and sai|dau (0.245) have NO usable dip,
so no cut is placed there.
Known residual: clone 'chi' is naturally 0.10s vs native 0.22s — no take
has a longer 'chi' (t0.6/t0.8/t1.0 all 0.10s). In v3 'chi' sits INSIDE the
native window (2.68-2.78 within 2.62-2.84), onset +0.06 late, and 'co'
follows on time. The 0.08s silence between B1 end (3.21) and B2 start
(3.29) reads as a micro-pause between 'lam' and 'gi'.
No Colab generation in v3: new takes were NOT generated (see work-log) —
v3 is built from the existing takes only, by cutting/re-placing, no stretch.
Same hard rules as v2: mute native entirely, numpy stereo mix (identical
channels, no adelay), WAV tag 3 IEEE float, read-back diff 0.00000,
corr(final, mix) ~ 1.0 per channel, silence zones exactly 0.
"""
import json, struct, subprocess, sys
from pathlib import Path
import numpy as np
import wave

SR = 48000
EP = Path.home() / "workspace/gen-videos-for-affiliate-git/05_episodes/ep023-phi-giu-bi-mat"
TAKES = Path.home() / "workspace/colab-t4-test/ep023-dub"
QC = EP / "edit/dub-qc-ep023"
MIXDIR = QC / "mixes"

NATIVE_ONSETS = [1.42, 2.62, 2.84, 3.06, 3.26, 3.50, 3.88, 4.10, 4.26, 4.42]
WORDS = ["Khong,", "chi", "co", "lam", "gi", "sai", "dau", "ma", "phai", "giau."]

def load_mono_int16(path):
    w = wave.open(str(path))
    n, sr, ch = w.getnframes(), w.getframerate(), w.getnchannels()
    assert sr == SR, (path, sr)
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a

def env10(a):
    b = SR // 100
    nb = len(a) // b
    return np.array([np.abs(a[i * b:(i + 1) * b]).max() for i in range(nb)])

def find_cut_min(env, t0, t1):
    i0, i1 = int(t0 * 100), int(t1 * 100)
    j = i0 + int(np.argmin(env[i0:i1]))
    return j * 0.01, float(env[j])

def speech_span(a, thr=0.02):
    e = env10(a)
    idx = np.where(e > thr)[0]
    return idx[0] * 0.01, (idx[-1] + 1) * 0.01

def fade(seg, ms=5):
    f = int(ms / 1000 * SR)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f, dtype=np.float32))
    out = seg.copy()
    out[:f] *= ramp
    out[-f:] *= ramp[::-1]
    return out

def write_wav_float32(path, stereo_f32):
    assert stereo_f32.dtype == np.float32 and stereo_f32.ndim == 2
    data = stereo_f32.astype('<f4').tobytes()
    hdr = struct.pack('<4sI4s4sIHHIIHH4sI',
        b'RIFF', 36 + len(data), b'WAVE', b'fmt ', 16, 3, 2, SR,
        SR * 2 * 4, 2 * 4, 32, b'data', len(data))
    Path(path).write_bytes(hdr + data)

def wav_read_f32(p):
    raw = Path(p).read_bytes()
    assert raw[:4] == b'RIFF' and raw[8:12] == b'WAVE', f'not a WAV: {p}'
    pos, fmt, data = 12, None, None
    while pos + 8 <= len(raw):
        cid, size = struct.unpack('<4sI', raw[pos:pos + 8])
        body = raw[pos + 8:pos + 8 + size]
        if cid == b'fmt ':
            tag, ch, sr, _br, _ba, bits = struct.unpack('<HHIIHH', body[:16])
            fmt = (tag, ch, sr, bits)
        elif cid == b'data':
            data = body
        pos += 8 + size + (size % 2)
    assert fmt is not None and data is not None, f'bad WAV: {p}'
    tag, ch, sr, bits = fmt
    if tag == 3 and bits == 32:
        d = np.frombuffer(data, dtype=np.float32).astype(np.float32)
    elif tag == 1 and bits == 16:
        d = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
    else:
        raise ValueError(f'unsupported WAV {p}: tag {tag} bits {bits}')
    if ch > 1:
        d = d.reshape(-1, ch)
    return d

def read_f32_ffmpeg(path, sr=SR, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-vn',
                        '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'],
                       capture_output=True, check=True)
    d = np.frombuffer(r.stdout, dtype=np.float32)
    return d.reshape(-1, ch) if ch > 1 else d

def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        print('FAILED:', ' '.join(cmd)); print(r.stdout); print(r.stderr)
        sys.exit(1)
    return r

# --- load takes ---
t10 = load_mono_int16(TAKES / 'thaomy-sh030-t1.0.wav')
t06 = load_mono_int16(TAKES / 'thaomy-sh030-t0.6.wav')
e10, e06 = env10(t10), env10(t06)
on10, off10 = speech_span(t10)
on06, off06 = speech_span(t06)
print(f't1.0 speech {on10:.2f}-{off10:.2f}s; t0.6 speech {on06:.2f}-{off06:.2f}s')

# --- cut points at energy minima ---
cut1, ev1 = find_cut_min(e10, 0.60, 0.82)   # between 'Khong,' and 'chi' (silence)
cut_mid, ev_mid = find_cut_min(e10, 1.30, 1.48)  # between 'lam' and 'gi' (/g/ closure)
cut2, ev2 = find_cut_min(e10, 2.05, 2.24)   # between 'dau' and 'ma' (t1.0)
cut3, ev3 = find_cut_min(e06, 1.75, 1.94)   # before 'ma' (t0.6)
print(f'cuts: cut1={cut1:.2f}s (env {ev1:.4f}) cut_mid={cut_mid:.2f}s (env {ev_mid:.4f}) '
      f'cut2={cut2:.2f}s (env {ev2:.4f}) cut3={cut3:.2f}s (env {ev3:.4f})')
assert ev1 < 0.01, ('cut1', ev1)
assert ev_mid < 0.15, ('cut_mid', ev_mid)
assert ev2 < 0.10, ('cut2', ev2)
assert ev3 < 0.10, ('cut3', ev3)

# --- segments (file-local), NO stretch anywhere ---
# seg A: t1.0 [0.10, cut1] — 'Khong,' energy onset 0.12
# seg B1: t1.0 [cut1, cut_mid] — 'chi' onset 0.86
# seg B2: t1.0 [cut_mid, cut2] — 'gi' onset 1.38
# seg C: t0.6 [cut3, off06+0.03] — 'ma' Whisper onset 1.98
segA = fade(t10[int(0.10 * SR):int(cut1 * SR)])
segB1 = fade(t10[int(cut1 * SR):int(cut_mid * SR)])
segB2 = fade(t10[int(cut_mid * SR):int(cut2 * SR)])
segC = fade(t06[int(cut3 * SR):int((off06 + 0.03) * SR)])
print(f'segA {len(segA)/SR:.2f}s, segB1 {len(segB1)/SR:.2f}s, '
      f'segB2 {len(segB2)/SR:.2f}s, segC {len(segC)/SR:.2f}s')

# --- placement (clip-local targets = native onsets) ---
src = EP / 'generated/sh030-take001.mp4'
native_st = read_f32_ffmpeg(src)
n = len(native_st)
mix = np.zeros((n, 2), dtype=np.float32)
place = []
# seg A: 'Khong,' onset (file 0.12, seg offset 0.02) -> 1.50
startA = int(round((1.50 - 0.02) * SR))
mix[startA:startA + len(segA), 0] += segA
mix[startA:startA + len(segA), 1] += segA
place.append(('A t1.0 Khong,', startA / SR, (startA + len(segA)) / SR))
# seg B1: 'chi' onset (file 0.86, seg offset 0.05) -> 2.68
startB1 = int(round(2.68 * SR)) - int(round((0.86 - cut1) * SR))
mix[startB1:startB1 + len(segB1), 0] += segB1
mix[startB1:startB1 + len(segB1), 1] += segB1
place.append(('B1 t1.0 chi co lam (no stretch)', startB1 / SR, (startB1 + len(segB1)) / SR))
# seg B2: 'gi' onset (file 1.38, seg offset 1.38-cut_mid) -> 3.28
startB2 = int(round(3.28 * SR)) - int(round((1.38 - cut_mid) * SR))
mix[startB2:startB2 + len(segB2), 0] += segB2
mix[startB2:startB2 + len(segB2), 1] += segB2
place.append(('B2 t1.0 gi sai dau (no stretch)', startB2 / SR, (startB2 + len(segB2)) / SR))
# seg C: 'ma' onset (Whisper file 1.98, seg offset 1.98-cut3) -> 4.10
startC = int(round(4.10 * SR)) - int(round((1.98 - cut3) * SR))
mix[startC:startC + len(segC), 0] += segC
mix[startC:startC + len(segC), 1] += segC
place.append(('C t0.6 ma phai giau.', startC / SR, (startC + len(segC)) / SR))
for nm, a, b in place:
    print(f'{nm}: placed {a:.2f}-{b:.2f}s')
assert np.abs(mix).max() <= 1.0, float(np.abs(mix).max())
print(f'B1 end {((startB1 + len(segB1)) / SR):.2f}s, B2 start {(startB2 / SR):.2f}s '
      f'(gap {startB2 / SR - (startB1 + len(segB1)) / SR:.2f}s); '
      f'B2 end {((startB2 + len(segB2)) / SR):.2f}s, C start {(startC / SR):.2f}s '
      f'(overlap {(startB2 + len(segB2)) / SR - startC / SR:.2f}s)')

mix_path = MIXDIR / 'sh030-mix-v3.wav'
write_wav_float32(mix_path, mix)
raw = mix_path.read_bytes()
tag = struct.unpack('<H', raw[20:22])[0]
assert tag == 3, tag
back = wav_read_f32(mix_path)
diff = float(np.abs(back - mix).max())
assert diff == 0.0, diff
print(f'mix {mix_path.name} tag={tag} readback_diff={diff} peak={np.abs(mix).max():.3f}')

# --- mux (backup v2 dubbed file first) ---
out = EP / 'generated/sh030-take001-dubbed.mp4'
backup = QC / 'sh030-dubbed-v2-backup.mp4'
if not backup.exists():
    import shutil
    shutil.copy2(out, backup)
    print(f'backed up v2 dubbed -> {backup.name}')
run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-i', str(mix_path),
     '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
     '-b:a', '192k', '-shortest', str(out)])
probe = run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
             '-show_entries', 'stream=codec_type,codec_name,width,height',
             '-of', 'json', str(out)], check=True)
info = json.loads(probe.stdout)
print(f'dubbed -> {out.name} dur={info["format"]["duration"]}s')

# --- QC (same as build_ep023_dub.py / v2) ---
fin = read_f32_ffmpeg(out)
m = mix[:len(fin)]
mono_fin = np.max(np.abs(fin), axis=1)
mono_mix = np.max(np.abs(m), axis=1)
nz = np.where(mono_mix > 0.01)[0]
t0, t1 = nz[0], nz[-1]
c_mix = float(np.corrcoef(mono_fin[t0:t1], mono_mix[t0:t1])[0, 1])
sil = np.concatenate([mono_mix[:max(0, t0 - SR // 2)], mono_mix[t1 + SR // 2:]])
sil_max = float(sil.max()) if len(sil) else 0.0
sil_zones = [(t1 / SR + 0.5, len(fin) / SR - 0.05)]
fin_sil_max = 0.0
for a, b in sil_zones:
    seg = mono_fin[int(a * SR):int(b * SR)]
    fin_sil_max = max(fin_sil_max, float(seg.max()) if len(seg) else 0.0)
print(f'QC corr(final,mix)={c_mix:.4f} mix_silence_max={sil_max:.5f} '
      f'final_silence_max={fin_sil_max:.6f} (speech {t0/SR:.2f}-{t1/SR:.2f}s)')
assert c_mix > 0.99, c_mix
assert sil_max == 0.0, sil_max
assert fin_sil_max < 0.001, fin_sil_max
per_ch = {}
for ch in (0, 1):
    c_ch = float(np.corrcoef(fin[t0:t1, ch], m[t0:t1, ch])[0, 1])
    sil_ch = 0.0
    for a, b in sil_zones:
        seg = np.abs(fin[int(a * SR):int(b * SR), ch])
        sil_ch = max(sil_ch, float(seg.max()) if len(seg) else 0.0)
    head = np.abs(fin[:max(0, t0 - SR // 2), ch])
    sil_ch = max(sil_ch, float(head.max()) if len(head) else 0.0)
    per_ch[ch] = {'corr_final_mix': round(c_ch, 4), 'silence_max': sil_ch}
    assert c_ch > 0.99, (ch, c_ch)
    assert sil_ch < 0.001, (ch, sil_ch)
ch_diff = float(np.abs(fin[:, 0] - fin[:, 1]).max())
print(f'per-channel QC L={per_ch[0]} R={per_ch[1]} ch_diff_max={ch_diff:.6f}')
assert ch_diff < 0.001, ch_diff

# --- join-discontinuity check: max |sample diff| across each join vs file median ---
mono_m = np.max(np.abs(m), axis=1)
joins = [('A|B1', startB1), ('B1|B2', startB2), ('B2|C', startC)]
med_step = float(np.median(np.abs(np.diff(mono_m[nz[0]:nz[-1]]))))
for nm, s in joins:
    j = int(s)
    step = float(np.abs(mono_m[j] - mono_m[j - 1])) if 0 < j < len(mono_m) else 0.0
    print(f'join {nm} at {s / SR:.2f}s step={step:.4f} (median step {med_step:.4f})')

# --- predicted per-word onsets in the new mix (clip-local) ---
pred = {
    'Khong,': 1.50,
    'chi': 2.68,
    'co': 2.68 + (0.96 - 0.86),
    'lam': 2.68 + (1.16 - 0.86),
    'gi': 3.28,
    'sai': 3.28 + (1.62 - 1.38),
    'dau': 3.28 + (1.94 - 1.38),
    'ma': 4.10,
    'phai': 4.10 + (2.16 - 1.98),
    'giau.': 4.10 + (2.36 - 1.98),
}
print('predicted word onsets vs native (err):')
for w, nv in zip(WORDS, NATIVE_ONSETS):
    print(f'  {w:8s} pred {pred[w]:.2f} native {nv:.2f} err {pred[w]-nv:+.2f}')
log = {'segments': [{'name': nm, 'placed_start_s': round(a, 3),
                     'placed_end_s': round(b, 3)} for nm, a, b in place],
       'cuts': {'cut1': round(cut1, 2), 'cut_mid': round(cut_mid, 2),
                'cut2': round(cut2, 2), 'cut3': round(cut3, 2)},
       'cut_env': {'cut1': round(ev1, 4), 'cut_mid': round(ev_mid, 4),
                   'cut2': round(ev2, 4), 'cut3': round(ev3, 4)},
       'atempo': 'none (all segments natural speed)',
       'predicted_onsets': {w: round(pred[w], 2) for w in WORDS},
       'mix': str(mix_path), 'dubbed': str(out),
       'duration_s': info['format']['duration'],
       'qc_corr_mix': round(c_mix, 4),
       'qc_mix_silence_max': sil_max,
       'qc_final_silence_max': fin_sil_max,
       'qc_per_channel': {str(k): v for k, v in per_ch.items()},
       'qc_channel_diff_max': ch_diff}
(QC / 'build-log-sh030-v3.json').write_text(json.dumps(log, indent=2, ensure_ascii=False))
print('BUILD DONE')
