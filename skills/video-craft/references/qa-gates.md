# Video QA Gates & Review Rubric

Use these checks to verify rendered videos objectively before shipping. Pair Tier 1 (deterministic measurements) with Tier 2 (human/vision-model inspection at two resolutions).

## 1. Pre-Cut Source Intake

Before editing or generating overlays, inspect every input asset:

- **Contact sheet coverage**: sample dense frames at head and tail (e.g., every 4 s in the first/last 20–30 s where pre-baked intros, lower thirds, or end cards hide) plus evenly spaced frames across the body. Stamp exact timestamps on each tile (640x360 per tile in a 3x3 grid works well).
- **Clip content matching**: sample at least 4 frames per B-roll clip (5%, 35%, 65%, 95%) plus speech transcript when audio exists. Match clips to the script by visual and spoken content, never by filename.
- **Waveform & spec check**: run `ffprobe` for codec, resolution, SAR/DAR, fps (watch for VFR), pixel format, color primaries/transfer/matrix/range, and audio channels/sample rate. Inspect waveform RMS, peak clipping, and silence intervals directly rather than trusting ASR timestamps.

## 2. Tier 1 — Deterministic Post-Render Checks

Run these on the **final encoded output** (not just intermediate PCM/PNG files):

1. **Container & stream integrity (`ffprobe`)**
   ```bash
   ffprobe -v error -select_streams v:0 -show_entries stream=width,height,sample_aspect_ratio,r_frame_rate,avg_frame_rate,nb_frames,color_space,color_primaries,color_transfer,color_range -of default=nw=1 final.mp4
   ```
   - Verify exact expected width, height, aspect ratio (`SAR 1:1` unless intentional), constant frame rate (`r_frame_rate == avg_frame_rate`), exact frame count, and pinned color tags (e.g., `bt709` / `tv`, never `unknown`).
2. **Post-encode loudness & true peak (`ffmpeg`)**
   ```bash
   ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null -
   ```
   - Verify integrated loudness matches target (typically `-16` to `-14 LUFS` for web) and **true peak `<= -1.0 dBTP`** after lossy encoding. If the encoder overshoots, tighten the pre-encode limiter and re-encode.
3. **Unexplained silence (`ffmpeg`)**
   ```bash
   ffmpeg -hide_banner -i final.mp4 -af silencedetect=noise=-45dB:d=0.6 -f null -
   ```
   - Flag any silence interval not deliberately motivated or already present in the source audio (cross-reference against raw audio so source dropouts are not misattributed to the renderer).
4. **Black or frozen frames (`ffmpeg`)**
   ```bash
   ffmpeg -hide_banner -i final.mp4 -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=-60dB:d=0.5" -f null -
   ```
   - Verify no unintended black flashes, dropped tails, or stalled plates.
5. **No silent upscaling, aspect stretch, or unintended speed hacks**
   - Static check on render scripts: forbid fixed-size `scale=` without aspect preservation, and ban unintended `atempo`/`setpts` retiming on dialogue or synced picture.
   - **Blowup detector**: plain sharpness or SSIM can miss bilinearly upscaled proxies. Compare radial spatial-frequency energy around 0.5 Nyquist (e.g., ratio of `0.30–0.40` to `0.50–0.60` Nyquist vs. source); a sharp high-frequency cliff flags an upscaled intermediate.
6. **Flat-area banding & boiling grain**
   - Whole-frame averages hide local posterization. Measure flat/smooth regions tile-by-tile (e.g., 256 px tiles across luma and chroma) and inspect 1:1 plain + 4x contrast-boosted crops of gradients, dark walls, and shadows.
7. **A/V sync & speech integrity**
   - Confirm lip/beat sync stays within `+/- 25 ms` across head, middle, and tail.
   - When speech is present, re-transcribe the finished mix and diff against the intended script/cut to catch clipped word endings, doubled phrases, or accidentally dropped lines.

## 3. Tier 2 — Two-Resolution Visual & Editorial Inspection

Never rely on scaled-down contact sheets alone:

- **Routine coverage (3x3 labeled contact sheets)**: check pacing, shot variety, framing consistency, continuity across cuts, and absence of unintended overlays.
- **Cut & transition boundaries**: inspect pre-cut, cut, and post-cut frames (plus transition midpoints) directly — periodic contact sheets miss single-frame flashes, mis-aligned wipes, and broken dissolves.
- **Critical details (1:1 full-resolution crops)**: inspect every title card, lower third, diegetic label, screen insert, alpha edge, transition seam, and dark gradient at native 1:1 pixels. Verify loaded fonts on rendered pixels (not just file paths) and check legibility at both mobile/proxy size and master resolution.
- **Four focused review lenses** (run cleanly separated passes so one issue does not blind you to another):
  1. **Look & optics**: color consistency across cuts, exposure, halation/grain unity, framing, zero banding or alpha halos.
  2. **Cuts & rhythm**: pre/post-cut frames and words, natural cadence, zero mid-breath or mid-phrase clips, justified transitions.
  3. **Text & graphics**: exact spelling, alignment with speech, legibility, zero double-stacked graphics or fallback fonts.
  4. **Sound & sync**: voice clarity, score balance around speech, ambient continuity, zero pops/clicks/dead gaps.
- **Deep-dive settle pass**: before spending a full re-render on an uncertain or severe finding, pull a consecutive frame strip (~15–25 frames around the moment), matching raw source frames side-by-side, and a 20 ms local audio envelope. Classify the root cause cleanly as **source defect**, **editorial defect**, or **render defect**. Fix only what belongs to your pipeline; surface unfixable source defects honestly.

## 4. Pairing with `hillclimb`

When iterating a high-stakes video with a multi-model reviewer council via `hillclimb`, define the review brief using:

- **Criteria (1–10 each)**:
  1. *World & Optical Cohesion* — unified lighting, color, lens character, brand/subject fidelity, and zero pasted-on slop.
  2. *Editorial Rhythm & Restraint* — purposeful pacing, beat-locked cuts, zero over-editing or redundant effects.
  3. *Typography & Composition* — framing, legibility at mobile and master resolution, optically integrated titles.
  4. *Audio Craft & Sync* — clean dialogue (when speech is present), phrased score/Foley, exact sync, zero jarring drops or unmotivated silence.
  5. *Technical Integrity* — native sharpness, clean alpha/gradients, clean stream specs.
- **Hard requirements (automatic `NOT YET` if violated)**:
  - All Tier 1 deterministic checks pass (specs, post-encode true peak `<= -1.0 dBTP`, zero unintended silence/black/freeze, zero upscaling/aspect stretch).
  - Zero default AI-slop tropes (generic dark rounded-box overlays, gratuitous sliding kinetic-text templates, frozen static overlay slabs, glowing SVG borders, flat 2D particles over 3D scenes, unmotivated silent cards, or bare sine-wave chimes).
  - Zero clipped words (when speech is present), spelling errors, or unresolved source/render sync drift.
- **Evidence packet for every review round**:
  - Timestamped 3x3 contact sheet(s) spanning the full cut.
  - 1:1 full-resolution crops of every title/text beat, key transition seam, and darkest gradient/flat area (plus 4x contrast-boosted crop if banding is plausible).
  - Tier 1 telemetry summary (`ffprobe` specs, `ebur128` LUFS/true peak, silence/black/freeze results, finished-mix transcript check).
