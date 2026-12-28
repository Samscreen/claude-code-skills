# Verification: R82 shop safety beyond the machine (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited.

Checked 2026-12-28 for the module `shop-safety-program`. Of 32 claims, 25 were verified, 3 were
contradicted in whole or part and 4 couldn't be checked and aren't used. 5 more rows were added
from a source the report didn't open. Rules were read in the eCFR's own text of 2026-12-22, through
its public API, and the module links Cornell's copy because a script can read it. osha.gov and bls.gov
refused every script. NFPA's and ASME's standards weren't read, only their free pages. Nothing here is
legal or safety advice, and no safety professional reviewed the module.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| Hooks and hoist chains: daily look, signed monthly record; running ropes monthly | verified | eCFR text of 2026-12-22, 1910.179(j), (m) |
| Upper limit switch tried each shift with no load | verified | eCFR text of 2026-12-22, 1910.179(n)(4) |
| Periodic crane inspection, 1 to 12 months; no record asked | verified: the text asks none | eCFR text of 2026-12-22, 1910.179(j) |
| Hook limits, 15% and 10° | verified | eCFR text of 2026-12-22, 1910.179 |
| Slings daily; alloy chain at most every 12 months, month recorded; legible tag | verified | eCFR text of 2026-12-22, 1910.184 |
| Alloy chain heated past 1000 °F is scrapped | verified | eCFR text of 2026-12-22, 1910.184 |
| No rule text for a shop-made lifter | contradicted in part: construction has one, marking and a proof test to 125% | eCFR text of 2026-12-22, 1926.251(a)(4) |
| ASME B30.20 and BTH-1 cover lifters | verified for scope and for BTH-1, 2023; whether B30.20 has an edition after 2021 not confirmed | ASME's product page and contents PDF |
| Forklift training, evaluation, certificate, five triggers, three years, daily check | verified | eCFR text of 2026-12-22, 1910.178(l), (q)(7) |
| Fire watch half an hour, 35 ft | verified | eCFR text of 2026-12-22, 1910.252(a)(2) |
| A fire watch after all hot work | contradicted: only where more than a minor fire might develop, or one of four listed conditions holds | eCFR text of 2026-12-22, 1910.252(a)(2)(iii)(A) |
| NFPA 51B asks for 60 minutes | verified for 2021 | NFPA's 2021 fact sheet |
| The 2024 edition lets it fall to 30 | verified only as a first draft; the final text was not read, and the module says so | NFPA's first revisions, 2021 |
| Cylinder storage, 20 ft or a 5 ft half-hour wall; 2,000 cu ft or 300 lb | verified | eCFR text of 2026-12-22, 1910.253(b) |
| No primary text on flashback protection | contradicted: piped fuel gas needs it | eCFR text of 2026-12-22, 1910.253(e)(3) |
| NFPA 660 replaces 484, 652, 654 and others | verified | NFPA 660's page |
| No OSHA dust standard; no indoor dry collector for aluminum | verified, for NFPA 484 of 2015 | OSHA's letter of 2016-05-23, by a page reader |
| Below 30 psi for cleaning; no cleaning people is a marine-terminal rule | verified | eCFR text of 2026-12-22, 1910.242(b), 1917.154 |
| HazCom dates moved: 2026-11-20, 2027-11-19, 2028-05-19 | verified | eCFR text of 2026-12-22, 1910.1200(j) |
| Data sheets, secondary labels | verified | eCFR text of 2026-12-22, 1910.1200(f), (g) |
| NFPA 70E is at its 2027 edition | verified: issued 2026-04-16, effective 2026-05-06 | NFPA 70E's page |
| Gear assessment in writing; oral emergency plan up to 10 people | verified | eCFR text of 2026-12-22, 1910.132(d), 1910.38(b) |
| Extinguishers: monthly look, yearly service, Class D within 75 ft | verified | eCFR text of 2026-12-22, 1910.157 |
| Logs over 10 employees; 7 days; 5 years; February 1 to April 30 | verified | eCFR text of 2026-12-22, 1904.1, .29, .32, .33 |
| Sending in by March 2; the 100-person list | verified: 3321 and 3323 to 3328; not 3322 or 3329 | eCFR text of 2026-12-22, 1904.41, Subpart E appendices A and B |
| First-aid list complete | verified | eCFR text of 2026-12-22, 1904.7(b)(5) |
| 8 hours and 24 hours, with their 30-day and 24-hour windows | verified | eCFR text of 2026-12-22, 1904.39 |
| New York's plan covers public employees only | verified | New York Department of Labor |
| OSHA letters of 2005-08-01, 1994-01-14 and 2021-01-08; its directive on dead-ended air | couldn't be checked | osha.gov refused scripts; a fetch by another tool was refused by the session, and not retried |
| Injury rates and deaths by the Bureau of Labor Statistics | couldn't be checked | bls.gov refused scripts; its API had reached its daily limit |
| How many states run their own plan | couldn't be checked | osha.gov |
| NFPA 70E's label rules and five-year review | couldn't be checked | secondary sources only |
| Two deaths, Kentucky 2003 and California 2006 | added | NIOSH and state FACE reports |
| Zinc fume fever; isocyanates sensitize | added | CDC Stacks; NIOSH archive |
| Cords, breakers | added | eCFR text of 2026-12-22, 1910.334 |
| Hot work a common cause of worker death | added | US Chemical Safety Board |
| Plate 40.8 lb a square foot an inch; sling leg shares | added | our arithmetic: 653 lb for 4 × 8 ft of ½ in; 0.50, 0.58, 0.71 and 1.0 at 90, 60, 45 and 30° |
| The rest of the report | not used | not checked one by one; nothing in the module rests on it |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R82 · FORM: research-result v1
Save as: R82-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R82: Shop safety beyond the machine, for the `shop-safety-program` module

Bottom line: three of the eight "What we believe" items are out of date and must change before the module ships. The HazCom dates moved four months in January 2026.\[1\] NFPA 70E is now the 2027 edition. NFPA 484, 652 and 654 no longer exist on their own; NFPA 660 replaced them. Most of the rest is broadly right but too loose: the 30 psi air limit is "less than 30 psi" with chip guarding and PPE, recorded sling inspections are required by rule only for alloy chain slings, and a structural or plate shop with 100 or more employees must send in its 300 and 301 data, not just the 300A.

**TL;DR**
- Change these now: the HazCom employer deadline for substances was 20 November 2026 (it has passed). Mixtures follow on 19 November 2027 (manufacturers) and 19 May 2028 (employers). NFPA 70E-2027 took effect 6 May 2026. NFPA 660 (2025 edition) replaced NFPA 484, 652 and 654.
- Most of the federal rules a 20–200 person shop needs are short and fixed. Forklift evaluation runs at least every 3 years, with certification by the employer. Slings get a daily check, and alloy chain slings a recorded thorough inspection at least every 12 months. Crane hooks, hoist chains and ropes need monthly certification records. OSHA's fire watch lasts 30 minutes. Fatalities are reported in 8 hours; hospitalization, amputation or loss of an eye in 24 hours.
- "Moving material hurts more people than machines" is only partly true. In BLS data, parts and materials are the source of about 1.8 times as many days-away cases as machinery. But "contact with objects and equipment" is still the largest event group. Write it as two separate claims.

## 1. Summary

- HazCom 2024 compliance dates were pushed back four months by a final rule published 15 January 2026. The dates are now 19 May 2026, 20 November 2026, 19 November 2027 and 19 May 2028.\[2\]\[3\] The first two have passed. Employers had to update workplace labels, the written program and training for newly classified substance hazards by 20 November 2026.\[4\]
- OSHA's general-industry fire watch is at least half an hour after hot work. NFPA 51B has required one hour since its 2019 edition.\[5\] The 2024 edition (current) lets the permit authorizing individual (PAI) cut that to no less than 30 minutes, and add up to 3 hours of monitoring (secondary sources).\[6\]\[7\] OSHA still incorporates the 1962 edition of NFPA 51B.\[7\]\[8\]
- Forklift operators are trained, evaluated and certified by their own employer.\[9\] The evaluation must include watching the operator drive; OSHA says a written exam alone does not meet it.\[10\] Re-evaluation is due at least every 3 years and sooner after any of five triggers.\[11\] Trucks are examined before being put in service, at least daily.\[12\]
- Every sling and its fastenings is inspected each day before use by a competent person the employer designates.\[13\]\[14\] Only alloy steel chain slings carry a rule-required periodic thorough inspection (at least every 12 months) with a record of the most recent month inspected.\[14\]\[15\]\[16\]\[17\]
- Overhead and gantry cranes have frequent inspections (daily to monthly) and periodic inspections (1 to 12 months).\[18\] Hooks and hoist chains get a daily visual check plus a monthly inspection with a signed certification record. Running ropes get a monthly thorough inspection with a record.\[19\]\[20\]
- Stored oxygen cylinders must be 20 ft from fuel-gas cylinders and combustibles, or behind a noncombustible barrier at least 5 ft high rated at least half an hour.\[21\]\[22\]
- Compressed air for cleaning must be reduced to less than 30 psi, and used only with effective chip guarding and PPE.\[23\] OSHA's 1994 letter says employers should not let workers clean themselves or their clothing with compressed air.\[24\]
- Aluminum cut on a water table can release hydrogen that collects under the plate and detonates (maker's manual).\[25\]\[26\] Metal dust is covered by NFPA 660, chapter 22 (the former NFPA 484).\[27\]\[28\] OSHA has no combustible dust standard of its own: its 23 May 2016 letter of interpretation says "OSHA does not have a specific standard that addresses the mitigation of fire, deflagration, or explosion hazards associated with combustible dusts." It enforces through the General Duty Clause, Section 5(a)(1), guided by the Combustible Dust NEP, CPL 03-00-008 (11 March 2008).
- Recordkeeping applies to fabricated metal shops above the small-employer exemption. The 300A is posted 1 February to 30 April.\[29\] Establishments with 20–249 employees in manufacturing send the 300A to OSHA's Injury Tracking Application (ITA) by 2 March.\[30\] Those with 100+ employees in NAICS 3321, 3323, 3324, 3325, 3326, 3327 or 3328 also send 300 and 301 data.\[31\]\[32\]
- A case is recordable on the treatment test when care goes beyond OSHA's first-aid list. That list is complete, and who gives the care does not matter.\[33\]
- Report a fatality within 8 hours. Report an in-patient hospitalization, amputation or loss of an eye within 24 hours.\[34\]\[35\] A death is reportable if it occurs within 30 days of the incident; the other three if they occur within 24 hours of it.\[34\]\[36\]
- NFPA 70E-2027 is current: issued 16 April 2026, effective 6 May 2026.\[37\] Arc flash labels and risk assessments are reviewed at intervals of no more than 5 years (secondary).\[38\]\[39\]
- OSHA's On-Site Consultation Program is free and confidential, and separate from OSHA or State Plan enforcement.\[40\] 22 State Plans cover private-sector employers.\[41\]
- An AI tool can flag missing tags, overdue dates and missing record fields from photos and logs. It must not decide whether a lifting device is fit for service, whether a worker is qualified, whether a case is recordable, or whether energized work may go ahead.
- Several of the quotes below were read from OSHA's own pages as returned by the search tool. eCFR's API refused automated access. Re-open each URL before committing the quote (see section 9).

## 2. Corrections

| # | What we believe | Verdict | Right fact | Source |
|---|---|---|---|---|
| 1 | Moving material hurts more people than machines do. | Partly right, needs rewording | BLS 2018 days-away cases in NAICS 332: parts and materials were the source of 4,260 cases and machinery 2,320, about 1.8 to 1. But by event, contact with objects and equipment was about 41–49% of days-away cases in 2018–2020, against about 27–28% for overexertion.\[42\]\[43\]\[44\]\[45\] The figures are 2018–2020; the 2023–24 tables exist only as Excel files and were not read. | BLS SOII tables R3 2018 and R4 2018–2020 (via subagent) |
| 2 | Employer certifies its own forklift drivers after training and an on-truck, in-workplace evaluation, at least every three years. | Right, add detail | The 3-year interval is for the performance evaluation. Refresher training plus evaluation is also required after unsafe driving, an accident or near miss, a failed evaluation, a new truck type, or a changed workplace.\[11\] The certification must give the operator's name, the training date, the evaluation date and who trained or evaluated.\[12\] A written test alone is not an evaluation.\[10\] | 1910.178(l); OSHA LOI 2005-08-01 |
| 3 | Slings, chains, magnets, clamps and below-the-hook devices need a check before each use and a recorded one at set intervals; homemade lifters need rated and marked capacities. | Partly right | OSHA 1910.184 requires a daily before-use inspection of every sling, and a recorded periodic inspection (at least every 12 months) only for alloy steel chain slings.\[14\]\[46\]\[47\] OSHA text on plate magnets, clamps and below-the-hook devices, and the ASME B30.20 / BTH-1 marking rules, were not found in this run. | 1910.184(d), (e)(3) |
| 4 | Fire watch at least 30 minutes by OSHA, longer by NFPA 51B's current edition. | Right but out of date in detail | OSHA: at least half an hour. NFPA 51B-2024: 1 hour baseline, but the PAI may reduce it to no less than 30 minutes, and may add up to 3 hours of monitoring. So the current edition is not always longer. | 29 CFR 1910.252(a)(2)(iii), osha.gov; secondary: tigersafetyrentals.com, thestandardsnavigator.com |
| 5 | Each chemical needs an SDS reachable on shift; the label/SDS rule changed in 2024 with dates still to come. | Out of date | The 2024 rule (published 20 May 2024, effective 19 July 2024) had its dates moved by four months on 15 January 2026.\[48\] The new dates are 19 May 2026 (substances, makers and distributors), 20 November 2026 (employers, substances), 19 November 2027 (mixtures, makers and distributors) and 19 May 2028 (employers, mixtures).\[3\]\[4\] Only the last two are still to come. | Federal Register 2026-00653; osha.gov extension notice |
| 6 | A shop with more than 10 employees keeps the 300 log, posts the summary 1 Feb–30 Apr, and may have to send it in electronically. | Right on posting; too weak on e-filing | All of manufacturing (NAICS 31-33) is in Appendix A, so a shop with 20–249 employees must send the 300A by 2 March.\[30\] A shop with 100+ employees in NAICS 3323 (architectural and structural metals) or several other 332x codes must also send 300 and 301 data.\[49\]\[50\] | 1904 Subpart E Appendices A and B |
| 7 | Aluminum, and fine dust in a plasma table's collector, can burn or explode. | Right; standard reference out of date | Confirmed by the maker's manual for water tables (hydrogen).\[25\] The governing NFPA document is now NFPA 660 (2025), chapter 22 for metals, which replaced NFPA 484, 652 and 654 on 6 December 2024.\[27\]\[51\] | Hypertherm manual; NFPA 660 page; secondary |
| 8 | Blowing off clothes or skin with shop air is dangerous at any pressure; cleaning air is limited to 30 psi at the nozzle. | Wording wrong | The rule is "less than 30 p.s.i." and "only with effective chip guarding and personal protective equipment".\[23\] The limit is the dead-ended static pressure (secondary, citing OSHA STD 01-13-001).\[52\]\[53\] On clothing and skin, OSHA's 1994 letter says employers "should not allow" it. The explicit prohibition is the maritime rule 1917.154, which OSHA calls good practice for all industries.\[24\] | 1910.242(b); OSHA LOI 1994-01-14 |
| 9 | (Implied by the brief) NFPA 70E's current edition | Out of date if 2024 is assumed | The 2027 edition was issued 16 April 2026 and took effect 6 May 2026.\[37\] | nfpa.org 70E page |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Forklift re-evaluation interval | ≤3 years | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 | "An evaluation of each powered industrial truck operator's performance shall be conducted at least once every three years."\[9\] | read 2026-12-28 |
| 2 | Who trains and evaluates forklift drivers | Persons with knowledge, training, experience (employer's choice) | same | "All operator training and evaluation shall be conducted by persons who have the knowledge, training, and experience to train powered industrial truck operators and evaluate their competence."\[9\] | read 2026-12-28 |
| 3 | Forklift certification contents | Name, training date, evaluation date, trainer/evaluator | https://www.govinfo.gov/content/pkg/CFR-2010-title29-vol5/pdf/CFR-2010-title29-vol5-sec1910-178.pdf | "The certification shall include the name of the operator, the date of the training, the date of the evaluation, and the identity of the person(s) performing the training or evaluation."\[54\] | CFR 2010 ed.; read 2026-12-28 |
| 4 | Written test is not an evaluation | Practical observation needed | https://www.osha.gov/laws-regs/standardinterpretations/2005-08-01?seq_no=2 | "The \"evaluation\" of \"performance\" required by the standard cannot be met by a written exam alone."\[10\] | 2005-08-01 |
| 5 | Truck pre-use exam | Before service; round-the-clock: each shift | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 | "Where industrial trucks are used on a round-the-clock basis, they shall be examined after each shift."\[9\] | read 2026-12-28 |
| 6 | Daily sling inspection | Each day before use, competent person | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.184 | "Each day before being used, the sling and all fastenings and attachments shall be inspected for damage or defects by a competent person designated by the employer."\[14\] | read 2026-12-28 |
| 7 | Alloy chain sling periodic inspection | ≤12 months | same | "Such inspections shall in no event be at intervals greater than once every 12 months."\[14\]\[17\]\[55\]\[56\] | read 2026-12-28 |
| 8 | Crane inspection classes | Frequent daily–monthly; periodic 1–12 months | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.179 | "Frequent inspection - Daily to monthly intervals." / "Periodic inspection - 1 to 12-month intervals."\[18\] | read 2026-12-28 |
| 9 | Crane hook record | Daily visual, monthly certified | same | "Visual inspection daily; monthly inspection with a certification record which includes the date of inspection, the signature of the person who performed the inspection and the serial number, or other identifier, of the hook inspected."\[18\] | read 2026-12-28 |
| 10 | Rope record | Monthly certification record | same | "A certification record shall be available for inspection which includes the date of inspection, the signature of the person who performed the inspection and an identifier for the rope which was inspected."\[18\] | read 2026-12-28 |
| 11 | O2 / fuel-gas storage separation (secondary quoting 1910.253(b)(4)(iii)) | 20 ft or 5 ft barrier, ½ h | https://hazcomfast.com/osha-standard/1910-253-oxygen-fuel-gas-welding | "a minimum distance of 20 feet (6.1 m) or by a noncombustible barrier"\[22\] | read 2026-12-28 |
| 12 | Compressed-air cleaning limit | <30 psi with chip guarding + PPE | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.242 | "Compressed air shall not be used for cleaning purposes except where reduced to less than 30 p.s.i. and then only with effective chip guarding and personal protective equipment."\[23\] | read 2026-12-28 |
| 13 | Air on body/clothing | Employers should not allow | https://www.osha.gov/laws-regs/standardinterpretations/1994-01-14 | "Employers should not allow employees to use compressed air for cleaning themselves or their clothing in general industry situations."\[24\] | 1994-01-14 |
| 14 | OSHA fire watch | ≥30 min, 29 CFR 1910.252(a)(2)(iii) | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.252 | "A fire watch shall be maintained for at least a half hour after completion of welding or cutting operations to detect and extinguish possible smoldering fires." | read 2026-12-28 |
| 15 | NFPA 51B-2024 fire watch | 1 h, PAI may cut to ≥30 min, +≤3 h monitoring (secondary) | https://thestandardsnavigator.com/2026/09/29/hot-work-requirements/ | "NFPA 51B-2024 is not enforced by OSHA, which references only the 1962 edition."\[7\] | 2026-09-29 |
| 16 | HazCom extension | All four dates +4 months | https://www.federalregister.gov/documents/2026/01/15/2026-00653/hazard-communication-standard | "The compliance date in § 1910.1200(j)(2)(i) is extended from January 19, 2026, until May 19, 2026; the compliance date in § 1910.1200(j)(2)(ii) is extended from July 20, 2026 to November 20, 2026"\[2\] | 2026-01-15 |
| 17 | HazCom interim choice | Old, new or both | https://www.osha.gov/hazcom/rulemaking/extension | "chemical manufacturers, importers, distributors, and employers may comply with either the previous version of the standard, the updated standard, or both."\[57\] | 2026-01-15 |
| 18 | HazCom mixture dates (secondary) | 19 Nov 2027; 19 May 2028 | https://www.thecompliancecenter.com/help-center/articles/osha-pushes-hcs-deadlines-back-four-months/ | "Extended from July 19, 2027, to November 19, 2027"\[3\] | read 2026-12-28 |
| 19 | Manufacturing in Appendix A | 300A e-filing at 20–249 | https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904 | "31-33 | Manufacturing."\[30\] | read 2026-12-28 |
| 20 | Appendix B 332x codes | 3321, 3323–3328 | https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904SubpartEAppB | "3323 | Architectural and Structural Metals Manufacturing."\[50\] | read 2026-12-28 |
| 21 | Appendix B rule | 100+ employees submit 300/301 | https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904 | "If your establishment had 100 or more employees at any time during the previous calendar year, and your establishment is classified in an industry listed in appendix B to subpart E of this part, then you must electronically submit information from OSHA"\[30\] | read 2026-12-28 |
| 22 | Reporting clock | 8 h / 24 h | https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904/subpart-E/section-1904.39 | "Eight (8) hours for a fatality, and twenty-four (24) hours for an in-patient hospitalization, an amputation, or a loss of an eye."\[34\] | read 2026-12-28 |
| 23 | Reportable window | Death ≤30 days; others ≤24 h | https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.39 | "You must only report a fatality to OSHA if the fatality occurs within thirty (30) days of the work-related incident."\[36\] | read 2026-12-28 |
| 24 | Recording criteria | Death, days away, restriction, treatment beyond first aid, LOC | https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.7 | "You must consider an injury or illness to meet the general recording criteria, and therefore to be recordable, if it results in any of the following: death, days away from work, restricted work or transfer to another job, medical treatment beyond first aid, or loss of consciousness."\[33\] | read 2026-12-28 |
| 25 | First-aid list is closed | Complete list | same | "No, this is a complete list of all treatments considered first aid for part 1904 purposes."\[33\] | read 2026-12-28 |
| 26 | NFPA 660 | 2025 ed.; next cycle Fall 2027 | https://www.nfpa.org/codes-and-standards/nfpa-660-standard-development/660 | "NFPA 660 moved from Fall 2028 to the Fall 2027 revision cycle."\[58\] | read 2026-12-28 |
| 27 | NFPA 70E current | 2027; issued 16 Apr 2026, effective 6 May 2026 | https://www.nfpa.org/codes-and-standards/nfpa-70e-standard-development/70e?l=57 | "Issuance: 4/16/2026; Effective: 5/6/2026"\[37\] | 2026-04-16 |
| 28 | Arc flash label review (secondary) | ≤5 years | https://www.zechengineers.com/blog/arc-flash-label-requirements/ | "reviewed for accuracy at intervals not to exceed five years"\[39\] | read 2026-12-28 |
| 29 | Aluminum on water table | Hydrogen detonation | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104643&format=pdf | "free hydrogen gas may collect under the workpiece and detonate"\[25\] | read 2026-12-28 |
| 30 | On-Site Consultation | No cost, confidential | https://www.osha.gov/consultation | "Confidential - separate from OSHA or State Plan enforcement activities"\[40\] | read 2026-12-28 |
| 31 | State Plans | 22 cover private sector | https://www.osha.gov/stateplans | "There are currently 22 State Plans covering both private sector and state and local government workers, and seven State Plans covering only state and local government workers."\[41\] | read 2026-12-28 |
| 32 | NAICS 332 days-away by source, 2018 | Parts & materials 4,260; machinery 2,320 of 16,190\[45\] | https://www.bls.gov/iif/nonfatal-injuries-and-illnesses-tables/soii-case-and-demographic-characteristics-historical-data/2018/case-and-demographic-characteristics-table-r3-2018.htm | not copied (subagent read the table cells; no sentence) | data 2018 |
| 33 | NAICS 332 days-away by event, 2020 | Contact 6,730; overexertion 4,400 of 16,540\[44\] | https://www.bls.gov/iif/nonfatal-injuries-and-illnesses-tables/case-and-demographic-characteristics-table-r4-2020.htm | not copied (row read from search snippet) | data 2020 |
| 34 | NAICS 332 TRC rate 2024 | 3.2 per 100 FTE\[59\] | https://www.bls.gov/web/osh/table-1-industry-rates-national.htm | not copied (row read from search snippet) | released 2026-01-22 |
| 35 | Fabricated metal fatalities 2023 | 59 total; 15 contact incidents\[60\]\[61\] | https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-table-a-1-2023.htm | "Fabricated metal product manufacturing | 332 | 59"\[60\] | data 2023 |
| 36 | eCFR currency | Title 29 up to date as of 22 Dec 2026 | https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-N/section-1910.178 | "Displaying title 29, up to date as of 12/22/2026. Title 29 was last amended 12/11/2026."\[62\] | 2026-12-22 |

## 4. Findings

### 4.1 Lifting and moving

**Overhead, gantry and jib cranes.** 1910.179 sets two inspection classes. Frequent inspections run daily to monthly. Periodic inspections run every 1 to 12 months, depending on activity, severity of service and environment.\[20\] Three items carry a record. Hooks get a daily visual check and a monthly certified inspection, with date, signature and hook identifier. Hoist chains get the same, with a chain identifier. Running ropes get a monthly thorough inspection with a certification record.\[18\]\[20\] Secondary sources agree that 1910.179(j)(3), the periodic inspection itself, carries no record requirement in the federal text. Keep the vendor's annual report anyway.\[63\]\[64\] Whether a wall- or column-mounted jib crane falls under 1910.179 was not confirmed in this run; see section 9.

**Slings.** 1910.184 covers alloy chain, wire rope, metal mesh, fiber rope and synthetic web slings.\[15\] Every sling, with its fastenings and attachments, is inspected each day before use by a competent person the employer designates. Damaged slings come out of service at once.\[14\]\[47\] Alloy chain slings also need a thorough periodic inspection, at intervals set by use but never more than 12 months apart, done by a competent person, with a record of the most recent month inspected.\[14\]\[17\]\[47\] Secondary sources reading the same standard add these points. Chain slings must carry permanent identification of size, grade, rated capacity and reach.\[17\] Chain slings heated above 1000 °F are removed permanently. New and repaired chain slings are proof tested, with a certificate kept on file.\[15\]\[46\]

**Plate magnets, plate clamps, spreader beams and shop-made lifters.** No OSHA text on these was found in this run. ASME B30.20 (below-the-hook devices) and ASME BTH-1 (design) are the usual references, but their scope pages were not opened. Treat "homemade lifters need a rated capacity marked on them" as good practice pending a source, not as a confirmed rule.

**Forklifts.** The employer trains, evaluates and certifies each operator. Training and evaluation are done by persons with "the knowledge, training, and experience" to do so, and no outside licence is named.\[9\] The evaluation must include observed driving.\[10\] It recurs at least every 3 years, and sooner after any of five triggers.\[11\] The certification states the operator's name, training date, evaluation date and evaluator. Trucks are examined before being put in service, at least daily, or after each shift on round-the-clock use.\[12\] A secondary source cites a 7 February 2000 OSHA interpretation: a written record of the daily exam is the employer's choice, not a rule.\[65\] That letter was not opened.

**What goes wrong, with measured shares.** BLS figures for NAICS 332 (fabricated metal product manufacturing), from the subagent's reading of BLS tables:
- Days-away cases by source, 2018: parts and materials 4,260 (26.3%), machinery 2,320 (14.3%), containers 1,320 (8.2%), handtools 1,150 (7.1%), vehicles 450 (2.8%), out of 16,190.\[45\]
- Days-away cases by event, 2020: contact with objects and equipment 6,730 (40.7%), of which struck by 2,980 and caught in or compressed by 2,050; overexertion and bodily reaction 4,400 (26.6%), of which lifting or lowering 1,520; falls 2,170; out of 16,540. In 2018 and 2019, contact was 49% and 48%, and overexertion 27–28%.\[42\]\[43\]\[44\]
- Fatalities, 2023: 59 in NAICS 332, of which 15 were contact incidents and 12 transportation incidents.\[60\]\[61\]\[66\]
- Total recordable case rate, 2024: 3.2 per 100 full-time workers.\[59\]\[67\]

What this means for the module: material, not machines, is the most common source of disabling injury in a fab shop. But the injury mechanism is mostly being struck or caught, not strains. Write "handling plate and parts" and "struck by or caught between" as the headline risk, not "lifting". 2020 is distorted by COVID exposure cases. The 2023–24 detailed tables were not read.

**Rolling over and standing plate; storing plate, bar and cylinders.** No OSHA plate-specific text was found. The cylinder rule is specific: stored oxygen must be 20 ft from fuel gas and combustibles, or behind a 5 ft noncombustible barrier rated half an hour. Secondary sources add two more points from 1910.253(b): fuel-gas cylinders stored inside a building are limited to 2,000 cu ft total, or 300 lb of LP-gas, and cylinders not in use need valve caps.\[68\]

**Two-minute start-of-shift check (crane and rigging).**
1. Upper limit switch tried under no load (secondary source cites 1910.179(n)(4)).\[69\]
2. Hook: no cracks, no opening or twist, latch works.
3. Hoist chain or rope: no kinks, broken wires or stretched links.
4. Each sling: tag legible; no cuts, burns, crushed or stretched links; never knotted.
5. Magnet or clamp: rated load marked, pads clean, battery or backup indicator green where fitted.
6. Monthly record for hooks, chains and ropes is not overdue.

**Two-minute check (forklift).** Tires and forks undamaged. Mast chains and hydraulics free of leaks. Horn, lights and brakes work. Seat belt is present. Data plate is legible and the attachment is listed on it. Operator's certification is less than 3 years old.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Reading osha.gov and ecfr.gov in a browser | Works | Works | The same on both | May be filtered by proxy; not found |
| Keeping crane, sling and forklift logs in a spreadsheet | Excel or LibreOffice Calc | LibreOffice Calc | Any | Use the IT-approved program; company data stays on company storage |
| Photos of tags for an AI check | Works | Works | Personal account OK | Company policy on uploading site photos applies; not found |

### 4.2 Fire, dust, gas and air

**Hot work away from the welding bay.** OSHA's general-industry rule, 29 CFR 1910.252(a)(2)(iii), says on osha.gov: "A fire watch shall be maintained for at least a half hour after completion of welding or cutting operations to detect and extinguish possible smoldering fires." It sets 35 ft rules for combustibles and calls for a permit, "preferably written" (secondary). It incorporates NFPA 51B's 1962 edition. Current NFPA 51B (2024) sets a 1-hour fire watch. The PAI may cut it to no less than 30 minutes where no fire hazards justify the hour, and may add up to 3 hours of monitoring. The 2024 edition also accepts a "documented" (digital) permit (secondary).\[6\]\[8\] Take the longest time required by OSHA, your fire code, your insurer and any customer contract.\[5\]\[6\]

**Plasma and oxy-fuel tables.** Hypertherm's manuals warn that aluminum cut underwater, or with water touching its underside, can make hydrogen. That hydrogen collects under the plate and can detonate. The makers' fix is an aeration manifold on the table floor.\[25\]\[70\] A later Hypertherm safety sheet says never to cut aluminum-lithium alloys in the presence of water.\[71\]\[72\]

**Dust collectors and combustible dust.** NFPA 660 (2025 edition) replaced NFPA 61, 484, 652, 654, 655 and 664 on 6 December 2024 (secondary).\[27\]\[51\] Its metals chapter (22) is the former NFPA 484.\[27\] A dust hazard analysis (DHA) remains required (secondary).\[28\]\[73\] Its next revision is in the Fall 2027 cycle.\[58\] OSHA's letter of interpretation of 23 May 2016 states: "OSHA does not have a specific standard that addresses the mitigation of fire, deflagration, or explosion hazards associated with combustible dusts." OSHA enforces through the General Duty Clause, Section 5(a)(1), with guidance from the Combustible Dust National Emphasis Program, CPL 03-00-008 (11 March 2008); the directive's text was not opened, see section 9. Practical points: don't mix steel sparks into a collector that has taken aluminum or magnesium fines, and empty bins on a schedule.

**Propane, oxygen, flashback arrestors.** OSHA's cylinder storage rule is given in 4.1. No primary text requiring flashback arrestors at the torch was found. Flashback arrestors are commonly called for by ANSI Z49.1 and the makers, but the scope page for Z49.1 was not opened. Treat as not found.

**Compressed air.** The cleaning limit is less than 30 psi, with chip guarding and PPE. Secondary sources say it is measured as dead-ended static pressure. They also say the beryllium (1910.1024) and silica (1910.1053) standards restrict compressed-air cleaning whatever the pressure.\[52\] On clothing and skin, OSHA's 1994 letter says employers should not allow it, and calls the maritime prohibition (1917.154) good practice for all industries.\[24\]

**One-page hot work permit (print on one sheet).**

```
HOT WORK PERMIT - good for one shift only        Permit no. ______
Site/area: ____________________  Date: ________  Shift: ________
Work: [ ] weld  [ ] cut (plasma/oxy-fuel)  [ ] grind  [ ] braze  [ ] other ____
Could the work be moved to the welding bay instead?  [ ] yes -> move it  [ ] no

WITHIN 35 FT (11 m) OF THE WORK
[ ] Combustibles moved away, or covered with fire-rated blankets/guards
[ ] Floor swept; openings, cracks, ducts and floor drains covered
[ ] No flammable liquids, vapours, aluminium/magnesium fines or dust layers
[ ] Dust collector and plasma-table bin not within reach of sparks
[ ] Walls/ceilings: nothing combustible on the far side (check it)
[ ] Gas cylinders secured, upright, oxygen kept apart from fuel gas
[ ] Torch hoses, regulators and flashback arrestors checked
[ ] Fire extinguisher (type/size: ______) at the work; operator trained
[ ] Sprinklers/detection in service, or impairment noted: ________

FIRE WATCH
Name: _____________  Trained on the extinguisher and alarm: [ ] yes
Watch during the work and for at least: [ ] 30 min (OSHA minimum)
[ ] 60 min (NFPA 51B baseline; PAI may set 30-60)  Other: ____ min
Additional monitoring after the watch (up to 3 h, PAI decides): ____ h
Watch ended at: ____  Area checked by: ________  No fire found: [ ]

AUTHORIZATION
Person authorizing (PAI): __________  Signature: ______  Time: ____
Hot work operator: _________________  Signature: ______
Keep this permit with the job records for at least ____ days.
```

The 30-minute box is OSHA's floor. Tick 60 if your fire code, insurer or contract names NFPA 51B.\[7\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Printing the permit above (plain text) | Notepad or Word | Any editor or LibreOffice Writer | The same on both | The same on both |
| Fillable PDF permits from insurers | Edge or Acrobat Reader | Firefox or Okular, form support varies; not found | Free readers fine | IT may require a specific reader; not found |
| Digital permit apps | Vendor-dependent; not found | Vendor-dependent; not found | Check licence | IT approval and company data rules apply |

### 4.3 Chemicals and electricity

**Hazard communication after the 2024 update.** The rule was published 20 May 2024 and took effect 19 July 2024 (secondary, Federal Register summary). It aligns mainly with GHS Revision 7.\[48\] The January 2026 final rule moved each compliance date by four months:\[2\]

| Paragraph | Who | Old date | New date | Status at 28 Dec 2026 |
|---|---|---|---|---|
| (j)(2)(i) | Manufacturers, importers, distributors: substances | 19 Jan 2026 | 19 May 2026\[3\] | Passed |
| (j)(2)(ii) | Employers: update alternative workplace labels, written program, training for substances | 20 Jul 2026 | 20 Nov 2026\[3\]\[4\] | Passed |
| (j)(3)(i) | Manufacturers etc.: mixtures | 19 Jul 2027 | 19 Nov 2027\[3\] | 11 months away |
| (j)(3)(ii) | Employers: same tasks for mixtures | 19 Jan 2028 | 19 May 2028\[3\]\[4\] | 17 months away |

Until each date, OSHA says parties may comply with the old version, the new one, or both.\[57\] Most shop products (paints, primers, cutting fluids, urethane and hot-melt adhesives, anti-spatter) are mixtures. Expect most revised SDSs and labels to arrive before 19 November 2027, with your own update due by 19 May 2028. The small-container labelling text in the 2024 rule, and the HazCom SDS-access paragraph, were not opened in this run; see section 9.

**Coatings, galvanizing fume, cutting fluids, urethane and hot melt.** No primary source was opened in this run on galvanized-steel fume, metalworking fluids or isocyanate adhesives. Not covered.

**Electrical work.** NFPA 70E-2027 is the current edition, issued 16 April 2026 and effective 6 May 2026.\[37\]\[74\] Secondary sources describe the 2027 label rules (130.5(H)). Labels show the nominal voltage, the arc flash boundary, and one of: incident energy with its working distance, the PPE category, minimum arc rating, or site-specific PPE level. Incident energy and PPE category are never both on one label. Label data is reviewed at least every 5 years.\[39\]\[75\] The 2027 edition also adds an "additional person" requirement for some energized work, and treats qualification as task-specific (secondary).\[76\]\[77\] OSHA's own text on qualified persons (1910.332, 1910.399), extension cords and temporary wiring (1910.305) was not opened in this run.

**When to stop and call an electrician.** These are advice, not quoted rule:
- Any panel cover off.
- Any breaker that trips again after one reset.
- Any cord with damaged insulation or a missing ground pin.
- Any welding-machine or plasma-supply hook-up to a new circuit.
- Any work inside a label's arc flash boundary.
- Any label older than 5 years, or written before equipment changed.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| SDS library as PDFs in a shared folder | File Explorer, any PDF reader | Any file manager and PDF reader | The same on both | Must be reachable by every shift without a login they lack; IT controls shares |
| Arc flash study software | Not covered | Not covered | Not covered | Not covered |
| Label printers for GHS workplace labels | Vendor drivers, mostly Windows; not found | Driver support varies; not found | Not found | IT installs drivers |

### 4.4 The program and its records

**Recordkeeping (Part 1904).** Fabricated metal shops above the small-employer cut-off keep the 300 log, the 301 incident report and the 300A summary. The 300A is posted 1 February to 30 April.\[29\] OSHA's Recordkeeping Policies and Procedures Manual (CPL-02-00-172) states: "Section 1904.1 provides that companies with ten or fewer employees at all times during the previous calendar year are not required to routinely keep injury and illness records." The count is company-wide and includes full-time, part-time, temporary and seasonal staff, so "more than 10" is the right way to state it. Electronic submission by 2 March each year:
- 20–249 employees, any manufacturing NAICS (Appendix A, 31-33): 300A data.\[29\]\[30\]
- 250+ employees: 300A data.\[29\]
- 100+ employees in NAICS 3321 (forging and stamping), 3323 (architectural and structural metals), 3324 (boiler, tank and container), 3325 (hardware), 3326 (spring and wire), 3327 (machine shops) or 3328 (coating and heat treating): 300 and 301 data as well.\[31\]\[32\]

A secondary source says late data is accepted through 31 December.\[78\]\[79\] Under 29 CFR 1904.33(a): "You must save the OSHA 300 Log, the privacy case list (if one exists), the annual summary, and the OSHA 301 Incident Report forms for five (5) years following the end of the calendar year that these records cover."

**Recordable or not.** A case is recordable if it results in death, days away, restricted work or transfer, medical treatment beyond first aid, or loss of consciousness, or is a significant diagnosed injury. The first-aid list in 1904.7(b)(5)(ii) is complete. Treatment on it stays first aid even when a physician gives it.\[33\] Treatment not on it is medical treatment, whoever gives it.\[80\]\[81\]

**First hours after a serious injury.**
1. Care for the injured person and call emergency services.
2. Make the area safe; lock out the machine or crane; don't disturb the scene more than rescue needs.
3. Fatality: report to OSHA within 8 hours. In-patient hospitalization, amputation or loss of an eye: report within 24 hours of learning of it. Report by phone to the area office, by 1-800-321-OSHA, or online.\[34\]\[35\]\[82\] A message left at a closed office does not count.\[36\]\[82\]
4. A single report covers related events. If you reported a hospitalization in time, a later amputation from the same incident needs no second report (OSHA letter, 8 January 2021).\[83\]
5. Record the case on the 300 and 301: 29 CFR 1904.29(b)(3) says "You must enter each recordable injury or illness on the OSHA 300 Log and 301 Incident Report within seven (7) calendar days of receiving information that a recordable injury or illness has occurred."
6. Write down witnesses, photos and the equipment's inspection records.

**Written programs.** Which written programs a 20–200 person shop must have was not fully sourced. Confirmed in this run:
- HazCom written program (1910.1200(h)(1), named in the extension rule).\[4\]
- Forklift certification (a record, not a program).
- Crane and sling inspection records.

Not opened this run: lockout (already in the skill), respiratory protection, the emergency action / fire prevention plan threshold (more than 10 employees in writing), PPE hazard assessment certification, and hearing conservation (already in the skill). Treat these as not found here.

**Training that must be recorded (confirmed here).**
- Forklift certification.
- HazCom training for newly identified hazards by the extended dates.\[4\]

OSHA's "Training Requirements by Standard" publication (OSHA 2254) is linked from osha.gov but was not opened.

**Free help and state plans.** On-Site Consultation is no cost and confidential, separate from OSHA or State Plan enforcement, and run by state agencies or universities.\[40\]\[84\] Secondary sources say the employer must correct serious hazards found.\[85\] There are 22 State Plans covering private employers: Alaska, Arizona, California, Hawaii, Indiana, Iowa, Kentucky, Maryland, Michigan, Minnesota, Nevada, New Mexico, North Carolina, Oregon, Puerto Rico, South Carolina, Tennessee, Utah, Vermont, Virginia, Washington and Wyoming (list from secondary sources matching OSHA's count).\[86\]\[87\] State Plans must be at least as effective as OSHA and may be stricter.\[41\]\[88\] Look up your state's own rules before using the federal calendar.

**One-year calendar for one person.**

| When | Task | Basis |
|---|---|---|
| Every shift | Forklift exam; crane function check; sling check; hot work permits | 1910.178(q)(7); 1910.179(j)(2); 1910.184(d) |
| Monthly | Hook, hoist chain and rope certification records for each crane | 1910.179(j)(2), (m) |
| Monthly | Review the 300 log; check every case was entered within 7 days | 1904.29(b)(3) |
| Quarterly | Walk cylinder storage, dust collector bins, cords and air nozzles | Good practice |
| By 31 January | Certify the 300A (company executive) | 1904.32 (secondary) |
| 1 Feb – 30 Apr | Post the 300A | 1904.32 |
| By 2 March | ITA: 300A (20+ employees), plus 300/301 (100+ in Appendix B) | 1904.41 |
| Every 12 months max | Thorough inspection of each alloy chain sling, with a record\[14\]\[17\] | 1910.184(e)(3) |
| 1–12 months | Periodic crane inspection (keep the vendor report) | 1910.179(j)(3) |
| Track per person | Forklift evaluations at 3 years; stagger them | 1910.178(l)(4)(iii) |
| Before 19 Nov 2027 and 19 May 2028 | Swap in revised SDSs; update labels, written program, training\[3\]\[4\] | 1910.1200(j)(3) as extended |
| ≤5 years | Review arc flash labels and the study | NFPA 70E-2027 (secondary) |
| When the process changes | Update the dust hazard analysis | NFPA 660 (secondary) |

**What an AI tool can and mustn't do.** These limits hold for every AI assistant and coding agent.

It can:
- Read photos for missing or illegible sling tags, uncapped or unchained cylinders, oxygen racks next to fuel gas, damaged cords, and missing GHS labels.
- Read logs for overdue monthly crane records, forklift evaluations older than 3 years, and certifications missing a required field.
- Check 300A totals against the 300 log.
- Compare a case's treatment against the closed first-aid list and show the matching item.
- Draft permits and calendars.

It mustn't:
- Decide that a hook, sling, magnet or lifter is fit for service.
- Decide that a person is competent or qualified.
- Make the final recordability or reporting call; the employer does.
- Authorize hot work or energized work.
- Estimate incident energy.
- Estimate distances from a photo for compliance.

Differences between tools: no vendor documentation was opened in this run. Feature differences between Claude, ChatGPT/Codex, Gemini, GitHub Copilot and Cursor (photo input, file access, data retention, enterprise controls) are not found here. The one difference that is certain is where the data goes. A model run on your own PC keeps photos and injury records on that machine. A cloud assistant sends them to the vendor. On a company PC, IT and company policy decide which, if either, may receive injury records, which include medical information.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| OSHA ITA submission | Browser | Browser | The same on both | Needs the company's ITA account; not found whether IT blocks it |
| OSHA 300/300A/301 forms | Fillable PDF / Excel from OSHA (versions not found) | Open in LibreOffice; fidelity not checked | Free | Use company copy; the log holds medical data, so store it accordingly |
| Local AI model for record checks | Possible; not tested | Possible; not tested | Admin can install | Usually needs IT approval; not found |
| Cloud AI with injury records | Works | Works | Personal choice | Company policy decides; privacy cases in the 300 need care |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| OSHA Injury Tracking Application (ITA) | E-file 300A, 300, 301 by 2 March | Web service, no version | n/a | Browser | Browser | US government service, free | OSHA ITA (via 1904.41; page not opened) |
| eCFR (ecfr.gov) | Current text of 29 CFR | Up to date as of 22 Dec 2026\[62\] | Updated daily | Browser | Browser | US government, free; automated API access refused this run | ecfr.gov page |
| OSHA forms 300/300A/301 | Records | not found | not found | Open PDF/Excel | LibreOffice (version not found) | Free | not opened |
| Hot work permit (section 4.2) | Printable permit | v1 (this report) | 2026-12-28 | Print | Print | Apache-2.0 with the repository | this report |

## 6. Changing in the next 12 months

- **2 March 2027:** ITA deadline for 2026 data. 300A posting runs 1 February–30 April 2027.
- **19 November 2027:** HazCom mixtures deadline for manufacturers, importers and distributors.\[3\]\[4\] Revised SDSs and labels for paints, fluids and adhesives should arrive by then.
- **19 May 2028** (outside 12 months, plan now): employers' mixture deadline for labels, the written program and training.\[4\]
- **Fall 2027 revision cycle for NFPA 660:** a new edition is in progress; the edition year is not confirmed.
- **NFPA 70E-2027** has been in effect since 6 May 2026. Labels and programs built on the 2024 edition should be reviewed at the next 5-year review or system change.
- **NFPA 51B:** next edition listed as 2029 (secondary).\[8\] No change due within 12 months.
- No end-of-support dates for software were researched; not found.

## 7. Common mistakes

| Mistake (incl. ones AI assistants make) | Correct | Source |
|---|---|---|
| "Cranes need an annual OSHA inspection and that's it." | Frequent inspections daily to monthly; periodic every 1–12 months; monthly certified records for hooks, hoist chains and ropes.\[64\]\[89\] | 1910.179(j), (m) |
| "Forklift certification lasts 3 years, then you renew the card." | The 3 years is a maximum between performance evaluations. Refresher training and evaluation come sooner after five triggers. There is no national card; the employer certifies.\[90\]\[91\] | 1910.178(l)(4), (l)(6) |
| "Only an outside school or OSHA can certify a forklift driver." | The employer certifies. Trainers and evaluators need the knowledge, training and experience; no outside body is named.\[9\] | 1910.178(l)(1)(ii), (l)(6) |
| "A written forklift test is enough for the 3-year evaluation." | Not by itself; it must include observed operation.\[10\] | OSHA LOI 2005-08-01 |
| "All slings need a written annual inspection under OSHA." | Daily before-use inspection for all slings. The rule-required periodic record is for alloy chain slings only, at most every 12 months.\[14\]\[46\]\[47\] | 1910.184(d), (e)(3) |
| "Fire watch is 30 minutes" or "NFPA 51B requires 60 minutes, period." | OSHA: at least half an hour. NFPA 51B-2024: 1 hour baseline, PAI may set no less than 30 minutes, plus up to 3 hours of monitoring.\[6\]\[92\] | Secondary sources |
| "If the clinic treated it, it's recordable" or "a doctor's first aid makes it recordable." | It depends on the treatment, not the provider. The first-aid list is closed.\[33\] | 1904.7(b)(5) |
| "Report hospitalizations within 8 hours." | 8 hours is for fatalities. Hospitalization, amputation and loss of an eye are 24 hours.\[35\]\[93\] | 1904.39 |
| "30 psi is the limit at the gun, so 30 psi is fine." | Less than 30 psi, dead-ended, and only with chip guarding and PPE.\[23\]\[94\] | 1910.242(b); secondary on dead-ended pressure |
| "OSHA explicitly bans blowing off clothes in all industries." | The explicit ban is maritime (1917.154). For general industry, OSHA's letter says employers should not allow it.\[24\] | OSHA LOI 1994-01-14 |
| "HazCom deadlines are January and July 2026." | Moved four months: 19 May 2026, 20 November 2026, 19 November 2027, 19 May 2028.\[3\]\[48\] | FR 2026-00653 |
| "Cite NFPA 484/654 for the dust collector." | NFPA 660 (2025) replaced them.\[95\]\[96\] | NFPA 660 page; secondary |
| "Arc flash labels follow NFPA 70E-2024." | 2027 edition current since 6 May 2026.\[74\] | nfpa.org |

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| eCFR, osha.gov regulations, OSHA letters, Federal Register | US government work; generally not subject to copyright (17 U.S.C. 105; the statute was not opened this run) | Yes, exactly | Yes | n/a | "29 CFR §… via ecfr.gov / osha.gov, read <date>" |
| BLS SOII and CFOI tables | US government work (as above) | Yes | Yes | n/a | "U.S. Bureau of Labor Statistics, <table>, <year>" |
| NFPA pages (51B, 660, 70E) | Copyright NFPA | Under 15 words, one quote | Yes | No | "NFPA <number>, <edition>, nfpa.org" |
| Hypertherm manuals | Copyright Hypertherm | Under 15 words, one quote | Yes | No | "Hypertherm, <manual no.>" |
| Secondary trade and compliance sites (tigersafetyrentals, thestandardsnavigator, hazcomfast, zechengineers, thecompliancecenter, usequantum, coreinspection) | Copyright of each publisher; licence not stated | Under 15 words, one quote each | Yes, labelled secondary | No | Site name, URL, date read |
| Vermont DOL annotated Part 1904 PDF | State government; licence not stated | Prefer the federal text | Yes | n/a | "Vermont Dept. of Labor" |

## 9. Not found, contested, not covered

**Page that refused, or quote method.** The eCFR renderer API (ecfr.gov/api/renderer/...) refused automated access with "Site disallows automated access". I wanted the full text of 1910.178 and 1904.39 from it. The eCFR HTML page for 1910.178 opened, but only its header (currency date) came through. Most OSHA quotes above were read from the osha.gov and ecfr.gov pages' own text as returned by the search tool, not from a full fetch. The osha.gov HazCom extension page opened but returned navigation only. A receiving session must re-open each URL and confirm each quote before relying on it.

**Not found:**
- 1910.253 page on osha.gov (secondary quotes only).
- ASME B30.20, B30.9, BTH-1 and ANSI Z49.1 scope pages.
- OSHA's combustible dust NEP directive text (CPL 03-00-008, named but not opened).
- CSB reports on metal dust or fabrication fires.
- NIOSH pages on galvanizing fume, metalworking fluids and isocyanates.
- 1910.332, 1910.399 and 1910.305 text.
- OSHA small business handbook.
- OSHA 2254 training list.
- Whether jib cranes fall under 1910.179.
- OSHA 300 form file versions.
- AI vendor documentation.
- BLS 2023–24 R4/R8 tables (Excel only; the fetch returned the BLS home page).

**Contested:**
- "Moving material hurts more than machines." By source (parts and materials 26% vs machinery 14%, BLS 2018), yes. By event (contact with objects and equipment about 41–49% vs overexertion about 27%, BLS 2018–2020), no.\[42\]\[43\]\[44\]\[45\]
- Fire watch length. OSHA 30 minutes against NFPA 51B's 60-minute baseline, which the PAI may reduce to 30. Both stand; apply the strictest that binds you.\[5\]\[6\]
- Whether a written record of the daily forklift exam is required. A secondary source cites a 2000 OSHA letter saying it is the employer's choice; the letter was not opened.\[65\]

**Not covered:** coatings and galvanizing fume, cutting fluids, urethane and hot melt; small-container labels; extension cords and temporary power text; which written programs beyond HazCom are mandatory at 20–200 employees; studies (none met rule 8 in this run); tool versions and end-of-support dates.

## Sources

1. [OSHA Extends Compliance Dates in Hazard Communication Standard](https://natlawreview.com/article/osha-extends-hazard-communication-standard-compliance-dates)
2. [Federal Register :: Hazard Communication Standard](https://www.federalregister.gov/documents/2026/01/15/2026-00653/hazard-communication-standard)
3. [OSHA Pushes HCS Deadlines Back Four Months](https://www.thecompliancecenter.com/help-center/articles/osha-pushes-hcs-deadlines-back-four-months/)
4. [OSHA Extends Hazard Communication Standard Compliance Dates](https://www.legal500.com/intelligence/united-states/employment-and-hr/osha-extends-hazard-communication-standard-compliance-dates)
5. [Hot Work Permit Requirements: OSHA 1910.252 and NFPA 51B](https://fireandsafetyequipment.com/hot-work-permit-requirements/)
6. [Hot Work Permits: NFPA 51B And OSHA](https://tigersafetyrentals.com/hot-work-permit/)
7. [Hot Work Requirements: OSHA 1910.252 & NFPA 51B (2026)](https://thestandardsnavigator.com/2026/09/29/hot-work-requirements/)
8. [Hot Work Permit Requirements: OSHA, NFPA 51B, Fire Code](https://hotworkpermittemplate.com/hot-work-permit-requirements/)
9. [1910.178 - Powered industrial trucks.](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178)
10. [PIT operator's triennial performance evaluation requires demonstration of both knowledge and skills for safe operation of vehicle.](https://www.osha.gov/laws-regs/standardinterpretations/2005-08-01?seq_no=2)
11. [OSHA Powered Industrial Truck Standard 1910.178: The Three-Year Operator Re-Evaluation and Attachment-Specific Retraining Employers Must Document - Coggno](https://coggno.com/blog/osha-1910-178-operator-reevaluation-attachment-retraining/)
12. [537 Occupational Safety and Health Admin., Labor § 1910.178 Reprints of the](https://www.govinfo.gov/content/pkg/CFR-2009-title29-vol5/pdf/CFR-2009-title29-vol5-sec1910-178.pdf)
13. [Guidance on Safe Sling Use - Alloy Steel Chain Slings](https://www.osha.gov/safe-sling-use/alloy)
14. [1910.184 - Slings.](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.184)
15. [29 CFR 1910.184: OSHA Slings - SafetyIQ](https://www.safetyiq.com/regulations/osha-slings)
16. [ASME B30.9 & OSHA 1910.184 Sling Inspection Requirements](https://www.coreinspection.com/guides/asme-b30-9-sling-inspection-requirements)
17. [1910.184(e) Alloy Steel Chain Slings](https://up.codes/s/alloy-steel-chain-slings)
18. [1910.179 - Overhead and gantry cranes.](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.179)
19. [29 CFR 1910.179: OSHA Overhead and Gantry Cranes - SafetyIQ](https://www.safetyiq.com/regulations/osha-overhead-gantry-cranes)
20. [OSHA Overhead and Gantry Crane Standard 1910.179: Operator, Inspection, and Rigging Training Documentation Requirements for General Industry - Coggno](https://coggno.com/blog/osha-overhead-gantry-crane-1910-179-training/)
21. [Oxygen and Fuel-Gas Cylinder Storage: 20-Foot Separation vs 5-Foot Fire Barrier](https://blog.weldsupportparts.com/2026/10/11/oxygen-fuel-gas-cylinder-storage-separation-fire-barrier/)
22. [29 CFR 1910.253: Oxygen-Fuel Gas Welding](https://hazcomfast.com/osha-standard/1910-253-oxygen-fuel-gas-welding)
23. [1910.242 - Hand and portable powered tools and equipment, general.](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.242)
24. [Using compressed air for cleaning an employee's body and clothing](https://www.osha.gov/laws-regs/standardinterpretations/1994-01-14)
25. [Plasma arc cutting system Service Manual](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104643&format=pdf)
26. [308-cvr](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104432)
27. [What is NFPA 660 Standard for Combustible Dusts and Particulate Solids?](https://www.processingmagazine.com/maintenance-safety/standards-regulations/article/55264719/nfpa-660-what-processors-need-to-know-about-nfpas-new-consolidated-combustible-dust-standard)
28. [What Does The New NFPA 660 Standard Mean for Your Facility?](https://baghouse.com/what-does-the-new-nfpa-660-standard-mean-for-your-facility-interview-with-matt-coughlin/)
29. [When Is OSHA Form 300A Due? The 2027 Deadlines for 2026 Data](https://isienvironmental.com/blog/osha-electronic-recordkeeping-300a-requirements-2026/)
30. [eCFR :: 29 CFR Part 1904 -- Recording and Reporting Occupational Injuries and Illnesses](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904)
31. [eCFR :: Appendix B to Subpart E of Part 1904, Title 29 -- Designated Industries for § 1904.41(a)(2) Annual Electronic Submission of Information From OSHA Form 300 Log of Work-Related Injuries and Illnesses and OSHA Form 301 Injury and Illness Incident Report by Establishments With 100 or More Employees in Designated Industries](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904/subpart-E/appendix-Appendix%20B%20to%20Subpart%20E%20of%20Part%201904)
32. [Provided by Venbrook Insurance Services IMPORTANT DATES](https://brooks-ins.com/media/qmgiqksk/osha-2024.pdf)
33. [1904.7 - General recording criteria.](https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.7)
34. [eCFR :: 29 CFR 1904.39 -- Reporting fatalities, hospitalizations, amputations, and losses of an eye as a result of work-related incidents to OSHA.](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904/subpart-E/section-1904.39)
35. [Report a Fatality or Severe Injury](https://www.osha.gov/report)
36. [1904.39 - Reporting fatalities, hospitalizations, amputations, and losses of an eye as a result of work-related incidents to OSHA.](https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.39)
37. [NFPA 70E Standard Development](https://www.nfpa.org/codes-and-standards/nfpa-70e-standard-development/70e?l=57)
38. [Arc Flash Label Requirements (2027 NFPA 70E)](https://arcflashtraining.org/blog/arc-flash-label-requirements.html)
39. [Arc Flash Label Requirements: What Must Be on the Label](https://www.zechengineers.com/blog/arc-flash-label-requirements/)
40. [On-Site Consultation](https://www.osha.gov/consultation)
41. [State Plans](https://www.osha.gov/stateplans)
42. [TABLE R4. Number of nonfatal occupational injuries and illnesses involving days away from work by industry and selected events or exposures leading to injury or illness, private industry, 2018 : U.S. Bureau of Labor Statistics](https://www.bls.gov/iif/nonfatal-injuries-and-illnesses-tables/soii-case-and-demographic-characteristics-historical-data/2018/case-and-demographic-characteristics-table-r4-2018.htm)
43. [TABLE R4. Number of nonfatal occupational injuries and illnesses involving days away from work by industry and selected events or exposures leading to injury or illness, private industry, 2019 : U.S. Bureau of Labor Statistics](https://www.bls.gov/iif/nonfatal-injuries-and-illnesses-tables/soii-case-and-demographic-characteristics-historical-data/2019/case-and-demographic-characteristics-table-r4-2019.htm)
44. [TABLE R4. Number of nonfatal occupational injuries and illnesses involving days away from work by industry and selected events or exposures leading to injury or illness, private industry, 2020 : U.S. Bureau of Labor Statistics](https://www.bls.gov/iif/nonfatal-injuries-and-illnesses-tables/case-and-demographic-characteristics-table-r4-2020.htm)
45. [TABLE R3. Number of nonfatal occupational injuries and illnesses involving days away from work by industry and selected sources of injury or illness, private industry, 2018](https://www.bls.gov/iif/nonfatal-injuries-and-illnesses-tables/soii-case-and-demographic-characteristics-historical-data/2018/case-and-demographic-characteristics-table-r3-2018.htm)
46. [OSHA 1910.184: Sling Inspection, Removal Criteria & Penalties - FedLaws](https://fedlaws.org/osha-1910-184-sling-inspection-removal-criteria-penalties/)
47. [Chain Sling Inspection Checklist & Removal Criteria](https://slingsunlimited.com/learning-center/chain-sling-inspection-guide/)
48. [OSHA extends four Hazard Communication compliance dates](https://tracker.appliedparticletechnology.com/records/us-osha-hazcom-2026/)
49. [• Part Number: 1904 • Part Number Title: Recording and Repor ng Occupa onal](<https://labor.vermont.gov/sites/labor/files/documents/1904%20Plain%20Text%20(1).pdf>)
50. [1904 Subpart E App B - Appendix B to Subpart E of Part 1904— Designated Industries for § 1904.41(a)(2) Annual Electronic Submission of Information From OSHA Form 300 ...](https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904SubpartEAppB)
51. [NFPA 660 Combustible Dust Rules: What Plants Must Do Now](https://www.cybernetik.com/blog/governmentgrants/nfpa-660-combustible-dust-us/)
52. [Compressed Air Safety Hazards: What Every HSE Pro Must Know](https://www.hseblog.com/compressed-air-safety-hazards/)
53. [Under Pressure: OSHA’s Stance on Compressed Air for Cleaning Purposes](https://ei1.com/under-pressure-oshas-stance-on-compressed-air-for-cleaning-purposes/)
54. [539 Occupational Safety and Health Admin., Labor § 1910.178 Reprints of the](https://www.govinfo.gov/content/pkg/CFR-2010-title29-vol5/pdf/CFR-2010-title29-vol5-sec1910-178.pdf)
55. [585 Occupational Safety and Health Admin., Labor § 1910.184 § 1910.184 Slings.](https://www.govinfo.gov/content/pkg/CFR-2012-title29-vol5/pdf/CFR-2012-title29-vol5-sec1910-184.pdf)
56. [OSHA 1910.184](https://www.midamericarigging.com/inspection-repair-criteria-quick-guides/osha-1910-184/)
57. [HCS 2024 Compliance date extension notice](https://www.osha.gov/hazcom/rulemaking/extension)
58. [NFPA 660 Standard Development and Revision Cycle Page](https://www.nfpa.org/codes-and-standards/nfpa-660-standard-development/660)
59. [TABLE 1. Incidence rates of nonfatal occupational injuries and illnesses by industry and case types, 2024](https://www.bls.gov/web/osh/table-1-industry-rates-national.htm)
60. [TABLE A-1. Fatal occupational injuries by industry and event or exposure, all United States, 2023 : U.S. Bureau of Labor Statistics](https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-table-a-1-2023.htm)
61. [Manufacturing Injury Rates by Industry (2026 Benchmarks)](https://manufacturingleadgeneration.com/manufacturing-injury-rates-by-industry/)
62. [29 CFR 1910.178 -- Powered industrial trucks.](https://ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-N/section-1910.178)
63. [Overhead Crane Inspections Under 29 CFR 1910.179: The Four Records OSHA Actually Asks For](https://isienvironmental.com/blog/osha-overhead-crane-inspection-requirements-1910-179/)
64. [OSHA Crane Inspection Requirements: 1910.179 and 1926 CC](https://www.coreinspection.com/guides/osha-crane-inspection-requirements)
65. [OSHA Pre-Operation Inspections 2026: Forklifts and Cranes](https://www.driveroo.com/osha-pre-operation-inspection-requirements/)
66. [Manufacturing Safety Statistics: Injuries & OSHA (2026)](https://manufacturingleadgeneration.com/manufacturing-safety-statistics/)
67. [TRIR by Industry: 2024 BLS Rates](https://portalbaseai.com/tools/trir-by-industry)
68. [An Oxygen Cylinder Was Stored Beside the Acetylene Rack. OSHA Wants 20 Feet or a Fire Barrier Between Them. - Quantum Compliance](https://www.usequantum.com/an-oxygen-cylinder-was-stored-beside-the-acetylene-rack-osha-wants-20-feet-or-a-fire-barrier-between-them/)
69. [Overhead Crane Inspection Requirements: What OSHA 1910.179 Says](https://vardian.io/blog/overhead-crane-inspection-requirements-osha)
70. [227-1p-(2)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104423)
71. [WARNING!](https://www.weldersupply.com/Content/files/ProductPDFs/Hypertherm/HyperthermSafetyComplianc.pdf)
72. [Powermax45 XP Operator Manual 809240 121 Cut Charts and Marking Charts WARNING](https://stvcnc.com/wp-content/uploads/2021/10/Hypertherm_Marking_Consumables_CutCharts.pdf)
73. [NFPA 660 Explained: One Combustible Dust Standard to Rule Them All - The ACT Group](https://groupact.com/nfpa-660-explained/)
74. [Electrical Safety Standards: NFPA 70E 2027 & OSHA (2026)](https://thestandardsnavigator.com/2026/10/01/electrical-safety-standards-nfpa-70e/)
75. [NFPA 70E Arc Flash Requirements: What the 2027 Edition Requires](https://70ez.com/nfpa-70e-arc-flash-requirements/)
76. [2027 NFPA 70E Glossary of Terms](https://arcflashtraining.org/guide/glossary/)
77. [What Changed in NFPA 70E 2027 — Full Change Analysis](https://missioncriticalsafety.org/nfpa-70e/2027-changes/)
78. [OSHA Form 300: Injury and Illness Recordkeeping Rules](https://firsthr.app/blog/compliance/osha-recordkeeping-forms-300-301)
79. [OSHA 300A Due Dates: Post Feb 1-Apr 30, ITA by March 2](https://sdsentry.0xpi.com/guides/osha-300a-summary.html)
80. [eCFR :: 29 CFR Part 1904 Subpart C -- Recordkeeping Forms and Recording Criteria](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904/subpart-C)
81. [First Aid vs. Medical Treatment (OSHA Recordable)](https://logstead.app/blog/first-aid-vs-medical-treatment-the-line-that-decides-recordability)
82. [www.law.cornell.edu](https://www.law.cornell.edu/cfr/text/29/1904.39)
83. [Reporting two related reportable events.](https://www.osha.gov/laws-regs/standardinterpretations/2021-01-08)
84. [What resources are available to help small businesses and other employers comply with the standards?](https://www.osha.gov/node/999876837)
85. [How much are OSHA fines for a small business?](https://ussafetyacademy.com/small-business/osha-fines-for-small-business/)
86. [OSHA State Plans: All 29 Approved](https://hazcomfast.com/osha-state-plans)
87. [OSHA State Plans: which states have one and what changes](https://www.featherstonesafetyhub.com/guides/osha-state-plans)
88. [Understanding OSHA State Plans for Enhanced Safety Training](https://oshacode.com/osha-state-plans/)
89. [OSHA 1910.179 Overhead Crane Requirements](https://afecrane.com/overhead-lifting-insights/osha-1910-179-overhead-crane-compliance/)
90. [OSHA 1910.178 Powered Industrial Trucks: Forklift Safety Careers](https://ehscareers.com/employer-blog/osha-1910-178-powered-industrial-trucks-forklift-safety-careers/)
91. [1910.178(l)(4)(iii): Forklift Operator](https://blackbeltsafety.com/osha/standard/1910-178/l-4-iii/)
92. [Hot Work Permit Template: Every Field, Fire Watch Rules](https://hotworkpermittemplate.com/)
93. [Revised Interim Enforcement Procedures for Reporting Requirements under 29 C.F.R. 1904.39](https://www.osha.gov/memos/2016-03-04/revised-interim-enforcement-procedures-reporting-requirements-under-29-cfr-190439)
94. [Cleaning with compressed air: Making sense of the OSHA regulation](https://jjkellercompliancenetwork.com/news/cleaning-with-compressed-air-making-sense-of-the-osha-regulation)
95. [NFPA 660 — Combustible Dusts and Particulate Solids](https://ardt.com/codes-and-standards/nfpa-660/)
96. [What Is NFPA 660? Combustible Dust Standard Explained](https://filterful.com/learn/filters/what-is-nfpa-660)
