# Sound for video and podcasts

Read this for speech that will be published: recording it, sync that drifts, loudness for each
platform, captions, music you may use, cleanup, copying old tapes and records, and voices made by
AI.

This is a working level. A damaged or rare tape needs an audio conservator, and a paid rights
question, a lawyer. `recording-and-mixing` holds mic placement and mixing, `room-acoustics`
treating a room, and `live-sound` radio microphones. It builds on `digital-audio` for sample rates
and how loudness is computed, `hearing-and-perception` for tests by ear,
`loudspeakers-and-microphones` for mics and noise, `music-and-recordings` for whose rights a song
carries, `audio-cd-ripping` for copies proved exact, and `multimodal-pipelines` for speech-to-text
and AI voices. Start from their results.

## Rules

### Record it so it needs no repair

1. **Get the mic close and the room quiet.** Nothing later removes a room as well as 20 cm of
   distance does.
2. **A boom sounds more natural; a lavalier stays put.** Hold a boom out of frame, 30 to 60 cm
   away, aimed at the mouth. Clip a lavalier on the breastbone, tape down the cloth around it, and
   loop its cable. Record both, on separate tracks.
3. **Record 30 seconds of room tone in every place,** everyone still, to fill edits and teach a
   noise tool.
4. **Leave room at the top.** Speech peaks near −10 dBFS, in 24-bit. Wear headphones, and record a
   backup.
5. **Tell people they're being recorded, and get their yes on the recording.** Some US states need
   everyone's.

### Sync

6. **A clap at the start fixes the start. A clap at the end shows drift.** Two devices have two
   clocks. Timecode doesn't make them run at one speed (fact `svp-clock`): a shared clock does, or
   a stretch by the ratio.
7. **Name the kind of error before touching it.**

   | Sound against picture | Cause | Fix |
   |---|---|---|
   | Wrong by a fixed amount | Start, or a wireless link's delay | Slide it |
   | Grows slowly, a few frames an hour | Two clocks | Stretch by the ratio, keeping pitch |
   | Grows 3.6 seconds an hour | 30 against 29.97 frames, or 24 against 23.976 | Set the rate right, then import again |
   | Jumps | Dropped frames, or a phone's changing rate | Convert to a constant rate |
   | Pitch off by 1.5 semitones | 44.1 kHz read as 48 | Set the file's true rate |

8. **Use 48 kHz for anything with picture.** Set every device first.
9. **Two mics on one voice sound hollow when mixed.** Use one. Or delay the **nearer** mic, the one
   whose sound arrives first, until the claps line up.

### Loudness for each place

10. **A client's delivery sheet beats this table.** `digital-audio` says what the units mean.

    | Where | Aim for | True peak, at most |
    |---|---|---|
    | Podcasts, by Apple's advice (fact `svp-apple`) | −16 LKFS, ±1 | −1 dBFS |
    | Audiobooks for ACX (fact `svp-acx`) | −23 to −18 dB **RMS**, noise under −60 | −3 dB, sample peak |
    | US television (fact `svp-tv`) | −24 LKFS | −2 dBTP |
    | European broadcast (fact `mur-broadcast`) | −23 LUFS | −1 dBTP |
    | Music on one large service (fact `mur-stream`) | It plays at −14, and suggests mastering there. You needn't | −1 dBTP, or −2 when louder than −14 |
    | YouTube | Its upload page gives none | −1 dBTP, own judgment |

11. **Put one voice on both channels, or tell the meter.** A mono file reads 3 dB lower than it
    will sound from two loudspeakers (fact `svp-mono`). Measure the stereo version, or switch on
    the meter's dual mono setting. Apple's page gives no mono figure of its own.
12. **Level each voice first, then the whole.** Guests 6 dB apart can still average −16.

### Clean up with a light hand

13. **Order: cut hum and rumble, then steady noise, then clicks, then echo, then tone and level.**
    Never save over the original.
14. **Stop before it warbles.** Too much noise reduction leaves short random tones, like tiny
    bells. Listen to what was removed: if you hear words in it, back off. Echo removal and AI
    "enhancers" can change consonants, so never use one on evidence or a disputed quote.
15. **Try the raw file in speech-to-text first.** In a 2025 study of one denoiser on 500 medical
    recordings, cleaning first made errors worse in every case (fact `svp-asr`). Test both on
    yours.

### Captions and rights

16. **Correct the captions by hand.** Machines fail on names, numbers and "not". Name speakers and
    sounds that matter. In the US, web content from state and local governments must be accessible
    from April 26, 2027 for populations of 50,000 or more (fact `svp-captions`), a year later for
    the rest. Post a transcript too.
17. **Published music needs two permissions, under pictures or in an audio-only podcast:** the
    song's owner and the recording's owner (fact `svp-sync`, for pictures). Playing it yourself
    removes only the second. A listening subscription, buying the track or giving credit grants
    neither. A music library made for producers can grant both: check that its license covers your
    use, and what happens when you stop paying. An old song may need no license while its
    recording still does: `music-and-recordings` has the dates.
18. **No number of seconds is free** (fact `svp-fair`). Keep each license with the project.

### Old tapes and records

19. **Stop a tape that squeals or sheds, and send it to a specialist.** Baking is a controlled 50
    to 55 °C for hours, never a kitchen oven (fact `svp-oven`), and it's temporary. Acetate tape
    must not be baked (not checked here).
20. **Clean the machine or record, then make one careful pass.** Match speed, tracks and noise
    reduction, or stylus and curve, to how it was made.
21. **Archive at 96 kHz and 24-bit, 48 at least, in WAV** (fact `svp-rate`), with nothing cleaned.
    Clean a copy. Keep checksums, two copies in two places, and the original tape.

### Voices made by AI

22. **Get written consent that names the use.** A release for a recording doesn't cover a copied
    voice. California contracts must describe the intended uses (fact `svp-replica`), and New York
    has a similar law.
23. **Say it's made by AI.** In the EU, realistic fakes of people must be labeled, from August 2,
    2026 (fact `svp-eu`). A US call with an AI voice needs the called person's consent first (fact
    `svp-calls`).

### Worked examples

Each was solved two ways. The numbers are made up.

- **Drift.** Claps line up at the start, and 2 hours later the recorder is 3 frames late at 25 a
  second: 120 ms, or **17 parts in a million**. Shorten the sound to 7,200 / 7,200.12 of its
  length.
- **Lavalier at 0.2 m, boom at 0.8.** The boom is 1.75 ms late, which cuts holes at **286, 858 and
  1,429 Hz**. Delay the lavalier by **84 samples** at 48 kHz.
- **An episode at −21.4 LUFS, peaking at −4.2.** Reaching −16 takes 5.4 dB, which puts peaks at
  +1.2. A limiter must take **2.2 dB** off them to stay at −1.

### Second checks

- Watch a mouth say "p" at the start, middle and end.
- Sum to mono. A voice that gets thin has a delay or polarity fault.

## Mistakes

- **Delaying the boom to match the lavalier.** It's already the late one.
- **"Royalty-free" read as "free".** It means no payment per use.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Rights | Music with no license, or no reason one isn't needed, for the song and for the recording | `BLOCKER` | Rule 17 |
| Voice | A cloned voice with no written consent for this use | `BLOCKER` | Rule 22 |
| Original | The only copy has been processed | `BLOCKER` | Rules 13 and 21 |
| Loudness | A mono file's reading taken as final | `GAP` | Rule 11 |
| Targets | A figure past its check-by date | `DRIFT` | Rule 10 |

## Why

### Measure the drift, then stretch

- **The advice:** two claps, one ratio, one stretch.
- **The reason:** two clocks differ by a steady rate, so one number fixes the whole take.
- **What others do, and why:** they cut and nudge every few minutes, since each looks right.
- **What it costs:** a clap at the end.
- **When to choose differently:** short scenes. Under five minutes the drift is under a frame.

### Keep the raw file

- **The advice:** archive what was captured, and clean copies.
- **The reason:** repair tools improve, and what one removed can't come back.
- **What others do, and why:** they keep the clean one, which sounds finished.
- **What it costs:** storage.
- **When to choose differently:** you agreed to delete it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `svp-clock` | Timecode isn't speed | [MOTU](https://motu.com/techsupport/technotes/slaving-audio-to-smpte) | "the rate of the audio in the computer will never match the speed of the audio outside" | 2026-12-29 | 2028-12-29 |
| `svp-apple` | Podcast loudness | [Apple](https://podcasters.apple.com/support/893-audio-requirements) | "around -16 dB LKFS, with a +/- 1 dB tolerance" | 2026-12-29 | 2027-06-29 |
| `svp-acx` | Audiobook level, secondhand | [Audacity](https://support.audacityteam.org/audio-editing/audiobook-mastering) | "RMS (performance loudness) between -18dB and -23dB" | 2026-12-29 | 2027-06-29 |
| `svp-tv` | US television, in 2018 | [ITU-R BS.2434](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf) | "A/85 −24 ± 2 LKFS" | 2026-12-29 | 2027-06-29 |
| `svp-mono` | Mono reads wrong | [FFmpeg](https://ffmpeg.org/ffmpeg-filters.html) | "its EBU R128 measurement will be perceptually incorrect." | 2026-12-29 | 2027-12-29 |
| `svp-asr` | Cleaning hurt transcripts | [arXiv 2512.17562](https://arxiv.org/abs/2512.17562) | "degrades ASR performance across all noise conditions and models" | 2026-12-29 | 2027-12-29 |
| `svp-captions` | US public bodies | [28 CFR 35.200](https://www.ecfr.gov/current/title-28/section-35.200) | "Beginning April 26, 2027, a public entity, other than a special district government, with a total population of 50,000 or more" | 2026-12-29 | 2027-05-29 |
| `svp-sync` | Two licenses | [US Copyright Office, 2015](https://www.copyright.gov/policy/musiclicensingstudy/copyright-and-the-music-marketplace.pdf) | "from both the owner of the musical work and the owner of the sound recording" | 2026-12-29 | 2028-12-29 |
| `svp-fair` | No safe length | [US Copyright Office](https://www.copyright.gov/help/faq/faq-fairuse.html) | "There are no legal rules permitting the use of a specific number of words, a certain number of musical notes" | 2026-12-29 | 2028-12-29 |
| `svp-oven` | Not a home oven | [Sound on Sound](https://www.soundonsound.com/techniques/salvaging-archive-tape-recording) | "Don't attempt this with a domestic oven, as the thermostat doesn't go low enough." | 2026-12-29 | 2028-12-29 |
| `svp-rate` | Archive format | [State Library of New South Wales](https://pls.sl.nsw.gov.au/managing-my-library/standards-and-guidelines/digital-practice-guidelines/sound-recordings) | "minimum 48kHz (preferably 96kHz), 24 bits per sample (24-bit) to WAV" | 2026-12-29 | 2028-12-29 |
| `svp-replica` | California contracts | [Davis Wright Tremaine, 2025](https://www.dwt.com/insights/2025/03/state-laws-regulating-ai-in-entertainment-industry) | "must include a reasonably specific description of the intended uses of the digital replica" | 2026-12-29 | 2027-06-29 |
| `svp-eu` | EU labels | [European Commission](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) | "Article 50 of the AI Act applies as from 2 August 2026." | 2026-12-29 | 2027-06-29 |
| `svp-calls` | AI voices on the phone | [FCC 24-17](https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf) | "require the prior express consent of the called party" | 2026-12-29 | 2027-06-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| US Copyright Office, FCC, eCFR | Rights, calls, captions | US government |
| European Commission, ITU, State Library of NSW | AI labels, television, archives | Their own terms, short quotes |
| Apple, Audacity, FFmpeg, MOTU, others | Platforms, tools, tape, law | Copyrighted, short quotes |

Not read: ACX's and Netflix's own pages, the 2026 edition of ATSC A/85 for US television, the
archivists' guide IASA TC-04, and state recording laws. Uncited advice is this module's judgment.
This isn't legal advice, and no licensed or academic expert in the field has reviewed it.
