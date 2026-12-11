# Master v3 brief — "Báo chấm điểm trai" test (user feedback 2026-12-10 21:42 +07)

Three changes vs master v2:
1. TITLE — NO separate 2s title card. Instead, burn the text "Báo chấm điểm trai" as an overlay ON the video, above ThaoMy's head (top-center of frame), visible for 1–2s only at the very start (use 2s), then gone. No dark card, no extra 2s segment. Total duration back to ~31.5s.
2. CAPTIONS USE DIGITS for every number (user: "chỗ nào số thì là số, ví dụ 50 điểm thay vì Năm mươi điểm"). Update BOTH the on-screen Boxed captions and the .srt to match:
   1. "Bạn trai tôi bị chó sa thải sau 15 phút phỏng vấn. Có biên bản hẳn hoi."
   2. "1, đến muộn 20 phút, bảo đường tắc. Báo check map, đường thoáng, trừ 20 điểm nói dối."
   3. "2, ngồi chỗ của Báo, uống nước bằng bát của Báo, còn chê nhạt. Trừ 30 điểm."
   4. "3, gọi Báo là con chó này, không gọi sếp. Trừ 50 điểm, còn âm điểm thái độ."
   5. "4, nó bảo chó ăn gì cũng được, rồi ăn hết gân bò. Không điểm, bênh thì nộp CV trước."
   (Spoken audio still says the words — captions/SRT use digits only.)
3. CROP SYMMETRIC — crop evenly from BOTH left and right, do NOT cut only the right side. Sparkles must still be fully removed: leftmost sparkle extent measured x=856 on the 2K files, so the crop's right edge must be ≤856 (v2 used right edge 840). Symmetric means left cut = right cut. E.g. right edge 840 → left cut 240, width 600, height 1067 (9:16), top 0. Verify My's face/torso and Bao's head stay in frame; Bao's hind paws and dress hem may be cut (already approved). Warn in the manifest that the symmetric crop upscales ~1.8x so the image is softer than v2 — user asked for it anyway.

Sources: same 5 verified 1080p upscaled files in ~/workspace/browser_downloads/sess-2581902033/ (see master-v2-brief.md). Same trims as v2 (clip1 0.35–5.75s, clip2 0.10–6.75s, clip3 0–6.50s, clip4 0–6.50s, clip5 0.10–6.50s), same Remotion Boxed captions, native voice, no dubbing, no laugh track. Title overlay may be ffmpeg drawtext on the final master (t 0–2s) or a Remotion overlay — whichever is reliable, state which.
Deliverables in ~/workspace/test-bao-cham-diem/delivery/: master-v3.mp4, master-v3.srt, manifest-v3.txt. Do not overwrite v1/v2. Nothing published/scheduled without user approval.
