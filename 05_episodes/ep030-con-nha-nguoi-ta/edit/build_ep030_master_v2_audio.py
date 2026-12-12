#!/usr/bin/env python3
"""ep030 master v2: music +6dB only (Richard 12/12 13:20 "nhac hoi nho").

Rebuilds the v1 music stem exactly as build_ep030_master_v1.py, adds
(10^(6/20)-1) x stem onto the v1 mix.wav (dialogue bit-identical pre-
loudnorm), loudnorm same spec, remuxes with video stream copied from
delivery/ep030-master-v1.mp4 (picture identical absolute).
"""
import pathlib, struct, subprocess
import numpy as np

EP = pathlib.Path(__file__).resolve().parents[1]
WORK = EP / "edit" / "build-v2"
SR = 48000
TOTAL = 37.30
MUSIC = EP / "edit/music/gymnopedie-no1-kevin-macleod.mp3"
MUSIC_SRC_START = 8.0
M_START = 17.90          # sh040 offset
SWELL_AT = 29.35         # sh050 offset 22.3 + speech end 7.05
TARGET_RMS_DB = -18.0
BOOST_DB = 6.0

def read_f32(path, ch=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn",
                        "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, ch)

def wav_write_f32(p, d):
    data = np.clip(d, -1.5, 1.5).astype(np.float32).tobytes()
    header = struct.pack("<4sI4s4sIHHIIHH4sI", b"RIFF", 36 + len(data), b"WAVE",
                         b"fmt ", 16, 3, 2, SR, SR * 8, 8, 32, b"data", len(data))
    pathlib.Path(p).write_bytes(header + data)

WORK.mkdir(parents=True, exist_ok=True)
N = int(round(TOTAL * SR))

# music stem, identical construction to v1
music = read_f32(MUSIC)
m_len = TOTAL - M_START
m_seg = music[int(MUSIC_SRC_START * SR):int((MUSIC_SRC_START + m_len) * SR)].copy()
if len(m_seg) < int(m_len * SR):
    m_seg = np.pad(m_seg, ((0, int(m_len * SR) - len(m_seg)), (0, 0)))
m_rms = float(np.sqrt(np.mean(m_seg.astype(np.float64) ** 2)))
m_gain_v1 = 10 ** (((TARGET_RMS_DB - 22) - 20 * np.log10(m_rms)) / 20)
env = np.ones(len(m_seg), dtype=np.float64)
fi = int(2.0 * SR); env[:fi] = np.linspace(0, 1, fi)
swell_t = SWELL_AT - M_START
s0 = int(swell_t * SR); s1 = s0 + int(1.5 * SR)
env[s0:s1] = np.linspace(1, 1.8, s1 - s0); env[s1:] = 1.8
fo = int(2.5 * SR); env[-fo:] *= np.linspace(1, 0, fo)
stem_v1 = m_seg * np.float32(m_gain_v1) * env[:, None].astype(np.float32)

mix_v1 = read_f32(EP / "edit/build-v1/mix.wav")
assert len(mix_v1) == N, (len(mix_v1), N)
mix = mix_v1.copy()
boost = 10 ** (BOOST_DB / 20)
start = int(round(M_START * SR))
mix[start:start + len(stem_v1)] += stem_v1[:N - start] * np.float32(boost - 1)
print(f"music src RMS {20*np.log10(m_rms):.1f}dB gain v1 {m_gain_v1:.4f} "
      f"v2 {m_gain_v1*boost:.4f} (+{BOOST_DB}dB, -16dB under dialogue, swell x1.8 kept)")
wav_write_f32(WORK / "mix-v2.wav", mix)

out = EP / "delivery/ep030-master-v2.mp4"
r = subprocess.run(
    ["ffmpeg", "-y", "-v", "error",
     "-i", str(EP / "delivery/ep030-master-v1.mp4"),
     "-i", str(WORK / "mix-v2.wav"),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-af", "loudnorm=I=-15.5:TP=-1.3:LRA=11",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
     "-t", str(TOTAL), str(out)], capture_output=True, text=True)
if r.returncode:
    print(r.stderr[-3000:]); raise SystemExit(1)
print("v2", out)
