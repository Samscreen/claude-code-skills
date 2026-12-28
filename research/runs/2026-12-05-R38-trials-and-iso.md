# Verification: R38 field trials and ISO 9001 (2026-12-05)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US maker of replacement screen media on running a fair paired field trial of screen media, and what ISO 9001 certification takes for a small fabricator. It ran in a session on
2026-12-05, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). It builds on R33 to R37, and "the
fabricator" in the text is the reader. The receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-05) |
|---|---|---|
| ISO 9001:2026 was published on 16 September 2026 | reported by the researcher from iso.org; iso.org refuses scripts, so it isn't re-read here | [ISO 9001:2026](https://www.iso.org/standard/88464.html) |
| The ISO 9001:2026 transition dates, 31 March 2028 and 30 September 2029 | verified, 2026-12-26 | Global ACI |
| Audit days by headcount | verified, 2026-12-26, in the newer document that replaces the one it cites | Global ACI TECH-3-004 |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# R38: Paired field trials of screen media, and ISO 9001 for a small fabricator

Research for the fabricator (a small US maker of replacement screen media and wear parts), run
2026-12-05 (stamp 2026-12-05T20:23Z). Every web source was read 2026-12-05. Primary sources carry
IDs `P..`; secondary sources are marked [S]; reasoning not stated by any source is marked
"(inference)". Earlier research is cited by file and section and not repeated:

- `R33-HFSQ` = `/home/user/claude-code-skills/research/runs/2026-12-04-R33-hardware-finish-safety-quality.md`
- `R33-SM` = `.../2026-12-04-R33-screen-media.md`
- `R33-WM` = `.../2026-12-04-R33-welding-and-materials.md`
- `R34-SNB` = `.../2026-12-04-R34-standards-naming-buying.md`
- `R35-WC` = `.../2026-12-04-R35-welding-codes.md`

---

## Summary

1. **No standard exists for a field trial of screen media** (none found). The defensible method
   is assembled from pieces: tons from the plant's belt scale, hours from the screen's hour meter,
   wear at fixed marked points, sieve analysis by ASTM C136/C136M-25 on samples taken by ASTM
   D75/D75M-19(2026) and split by ASTM C702, and a paired statistical comparison (NIST/SEMATECH
   e-Handbook §7.3.1.1) [P1][P2][P3][P9].
2. **Pair inside one screen for wear, but across whole decks for efficiency.** Side-by-side panels
   on the same deck see the same feed, so they are the fairest wear comparison; the published
   trials that state conditions did exactly this (identical apertures, same positions, feed/center/
   discharge zones) [P12][P13]. But both halves' undersize falls into one chute, so screening
   efficiency and carryover can only be compared deck against deck: alternate whole decks, or use
   two identical screens on a split feed, as one peer-reviewed iron ore trial did [P15]
   (inference for the chute point).
3. **Run until at least one end of life, decided in advance, and replace once.** Trials that
   published conditions ran 8 to 30 weeks, inspected at planned shutdowns, and fitted second
   test panels "to gauge repeatability" [P12][P13]. CSIRO's coal plant studies found aperture
   growth linear with tonnage at the feed end, varying "by a factor of two" with feed and flow,
   and set change-out at a fixed aperture growth (0.4 to 0.9 mm; 1.4 to 1.9 mm) [P11]. Compare
   **wear per ton** and **cost per ton** (media + change-out labor + lost production), not wear
   life in days; NSSGA's guidance names those cost items [P17].
4. **Competitors publish two kinds of proof.** Multiples with no conditions ("seven to nine times
   longer", Haver & Boecker Niagara, 2018) [P18]; and case studies with some conditions: Polydeck
   gives TPH, open area and plugging before and after but no duration [P19]; FLS gives tonnage
   (1.1 million t), run hours (2,622 h) and duration (6 months) [P14]; Columbia Steel gives the
   sample size ("Ten sets ... averaged 35 days ... compared to 19 days") [P20]. None found
   publishes sieve data, measurement points or statistics. A trial reported with those would be
   stronger than anything found (inference).
5. **ISO 9001:2026 is published (16 September 2026) and replaces ISO 9001:2015** [P21][P22].
   Transition (ISO/TC 176): from 31 March 2028 new certificates only to the 2026 edition; 2015
   certificates must transition by 30 September 2029 [P23]. A shop starting now should build to
   the 2026 edition. Clause structure (4 to 10) is unchanged; the changes stress leadership,
   quality culture and ethics, separate risks from opportunities, and add people's awareness
   (clause 7.3) [P22].
6. **Cost and time for 20 to 60 people:** the accredited audit length is set by headcount, not
   by the certification body's whim: 3 audit days initial for 16 to 25 effective personnel, 4 for
   26 to 45, 5 for 46 to 65, surveillance about one third of that each year, recertification
   about two thirds (IAF MD 5:2023, reissued without substantive change as Global
   ACI-TECH-3-004, 10 July 2026) [P24][P25]. At published day rates of $1,200 [P28 S] to
   $2,500 [S6], the initial audit is roughly $3,600 to $12,500 before fees and travel
   (inference). A NIST MEP center quotes registrar fees of $5,000 to $20,000, its own help at
   $1,800 per consultant day, and 6 to 18 months to certify [P26][P27].
7. **What buyers ask for:** a mining-equipment maker's supplier manual (Weir Minerals, 2025)
   expects a QMS "equivalent to ISO 9001" but says third-party registration "is not"
   compulsory, and wants traceability, material test records and first-article reports [P31].
   US aggregate producers' public supplier documents ask for ethics, safety, insurance and
   prequalification (Martin Marietta through Avetta), not ISO 9001 [P32][P33][P34][P35]. MSHA
   requires site-specific hazard training for vendors at a mine site [P37].
8. **A cheaper welding-specific credential exists:** AWS Certified Welding Fabricator, built on
   AWS B5.17 (now 2025, 5th edition), costs $3,205 for the North American initial audit plus
   auditor travel, and $2,775 at the third-year recertification [P38][P39][P40]. ISO 3834-2:2021
   (welding quality) was reconfirmed by ISO on 2026-09-22 [P41]; it matters mainly for European
   buyers (R33-WM §2.4).
9. **Do first, without certifying:** the pieces customers actually check (document and revision
   control, material traceability to mill certs, WPS and welder records, first-article and
   in-process inspection, nonconformance and corrective action, gauge calibration) are the same
   pieces ISO 9001 audits, and R33-HFSQ §4.2 to §4.6 already maps them onto the file server and
   Epicor. A field-trial program is itself a clause 9.1 customer-satisfaction and
   performance-evaluation record (inference).

---

## Part A. Running a paired field trial of screen media

### A1. What exists, and what does not

- **No standard test method for screen media field life was found.** ASTM, ISO and the screen
  makers' material describe sieves, sampling and sieve analysis, not media trials. The pieces:

| Need | Standard or source | What it says (scope, read on the official store page) |
|---|---|---|
| Sieve analysis | ASTM C136/C136M-25 [P1] | "determination of the particle size distribution of fine and coarse aggregates by sieving"; results used "to determine compliance ... with applicable specification requirements and to provide necessary data for control of the production" (5.1). Finer than No. 200 "cannot be achieved by use of this test method alone. Use Test Method C117" (5.2) |
| Fines by washing | ASTM C117-23 [P4] | Wet sieving before C136; results reported with C136 |
| Sampling | ASTM D75/D75M-19(2026) [P2] | Sampling "for ... Control of the product at the source of supply"; "Sampling is equally as important as the testing" (4.1) |
| Splitting to test size | ASTM C702/C702M-18 [P3] | Three reduction methods; "Failure to carefully follow the procedures ... could result in providing a non-representative sample" (4.1). A later reapproval was not checked |
| Test sieves | ASTM E11-24 [P5] | Woven wire test sieves 125 mm to 20 µm; tolerances on average, maximum and standard deviation of openings |
| Moisture (blinding conditions) | ASTM C566-19 [P6] | Total evaporable moisture by drying |
| Plate thickness | ASTM E797/E797M-21 [P7] | Ultrasonic pulse-echo thickness; "primarily for flat components with parallel surfaces" (1.3) |
| Comparing two media | NIST/SEMATECH e-Handbook §7.3.1.1 [P9] | Paired data: "the i-th measurement on the first sample is naturally paired with the i-th measurement on the second"; test on the differences, t = d̄ / (s_d/√N) |

- **Public procedures with the numbers C136 leaves to the standard.** WAQTC FOPs adopted by
  state DOTs are free official documents:
  - Minimum dry test mass for gradation (FOP for AASHTO T 27/T 11, WSDOT Materials Manual
    M 46-01.48, January 2026): 3/4 in. nominal maximum size 5,000 g (11 lb); 1 in. 10,000 g
    (22 lb); 1 1/2 in. 15,000 g (33 lb); 2 in. 20,000 g (44 lb); 3 in. 60,000 g (130 lb) [P8].
    Note WSDOT's own errata table differs (for example 1 in. at 13 lb); use the customer's
    state agency table when the product is DOT material [P8].
  - Field sample size and conveyor sampling (FOP for AASHTO R 90, Oregon DOT 2022 manual):
    3/4 in. 25,000 g (55 lb); 1 1/2 in. 75,000 g (165 lb); stop the belt, use a template, "Obtain
    at least three approximately equal increments"; or pass a cutter "through the full stream ...
    at least twice"; "Avoid sampling at the beginning or end of the aggregate run"; "Determine
    the time or location for sampling in a random manner" [P10].
- The aggregate standard used is the customer's: ASTM C136 or AASHTO T 27 for DOT products.
  Sieve analysis checks the product against a spec band; it does not by itself give screening
  efficiency, which needs feed, overs and unders (A4).

### A2. What to measure

| Quantity | How | Why it matters | Source |
|---|---|---|---|
| **Tons through the deck** | Plant belt-scale totalizer on the screen feed, read at each inspection; if no scale, truck or loader-bucket tally (weaker) | The denominator of every fair comparison; days and hours hide feed-rate differences | ACARP C13057 measured wear "as a function of time and tonnage" [P11]; FLS reported 1.1 million t [P14] |
| **Hours run** | Screen motor or engine hour meter | Cross-check on tons; gives TPH | FLS: "total screen run hours amounted to 2,622 hours" [P14] |
| **Wear: opening growth** | Calipers, taper or go/no-go gauge at fixed marked openings; or photograph a fixed area and measure by image | Opening growth is what moves product out of spec | CSIRO image method gives "mean aperture, the standard deviation ... a histogram" and "percent pegging" [P11b] |
| **Wear: thickness or wire diameter** | Plate: ultrasonic gauge (E797) or micrometer at fixed points on ligaments; wire: micrometer on marked wires | Leads opening growth on plate; on wire, NSSGA says check "wire diameter and whether wires are developing a flat top, especially in high wear zones like the feed end and center" | [P7][P17] |
| **Wear: mass loss** | Weigh each panel new and at removal | Whole-panel number that no point measurement misses | FLS: "final weight and volume losses were quantified" [P13] |
| **End of life and failures** | Date, tons, cause (worn to limit, broken wire, crack at hook, hole torn through) | The life number; and breakage shows up before measurable wear on wire | Iron ore trial counted "wear or breakage events" at each inspection [P15] |
| **Change-outs and downtime** | Start and stop time, crew size, reason | Labor and lost production, usually larger than media price | NSSGA: "labor cost for change-outs and cleaning, loss of production during downtime" [P17]; a worked 3-hour change-out losing 900 t is in |
| **Screening efficiency and carryover** | Sieve analysis of feed, overs and unders, same time window | Media that wears slowly but passes less is not better | Formulas in A4 [P16] |
| **Blinding and pegging** | Count blocked openings in a fixed frame area at each inspection, photograph it; record feed moisture (C566) | Self-cleaning wire is bought for this; it must be measured, not described | CSIRO "percent pegging ... has been qualitatively estimated in the past" and now measurable [P11b]; Polydeck reports plugging as a percent [P19] |
| **Conditions** | Feed source and gradation, moisture, TPH, stroke, speed, slope, water sprays, deck position, tension method, who installed | Without these the result cannot be repeated or believed | FLS lists "Feed t/hr, Feed tons, Durability, Efficiency, Cost effectiveness, Panel maintenance effectiveness" [P14] |

### A3. How to pair

- **Wear is not uniform along a deck, so pair by position.**
  - CSIRO: wear rate at the feed end "can vary by a factor of two depending on feed and flow
    conditions" [P11].
  - CSIRO DEM with plant validation: "Wear due to abrasion appears to be dominant in the upper
    half of the screen whereas impact damage is more uniformly distributed" [P42].
  - Chalmers: wear patterns "can appear in a different section of the screen" depending on the
    feeding arrangement, validated with a crushing plant [P43].
- **Pairing options, strongest first:**

| Design | How | Good for | Weakness |
|---|---|---|---|
| **Side by side, same deck, crossover** | Test and control sections on the same deck at the same zone (e.g. left and right at the feed end), swapped sides at the next change-out (inference: the swap cancels uneven feed across the width) | Wear, life, breakage | Cannot separate efficiency: both halves discharge into the same chutes (inference). Hooks and tension must suit both products |
| **Same position, identical dimensions** | Test panels "dimensionally identical in aperture size, aperture positioning and open area to the standard panels" in feed, center and discharge zones [P12][P13] | Isolates the material; FLS's method | If openings or open area differ, wear and capacity differ for that reason alone |
| **Two identical screens, split feed** | "two equal screens ... The feeding of the two sieves is done through the same silo, only with an equal division of flow" [P15] | Wear and efficiency and throughput at once | Needs a plant with twin screens |
| **Alternating whole decks** | Deck A for one life, deck B for the next, same screen | Efficiency and carryover per deck | Feed, season and moisture change between periods; repeat A-B-A-B (inference) |
| **Different screens, same plant** | FLS's iron ore study fitted each supplier's panels "on different screens" [P14] | Many suppliers at once | Screens differ; weakest pairing |

- **Same feed** means the same source, the same crusher setting and the same time window. Log
  any change and treat it as a break in the pairing (inference).
- **Same installation.** Same tension procedure and hook seating for both (R37 deck-tensioning
  work covers tension), and the same crew; record who did it.

### A4. Screening efficiency and carryover from sieve analyses

From Metso's *Crushing and Screening Handbook*, 5th ed. (2011, the maker's handbook, hosted by
AusIMM) [P16]:

- **Undersize recovery** (when the unders are the product):
  E₂ = 100 × (a − b) / [a × (100 − b)] × 100, where a = % undersize in feed and b = % undersize
  in the overs. Worked example in the handbook: a = 90, b = 47 gives E₂ = 90 %.
- **Undersize removal** (when the overs are the product): E₁ = 100 − b.
- **Contamination**, which is what operators call carryover: undersize in the overs,
  "acceptable normal values: 5–20%"; oversize in the unders, "acceptable normal values: 2–10%".
- "In most cases, efficiencies in the 90 to 95% range can be considered commercially perfect."
- The handbook warns that the same screen gives "quite divergent efficiencies, depending on which
  product is considered", and that with less than 20 % oversize or undersize in the feed the
  formulas "do not always reflect actual efficiency".
- A screener maker's white paper adds a practical point: compute the feed by **material balance**
  from the overs and unders and their yields; this "minimizes the effect of sampling error and
  prevents calculations of efficiencies actually greater than 100 percent" [S1].
- University of Alaska's mill-operator course gives the two-product formulas for recovery of
  oversize and undersize and notes that "if no apertures are deformed or broken, then the
  concentration of oversize in the underflow stream is approximately zero" [S2]. The reverse is
  the useful signal for a trial: **oversize appearing in the unders is the first sign a worn or
  broken opening has gone out of spec** (inference).

Practice:
- Sample feed, overs and unders in the **same 30-minute window**, by stopped-belt template or
  full-stream cutter (A1), at random times, at least three increments each [P10].
- Split by C702 to the test mass in A1 and sieve by C136, with C117 washing when the No. 200
  fraction matters [P1][P3][P4].
- Use sieves that bracket the deck's cut: the cut-size sieve and one above and one below
  (inference). R33-SM §5 covers why a screen opening and the same nominal test sieve do not make
  the same cut.
- How many: no source states a number. A workable plan is three sampling events per media
  condition (new, mid-life, near end of life), each a feed-overs-unders set (inference).

### A5. How long, and how many measurements

- **Duration** in published trials:

| Trial | Duration | Inspections | Repeat |
|---|---|---|---|
| FLS coal, drain and rinse screen [P12] | About 18 weeks | First shutdown after 3 weeks' cumulative use, then 5 more weeks | "test panels were replaced with new panels at least once ... to gauge repeatability" |
| FLS SAG discharge screen [P13] | 30 weeks | Every 8 weeks at mill shutdowns | Feed, centre and discharge positions |
| FLS iron ore, multi-supplier [P14] | 6 months; 2,622 h; 1.1 Mt | Not stated | No |
| Iron ore, two screens, split feed (peer-reviewed) [P15] | 30 days planned, extended to 151 days to reach end of life | Same inspection frequency on both lines | No |
| CSIRO coal desliming (ACARP C13057) [P11] | 3 to 3.5 months | Periodic, by image | Plant protocol: change at a set aperture |

- **Rule for the fabricator's trials** (inference from the above):
  - Run until the **shorter-lived product reaches its pre-agreed end-of-life limit at least
    twice**, or the longer-lived product once; report anything beyond that as a projection, and
    label it.
  - Measure **at every planned shutdown, at least weekly** at the start, so the wear-per-ton line
    has five or more points before end of life. CSIRO found that line linear at the feed end
    [P11], so a straight-line fit is defensible there; check it elsewhere.
  - **Fixed points:** three zones along the deck (feed, middle, discharge) by three across (left,
    center, right) per section, the same marked openings or ligaments every time; mark with a
    paint pen on a non-wearing edge and record a sketch (inference).
- **Statistics:** treat each matched pair (same position, same period) as one difference and use
  the paired t-test [P9]. With few pairs the bar is high: the two-sided 95 % critical t is about
  4.30 for 3 pairs, 2.78 for 5, 2.36 for 8 (standard t-table values; NIST handbook Chapter 1
  table). Report the mean ratio and its range, not only a multiple (inference).

### A6. How to compare fairly

Define these before the trial and write them into the trial agreement (inference):

- **End of life:** the opening growth or thickness at which the customer changes media (for
  example CSIRO's protocol: 0.4 mm slots changed at 0.9 mm, 1.4 mm at 1.9 mm [P11]), or
  breakage, or product out of spec, whichever first.
- **Wear rate per ton** = (initial reading − reading) ÷ tons since install, per point.
- **Life in tons** = tons at end of life (or projected from the wear-rate line, labeled).
- **Cost per ton** = (media price + installation labor + downtime hours × value of lost
  production per hour + disposal) ÷ life in tons. NSSGA (article by a screen maker's author):
  cost "shouldn't be reduced to purchasing price versus wear life ... A full cost analysis needs
  to include labor cost for change-outs and cleaning, loss of production during downtime, media
  performance—tons produced, for example—and indirect factors like crusher relief" [P17].
- **Capacity and efficiency at equal open area**, or state the open-area difference: open area
  trades against life ("Increasing open area normally leads to a decrease in wear life",
  Canadian Mining Journal [S3]).
- **Illustration only (inference, invented numbers):** control woven wire, $1,000 a section,
  60,000 t life, 2 h change-out at $1,500/h lost production plus $200 labor: cost per ton =
  (1,000 + 200 + 3,000) ÷ 60,000 = $0.070/t. Test plate at $2,800, 300,000 t life, same
  change-out: (2,800 + 200 + 3,000) ÷ 300,000 = $0.020/t. The change-out cost dominates the
  control's cost, which is why cost per ton, not price, has to be the headline.

### A7. A simple log sheet

One sheet per section per inspection (inference; fields follow A2):

```
TRIAL ID ____  Site ____  Screen make/model/serial ____  Deck (top/middle/bottom) ____
Section position (feed / middle / discharge; left / right) ____  Arm: TEST / CONTROL
Product, opening, wire or plate thickness, material heat no. ____  Installed (date, by) ____
Tension method and value ____  Slope ____  Speed/stroke ____  Sprays (Y/N) ____

Inspection date ____ time ____   Belt-scale total ____ t   Hour meter ____ h
Tons since install ____   Feed source ____   Moisture (C566) ____ %   TPH now ____

Point | Opening (in/mm) | Thickness or wire dia. | Blocked openings in frame (n/N) | Photo #
 F-L  |                 |                        |                                 |
 F-C  | ...
 D-R  |
Breaks / cracks / hook damage: ____     Change-out? Y/N  Reason ____  Down from ____ to ____
Crew size ____   Removed panel mass ____ (new mass ____)
Sieve set taken? Y/N  Sample IDs: feed ____ overs ____ unders ____
Recorded by ____ (customer) ____ (fabricator)
```

Keep the raw sheets and photos; enter them in one spreadsheet per trial with a row per point per
inspection, so wear-per-ton lines can be drawn and the paired differences taken (inference).

### A8. Blinding, pegging and safety on site

- Blinding and pegging depend on moisture and near-size material, so measure them on both arms
  in the same hours (side by side) and record moisture [P6]. Polydeck's case reports plugging
  "reduced from 24% to 6.4%" but not how it was measured [P19]; state the method.
- **On site:** MSHA 30 CFR 46.11 requires "site-specific hazard awareness training" for "Vendors
  or visitors" and "Scientific workers", unless "accompanied at all times by an experienced
  miner" [P37]. Measurements on a deck are maintenance-type work: "Repairs or maintenance ...
  shall be performed only after the power is off, and the machinery or equipment blocked against
  hazardous motion" (30 CFR 56.14105) [P36]. The customer's lockout, not the fabricator's,
  governs (inference).

### A9. How competitors publish results, and what they leave out

| Maker | Claim | Conditions given | Missing |
|---|---|---|---|
| Haver & Boecker Niagara (news, 2 Aug 2018) [P18] | "Ty-Max lasts seven to nine times longer than traditional woven wire cloth, while Ty-Wire stands up four to seven times longer"; open cast "one and a half to two times longer wear life over injection-molded" | "proven through extensive field testing" | Sites, tons, measurement, number of trials |
| Haver & Boecker Niagara customer story (2022) [S4] | Customer: "eight times the wear life ... reduced our screening costs by 75%" | Named customer | Tons, method |
| Polydeck, Toquepala (2026) [P19] | Plugging 24 % to 6.4 %; undersize throughput +3 % | 1,300 TPH, 24 % open area, media-only retrofit, top and bottom deck media named | Duration, how plugging was measured, sampling |
| FLS iron ore (2024 PDF) [P14] | 6x life vs injection-molded panels | 1.1 Mt of −80 mm ore, 2,622 h, 6 months, side by side with other suppliers' panels | Suppliers' panels were "on different screens"; no wear data |
| FLS coal (2024 PDF) [P12] | About half the wear rate; 10 weeks vs 5 | Identical apertures, feed and intermediate sections, 18 weeks, replaced once | Tonnage |
| FLS SAG screen (2024 PDF) [P13] | Polyurethane "10–20% longer wear life" than rubber | Feed, centre, discharge; 8-week inspections; 30 weeks; weight and volume loss | Tonnage |
| Columbia Steel (crusher liners, for comparison) [P20] | 35 vs 19 days | "Ten sets of L7M liners", MP800, 15 in. topsize, 1.375 in. CSS, liner thicknesses | Tons |
| Sandvik, via Aggregates Business (2017) [S5] | Wire mesh replaced "10 times each year"; new media "nearly a year, without the need for manual cleaning or replacement" | 2–5 mm, 70,000 t/yr, 100 tph | Measurement |
| Iron ore, peer-reviewed (2023) [P15] | Polyurethane life 6x steel | Two equal screens, split feed, 19 mm openings, second deck, 30 then 151 days | One trial only |

- What none found publishes: sieve data before and after, the measured points, the number of
  repeats, and a statistical comparison (inference from the table).
- Screen-media makers publish field-test multiples, site case studies with numbers, or wear-study
  programs (the table above); a fabricator answering them would log tons, hours and change-outs in
  paired trials.

---

## Part B. ISO 9001 for a fabricator of 20 to 60 people

### B1. Which edition: ISO 9001:2026

- ISO's standard page: "The sixth and current edition ... Published on 16 September" [P21].
  ISO's explainer: "ISO 9001:2026 is now the current edition of the standard, replacing ISO
  9001:2015" [P22]. (Already recorded in R33-HFSQ §4.1, verified there; reconfirmed here.)
- **Transition** (ISO/TC 176 news page) [P23]:
  - Accreditation bodies ready "no later than 31 March 2027".
  - New and initial accredited certifications "may only be issued to ISO 9001:2026" from
    "31 March 2028".
  - Organizations certified to 2015 have "until 30 September 2029".
- **What changed** (ISO) [P22]: stronger leadership role with "quality culture, ethical behaviour"
  (5.1); quality policy linked to strategy (5.2); "clearer distinction between managing risks and
  pursuing opportunities" (6.1); "New awareness requirements" (7.3); a new Annex A explaining
  intent. "the clause structure ... No" change; the climate-change consideration from the 2024
  amendment carries forward.
- **Certification is voluntary**: "No. ISO 9001 certification is voluntary" [P22].

### B2. What ISO 9001 requires, in plain words

Clause headings from ISO's own summary [P21]; plain-word content (inference from the clause
titles and R33-HFSQ §4, which quotes 7.5, 8.3, 8.6, 8.7 and 7.1.5):

| Clause | Plain words | Typical evidence in a 20 to 60 person shop |
|---|---|---|
| 4 Context | Write down what the business does, who cares about it, and what the QMS covers | One page: scope ("design and manufacture of screen media and wear parts"), interested parties, process map |
| 5 Leadership | The owner runs it, sets a quality policy tied to strategy, assigns roles; 2026 adds quality culture and ethics | Signed policy, org chart with quality roles |
| 6 Planning | List risks and, separately in 2026, opportunities; set measurable quality objectives | Risk and opportunity register; 3 to 5 objectives (on-time delivery, returns, scrap) |
| 7 Support | Enough people, equipment, calibrated gauges, trained staff aware of quality and ethics, controlled documents | Training matrix, welder qualifications, gauge list, drawing control (R33-HFSQ §4.2, §4.5) |
| 8 Operation | Review orders, design under control, control suppliers, build to released drawings, inspect, release, handle nonconforming product | Order review, ECOs, approved supplier list with mill certs, travelers, first-article records, DMRs (R33-HFSQ §4.3, §4.4, §4.6) |
| 9 Performance evaluation | Measure customer satisfaction and process results, audit yourself, management reviews it | Internal audit plan and reports, management review minutes, metrics |
| 10 Improvement | Fix causes, not just parts; keep improving | Corrective action log with root cause and check of effectiveness |

### B3. Time and cost

- **Audit length is fixed by rule.** Accredited bodies must use IAF MD 5:2023 Table QMS 1 [P24],
  now reissued as Global ACI-TECH-3-004 (M) v1.0, issued 10 July 2026, "without any substantive
  change to the text" [P25]:

| Effective personnel | Initial audit, Stage 1 + Stage 2 (days) | Surveillance per year (about 1/3, min. about 1 day) | Recertification (about 2/3) |
|---|---|---|---|
| 16–25 | 3 | about 1 | about 2 |
| 26–45 | 4 | about 1.5 | about 2.5–3 |
| 46–65 | 5 | about 1.5–2 | about 3.5 |

  Rules behind the table [P24]: an audit day "is normally 8 hours"; "The reduction of audit
  time ... shall not exceed 30%" (3.9); surveillance "about 1/3 of the audit time spent on the
  initial certification audit" and "unlikely ... less than one (1) audit day" (5); recertification
  "normally approximately 2/3" (6). The surveillance and recertification columns are computed
  from those fractions (inference).
- **Day rates and fees:**
  - An IAS-accredited certification body publishes $1,200 per audit day, $500 application fee,
    $350 annual fee, and a 16 to 45 person estimate of $6,500 for year 1, travel excluded
    [P28 S, the body's own pricing page; IAS, not ANAB, accredited].
  - A US guide built on the same table gives day rates of "$1,200–$2,500" [S6].
  - A large certification body gives "$4,000 and $6,000" for under 10 employees [S7].
- **Whole-project figures from MEP centers (NIST's manufacturing extension network):**
  - Tennessee MEP: registrar fees "$5K–$20K"; its consulting "$15K–$25K", priced at "$1,800 per
    consultant day"; surveillance or recertification "$3,000 to $10,000"; the standard itself
    "$175 to $325"; time "six to eighteen months", "six to nine months" with existing procedures
    and a dedicated lead, "ten to fourteen" from scratch [P26][P27].
  - Georgia MEP: help "can help reduce ISO 9001 implementation time from 18 months to 6-9
    months on average" [P29].
  - NIST MEP success stories: a 12-person plastics firm certified with "48 hours of assistance
    over six days" [P30a]; a kitting firm "in under 10 months" [P30b].
  - Wisconsin MEP (2026): "Typical implementations take six to twelve months" [P30c].
- **Worked estimate (inference):** taking 30 to 45 effective personnel on one site,
  4 initial audit days at $1,200 to $2,500 = $4,800 to $10,000, plus fees and travel; about
  $2,000 to $4,000 a year in surveillance; the largest cost is internal time (a quality lead at
  a large fraction of a person for 6 to 12 months) and any consultant days.

### B4. Certification bodies and accreditation

- ANAB "does not provide certification, but the certification bodies (CBs) accredited by ANAB
  do" [P44]. ANAB keeps a directory of management-system CBs accredited under ISO/IEC 17021-1,
  with applicants, suspensions and withdrawals listed [P45].
- A valid certificate shows the CB's name and mark, the standard with its edition, the scope,
  the site, issue and expiry dates and a unique number; the CB, not ANAB, confirms it [P46].
- ANAB (US) and IAS are both accreditation bodies; the international umbrella is now Global ACI,
  "formerly IAF" [P46]. Buyers in this trade rarely specify which (none found).
- **Choosing:** ask three CBs for quotes on the same headcount, shifts, scope and site [S6]; ask
  each for its MD 5 audit-day calculation, which it must give the client (MD 5 §4.4: "shall
  provide the audit time determination and the justification to the client") [P24].

### B5. What aggregate and mining customers ask suppliers for

| Buyer type | Example (public document) | Asks for | ISO 9001? |
|---|---|---|---|
| Mining equipment maker | Weir Minerals Supplier Quality Manual WMD-POL-17-02, rev. 1.0, 8 Sept 2025 [P31] | QMS "equivalent to ISO 9001"; traceability "Part number, origin code, date code, material code"; "Material test records and performance test reports"; drawing revision control; first article inspection with dimensional and material reports | "third-party registration to ISO 9001 is not" compulsory |
| Aggregate producer | Martin Marietta [P32][P33] | Insurance "coverage, limits, and endorsements"; on-site suppliers meet "a specific set of safety standards"; prequalification through Avetta ("safety data, answers to questionnaires, and insurance") | Not stated |
| Aggregate producer | Vulcan Materials Supplier Code of Conduct (rev. 11/16/2023) [P34] | Laws, anti-bribery, antitrust, human rights, "comply with applicable federal and state safety and health laws" | Not stated |
| Building materials groups | CRH (April 2025), Heidelberg Materials North America (Nov 2024) [P35] | Codes of conduct, due-diligence questionnaires, site or desktop assessments | Not stated |
| Mine sites (any supplier on site) | MSHA 30 CFR 46.11 [P37] | Site-specific hazard training for vendors | n/a |
| Oil and gas buyer (for comparison) | NOV raw material requirements [S8] | MTRs for plate over 36 ksi yield; EN 10204 3.1 certificates for primary material | References ISO 9001:2015 |

- **Mill certs:** what to ask the mill for, EN 10204 3.1 versus US MTRs, and heat traceability
  are in R34-SNB §5.3 and §5.4; origin wording in §6.
- **AWS welding:** D1.1 qualification of procedures and welders, and AR plate under D1.1, are in
  R35-WC §2.6 and §7.
- Large OEM and oilfield buyers sometimes require ISO 9001 certification within a period after
  approval (e.g. GE Oil & Gas: "ISO9001 certification within a specified timeframe (usually one
  year from approval)") [S9]. No aggregate or screen-media buyer was found to require it.

### B6. What a small shop can do first, without certifying

In order of what customers check (inference, built on B5 and R33-HFSQ §4):

1. **Document and revision control** for drawings and procedures: released folder, revision log,
   traveler shows drawing revision (R33-HFSQ §4.2, §4.3).
2. **Material traceability:** heat number from mill cert to job to part, certs filed against the
   receipt (R34-SNB §5.3, §5.4).
3. **Welding records:** WPSs, PQRs or prequalified basis, welder qualification log with
   continuity (R35-WC; R33-WM §2.4).
4. **First-article and in-process inspection records**, with gauge IDs; a gauge list with
   calibration dates (R33-HFSQ §4.4, §4.5).
5. **Nonconformance and corrective action log** with root cause (R33-HFSQ §4.6).
6. **Customer feedback and field results**: the trial program in Part A is evidence of
   clause 9.1 monitoring (inference).
7. **A one-page quality policy and objectives**, then an **internal audit** against the 2026
   clauses and a **management review** once a year. That is a working QMS; certifying is then an
   audit, not a project (inference).

- ISO's own SME handbook, *ISO 9001:2015 for Small Enterprises – What to do?* (2016, written by
  ISO/TC 176/SC 2), is the plain-language guide; no 2026 edition was found [P47].
- An MEP center sells each step separately ("Each step is available as a standalone service"),
  so a gap assessment alone is possible [P27].

### B7. Ties to welding, the ERP and document control

- **ISO 3834:** ISO 3834-2:2021 "defines comprehensive quality requirements for fusion welding";
  "last reviewed and confirmed in 2026" (stage 90.93, 2026-09-22) [P41]. ISO 3834-1:2021
  confirmed 2026-12-03; it "does not specify requirements for a total quality management system"
  but "Clause 6 identifies QMS elements where their inclusion complements" it [P41b]. R33-WM
  §2.4: certification "worth it only if European customers ask for it".
- **AWS Certified Welding Fabricator (US alternative):**
  - "built on the AWS B5.17 ... and the AWS QC17", third-party audited, 3-year certificate with
    "annual internal audits in the second and third years" [P38].
  - Covers "contract documents and procedures, material control, welding, inspection, and
    shipment"; does not require control of "weldment design or final coating" [P38].
  - Works "as both an affordable alternative and a supplement to ISO-, AISC-, NADCAP-, or
    ASME-aligned quality systems" (AWS's own claim) [P38].
  - Price, January 2026 schedule, North America: document review $840, initial on-site audit
    $2,365, total $3,205; re-audit auditor fee $1,350; third-year recertification $2,775;
    auditor travel billed separately [P39].
  - AWS B5.17:2025 (5th edition, ANSI-approved 11 March 2025) revises the 2014 edition; its
  quality manual sections are document control, material control, welding, inspection,
  nonconformance, corrective action, measuring and test equipment, internal audits [P40]. The
  AWS program page still cites B5.17:2014 [P38]; which edition audits use was not confirmed.
- **Epicor:** the Kinetic Engineering Workbench, ECOs, part-revision approval, DMR and corrective
  action mapping to 7.5, 8.3 and 8.7 is in R33-HFSQ §4.2 to §4.6. Epicor also sells **Epicor
  QMS** ("powered by Octave Reliance") with document control, inspection, nonconformance,
  corrective action, audit management, supplier rating and change management, synced with
  Kinetic [P48]. Whether the fabricator's license includes any quality module is a question for
  the owner (R33-HFSQ §4.4).
- **Document control** without a PDM: R33-HFSQ §4.2, §4.3 (released and superseded folders, ERP
  revision as the check).

---

## What this means for the fabricator

1. **Write a one-page trial protocol and use it on every trial:** pairing design (A3), fixed
   points (A5), end-of-life rule and cost-per-ton formula agreed with the customer before
   install (A6), the log sheet (A7), and the MSHA and lockout lines (A8). The protocol is what
   makes a result publishable.
2. **Run wear side by side with a crossover; run efficiency deck against deck.** Do not claim a
   screening-efficiency or carryover gain from a side-by-side trial; the chutes mix the halves.
3. **Publish more than competitors do:** tons, hours, measurement points, number of repeats,
   sieve data before and after, and the cost per ton with its inputs. Every case study found
   leaves at least two of these out (A9).
4. **Report wear per ton and cost per ton first, multiples second,** and label projections.
5. **Build the QMS to ISO 9001:2026 now; decide on the certificate later.** The buyers found ask
   for ISO-equivalent practice and records, not the certificate (B5). Start with B6 items 1 to 5,
   which the shop needs for its welding and plate work anyway.
6. **If a customer asks for a certificate:** budget about 4 initial audit days (30 to 45 people)
   at $1,200 to $2,500 a day, plus surveillance, and 6 to 12 months; call the state MEP center
   for a gap assessment first (B3).
7. **For welding credibility in the US, AWS CWF ($3,205 initial) is the cheaper signal;** ISO
   3834 only if a European buyer asks (B7).

---

## Not found or unverified

- No standard or industry-association protocol for field-testing screen media (searched ASTM,
  ISO, NSSGA, VSMA material); none of the competitors found publishes its test method.
- NSSGA has no screen-media test guidance of its own found; the NSSGA article cited is written by
  a screen maker's employee [P17].
- The ASTM C136 minimum test masses were taken from the WAQTC FOP for AASHTO T 27, not from C136
  itself, which needs the standard; check the customer's agency table.
- ASTM C702/C702M-18: a later reapproval was not checked.
- Whether Global ACI has issued a final transition document for ISO 9001:2026; the dates here are
  ISO/TC 176's [P23]. DQS says 2015 certification "will generally only be carried out until April
  2028" [S10], consistent with TC 176's 31 March 2028.
- ANAB's own ISO 9001:2026 transition notice was not found.
- Certification-body prices are a body's own page (IAS-accredited) and secondary guides; no
  ANAB-accredited CB found publishes a US price list.
- SBA guidance on ISO 9001: none found worth citing; MEP centers are the federal route [P26].
- Which edition of AWS B5.17 CWF audits now use (the program page cites 2014; 2025 exists).
- Whether any US aggregate producer requires ISO 9001 from screen-media suppliers in
  non-public purchase terms.
- Belt-scale accuracy at a customer's plant: not researched; the same scale feeds both arms of a
  side-by-side trial, so its bias cancels there but not between alternating periods
  (inference).

---

## Sources

All read 2026-12-05.

### Part A, primary

- [P1] ASTM C136/C136M-25 store page (scope, 5.1, 5.2): https://store.astm.org/c0136_c0136m-25.html
- [P2] ASTM D75/D75M-19(2026) store page: https://store.astm.org/d0075_d0075m-19r26.html (scope also read on https://store.astm.org/d0075_d0075m-19.html)
- [P3] ASTM C702/C702M-18 store page: https://store.astm.org/c0702_c0702m-18.html
- [P4] ASTM C117-23 store page: https://store.astm.org/c0117-23.html
- [P5] ASTM E11-24 store page: https://store.astm.org/e0011-24.html
- [P6] ASTM C566-19 store page: https://store.astm.org/c0566-19.html
- [P7] ASTM E797/E797M-21 store page: https://store.astm.org/e0797_e0797m-21.html
- [P8] WSDOT Materials Manual M 46-01.48 (Jan 2026), WAQTC FOP for AASHTO T 27/T 11 with WSDOT errata: https://wsdot.wa.gov/publications/manuals/fulltext/m46-01/t27-t11.pdf
- [P9] NIST/SEMATECH e-Handbook §7.3.1.1, Analysis of paired observations: https://itl.nist.gov/div898/handbook/prc/section3/prc311.htm
- [P10] Oregon DOT Manual of Field Test Procedures 2022, FOP for AASHTO R 90: https://www.oregon.gov/odot/Construction/Doc_ManualofFieldTestProcedures/2022/2022_MFTP_online.pdf
- [P11] ACARP C13057 (CSIRO), Screen Aperture Wear and Performance, abstract: https://www.acarp.com.au/abstracts.aspx?repId=C13057
- [P11b] ACARP C11006 (CSIRO), Image Analysis Measurement of Screen Aperture and Open Area, abstract: https://www.acarp.com.au/abstracts.aspx?repId=C11006
- [P12] FLS case study, "Improved material, increased productivity" (coal): https://prod.flsmidth.com/globalassets/frontify/2024/9/fls_screenmedia_improved-materialincreasedproductivity_casestudy_en.pdf
- [P13] FLS case study, rubber to polyurethane on a SAG discharge screen: https://prod.flsmidth.com/globalassets/frontify/2024/9/screendeckmedia_replacesrubberwithpolyurethane_casestudy_en.pdf
- [P14] FLS case study, NexGen polyurethane, iron ore: https://prod.flsmidth.com/globalassets/frontify/2024/9/nexgenpolyurethanescreeningmedia_ironore_casestudy_en.pdf
- [P15] Ferreira, Rodrigues, de Oliveira (2023), "Comparison of performance between self-cleaning polyurethane screens and steel screens ...", Journal of Engineering Research: https://doi.org/10.22533/at.ed.317352310021
- [P16] Metso, *Crushing and Screening Handbook*, 5th ed. (2011), screening efficiency, hosted by AusIMM: https://www.ausimm.com/globalassets/insights-and-resources/minerals-processing-toolbox/metso_handbook_fifth_ed.pdf
- [P17] NSSGA, "Cheap Media, Expensive Problems" (article by a MAJOR author): https://www.nssga.org/cheap-media-expensive-problems
- [P18] Haver & Boecker Niagara news, 2 Aug 2018: https://haverniagara.com/haver-boecker-niagara-discovers-increased-screen-media-longevity-through-field-testing/
- [P19] Polydeck, Toquepala case study (2026): https://polydeck.com/portfolio-item/screen-plugging-mill-feed-efficiency-toquepala/
- [P20] Columbia Steel, Xtralloy page (MP800 field trial): https://www.columbiasteel.com/capabilities/metallurgy/xtralloy/
- [P36] 30 CFR 56.14105 (eCFR): https://www.ecfr.gov/current/title-30/chapter-I/subchapter-N/part-56/subpart-M/subject-group-ECFR6e0a8bb1ce3a08e/section-56.14105
- [P37] 30 CFR 46.11 (eCFR): https://www.ecfr.gov/current/title-30/chapter-I/subchapter-H/part-46/section-46.11
- [P42] Cleary and Sinnott (2025), "Wet screen performance prediction using coupled DEM and SPH ...", Minerals Engineering: https://doi.org/10.1016/j.mineng.2025.109812
- [P43] Davoodi et al. (2021), "Investigating the effect of the feeding arrangement on screen media wear and screening efficiency by using DEM", Minerals Engineering (Chalmers record): https://research.chalmers.se/en/publication/522401

### Part B, primary

- [P21] ISO, ISO 9001:2026 standard page: https://www.iso.org/standard/88464.html
- [P22] ISO, "ISO 9001:2026: What businesses need to know": https://www.iso.org/quality-management/iso-9001-2026
- [P23] ISO/TC 176 news (publication and transition dates): https://committee.iso.org/sites/tc176/home/news/content-left-area/news-and-updates/news.html
- [P24] IAF MD 5:2023, Issue 4 Version 3 (Table QMS 1; 3.9; 4.4; 5; 6): https://sys.global-aci.org/uploads/documents/IAF_MD5_Issue_4_Version_3_14062023.pdf
- [P25] Global ACI-TECH-3-004 (M) v1.0, issued 10 July 2026: https://sys.global-aci.org/uploads/documents/Global_ACI_TECH-3-004_(M)_v1_0.pdf
- [P26] Tennessee MEP, ISO 9001 page: https://tmep.cis.tennessee.edu/iso-9001 ; NIST MEP, ISO and Quality Management: https://www.nist.gov/mep/iso-and-quality-management
- [P27] Tennessee MEP, certification support process and pricing: https://tmep.cis.tennessee.edu/certification-support-process
- [P29] Georgia MEP, Quality services: https://gamep.org/quality/
- [P30a] NIST MEP success story, Iris Plastics (2024): https://www.nist.gov/mep/successstories/2024/iso-9001-implementation-assistance
- [P30b] NIST MEP success story, Purdue MEP client (2025): https://www.nist.gov/mep/successstories/2025/iso-certification-unlocks-efficiency-and-growth-purdue-mep-client
- [P30c] Wisconsin MEP, "Thinking About ISO 9001? Read This First" (2 Feb 2026): https://wmep.org/thinking-about-iso-9001-read-this-first/
- [P31] Weir Minerals Supplier Quality Manual WMD-POL-17-02 rev. 1.0 (8 Sept 2025): https://www.global.weir/globalassets/suppliers--coupa-page/weir-minerals-supplier-quality-manual.pdf
- [P32] Martin Marietta, Haulers & Suppliers: https://www.martinmarietta.com/haulers-suppliers
- [P33] Avetta, Martin Marietta compliance program page: https://pages.avetta.com/MartinMarietta.html
- [P34] Vulcan Materials Supplier Code of Conduct: https://assets.contentstack.io/v3/assets/bltfd7cf707acd5b8e3/bltb1561de0926b3e29/68fb6bc1e0a126ab2235aac6/VMC-Supplier-code-of-conduct-policy.pdf
- [P35] CRH Supplier Code of Conduct (April 2025): https://www.crh.com/wp-content/uploads/2025/09/CRH2925-CRH-Supplier-Code-of-Conduct-2025_v4-English.pdf ; Heidelberg Materials NAM Supplier Code of Conduct (Nov 2024): https://www.heidelbergmaterials.us/docs/default-source/site-reference/hm-nam-supplier-code-of-conduct-.pdf
- [P38] AWS, CWF Facility Accreditation: https://www.aws.org/businesses/facility-accreditation/cwf/
- [P39] AWS, Facility Accreditation Price List (January 1, 2026): https://www.aws.org/businesses/facility-accreditation/facility-accreditation-price-list/
- [P40] AWS B5.17:2025 preview: https://pubs.aws.org/Download_PDFS/B517-2025-Final-WebPV.pdf
- [P41] ISO 3834-2:2021 page: https://www.iso.org/standard/81651.html
- [P41b] ISO 3834-1:2021 page: https://www.iso.org/standard/81650.html
- [P44] ANAB, How to Seek Certification to a Management Systems Standard: https://anab.ansi.org/about-anab/faq/how-to-seek-certification-to-a-management-systems-standard/
- [P45] ANAB, Management Systems Certification Bodies Directory: https://anab.ansi.org/resource/management-systems-certification-bodies/
- [P46] ANAB, What to Look for on a Certificate: https://anab.ansi.org/about-anab/what-to-look-for-on-a-certificate/
- [P47] ISO, *ISO 9001:2015 for Small Enterprises – What to do?* (2016): https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/publication/10/04/PUB100406.html
- [P48] Epicor, Epicor QMS: https://www.epicor.com/en-us/products/enterprise-resource-planning-erp/kinetic/production-management/epicor-qms/

### Secondary [S]

- [P28] [S] OK Global (IAS-accredited certification body), ISO 9001 pricing page: https://okglobal.us/pricing
- [S1] Rotex, "Evaluating Screening Performance" white paper: https://therotexgroup.com/wp-content/uploads/2021/05/Rotex_Whitepaper.pdf
- [S2] University of Alaska Fairbanks, AMIT 145 Lesson 1, Industrial Screens: https://millops.community.uaf.edu/amit-145/amit-145-lesson-1/
- [S3] Canadian Mining Journal, "Blending of Screen Media Delivers Quality and Profits" (2013): https://www.canadianminingjournal.com/featured-article/blending-of-screen-media-delivers-quality-and-profits/
- [S4] Haver & Boecker Niagara, "Professional Blending of Screen Media Delivers for Aggregates Operation" (2022): https://haverniagara.com/professional-blending-of-screen-media-delivers-for-aggregates-operation/
- [S5] Aggregates Business, "Cutting-edge screening media for optimised on-site aggregate screening" (2017): https://www.aggbusiness.com/cutting-edge-screening-media-optimised-site-aggregate-screening/
- [S6] The Standards Navigator, "How Much Does ISO Certification Cost?" (2026): https://thestandardsnavigator.com/2026/03/16/how-much-does-iso-certification-cost-a-complete-guide-for-businesses/
- [S7] Amtivo, "How Much Does ISO 9001 Certification Cost?": https://amtivo.com/us/resources/insights/how-much-does-iso-9001-certification-cost/
- [S8] NOV, Raw Material General Requirements: https://assets.nov.com/NCP4N68N/at/p7qhm5t7cmf4cj8n4stnfr/Raw_Material_General_Requirements_103188847.pdf
- [S9] GE Oil & Gas Supplier Quality Requirements ARSB-O&G-001 rev. 5.2 (superseded, hosted by Baker Hughes): https://www.bakerhughes.com/sites/bakerhughes/files/2020-05/Supplier%20Quality%20Requirements%20ARSB-O%26G-001%20Rev%205.2.pdf
- [S10] DQS, "ISO 9001:2026 Is Here": https://www.dqsglobal.com/en/explore/blog/iso-9001-2026-transition
- Also consulted, not relied on: Quarry magazine, "Portable screen provides 'big' boost" (2019), https://www.quarrymagazine.com/portable-screen-provides-big-boost-for-the-big-boy/ (change-outs every two weeks to every six weeks); NQA US cost page, https://www.nqa.com/en-us/resources/knowledge-hub/costs-of-third-party-certification (no figures).
