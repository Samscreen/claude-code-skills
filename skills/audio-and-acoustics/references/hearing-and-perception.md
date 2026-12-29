# Hearing and perception

Read this for what people hear, and how to prove it: loudness, masking, direction, echoes, the
smallest change anyone notices, speech in noise, a fair listening test, hearing aids, loops and
Auracast, and when an ear problem can't wait.

This is a working level. It isn't medical advice: an audiologist tests hearing, and a doctor treats
it. `room-acoustics` holds how a room blurs speech, `loudspeakers-and-microphones` what a data
sheet says, `live-sound` levels at a show, and `noise-control` a workplace's noise. It builds on
`acoustics` for decibels and weighting, `digital-audio` for how loudness is computed,
`music-and-recordings` for matching levels and the 16-trial ABX test, `probability-and-statistics`
and `designing-experiments` for the rest of a test, and `machine-safety` for when a hearing program
starts. Start from their results.

## Rules

### When it can't wait

1. **Hearing lost at once or over a few days, often in one ear, is an emergency.** Go today, not
   after the weekend (fact `hea-sudden`). People blame wax or a cold, and wait. No app or hum test
   rules it out.
2. **Tinnitus that beats with your pulse needs an urgent appointment** (fact `hea-pulse`). With new
   dizziness, a weak face or a head injury, go to emergency care. Mild ringing or
   dullness in both ears after loud noise means it was too loud: rest them. If it's marked, in one
   ear, or still dull the next day, that's rule 1: today (own judgment).

### What people notice

| What | Smallest change noticed, at best | Expect in ordinary listening |
|---|---|---|
| Level | About 1 dB (fact `hea-jnd`), somewhat less in a laboratory | 2 to 3 dB |
| Twice as loud | About 10 dB (fact `hea-sone`), above 40 phon | Varies a lot by person |
| Direction, straight ahead | 1 degree (fact `hea-angle`) | Far worse at the side, and front and back get confused |

The last column is this module's judgment.

3. **"Best conditions" isn't your room.** These come from trained ears, quiet and direct
   comparison.
4. **Loudness adds by frequency.** Two sounds far apart in pitch add their loudness, and two in the
   same band add only their energy.
5. **Bass fades first when you turn down.** `acoustics` has the contour (`aco-ear`). Judge a mix's
   bass at the level people will play it.
6. **A sound hides its neighbors, mostly those above it in pitch.** The ear's filters are about 11%
   of the frequency wide in the treble (fact `hea-band`), and wider in proportion below 500 Hz. To
   make a voice clear, cut what sits on 1 to 4 kHz before raising the voice.
7. **The first arrival sets the direction.** Under about 1 ms, two copies merge into one image
   between them. Above that, the first wins until the second splits off as an echo, anywhere from 2
   to 100 ms by the sound and the test (fact `hea-lead`): sooner for clicks, later for speech and
   music.

### Speech in noise

8. **A normal hearing test doesn't promise easy listening in a crowd** (fact `hea-normal`). Believe
   the person. Ask the audiologist for a speech-in-noise test.
9. **Fix the ratio, not the volume.** Move closer, face the person, turn the music off, soften the
   room, then amplify. Halving the distance gives up to 6 dB.

### A test by ear

10. **Pick the method by the size of the difference.**

    | Question | Method | Stops working when |
    |---|---|---|
    | Is there any difference? | ABX, blind, levels within 0.1 dB | Listeners tire, or a click gives it away |
    | How bad is a small flaw? | ITU-R BS.1116, trained listeners (fact `hea-small`) | Flaws are obvious |
    | Which of several medium-quality versions is better? | MUSHRA, ITU-R BS.1534 | Everything is near perfect |
    | Which do people prefer? | Blind pairs, order shuffled | It gets read as "more accurate" |

11. **Use MUSHRA whole, or don't use the name.** It needs a hidden copy of the original and two
    dulled anchors, cut at 3.5 and 7 kHz (fact `hea-anchor`). Drop a listener who rates the hidden
    original under 90 on more than 15% of items (fact `hea-mushra`), by a rule set beforehand, and
    say how many.
12. **Blind means the person running it doesn't know either.** A price, a color or a hopeful face
    changes what's truly heard, in experts too.
13. **Fix the number of trials first, from the smallest difference that matters.**
    `music-and-recordings` uses 16 trials, 12 right. Someone right 70% of the time passes that only
    45% of the time. With 37 trials and 24 right, it's 81%.
14. **The best of many listeners proves nothing.** With 12 people guessing, one will reach 12 of 16
    in 37% of tests. Test that person again, and count only the new result.
15. **People are the sample, not trials.** Ten people at 16 trials isn't 160 independent results if
    the question is about people in general. Average each person first.
16. **"No difference found" needs proof the test could find one.** Include a small, known flaw. If
    nobody hears it, the test failed, not the difference.
17. **Rest ears, keep it short, get consent.** Stop about every 20 minutes (own judgment). Cap the
    level.

### Access

18. **A hearing aid helps, and doesn't restore** (fact `hea-aids`). It raises some of the noise
    too. A microphone near the talker does more, so stream or loop its sound in.
19. **In the US, a new or altered hall with amplified sound for an audience needs receivers to
    lend.** Up to 50
    seats, two. For 51 to 500, two plus one for each 25 seats, or part, over 50. A quarter must
    work with hearing aids, and at least two (fact `hea-receivers`). If a loop serves every seat,
    that quarter is waived, and the total isn't. Above 500 the sum changes: use the standard's
    table. Religious organizations are exempt from this part of the federal law (42 USC 12187), and
    state codes may still ask. Any place open to the public has a wider duty to communicate.
20. **Loop or Auracast? Today, both.** A loop works with any aid that has a telecoil switched on.
    Auracast needs hardware and software made for it (fact `hea-aura`), so ordinary Bluetooth
    earphones don't count. Test every receiver before the doors open.
21. **Sound alone always leaves someone out.** Add captions, and a light or a vibration for any
    alarm.

### Worked examples

Each was solved two ways. The numbers are made up.

- **Two tones, each 60 phon.** Far apart in pitch: 4 + 4 = 8 sones, or **70 phon**. In the same
  band: 3 dB more, **63 phon**, or 4.9 sones.
- **A 450-seat hall.** 400 seats over 50, by 25, is 16. Plus 2 is **18 receivers**, of which **5**
  work with hearing aids.
- **Twelve listeners, one scores 12 of 16.** Alone that's a 3.8% fluke. For the best of twelve it's
  **37%**.

### Second checks

- Play identical files as a trial. Anyone who "hears" a difference shows a fault in the setup.
- Swap A and B. A preference that stays with the position isn't about the sound.

## Mistakes

- **Comparing at unmatched levels.** The louder one sounds better, not louder.
- **Stopping the test when it looks good.** `designing-experiments` has the rule.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Urgency | A sudden loss or pulsing sound met with "wait and see" | `BLOCKER` | Rules 1 and 2 |
| Access | A new or altered amplified hall with no working receivers | `BLOCKER` | Rule 19 |
| Blinding | Listeners or the operator knew which was which | `BLOCKER` | Rule 12 |
| Method | "MUSHRA" with no anchors or hidden original | `GAP` | Rule 11 |
| Size | "No audible difference" with no known flaw included | `GAP` | Rules 13 and 16 |
| Auracast | A venue's list of supported devices over a year old | `DRIFT` | Rule 20 |

## Why

### Put a known flaw in every test

- **The advice:** plant a difference you know a good listener can hear.
- **The reason:** bad headphones, tired ears and a weak test all give "no difference" too.
- **What others do, and why:** they report the zero, since the method was blind and feels fair.
- **What it costs:** a few more trials.
- **When to choose differently:** the listeners did hear a difference.

### Keep the loop while Auracast grows

- **The advice:** add Auracast beside a loop, and don't remove the loop yet.
- **The reason:** the people served already own telecoil aids, which last for years.
- **What others do, and why:** they replace it, since a transmitter is cheaper than wiring a floor.
- **What it costs:** two systems to test.
- **When to choose differently:** a new room with no loop, and receivers with neck loops to lend.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `hea-sudden` | Sudden loss is an emergency | [NIDCD](https://www.nidcd.nih.gov/health/sudden-deafness) | "you should consider sudden deafness symptoms a medical emergency and visit a doctor immediately" | 2026-12-29 | 2027-12-29 |
| `hea-pulse` | Pulsing tinnitus | [NHS](https://www.nhs.uk/conditions/tinnitus/) | "Ask for an urgent GP appointment if: you have tinnitus that beats in time with your pulse" | 2026-12-29 | 2027-12-29 |
| `hea-jnd` | 1 dB | [UNSW](https://www.animations.physics.unsw.edu.au/jw/dB.htm) | "One decibel is of the same order as the Just Noticeable Difference (JND) for sound level." | 2026-12-29 | 2028-12-29 |
| `hea-sone` | 10 phon doubles loudness | [UNSW](https://www.animations.physics.unsw.edu.au/jw/dB.htm) | "1 sone = 40 phon, 2 sone = 50 phon, 4 sone = 60 phon" | 2026-12-29 | 2028-12-29 |
| `hea-angle` | 1 degree ahead | [Simon Fraser University](https://www.sfu.ca/sonic-studio-webdav/cmns/Handbook5/handbook/Minimum_Audible_Angle.html) | "most listeners can detect changes in angle of one degree when the source is straight ahead" | 2026-12-29 | 2028-12-29 |
| `hea-band` | The ear's filters | [Smith and Abel, Stanford](https://ccrma.stanford.edu/~jos/bbt/Equivalent_Rectangular_Bandwidth.html) | "being about 11% of center frequency at high frequencies" | 2026-12-29 | 2028-12-29 |
| `hea-lead` | When an echo splits off | [Brown, Stecker and Tollin, 2015](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4310855/) | "ranging from 2 to 100 ms or more" | 2026-12-29 | 2028-12-29 |
| `hea-normal` | Trouble with normal thresholds | [DiNino and others, 2022](https://www.cmu.edu/dietrich/psychology/shinn/publications/pdfs/2022/2022dinino_earhear.pdf) | "immense perceptual challenges for some individuals with normal hearing thresholds" | 2026-12-29 | 2028-12-29 |
| `hea-small` | Trained ears for small flaws | [ITU-R BS.1116-3](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1116-3-201502-I!!PDF-E.pdf) | "should come exclusively from subjects who have expertise in detecting these small impairments" | 2026-12-29 | 2027-12-29 |
| `hea-anchor` | Two anchors | [ITU-R BS.1534-3](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1534-3-201510-I!!PDF-E.pdf) | "the mid quality anchor has a cut-off frequency of 7 kHz" | 2026-12-29 | 2027-12-29 |
| `hea-mushra` | Whom to drop | [ITU-R BS.1534-3](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1534-3-201510-I!!PDF-E.pdf) | "> 15% of the test items lower than a score of 90" | 2026-12-29 | 2027-12-29 |
| `hea-aids` | An aid's limit | [NIDCD](https://www.nidcd.nih.gov/health/hearing-aids) | "A hearing aid will not restore your normal hearing." | 2026-12-29 | 2028-12-29 |
| `hea-receivers` | A quarter must fit aids | [ADA standards, 219.3](https://www.ada.gov/law-and-regs/design-standards/2010-stds/) | "Twenty-five percent minimum of receivers provided, but no fewer than two, shall be hearing-aid compatible" | 2026-12-29 | 2027-12-29 |
| `hea-aura` | Auracast needs new parts | [Bluetooth SIG](https://www.bluetooth.com/auracast/faq/) | "it must support specific features that were introduced in version 5.2" | 2026-12-29 | 2027-06-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIDCD, ADA standards | Ears, access | US government |
| NHS | Tinnitus | Open Government Licence |
| ITU, universities, authors, Bluetooth SIG | Tests, limits of hearing, Auracast | Copyrighted, short quotes |

The equal-loudness and loop standards (ISO 226, IEC 60118-4) weren't read. The counts of receivers
in rule 19 are from the ADA table. Uncited advice is this module's judgment. No audiologist, doctor
or academic expert in hearing has reviewed this.
