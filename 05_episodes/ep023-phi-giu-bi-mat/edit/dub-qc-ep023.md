# ep023 dub QC (2026-12-06)

## Clone takes — Colab T4 session `ep023-dub` (VieNeu v3 Turbo)

Script: `~/workspace/colab-t4-test/ep023_dub.py` (refs embedded base64 — same
as ep022: BaoClone sha 5bc6df8d = `02_characters/ghost/source/bao-voice-sh050-netflix.wav`;
ThaoMyVeo sha 3c3b8566 = locked My ref used ep020 v5 + ep021 + ep022).
Takes: `~/workspace/colab-t4-test/ep023-dub/` (12 takes + results.json).
Session created ~15:32, `exec` finished ~15:34, all 12 takes downloaded,
session stopped + slot freed (no active sessions). Ref Bao 2.8s (warning:
<3s, same ref as ep020/ep021/ep022 — accepted).

### Take đã chọn (kiểm speech span + F0 autocorrelation + syllable groups)

| Câu | Take | Dài file / dài tiếng | F0 median |
|---|---|---|---|
| Báo sh020 "Giữ bí mật có bánh không?" | bao-sh020-t0.6 | 1,68s / 1,29s | 198 Hz |
| My sh030 "Không, chị có làm gì sai đâu mà phải giấu." | thaomy-sh030-t1.0 | 3,84s / 3,37s | 240 Hz |
| Báo sh040 "Bà ơi!" | bao-sh040-t0.6 | 0,80s / 0,41s | 186 Hz |
| My sh050 "Đây, bánh đây!" | thaomy-sh050-t0.6 | 1,76s / 1,32s | 251 Hz |

- Bao sh020 t0.6: speech 1,29s == cửa miệng 1,28s (3,92–5,20s); 2 syllable
  group [0,06–0,52 + 0,80–1,36]; F0 198 Hz (gần ep022 Bao 201 Hz). t0.8
  1,20s F0 210 Hz; t1.0 1,12s 1 group (6 từ nối liền, không khoảng ngắt).
- My sh030 t1.0: speech 3,37s == cửa miệng 3,38s (1,42–4,80s); 2 group
  [0,12–0,56 "Không," + 0,86–3,50 phần còn lại]; F0 240 Hz. t0.6 2,76s
  F0 247 Hz — dứt sớm 0,5s so với miệng; t0.8 3,03s F0 244 Hz. Chọn t1.0
  vì khớp cửa miệng (skill: pick take closest to mouth window).
- Bao sh040 t0.6: speech 0,41s; F0 186 Hz (gần ep022 Bao 201 Hz nhất).
  t0.8 F0 181 Hz; t1.0 F0 161 Hz (thấp quá). Cả 3 đều 1 group.
- My sh050 t0.6: speech 1,32s; F0 251 Hz (== My ref 251 Hz, ep021 sh040).
  t0.8 F0 221 Hz; t1.0 2,16s F0 291 Hz (dài quá + cao quá).
- Whisper base trên 12 take clone CHƯA chạy (take ngắn — artifact ASR đã
  biết như ep022: clip ngắn nghe sai, không phải bằng chứng đọc sai).
  Text synthesis là chính xác; cấu trúc âm tiết (energy envelope 20ms)
  khớp số từ. Tai Richard quyết khi nghe từng shot dubbed.

### Vị trí đặt (clip-local, onset giọng nói — đo bằng energy envelope 48kHz stereo, bucket 0,1s; KHÔNG dùng Whisper timestamps)

| Shot | Take | Onset | Đặt | Ghi chú |
|---|---|---|---|---|
| sh020 | bao-sh020-t0.6 | 3,92s | 3,91–5,24s | Native lặp nửa câu đầu 1,78–2,38s rồi mới nói đủ câu; energy burst đủ câu 4,2–5,3s; miệng há to t~4–5s. Clone đặt vào cửa đủ câu; native lặp bị tắt hẳn. |
| sh030 | thaomy-sh030-t1.0 | 1,50s | 1,49–4,90s | Energy nhảy 1,5–1,6s (Whisper "Không, 1,42s" gần đúng). Nền thấp 0–1,5s là ambience, không phải thoại. |
| sh040 | bao-sh040-t0.6 | 4,55s | 4,54–4,99s | Energy burst 4,5–6,0s; miệng mở rộng 4,6–5,8s. Whisper "Bà 3,56s" là smear artifact — energy chứng minh 4,55s. Clone dứt 4,99s, miệng còn mở sau đó (chó há miệng giữ — bình thường). |
| sh050 | thaomy-sh050-t0.6 | 0,90s | 0,89–2,25s | Energy nhảy 0,9–1,0s. Whisper "Đây, 0,00s" là smear artifact — energy chứng minh 0,9s. |

- 0 atempo ở mọi câu. Mix numpy 2 kênh giống hệt nhau (không adelay).
  WAV tag 3 IEEE float, read-back diff 0,00000.
- Native tắt hẳn ở cả 4 shot (mux chỉ map mix, native không có đường vào
  file): sh020 native có burst lặp 1,78–2,38s + đủ câu 3,92–5,20s (peak
  1,28 trong file gốc "không tiếng"); sh040 native burst 4,5–6,0s;
  sh030/sh050 native là giọng nữ Bắc nhưng lệnh lần này là lồng hết.

## File dubbed

- `generated/sh020-take002-dubbed.mp4` (sha aa3014fd…, 7,92s, video copy)
- `generated/sh030-take001-dubbed.mp4` (sha dd54bbca…, 7,92s, video copy)
- `generated/sh040-take001-dubbed.mp4` (sha a862d548…, 7,92s, video copy)
- `generated/sh050-take002-dubbed.mp4` (sha 88b5f2e0…, 7,92s, video copy)
- Mix: `edit/dub-qc-ep023/mixes/sh0{20,30,40,50}-mix.wav` (tag 3, 48kHz stereo)
- Build: `edit/build_ep023_dub.py`, log `edit/dub-qc-ep023/build-log.json`

## QC dubbed clips

| Shot | corr(final, mix) | L ch | R ch | ch_diff | final silence |
|---|---|---|---|---|---|
| sh020 | 1,0000 | 1,0 | 1,0 | 0,000000 | 0,000000 |
| sh030 | 1,0000 | 1,0 | 1,0 | 0,000863 | 0,000000 |
| sh040 | 1,0000 | 1,0 | 1,0 | 0,000000 | 0,000000 |
| sh050 | 1,0000 | 1,0 | 1,0 | 0,000000 | 0,000000 |

- corr(final, mix) = 1,0000 cả 4 shot; corr từng kênh L/R đều 1,0 — không
  leak 1 kênh (mix 2 kênh giống hệt nhau, không dùng adelay).
- Vùng im trên file dubbed = 0 tuyệt đối cả 2 kênh, kể cả vùng native
  lặp ở sh020 (1,78–2,38s) và vùng trước đặt ở sh040 — native không còn
  đường nào vào file. ch_diff sh030 0,000863 là nhiễu encode AAC, dưới
  ngưỡng 0,001.
- Whisper base trên file dubbed (word-hit): sh020 6/6 từ "Giữ bí mật có
  bánh không?" (1 lần duy nhất — bản lặp native đã biến mất); sh030 10/10
  từ đúng y kịch bản; sh040 2/2 từ "Bà ơi!"; sh050 3/3 từ "Đây, bánh đây!".
  (Timestamps Whisper vẫn smear như mọi khi — onset thật đo bằng energy,
  xem bảng trên.)
- sh010 KHÔNG lồng — giữ tiếng gốc theo chốt 13:42 (nữ miền Bắc).

## RE-DUB v2 sh030 (2026-12-06 22:18) — lip-sync word-by-word

Richard 22:11: 'Chỗ "Chị có làm gì sai đâu mà phải giấu" không khớp' — clone v1
(t1.0) chạy nhanh hơn miệng ~0.3–0.5s ở giữa câu. Đo Whisper word timestamps
(cùng phương pháp cả 2 file): native 1.42 2.62 2.84 3.06 3.26 3.50 3.88 4.10
4.26 4.42; clone v1 dubbed 1.12 2.26 2.34 2.52 2.74 3.00 3.32 3.68 4.08 4.36.

Đo nhịp từng từ 3 take đã có (Whisper, file-local, tương đối từ từ đầu):
native rel: 0, 1.20, 1.42, 1.64, 1.84, 2.08, 2.46, 2.68, 2.84, 3.00.
- t0.6 rel: 0, 0.72, 0.82, 1.00, 1.14, 1.38, 1.68, 1.98, 2.16, 2.36 → max err 0.78s
- t0.8 rel: 0, 0.90, 1.00, 1.22, 1.42, 1.60, 1.90, 2.16, 2.40, 2.64 → max err 0.56s
- t1.0 rel: 0, 0.86, 0.96, 1.16, 1.38, 1.62, 1.94, 2.28, 2.68, 2.98 → max err 0.52s
Không take đơn nào khớp (mẫu hệ thống: clone đọc giữa câu nhanh, cuối câu
chậm). Nhưng GHÉP ĐOẠN thì khớp: t1.0 cho đầu + giữa (chị..đâu kéo 1.15x),
t0.6 cho cuối 'mà phải giấu' (nhịp cuối của t0.6 khớp native trong 0.06s).

### Ghép 3 đoạn (script edit/build_ep023_dub_sh030_v2.py)
- A 'Không,' ← t1.0 [0.10–0.81], onset 1.50 (energy-to-energy; Whisper 1.42
  smear sớm ~0.15). Cut1 0.81s = silence thật (env 0.0001).
- B 'chị có làm gì sai đâu' ← t1.0 [0.81–2.14], atempo 0.8696 (chậm 1.15x,
  đúng cap), 'chị' đặt 2.62. Cut2 2.14s = dip năng lượng 0.064 (đuôi 'âu'
  của 'đâu' tắt dần, trước 'm' của 'mà').
- C 'mà phải giấu' ← t0.6 [1.82–2.85], không kéo giãn, 'mà' (Whisper 1.98)
  đặt 4.10. Cut3 1.82s = dip 0.072 (trước 'mà').
- Mix numpy 2 kênh giống hệt, WAV tag 3, read-back diff 0.00000, peak 0.545.
  Vùng chồng B/C 3.94–4.09s chỉ là đuôi 'đâu' tắt dần + đầu 'mà' lên —
  giống coarticulation tự nhiên, không click (fades 3ms).
- File: generated/sh030-take001-dubbed.mp4 GHI ĐÈ (sha mới 8207a0ac…);
  bản v1 backup tại edit/dub-qc-ep023/sh030-dubbed-v1-backup.mp4 (sha dd54bbca…).

### QC v2 (đo trên file dubbed thật)
- corr(final,mix)=1.0000; per-channel L/R 1.0/1.0; silence 0.0 cả 2 kênh;
  ch_diff max 0.000445 (< 0.001). Mix tag 3, read-back diff 0.0.
- Whisper base 10/10 từ; F0 median 235 Hz (v1: 240 Hz).
- Nhịp từng từ đo được (Whisper) vs native:
  | từ | v2 đo | native | lệch |
  |---|---|---|---|
  | Không, | 1.26 | 1.42 | −0.16* |
  | chị | 2.60 | 2.62 | −0.02 |
  | có | 2.72 | 2.84 | −0.12 |
  | làm | 2.94 | 3.06 | −0.12 |
  | gì | 3.18 | 3.26 | −0.08 |
  | sai | 3.50 | 3.50 | 0.00 |
  | đâu | 3.88 | 3.88 | 0.00 |
  | mà | 4.12 | 4.10 | +0.02 |
  | phải | 4.28 | 4.26 | +0.02 |
  | giấu. | 4.50 | 4.42 | +0.08 |
  *'Không,' −0.16 là smear artifact của Whisper (nó neo từ đầu vào đầu
  segment 1.26); onset thật đo bằng energy là 1.50s (đặt đúng), sai số thật
  +0.08 so với Whisper native / −0.07 so với energy native (~1.57). Max
  lệch thật 0.12s ('có', 'làm') — đạt mục tiêu ≤0.15s.
- So với v1 (lệch −0.30..−0.56 giữa câu): v2 cải thiện ~0.4s ở giữa câu.

## RE-DUB v3 sh030 (2026-12-06 22:35) — no-stretch re-placement, middle fixed

Richard 22:23: v2 VẪN CHƯA KHỚP, lệch ở GIỮA CÂU ('chị có làm gì sai đâu').
Diagnosis: v2's middle segment B was slowed atempo 0.8696 (1.15x) — onsets
matched (≤0.12s) but each syllable ran ~15% longer than the real mouth, so
the mouth had closed while the sound was still ringing. Lesson: onset match
is not enough; syllable LENGTH must match the mouth too.

v3 method: NO atempo anywhere. The clone's middle block runs uniformly
~0.46–0.52s fast vs native, so it is re-placed as BLOCKS with different
offsets (internal rhythm already close). Measured per-word energy spans
(10ms envelope, thr 0.02) — native vs t1.0 natural:
chi 0.22/0.10, co 0.22/0.19, lam 0.20/0.22, gi 0.24/0.24, sai 0.38/0.32,
dau 0.21/0.33. Cut dips in t1.0: cut1 0.81s = 0.000 true silence;
cut_mid 1.47s = 0.0685 (lam|gi, /g/ closure — argmin over [1.30, 1.48],
better than the 1.39s/0.125 first estimate); cut2 2.14s = 0.064;
cut3 1.82s = 0.072. co|lam (0.213) and sai|dau (0.245) have NO usable dip,
so no cut there. 'dau' is truncated to 0.20s by cut2 (native 0.21s;
t1.0 natural 'dau' is 0.33s).

### Segments (script edit/build_ep023_dub_sh030_v3.py, all natural speed)
- A 'Không,' ← t1.0 [0.10–0.81], onset 1.50 (same as v2).
- B1 'chị có làm' ← t1.0 [0.81–1.47], 'chị' → 2.68.
- B2 'gì sai đâu' ← t1.0 [1.47–2.14], 'gì' vowel → ~3.30 (Whisper 3.20,
  same-method comparison; see table), 'sai' → 3.52, 'đâu' → 3.84.
- C 'mà phải giấu' ← t0.6 [1.82–2.85], 'mà' → 4.10 (same as v2).
- 0.08s silence between B1 end (3.29) and B2 start (3.37) — reads as a
  micro-pause between 'làm' and 'gì'. B2/C overlap 0.10s (same as v2).
- Mix numpy 2 kênh giống hệt, WAV tag 3, read-back diff 0.00000, peak 0.449.
- File: generated/sh030-take001-dubbed.mp4 GHI ĐÈ (sha mới 38cad13d…);
  bản v2 backup tại edit/dub-qc-ep023/sh030-dubbed-v2-backup.mp4 (sha 8207a0ac…);
  v1 backup giữ nguyên (sha dd54bbca…).
- NO new clone takes were generated on Colab for v3 — v3 is built from the
  existing takes only (cut/re-place, no stretch). The Colab generation
  script for new takes was not run (see work-log).

### QC v3 (đo trên file dubbed thật)
- corr(final,mix)=1.0000; per-channel L/R 1.0/1.0; silence 0.0 cả 2 kênh;
  ch_diff max 0.000137 (< 0.001). Mix tag 3, read-back diff 0.0.
- Join-discontinuity check: A|B1 step 0.0000, B1|B2 step 0.0000,
  B2|C step 0.0047 (median step 0.0026) — joins clean.
- Whisper base 10/10 từ; F0 median 229 Hz (1.5–4.9s; v2: 235 Hz, v1: 240 Hz).
- Nhịp từng từ đo được (Whisper) vs native:

| từ | v3 đo | native | lệch |
|---|---|---|---|
| Không, | 1.24 | 1.42 | −0.18* |
| chị | 2.56 | 2.62 | −0.06 |
| có | 2.78 | 2.84 | −0.06 |
| làm | 2.98 | 3.06 | −0.08 |
| gì | 3.20 | 3.26 | −0.06 |
| sai | 3.52 | 3.50 | +0.02 |
| đâu | 3.86 | 3.88 | −0.02 |
| mà | 4.12 | 4.10 | +0.02 |
| phải | 4.26 | 4.26 | 0.00 |
| giấu. | 4.48 | 4.42 | +0.06 |

\* 'Không,' −0.18 là smear artifact của Whisper (neo từ đầu vào đầu segment
1.24); onset thật đo bằng energy là 1.50s (đặt đúng), sai số thật +0.08 so
với Whisper native / −0.07 so với energy native (~1.57). **Max lệch thật
0.08s ('làm')** — đạt mục tiêu ≤0.15s, và lần này KHÔNG có atempo ở đoạn
giữa (v2: lệch ≤0.12s nhưng âm tiết bị kéo dài 15%).
- Residual đã biết: clone 'chị' tự nhiên chỉ 0.10s vs native 0.22s (cả 3
  take t0.6/t0.8/t1.0 đều 0.10s — không take nào có 'chị' dài hơn). Trong v3
  'chị' nằm gọn trong cửa miệng native (2.68–2.78 trong 2.62–2.84), onset
  +0.06 muộn, 'có' theo đúng nhịp. Mắt/tai Richard quyết khi nghe bản v3.

## DUB sh020 take004 (2026-12-07 09:05) — Richard 'lồng thử đi'

Richard 07:15 7/12: 'sao vẫn có chữ ở sh020 thế???' — quay lại take002 thì
chữ giả quay lại theo; 07:15 CHỐT gen lại lần nữa (take004, clip 973ffa72).
07:20 take004 về — QC SẠCH chữ giả; nửa mặt My lọt góc phải trên nhưng crop
chuẩn cắt hết. 09:05 Richard: 'lồng thử đi' — DUYỆT take004 để lồng thử.

### Native take004 (10ms env, thr 0.02)
- Onset 'Giữ' = 3.13s (Whisper 2.96 là smear). Spans: Giữ 3.13–3.33 |
  bí 3.38–3.47 | mật 3.48–3.54 | có 3.55–3.64 | pause 3.65–3.73 |
  bánh 3.74–3.80 | dip 3.81–3.83 | không? 3.84–4.33 (peak 1.42 @3.85,
  second hump 4.10–4.14) | tail to 4.51. Cửa miệng 3.13–4.33 (1.20s).
- Clone bao-sh020-t0.6: G1 'Giữ bí mật' 0.06–0.51 (Giữ 0.06–0.21,
  dip 0.22–0.25, bí mật 0.26–0.50); gap 0.51–0.81 (silence thật 0.30s);
  G2 'có bánh không?' 0.81–1.35 (có 0.81–0.88, dip 0.89–0.92,
  bánh 0.93–1.10, dip 1.11–1.17 min 0.04 @1.11, không? 1.18–1.35).
- KHÔNG đặt nguyên khối: gap 0.30s của clone sẽ rơi vào 3.57–3.87, nơi
  native KHÔNG có khoảng ngắt (đang nói 'có' 3.55–3.64 và 'bánh'
  3.74–3.80) — clone im trong lúc miệng động, rồi 'có' rơi vào miệng
  của 'không?'. Tách 3 đoạn (phương pháp sh030 v3).

### Ghép 3 đoạn (script edit/build_ep023_dub_sh020_take004.py, KHÔNG atempo)
- A 'Giữ bí mật' ← t0.6 [0.05–0.51], onset (0.06) → 3.13. Cut 0.51s = 0.0137.
- B 'có bánh' ← t0.6 [0.80–1.11], onset (0.81) → 3.55. Cut 1.11s = 0.0434.
- C 'không?' ← t0.6 [1.16–1.38], onset (1.18) → 3.84. Cut 1.16s = 0.0696.
- Đặt: A 3.12–3.58s, B 3.54–3.85s (chồng A 0.04s), C 3.82–4.04s (chồng B
  0.03s) — chồng như coarticulation tự nhiên, joins sạch (A|B step 0.0057,
  B|C step 0.0025 vs median step 0.0042).
- Speech trong mix: 3.13–4.02s; native 3.13–4.33s — dứt sớm 0.32s (LOOSE,
  chấp nhận theo luật, như sh040; KHÔNG kéo dài 'không?' clone 0.17s để
  lấp miệng native 0.49s).
- Mix numpy 2 kênh giống hệt, WAV tag 3, read-back diff 0.00000, peak 0.537.
- File: generated/sh020-take004-dubbed.mp4 (sha c4bdc230…), 7.92s, 720×1280.
  Mix: edit/dub-qc-ep023/mixes/sh020-take004-mix.wav. Build log:
  edit/dub-qc-ep023/build-log-sh020-take004.json.
- KHÔNG gen take clone mới (script Colab đã bị chặn ở v3) — dùng take cũ t0.6.
- selected_takes sh020 VẪN là take002 — CHƯA đổi sang take004, chờ Richard
  duyệt bản lồng take004.

### QC take004 dubbed (đo trên file dubbed thật)
- corr(final,mix)=1.0000; per-channel L/R 1.0/1.0; silence 0.0 cả 2 kênh;
  ch_diff max 0.000348 (< 0.001). Mix tag 3, read-back diff 0.0.
- Whisper base 6/6 từ 'Giữ bí mật có bánh không?' (segment 3.00–3.92);
  F0 median 203 Hz (t0.6: 198 Hz; ep022 Bao: 201 Hz).
- Nhịp từng từ đo được (energy 10ms, cùng phương pháp với native):

| từ | dubbed đo | native | lệch |
|---|---|---|---|
| Giữ | 3.13 | 3.13 | 0.00 |
| bí | 3.33 | 3.38 | −0.05 |
| mật | ~3.41 | 3.48 | ~−0.05 |
| có | 3.55 | 3.55 | 0.00 |
| bánh | 3.67 | 3.74 | −0.07 |
| không? | 3.84 | 3.84 | 0.00 |

Max lệch thật 0.07s ('bánh') — đạt mục tiêu ≤0.15s, KHÔNG atempo.
(Whisper word timestamps trên file dubbed cho bánh −0.16 / không? −0.20 —
artifact nén timestamp của Whisper, xem bảng energy mới là chuẩn; segment
Whisper 3.00–3.92 nén đuôi trong khi energy đo speech tới 4.02s.)
