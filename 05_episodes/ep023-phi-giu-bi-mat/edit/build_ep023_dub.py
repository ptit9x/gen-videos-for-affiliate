"""ep023 dub: place 4 clone lines at NATURAL speed, mute Veo native entirely.
Rules (lessons 17/11 + 04/12): NO atempo > 1.15x (none used — placement only);
mute native entirely (no ducking); mix built with numpy (no adelay — both
channels get the identical placed signal); WAV float32 with IEEE float header
tag 3 written by hand (struct); verify ffmpeg-vs-wave read-back diff = 0.00000
and corr(final, mix) ~ 1.0 per channel; silent regions exactly 0.

Take selection (QC in edit/dub-qc-ep023.md, Colab session ep023-dub, VieNeu
v3 Turbo, 12 takes, refs BaoClone sha 5bc6df8d + ThaoMyVeo sha 3c3b8566):
  bao-sh020-t0.6 (BaoClone, "Giu bi mat co banh khong?"):
    file 1.68s, speech 0.06-1.35s (1.29s), F0 198 Hz, 2 groups
    (0.06-0.52 + 0.80-1.36), peak 0.537. t0.8 1.20s F0 210; t1.0 1.12s
    1 group (words run together). t0.6 speech 1.29s == window 1.28s.
  thaomy-sh030-t1.0 (ThaoMyVeo, "Khong, chi co lam gi sai dau ma phai giau."):
    file 3.84s, speech 0.12-3.49s (3.37s), F0 240 Hz, 2 groups
    (0.12-0.56 "Khong," + 0.86-3.50 rest), peak 0.469. t0.6 2.76s F0 247
    ends 0.5s early; t1.0 3.37s == window 3.38s (picked for window fit).
  bao-sh040-t0.6 (BaoClone, "Ba oi!"):
    file 0.80s, speech 0.06-0.47s (0.41s), F0 186 Hz, 1 group, peak 0.683.
    t0.8 F0 181; t1.0 F0 161 (too low). t0.6 closest to ep022 Bao 201 Hz.
  thaomy-sh050-t0.6 (ThaoMyVeo, "Day, banh day!"):
    file 1.76s, speech 0.11-1.43s (1.32s), F0 251 Hz (== My ref 251 Hz),
    1 group, peak 0.406. t0.8 F0 221; t1.0 2.16s F0 291 (too long + high).

Placement (clip-local, speech-onset targets; measured from energy envelope
48kHz 0.1s buckets — NOT Whisper timestamps):
  sh020: Bao t0.6 onset 3.92s (native full line 3.92-4.98s; energy burst
         4.2-5.3s; mouth wide open t~4-5s. Placed 3.92-5.21s. Native ALSO
         repeats first 3 words 1.78-2.38s — muted entirely, never in mix.)
  sh030: My t1.0 onset 1.50s (energy jump 1.5-1.6s; native 1.42-4.80s.
         Placed ~1.50-4.91s. Low floor 0-1.5s is room ambience, not speech.)
  sh040: Bao t0.6 onset 4.55s (energy burst 4.5-6.0s; mouth wide 4.6-5.8s.
         Whisper "Ba 3.56s" was a smear artifact — energy proves 4.55s.)
  sh050: My t0.6 onset 0.90s (energy jump 0.9-1.0s; native 0.9-2.7s.
         Whisper "Day, 0.00s" was a smear artifact — energy proves 0.9s.)

Outputs: generated/sh020-take002-dubbed.mp4, generated/sh030-take001-dubbed.mp4,
generated/sh040-take001-dubbed.mp4, generated/sh050-take002-dubbed.mp4
(video copy, audio = clone mix, AAC 192k), mixes in edit/dub-qc-ep023/mixes/.
"""
import json, struct, subprocess, sys
from pathlib import Path
import numpy as np
import wave

SR = 48000
EP = Path.home() / "workspace/gen-videos-for-affiliate-git/05_episodes/ep023-phi-giu-bi-mat"
TAKES = Path.home() / "workspace/colab-t4-test/ep023-dub"
QC = EP / "edit/dub-qc-ep023"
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

# --- plan: (shot, source take file, [(take_file, speech_onset_target_s)]) ---
PLAN = {
    "sh020": ("sh020-take002.mp4", [("bao-sh020-t0.6.wav", 3.92)]),
    "sh030": ("sh030-take001.mp4", [("thaomy-sh030-t1.0.wav", 1.50)]),
    "sh040": ("sh040-take001.mp4", [("bao-sh040-t0.6.wav", 4.55)]),
    "sh050": ("sh050-take002.mp4", [("thaomy-sh050-t0.6.wav", 0.90)]),
}
log = {}
for shot, (src_file, segs) in PLAN.items():
    src = EP / f"generated/{src_file}"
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
    out = EP / f"generated/{src_file.replace('.mp4', '')}-dubbed.mp4"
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
    # PER-CHANNEL checks (lesson 17/11: mono RMS cannot catch a 1-channel
    # leak — adelay with 1 value delays left only). The mix is built
    # identically on both channels, so each channel must track the mix.
    per_ch = {}
    for ch in (0, 1):
        c_ch = float(np.corrcoef(fin[t0:t1, ch], m[t0:t1, ch])[0, 1])
        # silence zones per channel in the final file (native is loud there)
        sil_ch = 0.0
        for a, b in sil_zones:
            seg = np.abs(fin[int(a * SR):int(b * SR), ch])
            sil_ch = max(sil_ch, float(seg.max()) if len(seg) else 0.0)
        # also check the head region before the placed segment
        head = np.abs(fin[:max(0, t0 - SR // 2), ch])
        sil_ch = max(sil_ch, float(head.max()) if len(head) else 0.0)
        per_ch[ch] = {"corr_final_mix": round(c_ch, 4),
                      "silence_max": sil_ch}
        assert c_ch > 0.99, (shot, ch, c_ch)
        assert sil_ch < 0.001, (shot, ch, sil_ch)
    ch_diff = float(np.abs(fin[:, 0] - fin[:, 1]).max())
    print(f"{shot}: per-channel QC L={per_ch[0]} R={per_ch[1]} "
          f"ch_diff_max={ch_diff:.6f}")
    assert ch_diff < 0.001, (shot, ch_diff)
    log[shot] = {"segments": seg_log, "mix": str(mix_path),
                 "dubbed": str(out),
                 "duration_s": info["format"]["duration"],
                 "qc_corr_mix": round(c_mix, 4),
                 "qc_corr_mix_native_baseline": round(c_mixn, 4),
                 "qc_corr_native": round(c_nat, 4),
                 "qc_mix_silence_max": sil_max,
                 "qc_final_silence_max": fin_sil_max,
                 "qc_per_channel": {str(k): v for k, v in per_ch.items()},
                 "qc_channel_diff_max": ch_diff}

(QC / "build-log.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
print("BUILD DONE")
