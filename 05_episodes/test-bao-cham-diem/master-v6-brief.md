# Master v6 brief — "Báo chấm điểm trai" test (user feedback 2026-12-11 09:24 +07)

User: "đổi lại thành boxed. Chữ hiện kiểu kia lấp con chó" — revert captions to BOXED. The whole-sentence style (v5) covers the dog.

Keep EVERYTHING from v5, change ONLY the caption style:
- Crop: same as v5, `680:1208:220:240` (My centered, face centre x≈560 source), scale to 1080x1920.
- Title: same as v5 — "Báo chấm điểm trai", DejaVu Sans Bold 92px, white with black outline + shadow, top-centre, visible t<2s only (use `lt(t,2)`, exactly 60 frames, no t=2.0 leak).
- Captions: BOXED again (Remotion BasicCaptions, 3-word pages, yellow highlight on active word), BUT with sentence case + digits preserved — v3/v4 Boxed rendered ALL CAPS by default; find and disable the uppercase transform (prop/CSS) so the text stays sentence case with digits ("Bạn trai tôi bị chó sa thải sau 15 phút phỏng vấn…", "1,", "20 điểm", "50 điểm", "Báo" reads as a name). Word timings: reuse the 90-word merged-number timings from v5 (captions-v3.json / v5 manifest) minus the title offset (no title offset in v5).
- .srt: same 5 cues as v5 (sentence case, digits), byte-identical is fine.
- Trims: clip1 0.35–5.75s, clip2 0.10–6.75s, clip3 0–6.50s, clip4 0–6.50s, clip5 0.10–6.50s. Native voice, no dubbing, no laugh track. Sources: same 5 verified 1080p upscaled files in ~/workspace/browser_downloads/sess-2581902033/. ffmpeg concat filter, 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz. Total ~31.5s.

Verify before reporting: ffprobe duration vs trim sum (flag drift >0.1s), A/V drift, contact sheet 1fps confirming Boxed captions visible on every clip in SENTENCE CASE (spot-check "Báo", "15", "50"), title big and only 0–2s, My centered, both elbows in frame, sparkles gone, no black frames, head/tail trimmed. Report any failed check instead of calling it a pass.

Deliverables in ~/workspace/test-bao-cham-diem/delivery/: master-v6.mp4, master-v6.srt, manifest-v6.txt. Do not overwrite v1–v5. Originals untouched. Nothing published or scheduled without user approval.
