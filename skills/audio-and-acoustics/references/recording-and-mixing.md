# Recording and mixing

Read this for recording music or voice and turning it into a finished file: gain, choosing and
placing microphones, stereo pairs, phantom power, compression, equalizing, reverb, monitoring level,
mastering for streaming, stems, session files and backups, and what automatic mastering and stem
splitters do.

`digital-audio` holds dBFS, true peak, dither, loudness meters and null tests,
`loudspeakers-and-microphones` data sheets, balanced lines and hum, `room-acoustics` the room,
`live-sound` feedback and stage work, `sound-for-video-and-podcasts` platform targets and dialog,
`music-and-recordings` listening tests, and `noise-control` hearing at work. It builds on
`acoustics` (decibels, distance), `digital-audio`, `hearing-and-perception` (masking, loudness) and
`loudspeakers-and-microphones`, and on `circuits-and-motors` for source resistance.

**Hearing doesn't come back.** Keep mixes at a level you can talk over. A tingle from a microphone,
guitar or rack means a faulty earth: stop, touch nothing else, and get an electrician.

## Rules

### Getting it in

1. **Set gain for the loudest moment, not the average.** At 24 bits, peaks near −12 dBFS and an
   average near −20 lose nothing. People play louder on the take.
2. **Find the first stage that clips.** A 32-bit float recorder can't clip its file, but the
   microphone and preamp before it can. A microphone rated 130 dB SPL (sound pressure level)
   distorts at a 140 dB drum whatever the recorder. Use its own pad, a tougher one, or distance.
3. **Move the microphone before touching the equalizer.** Closer means drier, with more bass from
   any directional type. Halving the distance gains up to 6 dB on the room and the preamp's hiss
   alike.
4. **Choose by pattern and room first, then by type.** In a poor room take a directional microphone,
   close. In a good one an omni has no proximity boost and less pop noise. Point the null at what
   you don't want. A figure-of-eight's sides are often its best.

### Several microphones

5. **3:1 is about level at equal gain.** The spill microphone, three times as far from the source as
   the main one, hears it 9.5 dB down. DPA states it that way, given equal gain and sensitivity
   (fact `rec-three`). Shure measures from the first microphone instead (fact `rec-shure`), which
   puts the second at two to four times the source distance, so 6 to 12 dB down. It limits comb
   filtering (rows of notches from a delayed copy). It doesn't end it, and turning the far one up
   undoes it.
6. **Align by delay, flip by polarity, and know which you need.** A polarity switch fixes a reversed
   wire, or the back of a drum. A distance needs time: delay the near channel by meters/343 seconds.
   Judge by the low end in mono.
7. **Pick a stereo pair by what mono does to it.**

| Pair | Makes width from | In mono | Stops working when |
|---|---|---|---|
| Coincident, X-Y | Level | Safe | You want space |
| Mid-side | Level, set later | The side cancels fully | Side carries something mono needs |
| Near-coincident, ORTF (17 cm, 110°) | Level and time | Mild combing from 1 to 2 kHz, by angle | You need exact mono |
| Spaced omnis | Time | Deep, moving notches | It's folded to mono, or the center thins |

### Phantom power

8. **P48 is 48 V behind two 6.8 kΩ resistors,** 3.4 kΩ in all. A microphone drawing 4 mA gets 34 V,
   and one drawing 10 mA gets 14. A hungry one on a weak supply may work and clip early.
9. **Turn it off before connecting, disconnecting or patching a ribbon.** Correctly wired, 48 V sits
   equally on both sides and no current flows. A miswired cable, or a jack plug touching one contact
   first, sends a pulse through the ribbon. Royer advises it even for its own, which phantom rarely
   harms (fact `rec-swap`). Mute, turn 48 V off, wait a minute, patch, then turn on the rest. An
   active ribbon needs it: read its manual.

### Mixing

10. **Judge every change at matched loudness.** Louder seems better by itself.
    `music-and-recordings` says how closely.
11. **Balance first.** Faders first, in mono, quietly, then panning and processing. If a part needs
    six bands, suspect the take.
12. **An attack time isn't a delay before it acts.** Gain starts moving at once. In a simple
    compressor, one attack time brings 63% of the change. Makers define it differently, so 10 ms on
    two boxes isn't one setting. Release shorter than about one bass cycle distorts: 25 ms at 40 Hz.
13. **Set threshold last.** Pick ratio and times for the job (level a voice, or shape a hit), then
    lower the threshold until you hear it, match level and back off.
14. **Parallel paths must arrive together.** A compressed copy 64 samples late at 48 kHz notches at
    375, 1,125, 1,875 Hz. To test, set it to do nothing and flip its polarity: aligned, it nulls.
15. **Filter the reverb, not the dry sound.** To start, cut its return below 200 Hz and above 7 kHz,
    and delay it 20 to 40 ms to keep words clear.
16. **Calibrate monitoring and stop turning it up.** EBU Tech 3276 sets 85 − 10 log n dB(A), so 82
    for each of two speakers (fact `rec-level`), on its own test noise. For a small room, 70 to 76
    is my judgment. It's a level to calibrate at, not to work at all day: two speakers at 82 make
    85, and eight hours of that is NIOSH's whole daily dose (`noise-control`). Mark that position.
    State the noise's RMS convention: one reading is 3 dB off another (`digital-audio`, rule 1).
17. **Check elsewhere, for named faults.** One small speaker in mono: voice and bass line.
    Headphones: clicks, edits, width. A car: bass. Barely audible: balance.

### Finishing

18. **Normalization means loudness buys nothing where it's on.** `music-and-recordings` works the
    numbers. Spotify's web player and apps on TVs and speakers don't normalize (fact `rec-web`).
    Spotify sets one gain for a whole album, so quiet songs stay quiet. Its Loud setting raises
    tracks whatever their peaks, through its limiter (fact `rec-loud`).
19. **Leave true-peak room.** Apple recommends at least 1 dB (fact `rec-apple`). Spotify asks for −2
    dB when the master is louder than −14 LUFS (fact `rec-minus`). Deliver the session's own sample
    rate, never an upsampled one.
20. **Stems should add up to the mix** (fact `rec-stems`), from one start point, at unity gain. A
    compressor or limiter on the whole mix breaks that. Print stems without it and send the mix as
    reference, or feed its detector from the full mix for every stem. The code shows both.
21. **Plan for 4 GB files.** An ordinary WAV stops there, some software at 2. RF64 goes past it
    (fact `rec-rf64`), if the next studio's software opens it.
22. **Archive audio, not only the session.** Sessions need that program and its plug-ins. Export
    each track as WAV from zero, dry and as mixed. Keep three copies in two places (fact
    `rec-copies`), and open one.

### Automatic tools, as read on 2026-12-29

23. **Automatic mastering is fine for a demo, and own judgment says weak past that.** In one Korean
    study, listeners who weren't musicians couldn't tell it from a professional's (fact `rec-ai`),
    and musicians showed no clear preference either. That's one small study, of services since
    changed. It doesn't ask what you meant, or send you back to fix the mix.
24. **Stem splitters leave traces.** The best-known open one scores 9.0 dB on its benchmark (fact
    `rec-sdr`): error about 35% as large as the stem. Masked in a mix, heard solo. Piano is its weak
    spot (fact `rec-piano`), and the repository says it's no longer maintained (fact `rec-old`); its
    author's own copy takes only important fixes. Newer models score higher. Ask for the multitrack
    first. Splitting a record gives no right to use it.

### Worked examples

- **3:1 with the far fader up.** Main microphone 0.3 m from a singer, spill at 0.9 m, equal gain:
  the copy is 1/3, so the sum swings from 4/3 to 2/3, **6.0 dB**. The 1.75 ms lag puts the first
  notch at **286 Hz**. Raise the far channel 6 dB and the copy is 0.665: **13.9 dB** of swing.
  Summing delayed sines agrees.
- **File length.** 24 channels, 96 kHz, 32-bit: 24 × 96,000 × 4 = 9.216 MB each second. 4 GiB lasts
  466 s, **7 min 46 s**. In megabits: 34,360 ÷ 73.73 = 466.
- **Compressor.** Input 12 dB over threshold at 4:1 asks for 12 × (1 − 1/4) = **9 dB**. After one 10
  ms attack time it's 9 × 0.632 = **5.7 dB**, after two **7.8**. The code agrees.

```python
import numpy as np

def compress(x, key, threshold=-20.0, ratio=4.0, attack=0.010, release=0.100, fs=48_000):
    over = np.maximum(20 * np.log10(np.abs(key) + 1e-9) - threshold, 0) * (1 - 1 / ratio)
    up, down = np.exp(-1 / (fs * attack)), np.exp(-1 / (fs * release))
    gain, g = np.empty_like(over), 0.0
    for i, want in enumerate(over):
        c = up if want > g else down
        g = c * g + (1 - c) * want
        gain[i] = g
    return x * 10 ** (-gain / 20), gain

step = np.full(4_800, 10 ** (-8 / 20))
_, g = compress(step, step)
assert abs(g[479] - 5.69) < 0.01 and abs(g[959] - 7.78) < 0.01 and abs(g[-1] - 9) < 0.01

t = np.arange(48_000) / 48_000
drums = 0.7 * np.exp(-20 * (t % 0.5)) * np.sin(2 * np.pi * 60 * t)
keys = 0.25 * np.sin(2 * np.pi * 440 * t)
mix, _ = compress(drums + keys, drums + keys)
alone = compress(drums, drums)[0] + compress(keys, keys)[0]
keyed = compress(drums, drums + keys)[0] + compress(keys, drums + keys)[0]
error = lambda y: 20 * np.log10(np.std(y - mix) / np.std(mix) + 1e-15)
assert -16 < error(alone) < -14      # stems compressed alone don't add up
assert error(keyed) < -200           # with the mix as key, they do
```

### Second checks

- Sum to mono and listen for what vanished.
- Null the stems against the mix (`digital-audio`).
- Play the delivered copy start to end on headphones.

## Mistakes

- **"Phantom power kills ribbons."** Bad cables and hot patching do.
- **A booster to "remove a dynamic's hiss."** It can't beat the microphone's own thermal noise:
  `loudspeakers-and-microphones` has the sum.

- **Adding width by delaying one side.** In mono it becomes a comb.
- **Fixing a clipped take with a limiter.** Re-record it.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Hearing | Long sessions too loud to talk over | `BLOCKER` | Turn down, take breaks |
| Copies | One copy, or never opened | `BLOCKER` | Rule 22 |
| Patch bay | Ribbons with 48 V live | `BLOCKER` | Rule 9 |
| Mono | Level or tone collapses | `GAP` | Rules 5 to 7 |
| Stems | They don't sum to the mix | `GAP` | Rule 20 |
| Master | Peaks above −1 dBTP | `GAP` | Rule 19 |
| Long takes | WAV near 4 GB | `GAP` | Rule 21 |

## Why

**Fix it at the microphone.** Spill, room and distance are baked in, and every later fix costs
something else. Others record fast and repair, since time is short. That's right for news or a
one-off event. For music it costs hours to save ten minutes.

**Mix quietly at one marked level.** The ear hears more bass when it's loud, so a moving level moves
the balance. Many turn up to judge energy. Do that for a minute, then go back.

**Master for the song, then check against services.** Targets change, and some players don't
normalize. Aiming at one number suits a single destination with a written specification, such as
broadcast.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rec-three` | 3:1, from the source | [DPA, comb filtering](https://www.dpamicrophones.com/mic-university/audio-production/the-basics-about-comb-filtering-and-how-to-avoid-it/) | "at least three times further away, (given the sensitivity and the gain is the same on both microphones)" | 2026-12-29 | 2028-12-29 |
| `rec-shure` | 3:1, from the first microphone | [Shure, recording drums](https://www.shure.com/en-US/insights/recording-drums-part-5-phase-cancellation) | "at least three times further away from the first mic than the first mic is from its source" | 2026-12-29 | 2028-12-29 |
| `rec-swap` | Off while connecting | [Royer Labs](https://royerlabs.com/ribbon-mics-and-phantom-power/) | "deactivate phantom power when Royer microphones are being connected or disconnected" | 2026-12-29 | 2028-12-29 |
| `rec-level` | Reference listening level | [EBU Tech 3276, 1998](https://tech.ebu.ch/docs/tech/tech3276.pdf) | "LLISTref = 85 – 10 log(n)" | 2026-12-29 | 2028-12-29 |
| `rec-web` | Where it isn't applied | [Spotify](https://support.spotify.com/us/artists/article/loudness-normalization/) | "The web player and 3rd-party devices (like TVs or speakers) don’t use loudness normalization." | 2026-12-29 | 2027-12-29 |
| `rec-loud` | The Loud setting | [Spotify](https://support.spotify.com/us/artists/article/loudness-normalization/) | "We set this level regardless of maximum True Peak." | 2026-12-29 | 2027-12-29 |
| `rec-minus` | Room for loud masters | [Spotify](https://support.spotify.com/us/artists/article/loudness-normalization/) | "keep True Peak below -2dB to avoid extra distortion" | 2026-12-29 | 2027-12-29 |
| `rec-apple` | Apple's headroom | [Apple Digital Masters](https://www.apple.com/itunes/docs/apple-digital-masters.pdf) | "Our recommendation is to leave at least 1 dB of headroom" | 2026-12-29 | 2027-12-29 |
| `rec-stems` | Stems sum | [Producers & Engineers Wing, 2024](https://media.grammy.net/uploads/2026/05/PE_Guidebook_241016.pdf) | "The sum of the stems should add up as closely as possible to the equivalent of the approved mix master" | 2026-12-29 | 2027-12-29 |
| `rec-copies` | Three copies | [Producers & Engineers Wing, 2024](https://media.grammy.net/uploads/2026/05/PE_Guidebook_241016.pdf) | "three copies of the Master should be created, and they should exist in at least two physical locations" | 2026-12-29 | 2027-12-29 |
| `rec-rf64` | Past 4 GB | [EBU Tech 3306, 2018](https://tech.ebu.ch/docs/tech/tech3306.pdf) | "ENABLING FILE SIZES IN EXCESS OF 4 GBYTE" | 2026-12-29 | 2028-12-29 |
| `rec-ai` | Automatic mastering, blind | [Korean study, 2021](https://koreascience.kr/article/JAKO202130863432664.page) | "the non-musicians could not distinguish between the sound quality" | 2026-12-29 | 2027-12-29 |
| `rec-sdr` | One splitter's score | [Demucs](https://raw.githubusercontent.com/facebookresearch/demucs/main/README.md) | "The model achieves a SDR of 9.00 dB on the MUSDB HQ test set." | 2026-12-29 | 2027-12-29 |
| `rec-piano` | Its piano stem | [Demucs](https://raw.githubusercontent.com/facebookresearch/demucs/main/README.md) | "a lot of bleeding and artifacts for the `piano` source" | 2026-12-29 | 2027-12-29 |
| `rec-old` | Its status | [Demucs](https://raw.githubusercontent.com/facebookresearch/demucs/main/README.md) | "this repository is not maintained anymore" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| DPA, Shure, Royer, Spotify, Apple, EBU, Recording Academy, the study | Facts above | Copyrighted, short quotes |
| Demucs | Status and score | MIT |

Only the Korean study's English abstract was read. A 2022 AES study on the same question couldn't be
opened. No microphone or room was measured, and starting points without a fact are judgment. No
licensed or academic expert in audio has reviewed this.
