<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="300">
</picture>

# How the example was made

**From a 63 KB theory guide and a silent 17-second ad to a reusable AI skill — a summary of the real working session.**

[← Back to README](../../README.md) · [العربية](../i18n/ar/guides/how-we-built-it.md)
</div>

---

## The result in numbers

| | |
|---|---|
| Source | 17.48 s · 1276×718 · 30 fps product ad, no useful audio ([`source_silent.mp4`](../../examples/clyro/source_silent.mp4)) |
| Result | [`result_v2_with_sound.mp4`](../../examples/clyro/result_v2_with_sound.mp4) — video stream copied untouched, new audio |
| Events | 110 sound events (≈ 75 main layer + 35 depth layer), one tonal key, one pad bed |
| Loudness | −16.5 LUFS integrated · LRA ≈ 6 LU · true-peak −1.7 dBFS |
| Sync | audio transients land within ±50 ms of the measured motion peaks (locks after typing are deliberately later) |
| Render time | ≈ 3 seconds on a laptop CPU |

## The journey in seven steps

### 1 · Start from theory, not presets
The session began with a long sound-design guide ([`resolui/references/sound-design-guide-ar.md`](../../resolui/references/sound-design-guide-ar.md))
and one instruction: *understand the idea, then research more around what this guide teaches.* Extra research added
three things that shaped everything later: the **"design the sound from the motion"** principles from Apple's *Designing Sound*
talk (sparse, soft, tied to the interaction), **frame-based audio timing** as done in Remotion, and **loudness practice** for
short video (−14…−16 LUFS, true-peak ≤ −1 dBFS; a convention, not a rule).

### 2 · Get the metaphor, not the specs
The user did not describe frequencies. They said, in effect: *understand the brand first, then make very soft, comfortable,
2026-style sounds — smooth, overlapping, "as if you are turning a new, mechanically perfect gear, with a light soft sound."*
That single sentence became the design brief and the origin of the **interview step** in the skill: people describe sound by
*objects and feelings*, so the AI must ask for the object.

### 3 · Read the video like a score
Without hearing anything, the AI built a "score" of the picture:
1. contact sheets every 0.5 s to understand the story (a store that builds itself → "hire a developer" → "seven apps" → prompt → transfer → logo);
2. **per-frame motion energy** to find exact moments (a hard cut is ~100, an element landing ~10, a text swap ~3);
3. zoom montages (10 frames around one second) to settle ambiguous moments — e.g. a blue pill that *grows into* the screen, not a cut.

Identity read from the frames: cream + electric blue, rounded grotesk type, a friendly cloud mascot, glassy UI cards → *friendly, modern, calm*.

### 4 · Design a small sound language
One key (D-major pentatonic) so any overlap is consonant, and one grammar:

| Picture | Sound |
|---|---|
| element appears | soft pop + wooden detent + tiny glass sparkle |
| typed word | quiet key-ticks → a rising "lock" click (one scale step higher per word) |
| full-screen transition | rising air whoosh → reversed chord that *ends* on the cut → pillow thump |
| 0→100 % loader | ratchet that speeds up exactly like the percentage counter |
| logo | decelerating ratchet → **lock** on the reveal frame → warm Dadd9 chord |
| the "old way" (invoice) | lower, drier, paper rustle — contrast makes the solution brighter |
| glue | a pad bed that changes chord per section and swells on transitions |

### 5 · Render → measure → fix
Everything is synthesized with NumPy/SciPy (no samples, no licensing). The first render sounded fine on paper and failed
the measurements — which is why verification is part of the skill:

| Finding | Fix |
|---|---|
| reverb was *louder than the dry sound* (−20 vs −33 dB RMS) → muddy | wet scaled to ≈ −8 dB |
| the 7-plink "seven apps" moment jumped +9 dB | each plink −3 dB, chord −2 dB |
| pad at −47 dBFS was inaudible | raised to −23 dB below events |
| limiter engaged > 2 dB | lowered the loudest events instead of leaning on the limiter |

Final master: gain to −16.5 LUFS, limiter at −1.5 dBFS, 24-bit/48 kHz WAV, AAC 256k muxed with the untouched video stream.

![Spectrogram of the final mix with motion peaks](../../assets/media/qa-spectrogram.png)

### 6 · One sentence of feedback made v2
The user's reaction to v1 was *"excellent"* plus a precise request: *add small soft sounds, different from the slightly high
tone, that change the depth.* → a **depth layer** (warm low `tock`s, `bloom`s and pulses ≥ 90 Hz) under the key moments:
pill pop, each typed word's lock, the mascot rise, the Shopify snap, the loader heartbeat, the logo lock.
Band balance moved from −6.3 → −4.4 dB in the 80–300 Hz band with highs slightly lower — warmer, not louder.

### 7 · Turn it into a product
The one-off script became an **event-sheet engine**: `events.json` (what happens when) + a **palette** (what the brand
sounds like) → render. Then the guide, the interview questions, identity recipes and an operating manual were written so
another AI can repeat the process on *any* silent video. Finally the project got its identity: **Resolui** — two hollow notes
(*Re*, *Sol*) waiting and one solid note (*Do*) that has settled, the feeling the skill creates for a video.

## What to copy from this session

1. **Ask for a metaphor**, not parameters.
2. **Look first**: motion peaks + frames before any sound.
3. **One key, one grammar**, small number of voices, soft attacks.
4. **Measure everything** (LUFS, spectrum, onset offsets) — never deliver unmeasured audio.
5. **Iterate with one concrete sentence** ("more depth", "softer highs") and keep versions.

### Prompt template that reproduced this workflow
> *Here is a silent video and our sound-design guide. First understand the brand identity from the frames. Then design
> soft, comfortable, current sound — smooth and overlapping — like **[your metaphor]**. Sync it to the motion, master it to
> −16.5 LUFS and give me the video with sound plus the WAV.*
