# QC lồng tiếng ep021 'Ai Mới Là Chủ Nhà?' — 6 câu clone (3 Báo + 3 My)

Ngày: 2026-12-04. Richard 21:34 "thôi chấp nhận vậy, lồng tiếng hết nhé" —
mặt My chấp nhận như hiện tại, không gen lại; lồng HẾT 6 câu, tắt hẳn tiếng
Veo gốc cả 5 shot. KHÔNG dựng master trong việc này.

## Cách làm

- Clone: VieNeu v3 Turbo trên Colab T4, session `ep021-dub-bao` (tạo mới,
  không có session khác đang chạy; đã stop + trả slot sau khi tải takes về).
  Preset `BaoClone` từ `02_characters/ghost/source/bao-voice-sh050-netflix.wav`
  (3,10s — Vieneu cảnh báo ref chỉ 2,8s hiệu dụng, dưới mức khuyên 3–8s);
  preset `ThaoMyVeo` từ `ref-clip2.wav` (7,5s, cùng ref ep020 v5).
  26 take (6 câu × 3 nhiệt độ + 4 đoạn phrase × 2 nhiệt độ), script
  `~/workspace/colab-t4-test/ep021_dub_bao.py`, takes ở
  `~/workspace/colab-t4-test/ep021-dub-bao/` (+ `results.json`).
- Mix dựng bằng numpy đặt đúng vị trí (KHÔNG dùng `adelay`, KHÔNG atempo —
  0 lần kéo giãn ở bất kỳ câu nào). Cả 2 kênh nhận cùng 1 tín hiệu đặt vị trí.
- WAV mix float32 header IEEE tag 3 tự viết bằng struct (bài học v1–v4:
  module `wave` của Python ghi tag 1 làm ffmpeg đọc sai thành s32, giọng méo).
- Tiếng Veo gốc tắt HẲN (mute, không ducking — bài học 29/11).

## Cửa sổ khẩu hình gốc (đo local, trước khi đặt clone)

Đo bằng energy envelope 48kHz (bucket 0,1s) + Whisper base word timings +
soi frame miệng trực tiếp.

| Shot | Câu | Cửa sổ miệng gốc |
|---|---|---|
| sh010 My (off-screen) | "Báo, dịch ra cho chị ngồi!" | Không có miệng (off-screen) |
| sh010 Báo | "Chị có đặt chỗ trước không?" | **DỊ THƯỜNG — xem dưới** |
| sh020 My | "Em nhớ đây là nhà của ai không?" | Lần đầu 0,56–2,62s (gốc LẶP 2 lần, lần 2 ở 4,08–5,52s) |
| sh030 Báo | "Nhà của chị, nhưng sofa có mùi của em rồi." | p1 1,2–2,1s; p2 2,5–4,8s |
| sh040 My | "Biết thế hôm trước không mở cái thùng." | Miệng nói tiếng Thái 1,98–4,48s |
| sh050 Báo | "Không đổi trả đâu chị, em đọc kỹ điều khoản rồi." | p1 0,7–1,7s; p2 1,9–3,2s |

### Dị thường sh010 (quan trọng nhất)

Tiếng Veo gốc 0,5–1,6s chứa rõ câu "Chị có đặt chỗ trước không?"
(Whisper base nghe đủ 6 từ, p=1,00) NHƯNG soi frame ở 0,6s / 1,0s / 1,4s
thấy miệng chó ĐÓNG HOÀN TOÀN. Miệng mở to dần ở 3,1s / 3,9s / 4,7s
nhưng đoạn đó Whisper không nghe thấy lời nào (chỉ tiếng thở/chuyển động).
=> Take gốc tự nó đã lệch tiếng-miệng. Clone Báo được đặt theo MIỆNG NHÌN
THẤY (onset 2,90s), KHÔNG theo onset tiếng gốc (0,5s). Đổi lại, câu My
đặt trước 0,10–2,36s, vừa khít khoảng trống trước khi miệng chó mở.

## Take đã chọn (kiểm Whisper base + F0 autocorrelation)

| Câu | Take | Dài file / dài tiếng | F0 median |
|---|---|---|---|
| My sh010-pre | thaomy-sh010-pre-t0.8 | 2,72s / ~2,26s | 224 Hz |
| Báo sh010 | bao-sh010-t0.6 | 1,68s / 1,28s | 210 Hz (ref Báo 224 Hz) |
| My sh020 | thaomy-sh020-t1.0 | 2,72s / 2,32s | 279 Hz |
| Báo sh030 p1 | bao-sh030-p1-t0.8 | 1,12s / 0,70s | 166 Hz |
| Báo sh030 p2 | bao-sh030-p2-t0.8 | 2,08s / 1,59s | 191 Hz |
| My sh040 | thaomy-sh040-t0.8 | 2,88s / 2,44s | 251 Hz |
| Báo sh050 p1 | bao-sh050-p1-t0.8 | 1,36s / 0,93s | 204 Hz |
| Báo sh050 p2 | bao-sh050-p2-t1.0 | 1,68s / 1,18s | 173 Hz |

Lý do chọn: take ngắn nhất mà Whisper nghe đúng từ nhất trong các nhiệt độ.
Chỉ 1 lần chỉnh gain: bao-sh050-p1 peak 1,000 (chạm trần) → gain 0,890 về
peak 0,89. Không take nào bị kéo giãn.

## Vị trí đặt + đánh đổi từng câu (clip-local, tốc độ tự nhiên)

| Câu | Onset đặt | Kết thúc tiếng | Đánh đổi |
|---|---|---|---|
| My sh010-pre | 0,10s | ~2,36s | Không có miệng để khớp (off-screen). |
| Báo sh010 | 2,90s | ~4,18s | **Khớp miệng nhìn thấy, lệch onset tiếng gốc +2,4s.** Nếu nghe thấy chó "trả lời muộn" thì đây là nguyên nhân; cách khác là chồng lên câu My (tệ hơn) — không làm. |
| My sh020 | 0,56s | 2,88s | **Tràn +0,26s** qua cửa miệng lần đầu (2,62s); vẫn trong cắt master 0–4s. Chỉ đọc 1 lần (gốc lặp 2 lần). |
| Báo sh030 p1 | 1,20s | 1,90s | Dứt sớm 0,20s so với p1 gốc (2,1s). |
| Báo sh030 p2 | 2,50s | 4,09s | **Dứt sớm 0,71s** — miệng chó còn động đến 4,8s mà tiếng đã hết. |
| My sh040 | 1,98s | 4,42s | Dứt sớm 0,06s. **Khớp miệng lỏng theo bản chất:** miệng gốc nói tiếng Thái, hình miệng không theo âm tiếng Việt — không cố ép khớp bằng atempo. |
| Báo sh050 p1 | 0,70s | 1,63s | Dứt sớm 0,07s. |
| Báo sh050 p2 | 1,90s | 3,08s | Dứt sớm 0,12s. |

## Kiểm chứng (số đo, không phải cảm tính)

- WAV mix: header tag 3 (byte offset 20 = 3); đọc lại bằng parser RIFF tay
  (module `wave` của Python từ chối tag 3) so với mix gốc: diff = 0,00000.
- Vùng im ngoài đoạn đã đặt trong mix: max = 0,00000 cả 5 clip (đúng 0 tuyệt đối).
- Corr(final mp4, mix) từng kênh: L = 1,0000, R = 1,0000 (sh050: 0,9999) —
  không rò 1 kênh kiểu lỗi `adelay` (cả 2 kênh nhận cùng tín hiệu).
- Rò tiếng Veo gốc: corr(final, native) trong vùng có tiếng = 0,002–0,031
  (≈ 0 — tiếng gốc tắt hẳn, không còn từ nào lọt).
- L–R max diff trên file cuối ≤ 0,003 (dual mono giữ nguyên qua AAC);
  nhiễu AAC ở vùng im ≤ 6,4e-05 (không nghe thấy).
- Video: stream copy nguyên (`-c:v copy`), 720×1280, 7,916667s, không
  upscale, không crop thêm.
- Whisper base nghe lại trên file dubbed cuối (chỉ tham khảo — tai Richard
  quyết, ASR đã từng nghe nhầm "gọi"→"có"): sh010 nghe đủ cả 2 câu;
  sh020 nghe đúng 1 lần; sh030 "nhưng→những, mùi→10"; sh040 "thế→thể";
  sh050 nghe đúng nguyên câu. Các lệch trên đều thuộc nhóm nhầm ASR đã biết.

## Những điểm Richard nên nghe kỹ

1. **My sh010-pre "dịch ra cho chị ngồi"**: Whisper nghe nhầm đoạn giữa ở
   CẢ 3 nhiệt độ (t0.6 "dịch giá trô trị ngôi", t0.8 "dịch xa cho chị ngồi",
   t1.0 "dịch sát cho trị ngồi"). Đã chọn t0.8 (nghe rõ "cho chị ngồi" nhất)
   nhưng cần tai Richard xác nhận clone có đọc rõ "dịch ra" không.
2. **Báo sh030 p2 "mùi"**: Whisper nghe thành "10" (mười) — khả năng cao
   là nhầm ASR, nhưng nếu tai nghe thấy clone đọc thành "mười" thì phải gen
   lại đoạn này.
3. **Báo sh050 p1 "đổi"**: Whisper nghe thành "bởi"/"được" ở cả take full
   lẫn take đoạn — nhiều khả năng là nhầm ASR trên từ "đổi", cần tai kiểm.
4. **Báo sh010 trả lời muộn**: xem đánh đổi ở bảng trên — cố ý đặt theo
   miệng mở, không phải lỗi đặt nhầm.
5. **F0 My dao động giữa các take** (224 / 279 / 251 Hz) do sampling
   variation của VieNeu; nghe thử xem 3 câu My có đều giọng không.

## File giao

`05_episodes/ep021-ai-moi-la-chu-nhan/generated/` (video copy nguyên,
chỉ thay audio; sha256):

- sh010-take001-dubbed.mp4 — `65ac77a530c2e3bc614263f13a9e29ad279c663c3e69ef8bf47d1975d6c363c9`
- sh020-take001-dubbed.mp4 — `795a5b8441d835959d51ce09696ddcc0a4f63c976e096e635997cf1b8463b8fe`
- sh030-take001-dubbed.mp4 — `fa8bcff57cdada446167fe03730015758814f052c362557d36344638401d0d50`
- sh040-take001-dubbed.mp4 — `e67552976af26cb32809022d38928282d2df259f539cf1b021c3830ba5bc7625`
- sh050-take001-dubbed.mp4 — `2c5b9b8de0faee01e57d416642561ed5b3a261ee201e1feb6e1a66f28a8220e5`

Mix WAV (tag 3, 48kHz stereo): `edit/dub-qc-ep021/mixes/sh0X0-mix.wav`.
Script dựng: `edit/build_ep021_dub.py` (log: `edit/dub-qc-ep021/build-log.json`).
Takes clone gốc: `~/workspace/colab-t4-test/ep021-dub-bao/` (26 take + results.json).

---

## Lồng lại sh040 trên take003 (05/12, sau khi take002 sai frame bị loại)

Take003: clip `4ca8e2fd-61b7-4058-ad7d-a7a10df974cb`, file `generated/sh040-take003.mp4`,
sha `12dfd556…`, 720×1280, 7.93s — đã xác minh đúng frame C. Chỉ lồng lại câu My
sh040; 4 clip dubbed đã duyệt (sh010/sh020/sh030/sh050) không đụng.

### Cửa sổ khẩu hình MỚI trong take003 (đo local, như lần trước)

- Energy envelope 48kHz 0.1s buckets: tiếng lớn 0,5–2,2s (peak 1,00 ở 1,6–1,7s),
  trước/sau đó chỉ còn room tone ~0,02. Fine 0,01s: nhảy vọt 0,02 → 0,31 ở 0,58s;
  có bump nhỏ 0,03–0,055 ở 0,37–0,44s (miệng bắt đầu mở).
- Whisper **base** (không phải tiny): detect **vi, prob 0,924** — lần này KHÔNG
  phải tiếng Thái; transcript [0,42–2,18s] "Mịa thê không chứ không mở cái thùng"
  (nửa đầu ngọng/garbled, đuôi "không mở cái thùng" rõ). Dù là tiếng Việt nhưng
  nửa đầu nói sai từ nên vẫn tắt hẳn + lồng clone như đã chốt.
- Soi frame miệng: 0,45s miệng hé mở, 0,55–0,65s mở rõ, 0,8–2,0s mở to/nói,
  2,25s miệng đã khép, tay hạ. Cửa sổ miệng ≈ **0,42–2,2s (1,76s)** — ngắn hẳn
  so với take001 (1,98–4,48s = 2,50s): Veo nói câu này nhanh + ngọng trong
  take003.

### Take clone: DÙNG LẠI thaomy-sh040-t0.8, KHÔNG gen mới

- t0.8: file 2,88s, speech 2,44s, F0 251 Hz (đã chọn ở lần lồng 6 câu).
- Đã kiểm 2 take còn lại: t0.6 speech 2,35s (chỉ ngắn hơn 0,09s),
  t1.0 speech 2,73s; Whisper base nghe cả 2 đúng từ (chỉ wobble "Biết thế" ở
  từ đầu — nhóm nhầm ASR đã biết). Không take nào vừa cửa sổ 1,76s: 8 từ
  tiếng Việt ở tốc độ tự nhiên nhanh nhất cũng ~2,35s. Gen mới trên Colab
  cũng chỉ ra take ~2,3–2,7s tương tự — không sửa được độ vừa, nên KHÔNG
  gen mới (tránh đốt lượt Colab vô ích); giữ t0.8 cho đồng giọng với lần
  lồng trước.
- Onset đặt **0,42s** (theo Whisper từ đầu + miệng hé mở 0,45s; không đặt
  theo cú nhảy năng lượng 0,58s vì đặt muộn hơn làm tràn đuôi dài thêm).
  Placed 0,41–2,89s, speech 0,42–2,86s. 0 lần atempo, mix numpy, WAV tag 3.

### Đánh đổi — so với take001

| | take001 (cũ) | take003 (mới) |
|---|---|---|
| Cửa sổ miệng | 1,98–4,48s (2,50s) | 0,42–2,2s (1,76s) |
| Clone 2,44s | dứt sớm 0,06s | **tràn +0,61s** qua lúc miệng khép (2,25s) |
| Khớp miệng | lỏng (miệng Thái) | lỏng (miệng ngọng/nhanh) + đuôi "cái thùng" nói trên miệng đang khép |

- Đuôi câu (từ "cái thùng", ~2,3–2,86s) sẽ chạy trên miệng đã khép dần —
  đây là đánh đổi bắt buộc vì cửa sổ miệng take003 quá ngắn; không ép bằng
  atempo (cấm >1,15x). Cắt sát ở master sẽ giảm cảm giác này: tiếng lồng
  0,42–2,86s, nên master chỉ cần lấy ~0–3,2s của clip này (xem ghi chú
  master bên dưới).

### Kiểm chứng (số đo, file cuối `sh040-take003-dubbed.mp4`)

- Mix `edit/dub-qc-ep021/mixes/sh040-take003-mix.wav`: header tag 3
  (byte 20 = 3), đọc lại diff = 0,00000; vùng im ngoài đoạn đã đặt = 0,00000.
- corr(final, mix) từng kênh: L = 1,0000, R = 1,0000.
- Rò tiếng Veo gốc: corr(final, native) vùng có tiếng 0,4–2,3s = 0,0009 (≈ 0).
- Final: nhiễu AAC vùng im ≤ 2,6e-05; L–R max diff = 0,0004 (dual mono giữ
  nguyên); video stream copy nguyên, 720×1280, 7,916667s.
- F0 median clone đã đặt: 254 Hz (lần trước đo 251 Hz — cùng take, sai số đo).
- Whisper base nghe lại file dubbed cuối: vi prob 1,00, đủ câu
  "biết thể hôm trước không mở cái thùng" (wobble "biết thể" ở từ đầu là
  nhầm ASR đã biết trên "Biết thế"; word timing đầu 0,00s là smear Whisper,
  onset thật đo bằng energy là 0,42s).

### File giao (mới)

`generated/sh040-take003-dubbed.mp4` — sha256
`d56fd99681a71d991aaa9b779a80d2e47745704604f5893567b204084881024f`
Mix: `edit/dub-qc-ep021/mixes/sh040-take003-mix.wav`. Script dựng:
`/tmp/ep21-sh040-t3/build_t3.py` (adapt từ `edit/build_ep021_dub.py`,
log: `edit/dub-qc-ep021/build-log-sh040-take003.json`).
Ghi chú cho master (luật cắt sát 05/12 08:29 của Richard): tiếng lồng
sh040 chạy 0,42–2,86s trong clip — master lấy ~0–3,2s của clip này là đủ,
bỏ đuôi chết 3,2–7,93s.

**Bảng "Vị trí đặt + đánh đổi" ở trên: dòng sh040-take001 đã bị thay thế
bởi mục này (take001 tiếng Thái + frame cũ đã bỏ).**
