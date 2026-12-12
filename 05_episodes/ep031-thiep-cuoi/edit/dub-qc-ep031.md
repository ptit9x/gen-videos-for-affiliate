# ep031 "Thiệp Cưới" — dub QC (clone ThaoMyVeo, sh030/sh040/sh050/sh060)

Ngày: 12/12/2026. Richard duyệt hình cả bộ; sh010 + sh020 giữ giọng native, 4 shot này lồng clone. Pipeline ep030: VieNeu v3 Turbo Colab T4, voice ThaoMyVeo enroll từ `ref-clip2.wav`, session `ep031-dub` (đã stop, kiểm tra `colab sessions` trống, không orphan). Script synth `~/workspace/colab-t4-test/ep031_dub_thaomy.py`, wav `~/workspace/colab-t4-test/ep031-dub/`, build `~/workspace/ep031-qc/build_dubs.py`, kết quả máy `edit/wordalign/ep031-dub-results.json`.

Nguyên tắc: tiếng gốc tắt hẳn (mute, không ducking, không bed, không adelay — đặt mẫu bằng numpy), atempo ≤1,15, WAV trung gian float32 IEEE tag 3 (verify offset 20, ffprobe pcm_f32le, read-back diff 0). Video copy nguyên 720×1280, audio AAC mono 48kHz, 8,00s. Vùng lặng ngoài cửa sổ đặt cụm: biên độ max = 0,0 cả 4 clip (không lọt giọng gốc, outro Veo sh060 bị tắt theo mute). Cụm native đo bằng envelope năng lượng 48kHz stereo bucket 0,02s + thứ tự từ Whisper.

## sh030 — "Tôi không đi, chuyển khoản năm trăm ghi: 'Chúc hai bạn trăm năm hạnh phúc.'"

- File: `generated/sh030/sh030-take001-dubbed.mp4` sha256 `1bafda1c5cb01a009163d01d2393aed3468869f519a35148391f51715edff126`
- Cụm: A "Tôi không đi," native 0,04–1,68 ← a2 span 0,86s atempo 1,00 đặt 0,04–0,95 (kết sớm vào khoảng lặng nội bộ của native); B "chuyển khoản năm trăm ghi:" 2,22–3,88 ← b 1,50s atempo 1,00 đặt 2,22–3,77; C "Chúc hai bạn trăm năm hạnh phúc." 4,55–6,34 ← c2 2,30s atempo 1,15 đặt 4,55–6,60, tràn +0,26s (cắt master <6,8s vẫn an toàn). c2 chọn vì Whisper nghe đúng "bạn/trăm", c nghe "bản/chăm".
- QC: Whisper bản lồng đủ 15/15 từ: "Tôi không đi, chuyển khoảng 500 ghi, chúc 2 bạn 100 năm hạnh phúc." Corr dubbed-vs-native L/R = 0,030/0,028 (tương quan bao hình do cùng nhịp đặt cụm; vùng lặng = 0 nên không lọt tiếng). Peak −8,1dB, mean −24,8dB.

## sh040 — "Nó xem rồi im luôn, hôm sau tôi bị xóa khỏi danh sách bạn bè."

- File: `generated/sh040/sh040-take001-dubbed.mp4` sha256 `70ddf7bde9855feb0629ce4a9d0288c3aaf2d81df512eb8a8ff5fabcf8d2aea1`
- Cụm: A "Nó xem rồi im luôn," native 0,90–2,40 ← a 1,48s atempo 1,00 đặt 0,90–2,43, tràn +0,03s; B "hôm sau tôi bị xóa khỏi danh sách bạn bè." 3,24–5,64 ← b 3,20s atempo 1,15 đặt 3,24–6,08, tràn +0,44s. **Điểm cắt master phải ≥6,1s** (kế hoạch cũ cắt ~5,8s sẽ cụt đuôi thoại lồng; hình ở 5,8–6,1s vẫn ổn). b2 ngắn hơn (2,86s) nhưng Whisper nghe "hôm sau" thành "Thùng xao" nên loại.
- QC: Whisper bản lồng đủ từ nhưng nghe nhầm nhiều nhất bộ: "Nó xem giổi ím luôn, không sao tôi bị soá hỏi răng sách đạng đề." — tai Richard quyết, nếu không rõ chữ thì đây là shot cần gen lại take B. Corr L/R = −0,013/−0,013. Peak −9,7dB, mean −24,1dB.

## sh050 — "Hôm nay nó kết bạn lại, tin đầu tiên là thiệp đầy tháng con."

- File: `generated/sh050/sh050-take001-dubbed.mp4` sha256 `fc7925e20cab6d0e812062d7215083df21b048c9443240cca5a23ad0bc9ac356`
- Cụm: A "Hôm nay nó kết bạn lại," native 0,04–2,42 ← a 1,90s atempo 1,00 đặt 0,04–1,98; B "tin đầu tiên là thiệp đầy tháng con." 2,56–5,02 ← b 2,68s atempo 1,09 đặt 2,56–5,07, tràn +0,05s.
- QC: Whisper bản lồng đúng 14/14 từ nguyên văn. Corr L/R = −0,024/−0,024. Peak −5,4dB, mean −24,8dB.

## sh060 — "Bạn cũ chỉ nhắn khi có thiệp — mừng hay seen rồi để đó?"

- File: `generated/sh060/sh060-take001-dubbed.mp4` sha256 `c5670d4e15717ba52f3f9e69e5ee631e630b192136a408d681a0930b4abd23b0`
- Cụm: A "Bạn cũ chỉ nhắn khi có thiệp —" native 0,10–2,34 ← a2 2,66s atempo 1,15 đặt 0,10–2,47, tràn +0,13s vào lặng; B "mừng hay seen rồi để đó?" 2,95–4,56 ← b3 1,84s atempo 1,15 đặt 2,95–4,61, tràn +0,05s, kết thúc 4,61s < mốc 5,0s. b3 viết "seen" (b2 phiên âm "xin" dự phòng, Whisper nghe cả hai là "sinh", giống native nghe "xin").
- QC: Whisper bản lồng đủ 13/13 từ: "Bạn cú chỉ nhắn khi có thiệp mừng hay sinh rồi để đó." Corr L/R = 0,050/0,050 (bao hình cùng nhịp; vùng lặng = 0, outro native sau 5,3s đã tắt). Peak −7,7dB, mean −26,4dB.

Chờ Richard duyệt 4 bản lồng bằng tai trước khi dựng master. Chưa sửa episode.yaml, chưa commit, chưa dựng master.

## sh030 cụm B — gen lại 12/12 (Richard nghe "năm trăm" thành "500GB")

Richard duyệt lồng sh040/sh050/sh060, riêng sh030 cụm B bị díu "năm trăm". Gen lại chỉ cụm B: Colab session `ep031-dub-sh030b` (đã stop, `colab sessions` trống), script `~/workspace/colab-t4-test/ep031_dub_sh030_bfix.py`, wav `~/workspace/colab-t4-test/ep031-dub-sh030b/`. 8 take text gốc "chuyển khoản năm trăm ghi" + 4 take variant ngắt nhịp "chuyển khoản, năm trăm, ghi" (variant span 2,26–2,56s, cần atempo 1,49–1,68 > cap nên loại, không dùng). Whisper base nghe take lẻ đều méo "năm trăm"→"nằm/năm chăm" (kể cả take cũ) nên chọn bằng Whisper nguyên câu sau khi ghép thử 4 ứng viên: bfix8 "truyền khoảng 500 ghi" (đủ 500 + ghi), bfix2 "chuyển khoảng 500 đi", bfix6 "500 mì", bfix4 "5% đi".

- Chọn **bfix8**: span 1,50s, atempo 1,00, đặt 2,22–3,77 đúng cửa sổ cũ, tràn 0. Cụm A (a2, 0,04–0,95) và C (c2, atempo 1,15, 4,55–6,60 tràn +0,26) giữ nguyên hệt bản v1. Build `~/workspace/ep031-qc/rebuild_sh030_bfix.py`.
- File mới: `generated/sh030/sh030-take001-dubbed.mp4` sha256 `499fbbf665936f8014c7ed8a3155c5ecd1ea6f83cff25e8c14621929706f0093`; bản cũ giữ tại `generated/sh030/sh030-take001-dubbed-v1.mp4` (sha `1bafda1c…`).
- QC: Whisper nguyên câu đủ 15/15 từ: "Trời không đi, truyền khoảng 500 ghi, chúc 2 bạn 100 năm hạnh phúc." (Trời/Tôi, truyền/chuyển, khoảng/khoản là artifact quen thuộc). Corr dubbed-vs-native L/R = 0,011/0,011, vùng lặng ngoài cụm = 0,0, peak −9,4dB, mean −24,8dB, WAV trung gian float32 tag 3 read-back diff 0. Chờ Richard nghe lại cụm B.
