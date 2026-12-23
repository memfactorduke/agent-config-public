---
name: video-craft
description: Directs, edits, composites, and finishes high-caliber rendered videos across live footage, 2D motion, 3D worlds, generative media, or hybrids. Eliminates default AI video slop through pre-cut source inspection, audio-first choreography, specialist-tool orchestration, optical unity, and measured plus visual QA. Use when creating, editing, compositing, grading, or polishing any rendered video (documentaries, talking-head edits, product launches, explainers, promos, shorts, title sequences) — not interactive web or app UI animations.
---

# Video Craft

Default AI video work looks like slop: generic dark rounded-box overlays, gratuitous sliding kinetic-text templates, overlays that animate for half a second then sit frozen for ten, glowing SVG borders, fake CSS grain, flat 2D particles, reused static picture-in-picture stills, unmotivated silent cards, bare sine-wave chimes, lazily looped music beds, blind cutting from transcripts, upscaled proxies, and uninspected renders.

Treat every video as filmmaking and finishing engineering, regardless of medium. Resist the path of least resistance — one-script slide decks and CSS boxes pretending to be cinema — by reaching for real production craft (real 3D engines, bespoke plates and art, genuine optics, layered sound design) when the piece earns it, and practicing disciplined editorial restraint when simplicity hits harder. Build a coherent visual and sonic world, honor any existing brand or subject identity rather than replacing it with a generic theme, route each element to the right specialist tool, anchor every beat to a sample-locked timing spine, and prove the finished pixels and waveform before calling it done.

## 1. Look and listen before you plan

If the brief, audience, or angle is ambiguous, resolve it before production (pair with `grilling` when creative direction is unsettled). Inspect every source asset — and every newly captured screen recording or generated clip — directly before cutting; never trust filenames, numbering, or transcripts alone:

- **Visual intake**: generate timestamped contact sheets for every clip (dense at heads and tails where intros, outros, burned-in titles, and generative ramp-in glitches live; evenly spaced across the body) and inspect stills directly. Match assets to editorial intent by what is actually on screen and spoken.
- **Inventory what is already on the picture**: note existing grades, brand palettes, house typography, burned captions, lower thirds, or pre-edited graphics so you honor the existing visual identity, never double-stack overlays, and never blame your renderer for source artifacts.
- **Acoustic intake**: inspect speech, silence, breath, and noise directly from the waveform (not raw ASR timestamps, which drift by 50–300 ms and clip words). Check mic channel health, clipping, and clock drift across backup tracks.
- **Fail closed on specs**: verify resolution, constant frame rate (catch VFR and non-HiDPI screen captures early), color space/HDR tags, alpha channels, and asset existence. Never silently fabricate missing media, upscale low-res renders/proxies to claim master resolution, or silently stretch lower-res archival sources (frame and treat archival material intentionally).

Done when every source, capture, and generated clip is visually and acoustically mapped, technical specs are verified, and existing on-picture elements are recorded.

## 2. Direct the world and pick the pipeline

Choose the toolchain and visual language that serve the piece — never force 3D onto a sharp editorial essay, or crude CSS cards onto a physical story:

| Medium | Specialist tools | Primary craft lever | Avoid |
|---|---|---|---|
| Live-action / documentary / interview | Non-destructive NLE/FFmpeg, waveform-guided cuts, real color LUTs | Editorial restraint, natural cadence, acoustic join hygiene | Choppy jump-cut over-editing; cutting mid-breath or mid-argument |
| 2D editorial / explainer / product film | Vector/canvas renderer, HiDPI CFR screen capture, supersampled type | Layout hierarchy, negative space, purposeful pacing, real product capture | Generic dark box cards, gratuitous kinetic text, frozen overlay slabs |
| World-built 3D / title sequence | Real 3D engine (procedural or modeled scenes, filmic tone mapping, DoF) + compositor | Physical light, real depth, diegetic typography, camera-solved tracking | Faking 3D depth or film grain in CSS/SVG; flat 2D particles over 3D |
| Generative / archival / hybrid | Specialist asset generators + deterministic sample-locked compositor | Optical unity (shared color, halation, grain, framing) across mixed sources | Unmatched color spaces, inconsistent lenses, generative gibberish text |

Follow three architectural rules regardless of medium:

- **Separate specialist creation from assembly**: build physical worlds, footage, illustrations, and sound in specialist tools rather than faking them with crude CSS/SVG; use the compositor for sample-locked assembly, intentional 2D graphic craft, optical integration, and motivated transitions.
- **Separate creative judgment from arithmetic**: you own story, structure, taste, and visual choreography; deterministic scripts handle frame-grid math, margins, tracking transforms, overlay timing, and exact patches.
- **Practice editorial restraint**: map the full structure before making a single cut. Protect natural pauses and clean hard cuts; delete any transition or effect that competes with the beat.

For illustrative techniques across mediums (patterns, not mandatory templates), read [references/craft-patterns.md](references/craft-patterns.md).

Done when a beat-level plan is locked to one master timeline, with pipeline, visual language, and sound world chosen.

## 3. Lock the audio spine first

Audio carries rhythm and continuity. Lock the editorial timing spine before assembling final picture:

- **One master clock**: run unbroken dialogue, narration, or musical rhythm on a single sample-locked timeline so every visual return and cutaway stays dead-on in sync.
- **Choreograph to exact beats**: time cuts, lighting cues, reveals, and text to exact spoken words or musical hits. Never cut mid-phrase or leave an empty tail; adjust cut handles, pick a longer shot, or (for MOS/3D plates) gently retime the plate and attached tracks rather than chopping speech.
- **Prep dialogue or music early**: clean voice (high-pass, room resonance cleanup, gentle compression, consistent target loudness) or lock the musical cut up front, leaving picture-synced Foley, phrased score automation, and final limiting for picture lock.

Done when the timing spine (cleaned voice or music grid plus word/beat map) is locked to exact frame boundaries.

## 4. Build, finish, and unify

- **Dual-tier proofs when heavy**: when full-resolution renders are heavy (3D, complex compositing, long 4K timelines), drive a fast proxy screening cut (plus isolated proofs for tricky transitions or titles) from the exact same timeline and math as the native master.
- **One optical universe**: unify camera, 3D, screen capture, and archival plates under explicit color tagging (e.g., Rec.709 TV range), coherent contrast/tone mapping, and consistent lens character. Render every original plate natively — never render small and upscale to master resolution.
- **Typography and geometry hygiene**: bundle fonts explicitly, verify loaded fonts **on 1:1 rendered pixels** (not just file paths), respect title-safe margins for the target aspect ratio, and integrate titles into the visual world rather than floating generic boxes. Check legibility at both mobile/proxy and full master resolution.
- **Finish sound against picture lock**: automate real score (composed sample-instrument stems or licensed music) dynamically around phrasing instead of looping a flat bed, ground visuals with subtle spatial ambience or Foley (never unmotivated dead silence or bare sine-wave chimes), and master loudness/true peak against the locked cut.
- **Resilient rendering**: render heavy sequences in resumable batches or cached pieces with atomic file writes and exact frame-count assertions.

Done when the native-resolution master and finished mix render deterministically with zero proxy leaks, missing assets, or silent fallbacks.

## 5. Verify by measurement and by eye

Never ship or publish an uninspected render — or a draft that has not cleared the bar — and never judge image quality from thumbnails alone. See [references/qa-gates.md](references/qa-gates.md) for concrete commands and thresholds.

- **Tier 1 — Deterministic checks**: verify container, constant frame rate, pinned color tags, exact frame count, zero black/frozen frames, zero aspect stretch or unintended speed shifts, no soft upscaling/blowup, unexplained silence, A/V sync, and post-encode loudness and true peak (measured *after* final lossy encode, ceiling `<= -1.0 dBTP`). Re-transcribe finished speech (when present) to catch clipped, doubled, or dropped words.
- **Tier 2 — Two-resolution visual and editorial review**: inspect timestamped contact sheets for coverage and pacing, **pre/cut/post boundary frames** (plus transition midpoints) for seam glitches, and **1:1 full-resolution crops** for typography, alpha edges, and flat-area banding.
- **Attribute before fixing**: for any ambiguous defect, inspect consecutive frames alongside the matching source frames and local audio profile to separate **source defect**, **editorial defect**, and **render defect**. Never spin repair loops on a defect baked into the source.
- **Iterate cleanly**: review picture/look, cuts/pacing, text/graphics, and sound as distinct lenses — or pair with `hillclimb` using the criteria and evidence packet in [references/qa-gates.md](references/qa-gates.md) for high-bar iteration. Apply **targeted patches** rather than regenerating untouched sections, and always **keep the best verified cut** rather than blindly shipping the latest.

Done when every deterministic gate passes, visual and editorial reviews have zero unresolved blockers, and the best verified master is selected.

## 6. Ship with proof

Hand back the finished video using `proof` (labeled contact sheet, duration, resolution/fps/color metadata, and post-encode loudness/true-peak output), plus 1:1 detail crops for critical titles, overlays, or transitions.

## Guardrails

- Never ship default AI-slop tropes: generic dark rounded-box overlays, gratuitous sliding kinetic-text templates, frozen static overlay slabs, glowing SVG borders, fake CSS grain, flat 2D particles over dimensional scenes, reused static PiP stills, unmotivated silent cards, bare sine-wave chimes, or flat looped music beds.
- Never abandon an existing brand or subject's real palette, typography, and graphic language for an unrelated generic template.
- Never aspect-stretch footage, silently speed-retime dialogue or picture without explicit intent, or upscale a low-resolution render/proxy to claim master resolution.
- Never cut on raw ASR timestamps alone or trust filenames over visual and waveform inspection.
- Never blame or loop-fix the renderer for an artifact already present in the source; check against the source first.
- Never fabricate missing assets, ignore silent font/color-space/alpha fallbacks, or publish a draft before it clears verification.
- Treat every technique in `references/` as a craft pattern to choose from — never a rigid template to force onto every video.
