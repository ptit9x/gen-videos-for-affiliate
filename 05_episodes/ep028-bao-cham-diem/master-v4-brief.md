# Master v4 brief — "Báo chấm điểm trai" test (user feedback 2026-12-10 22:26 +07)

User: "crop lại giữ khuỷu tay phải nữa" — re-crop to keep the elbow that v3 clipped at the right edge (her left elbow, viewer-right side; v3 report: "her left elbow (viewer right) is clipped at the right edge in some frames; her right elbow stays in").

Known conflict to measure first, do NOT guess:
- v3 symmetric crop 600:1067:240:350 (right edge x=840) removed all sparkles (leftmost sparkle extent x=856).
- The clipped elbow extends beyond x=840, so a crop wide enough to keep it will also include the sparkle zone (x≥856, lower-right on sofa/wall).
- Measure on the 2K files: elbow x-extent (per clip, worst frame) and sparkle x/y extents. If a crop exists that keeps BOTH elbows AND excludes all sparkles, use it (symmetric if possible).
- If not, use a wider crop that keeps both elbows, then remove the sparkles with TARGETED delogo/inpaint ONLY on the sparkle boxes (plain sofa/wall background — NOT on the dog or on My). Verify visually at full res: if delogo leaves a streak/blur/smear, report it and stop — do not present a worse master. Note the 2026-12-06 repo lesson (delogo on dog fur left worse streaks) — that is why this is background-only, with visual proof required.

Keep everything else from v3: title overlay "Báo chấm điểm trai" above My's head 0–2s only (no dark card), digit captions + SRT (exact lines in master-v3-brief.md), same trims (clip1 0.35–5.75s, clip2 0.10–6.75s, clip3 0–6.50s, clip4 0–6.50s, clip5 0.10–6.50s), native voice, no dubbing, no laugh track. Sources: same 5 verified 1080p upscaled files in ~/workspace/browser_downloads/sess-2581902033/.
Deliverables in ~/workspace/test-bao-cham-diem/delivery/: master-v4.mp4, master-v4.srt, manifest-v4.txt. Do not overwrite v1/v2/v3. Nothing published/scheduled without user approval.
