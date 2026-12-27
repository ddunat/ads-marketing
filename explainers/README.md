# Daily AU explainer videos

David, 17 Dec 2026: *"start making me videos, explainer videos for building
inspections in Australia. Keep the look, tone, feel of the brand ... refer to the
branding document ... an Australian English voice with a voiceover. Use Arcads ...
reference the relevant standard ... create videos on a daily basis for me to
approve on the desk."*

One video a day, drafted onto the **Draft Desk AU**
(`https://claude.ai/code/artifact/db7dc05b-ff42-4317-a975-21119c5553f2`, titled
"Draft Desk AU - Socials"). Nothing is published until David approves it there.
The desk-sweep Routines (:26, :41, :56) then release it to Instagram `dc_inspect`,
TikTok and YouTube.

Topics, their order, and which figures are cleared are in `topics-au.md`. A
topic with any figure marked `confirm` is **skipped** until David clears it.

## The look, from the brand guide

Brand guide: Drive, *Logos & Branding / Branding / DC Building Inspectors.pdf*.

- Colours: primary `#3483FA` (blue) and `#22C3FF` (cyan), `#FAFBFF` (white),
  `#1E1E24` (near-black ground), greys `#BCBFCC #9DA2B3 #6E7180`.
- Type: **Manrope**, ExtraBold for headings and captions. On-screen text in
  sentence case.
- Tagline on the end card: **Inspect Confidently, Build Fearlessly**.
- Voice: engaging and authoritative, friendly, a touch of humour, reassuring;
  breaks complex detail into simple insight. No selling, no hashtags, no CTA.
- Logo: **the brand guide's horizontal lockup** - "DC" with the magnifying-glass C
  and roof chevron, "Building Inspectors" to the right. On the dark end card it is
  white with the roof chevron in brand blue, as on the guide's dark pages. Arcads
  asset `e2bddfe9-7789-4c26-b6ed-928f74dae783`; file `explainers/brand/dc-logo-lockup-white-blue-roof.png`
  (made from Drive *Logo files / PNGs - SVGs / 4x / Asset 1 and Asset 3*).
  **Never** the old stacked mark (DC under a roof, "building inspectors"
  underneath, asset `58774318-...`): David, 27 Dec 2026, "you're using the old
  logo... it should be the updated logo, not the old." On the end card the logo is
  `width:860px; top:800px` - see `explainers/brand/endcard.html`.

## Fixed IDs

| | |
|---|---|
| Arcads brand (productId) | `4bdc3af2-9a92-40e0-a844-8fb35c64e3c4` (DC Building Inspectors) |
| Arcads project | `8d65e6aa-0a98-4391-a470-9b01cb9f4332` (DC AU explainer videos) |
| Voice | `fRIFksKSP4VhNfOhW2M4`, "Matthew", Australian, middle-aged male, calm |
| Logo asset | `e2bddfe9-7789-4c26-b6ed-928f74dae783` (brand-guide lockup; the old `58774318-...` is retired) |
| GoHighLevel AU sub-account | `YGgCKbEtY4u8fRX0Zvfo` |

## Recipe, one video

Work in a scratch directory. `NN-slug/` in this folder is the record of each
video: spec, caption, diagram HTML, `record.json`.

1. **Pick the topic.** First row in `topics-au.md` with status `todo` and no
   `confirm` figure.
2. **Script** (~95–110 words, about 40 s). Hook line that carries the risk; what
   the thing is; what the named standard asks for; what an inspector checks;
   a closing consequence line. Australian English, Australian trade terms. Spell
   standards out phonetically for the voice ("A S N Z S thirty-five hundred
   point three") and write them normally in captions ("AS/NZS 3500.3"). Only the
   figures cleared in `topics-au.md`. The scare is physics (water, salt,
   termites, soil), never a forecast about a real building.
3. **Voice-over**: `arcads_text_to_speech` with the voice above, brand, project.
4. **Illustration shots**: two `arcads_generate_video_seedance_25` calls, 9:16,
   720p, 6 s, `audioEnabled: false`. One hook shot of the subject, one inspector
   shot (face out of frame). Prompts end with "No text, no logos, no signage."
   They take 5–15 minutes; start them first.
5. **Diagram scenes**: write one HTML animation (1080×1920, `window.render(t)`)
   in the style of `01-box-gutters/diagrams.html`: eyebrow, heading, line diagram
   in blue/cyan on `#1E1E24`, labels **above y≈1350** (the captions sit below),
   then the end card (logo `{{image:0}}` at width 860, top 800, + tagline) as the last 3 s. Check frames
   locally with Playwright (`executable_path='/opt/pw-browsers/chromium'`),
   fix, then `arcads_html_to_video` once with `images: [logo asset id]`.
   Diagrams carry the standard and its figures; generated footage never does.
6. **Timing**: `arcads_transcribe` on the voice-over asset id with
   `mediaType: audio, format: words` returns every word's start and end, and
   is free within the daily transcription allowance (Hugging Face is blocked
   here, so no local Whisper; `silencedetect` alone mis-places sentences).
   Write the phrases with their start/end into `captions`, and lay the
   segments out on the voice's clock in `spec.json`.
   In the diagram HTML, set **every** element's opacity in **every** scene:
   Arcads renders frames in parallel, so anything left to carry over from an
   earlier scene can flicker on and off mid-scene.
7. **Assemble**: `python3 assemble.py spec.json out.mp4` (fonts from `fonts/`).
   Look at a contact sheet of the result before going further.
8. **Caption** for the post: line one answers the question people search, line
   two is the consequence, blank line, `profiles.AU.cta_line` (the website
   link, David 25 Dec 2026), blank line, `Melbourne.`. **No digits**: the release
   gate refuses figures in captions, and the standard is on screen anyway. Run
   `gates.review_caption(caption, profile=profiles.AU)` from the DC-Inspect-App
   pipeline.
9. **Draft in GoHighLevel**, from a DC-Inspect-App checkout (read-only is fine):
   export the AU values from `pipeline/.env.example` (`GHL_ACCOUNT_IDS_AU`,
   `GHL_USER_ID_AU`, `DRIVE_INBOX_FOLDER_ID_AU`, `DRIVE_QUARANTINE_FOLDER_ID_AU`,
   `GOOGLE_CREDENTIALS_FILE`), plus `DC_ACCOUNT=au DRIVE_SINGLE_FOLDER=true
   DRY_RUN=false GHL_TOKEN_AU=proxy-injected`. The real token is a network secret
   the proxy puts on requests to `services.leadconnectorhq.com`; the variable
   only has to be non-empty. Then `ghl.check_targets` (stop if anything is
   missing), `ghl.upload_media`, `ghl.create_draft`. Without `DRY_RUN=false` it
   silently dry-runs.
10. **Desk**: read the desk artifact, run `pipeline/update_desk.py --account au
    --add POST_ID::TITLE::CAPTION_FILE::PREVIEW::CDN` (preview from
    `dcreel.preview.make`). The page is titled "Draft Desk AU - Socials" and the
    script anchors on `<title>Draft Desk AU</title>`: swap the title on a copy,
    run, swap it back. Move the new card to the top of `drafts`, check
    `to_publish()`/`to_clear()` are unchanged, and republish to the same URL.
11. **Record**: add `NN-slug/` (spec, caption, diagram HTML, record.json), mark
    the topic `drafted YYYY-MM-DD` in `topics-au.md`, commit and push.

Cost per video is about 530 Arcads credits: two Seedance shots at 252 each,
voice-over about 16, diagrams 5.

## Desk publishing (from 23 Dec 2026)

The old `Artifact` tool is gone; the desk is now republished with the
claude-artifacts server: `get_artifact` (slug `db7dc05b-ff42-4317-a975-21119c5553f2`)
for the live version, `list_files`, then `publish_files` with
`files: [{as: index.html, path: <local file>}]` and `base_version`. The file must
start with `<!DOCTYPE html>`: wrap the desk fragment in a head with charset,
viewport, the `<title>Draft Desk AU - Socials</title>` and a `claude:search` meta.
If the live version differs from the last one published, read it first (it may carry
David's decisions). `update_desk.py` drops everything above the `<title>` line, so
put the doctype head back after running it, before publishing.
