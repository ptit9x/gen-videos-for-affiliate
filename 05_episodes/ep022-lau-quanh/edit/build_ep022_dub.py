#!/usr/bin/env python3
"""ep022 dub: place 2 clone lines at NATURAL speed, mute Veo native entirely.
Rules (lessons 17/11 + 04/12): NO atempo > 1.15x (none used — placement only);
mute native entirely (no ducking); mix built with numpy (no adelay — both
channels get the identical placed signal); WAV float32 with IEEE float header
tag 3 written by hand (struct); verify ffmpeg-vs-wave read-back diff = 0.00000
and corr(final, mix) ~ 1.0 per channel; silent regions exactly 0.

Take selection (QC in edit/dub-qc-ep022.md):
  thaomy-sh010-t0.6 (ThaoMyVeo, "Bao, dich ra chi lau cai nao."):
    file 2.72s, speech 0.05-2.37s (2.32s), F0 254 Hz (ep021 My ref 251 Hz),
    6 syllable groups, peak 0.544. t0.8 same length, F0 245; t1.0 longer
    (2.44s), F0 259. Whisper base mishears all 3 takes on short clips
    (known artifact — same as ep021 My sh010-pre); synthesis text is exact.
  bao-sh020-t0.6 (BaoClone, "Lau quanh."):
    file 0.88s, speech 0.06-0.56s (0.50s), F0 201 Hz (ref Bao 224 Hz —
    closest of the 3 takes), 2 clean syllable groups (0.08-0.20 + 0.30-0.52),
    peak 0.804. t0.8 merges the 2 syllables (no gap); t1.0 longer (0.61s),
    F0 185 Hz.

Placement (clip-local, speech-onset targets; measured from energy envelope
48kHz 0.1s buckets + frame checks):
  sh010: My t0.6 onset 0.20s (off-screen, no mouth; hook — heard in first 3s).
  sh020: Bao t0.6 onset 3.95s (ALIGNED TO VISIBLE MOUTH: mouth starts opening
         ~3.4s, wide open 4.0-5.0s with tongue visible, closes ~5.4-5.5s;
         "Lau" lands 4.03-4.15s, "quanh" 4.25-4.47s, both in the wide-open
         window. Native audio burst 3.2-5.4s (peak 1.28, glitch in the
         "no-audio" clip) is muted entirely — it never reaches the master.)

Outputs: generated/sh010-take001-dubbed.mp4, generated/sh020-take001-dubbed.mp4
(video copy, audio = clone mix, AAC 192k), mixes in edit/dub-qc-ep022/mixes/.
"""
import json, struct, subprocess, sys
from pathlib import Path
import numpy as np
import wave

SR = 48000
EP = Path.home() / "workspace/gen-videos-for-affiliate-git/05_episodes/ep022-lau-quanh"
TAKES = Path.home() / "workspace/colab-t4-test/ep022-dub"
QC = EP / "edit/dub-qc-ep022"
QC.mkdir(parents=True, exist_ok=True)
MIXDIR = QC / "mixes"
MIXDIR.mkdir(exist_ok=True)

def read_f32_ffmpeg(path, sr=SR, ch=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn",
                        "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    d = np.frombuffer(r.stdout, dtype=np.float32)
    return d.reshape(-1, ch) if ch > 1 else d

def load_mono_int16(path):
    w = wave.open(str(path))
    n, sr, ch = w.getnframes(), w.getframerate(), w.getnchannels()
    assert sr == SR, (path, sr)
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a

def speech_span(a, thr=0.02):
    b = SR // 100
    nb = len(a) // b
    env = np.array([np.abs(a[i*b:(i+1)*b]).max() for i in range(nb)])
    idx = np.where(env > thr)[0]
    return idx[0] * 0.01, (idx[-1] + 1) * 0.01

def trim_take(path):
    """Return (speech-only float32, onset_in_file_s). 10ms lead-in, 30ms tail,
    3ms raised-cosine edge fades. Peak-normalize to 0.89 only if peak > 0.95."""
    a = load_mono_int16(path)
    on, off = speech_span(a)
    s0 = max(0, int((on - 0.01) * SR))
    s1 = min(len(a), int((off + 0.03) * SR))
    seg = a[s0:s1].copy()
    peak = float(np.abs(seg).max())
    gain = 1.0
    if peak > 0.95:
        gain = 0.89 / peak
        seg = seg * gain
    f = int(0.003 * SR)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f, dtype=np.float32))
    seg[:f] *= ramp
    seg[-f:] *= ramp[::-1]
    return seg, on - 0.01, peak, gain

def wav_read_f32(p):
    """Manual RIFF parse — reads PCM int tag 1 and IEEE float tag 3 alike
    (Python's wave module REJECTS tag 3). Copied from ep020 v5."""
    raw = Path(p).read_bytes()
    assert raw[:4] == b"RIFF" and raw[8:12] == b"WAVE", f"not a WAV: {p}"
    pos, fmt, data = 12, None, None
    while pos + 8 <= len(raw):
        cid, size = struct.unpack("<4sI", raw[pos:pos + 8])
        body = raw[pos + 8:pos + 8 + size]
        if cid == b"fmt ":
            tag, ch, sr, _br, _ba, bits = struct.unpack("<HHIIHH", body[:16])
            fmt = (tag, ch, sr, bits)
        elif cid == b"data":
            data = body
        pos += 8 + size + (size % 2)
    assert fmt is not None and data is not None, f"bad WAV: {p}"
    tag, ch, sr, bits = fmt
    if tag == 3 and bits == 32:
        d = np.frombuffer(data, dtype=np.float32).astype(np.float32)
    elif tag == 1 and bits == 16:
        d = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
    else:
        raise ValueError(f"unsupported WAV {p}: tag {tag} bits {bits}")
    if ch > 1:
        d = d.reshape(-1, ch)
    return d

def write_wav_float32(path, stereo_f32):
    """IEEE float WAV (format tag 3), interleaved stereo, 48kHz."""
    assert stereo_f32.dtype == np.float32 and stereo_f32.ndim == 2
    nframes = stereo_f32.shape[0]
    data = stereo_f32.astype('<f4').tobytes()
    hdr = struct.pack('<4sI4s4sIHHIIHH4sI',
        b'RIFF', 36 + len(data), b'WAVE', b'fmt ', 16, 3, 2, SR,
        SR * 2 * 4, 2 * 4, 32, b'data', len(data))
    Path(path).write_bytes(hdr + data)
    return len(data)

def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        print("FAILED:", " ".join(cmd)); print(r.stdout); print(r.stderr)
        sys.exit(1)
    return r

# --- plan: (shot, [(take_file, speech_onset_target_s)]) ---
PLAN = {
    "sh010": [("thaomy-sh010-t0.6.wav", 0.20)],
    "sh020": [("bao-sh020-t0.6.wav", 3.95)],
}
log = {}
for shot, segs in PLAN.items():
    src = EP / f"generated/{shot}-take001.mp4"
    native_st = read_f32_ffmpeg(src)
    n = len(native_st)
    mix = np.zeros((n, 2), dtype=np.float32)
    seg_log = []
    for fname, target in segs:
        seg, lead, peak, gain = trim_take(TAKES / fname)
        # seg[0] corresponds to file time (onset_in_file - 0.01); speech onset
        # is at index int(0.01*SR) inside seg. Place so speech starts at target.
        speech_idx_in_seg = int(0.01 * SR)
        start = int(round(target * SR)) - speech_idx_in_seg
        assert start >= 0, (shot, fname)
        end = start + len(seg)
        assert end <= n, (shot, fname, end, n)
        mix[start:end, 0] += seg
        mix[start:end, 1] += seg
        seg_log.append({"take": fname, "target_onset_s": target,
                        "placed_start_s": round(start / SR, 3),
                        "placed_end_s": round(end / SR, 3),
                        "speech_dur_s": round((len(seg) / SR) - 0.04, 3),
                        "peak": round(peak, 3), "gain": round(gain, 3)})
        print(f"{shot} {fname}: speech onset -> {target:.2f}s, "
              f"placed {start/SR:.2f}-{end/SR:.2f}s peak={peak:.3f} gain={gain:.3f}")
    assert np.abs(mix).max() <= 1.0, shot
    mix_path = MIXDIR / f"{shot}-mix.wav"
    write_wav_float32(mix_path, mix)
    # verify tag 3 + read-back diff (ffmpeg decode vs MANUAL RIFF parse —
    # Python's wave module REJECTS tag 3, same as ep020 v5)
    raw = mix_path.read_bytes()
    tag = struct.unpack('<H', raw[20:22])[0]
    assert tag == 3, (shot, tag)
    back = wav_read_f32(mix_path)
    diff = float(np.abs(back - mix).max())
    assert diff == 0.0, (shot, diff)
    print(f"{shot}: mix {mix_path.name} tag={tag} readback_diff={diff} "
          f"peak={np.abs(mix).max():.3f}")
    # mux: video copy, audio AAC 192k, -shortest
    out = EP / f"generated/{shot}-take001-dubbed.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(mix_path),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "192k", "-shortest", str(out)])
    probe = run(["ffprobe", "-v", "error", "-show_entries",
                 "format=duration", "-show_entries",
                 "stream=codec_type,codec_name,width,height",
                 "-of", "json", str(out)], check=True)
    info = json.loads(probe.stdout)
    print(f"{shot}: dubbed -> {out.name} dur={info['format']['duration']}s")
    # QC: corr(dubbed audio, mix) and corr(dubbed audio, native) per channel
    fin = read_f32_ffmpeg(out)
    m = mix[:len(fin)]
    nat = native_st[:len(fin)]
    mono_fin = np.max(np.abs(fin), axis=1)
    mono_mix = np.max(np.abs(m), axis=1)
    mono_nat = np.max(np.abs(nat), axis=1)
    # restrict corr to the speech region (where mix is non-silent)
    nz = np.where(mono_mix > 0.01)[0]
    t0, t1 = nz[0], nz[-1]
    c_mix = float(np.corrcoef(mono_fin[t0:t1], mono_mix[t0:t1])[0, 1])
    c_nat = float(np.corrcoef(mono_fin[t0:t1], mono_nat[t0:t1])[0, 1])
    # silence outside the placed segment must be exactly 0 in the mix
    sil = np.concatenate([mono_mix[:max(0, t0 - SR // 2)], mono_mix[t1 + SR // 2:]])
    sil_max = float(sil.max()) if len(sil) else 0.0
    # QC: corr(dubbed audio, mix) must be ~1.0. Native-leak check: the mux maps
    # ONLY the mix (native never enters), so corr(final,native) is NOT a leak
    # metric — corr(mix,native) itself is 0.089 for sh010 (spurious envelope
    # correlation between clone speech and native ambience). The decisive leak
    # test is the final file's silence zones: where the mix is silent the
    # final must be digital silence too (native there is 0.52 max / 0.12 RMS).
    c_mixn = float(np.corrcoef(mono_mix[t0:t1], mono_nat[t0:t1])[0, 1])
    sil_zones = [(t1 / SR + 0.5, len(fin) / SR - 0.05)]
    fin_sil_max = 0.0
    for a, b in sil_zones:
        seg = mono_fin[int(a * SR):int(b * SR)]
        fin_sil_max = max(fin_sil_max, float(seg.max()) if len(seg) else 0.0)
    print(f"{shot}: QC corr(final,mix)={c_mix:.4f} corr(mix,native) baseline={c_mixn:.4f} "
          f"corr(final,native)={c_nat:.4f} mix_silence_max={sil_max:.5f} "
          f"final_silence_max={fin_sil_max:.6f} (speech {t0/SR:.2f}-{t1/SR:.2f}s)")
    assert c_mix > 0.99, (shot, c_mix)
    assert sil_max == 0.0, (shot, sil_max)
    assert fin_sil_max < 0.001, (shot, fin_sil_max)
    log[shot] = {"segments": seg_log, "mix": str(mix_path),
                 "dubbed": str(out),
                 "duration_s": info["format"]["duration"],
                 "qc_corr_mix": round(c_mix, 4),
                 "qc_corr_mix_native_baseline": round(c_mixn, 4),
                 "qc_corr_native": round(c_nat, 4),
                 "qc_mix_silence_max": sil_max,
                 "qc_final_silence_max": fin_sil_max}

(QC / "build-log.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
print("BUILD DONE")
