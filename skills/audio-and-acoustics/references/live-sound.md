# Live sound

Read this for sound in front of people: a meeting, a service, a band or an outdoor event. It covers
howling microphones, where loudspeakers go, delays, legal radio microphones, monitors, checks
before the doors open, and hybrid meetings that echo.

This is a working level. Arenas, anything hung over people, power distribution and emergency voice
systems need specialists, named below. `room-acoustics` holds echo and speech clarity in a hall,
`recording-and-mixing` mic choice and placement, and `noise-control` the neighbors. It builds on
`acoustics` for levels and distance, `hearing-and-perception` for how delays are heard,
`loudspeakers-and-microphones` for balanced lines and hum, `circuits-and-motors` for power and
`machine-safety` for the crew's hearing.

## Rules

### People first

1. **Nothing goes over people unless a qualified rigger hung it.** A stage roof needs its
   engineer's wind plan, and someone who can stop the show.
2. **Thunder stops an outdoor show.** Everyone goes into an enclosed building or a hard-topped
   vehicle, never a tent or the stage roof, until 30 minutes after the last of it (fact
   `liv-thunder`).
3. **A generator runs outside, 20 feet or more from any building** (fact `liv-generator`), exhaust
   pointed away. Never plug one into a wall outlet. Three-phase or tied-in power is an
   electrician's. Outdoors or anywhere damp, every outlet the
   crew or band touches needs ground-fault protection (GFCI). Never lift an earth to cure hum.
4. **The show's sound system isn't the alarm.** Emergency voice systems are a licensed trade. One
   US military standard wants the design supervised by a fire protection engineer or someone of
   listed, similar standing (fact `liv-designer`).
   Never mute or work around one. Ask the alarm contractor to have it mute the show.

### Howling

5. **Work out the gain before buying anything.** With distances in one unit, omnidirectional parts
   and no echo (fact `liv-pag`):

   - Gain you have = 20 log(D0 × D1 / (Ds × D2)) − 10 log(open mics) − 6
   - Gain you need = 20 log(D0 / the distance it should sound like)

   Ds is talker to mic, D0 talker to the farthest listener, D1 mic to loudspeaker, D2 loudspeaker
   to that listener. Echo lowers it. Directional parts add a few dB.
6. **Then fix it in this order:** mic closer (half the distance, 6 dB), fewer open mics (half as
   many, 3 dB), loudspeaker nearer the listeners and farther from the mic, then a directional mic
   with its dead side to the loudspeaker. **A bigger amplifier adds none.**
7. **Ring out last, and little.** With the room empty and ears protected, raise one mic slowly
   until it starts to ring, and cut that frequency 3 to 6 dB with a narrow filter. Stop after three
   or four (own judgment): past that you're cutting the voice.

### Where loudspeakers go

8. **Subwoofers left and right make a loud strip down the middle and holes beside it.** Spaced 10
   m, the first hole at 60 Hz is 17° off center. EQ can't fill it (fact `liv-comb`), and delaying
   one side only moves the strip. Put them together, or in a line no more than half a wavelength
   apart: 2.1 m at 80 Hz.
9. **Delay a far loudspeaker by its distance, plus 5 to 15 ms.** A copy 5 to 35 ms late leaves the
   sound coming from the stage (fact `liv-haas`), unless it's much louder. Count the delay the
   processors already add.
10. **A cooling evening eats that margin.** For a tower 50 m out, going from 30 °C to 12 makes the
    stage's sound 4.5 ms later, so a 5 ms margin all but vanishes. Reset it after sunset, or start
    with 10 ms or more.

### Radio microphones and the law

This is the United States' law. Elsewhere, ask the regulator first.

11. **Go by the frequency on the transmitter, not by the seller.**

    | Band, MHz | No license | Licensed |
    |---|---|---|
    | TV channels 2 to 36, where unused nearby | 50 mW (fact `liv-power`) | 50 mW below 470, 250 above |
    | 614 to 616, 657 to 663 | 20 mW (fact `liv-gap`) | Not a licensed band |
    | 653 to 657 | Not allowed | 20 mW |
    | 617 to 652, 663 to 698 | **Illegal** (fact `liv-gone`) | **Illegal** |
    | 941.5 to 944, 944 to 952, 952.85 to 956.25, 956.45 to 959.85, 6,875 to 6,900, 7,100 to 7,125 | Not allowed | 1 W (fact `liv-watt`) |
    | 1,435 to 1,525 | Not allowed | 250 mW, coordinated first |

    The 50 and 20 mW figures are radiated power (EIRP), and the 250 mW is at the antenna socket.
    Unlicensed systems also run in 902 to 928 MHz, 1.92 to 1.93 GHz and 2.4 GHz, with their own
    limits. Transmitters for assistive listening have 72 to 73, 74.6 to 74.8 and 75.2 to 76 MHz (47
    CFR 15.237). A frequency on none of these lists isn't proved illegal: look it up. Licenses go to
    broadcasters, producers, and venues or sound companies that routinely use 50 or more (fact
    `liv-fifty`). In-ear transmitters and wireless intercoms follow the same rules. Wideband systems
    (WMAS) are legal too, under limits of their own.
12. **Two transmitters make a third frequency.** The worst clashes are at 2a − b and a + b − c, so
    evenly spaced channels always hit each other. Keep every product 250 kHz from every channel
    (fact `liv-guard`) with a coordination program, or use one maker's preset group.
13. **Scan at the venue on the day,** with the video wall and lights on. Then switch on every
    transmitter at once and walk the stage. Keep receiving antennas in clear view of it.

### Levels and ears

14. **The audience's ceiling is 100 dB LAeq over 15 minutes** (fact `liv-venue`), from the World
    Health Organization. It's a limit, not a target, and local law may be lower.
15. **For crew and players, 100 dBA uses up a day in 15 minutes,** by NIOSH's advice to musicians
    (fact `liv-musician`), and 94 in an hour. OSHA's legal limit is looser: two hours at 100.
    Employers start with the program in `machine-safety`.
16. **In-ears protect only when turned down, limited and both in.** One out means the other goes
    up.

### Before the doors open

17. **Line check, sound check, whole band, then plain speech heard from the worst seat.** Mute what
    isn't in use, start on fresh batteries, and keep a wired mic ready.
18. **For paging, more quiet loudspeakers near people beat a few loud ones.** In an echoing room,
    louder isn't clearer: `room-acoustics` has the measure.

### Hybrid meetings

19. **Far-end people who hear themselves are hearing your room.** Whoever hears the echo isn't
    causing it.
20. **Use one echo canceler, and feed it everything the room's loudspeakers play from the far
    end.** Two in a chain fight. Send the far end a mix without its own voice, and mute every
    laptop but one.
21. **Turn echo and noise processing off for music.** The internet's rules for browser calls say
    apps should allow it (fact `liv-aec`). Then wear headphones, or the echo returns.

### Worked examples

Each was solved two ways. The numbers are made up.

- **A hall.** Talker 0.6 m from the mic, four mics open, loudspeaker 4 m from the mic and 9 m from
  the last row, which is 12 m from the talker and should hear a voice as if at 3 m. You have **7.0
  dB** and need **12.0**. Mics at 0.3 m give 13.0. So does opening one at a time.
- **Two subwoofers 10 m apart, heard 25 m out.** The 60 Hz hole is **7.6 m** off center, 26 dB
  below the middle.
- **Mics at 518.2, 518.6 and 519.0 MHz.** 2 × 518.6 − 518.2 = **519.0**, a direct hit. At 518.2,
  518.7 and 519.8, nothing comes within 250 kHz.

### Second check

Halving Ds, or doubling D1 alone, must each add 6 dB. If either takes 6 away, the sum is upside
down.

## Mistakes

- **"It's only 50 mW, and nobody complained."** The band decides, not the power.
- **One mic for four panelists,** at arm's length. Distance is what howls.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Overhead | A load over people, no qualified rigger named | `BLOCKER` | Rule 1 |
| Power | A generator near a door, or fed into a wall outlet | `BLOCKER` | Rule 3 |
| Alarm | A show system used or muted as an alarm by the crew | `BLOCKER` | Rule 4 |
| Radio | A transmitter outside its legal bands | `BLOCKER` | Rule 11 |
| Clashes | No list of every frequency | `GAP` | Rule 12 |
| Feedback | New equipment bought with no gain sum | `GAP` | Rules 5 and 6 |
| Levels | A loud event with no measured level | `GAP` | Rules 14 and 15 |

## Why

### Move the mic before buying equipment

- **The advice:** closer mics, fewer open, loudspeakers moved. Then filters.
- **The reason:** feedback is a loop, and geometry sets its limit. Power isn't in the formula.
- **What others do, and why:** they buy a feedback suppressor, since that needs no talk with the
  presenter.
- **What it costs:** a headset mic, and that talk.
- **When to choose differently:** a play whose mics can't be close. Use automatic mixing and more
  loudspeakers near the seats.

### Write every frequency down

- **The advice:** one list, checked against the law and against itself.
- **The reason:** a clash comes only when all are on, which is during the show.
- **What others do, and why:** they scan one receiver at a time, by its button.
- **What it costs:** an hour.
- **When to choose differently:** two mics in one maker's group need only a scan.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `liv-thunder` | Wait 30 minutes | [National Weather Service](https://www.weather.gov/safety/lightning-outdoors) | "wait 30 minutes after the last rumble of thunder" | 2026-12-29 | 2028-12-29 |
| `liv-generator` | 20 feet | [CPSC, 2022](https://www.cpsc.gov/s3fs-public/468_WhattoKnowGenerators_2022_v5.pdf) | "outside only, at least 20 feet away from the house" | 2026-12-29 | 2028-12-29 |
| `liv-designer` | Who designs voice alarms | [UFC 4-021-01, 2010](https://www.wbdg.org/FFC/DOD/UFC/ufc_4_021_01_2008_c1.pdf) | "under the supervision of a registered fire protection engineer" | 2026-12-29 | 2027-12-29 |
| `liv-pag` | The gain formula | [Shure calculator](https://www.shure.com/en-US/support/tools/pag-nag-calculator) | "PAG=20logD1 –20logD2 +20logD0 –20logDS –10logNOM-6" | 2026-12-29 | 2028-12-29 |
| `liv-comb` | EQ can't fill a hole | [ProSoundWeb](https://www.prosoundweb.com/the-power-alley-discussion-solutions-to-the-troubling-interaction-of-subwoofers/) | "Comb filtering cannot be corrected by using equalization" | 2026-12-29 | 2028-12-29 |
| `liv-haas` | The delay window | [Sabine, at Purdue](https://engineering.purdue.edu/ece40020/References/The-Digital-Delay-Advantage.pdf) | "somewhere between 5 to 35 milliseconds" | 2026-12-29 | 2028-12-29 |
| `liv-power` | TV bands | [47 CFR 15.236](https://www.ecfr.gov/current/title-47/section-15.236) | "Wireless microphones: 50 mW EIRP." | 2026-12-29 | 2027-06-29 |
| `liv-gap` | The gaps | [47 CFR 15.236](https://www.ecfr.gov/current/title-47/section-15.236) | "600 MHz guard band and the 600 MHz duplex gap: 20 mW EIRP." | 2026-12-29 | 2027-06-29 |
| `liv-watt` | The licensed bands above TV | [47 CFR 74.861](https://www.ecfr.gov/current/title-47/section-74.861) | "the maximum transmitter power which will be authorized is 1 watt" | 2026-12-29 | 2027-06-29 |
| `liv-gone` | Closed to microphones | [FCC guide](https://www.fcc.gov/sites/default/files/operation_of_wireless_microphones.pdf) | "are no longer available for wireless microphone operations" | 2026-12-29 | 2027-06-29 |
| `liv-fifty` | Who can be licensed | [47 CFR 74.832](https://www.ecfr.gov/current/title-47/section-74.832) | "routinely uses 50 or more low power auxiliary station devices" | 2026-12-29 | 2027-06-29 |
| `liv-guard` | Spacing | [Shure](https://www.shure.com/en-US/insights/all-about-wireless-intermodulation-distortion) | "a minimum margin of 250kHz between any 3rd order IM product" | 2026-12-29 | 2028-12-29 |
| `liv-venue` | A limit, not a target | [ITU-T, on WHO's standard, 2024](https://www.itu.int/dms_pub/itu-t/opb/tut/T-TUT-EHT-2024-3-PDF-E.pdf) | "Sound level below 100 dB LAeq, 15 min" | 2026-12-29 | 2027-12-29 |
| `liv-musician` | A day's dose | [NIOSH 2015-184](https://www.cdc.gov/niosh/docs/wp-solutions/2015-184/pdfs/2015-184.pdf) | "15 minutes 100 dBA" | 2026-12-29 | 2028-12-29 |
| `liv-aec` | Off for music | [RFC 7874](https://www.rfc-editor.org/rfc/rfc7874.txt) | "to be turned off for applications, such as music" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| FCC, NIOSH, CPSC, NWS, Department of Defense | Radio, hearing, power, weather, alarms | US government |
| ITU, IETF, Shure, Sabine, ProSoundWeb | Venue limits, echo, gain, delays, clashes | Copyrighted, short quotes |

The fire alarm code (NFPA 72), rigging standards and WHO's own document weren't read. Licensed
powers are from 47 CFR 74.861, and the bands from 74.802. Uncited advice is this module's judgment.
No licensed or academic expert in live sound has reviewed this.
