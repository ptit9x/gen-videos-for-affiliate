# ep016 sh040 take001 wordalign dub — QC report

- Source: `generated/sh040-take001-1080p.mp4` (sha 66ad406c…, 1080×1920 24fps, 7.85s, AAC stereo 48kHz; Flow clip 2f0c5f39…).
- Dubbed: `generated/sh040-take001-dubbed.mp4` (sha 7614869a343e9a0f628dab097e50801b496c373fc16408263e19753cbd64ac18, 1080×1920 24fps, 7.85s, AAC mono 48kHz; video copied from take001, take gốc không bị ghi đè).
- TTS: VieNeu v3 Turbo, Colab T4, clone ThaoMyVeo (enroll ref-clip2.wav), session ep016-dub-sh040. Wav `~/workspace/colab-t4-test/ep016-dub-sh040/thaomy-ep016-sh040.wav` (4.56s, 48kHz mono). Text gốc, không biến thể phonetic (không có loanword trong câu này).
- Build: `edit/build_wordalign_sh040.py` (report `edit/wordalign-sh040-report.md`). Wordalign: P1 "Năm nay tôi chốt đơn trước một tuần" 0.40–2.20s (atempo 1.267, ratio 0.79x), P2 "không mắc lại sai lầm đó" 2.50–3.60s (atempo 1.382, ratio 0.72x); onset 0.40, gap 2.2–2.5, kết 3.60 — khớp cửa sổ native. Peak track căn 0.583, không clip.
- Mix: native TẮT HẲN (mute), không ducking — theo repo AGENTS.md + skill ai_sitcom_dubbing + tiền lệ ep014/sh020/sh030. Không dùng adelay (đặt bằng numpy). Không bed nền.
- Whisper base unprompted trên bản lồng: "Năm nay tôi chốt đơn trước một tuần, không mất lại sai lầm đó." — đủ 14 từ đúng thứ tự, chỉ 1 lệch kiểu artifact (mắc→mất). Prompted khôi phục đúng "không mắc lại sai lầm đó" (chỉ "trước"→"ước" là artifact phía prompt).
- Năng lượng: ngoài 2 cửa sổ thoại = 0.00000 tuyệt đối — không bed, không tiếng thừa (native có room tone nhẹ sau 3.9s, bản lồng không mang theo).
- Rò rỉ theo từng kênh: corr(dubbed, native L/R) = −0.010/−0.011 (P1), −0.024/−0.024 (P2) ≈ 0; corr(dubbed, aligned wav) = +1.000 cả 2 cụm và toàn file.
- Lưu ý vận hành: subagent lồng đầu tiên tổng hợp xong TTS nhưng bị chặn bởi execution-risk check ở bước tải wav về; parent tải bằng lệnh `colab download` (sanctioned) rồi dựng nốt local — cùng quy trình sh020/sh030.
- QC: ĐẠT.
