# EP003 Part 03 — Luna review draft

## Source and changes
- Part 02 approved by Luna per user. Part 03 source `scenes_part03.json` and five missing images restored from the supplied original agent ZIP, whose MD5 is 4f8e752f63b2481fdbe97a59f5aa305c. Original V4 is locked; range 110.9–177.8 s (66.9 s).
- Card placement moved to edges and text centered/sized to preserve space, with the original template/logo/colours unchanged. Text reveal times adjusted using the supplied word alignment. Scene 06 split into intro and count: at local 32.26 s, as narrator says 70, 70 and the strip «سفينة برًا تقريبًا» appear together; original counter would otherwise count up early and finish late. The strip wording adds the spoken approximation. The existing storyboard captions are otherwise retained.
- Timeline 0–7.1 cannon; 7.1–13 few shots; 13–18.4 repair; 18.4–22.6 wall; 22.6–28 chain; 28–35.1 ships; 35.1–39.8 route; 39.8–44.4 harbour; 44.4–49.6 date/attack; 49.6–58.4 Giustiniani; 58.4–66.9 breach. Some original scenes exceed check.py's six-second threshold (7.1, 8.8, 8.5 s); shot durations follow supplied storyboard, not a successful check.py run. No asset licensing manifest is available for check.py, so no OK claimed.
- Original build recipe in BUILD_AUDIO.sh uses V4 and music with sidechain; the 63.33s music source loops at approximately local 63.33 s in this 66.9s part. Loop seam needs listening. No effects added. Neither audio nor motion was reviewed by the agent; timing derives from word alignment rather than listening. Final encoded stills sampled in `final_frames_sheet.jpg`; do not infer that all transition frames are clear.

## QC
- `missing videos (fallback used): []` (full build; no configured videos).
- ffmpeg -xerror full decode succeeded; H.264 1920×1080/24 and AAC 48kHz mono. Container duration 66.9167s (1606 frames; ~16.7ms more than requested 66.9s due frame quantization). V4 slice remains 66.9s with output audio padded.
- Post-AAC measured −14.17 LUFS, −1.52 dBTP, LRA 2.70 LU. SHA256 `7c261aa7807590441d52a3fa08cdca0644bc62e5020218fc14dbc07d83a24b39`.
- Drive https://drive.google.com/file/d/1ia16YO-10a5HA5BP8vWGYVl1X-6oT38k/view anyone-with-link reader confirmed; connected-account download matched SHA256. Independent anonymous fetch HTTP 422; anonymous playback unconfirmed. Full MP4 stored locally/Drive, not committed; code/config, audio, frames and source images committed.

## Asset and editorial caveats for Luna
All intended images opened and visually inspected as a contact sheet. `gen_s2_cannon` depicts a distant landscape, not an identifiable cannon; `gen_s2_ships_land` depicts an open book, not ships; `gen_s2_chain` depicts a corridor, not a chain; `gen_s0_dawn` shows a chain; `gen_s2_assault` shows an hourglass landscape rather than an assault; `gen_s1_defenders` shows an object and candle, not defenders. These are the package's specified images used as illustrative imagery, not proof of their subjects. Please review whether they are acceptable; no assertion that they are historical photographs. «سقط قائد الدفاع» is original storyboard wording; narration says he was wounded, so ambiguity also requires Luna's review.

All `gen_*` images have unverified commercial rights; `commons_armoury`, `commons_chain`, and `commons_genoa` require licence/attribution verification; the remaining supplied images require provenance/licence verification. Part 04 blocked pending Luna's approval. No publication pending rights and explicit approval.
