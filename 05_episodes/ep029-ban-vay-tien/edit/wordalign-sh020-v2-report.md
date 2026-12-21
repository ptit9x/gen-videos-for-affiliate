# ep029 sh020 take001 wordalign dub v2 — build report

A Toi qua no dang bai khoe ai phon moi,: native 2.08-4.31s (2.23s) <- TTS 0.06-2.72s (2.66s) atempo 1.150 (ratio 1.193x, capped at 1.15), placed 2.08-4.45s (overflow past mouth end 0.14s)
B ghi:: native 4.70-5.07s (0.37s) <- TTS 0.06-0.42s (0.36s) atempo 1.000 (ratio 0.973x, capped at 1.15), placed 4.70-5.11s (overflow past mouth end 0.04s)
C Tu thuong cho ban than.: native 5.62-6.77s (1.15s) <- TTS 0.10-1.56s (1.46s) atempo 1.150 (ratio 1.270x, capped at 1.15), placed 5.62-6.93s (overflow past mouth end 0.16s)

Output: /home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep029-ban-vay-tien/generated/sh020/sh020-take001-dubbed-v2.mp4
TTS dir v2: /home/hatch/workspace/colab-t4-test/ep029-dub-sh020-v2 (cluster A v2-a1, phonetic "ai phon"); B/C re-used from v1 dir {TTS_DIR_V1}. VieNeu v3 Turbo Colab T4, session ep029-dub-sh020-v2, ThaoMyVeo from ref-clip2.wav)
Video source (copy): {VIDEO}
Mix: native muted completely per ai_sitcom_dubbing skill + ep014 method.
WAV: float32 IEEE tag 3 (offset 20 = 3), ffprobe pcm_f32le, read-back max diff 0.00000000, corr 1.000000.
