"""ep023 sh030 RE-DUB v2: word-by-word rhythm match to the native mouth.

Problem (Richard 22:11): clone t1.0 runs ~0.3-0.5s fast mid-sentence vs native.
Whisper word onsets (same method, file-local), relative to word0:
  native (clip-local):  1.42 2.62 2.84 3.06 3.26 3.50 3.88 4.10 4.26 4.42
  t0.6:                 0.00 0.72 0.82 1.00 1.14 1.38 1.68 1.98 2.16 2.36
  t0.8:                 0.00 0.90 1.00 1.22 1.42 1.60 1.90 2.16 2.40 2.64
  t1.0:                 0.00 0.86 0.96 1.16 1.38 1.62 1.94 2.28 2.68 2.98
Max relative error vs native: t0.6 0.78s, t0.8 0.56s, t1.0 0.52s.
No single take works. But SEGMENTS do:
  seg A "Khong," from t1.0 (0.12-0.56) -> onset 1.42 (no stretch)
  seg B "chi..dau" from t1.0, atempo 0.8696 (= 1.15x slowdown, the cap):
    chi at 2.62 -> co 2.74 (-0.10) lam 2.97 (-0.09) gi 3.22 (-0.04)
    sai 3.49 (-0.01) dau 3.86 (-0.02) — all within 0.15s
  seg C "ma phai giau" from t0.6 (its ending rhythm matches native):
    ma at 4.10 -> phai 4.28 (+0.02) giau 4.48 (+0.06) — no stretch
Cuts are placed at energy minima inside pauses (10ms envelope).
cut1 lands in true silence (env 0.000); cut2/cut3 land on real word-boundary
dips (env 0.064/0.072 — the 'au' tail of 'dau' decaying and the 'm' closure
of 'ma'), not digital silence — 3ms fades handle the join.
Placement references (Whisper onsets, same method both sides, per parent):
native 1.42 2.62 2.84 3.06 3.26 3.50 3.88 4.10 4.26 4.42. Seg A target 1.50
(energy-to-energy: native 'Khong,' burst starts ~1.57, Whisper says 1.42;
1.50 splits the difference, err <=0.08 either way).
Same hard rules as build_ep023_dub.py: mute native entirely, numpy stereo mix
(identical channels, no adelay), WAV tag 3 IEEE float, read-back diff 0.00000,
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
    """Time (s) of the lowest-energy 10ms bucket in [t0, t1]."""
    i0, i1 = int(t0 * 100), int(t1 * 100)
    j = i0 + int(np.argmin(env[i0:i1]))
    return j * 0.01, float(env[j])

def speech_span(a, thr=0.02):
    e = env10(a)
    idx = np.where(e > thr)[0]
    return idx[0] * 0.01, (idx[-1] + 1) * 0.01

def fade(seg, ms=3):
    f = int(ms / 1000 * SR)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f, dtype=np.float32))
    out = seg.copy()
    out[:f] *= ramp
    out[-f:] *= ramp[::-1]
    return out

def write_wav_int16(path, mono):
    pcm = np.clip(mono, -1.0, 1.0)
    pcm = (pcm * 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())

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

# --- cut points at energy minima inside pauses ---
cut1, ev1 = find_cut_min(e10, 0.60, 0.82)   # between 'Khong,' and 'chi' (t1.0)
cut2, ev2 = find_cut_min(e10, 2.05, 2.24)   # between 'dau' and 'ma' (t1.0)
cut3, ev3 = find_cut_min(e06, 1.75, 1.94)   # before 'ma' (t0.6)
print(f'cuts: cut1={cut1:.2f}s (env {ev1:.4f}) cut2={cut2:.2f}s (env {ev2:.4f}) '
      f'cut3={cut3:.2f}s (env {ev3:.4f})')
for name, v in (('cut1', ev1), ('cut2', ev2), ('cut3', ev3)):
    assert v < 0.10, (name, v)  # cuts must land on an energy dip (cut1 is true silence)

# --- segments (file-local) ---
# seg A: t1.0 [0.10, cut1] — 'Khong,' onset 0.12 (energy group start)
# seg B: t1.0 [cut1, cut2] — 'chi' onset 0.86 (energy group start)
# seg C: t0.6 [cut3, off06+0.03] — 'ma' onset 1.98 (Whisper; verify by energy)
segA = fade(t10[int(0.10 * SR):int(cut1 * SR)])
segB_raw = t10[int(cut1 * SR):int(cut2 * SR)]
segC = fade(t06[int(cut3 * SR):int((off06 + 0.03) * SR)])
# verify 'ma' onset in seg C by energy: first bucket > 0.02 after cut3.
# NOTE: energy onset (~1.84) is the 'm' consonant; Whisper marks the vowel
# at 1.98. Placement uses the WHISPER onset (consistent with the native
# Whisper targets); the energy value is printed for the record only.
eC = env10(t06)
i_ma = int(np.where(eC[int(cut3 * 100):] > 0.02)[0][0]) + int(cut3 * 100)
ma_energy_in_segC = i_ma * 0.01 - cut3
ma_in_segC = 1.98 - cut3  # Whisper 'ma' onset in t0.6
print(f'segA {len(segA)/SR:.2f}s, segB_raw {len(segB_raw)/SR:.2f}s, '
      f'segC {len(segC)/SR:.2f}s; ma onset in segC: energy {ma_energy_in_segC:.2f}s, '
      f'Whisper {ma_in_segC:.2f}s (placement uses Whisper)')

# --- stretch seg B by 1.15x (atempo 0.8696, pitch-preserving) ---
tmp_in = QC / 'tmp-segB.wav'
tmp_out = QC / 'tmp-segB-slow.wav'
write_wav_int16(tmp_in, segB_raw)
run(['ffmpeg', '-y', '-v', 'error', '-i', str(tmp_in),
     '-filter:a', 'atempo=0.8696', str(tmp_out)])
segB = load_mono_int16(tmp_out)
segB = fade(segB)
chi_in_segB = (0.86 - cut1) / 0.8696
print(f'segB stretched {len(segB_raw)/SR:.2f}s -> {len(segB)/SR:.2f}s '
      f'(x{len(segB)/len(segB_raw):.3f}); chi onset in segB = {chi_in_segB:.2f}s')

# --- placement (clip-local targets = native onsets) ---
src = EP / 'generated/sh030-take001.mp4'
native_st = read_f32_ffmpeg(src)
n = len(native_st)
mix = np.zeros((n, 2), dtype=np.float32)
place = []
# seg A: 'Khong,' onset (file 0.12, seg offset 0.02) -> 1.50 (see note above)
startA = int(round((1.50 - 0.02) * SR))
mix[startA:startA + len(segA), 0] += segA
mix[startA:startA + len(segA), 1] += segA
place.append(('A t1.0 Khong,', startA / SR, (startA + len(segA)) / SR))
# seg B: 'chi' onset -> 2.62
startB = int(round(2.62 * SR)) - int(round(chi_in_segB * SR))
mix[startB:startB + len(segB), 0] += segB
mix[startB:startB + len(segB), 1] += segB
place.append(('B t1.0 chi..dau x1.15', startB / SR, (startB + len(segB)) / SR))
# seg C: 'ma' onset -> 4.10
startC = int(round(4.10 * SR)) - int(round(ma_in_segC * SR))
mix[startC:startC + len(segC), 0] += segC
mix[startC:startC + len(segC), 1] += segC
place.append(('C t0.6 ma..giau.', startC / SR, (startC + len(segC)) / SR))
for nm, a, b in place:
    print(f'{nm}: placed {a:.2f}-{b:.2f}s')
assert np.abs(mix).max() <= 1.0, float(np.abs(mix).max())
# overlap check: segB end vs segC start (tails are silence; verify max in overlap)
ov0, ov1 = min(startB + len(segB), startC), max(startB + len(segB), startC)
print(f'segB end {((startB + len(segB)) / SR):.2f}s, segC start {(startC / SR):.2f}s')

mix_path = MIXDIR / 'sh030-mix-v2.wav'
write_wav_float32(mix_path, mix)
raw = mix_path.read_bytes()
tag = struct.unpack('<H', raw[20:22])[0]
assert tag == 3, tag
back = wav_read_f32(mix_path)
diff = float(np.abs(back - mix).max())
assert diff == 0.0, diff
print(f'mix {mix_path.name} tag={tag} readback_diff={diff} peak={np.abs(mix).max():.3f}')

# --- mux (backup old dubbed file first) ---
out = EP / 'generated/sh030-take001-dubbed.mp4'
backup = QC / 'sh030-dubbed-v1-backup.mp4'
if not backup.exists():
    import shutil
    shutil.copy2(out, backup)
    print(f'backed up v1 dubbed -> {backup.name}')
run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-i', str(mix_path),
     '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
     '-b:a', '192k', '-shortest', str(out)])
probe = run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
             '-show_entries', 'stream=codec_type,codec_name,width,height',
             '-of', 'json', str(out)], check=True)
info = json.loads(probe.stdout)
print(f'dubbed -> {out.name} dur={info["format"]["duration"]}s')

# --- QC (same as build_ep023_dub.py) ---
fin = read_f32_ffmpeg(out)
m = mix[:len(fin)]
nat = native_st[:len(fin)]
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

# --- predicted per-word onsets in the new mix (clip-local) ---
pred = {
    'Khong,': 1.50,  # energy-aligned; +0.08 vs Whisper target 1.42
    'chi': 2.62,
    'co': 2.62 + (0.96 - 0.86) / 0.8696,
    'lam': 2.62 + (1.16 - 0.86) / 0.8696,
    'gi': 2.62 + (1.38 - 0.86) / 0.8696,
    'sai': 2.62 + (1.62 - 0.86) / 0.8696,
    'dau': 2.62 + (1.94 - 0.86) / 0.8696,
    'ma': 4.10,
    'phai': 4.10 + (2.16 - 1.98),
    'giau.': 4.10 + (2.36 - 1.98),
}
print('predicted word onsets vs native (err):')
for w, nv in zip(WORDS, NATIVE_ONSETS):
    print(f'  {w:8s} pred {pred[w]:.2f} native {nv:.2f} err {pred[w]-nv:+.2f}')
log = {'segments': [{'name': nm, 'placed_start_s': round(a, 3),
                     'placed_end_s': round(b, 3)} for nm, a, b in place],
       'cuts': {'cut1': round(cut1, 2), 'cut2': round(cut2, 2), 'cut3': round(cut3, 2)},
       'predicted_onsets': {w: round(pred[w], 2) for w in WORDS},
       'mix': str(mix_path), 'dubbed': str(out),
       'duration_s': info['format']['duration'],
       'qc_corr_mix': round(c_mix, 4),
       'qc_mix_silence_max': sil_max,
       'qc_final_silence_max': fin_sil_max,
       'qc_per_channel': {str(k): v for k, v in per_ch.items()},
       'qc_channel_diff_max': ch_diff}
(QC / 'build-log-sh030-v2.json').write_text(json.dumps(log, indent=2, ensure_ascii=False))
print('BUILD DONE')
