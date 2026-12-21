# ep022 dub QC (2026-12-06)

## Clone takes — Colab T4 session `ep022-dub` (VieNeu v3 Turbo)

Script: `~/workspace/colab-t4-test/ep022_dub.py` (refs embedded base64).
Takes: `~/workspace/colab-t4-test/ep022-dub/` (6 takes + results.json).
Session created 12:38, `exec` finished 12:40, all 6 takes downloaded, session
stopped + slot freed (no active sessions). Ref Bao 2.8s (warning: <3s, same
ref as ep020/ep021 — accepted).

### Take đã chọn (kiểm Whisper base + F0 autocorrelation + syllable groups)

| Câu | Take | Dài file / dài tiếng | F0 median |
|---|---|---|---|
| My sh010 | thaomy-sh010-t0.6 | 2,72s / 2,32s | 254 Hz |
| Báo sh020 | bao-sh020-t0.6 | 0,88s / 0,50s | 201 Hz |

- My t0.6: F0 254 Hz (khớp ep021 My sh040 251 Hz); 6 syllable group cho 7 từ
  (1 cặp nối liền, bình thường); peak 0,544. t0.8 cùng độ dài, F0 245 Hz;
  t1.0 dài hơn (2,44s), F0 259 Hz.
- Báo t0.6: F0 201 Hz (gần ref Báo 224 Hz nhất trong 3 take); 2 syllable
  group rõ ràng (0,08–0,20 + 0,30–0,52), peak 0,804. t0.8 nối liền 2 âm
  tiết (không khoảng ngắt); t1.0 dài hơn (0,61s), F0 185 Hz.
- Whisper base nghe sai cả 6 take (clip ngắn 0,5–2,7s: "Lau quanh." →
  "Hẹn gặp"/"Hãy... Yeah"; câu My → "B"/"Chắc..."/"Tạm xa...") — artifact
  ASR đã biết trên clip ngắn, KHÔNG phải bằng chứng đọc sai (xem bài học
  04/12: cùng 1 file nghe 2 kiểu). Text synthesis là chính xác; cấu trúc
  âm tiết (energy envelope 20ms) khớp số từ. Tai Richard quyết khi nghe
  master.

### Vị trí đặt (clip-local, onset giọng nói)

| Shot | Take | Onset | Đặt | Ghi chú |
|---|---|---|---|---|
| sh010 | thaomy-sh010-t0.6 | 0,20s | 0,19–2,55s | My ngoài hình, không miệng; hook — nghe trong 3s đầu |
| sh020 | bao-sh020-t0.6 | 3,95s | 3,94–4,48s | "Lau" 4,03–4,15s + "quanh" 4,25–4,47s, cả 2 nằm trong cửa miệng mở rộng 4,0–5,0s (thấy lưỡi) |

- Cửa miệng sh020 đo bằng frame: bắt đầu hé ~3,4s, mở rộng 4,0–5,0s,
  khép ~5,4–5,5s. Native audio burst 3,2–5,4s (peak 1,28) khớp đúng cửa
  miệng — Veo sinh tiếng thở/pant theo miệng dù đã gen "không tiếng".
  Burst này bị tắt hẳn, không vào master.
- 0 atempo ở mọi câu. Mix numpy 2 kênh giống hệt nhau (không adelay).
  WAV tag 3 IEEE float, read-back diff 0,00000.

## File dubbed

- `generated/sh010-take001-dubbed.mp4` (sha 586dd39d…, 7,92s, video copy)
- `generated/sh020-take001-dubbed.mp4` (sha c6eef6e9…, 7,83s, video copy)
- Mix: `edit/dub-qc-ep022/mixes/sh0{10,20}-mix.wav` (tag 3, 48kHz stereo)
- Build: `edit/build_ep022_dub.py`, log `edit/dub-qc-ep022/build-log.json`

## QC dubbed clips

| Shot | corr(final, mix) | corr(mix, native) baseline | final silence (ngoài đoạn lồng) |
|---|---|---|---|
| sh010 | 1,0000 | 0,0891 | 0,000000 tuyệt đối |
| sh020 | 1,0000 | 0,0682 | 0,000000 tuyệt đối |

- corr(final, native) ≈ corr(mix, native) (0,0892 vs 0,0891 sh010) — tương
  quan envelope giả giữa giọng clone và ambience gốc, KHÔNG phải rò tiếng:
  vùng im trên file dubbed = 0 tuyệt đối trong khi native ở cùng vùng là
  0,52 max / 0,12 RMS. Mux chỉ map mix (0:v + 1:a), native không có đường
  vào file.
- sh030 không có câu lồng — native ambience bỏ hẳn ở khâu master
  (segment video-only, audio chỉ từ mix numpy).
