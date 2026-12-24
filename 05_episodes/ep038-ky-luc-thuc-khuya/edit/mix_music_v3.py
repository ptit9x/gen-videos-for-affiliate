#!/usr/bin/env python3
"""ep038 v3: mix Gymnopedie No.1 (Kevin MacLeod, CC BY) under sh040.
Stem numpy 2ch, envelope fade in / swell after line / fade out before sh050 SFX."""
import pathlib, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep038-ky-luc-thuc-khuya")
MUSIC = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep030-con-nha-nguoi-ta/edit/music/gymnopedie-no1-kevin-macleod.mp3")
SR = 48000
def read(p):
    r = subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.float32).reshape(-1,2).astype(np.float64)
def write_wav(p,data):
    raw = np.clip(data,-1,1).astype("<f4").tobytes()
    hdr = b"RIFF"+struct.pack("<I",36+len(raw))+b"WAVE"+b"fmt "+struct.pack("<IHHIIHH",16,3,2,SR,SR*8,8,32)+b"data"+struct.pack("<I",len(raw))
    pathlib.Path(p).write_bytes(hdr+raw)
base = read(EP/"edit/master-v2-nocap.mp4")
music = read(MUSIC)
# sh040 master 15.6-21.9, speech 15.9-20.15, drink 20.15-21.9, SFX sh050 21.95
t0, t1 = 15.6, 21.9
n = int((t1-t0)*SR)
stem = music[:n].copy()
tt = t0 + np.arange(n)/SR
pts_t = [15.6,16.6,20.15,20.9,21.1,21.85]
pts_g = [0.0,0.55,0.55,1.0,1.0,0.0]
env = np.interp(tt,pts_t,pts_g)
stem *= env[:,None]
out = base.copy()
s = int(t0*SR)
out[s:s+n] += stem
print("base peak",round(float(np.abs(base).max()),3),"mix peak",round(float(np.abs(out).max()),3))
for label,a,b in [("music under speech",16.6,20.15),("music swell drink",20.9,21.1),("after fade",21.9,22.4)]:
    seg = stem[int((a-t0)*SR):int((b-t0)*SR)] if b<=t1 else out[int(a*SR):int(b*SR)]
    print(label,"stem rms",round(float(np.sqrt(np.mean(seg**2))),4))
wav = EP/"edit/build-v3/mix-v3.wav"; wav.parent.mkdir(parents=True,exist_ok=True)
write_wav(wav,out)
subprocess.run(["ffmpeg","-y","-v","error","-i",str(EP/"edit/master-v2-nocap.mp4"),"-i",str(wav),
 "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000",
 str(EP/"edit/master-v3-nocap.mp4")],check=True)
print("wrote",EP/"edit/master-v3-nocap.mp4")
