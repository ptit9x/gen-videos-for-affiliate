"""ep024 dub part 2: sh010/sh030 take003 (My, ThaoMyVeo clone), mute Veo native.
Same helpers/rules as build_ep024_dub.py (numpy mix, no adelay, WAV tag 3,
verify read-back diff 0 + corr ~1.0 per channel, silence exactly 0).

TAKE CHOICE (analysis ~/workspace/ep024-qc/analyze_takes.py):
  sh010: thaomy-sh010-t0.8 (F0 234 Hz; speech 0.08-4.46s).
    Native is FAST: 13 words in 3.78s (0.68-4.46s) = 3.44 w/s; clone reads
    2.97 w/s. Natural placement leaves the tail +0.42s late (words "ra/day"
    land 0.42s after the mouth). t0.6 slower (4.78s), t1.0 fragmented
    (4 groups, chained placement max err +0.57s). So segments B and C use
    atempo=1.15 (the allowed ceiling, tempo-only, pitch preserved) to match
    the native pace: max word err then ~0.16s. Segment A stays natural.
  sh030: thaomy-sh030-t0.8 (F0 224 Hz; speech 0.10-1.70s). Natural 2-segment
    placement fits (max err ~0.08s); 0 atempo. t0.6/t1.0 same fit, t0.8
    chosen (middle temp, same as morning My sh050 pick).

Native windows (energy envelope 48kHz + Whisper base 16k on take003 clips):
  sh010: groups A "Bao," ~0.84-1.34s, B 1.84-4.66s (pause 1.34-1.84s);
    Whisper words: Bao, 0.68 chi 1.68 moi 1.96 ra 2.20 ngoai 2.42 co 2.72
    5 2.82 phut 3.02 ma 3.34 ai 3.48 bay 3.76 ra 4.00 day 4.16.
  sh030: groups A "Roi," 1.14-1.66s, B "ly do la gi?" 2.0-2.94s;
    Whisper words: Roi, 1.12 ly 2.08 do 2.20 la 2.36 gi 2.52.

Placement (segment = (take, slice_start, slice_end, anchor_file_time,
target_onset, rate, label); anchor = first word file time; placed_start =
target - (anchor - slice_start)/rate):
  sh010: A "Bao," onset 0.84 (rate 1.0)
         B "chi moi ra ngoai co 5 phut" onset 1.84 (rate 1.15)
         C "ma ai bay ra day?" onset 3.40 = right after B speech ends (rate 1.15)
  sh030: A "Roi," onset 1.12 (rate 1.0)
         B "ly do la gi?" onset 2.00 (rate 1.0)
Outputs: generated/sh010-take003-dubbed.mp4, generated/sh030-take003-dubbed.mp4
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
MIXDIR = QC / "mixes"
MIXDIR.mkdir(parents=True, exist_ok=True)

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

def apply_atempo(seg_mono, rate):
    """Tempo change via ffmpeg atempo (pitch preserved). seg is float32 mono
    48kHz; returns float32 mono at the new length."""
    tmp_in = Path("/tmp/ep024qc/_atempo_in.wav")
    tmp_out = Path("/tmp/ep024qc/_atempo_out.f32")
    with wave.open(str(tmp_in), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(seg_mono, -1, 1) * 32767).astype(np.int16).tobytes())
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp_in),
                        "-filter:a", f"atempo={rate}", "-ar", str(SR),
                        "-ac", "1", "-f", "f32le", str(tmp_out)],
                       capture_output=True, check=True)
    return np.frombuffer(tmp_out.read_bytes(), dtype=np.float32).copy()

def cut_segment(take_mono, s0, s1, rate=1.0, peak_norm=False):
    i0 = int(round(s0 * SR)); i1 = int(round(s1 * SR))
    seg = take_mono[i0:i1].copy()
    peak = float(np.abs(seg).max())
    gain = 1.0
    if peak > 0.95:
        gain = 0.89 / peak
        seg = seg * gain
    if rate != 1.0:
        seg = apply_atempo(seg, rate)
    f = int(0.003 * SR)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f, dtype=np.float32))
    seg[:f] *= ramp
    seg[-f:] *= ramp[::-1]
    return seg, peak, gain

PLAN = {
    "sh010": ("sh010-take003.mp4", [
        ("thaomy-sh010-t0.8.wav", 0.00, 0.80, 0.10, 0.84, 1.00, "A Bao,"),
        ("thaomy-sh010-t0.8.wav", 0.80, 3.10, 0.96, 1.84, 1.15, "B chi moi ra ngoai co 5 phut"),
        ("thaomy-sh010-t0.8.wav", 3.10, 4.46, 3.16, 3.40, 1.15, "C ma ai bay ra day?"),
    ]),
    "sh030": ("sh030-take003.mp4", [
        ("thaomy-sh030-t0.8.wav", 0.00, 0.64, 0.10, 1.12, 1.00, "A Roi,"),
        ("thaomy-sh030-t0.8.wav", 0.64, 1.70, 0.70, 2.00, 1.00, "B ly do la gi?"),
    ]),
}

log = {}
for shot, (src_file, segs) in PLAN.items():
    src = EP / f"generated/{src_file}"
    probe0 = run(["ffprobe", "-v", "error", "-show_entries",
                  "stream=codec_type", "-of", "csv=p=0", str(src)], check=True)
    has_audio = "audio" in probe0.stdout
    assert has_audio, f"{shot}: expected native audio track (take003 has AAC)"
    native_st = read_f32_ffmpeg(src)
    n = len(native_st)
    mix = np.zeros((n, 2), dtype=np.float32)
    seg_log = []
    cache = {}
    for fname, s0, s1, anchor, target, rate, label in segs:
        if fname not in cache:
            cache[fname] = load_mono_int16(TAKES / fname)
        seg, peak, gain = cut_segment(cache[fname], s0, s1, rate=rate)
        start = int(round(target * SR)) - int(round((anchor - s0) / rate * SR))
        assert start >= 0, (shot, fname, label)
        end = start + len(seg)
        assert end <= n, (shot, fname, label, end, n)
        mix[start:end, 0] += seg
        mix[start:end, 1] += seg
        seg_log.append({"take": fname, "label": label,
                        "slice_s": [s0, s1], "anchor_file_s": anchor,
                        "target_onset_s": target, "atempo": rate,
                        "placed_start_s": round(start / SR, 3),
                        "placed_end_s": round(end / SR, 3),
                        "peak": round(peak, 3), "gain": round(gain, 3)})
        print(f"{shot} {label}: anchor {anchor:.2f} -> {target:.2f}s (x{rate}), "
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
    fin = read_f32_ffmpeg(out)
    m = mix[:len(fin)]
    nat = native_st[:len(fin)]
    mono_fin = np.max(np.abs(fin), axis=1)
    mono_mix = np.max(np.abs(m), axis=1)
    mono_nat = np.max(np.abs(nat), axis=1)
    nz = np.where(mono_mix > 0.01)[0]
    t0, t1 = nz[0], nz[-1]
    c_mix = float(np.corrcoef(mono_fin[t0:t1], mono_mix[t0:t1])[0, 1])
    c_nat = float(np.corrcoef(mono_fin[t0:t1], mono_nat[t0:t1])[0, 1])
    c_mixn = float(np.corrcoef(mono_mix[t0:t1], mono_nat[t0:t1])[0, 1])
    sil = np.concatenate([mono_mix[:max(0, t0 - SR // 2)], mono_mix[t1 + SR // 2:]])
    sil_max = float(sil.max()) if len(sil) else 0.0
    sil_zones = [(t1 / SR + 0.5, len(fin) / SR - 0.05)]
    fin_sil_max = 0.0
    for a, b in sil_zones:
        seg = mono_fin[int(a * SR):int(b * SR)]
        fin_sil_max = max(fin_sil_max, float(seg.max()) if len(seg) else 0.0)
    head = mono_fin[:max(0, t0 - SR // 2)]
    head_max = float(head.max()) if len(head) else 0.0
    fin_sil_max = max(fin_sil_max, head_max)
    print(f"{shot}: QC corr(final,mix)={c_mix:.4f} corr(mix,native) baseline={c_mixn:.4f} "
          f"corr(final,native)={c_nat:.4f} mix_silence_max={sil_max:.5f} "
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
        hd = np.abs(fin[:max(0, t0 - SR // 2), ch])
        sil_ch = max(sil_ch, float(hd.max()) if len(hd) else 0.0)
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
                 "qc_corr_mix_native_baseline": round(c_mixn, 4),
                 "qc_corr_native": round(c_nat, 4),
                 "qc_mix_silence_max": sil_max,
                 "qc_final_silence_max": fin_sil_max,
                 "qc_per_channel": {str(k): v for k, v in per_ch.items()},
                 "qc_channel_diff_max": ch_diff}

(QC / "build-log-sh010-sh030.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
print("BUILD DONE")
