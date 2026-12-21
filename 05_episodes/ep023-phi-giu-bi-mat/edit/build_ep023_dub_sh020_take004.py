"""ep023 sh020 take004 DUB: word-by-word rhythm match, NO atempo.

Native take004 (10ms env, thr 0.02, measured 2026-12-07):
  'Giu' onset 3.13s (Whisper 2.96 is smear, as usual). Energy spans:
  Giu 3.13-3.33 | bi 3.38-3.47 | mat 3.48-3.54 | co 3.55-3.64 |
  pause 3.65-3.73 (0.02-0.07) | banh 3.74-3.80 | dip 3.81-3.83 |
  khong? 3.84-4.33 (peak 1.42 @3.85, second hump 4.10-4.14) | tail to 4.51.
  Native window 3.13-4.33 (1.20s). Mouth wide open t~2-6s.
Clone bao-sh020-t0.6 (10ms env):
  G1 'Giu bi mat' 0.06-0.51 (Giu 0.06-0.21, dip 0.22-0.25, bi mat 0.26-0.50)
  gap 0.51-0.81 (true silence 0.30s)
  G2 'co banh khong?' 0.81-1.35 (co 0.81-0.88, dip 0.89-0.92,
  banh 0.93-1.10, dip 1.11-1.17 min 0.04 @1.11, khong? 1.18-1.35)
Why NOT one block: the clone's 0.30s gap would land at 3.57-3.87 where the
native has NO gap (it is speaking 'co' 3.55-3.64 and 'banh' 3.74-3.80) —
the clone would be silent while the mouth moves, then 'co' would land on
the 'khong?' mouth. Split into 3 segments (sh030 v3 method):
  A 'Giu bi mat' <- t0.6 [0.05, 0.51], onset (0.06) -> 3.13
  B 'co banh'    <- t0.6 [0.80, 1.11], onset (0.81) -> 3.55
  C 'khong?'     <- t0.6 [1.16, 1.38], onset (1.18) -> 3.84
  Predicted onsets: Giu 3.13 (0.00) | bi ~3.33 (-0.05) | mat ~3.45 (-0.03)
  | co 3.55 (0.00) | banh 3.67 (-0.07) | khong? 3.84 (0.00). Max |err| ~0.07s.
  Speech ends 4.01 vs native 4.33 (0.32s early — LOOSE, accepted per skill,
  same as sh040: mouth stays open after the voice ends; do NOT stretch the
  short 'khong?' (clone 0.17s vs native 0.49s) to fill it.
NO atempo anywhere. NO new clone takes (Colab gen script blocked at v3) —
built from existing take t0.6 only. Hard rules: mute native entirely, numpy
stereo mix (identical channels, no adelay), WAV tag 3 IEEE float,
read-back diff 0.00000, corr(final, mix) ~1.0 per channel, silence exactly 0.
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
NATIVE_ONSETS = [3.13, 3.38, 3.48, 3.55, 3.74, 3.84]  # energy onsets (Whisper: 2.96 3.32 3.48 3.66 3.82 3.98)
WORDS = ["Giu", "bi", "mat", "co", "banh", "khong?"]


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


# --- load clone take, verify cut dips ---
t06 = load_mono_int16(TAKES / 'bao-sh020-t0.6.wav')
e = env10(t06)
cutA_end, evA = 0.51, float(e[int(0.51 * 100)])
cutB_end, evB = 1.11, float(e[int(1.11 * 100)])
cutC_start, evC = 1.16, float(e[int(1.16 * 100)])
print(f'cuts: A end 0.51s (env {evA:.4f}), B end 1.11s (env {evB:.4f}), '
      f'C start 1.16s (env {evC:.4f})')
assert evA < 0.02, ('cutA', evA)
assert evB < 0.10, ('cutB', evB)
assert evC < 0.10, ('cutC', evC)

# --- segments (file-local), NO atempo ---
segA = fade(t06[int(0.05 * SR):int(0.51 * SR)])   # 'Giu bi mat', onset file 0.06
segB = fade(t06[int(0.80 * SR):int(1.11 * SR)])   # 'co banh', onset file 0.81
segC = fade(t06[int(1.16 * SR):int(1.38 * SR)])   # 'khong?', onset file 1.18
print(f'segA {len(segA)/SR:.2f}s, segB {len(segB)/SR:.2f}s, segC {len(segC)/SR:.2f}s')

# --- placement (clip-local targets = native energy onsets) ---
src = EP / 'generated/sh020-take004.mp4'
native_st = read_f32_ffmpeg(src)
n = len(native_st)
mix = np.zeros((n, 2), dtype=np.float32)
place = []
# A: 'Giu' onset (file 0.06, seg offset 0.01) -> 3.13
startA = int(round(3.13 * SR)) - int(round(0.01 * SR))
mix[startA:startA + len(segA), 0] += segA
mix[startA:startA + len(segA), 1] += segA
place.append(('A t0.6 Giu bi mat (no stretch)', startA / SR, (startA + len(segA)) / SR))
# B: 'co' onset (file 0.81, seg offset 0.01) -> 3.55
startB = int(round(3.55 * SR)) - int(round(0.01 * SR))
mix[startB:startB + len(segB), 0] += segB
mix[startB:startB + len(segB), 1] += segB
place.append(('B t0.6 co banh (no stretch)', startB / SR, (startB + len(segB)) / SR))
# C: 'khong?' onset (file 1.18, seg offset 0.02) -> 3.84
startC = int(round(3.84 * SR)) - int(round(0.02 * SR))
mix[startC:startC + len(segC), 0] += segC
mix[startC:startC + len(segC), 1] += segC
place.append(('C t0.6 khong? (no stretch)', startC / SR, (startC + len(segC)) / SR))
for nm, a, b in place:
    print(f'{nm}: placed {a:.2f}-{b:.2f}s')
print(f'A end {((startA + len(segA)) / SR):.2f}s, B start {(startB / SR):.2f}s '
      f'(overlap {(startA + len(segA)) / SR - startB / SR:.2f}s); '
      f'B end {((startB + len(segB)) / SR):.2f}s, C start {(startC / SR):.2f}s '
      f'(overlap {(startB + len(segB)) / SR - startC / SR:.2f}s)')
assert np.abs(mix).max() <= 1.0, float(np.abs(mix).max())

mix_path = MIXDIR / 'sh020-take004-mix.wav'
write_wav_float32(mix_path, mix)
raw = mix_path.read_bytes()
tag = struct.unpack('<H', raw[20:22])[0]
assert tag == 3, tag
back = wav_read_f32(mix_path)
diff = float(np.abs(back - mix).max())
assert diff == 0.0, diff
print(f'mix {mix_path.name} tag={tag} readback_diff={diff} peak={np.abs(mix).max():.3f}')

# --- mux ---
out = EP / 'generated/sh020-take004-dubbed.mp4'
run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-i', str(mix_path),
     '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
     '-b:a', '192k', '-shortest', str(out)])
probe = run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
             '-show_entries', 'stream=codec_type,codec_name,width,height',
             '-of', 'json', str(out)], check=True)
info = json.loads(probe.stdout)
print(f'dubbed -> {out.name} dur={info["format"]["duration"]}s')

# --- QC (same as build_ep023_dub.py / v3) ---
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

# --- join-discontinuity check ---
mono_m = np.max(np.abs(m), axis=1)
joins = [('A|B', startB), ('B|C', startC)]
med_step = float(np.median(np.abs(np.diff(mono_m[nz[0]:nz[-1]]))))
for nm, s in joins:
    j = int(s)
    step = float(np.abs(mono_m[j] - mono_m[j - 1])) if 0 < j < len(mono_m) else 0.0
    print(f'join {nm} at {s / SR:.2f}s step={step:.4f} (median step {med_step:.4f})')

# --- predicted per-word onsets in the new mix (clip-local) ---
pred = {
    'Giu': 3.13,
    'bi': 3.13 + (0.26 - 0.06),
    'mat': 3.13 + (0.38 - 0.06),
    'co': 3.55,
    'banh': 3.55 + (0.93 - 0.81),
    'khong?': 3.84,
}
print('predicted word onsets vs native energy onsets (err):')
for w, nv in zip(WORDS, NATIVE_ONSETS):
    print(f'  {w:8s} pred {pred[w]:.2f} native {nv:.2f} err {pred[w]-nv:+.2f}')
log = {'segments': [{'name': nm, 'placed_start_s': round(a, 3),
                     'placed_end_s': round(b, 3)} for nm, a, b in place],
       'cuts': {'A_end': 0.51, 'B_end': 1.11, 'C_start': 1.16},
       'cut_env': {'A_end': round(evA, 4), 'B_end': round(evB, 4),
                   'C_start': round(evC, 4)},
       'atempo': 'none (all segments natural speed)',
       'native_onsets_energy': NATIVE_ONSETS,
       'predicted_onsets': {w: round(pred[w], 2) for w in WORDS},
       'mix': str(mix_path), 'dubbed': str(out),
       'duration_s': info['format']['duration'],
       'qc_corr_mix': round(c_mix, 4),
       'qc_mix_silence_max': sil_max,
       'qc_final_silence_max': fin_sil_max,
       'qc_per_channel': {str(k): v for k, v in per_ch.items()},
       'qc_channel_diff_max': ch_diff}
(QC / 'build-log-sh020-take004.json').write_text(json.dumps(log, indent=2, ensure_ascii=False))
print('BUILD DONE')
