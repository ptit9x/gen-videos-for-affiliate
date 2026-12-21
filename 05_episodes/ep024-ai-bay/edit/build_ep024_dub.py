"""ep024 dub: 6 lines at NATURAL speed, segmented placement, mute Veo native entirely.
Rules (lessons 17/11 + 04/12 + skill ai_sitcom_dubbing): NO atempo > 1.15x
(none used — placement only); mute native entirely (no ducking); mix built
with numpy (no adelay — both channels get the identical placed signal);
WAV float32 with IEEE float header tag 3 written by hand (struct); verify
ffmpeg-vs-wave read-back diff = 0.00000 and corr(final, mix) ~ 1.0 per
channel; silent regions exactly 0.

Clone takes (Colab T4 session ep024-dub, VieNeu v3 Turbo, script
~/workspace/colab-t4-test/ep024_dub.py, 18 takes -> ~/workspace/colab-t4-test/ep024-dub/;
refs BaoClone sha 5bc6df8d + ThaoMyVeo sha 3c3b8566, same as ep023):
  bao-sh020-t1.0 (BaoClone, speech 1.55s, F0 188Hz, 1 group)
  bao-sh040-t0.8 (BaoClone, speech 3.31s, F0 200Hz, 2 groups)
  thaomy-sh050-t0.8 (ThaoMyVeo, speech 2.65s, F0 253Hz, 2 groups)
  bao-sh060-t0.6 (BaoClone, speech 2.60s, F0 187Hz, 2 groups)
  thaomy-sh070-t0.6 (ThaoMyVeo, speech 3.46s, F0 227Hz, 3 groups)
  bao-sh080-t1.0 (BaoClone, speech 2.33s, F0 202Hz, 2 groups)
Word timings: native from energy envelope 48kHz 0.1s buckets (NOT Whisper
timestamps — smear on first word); clone words from faster-whisper base 16k
on the takes + 20ms energy envelope for cut points (all cuts at env minima,
mostly digital silence).

Placement (clip-local; segment = (slice_start, slice_end, anchor_file_time,
target_onset); anchor = first word's file time in the segment):
  sh020 (mouth 0.3-1.7s): A "Chi muon nghe ten" onset 0.30, B "hay nghe ly do"
    onset 0.92. Max word err ~0.16s (seg A drift).
  sh040 (mouth groups 1.3-3.1 + 3.7-4.9s): A "Chi vut hop ga" onset 1.30,
    B1 "khong kiem tra nen" onset 2.30, B2 "em so con sot." onset 3.80.
    Max word err ~0.28s (tail words early — clone reads tail faster).
  sh050 (CLIP CAM; mouth open phases ~2.0-3.3 + ~4.8-5.8s from frame diff +
    contact sheet): A "The kiem tra xong" onset 2.00, B "sao khong don?"
    onset 4.80.
  sh060 (mouth groups 1.3-2.5 + 3.0-4.1s): A "Em tim thay choi roi nen"
    onset 1.30, B "doi chi ve thoi." onset 3.00. Max word err ~0.30s ("nen"
    early — clone says it 0.3s before the mouth; accepted, no stretch).
  sh070 (mouth groups 1.4-1.7 + 2.3-2.9 + 3.2-4.5s): A "Khoan," onset 1.40,
    B "em bay ma chi don" onset 2.36, C "thi em lam gi?" onset 3.70.
    Max word err ~0.18s.
  sh080 (mouth groups 1.7-2.3 + 3.1-4.5s): A "Em trong chi" onset 1.70,
    B "vi" onset 2.34, C "so chi lai vut phi." onset 3.30.
    Max word err ~0.10s.

Outputs: generated/sh0{20,40,50,60,70,80}-take001-dubbed.mp4
(video copy, audio = clone mix, AAC 192k), mixes in edit/dub-qc-ep024/mixes/.
"""
import json, struct, subprocess, sys
from pathlib import Path
import numpy as np
import wave

SR = 48000
EP = Path.home() / "workspace/gen-videos-for-affiliate-git/05_episodes/ep024-ai-bay"
TAKES = Path.home() / "workspace/colab-t4-test/ep024-dub"
QC = EP / "edit/dub-qc-ep024"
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

def cut_segment(take_mono, s0, s1, peak_norm=False):
    """Slice [s0, s1) seconds, 3ms raised-cosine edge fades. Peak-normalize
    to 0.89 only if peak > 0.95 (ep023 rule). Returns (seg, peak, gain)."""
    i0 = int(round(s0 * SR)); i1 = int(round(s1 * SR))
    seg = take_mono[i0:i1].copy()
    peak = float(np.abs(seg).max())
    gain = 1.0
    if peak > 0.95:
        gain = 0.89 / peak
        seg = seg * gain
    f = int(0.003 * SR)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f, dtype=np.float32))
    seg[:f] *= ramp
    seg[-f:] *= ramp[::-1]
    return seg, peak, gain

# --- plan: shot -> (source clip, [(take_file, slice_start, slice_end,
#                anchor_file_time, target_onset, label)]) ---
PLAN = {
    "sh020": ("sh020-take001.mp4", [
        ("bao-sh020-t1.0.wav", 0.00, 0.64, 0.06, 0.30, "A Chi muon nghe ten"),
        ("bao-sh020-t1.0.wav", 0.64, 1.66, 0.66, 0.92, "B hay nghe ly do"),
    ]),
    "sh040": ("sh040-take001.mp4", [
        ("bao-sh040-t0.8.wav", 0.00, 1.31, 0.04, 1.30, "A Chi vut hop ga"),
        ("bao-sh040-t0.8.wav", 1.31, 2.31, 1.46, 2.30, "B1 khong kiem tra nen"),
        ("bao-sh040-t0.8.wav", 2.31, 3.40, 2.48, 3.80, "B2 em so con sot."),
    ]),
    "sh050": ("sh050-take001.mp4", [
        ("thaomy-sh050-t0.8.wav", 0.00, 1.63, 0.05, 2.00, "A The kiem tra xong"),
        ("thaomy-sh050-t0.8.wav", 1.63, 2.75, 1.78, 4.80, "B sao khong don?"),
    ]),
    "sh060": ("sh060-take001.mp4", [
        ("bao-sh060-t0.6.wav", 0.00, 1.60, 0.07, 1.30, "A Em tim thay choi roi nen"),
        ("bao-sh060-t0.6.wav", 1.60, 2.72, 1.78, 3.00, "B doi chi ve thoi."),
    ]),
    "sh070": ("sh070-take001.mp4", [
        ("thaomy-sh070-t0.6.wav", 0.00, 0.71, 0.16, 1.40, "A Khoan,"),
        ("thaomy-sh070-t0.6.wav", 0.71, 2.43, 1.00, 2.36, "B em bay ma chi don"),
        ("thaomy-sh070-t0.6.wav", 2.43, 3.66, 2.56, 3.70, "C thi em lam gi?"),
    ]),
    "sh080": ("sh080-take001.mp4", [
        ("bao-sh080-t1.0.wav", 0.00, 0.90, 0.06, 1.70, "A Em trong chi"),
        ("bao-sh080-t1.0.wav", 0.90, 1.16, 1.02, 2.34, "B vi"),
        ("bao-sh080-t1.0.wav", 1.16, 2.45, 1.24, 3.30, "C so chi lai vut phi."),
    ]),
}

log = {}
for shot, (src_file, segs) in PLAN.items():
    src = EP / f"generated/{src_file}"
    # sh050 source clip has NO audio track: native = digital silence
    probe0 = run(["ffprobe", "-v", "error", "-show_entries",
                  "stream=codec_type", "-of", "csv=p=0", str(src)], check=True)
    has_audio = "audio" in probe0.stdout
    if has_audio:
        native_st = read_f32_ffmpeg(src)
    else:
        dur = float(run(["ffprobe", "-v", "error", "-show_entries",
                         "format=duration", "-of", "csv=p=0", str(src)],
                        check=True).stdout.strip())
        native_st = np.zeros((int(round(dur * SR)), 2), dtype=np.float32)
        print(f"{shot}: source has NO audio track — native = silence", flush=True)
    n = len(native_st)
    mix = np.zeros((n, 2), dtype=np.float32)
    seg_log = []
    cache = {}
    for fname, s0, s1, anchor, target, label in segs:
        if fname not in cache:
            cache[fname] = load_mono_int16(TAKES / fname)
        seg, peak, gain = cut_segment(cache[fname], s0, s1)
        # anchor (first word onset, file time) lands at target onset
        start = int(round(target * SR)) - int(round((anchor - s0) * SR))
        assert start >= 0, (shot, fname, label)
        end = start + len(seg)
        assert end <= n, (shot, fname, label, end, n)
        mix[start:end, 0] += seg
        mix[start:end, 1] += seg
        seg_log.append({"take": fname, "label": label,
                        "slice_s": [s0, s1], "anchor_file_s": anchor,
                        "target_onset_s": target,
                        "placed_start_s": round(start / SR, 3),
                        "placed_end_s": round(end / SR, 3),
                        "peak": round(peak, 3), "gain": round(gain, 3)})
        print(f"{shot} {label}: anchor {anchor:.2f} -> {target:.2f}s, "
              f"placed {start/SR:.2f}-{end/SR:.2f}s peak={peak:.3f}", flush=True)
    assert np.abs(mix).max() <= 1.0, shot
    mix_path = MIXDIR / f"{shot}-mix.wav"
    write_wav_float32(mix_path, mix)
    raw = mix_path.read_bytes()
    tag = struct.unpack('<H', raw[20:22])[0]
    assert tag == 3, (shot, tag)
    back = wav_read_f32(mix_path)
    diff = float(np.abs(back - mix).max())
    assert diff == 0.0, (shot, diff)
    print(f"{shot}: mix {mix_path.name} tag={tag} readback_diff={diff} "
          f"peak={np.abs(mix).max():.3f}", flush=True)
    out = EP / f"generated/{src_file.replace('.mp4', '')}-dubbed.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(mix_path),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "192k", "-shortest", str(out)])
    probe = run(["ffprobe", "-v", "error", "-show_entries",
                 "format=duration", "-show_entries",
                 "stream=codec_type,codec_name,width,height",
                 "-of", "json", str(out)], check=True)
    info = json.loads(probe.stdout)
    print(f"{shot}: dubbed -> {out.name} dur={info['format']['duration']}s", flush=True)
    # QC: corr(dubbed audio, mix) and silence zones, per channel
    fin = read_f32_ffmpeg(out)
    m = mix[:len(fin)]
    nat = native_st[:len(fin)]
    mono_fin = np.max(np.abs(fin), axis=1)
    mono_mix = np.max(np.abs(m), axis=1)
    mono_nat = np.max(np.abs(nat), axis=1)
    nz = np.where(mono_mix > 0.01)[0]
    t0, t1 = nz[0], nz[-1]
    c_mix = float(np.corrcoef(mono_fin[t0:t1], mono_mix[t0:t1])[0, 1])
    if float(np.abs(mono_nat).max()) > 0:
        c_nat = float(np.corrcoef(mono_fin[t0:t1], mono_nat[t0:t1])[0, 1])
        c_mixn = float(np.corrcoef(mono_mix[t0:t1], mono_nat[t0:t1])[0, 1])
    else:
        c_nat = None  # source silent (sh050): no native to leak/carry
        c_mixn = None
    sil = np.concatenate([mono_mix[:max(0, t0 - SR // 2)], mono_mix[t1 + SR // 2:]])
    sil_max = float(sil.max()) if len(sil) else 0.0
    sil_zones = [(t1 / SR + 0.5, len(fin) / SR - 0.05)]
    fin_sil_max = 0.0
    for a, b in sil_zones:
        seg = mono_fin[int(a * SR):int(b * SR)]
        fin_sil_max = max(fin_sil_max, float(seg.max()) if len(seg) else 0.0)
    c_mixn_s = f"{c_mixn:.4f}" if c_mixn is not None else "n/a(silent src)"
    c_nat_s = f"{c_nat:.4f}" if c_nat is not None else "n/a"
    print(f"{shot}: QC corr(final,mix)={c_mix:.4f} corr(mix,native) baseline={c_mixn_s} "
          f"corr(final,native)={c_nat_s} mix_silence_max={sil_max:.5f} "
          f"final_silence_max={fin_sil_max:.6f} (speech {t0/SR:.2f}-{t1/SR:.2f}s)", flush=True)
    assert c_mix > 0.99, (shot, c_mix)
    assert sil_max == 0.0, (shot, sil_max)
    assert fin_sil_max < 0.001, (shot, fin_sil_max)
    per_ch = {}
    for ch in (0, 1):
        c_ch = float(np.corrcoef(fin[t0:t1, ch], m[t0:t1, ch])[0, 1])
        sil_ch = 0.0
        for a, b in sil_zones:
            seg = np.abs(fin[int(a * SR):int(b * SR), ch])
            sil_ch = max(sil_ch, float(seg.max()) if len(seg) else 0.0)
        head = np.abs(fin[:max(0, t0 - SR // 2), ch])
        sil_ch = max(sil_ch, float(head.max()) if len(head) else 0.0)
        per_ch[ch] = {"corr_final_mix": round(c_ch, 4),
                      "silence_max": sil_ch}
        assert c_ch > 0.99, (shot, ch, c_ch)
        assert sil_ch < 0.001, (shot, ch, sil_ch)
    ch_diff = float(np.abs(fin[:, 0] - fin[:, 1]).max())
    print(f"{shot}: per-channel QC L={per_ch[0]} R={per_ch[1]} "
          f"ch_diff_max={ch_diff:.6f}", flush=True)
    assert ch_diff < 0.001, (shot, ch_diff)
    log[shot] = {"segments": seg_log, "mix": str(mix_path),
                 "dubbed": str(out),
                 "duration_s": info["format"]["duration"],
                 "qc_corr_mix": round(c_mix, 4),
                 "qc_corr_mix_native_baseline": (round(c_mixn, 4) if c_mixn is not None else None),
                 "qc_corr_native": (round(c_nat, 4) if c_nat is not None else None),
                 "qc_mix_silence_max": sil_max,
                 "qc_final_silence_max": fin_sil_max,
                 "qc_per_channel": {str(k): v for k, v in per_ch.items()},
                 "qc_channel_diff_max": ch_diff}

(QC / "build-log.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
print("BUILD DONE")
