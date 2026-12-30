# Noise control

Read this for making something quieter: a neighbor's or a machine's noise, a wall, door or window
that lets sound through, STC and Rw, bass through a floor, an enclosure, isolators, fans and ducts,
NC and RC, a noise complaint or a local code, and when a person's exposure at work needs a program.

`room-acoustics` takes how a room sounds inside, `hearing-and-perception` what noise does to
hearing. It builds on `acoustics` for levels, background and barriers, `room-acoustics` for
absorption, `dynamics-and-vibration` for isolator sums and the frequency ratio, `machine-safety` for
what a hearing program holds, and `engineering-materials` for rubber and foam that creep.

## Rules

### Find the path before buying anything

1. **Source, then path, then receiver, in that order.** Slow it, balance it, soften the impact or
   fix the air leak first. A fan's noise, on the same duct, rises with about the fifth power of its
   speed: 20% slower is 5 dB, 30% is 8.
2. **Cut the loudest path, and only that one, until another takes over.** Of 80, 74 and 70 dBA at
   one ear, removing the 74 and 70 completely gains 1.3 dB. Taking 10 dB off the 80 gains 4.8.
3. **Airborne or structure-borne? Test it.** Loosen a pipe clamp, or set the machine on a soft
   pad, by its maker's rules. Lock out power and let the pressure off before each change, and never
   run it hanging or on jacks. If the far room gets
   quieter, the path is solid, and a heavier wall won't help.

| Treatment | Works on | Stops when |
|---|---|---|
| More mass | Airborne sound, 6 dB per doubling of mass or of frequency | Near the critical frequency, and in bass, where the start is so low |
| Two leaves with an air space | Airborne, well above its resonance | At or below the resonance, or where anything rigid joins the leaves |
| Sealing | Any wall or enclosure | Never skip it: it's first, and the cheapest |
| Isolators | Structure-borne | Pipes, conduit or bolts bridge them, or the floor is as soft as the mount |
| Absorption in the room | Sound that has bounced | Near the source, where most arrives direct |
| Enclosure | One machine | It's unlined, leaks, or holds heat in |
| Silencer | Air paths | Air is too fast through it and makes its own noise |

### Walls, doors and leaks

4. **For a single leaf, loss is near 20 log(m f) − 48 dB,** m in kg/m². Drywall at 10 kg/m² gives 26
   dB at 500 Hz, 14 at 125 and only 4 at 40.
5. **Each sheet has a note it lets through.** The critical frequency is about 15,200/mm for glass,
   12,700 for steel and 39,000 for drywall (fact `noi-mam`'s table). Glass worked out from its
   stiffness gives 12,000, so expect 2,000 to 2,530 Hz at 6 mm. Panes of different thickness don't
   share one. Two layers screwed together keep the thin sheet's note. Glued rigidly, they act as one
   thick sheet, with a lower one.
6. **Two leaves and air are a mass on a spring.** The resonance is 60 √((m1 + m2)/(m1 m2 d)) Hz with
   d in meters, about 50 in place of 60 when the cavity is filled. Aim under 80 Hz (fact `noi-mam`).
   Anything rigid across the gap short-circuits it: use separate studs or resilient clips, and watch
   for one long screw.
7. **Don't put a third leaf in the middle.** The same sheet added to an outer face lowers the
   resonance. In the middle it leaves that resonance and adds a higher one. Walls with a small empty
   middle cavity lost up to 10 rating points (fact `noi-triple`).
8. **Close holes first.** A gap of a tenth of one percent of the area holds any wall to about STC 30
   (fact `noi-leak`). Seal the full edge with sealant that stays soft, back-to-back outlets and pipe
   holes included. A fire-rated wall needs a listed firestop there, not ordinary sealant.
   Never seal the air supply of anything that burns fuel.
9. **The door decides.** One went from STC 15, unsealed, to 27 (fact `noi-door`).
   Work out the two together before upgrading the wall. A fire or exit door takes only seals listed
   for it, and must still latch by itself and open freely.
10. **STC and Rw cover the middle of the range.** STC is rated from 125 to 4,000 Hz, Rw from 100 to
    3,150. For music, trucks or machines, ask for the loss in each band down to 50 Hz. Rw + Ctr
    weighs bass more. Footsteps have their own rating.
11. **A laboratory number isn't a building.** Sound flanks through the floor, ceiling void, side
    walls and ducts. Expect 5 points less when well built (own judgment). Codes set a minimum
    between homes: read your own.
12. **Foam on the wall doesn't stop a neighbor's noise.** It's too light.

### Machines, enclosures and isolators

13. **Line the enclosure.** Closing the gaps without lining can raise the noise at the operator
    (fact `noi-line`), since sound builds up inside. Worked out for 30 dB walls, lining gave 11 dB
    more. Leaving 1% open took 10 back.
14. **Before an enclosure, work out its heat, access, fire load and controls.** Air needed, in m³/s,
    is watts of heat over 1,200 times the rise allowed in °C: 5 kW and 10 °C need 0.42. Openings get
    lined, bent ducts. Never enclose fuel, dust or a motor without its maker or an engineer, and
    never defeat a guard, an exhaust or an alarm for quiet.
15. **Choose isolators by sag and frequency ratio, from `dynamics-and-vibration`.** What acoustics
    adds: steel springs pass high frequencies, so put a rubber pad in series (fact `noi-spring`).
    Upper floors need more sag. A bolt straight through a pad cancels it (fact `noi-bolt`): use a
    sleeve and a washer. Put soft links in every pipe, duct and conduit.
16. **Don't soften the feet of a machine the maker wants anchored.** It may walk or tip.
17. **Treating a shop's ceiling helps far away, not at the machine.** Only bounced sound changes
    (fact `noi-reverb`). Going from 50 to 200 m² of absorption gives 6 dB across the shop and 1.3 at
    1 m from a machine on the floor.

### Fans, ducts and rooms

18. **Quiet air is slow air.** Straight duct for two or three diameters each side of the fan, gentle
    bends, dampers well back from the grille. HSE says a lined bend can often take 10 to 20 dB off,
    though little of that is bass. A silencer costs pressure, and one too small makes noise of its
    own.
19. **NC is read from the worst single band, so it hides rumble** (fact `noi-nc`). It says
    nothing below 63 Hz. RC Mark II starts at 16 Hz, and says whether a room rumbles, roars or
    hisses.  Aim for about NC 30 in an office.
20. **A duct joining two rooms is a hole in the wall between them.** Line it.

### Neighbors and codes

21. **In the US, noise limits are state and local** (fact `noi-local`). Read yours for the number,
    the place, day and night hours, slow or fast, average or maximum, and the tone rule. One
    California town takes 5 dB off its limits for a steady tone or a repeated bang (fact
    `noi-tone`).
22. **Log it before you argue:** dates, times, the source, readings with it on and off, and the
    wind. Talk first. An official's reading decides.

### People at work

23. **`machine-safety` has the program. These are the parts of the sum people get wrong,** for
    general industry under 29 CFR 1910.95. Construction differs.

    | Question | Counts | Exchange | Line |
    |---|---|---|---|
    | Is a hearing program due? | 80 to 130 dBA (fact `noi-80`) | 5 dB | 85 dBA over 8 h, a 50% dose |
    | Is the legal limit passed? | 90 dBA and up, by Table G-16 | 5 dB | 90 dBA over 8 h, a 100% dose |
    | What does NIOSH advise? | 80 dBA and up | 3 dB (fact `noi-niosh`) | 85 dBA over 8 h |

    **Two ceilings sit above any sum:** 115 dBA slow, for a quarter of an hour at most (fact
    `noi-g16`), and 140 dB peak for bangs. Five minutes at 120 dBA works out as a 67% dose, and it's
    still over. The program's sum ignores ear protection (fact `noi-ppe`). Meet the law, and aim for
    NIOSH's.
24. **Don't subtract the whole NRR.** From a dBA level, OSHA's appendix takes 7 off the rating first
    (fact `noi-nrr`), and people in real work get less still. NIOSH calls fit testing each person
    the best check (fact `noi-fit`), and wants plugs under muffs at 100 dBA and over. Too much
    protection hides warnings.

A complaint of ringing or muffled hearing goes to a doctor or audiologist. An industrial hygienist
measures doses. A licensed engineer signs a floor, a roof mount or a rated wall.

### Worked examples

Each was solved two ways. The numbers are made up.

- **10 m² of wall at 50 dB, and beside it a 2 m² door at 30,** is **37.6 dB** together. Wall to 60:
  **37.8**. Door to 40: **46.0**. Leave the first door and open a 0.01 m² gap: **30.0**.
- **Two drywall leaves of 10 kg/m², 90 mm apart** resonate at **89 Hz**. A second layer on one face
  brings it to **77**. The same layer in the middle gives **89 and 155**.
- **4 h at 95 dBA, 3 h at 88, 1 h at 78.** The legal dose is **100%**, counting only the 95. The
  program's is **128%**, a time-weighted 91.8. NIOSH's is **579%**.

```python
import math


def together(*parts):
    """Loss of a wall made of (area, loss) parts, in one band."""
    through = sum(area * 10 ** (-loss / 10) for area, loss in parts)
    return -10 * math.log10(through / sum(area for area, _ in parts))


def dose(shifts, line, exchange, counted_from):
    if max(level for level, _ in shifts) > 115:
        raise ValueError("over 115 dBA: no dose makes that right")
    return 100 * sum(
        hours / (8 / 2 ** ((level - line) / exchange))
        for level, hours in shifts
        if level >= counted_from
    )


assert round(together((10, 50), (2, 30)), 1) == 37.6
assert round(together((9.99, 50), (2, 30), (0.01, 0)), 1) == 30.0
day = [(95, 4), (88, 3), (78, 1)]
assert round(dose(day, 90, 5, 90)) == 100
assert round(dose(day, 90, 5, 80)) == 128
assert round(dose(day, 85, 3, 80)) == 579
```

### Second checks

- Do the sums in bands, then weight and add.
- A light on one side at night finds gaps: where it shows, sound passes.

## Mistakes

- **Adding STC numbers.** Two of 35 aren't 70.
- **Judging a cure by ear a week later.** Measure, same spot, same load.
- **Noise-canceling headphones as protection.** Only a labeled protector counts.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Safety | An enclosure or silencer that hides an alarm, traps heat or defeats a guard | `BLOCKER` | Rule 14 |
| Exposure | Loud work with no dose, 80 to 90 dBA left out, or a dose that hides 115 dBA or more | `BLOCKER` | Rule 23 |
| Leaks | A better wall bought before the door and gaps are sealed | `GAP` | Rules 8 and 9 |
| Bass | STC offered as the answer to music or a machine | `GAP` | Rule 10 |
| Code | A limit quoted with no place, time or tone rule | `GAP` | Rule 21 |

## Why

### Seal, then mass, then separation

- **The advice:** in that order, measuring between.
- **The reason:** an open path sets the total, so anything else is wasted until it's shut.
- **What others do, and why:** they add drywall, since it shows.
- **What it costs:** patience.
- **When to choose differently:** you're building anyway. Do all three at once.

### Quiet the machine before protecting the person

- **The advice:** controls first, protectors for what's left.
- **The reason:** a control works on everyone all day. A plug works when it's in, and fits.
- **What others do, and why:** they hand out plugs, which cost cents.
- **What it costs:** downtime.
- **When to choose differently:** while the control is on order. Protect people now.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `noi-mam` | Resonance under 80 Hz | [NRC Canada, CBD-239](https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd239_e.html) | "partitions should be designed so that the mass-air-mass resonance is below 80 Hz" | 2026-12-29 | 2028-12-29 |
| `noi-triple` | A leaf in the middle | [Canadian Acoustics](https://jcaa.caa-aca.ca/index.php/jcaa/article/download/2760/2486/3416) | "was demonstrated to reduce the rating by up to 10 points" | 2026-12-29 | 2028-12-29 |
| `noi-leak` | A small gap | [NRC Canada, CBD-186](https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd186_e.html) | "one-tenth of one per cent of a partition area will limit the effective STC to about 30" | 2026-12-29 | 2028-12-29 |
| `noi-door` | Sealing a door | [NRC Canada, CBD-51](https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd051_e.html) | "STC-15 for a swinging door with clearance all around to STC-27 for the same door completely sealed" | 2026-12-29 | 2028-12-29 |
| `noi-line` | Unlined guards | [HSE, top 10 techniques](https://www.hse.gov.uk/pubns/top10noise.pdf) | "Failure to line the inside of the guards could result in an increase in noise at the operator's position" | 2026-12-29 | 2028-12-29 |
| `noi-bolt` | Bolts through pads | [HSE, top 10 techniques](https://www.hse.gov.uk/pubns/top10noise.pdf) | "resulting in no isolation" | 2026-12-29 | 2028-12-29 |
| `noi-spring` | Springs pass high notes | [UFC 3-450-01, 2022](https://www.wbdg.org/FFC/DOD/UFC/ufc_3_450_01_2022.pdf) | "Springs transmit high-frequency structure borne noise" | 2026-12-29 | 2028-12-29 |
| `noi-reverb` | Absorption in a shop | [HSE, workplace design](https://www.hse.gov.uk/noise/goodpractice/workplacedesign.htm) | "will only affect the reflected, reverberant sound" | 2026-12-29 | 2028-12-29 |
| `noi-nc` | NC and rumble | [UFC 3-450-01, 2022](https://www.wbdg.org/FFC/DOD/UFC/ufc_3_450_01_2022.pdf) | "the NC rating method fails to properly address this issue" | 2026-12-29 | 2028-12-29 |
| `noi-local` | Who sets limits | [EPA, Title IV](https://www.epa.gov/clean-air-act-overview/clean-air-act-title-iv-noise-pollution) | "primary responsibility of addressing noise issues was transferred to State and local governments" | 2026-12-29 | 2027-12-29 |
| `noi-tone` | One town's tone rule | [Arcata, California, 4-3](https://codepublishing.com/CA/Arcata/html/Arcata04/Arcata0403.html) | "shall be reduced by five dB" | 2026-12-29 | 2027-12-29 |
| `noi-80` | What the program counts | [29 CFR 1910.95](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-G/section-1910.95) | "sound levels from 80 decibels to 130 decibels shall be integrated into the noise measurements" | 2026-12-29 | 2027-12-29 |
| `noi-g16` | The ceiling for bangs, beside Table G-16's 115 dBA | [29 CFR 1910.95](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-G/section-1910.95) | "Exposure to impulsive or impact noise should not exceed 140 dB peak sound pressure level." | 2026-12-29 | 2027-12-29 |
| `noi-ppe` | No credit for protectors | [29 CFR 1910.95](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-G/section-1910.95) | "without regard to any attenuation provided by the use of personal protective equipment" | 2026-12-29 | 2027-12-29 |
| `noi-nrr` | The A-weighted method | [29 CFR 1910.95, appendix B](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-G/section-1910.95) | "Subtract 7 dB from the NRR." | 2026-12-29 | 2027-12-29 |
| `noi-niosh` | NIOSH's exchange rate | [NIOSH, noise](https://www.cdc.gov/niosh/noise/about/noise.html) | "For each 3 dBA increase in noise level, NIOSH recommends reducing the exposure duration by half." | 2026-12-29 | 2027-12-29 |
| `noi-fit` | Fit testing | [NIOSH, hearing protection](https://www.cdc.gov/niosh/noise/prevent/ppe.html) | "individual hearing protector fit testing is the best way to check" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| eCFR, NIOSH, EPA, UFC | Exposure, limits, plant noise | US government |
| NRC Canada, Canadian Acoustics | Walls, doors, leaks | Copyrighted, short quotes |
| HSE | Machines and shops | Open Government Licence |

The STC, Rw, NC and RC standards are sold and weren't read. No acoustics engineer, hygienist or
audiologist has reviewed this.
