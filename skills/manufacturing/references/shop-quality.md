# Shop quality

Read this for inspection, gauges and quality paperwork in a small fabrication shop: first-piece
checks, AS9102 and PPAP, calibration, mill certificates at receiving, nonconforming parts, root
cause, sampling, control charts, records, and whether ISO 9001 is worth it.

What to order on a certificate is in `structural-and-wear-plate` and `spring-wire`, media trials
in `screen-media`, visual weld acceptance in `welding-procedures`, and what a term means in
`manufacturing-terms`. Blame, workarounds and dropped checks are the `human-factors` skill's.

## Rules

1. **Start with six things, and add a seventh only when a failure or a contract asks for it:** the
   released print at the machine, a first-piece check, a marked hold area, a gauge list,
   certificates filed by order, and one log of what went wrong. Say what you left out and why. A
   small shop's usual failure is a system nobody keeps up.
2. **Check the first piece of every setup, and the last.** Check what that setup can get wrong:
   revision, material, thickness, hand, hole size and pattern, bends. Someone other than the
   operator checks it if you can. Check again after a tool, coil, program or shift change. If the
   last piece is bad, sort back to the last good one.
3. **Don't confuse a first-piece check with a first article.** A full ballooned report on AS9102
   forms is for aviation, space and defense work, or a contract that names it. It proves the
   process, not the lot (fact `qual-fai`). PPAP is automotive's approval package. Its default run is
   at least 300 consecutive parts (fact `qual-ppap`), so get the level, the quantity and any waiver
   in writing before quoting.
4. **Choose what to measure by what a miss costs and how likely it is.** Three to six features a
   part is our usual start: those that locate, fit or carry load, and those this process moves.
   Check a feature before a later step hides it.
5. **Pick the gauge by its error, not its display.** A caliper that reads to 0.0005 in is allowed
   ±0.001 in outside and ±0.002 in on inside, step and depth at 4 to 6 in (fact `qual-caliper`). So
   it suits ±0.010 in, is marginal at ±0.005 in, and is wrong for ±0.002 in. Ten to one is a habit,
   not a law, and four to one the usual floor (fact `qual-ratio`). Below it, use a better gauge, or
   accept only inside the limits by the gauge's error.
6. **Run a gauge study only on a close call:** a tight feature, two people who disagree, or a
   dispute. Two people (three if many use it) measure ten parts twice, in mixed order, without
   seeing earlier readings. For each person, repeatability is the square root of (sum of squared
   differences ÷ 20). Compare six times that, and the gap between the two people's averages, with
   the whole tolerance: under 10% is good, over 30% unusable, between is a judgment (fact
   `qual-study-limits`).
7. **Set calibration intervals from each gauge's history.** No general rule says yearly (fact
   `qual-interval`), though a contract may. Start at a year, or less for hard use. Lengthen it after
   several good results, shorten it after a bad one. Ask for as-found readings: without them rule 8
   can't be done. Between calibrations, check on a gauge block at the size in use and after a drop.
   Label a tape that never accepts a part "reference only", and leave it out.
8. **When a gauge is found out, look back before you fix it.** Take it out of use and write down the
   as-found error. Go back to its last good check (fact `qual-lookback`) and list what it accepted
   since. Only readings closer to a limit than the worst error are in doubt. Recheck those with a
   good gauge, tell the customer about any shipped that fail, and record the decision. This works
   only if inspection records name the gauge.
9. **Check a mill certificate against the order and the steel, not only for being there.** Match
   grade, specification and edition, size, and the heat number painted or stamped on the metal, not
   on a tag alone. Compare each measured value with the specification's limits. A 2.2 report may
   show another coil's tests (fact `qual-cert-22`). A certificate of conformance isn't test data.
   Hold the material until the certificate matches.
10. **Buy traceability only to the level the job needs.** The usual choices are heat to the order,
    to the piece mark, or to each piece. AISC's specification doesn't require it, and each level
    costs more (fact `qual-trace`). Where it's owed, move the heat number to the drop and the blanks
    before cutting. It can't be recovered afterward.
11. **Hold, tag, then decide.** Move the part out of the flow with a tag: job, quantity, what's
    wrong, who and when. Then choose one, and write who chose:
    - **Rework** brings it fully to print. The shop decides, and inspects it again. Heat added to
      heat-treated or wear plate is a repair until the design owner says otherwise.
    - **Repair** makes it usable but still off print (fact `qual-repair`). The customer or design
      owner agrees in writing first.
    - **Use as is** also needs that written yes, before shipping. Production never grants it.
    - **Scrap** is marked or cut so that it can't come back.
12. **Never stop at "operator error".** Ask what made the mistake likely and what let it through
    (fact `qual-cause`): two parts that look alike, an old print, a stop that can be set wrong. Test
    the cause: would removing it have prevented this one, and does it explain the good parts?
13. **Open a corrective action for the serious or repeated few.** Fix the rest and log them. Include
    one change that doesn't rely on memory, such as a stop, a pin or a program lock. Retraining, a
    warning or a second signature alone is weak (fact `qual-cause`). Set a date to check the next
    several jobs, not the paperwork.
14. **Say what a sample can't promise.** Checking 5 of 50 and finding none bad still passes a lot
    with 5 bad 58% of the time. It takes 29 good in a row to say, with 95% confidence, under 10%
    bad, and 59 to say under 5% (our arithmetic, for random picks). Z1.4 plans are for a continuing
    stream of lots with switching rules (fact `qual-z14`), and an AQL isn't a promise about your
    lot. For a small lot, check first and last, and all of any feature that could hurt someone.
15. **Don't count on looking harder.** Trained inspectors caught 85% of defects and rejected 35% of
    good parts (fact `qual-misses`). Use a go/no-go pin or a fixture for what matters.
16. **On short runs, leave out Cpk and any chart for one part number.** Neither has enough pieces: a
    capability study wants 50 to 100 (fact `qual-chart`). A chart of one machine across jobs can
    work where like jobs come most days: see `six-sigma-and-variation` in `process-improvement`. It
    never replaces first and last pieces.
17. **Keep few records, and set the time by the claim.** Keep the order and print revision,
    certificates, first and last piece results with gauge and name, nonconformance decisions and
    calibrations. The contract's period comes first. US sale-of-goods claims run four years from
    delivery (fact `qual-claims`), and injury claims can reach much further, by state. Ask the
    insurer or lawyer for one number.
18. **Certify to ISO 9001 when a customer will pay for it, not to become good.** It's voluntary. ISO
    9001:2026 is current (fact `iso9001-2026`). 2015 certificates have until 30 September 2029, and
    new ones are 2026 only from 31 March 2028 (fact `qual-iso-dates`). Starting now, build to 2026
    and ask each registrar when it will be accredited for it. Count audit days (fact
    `qual-iso-days`), fees (fact `qual-iso-cost`) and someone's time every year. If no order depends
    on it, keep rule 1's list and decline. Since 2015 it asks for no quality manual (fact
    `qual-iso-manual`).

## Mistakes

- **"ISO requires it."** It sets no yearly calibration, Cpk or form. Ask for the clause.
- **"Calibrated" taken as "good".** The sticker doesn't say it passed or suits the job.
- **Calling a repair rework.** If the part still isn't to print, it's a repair.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Release of bad parts | Use-as-is or repair shipped with no written yes from the customer or design owner | `BLOCKER` | Hold; get it in writing |
| Gauge found out | Failed calibration with no look-back at what it accepted | `BLOCKER` | Rule 8 |
| Certificate | Filed without a check against the order and the marking | `GAP` | Match heat, grade and values at receiving |
| First piece | No record, or the operator checked their own with others free | `GAP` | Rule 2 |
| Gauge fit | Error over a quarter of the tolerance, accepted at the limit | `GAP` | Better gauge, or accept inside the limits |
| Corrective action | "Operator error, retrained" | `GAP` | Rules 12 and 13 |
| ISO edition | New system built to 2015 | `DRIFT` | Build to 2026 |
| Paperwork | AS9102 forms, PPAP, Cpk, or per-piece traceability nobody ordered | `OVER` | Drop it |
| Calibration list | Every tape sent out yearly | `OVER` | Calibrate what accepts parts |

## Why

### Gauge error, not display

- **The advice:** compare the allowed error with the tolerance, then study only the close calls.
- **The reason:** extra digits show a wrong size more finely.
- **What others do:** hold ten to one everywhere, as NASA did for flight parts.
- **What it costs:** accepting inside the limits rejects some good parts.
- **When to choose differently:** the contract sets a ratio or a risk limit.

### Certification

- **The advice:** treat it as a sales cost.
- **The reason:** it shows a system exists. It doesn't certify a part.
- **What others do:** certify early for the discipline.
- **What it costs:** without it, some customers won't buy, or will audit you themselves.
- **When to choose differently:** a lost customer would cost more than the yearly bill.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `qual-fai` | A first article verifies the process and doesn't accept product; EN 9102:2024's words, whose US text is AS9102 Rev C (2023) | [BSI](https://webstore.ansi.org/preview-pages/BSI/preview_30457037.pdf) | Checked by hand, 2026-12-26: “A FAI is not a product acceptance document.” | 2026-12-26 | 2027-12-26 |
| `qual-ppap` | PPAP's default run, 4th edition (2006) | [AIAG](https://webstore.ansi.org/preview-pages/AIAG/preview_AIAG+PPAP-4-2006.pdf) | Checked by hand, 2026-12-26: “a minimum of 300 consecutive parts” | 2026-12-26 | 2027-12-26 |
| `qual-caliper` | ASME B89.1.14-2018's default caliper errors, as a maker's bulletin prints them | [Mitutoyo](https://www.mitutoyo.com/webfoo/wp-content/uploads/15003A.pdf) | Checked by hand, 2026-12-26: “These specifications are a function of the measured length” | 2026-12-26 | 2027-12-26 |
| `qual-ratio` | A NASA paper on where the ratios came from: the Navy in the 1950s | [NASA](https://ntrs.nasa.gov/api/citations/20130012508/downloads/20130012508.pdf) | Checked by hand, 2026-12-26: “Hayes settled on 4:1, but others went with a more conventional and conservative 10:1” | 2026-12-26 | 2027-12-26 |
| `qual-study-limits` | AIAG's study limits, as a software vendor gives them; AIAG's manual is paid | [Minitab](https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/) | "The measurement system is not acceptable and should be improved." | 2026-12-26 | 2027-12-26 |
| `qual-interval` | No set recalibration interval from NIST | [NIST](https://www.nist.gov/calibrations/recommended-calibration-interval) | "NIST does not require or recommend any set recalibration interval" | 2026-12-26 | 2027-12-26 |
| `qual-lookback` | A NASA center's rule for a gauge found out | [NASA](https://www.nasa.gov/wp-content/uploads/2026/06/knpr-8730-1-rev-e-final-released-7-20-2023.pdf) | Checked by hand, 2026-12-26: “evaluation of all measurement data since its previous calibration” | 2026-12-26 | 2027-12-26 |
| `qual-cert-22` | An EN 10204 type 2.2 report needn't test your coil | [BSSA](https://bssa.org.uk/bssa_articles/bsen-10204-test-certificates-for-stainless-steel-products/) | "Mechanical test sample results from another coil from same cast" | 2026-12-26 | 2027-12-26 |
| `qual-trace` | Structural steel traceability is a contract matter | [AISC](https://www.aisc.org/aisc/solutions-center/engineering-faqs/2-general-fabrication/) | Checked by hand, 2026-12-26: “Traceability is not a requirement in the AISC Specification.” | 2026-12-26 | 2027-12-26 |
| `qual-repair` | What makes it a repair; it and use as is need a review board | [NASA](https://dml.msfc.nasa.gov/documents/20124/34213/MWI-8730.3.pdf) | Checked by hand, 2026-12-26: “the characteristics after repair still do not completely conform” | 2026-12-26 | 2027-12-26 |
| `qual-cause` | VA's rules for causes and actions; training and double checks rank weaker | [VA](https://www.patientsafety.va.gov/docs/rca-guidebook_02052021.pdf) | Checked by hand, 2026-12-26: “Human Errors must have a preceding cause.” and “An action plan should not consist solely of Weaker actions.” | 2026-12-26 | 2027-12-26 |
| `qual-z14` | What ANSI/ASQ Z1.4-2003 (R2018) is for | [ASQ](https://asq.org/quality-press/display-item?item=T1164) | Checked by hand, 2026-12-26: “to be used with switching rules on a continuing stream of lots” | 2026-12-26 | 2027-06-26 |
| `qual-misses` | 82 inspectors, 140 small machined parts | [Sandia](https://www.sandia.gov/research/publications/details/visual-inspection-reliability-for-precision-manufactured-parts-2015-12-01/) | "correctly rejected 85% of defective items and incorrectly rejected 35% of acceptable parts" | 2026-12-26 | 2027-12-26 |
| `qual-chart` | Data behind a capability index | [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) | "about 50 independent data values"; "In general, however, we need" 100 "for capability studies" | 2026-12-30 | 2027-12-30 |
| `qual-claims` | UCC 2-725, as states adopt it | [Cornell](https://www.law.cornell.edu/ucc/2/2-725) | "must be commenced within four years" | 2026-12-26 | 2027-12-26 |
| `qual-iso-manual` | ISO 9001 has asked for no quality manual since its 2015 edition, by a registrar | [DQS](https://www.dqsglobal.com/en/explore/dqs-knowledge-center/what-is-a-management-manual) | Checked by hand, 2026-12-26: “the revised standards no longer require a (QM) manual” | 2026-12-26 | 2027-12-26 |
| `qual-iso-dates` | The transition dates | [Global ACI](https://global-aci.org/en/news/global-aci-publishes-transition-requirements-for-iso-90012026/) | "From 31 March 2028, new and initial accredited certifications may only be issued to ISO 9001:2026" | 2026-12-26 | 2027-06-26 |
| `qual-iso-days` | Starting audit days: 11–15 people 2.5, 16–25 3, 26–45 4, 46–65 5; then a third of that each year | [Global ACI](https://sys.global-aci.org/uploads/documents/Global_ACI_TECH-3-004_%28M%29_v1_0.pdf) | Checked by hand, 2026-12-26: “1/3 of the audit time spent on the initial certification audit” | 2026-12-26 | 2027-12-26 |
| `qual-iso-cost` | One state center's estimate; a consultant adds $15K–$25K | [MEP](https://tmep.cis.tennessee.edu/iso-9001) | "Registrar fees ($5K–$20K)" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| NIST, NASA, VA | Intervals, charts, ratios, look-back, repair, causes | US government work |
| DQS, Global ACI, BSI, AIAG, ASQ, AISC, BSSA, Sandia | Standards' own pages and previews; the misses study | All rights reserved; short quotes |
| Mitutoyo, Minitab (vendors) | Caliper errors, study limits | All rights reserved; short quotes |
| Cornell LII, Tennessee MEP | Claims, fees | All rights reserved; short quotes |
