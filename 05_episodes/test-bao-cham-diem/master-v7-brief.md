# Master v7 brief — "Báo chấm điểm trai" test (user feedback 2026-12-11 09:57 +07)

User: "Không điểm chuyển thành 0 điểm" — in the clip 5 line, change the caption text "Không điểm" to "0 điểm" (zero points, digits rule). Spoken audio stays as-is (she says "Không điểm"); this is a CAPTION/SRT text change only.

New clip 5 line (on-screen Boxed + .srt cue 5):
"4, nó bảo chó ăn gì cũng được, rồi ăn hết gân bò. 0 điểm, bênh thì nộp CV trước."

Keep EVERYTHING else from v6 identical: crop 680:1208:220:240 (My centered), title "Báo chấm điểm trai" 92px top-centre t<2s only (lt(t,2)), Boxed captions sentence case + digits (textTransform 'none' in remotion/src/styles/Boxed.tsx — already fixed in v6, do NOT revert), trims clip1 0.35–5.75s / clip2 0.10–6.75s / clip3 0–6.50s / clip4 0–6.50s / clip5 0.10–6.50s, native voice, no dubbing, no laugh track. Sources: same 5 verified 1080p upscaled files in ~/workspace/browser_downloads/sess-2581902033/.

Implementation: update the caption word token "Không" → "0" in the caption JSON (keep the same word timing span), re-render Boxed captions, re-mux audio from the v6 nocap master. The other 4 cues are byte-identical to v6.

Verify before reporting: contact sheet / spot frame in clip 5 confirming the Boxed page shows "0 điểm" (not "Không điểm"), all other captions unchanged, ffprobe duration ~31.5s, title only 0–2s, My centered, both elbows in frame, sparkles gone. Report any failed check instead of calling it a pass.

Deliverables in ~/workspace/test-bao-cham-diem/delivery/: master-v7.mp4, master-v7.srt, manifest-v7.txt. Do not overwrite v1–v6. Originals untouched. Nothing published or scheduled without user approval.
