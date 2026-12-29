# Music and recordings

Read this for listening closely to a piece, comparing two files or masters, hi-res audio claims,
loudness, which release of an album you have, tagging classical and jazz, and whether an old
recording is free to use.

`optical-discs` takes ripping, copying and storing the disc itself, `audio-and-acoustics` making and
mixing a recording, and how loudspeakers and rooms change it, and `security` software licenses.
Ringing, pain or lost hearing is for an audiologist: turn it down now.

## Rules

**Listening**

1. **One thing per pass.** *Pulse:* tap, and count to where the pattern restarts. *Bass:* hum the
   lowest line, and mark where it comes home. *Form:* a letter and a time at each clear change.
   *Texture:* what enters and leaves, what sits left, right, near and far. Come back a day later and
   correct the page. The difference is the lesson.
2. **Expect to hear joins before design.** Listeners caught few misplaced pieces in a shuffled work
   (fact `mur-form`). Trained musicians could tell better than chance whether a piece ended in its
   first key (fact `mur-key`), so it's a skill, not a given.

**Comparing**

3. **Match loudness first,** to about 0.1 dB with a meter. Louder sounds better, and it hides the
   rest.
4. **Compare files made from one master.** Convert the hi-res file down yourself. Two versions from
   a store may be two masters, and a remaster can be louder, not better.
5. **Test blind.** Use an ABX tool, decide on 16 trials before you start, and call 12 or more right
   a difference: luck gets there about 4% of the time. Fewer means you haven't shown one, not that
   none exists: a listener who truly hears a small difference, and is right 60% of the time, passes
   this test only one time in six. To look for one that small, plan on about 150 trials over many
   days.
6. **The master matters more than the format.** CD quality is enough for playback in nearly every
   blind test. The best pooled case for hi-res is a small edge, about 60% right among trained
   listeners (fact `mur-hires`). One large test found none (fact `mur-cd`). Record and mix at 24
   bits anyway, for room to set levels wrong.

**Loudness**

7. **Name the target.** LUFS measures how loud a whole track sounds to people; nearer zero is
   louder. European broadcast aims at −23 LUFS (fact `mur-broadcast`). One large streaming service
   plays at −14 (fact `mur-stream`), as a playback adjustment, not a rule for masters (fact
   `mur-playback`). Others differ.
8. **Say which "dynamic range" you mean.** The loudness war cut the gap between peaks and average by
   about 3 dB (fact `mur-crest`). It didn't shrink the range between soft and loud passages (fact
   `mur-range`).

**Libraries**

9. **Keep three ideas apart:** the *work* (the composition), the *recording* (one performance as
   mixed) and the *release* (what you bought). A disc ID narrows the search and can fit several
   releases (fact `mur-discid`). Barcode, catalog number, label, years and the characters on the
   inner ring name a pressing. None names the master.
10. **Decide what "artist" holds, write it down, and stick to it.** For classical, the specification
    for FLAC and Ogg tags puts the composer there (fact `mur-artist`) and the players in
    *performer*. MP3's puts the lead performer there. Whichever you choose, fill the separate
    *composer* tag, which every common format has. For jazz it's the leader or group, with the tune,
    the take number and the session date.
11. **A song and its recording are two rights** (fact `mur-two`). In the US, a published song or
    score runs 95 full years (fact `mur-song`), so those of 1931 are free from January 1, 2027.
    Recordings from before 1923 are free (fact `mur-early`). Those first published from 1923 to 1946
    run 100 years (fact `mur-hundred`), so those of 1926 are free from January 1, 2027. Those from
    1947 to 1956 run 110. Later ones made before February 15, 1972 last until February 15, 2067.

## A worked example (an invented three-minute song)

- **Pulse:** four beats, each split in three. A shuffle.
- **Bass:** one note for four bars, away for two, home for two, up for one, back for one, home for
  two: twelve bars.
- **Form:** the twelve bars come six times. The fourth has no singer, so it's a solo.
- **Texture:** from the fifth, a second guitar enters on the right and the drums open up.

With no chord named, the listener has found a twelve-bar blues in a shuffle, with a solo past the
middle.

**Loudness, in numbers.** A master at −9 LUFS is turned down 5 dB to reach −14. One at −20 whose
highest true peak (the top of the wave between samples) is −5 can rise only 4 dB before it reaches
−1.

## Mistakes

- **"Streaming ended the loudness war."** In 7,200 mainstream tracks it peaked in 2007 (fact
  `mur-peak`), before loudness matching was common. Turning down a crushed master makes it quieter,
  not less crushed.
- **"Master to −14 or it will be rejected."** It's adjusted at playback. Make the version that
  sounds right.
- **"192 kHz is smoother because it has more steps."** More samples add frequencies nobody hears.
  Alone, sound above 22 kHz made no difference in a lab test (fact `mur-ultra`).
- **"Science proved nobody can hear hi-res."** It didn't. A fair line: small, often absent, and easy
  to fake with a level mismatch or another master.
- **"It's old, so it's free."** A 1960 recording of a 1920 song is common, and only the song is
  free.
- **An AI tool that names a pressing or a master from the title.** Ask what on the disc it read.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| "This version sounds better" | Levels unmatched, or two masters | `GAP` | Rules 3 and 4 |
| A listening test | Not blind, or the number of trials not fixed first | `GAP` | Rule 5 |
| Old music used in public | Only the song's or only the recording's right was checked | `BLOCKER` | Rule 11 |
| A classical library | *Artist* means two things | `DRIFT` | Rule 10 |

## Why

### Loudness first, then the master, then the format

- **The advice:** remove the biggest causes of a difference before you credit the smallest.
- **The reason:** in one band's catalog the deluxe editions ran about 5 dB louder (fact
  `mur-remaster`). Nobody needs a new format to hear that, or to prefer it for a minute.
- **What it costs:** a meter, and an evening.
- **When to choose differently:** if you're keeping one copy forever, keep the best master you have
  in a lossless file. That's about later choices, not about hearing.

### One rule for tags

- **The reason:** a library is searched for years by a habit. Either rule works, and half of each
  doesn't.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mur-form` | Few misplaced pieces heard | [Lalitte and Bigand, 2006](https://lead.ube.fr/wp-content/uploads/2023/09/000296-music-in-the-moment-revisiting-the-effect-of-large-scale-structures.pdf) | "participants detected a few errors in the scrambled versions: 17%" | 2026-12-29 | 2029-12-29 |
| `mur-key` | Trained listeners beat chance | [Marvin and Brinkman, 1997](https://auditory.org/asamtgs/asa97pen/5aMU/5aMU1.html) | "accuracy was significantly above chance in this task." | 2026-12-29 | 2029-12-29 |
| `mur-hires` | The case for hi-res | [Queen Mary, on Reiss, 2016](https://c4dm.eecs.qmul.ac.uk/news/2016-06-29.Hi-Res-Audio_Meta-Analysis/) | "Trained listeners could distinguish between the two formats around sixty percent of the time." | 2026-12-29 | 2028-12-29 |
| `mur-cd` | The case against | [Montgomery, 2012, reporting a 2007 test](https://people.xiph.org/~xiphmont/demo/neil-young.html) | "In 554 trials, listeners chose correctly 49.8% of the time." | 2026-12-29 | 2028-12-29 |
| `mur-broadcast` | −23 LUFS | [EBU R 128, 2023](https://tech.ebu.ch/docs/r/r128.pdf) | "shall be normalised to a Target Level of −23.0 LUFS" | 2026-12-29 | 2027-06-29 |
| `mur-stream` | −14 on one service | [Spotify, loudness normalization](https://support.spotify.com/us/artists/article/loudness-normalization/) | "We adjust tracks to -14 dB LUFS, according to the ITU 1770 standard." | 2026-12-29 | 2027-06-29 |
| `mur-playback` | At playback | [Spotify, loudness normalization](https://support.spotify.com/us/artists/article/loudness-normalization/) | "Loudness normalization is applied during playback." | 2026-12-29 | 2027-06-29 |
| `mur-crest` | Peaks over average fell | [Deruty, *Sound on Sound*, 2011](https://www.soundonsound.com/sound-advice/dynamic-range-loudness-war) | "this simplified crest factor is shown falling by 3dB" | 2026-12-29 | 2029-12-29 |
| `mur-range` | Soft to loud didn’t | [Deruty, *Sound on Sound*, 2011](https://www.soundonsound.com/sound-advice/dynamic-range-loudness-war) | "has not decreased the loudness range, as defined in EBU 3342" | 2026-12-29 | 2029-12-29 |
| `mur-remaster` | Deluxe means louder | [Deruty, *Sound on Sound*, 2011](https://www.soundonsound.com/sound-advice/dynamic-range-loudness-war) | "their RMS level is generally 5dB above that of the original editions" | 2026-12-29 | 2029-12-29 |
| `mur-peak` | The peak was 2007 | [Deruty and Pachet, 2015](https://archives.ismir.net/ismir2015/paper/000136.pdf) | "evolution towards louder and less dynamic content peaked in 2007" | 2026-12-29 | 2029-12-29 |
| `mur-ultra` | Above 22 kHz, alone | [Nittono, 2020](https://pubmed.ncbi.nlm.nih.gov/33303915/) | "The two sounds did not produce any MMN response and could not be discriminated behaviourally." | 2026-12-29 | 2029-12-29 |
| `mur-discid` | One ID, several releases | [MusicBrainz, Disc ID](https://musicbrainz.org/doc/Disc_ID) | "a disc ID may be linked to multiple releases" | 2026-12-29 | 2028-12-29 |
| `mur-artist` | *Artist* for classical | [Xiph, Vorbis comments](https://www.xiph.org/vorbis/doc/v-comment.html) | "For classical music it would be the composer." | 2026-12-29 | 2029-12-29 |
| `mur-two` | Song and recording | [US Copyright Office, Circular 56a](https://www.copyright.gov/circs/circ56a.pdf) | "two separate works for copyright purposes" | 2026-12-29 | 2028-12-29 |
| `mur-song` | Songs: 95 full years | [US Copyright Office, Circular 15a](https://www.copyright.gov/circs/circ15a.pdf) | "United States before January 1, 1931, are in the public domain" | 2026-12-29 | 2027-01-31 |
| `mur-early` | Recordings before 1923 | [US Copyright Office, pre-1972 recordings](https://www.copyright.gov/music-modernization/pre1972-soundrecordings/) | "For recordings first published before 1923, the additional time period ends on December 31, 2021." | 2026-12-29 | 2028-12-29 |
| `mur-hundred` | 95 years and 5 more | [US Copyright Office, pre-1972 recordings](https://www.copyright.gov/music-modernization/pre1972-soundrecordings/) | "For recordings first published between 1923-1946, the additional time period is 5 years after the general 95-year term." | 2026-12-29 | 2028-01-31 |

## Sources

| Source | Used for | License |
|---|---|---|
| US Copyright Office | Old recordings and songs | US government work |
| EBU; one streaming service | Loudness targets | Copyrighted, short quotes |
| MusicBrainz and Xiph documentation | Releases and tags | Open; short quotes |
| The studies and articles, in the table | Hearing, loudness, hi-res | CC BY or copyrighted, short quotes |

The figures on dynamics rest on one author, in a paper and a magazine article. Reiss's 2016 paper
and the 2007 test behind fact `mur-cd` were read only through others. No peer-reviewed blind test of
high-bitrate MP3 or AAC could be opened, so none is given. The 0.1 dB match, the four passes and the
advice on tags are common practice or this module's own judgment. The song is invented. For a film,
podcast or product, ask a copyright lawyer: other countries and state law differ.
