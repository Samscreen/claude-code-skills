# Room acoustics

Read this for how a room sounds: reverberation and which formula holds, boom at one note, echoes,
panels that didn't help, foam and its fire rating, speech that can't be followed, a small studio or
listening room, a classroom, a meeting room or an open office, and measuring any of them.

`noise-control` takes keeping sound out or in, which nothing here does.
`loudspeakers-and-microphones` has the loudspeaker, `recording-and-mixing` where to put a
microphone, `live-sound` systems for an audience. It builds on `acoustics` for levels and resonance,
`differential-equations` for modes from the wave equation, `controls-and-signals` for sweeps,
windows and spectra, and `applied-mathematics` for fitting a decay.

## Rules

### Absorbing isn't blocking

1. **Panels on a wall make a room less echoey. They don't stop sound reaching the neighbor.** Ask
   which one is wanted.
2. **Check fire before fit.** Bare polyurethane foam lined a nightclub where 100 people died, and a
   sample NIST tested lit within 10 seconds (fact `roo-foam`). Ask the maker for a full-scale room
   test of that product, at that thickness and mounted that way. NFPA 286 is the usual one in the US
   (fact `roo-fire`). FMVSS 302 is for car interiors and UL 94 for plastic parts, so neither
   answers. A Class A label from ASTM E84 alone isn't enough for exposed foam. In a public or work
   building, the code official decides. Mineral wool under a rated cloth avoids most of the problem.
3. **Hang it so it can't fall, and clear of what saves lives.** Fix panels and clouds to the
   structure with hardware rated for the load, and a second support. Never hang them from ceiling
   tiles or their grid. Keep them off sprinklers, detectors, exit signs and doors, and ask the code
   official first in a public or work building.

### Which formula holds

T is the time to fall 60 dB, V the volume in m³, S the surface in m², α the share of sound a surface
absorbs, A the sum of S × α.

| Method | Use when | Stops when |
|---|---|---|
| Sabine: T = 0.161 V/A | Average α under about 0.2, spread around the room | α nears 1: it still gives T above zero in a room with no walls |
| Eyring: T = 0.161 V/(−S ln(1 − α)) | Average α above 0.2, spread around | One surface does most of the absorbing |
| Measure, or trace rays | One soft surface, a long or flat room, a dead one | Below the Schroeder frequency |
| Modes, one at a time | Below 2000 √(T/V) Hz, the Schroeder frequency | Above it: too many to follow |

4. **Work out the Schroeder frequency first.** It marks roughly where single resonances take over
   (fact `roo-schroeder`). A 39 m³ room at 0.4 s changes over near 200 Hz, so no reverberation
   formula describes its bass.
5. **A soft ceiling over hard walls breaks both formulas.** The sound isn't evenly spread (fact
   `roo-uneven`), and what travels flat between the walls hardly meets the ceiling. The room
   measures longer than the sum. Moving some panels to two walls that meet, or adding shelves that
   scatter, often gains more than a better ceiling tile. A dead room breaks them too.
6. **A coefficient above 1 is a real test result, not a real share.** It comes from the sample's
   edges. The usual practice cuts it to 1 (fact `roo-over-one`). Never feed 1.10 to Eyring.
7. **Add the air in a big room.** At 4 kHz, 20 °C and 50% humidity, air adds 2.7 m² of absorption
   for each 100 m³. That's nothing in an office and a lot in a church.

### Absorbers and what they really reach

8. **Porous material works where the air moves, and at a hard wall it doesn't.** It needs to reach
   toward a quarter wavelength, 0.86 m at 100 Hz. Worked out here for sound arriving square-on,
   medium-density wool or foam:

   | Build-up on a hard wall | 63 Hz | 125 Hz | 250 Hz |
   |---|---|---|---|
   | 50 mm | 0.02 | 0.07 | 0.19 |
   | 100 mm | 0.09 | 0.26 | 0.62 |
   | 50 mm with a 100 mm gap behind | 0.11 | 0.33 | 0.75 |
   | 100 mm with a 100 mm gap | 0.26 | 0.61 | 0.89 |
   | 300 mm | 0.52 | 0.70 | 0.80 |

   A gap is free. Thin foam dulls the top and leaves the boom.
9. **Under about 100 Hz, use something that resonates or accept it.** A membrane panel (a sheet over
   a sealed, filled space) tunes near 50/√(kg/m² × depth in m) Hz, or 60 if the space is empty. A
   Helmholtz absorber is a cavity and neck, tuned by `acoustics`. Both are narrow, so measure the
   note first, build it adjustable, and measure again.
10. **Where a panel goes depends on which problem it's for.** Above the Schroeder frequency, corners
   and edges waste it (fact `roo-corner`). Against a mode, a surface making that mode is best (fact
   `roo-mode`), and a corner touches all of them.
11. **Diffusers need depth and distance.** In a small room, absorb first.

### Small rooms

12. **A null can't be filled by equalization.** A loudspeaker 0.90 m from the wall behind it cancels
    itself near **95 Hz**. Adding 15 dB takes 32 times the power and raises the reflection equally.
    Move the loudspeaker or the chair, then absorb.
13. **Correction can lower peaks,** and broad, shallow dips a little (fact `roo-eq`). A bass peak
    and its ringing shrink together at the measured seat. Other seats can get worse. Keep it under a
    few hundred Hz, cut rather than boost, and measure several places.
14. **Treat in this order:** the seat and loudspeakers, thick absorption in corners, first
    reflections at the side walls and ceiling, then correction. Find a reflection point by sliding a
    mirror along the wall until you see the loudspeaker from the seat.
15. **Flutter** is a zip after a clap, between two bare parallel surfaces. Treating patches on one
    of them, staggered, cures it.

### Speech

16. **Clarity comes from early sound against late sound and noise.** Reflections arriving within
    about 50 ms help, by as much as 9 dB of level (fact `roo-early`). So leave the middle of a
    classroom ceiling hard, or partly so, and absorb at the back and high on the walls. Layout alone
    gains little: 0.03 to 0.04 of STI in the study behind `roo-corner`.
17. **Find out which is hurting, noise or reverberation, before buying either cure.** The speech
    transmission index (STI) runs from 0 to 1. From 0.45 to 0.60 is fair, and to 0.75 good (fact
    `roo-sti`). A simple sum here, far from the talker, with even bands and no direct sound:

    | T, s | Speech 5 dB over noise | 10 dB | 15 dB | No noise |
    |---|---|---|---|---|
    | 0.6 | 0.53 | 0.61 | 0.67 | 0.70 |
    | 0.8 | 0.49 | 0.57 | 0.61 | 0.64 |
    | 1.5 | 0.40 | 0.46 | 0.48 | 0.50 |

    At 1.5 s, turning up the talker can't get past 0.50 there. Getting closer can, and so can a
    loudspeaker that aims at the people: worked out for a 200 m³ room and a loudspeaker of modest
    aim (Q near 4), about 0.7 at 1 m and 0.57 at 2. For a public address or alarm system, use a
    meter and the current edition, IEC 60268-16:2020 (fact `roo-edition`). An emergency voice system
    needs its licensed designer.

| Room | Aim for | Whose figure |
|---|---|---|
| Classroom, empty | 0.6 to 0.7 s, and 35 dBA of noise | The US accessibility standard (fact `roo-class`) |
| Meeting room used for calls | 0.3 to 0.5 s | Own judgment |
| Small listening room | 0.2 to 0.4 s, even from 200 Hz up | Own judgment |

18. **In an open office, screens give a little.** Never 20 to 30 dB (fact `roo-screens`). Use them
    with a soft ceiling, distance and some steady noise, and give people a closed room for calls.

### Measuring

19. **Use a sine sweep, not a clap.** A single long logarithmic sweep is the preferred way (fact
    `roo-sweep`): it beats noise and puts the loudspeaker's distortion ahead of the response, where
    you can cut it off. Start quietly: 20 Hz at full level can wreck a small loudspeaker.
20. **A window sets the lowest frequency you can trust.** A 5 ms gate removes the room and blurs
    everything below **200 Hz**, so believe nothing there, though the plot still shows a line.
21. **A decay needs room to fall.** T20 needs about 35 dB between the start and the noise, T30 about
    45. Average six or more positions. If the early and late slopes differ, report both. Bangs and
    voices spoil a sweep or an STI reading, so pick a quiet hour and add the working noise by
    calculation.

### Worked examples

Each was solved two ways. The numbers are made up.

- **A 10 × 8 × 3 m classroom**, all 80 m² of ceiling tiled at a listed 1.10, everything else 0.15.
  With 1.10 cut to 1, Sabine says **0.36 s** and Eyring **0.28**. By rule 5, expect it to measure
  longer than either.
- **A 4.5 × 3.6 × 2.4 m room booms at 38 Hz.** That's the length: 343/(2 × 4.5) = **38.1 Hz**. The
  next are 47.6, 61.0 and 71.5. Sabine asks for 10 m² of perfect absorber to bring 1.2 s to 0.4 at
  40 Hz, but at 1.2 s it doesn't hold below about 350 Hz.

```python
import itertools
import math


def reverberation(volume, surfaces):
    """Sabine and Eyring seconds from (area, coefficient), each coefficient cut to 1."""
    total = sum(s for s, _ in surfaces)
    soft = sum(s * min(a, 1.0) for s, a in surfaces)
    return 0.161 * volume / soft, 0.161 * volume / (-total * math.log(1 - soft / total))


def modes(size, top, c=343.0):
    counts = itertools.product(range(12), repeat=3)
    found = [c / 2 * math.hypot(*(n / s for n, s in zip(ns, size))) for ns in counts]
    return sorted(f for f in found if 0 < f <= top)


sabine, eyring = reverberation(240, [(80, 1.10), (188, 0.15)])
assert abs(sabine - 0.357) < 0.002 and abs(eyring - 0.279) < 0.002
low = modes((4.5, 3.6, 2.4), 75)
assert [round(f, 1) for f in low] == [38.1, 47.6, 61.0, 71.5]
assert round(2000 * math.sqrt(0.4 / 38.88)) == 203
```

### Second checks

- C50, early against late sound, is near 3 dB at 0.6 s and 0 at 1.0 s. If not, look for an echo.
- Measured time over twice the sum: uneven absorption or a flutter, not a bad product.
- A measured boom should match a mode within about 5%. If not, suspect a machine.

## Mistakes

- **Egg boxes, thin foam and carpet for bass.** They absorb the treble only.
- **Covering everything.** It goes dull and still booms.
- **Trusting one number for a panel.** NRC averages 250 to 2,000 Hz, so it hides the bass.
- **Measuring at one seat.**
- **Fixing a noisy meeting room with panels** when the fan is the problem.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Fire | Exposed foam with no room test, or the wrong kind of test | `BLOCKER` | Rule 2 |
| Hanging | A panel overhead with no rated fixing or second support, or across a sprinkler or exit | `BLOCKER` | Rule 3 |
| Purpose | Absorbers sold to stop sound getting through | `BLOCKER` | Rule 1 |
| Formula | Reverberation time quoted below the Schroeder frequency | `GAP` | Rule 4 |
| Coefficients | Values over 1 in Eyring | `GAP` | Rule 6 |
| Correction | Boost into a deep, narrow dip | `GAP` | Rule 12 |

## Why

### Move things before buying things

- **The advice:** seat, loudspeakers and furniture first.
- **The reason:** a null or a peak belongs to a place, so moving is free treatment.
- **What others do, and why:** they buy a foam kit, because it looks like a studio.
- **What it costs:** an hour.
- **When to choose differently:** positions are fixed. Then thickness comes first.

### Spread the absorption around

- **The advice:** some on the walls, even at the cost of ceiling.
- **The reason:** sound that never meets the soft surface keeps going.
- **What others do, and why:** all on the ceiling, since it's clear and safe from hands.
- **What it costs:** wall space.
- **When to choose differently:** a full, furnished room already scatters.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `roo-foam` | How fast bare foam lights | [NIST, The Station fire](https://www.nist.gov/disaster-failure-studies/station-nightclub-fire-2003) | "A non-fire retarded foam sample purchased by NIST ignited within 10 seconds when exposed to a pyrotechnic device" | 2026-12-29 | 2028-12-29 |
| `roo-fire` | The kind of test | [Seattle Building Code 2021](https://www.seattle.gov/documents/Departments/SDCI/Codes/SeattleBuildingCode/2021SBCChapter26.pdf) | "specifically approved based on large-scale tests such as, but not limited to, NFPA 286" | 2026-12-29 | 2027-12-29 |
| `roo-schroeder` | Where modes take over | [TU Berlin, Room Acoustics notes](https://arxiv.org/pdf/2111.01900) | "Schroeder frequency indicates roughly the low-frequency range in which resonant behaviour of a room can be pronounced and perceivable" | 2026-12-29 | 2028-12-29 |
| `roo-uneven` | One soft surface | [TU Berlin, Room Acoustics notes](https://arxiv.org/pdf/2111.01900) | "If all other surfaces are much less absorbing, sound fields in these rooms are not diffuse in general" | 2026-12-29 | 2028-12-29 |
| `roo-over-one` | Values above 1 | [Rindel, Acoustics, 2025](https://odeon.dk/pdf/A34-applsci-Acoustics-2025-7-53_Absorption.pdf) | "it is typical that values above 1 are truncated to 1" | 2026-12-29 | 2028-12-29 |
| `roo-corner` | Corners, even field | [Aalto, 2019](https://acris.aalto.fi/ws/portalfiles/portal/38649714/acoustics_01_00038_1.pdf) | "absorption material is less efficient if it is mounted to the corners or on the edges between the walls and ceiling" | 2026-12-29 | 2028-12-29 |
| `roo-mode` | Against a mode | [Aalto, 2019](https://acris.aalto.fi/ws/portalfiles/portal/38649714/acoustics_01_00038_1.pdf) | "was found at one of the surfaces causing the modes" | 2026-12-29 | 2028-12-29 |
| `roo-eq` | What correction can do | [REW help](https://www.roomeqwizard.com/help/help_en-GB/html/iseqtheanswer.html) | "The best we can do is deal with the broad, shallow dips and work on the peaks." | 2026-12-29 | 2027-12-29 |
| `roo-early` | Early reflections | [Bradley, Canadian Acoustics](https://jcaa.caa-aca.ca/index.php/jcaa/article/download/1445/1189/1579) | "early reflection energy can increase effective speech levels in rooms by as much as 9 dB" | 2026-12-29 | 2028-12-29 |
| `roo-sti` | STI bands | [NTi Audio](https://www.nti-audio.com/en/know-how/how-do-we-measure-speech-intelligibility-sti) | "0.45 … 0.6 fair 0.6 … 0.75 good" | 2026-12-29 | 2027-12-29 |
| `roo-edition` | The current STI edition | [IEC 60268-16:2020, preview](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec60268-16%7Bed5.0%7Db.pdf) | "This fifth edition cancels and replaces the fourth edition published in 2011" | 2026-12-29 | 2027-12-29 |
| `roo-class` | Classrooms | [ICC, Building Safety Journal](https://www.iccsafe.org/building-safety-journal/bsj-technical/classroom-acoustics-educational-environment-design-not-just-background-noise/) | "maximum reverberation time (0.6 to 0.7 seconds) and background noise (35 dBA/55 dBC) for unoccupied classrooms" | 2026-12-29 | 2027-12-29 |
| `roo-screens` | Screens | [UFC 3-450-01, 2022](https://www.wbdg.org/FFC/DOD/UFC/ufc_3_450_01_2022.pdf) | "Where noise reduction values of 20 to 30 dB are desired, partial-height partitions would be useless." | 2026-12-29 | 2028-12-29 |
| `roo-sweep` | Sweeps | [Farina, 134th AES Convention](https://www.angelofarina.it/Public/Papers/134-AES00.PDF) | "The preferred technique is to employ a single, very long, logarithmic sine sweep" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, UFC; Seattle's code | Fire, screens | US government; public law |
| TU Berlin, Rindel, Aalto | Reverberation, absorbers | TU Berlin's own terms; the rest CC BY |
| Bradley, Farina, REW, NTi, ICC, IEC | Speech, measuring | Copyrighted, short quotes |

The standards for reverberation, absorption, classrooms and STI are sold and weren't read in full.
The absorber and STI tables are sums made here, and real panels differ. No acoustics engineer has
reviewed this.
