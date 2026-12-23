# Craft Patterns Across Mediums

> **Patterns, not mandatory templates.** Borrow the techniques that serve the piece you are making and ignore the rest. A clean two-shot documentary does not need 3D tracking; a minimal typographic launch film does not need halation.

## 1. Live-Action & Editorial Craft

For interviews, documentaries, essays, and presenter-led videos:

- **Map before cutting**: classify every second of raw footage (usable content, retakes, false starts, off-air direction, dead air) with zero gaps or overlaps before emitting a single cut. Run a fresh second pass across boundaries to catch multi-sentence retakes.
- **Cut on waveforms, not ASR**: automatic speech timestamps drift by 50–320 ms and clip consonants. Measure speech, pause, breath, and click boundaries directly from the waveform at ~5 ms resolution.
- **Editorial restraint**: leave natural delivery pauses, breathing room, and complete arguments intact. Do not trim mid-sentence self-corrections that will sound audibly spliced, and do not add jump cuts merely to manufacture artificial energy.
- **Eye-line-anchored framing**: if applying subtle slow push-ins or punch-ins on a speaker (e.g., `1.00x–1.14x` within native resolution headroom), anchor the transform origin on the speaker's eye line rather than frame center so headroom stays steady.
- **Backup audio alignment**: when camera audio drops or clips, select the clean safety channel or align backup recordings using bounded clock-drift correction (e.g., `<= 200 ppm`) so alignment never turns into an audible speed change.

## 2. Hybrid 3D / Live-Action + Deterministic Compositor

For world-built shorts, title sequences, and high-craft brand films combining 3D renders or real footage with precision compositing:

- **Procedural 3D worlds in code**: when bespoke physical sets, objects, or title environments elevate the piece, build and animate them headlessly in a real 3D engine (e.g., procedural Blender Python `bpy` with path-traced Cycles, denoising, AgX filmic tone mapping, and animated depth of field) rather than faking depth in CSS/SVG or pasting generic stock clips.
- **Camera-solved 3D-to-2D tracking bridge**: export per-frame 2D screen-space anchor coordinates (camera-projected world points or solved tracker JSON) from the 3D render. Let the compositor draw resolution-independent optics (screen-blended atmospheric wisps, lens glints, opposite-quadrant ghosts, projective 4-corner `matrix3d` screen inserts) locked pixel-for-pixel to the moving camera.
- **Matched-projection handoffs**: match exact screen coordinates of a key hero element across the cut boundary (e.g., from a live sign or screen into a 3D set or full-frame return) so transitions feel physically continuous rather than pasted on.
- **Physical motion curves**: favor physically motivated easing over default cubic-beziers — logarithmic distance pullbacks for macro-to-wide reveals, damped harmonic overshoot for mechanical pop-ups, friction deceleration for sliding objects, and motivated incandescent/practical flicker rather than linear opacity fades.
- **Motivated wipes — and knowing when to delete them**: foreground bokeh sweeps or brief off-axis optical flares can bridge disparate worlds, but delete any transition that obscures or competes with a clean picture cut.

## 3. 2D Editorial, Explainers & Product Films

For SaaS launches, visual essays, data stories, and typographic motion:

- **Lead with real artifacts**: anchor the frame around crisp, native-resolution product captures, documents, diagrams, or tactile photographic/paper texture plates rather than abstract floating UI boxes, decorative icons, or fake CSS noise.
- **Screen-capture hygiene**: record software demos at constant frame rate (CFR) and HiDPI native resolution, framed or zoomed to comfortable reading density — never cramming a tiny full-desktop recording into the frame.
- **Supersampled typography**: render moving or scaled type cleanly (e.g., 4x supersampling with sub-pixel layout metrics) to eliminate cumulative glyph-rounding jitter, blurry stems, and ragged anti-aliasing.
- **Hierarchy over busyness**: give one clear focal point per beat. Use generous negative space, decisive typographic scale, and intentional holds so viewers actually read and absorb before the next beat arrives.
- **Sharp rhythm**: alternate sustained visual beats with decisive hard cuts aligned to narration or musical downbeats. Avoid putting every word on its own springy slide-in animation.

## 4. Optical Unity & Asset Hygiene

When combining multiple cameras, 3D renders, screen captures, or archival footage:

- **Pin color space explicitly**: tag and convert every intermediate and final render to a known standard (typically `bt709` primaries/transfer/matrix, TV range) so players and compositors never shift gamma or clip blacks.
- **Unified filmic finish**: match dynamic range and contrast across disparate plates using filmic tone mapping (e.g., AgX in 3D, tetrahedral 3D LUTs on camera/archival plates). When a filmic look serves the piece, apply subtle dual-radius halation (tight core + wide soft bloom) and a gentle shared lens vignette across *all* sources so nothing looks pasted in.
- **Diegetic and clean geometry**: where titles live inside a physical or 3D space, light them with the scene rather than compositing flat text on top. Before extruding complex or script fonts in 3D, boolean-union overlapping glyphs and smooth sharp miters into rounded bevel paths so geometry never spikes.
- **Archival & generative hygiene**: frame legitimately lower-resolution archival footage intentionally (purposeful framing, border, or honest archival texture) instead of silently stretching it. For generative clips, cull morphing, jitter, or ramp-in artifacts at heads/tails, normalize mixed frame rates cleanly before assembly, and never rely on generative video models for readable text — composite verified typography instead.
- **Preserve alpha channels explicitly**: verify transparency on every overlay asset. When decoding WebM with alpha in FFmpeg, pass `-c:v libvpx-vp9` *before* `-i` (or pre-bake RGBA PNG sequences) so alpha is not silently stripped to black.

## 5. Broadcast Audio & Spatial Sound Design

- **Voice chain**: pick the cleanest mic channel by RMS/clipping check -> high-pass around 80–90 Hz -> notch room bloom/mud surgically -> light presence lift only if dull -> gentle soft-knee compression -> level dialogue consistently (typically `-16` to `-14 LUFS` for web/broadcast delivery).
- **Real score & phrased automation**: use genuine music (licensed tracks or bespoke MIDI scores rendered through real sample instruments / SFZ stems into mixable stems — never bare sine waves or short stings looped endlessly) and shape volume with multi-point curves around spoken phrases, dips, and emotional swells instead of flat static ducking.
- **Spatialized Foley and ambience**: ground visual motion (transitions, objects, environments) with subtle stereo-panned Foley and continuous room tone. Convolve added elements through a shared room impulse response (IR) so they sit in the same acoustic space as the picture.
- **True-peak mastering**: finish with a stereo-linked look-ahead peak limiter, then re-measure integrated loudness and true peak *after* final AAC/lossy encoding (codec overshoot can push `-1.5 dBFS` PCM past `-1.0 dBTP`; tighten the limiter if needed).

## 6. Resilient Dual-Tier Builds

- **Shared timeline, two resolutions**: toggle proxy vs. master assets via a single parameter on one timeline component so screening cuts (720p/1080p) and native 4K masters stay frame-identical. Build minimal isolated harnesses to iterate on single transitions or title cards in seconds.
- **Incremental and atomic rendering**: split long timelines at shot/overlay boundaries with content-hash caching (adding temporal run-in frames before mid-shot splits if using temporal denoisers). For heavy 3D/compositor frames, render in resumable batches writing to temporary paths and atomically renaming on completion, followed by an exact `ffprobe` frame-count gate.
