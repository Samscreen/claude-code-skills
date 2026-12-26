# Verification: R46 buying, accepting and starting a shop machine (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`buying-machines` and `machine-safety`
were checked at their sources the same day, and each has a fact row in its module. Links to copies on document-sharing and reseller sites were removed, and so were the link to, and
the quotes and figure from, a supplier document marked confidential. Nothing else in the report was changed.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| **OSHA's 2004 letter rejected a laser guard on a press brake** | **Wrong.** The words quoted are from a 2003 memo printed under the letter. The letter withdraws that view: a laser guard can be acceptable if it protects workers | OSHA's letter of 2004-02-11, read whole |
| **Plasma cutting measured 108.7 dBA** | **Wrong.** That's in the peak column. The A-weighted averages for cutting are 106.6 dB at 1 m and 98.5 dB at 3 m | Hypertherm's Powermax125 noise sheet |
| Cummins' terms: papers, 30 days, software license, 15 and 7 years, warranty from acceptance, repeat tests | Verified | The terms, revision B |
| 1910.217 leaves out press brakes and hydraulic presses | Verified | 29 CFR 1910.217(a)(5) |
| Employer, not maker, answers; imported or not | Verified | OSHA's letter of 1985-07-01 |
| Lockout: written procedure and its exception, yearly inspection, minor tool changes | Verified | 29 CFR 1910.147 |
| A lockout proposal was planned for November 2026 | Verified, and none was published by 2026-12-26 | OSHA's rulemaking page and the Federal Register |
| B11 editions | Verified on the committee's list. The standards themselves weren't read | b11standards.org |
| Short-circuit rating and NEC 670 | Verified from other sources: the handbook cited refuses to load | Eaton's 2020 code summary; UL Solutions |
| Haas floors, 380 V, tipping; Cincinnati and Piranha site needs | Verified. "208-240 VAC ±10%" wasn't seen, and isn't used | The makers' pages |
| ASME B5.54 leaves limits to the contract | Verified | ASME's page |
| Aluminum over water; aluminum-lithium | Verified | Hypertherm's manuals |
| NFPA 660's date; NFPA 79's 2027 edition | Not used: secondary pages, and NFPA's own shows 2024 as current | NFPA's page |
| A final payment of 10% | Not used: from a document marked confidential | None |

No acceptance standard for a press brake or a plasma table was found, nor a standard number of test parts, and the modules
say so.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R46 · FORM: research-result v1
Save as: R46-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R46: Buying, accepting and safely starting a shop machine (US metal fabrication, 20–200 people)

Bottom line: write the documentation, software-licence, spare-parts, two-stage acceptance and holdback terms into the purchase order before signing, because published buyer terms show these are negotiated contract terms, not things the seller owes you by default. And once the machine is on your floor, OSHA holds you, the employer, responsible for its guarding and lockout, whatever its age, origin or marking.

Verification marks: **[opened]** means the quote was copied from the page itself during this run. **[snippet]** means the page could not be opened (bot-blocked, budget exhausted, or returned by the subagent from search text). Rule 8 requires the receiving session to open every [snippet] source and re-copy the quote before merging it.

## 1. Summary

**TL;DR**
- Get the purchase order right first. Published capital-equipment terms from Cummins require, at no extra cost, a recommended spare-parts list, manuals, drawings and software, a perpetual software licence, parts support for 15 years, a pre-acceptance test at the seller's plant and a final acceptance test at the buyer's plant.\[1\] Use them as the model, and add a payment holdback tied to final acceptance.
- OSHA has no machine-specific rule for press brakes or hydraulic presses (1910.217(a)(5) excludes them), so it cites 1910.212 and treats ANSI B11.3 as the consensus standard.\[2\]\[3\] The current editions are B11.3-2022, B11.2-2013 (R2020), B11.19-2019 and B11.0-2023.\[4\]
- On lockout, OSHA's 1989 standard still governs. A "Lock-Out/Tag-Out Update" (RIN 1218-AD00) sits at the proposed-rule stage, labelled deregulatory, and would allow computer-based controls. Trade press reported a November 2026 target, but this run found no proposed rule actually published. Keep complying with the current text.\[5\]\[6\]\[7\]

**Further points**
- OSHA does not test, approve or certify machines, guards or risk-assessment methods. Electrical parts must be "approved", which in practice means listed by an NRTL.\[8\]\[9\] A CE mark is not that.
- The employer, not the maker or the seller, answers to OSHA for guarding. OSHA says a machine's foreign or domestic origin "would have no impact on the guarding requirements". This run found no age-based exemption for guarding.\[10\]\[11\]
- The NEC (670.3(A)) and NFPA 79 (16.4) require an industrial machine's nameplate to show its short-circuit current rating (SCCR). The available fault current at the machine must not exceed it.\[12\]\[13\]\[14\] Check this on the quote, not on the floor.
- Pre-installation needs differ by machine type. A mill is mainly about power and air. A press brake is mainly about foundation, anchoring, tipping and oil. A cutting table is mainly about air or gas quality, fume extraction, fire and water-table hydrogen.
- ASME B5.54 (2005, reaffirmed 2020) says CNC machining-centre acceptance tests and limits "shall be the subject of contractual agreement".\[15\]\[16\] Write them into the PO.
- Lockout: the yearly requirement is a certified periodic inspection by a different authorized employee, not just a "review". The minor-servicing exception needs all of: routine, repetitive, integral to production, during normal production, and alternative measures giving effective protection.\[17\]
- Plasma noise: Hypertherm measured up to 108.7 dBA at 1 m (Powermax125, one minute, worst case) but says real-use values "may be much lower".\[18\]\[19\] Measure at your site before deciding on hearing conservation.
- Stainless fume: OSHA's Cr(VI) rule (1910.1026) allows historical or objective data in place of air sampling for the initial exposure determination.\[20\]\[21\] An air sample is the usual route but not the only lawful one.
- Aluminium on a water table: Hypertherm warns of hydrogen detonation and says most alloys can be cut with proper mitigation, but aluminium-lithium never in the presence of water.\[22\]\[23\]\[24\]\[25\]
- Dust collectors: NFPA 660 (2025) replaced NFPA 652, 654 and 484 on 6 December 2024.\[26\]\[27\] Update any module that cites the old numbers.
- OSHA's On-Site Consultation is free, confidential and separate from enforcement.\[28\]\[29\] It is the right first call for a shop with no safety engineer.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | "OSHA has no rule of its own for press brakes or hydraulic presses. 1910.217 covers mechanical power presses only, so press brakes fall under 1910.212." | Confirmed, with additions | 1910.217(a)(5) excludes "Press brakes, hydraulic and pneumatic power presses…". OSHA applies 1910.212 and has called ANSI B11.3 "the national consensus standard covering power press brakes guarding".\[2\]\[3\] Current editions: B11.3-**2022** (not 2012) and B11.2-2013 (R2020).\[4\] | osha.gov 1910.217 [snippet]; OSHA LOI 2004-02-11 [opened/snippet]; b11standards.org [opened] |
| C2 | "Lockout needs a written procedure for each machine, a review at least once a year, and training." | Partly wrong | (a) A documented procedure is required unless the narrow 1910.147(c)(4)(i) exception applies, in which case none is needed. (b) The yearly item is a **periodic inspection** by "an authorized employee other than the ones(s) utilizing the energy control procedure", and it must be **certified** with the machine, date, employees and inspector.\[30\]\[31\] "Review" understates it. | govinfo CFR 1910.147 [snippet]; OSHA standard text via MIOSHA/jacman [snippet] |
| C3 | "Minor tool changes are exempt only when another measure protects the person." | Incomplete | All conditions apply: minor tool changes, adjustments or minor servicing that "take place during normal production operations", are "routine, repetitive, and integral to the use of the equipment for production", and use "alternative measures which provide effective protection (See subpart O)".\[17\] | 1910.147(a)(2)(ii) Note [snippet] |
| C4 | "OSHA doesn't approve or certify machines or guards, and a CE mark means nothing to OSHA." | First half confirmed. Second half not found as stated. | OSHA "does not formally test, evaluate, certify, or approve products". This run found no OSHA statement about CE marking. What OSHA does say: electrical parts must be "approved", meaning NRTL-certified (1910.303(a)), and a machine's foreign origin has no effect on guarding duties.\[2\]\[9\] Write: "a CE mark is not OSHA or NRTL approval", not "means nothing". | OSHA LOI 2004-02-11 [opened]; LOI 1994-08-11 [snippet]; LOI 1985-07-01 [snippet] |
| C5 | "The buyer, not the seller, answers to OSHA for guarding on a used machine, whatever its age." | Confirmed, with a refinement | OSHA "regulates the employer at a workplace, rather than the manufacturer". This run found no age-based exemption in Subpart O guarding (secondary).\[10\]\[11\] Refinement: under 1910.217(a)(4), anyone who reconstructs or modifies a mechanical power press must do so in line with 1910.217(b). | LOI 1985-07-01, 1982-03-18 [snippet]; J.J. Keller (secondary) [snippet] |
| C6 | "An industrial machine's electrical panel must be marked with its SCCR, and available fault current must not exceed it." | Confirmed, with additions | The marking is on the machine **nameplate** (NEC 670.3(A)(4); NFPA 79 16.4). NEC 670.5 (since 2017) also requires the available fault current to be field-marked with the date of calculation.\[12\]\[13\] NFPA 79's current edition is 2024, with a 2027 edition in the Fall 2026 cycle.\[32\] OSHA does not enforce the NEC or NFPA 79 directly. The local electrical inspector (AHJ) does. | Eaton/NEMA (secondary) [snippet]; nfpa.org [snippet] |
| C7 | "A new machine should pass one acceptance test at the maker's plant and another after installation, with the last payment held until the second passes." | Confirmed as published buyer practice, not a rule | Cummins terms: "Pre-acceptance" at seller's facility plus "Final Acceptance" testing at buyer's facility. [sentence from a document marked confidential removed]\[1\]\[33\] ASME B5.54 says test sets and limits are contractual.\[16\] Neither a law nor a standard requires it. | Cummins terms [opened]; AAM [snippet]; ASME [snippet] |
| C8 | "The cheapest time to get manuals, prints, backups, passwords, spares lists and software keys is before the order is signed." | Not found as a sourced fact | The run found buyer terms that demand these items "at no additional cost" (Cummins), which supports the logic.\[1\] It found no study or primary source measuring the cost difference. Keep it as practitioner advice, labelled as such. | Cummins terms [opened] |
| C9 | "Plasma cutting regularly goes over OSHA's noise limit, and cutting stainless or painted plate needs an air sample before anyone says the fume is safe." | Overstated | Noise: makers' worst-case readings exceed 90 dBA (108.7 dBA at 1 m), but Hypertherm says longer real-use values "may be much lower".\[18\]\[19\] "Regularly over the limit" is not established; measure. Fume: 1910.1026 allows the 8-hour TWA to be set from air monitoring **or** historical or objective data.\[20\] A sample is the safe default but not the only lawful route. Painted plate: depends on the coating; not covered. | Hypertherm HPR260/Powermax125 noise sheets [snippet]; isienvironmental (secondary) and OSHA LOI 2006-11-14 index [snippet] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | 1910.217 excludes press brakes and hydraulic presses [snippet] | (a)(5) exclusion | https://www.osha.gov/pls/oshaweb/owadisp.show_document?p_id=9841&p_table=STANDARDS&p_text_version=FALSE | "Press brakes, hydraulic and pneumatic power presses, bulldozers, hot bending and hot metal presses, forging presses and hammers, riveting machines and similar types of fastener applicators are excluded from the requirements of this section."\[3\] | eCFR title 29 current to 12/22/2026; 1910.217 unchanged since 1/03/2017 (eCFR timeline [opened]) |
| F2 | OSHA does not approve products [opened] | No approvals | https://www.osha.gov/laws-regs/standardinterpretations/2004-02-11 | "However, OSHA does not formally test, evaluate, certify, or approve products. Likewise, we are prohibited from endorsing private sector products, services, consultants, studies, or test results." | 11 Feb 2004\[2\] |
| F3 | OSHA treats ANSI B11.3 as the consensus standard for press brakes [snippet] | Recognized hazard evidence | https://www.osha.gov/laws-regs/standardinterpretations/2004-02-11 | "OSHA recognizes this ANSI standard as the national consensus standard covering power press brakes guarding." | 11 Feb 2004\[2\] |
| F4 | OSHA does not approve risk-assessment techniques [snippet] | Title of LOI | https://www.osha.gov/laws-regs/standardinterpretations/archive/standardnumber/1910/1910.147%20-%20Index/result | "OSHA does not test, approve, certify, or endorse any equipment, product, or procedure, including machine design and risk assessment techniques." | 10 Feb 2005 (archived)\[8\] |
| F5 | Employer, not maker, is regulated [snippet] | Employer duty | https://www.osha.gov/laws-regs/standardinterpretations/1985-07-01 | "It should be noted that OSHA regulates the employer at a workplace, rather than the manufacturer of the machinery and equipment used at the workplace."\[11\] | 1 Jul 1985 |
| F6 | Foreign origin irrelevant to guarding [snippet] | No effect | https://www.osha.gov/laws-regs/standardinterpretations/1985-07-01 | "Whether a machine is of domestic or foreign manufacture would have no impact on the guarding requirements for the machine"\[11\] | 1 Jul 1985 |
| F7 | Electrical parts must be approved (NRTL) [snippet] | 1910.303(a) | https://www.osha.gov/laws-regs/standardinterpretations/1994-08-11-2 | "The OSHA electrical standard (copy enclosed) 29 CFR 1910.303(a) requires electrical parts to be acceptable only if approved." | 11 Aug 1994\[9\] |
| F8 | LOTO periodic inspection [snippet] | At least annually, by another authorized employee, certified | https://www.govinfo.gov/content/pkg/CFR-2018-title29-vol5/pdf/CFR-2018-title29-vol5-sec1910-147.pdf | "The employer shall conduct a periodic inspection of the energy control procedure at least annually to ensure that the procedure and the requirements of this standard are being followed."\[17\] | CFR 7-1-18 edition (text unchanged in 2025 CFR per govinfo listing) |
| F9 | LOTO minor servicing exception [snippet] | Note to (a)(2)(ii) | https://www.govinfo.gov/content/pkg/CFR-2018-title29-vol5/pdf/CFR-2018-title29-vol5-sec1910-147.pdf | "Minor tool changes and adjustments, and other minor servicing activities, which take place during normal production operations, are not covered by this standard if they are routine, repetitive, and integral to the use of the equipment for production, provided that the work is performed using alternative measures which provide effective protection (See subpart 0 of this part)."\[17\] | CFR 7-1-18 edition |
| F10 | LOTO update rulemaking status [opened] | Proposed Rule Stage; EO 14192 "Deregulatory" | https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202510&amp=&RIN=1218-AD00 | "OSHA's definition of "energy isolating device" expressedly excludes push buttons, selector switches, and other control-circuit-type devices."\[7\] | Unified Agenda entry, Publication ID "2026" (pubId 202510); read 26 Dec 2026 |
| F11 | LOTO NPRM target date (secondary) [snippet] | November 2026 | https://www.safetyandhealthmagazine.com/trump-administration-issues-latest-regulatory-agenda/ | "OSHA plans to publish by November a proposed rule intended to modernize its standard on lockout/tagout (1910.147), according to the federal government's most recent regulatory agenda." | 2026 (agenda report)\[5\] |
| F12 | LOTO RFI [snippet] | 84 FR 22756 | https://www.osha.gov/laws-regs/federalregister/2019-05-20 | "This RFI seeks information regarding two areas where modernizing the Lockout/Tagout standard might better promote worker safety without additional burdens to employers: control circuit type devices and robotics." | 20 May 2019\[34\] |
| F13 | B11.3 current edition [opened] | 2022 | https://www.b11standards.org/current-standards | "B11.3 - POWER PRESS BRAKES (Type-C) 2022"\[4\] | read 26 Dec 2026 |
| F14 | B11.2 current edition [opened] | 2013 (R2020) | https://www.b11standards.org/current-standards | "B11.2 - HYDRAULIC and pneumatic POWER PRESSES (Type-C) 2013 (2020)"\[4\] | read 26 Dec 2026 |
| F15 | B11.0, B11.19, B11.8, B11.23 editions [opened] | 2023; 2019; 2021; 2002 (R2020) | https://www.b11standards.org/current-standards | "B11.0 - Safety of machinery (type-A) 2023" … "B11.19 - PERFORMANCE requirements for risk reduction measures (safeguarding) (Type-B) 2019" … "B11.8 - MANUAL MILLING, DRILLING, AND BORING MACHINES (Type-C) 2021" … "B11.23 - MACHINING CENTERS and NC milling, drilling, boring machines (Type-C) 2002 (R2020)"\[4\] | read 26 Dec 2026 |
| F17 | NFPA 79 editions [snippet] | Current 2024; next 2027 (Fall 2026 cycle) | https://www.nfpa.org/79next | "Current Edition: 2024 … Next Edition: 2027 Revision Cycle: Fall 2026"\[32\] | read 26 Dec 2026 |
| F18 | SCCR on machine nameplate (secondary) [snippet] | NEC 670.3(A)(4) | https://www.eaton.com/content/dam/eaton/support/austria/downloads/Handbuch_Short_Circuit.pdf | "The existing 670.3(A)(4) requires the industrial machinery nameplate to be marked with the equipment short-circuit current rating" | 2017 NEC changes deck\[12\] |
| F19 | Field marking of available fault current (secondary) [snippet] | NEC 670.5 | same as F18 | "An industrial machine is field marked with the available short-circuit current and date of the calculation." | 2017 NEC changes deck\[12\] |
| F20 | Haas mill power [snippet] | 208–240 VAC ±10% | https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/minimill-install-guide.html | "The supplied power must be 208-240 VAC, and stay constant within ±10%." | read 26 Dec 2026\[35\] |
| F21 | Haas mill air [snippet] | 4 scfm @ 100 psi; min 80 psi; 2 hp / 20 gal compressor | same as F20 | "Supply compressed air with a minimum 2 hp (1.5 kW) compressor with a minimum of 20-gallon (75 L) tank, made for continuous duty." | read 26 Dec 2026\[35\] |
| F22 | Haas high-voltage option [snippet] | 380–480 VAC internal transformer | https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/EC-1600.html | "Haas machines are designed to operate on 220 VAC power. An optional internal high-voltage transformer (380 - 480 VAC) is available for all models, except the Desktop machines, CL-1, and CM-1." | read 26 Dec 2026\[36\] |
| F23 | Haas press brake foundation [snippet] | ≥8 in slab; ±0.2 in over 10 ft; no joints; anchored | https://haascnc.com/pre-install-guide/hpb-170-10-ce | "Continuous slab – DO NOT place machines across expansion joints or cracks." … "Press brakes have a high center of gravity and can become front heavy, depending on the type of tooling used, and the material being bent." | read 26 Dec 2026\[37\] |
| F24 | Haas press brake power and oil (CE model) [snippet] | 3-ph 380 V ±5%; ground ≤4 Ω; ISO VG 46, 120 L | https://haascnc.com/service/online-manuals/haas-press-brake---operator-s--service-manual/4---hpb---installation.html | "Required (Not Included): ISO VG 46 hydraulic oil" | Revision D, 10/2026\[38\] |
| F25 | Cincinnati press brake tipping [snippet] | Guard against tipping until anchored | https://wwwassets.e-ci.com/PDF/Manuals/EM-471.pdf | "This sign cautions that the machine should be guarded against tipping when moving or installing until it is anchored to the floor." | undated manual\[39\] |
| F27 | Piranha plasma table floor [snippet; page opened but text truncated before p.33] | Level within ±0.500 in | https://piranhafab.com/pdf/manual/b-c-series-plasma-table-manual.pdf | "Piranha requires a concrete floor, in good condition, level to within +/- 0.500" (12.7mm)."\[40\] | Manual v2.7.1, revised 11/9/2020 [opened] |
| F28 | Water table and aluminium [snippet] | Hydrogen detonation risk | https://www.hypertherm.com/Download?fileId=HYP104686&zip=False | "Do not cut aluminum alloys underwater or on a water table unless you can prevent the accumulation of hydrogen gas."\[24\] | undated safety manual\[22\] |
| F29 | Al-Li never with water [snippet] | Prohibited | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP254749 | "Never cut aluminum-lithium alloys in the presence of water."\[25\] | undated\[23\] |
| F30 | Plasma noise worst case [snippet] | 108.7 dBA (125 A, wet, 1-1/4 in mild steel) | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP118237 | "Cutting with a plasma arc can exceed acceptable noise levels as defined by local codes in many applications."\[18\] | 28 Aug 2013 measurement |
| F31 | Noise readings are worst-case [snippet] | 1 m, 1 min | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP310191 | "Actual values measured in typical cutting applications for longer durations may be much lower."\[19\] | undated |
| F32 | NFPA 660 replaced older dust standards (secondary) [snippet] | 6 Dec 2024 | https://www.processingmagazine.com/maintenance-safety/standards-regulations/article/55264719/nfpa-660-what-processors-need-to-know-about-nfpas-new-consolidated-combustible-dust-standard | "On December 6, 2024, NFPA 660 Standard for Combustible Dusts and Particulate Solids (2025) replaced the previously effective NFPA combustible dust standards 61 … 484 (Metals), 652 (Fundamentals), 654 …"\[26\] | 2025 |
| F33 | Cummins buyer terms: documentation [opened] | Free spares list, manuals, drawings, software | https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf | "Seller will provide Buyer at no additional cost to Buyer, with (i) a complete listing of recommended spare parts for the Equipment, (ii) operation, maintenance, and training manuals, and (iii) copies of the technical and mechanical specifications relating to the Equipment, including layouts, drawings, diagrams, software and models of the Equipment"\[1\] | rev B, undated; read 26 Dec 2026 |
| F34 | Cummins: site specs within 30 days [opened] | 30 days after PO | same as F33 | "no more than thirty (30) days after receipt of Buyer's purchase order, Seller will provide Buyer with any site/facility specifications relating to the requirements necessary for the proper set-up of the Equipment, including necessary floor loads"\[1\] | rev B |
| F35 | Cummins: spare parts horizon [opened] | 15 yr unique parts; 7 yr bought-out parts | same as F33 | "Seller agrees for a period of fifteen (15) years after the delivery of the Equipment, to maintain an adequate inventory of all unique or specially manufactured parts"\[1\] | rev B |
| F36 | Cummins: software licence [opened] | Perpetual, irrevocable | same as F33 | "Seller hereby grants to Buyer an irrevocable, perpetual, paid-up, worldwide, nonexclusive license to use the Software for such purposes."\[1\] | rev B |
| F37 | Cummins: warranty start and response [opened] | 12 months from Final Acceptance; ≤24 h response | same as F33 | "For a period of twelve (12) months after the date of Final Acceptance of the Equipment, Seller agrees to promptly (not more than 24 hours from the date of Buyer's notice to Seller) perform any corrective work"\[1\] | rev B |
| F38 | Cummins: who pays for re-tests [opened] | Seller after first test | same as F33 | "For all pre-acceptance and final acceptance tests performed after the first one, Seller shall be responsible, at its sole costs and expense, for any materials or supplies"\[1\] | rev B |
| F39 | Cummins: accepting a non-conforming machine [opened] | Price reduction | same as F33 | "If Buyer prefers to accept the defective or non-conforming Equipment instead of requiring correction or replacement, the Agreement will be adjusted to reflect a reduction in the total Price as appropriate and equitable."\[1\] | rev B |
| F40 | Cummins: 30-day acceptance deadline [opened] | Material breach | same as F33 | "In the event Final Acceptance by Buyer is not achieved within thirty (30) days of the date Buyer first began final acceptance testing, Seller shall be deemed in material breach of this Agreement"\[1\] | rev B |
| F41 | AAM/Metaldyne final payment tied to runoff [snippet] | [removed] | [link to a document marked confidential removed] | [quote from a document marked confidential removed]\[33\] | undated |
| F42 | ASME B5.54 acceptance tests are contractual [snippet, subagent] | B5.54-2005 (R2020) | https://www.asme.org/codes-standards/find-codes-standards/b5-54-methods-performance-evaluation-computer-numerically-controlled-machining-centers | "The set of acceptance tests and the specification limits for machine conformance shall be the subject of contractual agreement between the Supplier and the User." | ASME page undated; edition reaffirmed 2020 (reseller listing)\[15\]\[16\] |
| F43 | OSHA consultation [snippet, subagent] | Free, confidential | https://www.osha.gov/consultation | "Confidential - separate from OSHA or State Plan enforcement activities." | 2025 banner\[29\] |
| F44 | 1910.217 safety distance (mechanical presses only) [snippet, subagent] | Ds = 63 in/s × Ts | https://www.osha.gov/etools/machine-guarding/presses/safety-distance | "Ds = 63 inches/second x Ts" | current\[41\] |
| F46 | Cr(VI) objective data (secondary) [snippet] | 1910.1026(d)(3) | https://isienvironmental.com/blog/stainless-steel-welding-fume-hexavalent-chromium-monitoring/ | "1910.1026(d)(3) permits the 8-hour TWA to be determined from any combination of air monitoring data, historical monitoring data, or objective data sufficient to accurately characterize exposure."\[20\] | verified by author 2026-10-13 |

## 4. Findings

### 4.1 The purchase order (Priority)

**What the evidence says.** Large buyers publish capital-equipment terms that put on paper the things a small shop usually forgets to ask for. The Cummins "Standard Terms and Conditions for Purchase of Capital Equipment" (rev B) is the most complete one this run opened. Clause by clause, mapped to the brief:

| Need | Cummins clause (paraphrase unless quoted) | What a 20–200 person shop should write instead |
|---|---|---|
| Manuals, electrical and hydraulic prints | §9: spare-parts list, O&M and training manuals, and "layouts, drawings, diagrams, software and models" at no extra cost, in English, updated to match the machine "as of the date of Final Acceptance"\[1\] | Name each item: electrical schematics, hydraulic and pneumatic circuit diagrams, PLC/ladder printout, safety-circuit diagram with component part numbers, foundation drawing. Require them as-built, in PDF and paper. |
| Site specs | §9: site and facility specs within 30 days of PO, including floor loads, electrical, power and water\[1\] | Add: SCCR, full-load amps, required disconnect, air flow, pressure and quality, gas specs, network ports, crane and door dimensions. |
| Controller and parameter backups; passwords | Not explicit in Cummins (it covers "software") | Your own words: "At Final Acceptance the Seller delivers a complete backup of the CNC, PLC, drive and safety-controller parameters and programs, the tools and cables to restore them, and all passwords and access levels needed for maintenance, with the restore procedure tested once in the Buyer's presence." |
| Software licences and keys | §15: "irrevocable, perpetual, paid-up, worldwide, nonexclusive license"; custom software delivered with source code\[1\] | Add: licence transferable with the machine on resale; no time-bombed or subscription-only features needed to run it; hardware dongles and keys listed by serial number. |
| Spare parts | §14: 15 years for unique parts; for commercial parts, maker, part number and price, and 7 years' stock\[1\] | Ask for a priced critical-spares list with lead times before signing, and the right to buy commercial parts elsewhere. Henniges terms show the five-year variant: parts available "for a period of five years after delivery" [snippet].\[42\] |
| Training | §1: Seller responsible for "testing and training procedures related to the operation and maintenance"\[1\] | Specify hours, number of people, maintenance (not just operator) content, and on-site vs remote. |
| Service response time | §6.2: corrective work "not more than 24 hours" from notice during warranty\[1\] | Small shops buy from distributors. Ask for response time in writing (phone, remote, on-site) and the nearest technician's location. |
| Remote access | Not covered in Cummins | Your own words: remote access only on request, buyer-controlled switch or VPN, logged, and with the right to disable it without voiding the warranty. (B11.TR9-2019 covers IT security for machines. Not read; paywalled.) |
| Warranty start | §6.2: 12 months from Final Acceptance\[1\] | Start warranty at Final Acceptance, not shipment or invoice. |
| Who pays when it fails the test | §5.5: buyer pays its own costs for the first test of each kind; seller pays materials and the buyer's travel for every re-test. §5.3: 30 days to pass or the seller is in material breach.\[1\] | Adopt as is. Add a payment holdback released on Final Acceptance.\[33\] |
| Accepting a flawed machine | §5.4: buyer may accept non-conforming equipment with "a reduction in the total Price as appropriate and equitable"\[1\] | Never accept without a written punch list, a price adjustment or holdback, and a date. |

**Licence note.** The Cummins and AAM terms are copyrighted commercial documents with no stated licence. Quote them briefly with attribution (fair use: ask counsel) and paraphrase them; do not reproduce clauses wholesale in the repository. The clause text above marked "your own words" is original and can go under Apache-2.0.

**Ask a professional.** A business attorney should review the UCC battle-of-the-forms issue: whose terms govern when seller and buyer both send standard terms. That question is outside this run's scope.

### 4.2 Before it arrives (Priority)

| Item | CNC mill (Haas) | Press brake (Haas HPB, Cincinnati) | Plasma table (Piranha, Hypertherm) |
|---|---|---|---|
| Voltage and phase | 208–240 VAC ±10%; 3-phase on most; optional internal 380–480 VAC transformer (F20, F22). EC-1600: 70 A at 220 V, 35 A at 440 V [snippet]\[35\]\[36\] | CE model HPB 50-5: 3-phase 380 V, ≤±5%, ground ≤4 Ω; "grounding wire and no neutral" (F24).\[37\]\[38\] US-voltage specs: not found. | Separate supplies for CNC control and plasma power supply; earth ground; installation "must be inspected by a qualified electrician" (Piranha manual contents [opened] and snippet)\[40\] |
| Fault current and disconnect | Check nameplate SCCR ≥ available fault current (NEC 670.3(A)(4), 670.5); not stated in Haas guide snippets | Same | Same; the plasma power supply has its own nameplate |
| Compressed air | Mini Mill 4 scfm @ 100 psi, min 80 psi; regulator if >120 psi; 2 hp / 20 gal continuous-duty compressor (F21)\[35\] | Not a primary requirement in the sources read | "clean, dry, oil free air"; air dryer or three-stage filter options (Piranha 4.4) [snippet]\[40\] |
| Gases | — | — | Plasma/shield gas per torch system; Hypertherm warns argon-hydrogen and methane "present an explosion hazard" [snippet]\[22\]\[43\] |
| Floor and anchoring | Level slab per Haas foundation section (detail not read) | ≥8 in (200 mm) slab, flatness ±0.2 in over 10 ft, no expansion joints, anchored; front-heavy and can tip (F23, F25); larger machines use a Foundation Plan drawing with bed pit and anchor studs (Cincinnati)\[37\]\[39\]\[44\] | Concrete "level to within +/- 0.500"" (F27)\[40\] |
| Fluids | Coolant (not read) | ISO VG 46 hydraulic oil, 120 L on HPB 50-5; Cincinnati: change oil after one year of service (EM-471); petroleum fluid "is flammable" (EM-472) [snippet]\[38\]\[39\]\[45\] | Water table fill, if used |
| Crane and door | GM-2 "is not suitable for overhead lifting… must be lifted by forklift" [snippet]\[46\] | Tipping risk until anchored | Crane lift "(Recommended)" or forklift (Piranha 4.8 [opened TOC])\[40\] |
| Extraction | Mist collector: not covered | — | Exhaust fan or water table "Fumes & Smoke Extraction Plan" (Piranha 4.5 [opened TOC]);\[40\] collector fire and combustible dust under NFPA 660 |
| Network | Not covered by sources read | Not covered | Not covered |

**How they differ.** A mill is a utilities job: electrician and compressor. A press brake is a civil job: slab, anchors, sometimes a pit, plus hydraulic oil, and a rigging plan for a front-heavy machine. A cutting table is an air-quality and fire job: dry air or gas, fume extraction and a collector, plus water-table chemistry. Order long-lead work by that type.

**Lead times.** Not found in any primary source this run, whether for utility transformer upgrades, concrete, collectors or the machines themselves. Get written lead times from the electrician, utility, concrete contractor and collector vendor at quote stage.

### 4.3 Acceptance tests (Priority)

- **CNC mill.** ASME B5.54-2005 (reaffirmed 2020) "provides a series of tests that should be used to perform acceptance testing (runoff) of new and reconditioned machines" and allows "a recommended subset of tests" for smaller machines.\[16\] NIST describes B5.54 and ISO 230-2 (2014) as the public methods for positioning accuracy and repeatability.\[47\] Renishaw notes the ballbar test is in ISO 230-4 and B5.54, and recommends B5.54 Appendix A3's "minimum test set" [snippets via subagent].\[48\] ISO 10791 (machining-centre test conditions) is named only; this run does not summarize ISO text. **At the maker's plant:** laser-interferometer positioning per axis, ballbar circularity, spindle run-out and warm-up, tool-changer cycle, and a test part such as circle-diamond-square. **On your floor, after levelling:** repeat the ballbar and the test part, run your own representative part, and test the restore of the parameter backup.
- **Press brake.** No US or ISO acceptance standard for press brakes was found. The only published procedures came from Chinese builders' blogs (ADH, Raymax, MecaCNC) and should be labelled secondary. They check ram-to-bed parallelism at left, centre and right; Y-axis repeatability over 5–10 cycles; backgauge X/R positioning with a gauge block; and a full-length test bend covering at least 80% of length to check crowning.\[49\]\[50\] ADH's figure of about 0.02 mm/m parallelism is described by its own author as "not a universal acceptance limit".\[49\] Chinese GB/T 33644-2017 and the withdrawn German DIN 55189-2 exist.\[51\]\[52\] **Safety checks belong in acceptance too:** measure stopping performance and safety distance for the light curtain or laser device, and test the two-hand and foot controls and the mode selection, under B11.3-2022 (paywalled; not quoted).
- **Cutting table.** Makers cite ISO 8206 / DIN EN 28206 for machine acceptance (Messer, Koike) and ISO 9013 for cut quality.\[53\]\[54\] Hypertherm describes ISO 9013 angularity "ranges from 1 (the least deviation) to 5 (the most deviation)".\[55\] ESAB data sheets state positioning accuracy and repeatability over a defined area ("Accuracy is measured over a 60" x 60" area") [snippets].\[56\] No maker's step-by-step plasma-table acceptance procedure was found.
- **How many parts.** No standard number found. Raymax asks buyers to request "Repeatability test records for 5–10 consecutive sample parts" (secondary).\[57\] Recommendation: write the count, material, thickness and drawing into the PO. A defensible small-shop choice is 5 parts at the maker's plant and 5 more on your floor, measured by your own inspector against tolerances agreed in writing beforehand.
- **Agreeing pass/fail beforehand.** B5.54 makes it contractual.\[16\] Cummins lets the buyer design the final test "to evaluate whether the Equipment is in compliance with all applicable specifications", gives 10 days' notice, and sets a 30-day pass window.\[1\]
- **Why buyers accept a flawed machine.** No study found. The contract levers that prevent it are a holdback, re-test costs on the seller, a price-reduction clause, and warranty starting at final acceptance (Cummins §§5.3–5.5, 6.2).\[1\] Without them, the buyer's only leverage after shipment is the unpaid balance.

### 4.4 Safety before the first production part (Priority)

**Standards and status**

| Standard | Edition (current) | Revision due ≤12 months | OSHA status |
|---|---|---|---|
| 29 CFR 1910.212 general guarding | eCFR current | None found | Enforced |
| 29 CFR 1910.217 mechanical power presses | Unchanged since 1/03/2017 | "Mechanical Power Presses Update", RIN 1218-AC98: RFI at 86 FR 40651 (28 Jul 2021), comments closed 26 Oct 2021, and the Fall 2021 Unified Agenda listed "Analyze Comments 03/00/2022" (reginfo.gov [snippet]). Its abstract says "The current OSHA standard on mechanical power presses does not address the use of hydraulic or pneumatic power presses." Status after 2021 not checked. | Enforced (mechanical presses only) |
| ANSI B11.3 press brakes | 2022 | Not found | Cited as evidence (OSHA LOI 2004)\[2\] |
| ANSI B11.2 hydraulic and pneumatic presses | 2013 (R2020) | Not found | Evidence of recognized hazard (general practice; no LOI read) |
| ANSI B11.8 manual mills; B11.23 machining centres | 2021; 2002 (R2020) | Not found | Evidence |
| ANSI B11.19 safeguarding | 2019 (reaffirmed 16 Dec 2024 per reseller preview [snippet])\[58\] | Not found | Evidence |
| ANSI B11.0 risk assessment | 2023 | Not found | Evidence |
| B11 standard for plasma or oxyfuel tables | None found (B11.21 is lasers only)\[4\] | — | — |

**By machine.**
- *Press brake:* 1910.212 plus B11.3-2022. In 2004 OSHA rejected one specific laser device: "this laser guard system would not comply with OSHA's machine guarding standards and ANSI's standards, nor would it be considered as a primary or secondary protective guard system" [snippet].\[2\] That letter is about one 2003 product, not about laser-based devices in general (see Common mistakes).
- *Hydraulic or leaf-type press:* 1910.212 plus B11.2. 1910.217's formula Ds = 63 in/s × Ts is legally binding only for mechanical power presses.\[3\]\[59\] For other machines use the B11.19 method; it is paywalled and not quoted here.
- *Mill:* enclosure doors with interlocks, and chip and coolant guarding under B11.23 / B11.8.
- *Cutting table:* motion hazards of the gantry, arc rays, fume, fire, and the water-table hydrogen hazard (F28, F29).

**Risk assessment and sign-off.** OSHA does not approve risk-assessment techniques (F4).\[8\] No OSHA rule naming who may sign a risk assessment was found ("not found"). B11.0-2023 is the consensus method (paywalled). **Call a safety professional or OSHA Consultation when:** the machine is used or modified; guarding relies on presence-sensing or laser devices whose stopping distance you can't measure; the risk assessment shows a residual severe or fatal risk; or the machine is being integrated with robots or other machines (B11.20).

### 4.5 Lockout for a new or moved machine (Priority)

- **Writing the procedure.** The procedure must "clearly and specifically outline the scope, purpose, authorization, rules and techniques" for energy control (1910.147(c)(4)(ii), quoted via secondary [snippet]).\[60\] Write a new one, or verify the existing one, whenever a machine is installed or moved, because energy sources and isolation points change.
- **Every energy source.** OSHA's own statement of need says the standard requires "all hazardous energy from power sources and energy stored in the machine itself be controlled using energy isolating devises (EIDs)" (F10, [opened]).\[7\] List: electrical main and any separate control or plasma supplies; capacitors in drives and plasma power supplies; hydraulic pressure and accumulators; pneumatic supply and receivers; gravity (press-brake ram and upper tooling: block it); springs (tool clamps, counterbalances); and gas lines (plasma and oxyfuel). Stored energy is covered by 1910.147(d)(5)(i): "Following the application of lockout or tagout devices to energy isolating devices, all potentially hazardous stored or residual energy shall be relieved, disconnected, restrained, and otherwise rendered safe." (eCFR/govinfo/MIOSHA [snippet]).
- **Yearly.** Periodic inspection at least annually\[60\] by a different authorized employee, certified (F8, C2).\[17\]
- **Group lockout and contractors.** Under 1910.147(f)(2)(i), "the on-site employer and the outside employer shall inform each other of their respective lockout or tagout procedures". Under (f)(3)(i), a group "shall utilize a procedure which affords the employees a level of protection equivalent to that provided by the implementation of a personal lockout or tagout device." (eCFR [snippet]).
- **Minor servicing exception.** See F9 and C3. Clearing a jam on a press brake between hits, or changing a plasma consumable, is excluded only if every condition holds and an alternative measure gives effective protection, such as the machine's safety-rated stop plus a mode the operator controls. Otherwise lock out.
- **Push buttons and e-stops.** These are not energy-isolating devices under today's rule (F10).\[61\]\[62\]
- **OSHA's planned update.** RIN 1218-AD00, "Lock-Out/Tag-Out Update", is at the Proposed Rule Stage, flagged "Deregulatory" under EO 14192. It aims to allow computer-based controls (F10).\[7\] The 2019 RFI is at 84 FR 22756 (F12).\[34\]\[63\] Trade press reported a November 2026 target (F11).\[5\]\[62\] **Publication of a proposed rule by 26 Dec 2026: not found.** Check the Federal Register before merging.

### 4.6 Buying used (Standard)

- **Responsibility:** yours (C5). This run found no age-based exemption (secondary),\[10\] and OSHA does not approve the machine (F2).\[2\]
- **Inspect:** guarding and safety-circuit condition against B11 for the machine type; nameplate SCCR and an NRTL label on the control panel (F7); hydraulic leaks and oil condition; the controller model and support status; whether parameter backups and passwords exist.
- **Unsupported controllers and drives, asbestos and PCBs in old machines, and retrofit costs:** not found in primary sources this run (not covered).

### 4.7 Air and noise around a new cutting or welding machine (Standard)

- **Noise:** 29 CFR 1910.95(c)(1) requires a hearing conservation programme: "The employer shall administer a continuing, effective hearing conservation program… whenever employee noise exposures equal or exceed an 8-hour time-weighted average sound level (TWA) of 85 decibels measured on the A scale (slow response) or, equivalently, a dose of fifty percent." (eCFR/govinfo [snippet]). Maker data are worst-case short measurements (F30, F31).\[19\] Do a noise survey at commissioning.
- **Fume:** 29 CFR 1910.1026(b) and (c) set an action level of "2.5 micrograms per cubic meter of air… calculated as an 8-hour time-weighted average (TWA)" and require that "no employee is exposed to an airborne concentration of chromium (VI) in excess of 5 micrograms per cubic meter of air" (osha.gov standard page [snippet]; the page opened but cut off before these clauses). An initial determination is required, by air monitoring or by objective or historical data (F46; OSHA LOI 2006-11-14 indexed [snippet]).\[20\]\[64\] Repeat the determination when the process changes, for example a switch to stainless.\[20\]
- **Free help:** OSHA On-Site Consultation, "No cost to employers" and "Confidential - separate from OSHA or State Plan enforcement activities" (F43).\[29\]
- **Water tables:** see F28 and F29. Hypertherm also says that "With proper mitigation, most aluminum alloys can be plasma cut on a water table." [snippet]\[65\]\[66\]
- **Collectors:** apply NFPA 660 (2025), whose metals chapter 22 replaces NFPA 484 (F32).\[26\] A dust hazard analysis is expected (secondary).\[67\] This run did not check whether OSHA's Combustible Dust NEP (CPL 03-00-008) still references the old NFPA numbers; one secondary source says it does.\[68\]

### 4.8 What good shops keep on file (Standard)

Order for a bad day, derived from this run's sources (not a published list):
1. Lockout procedure and the latest certified periodic inspection (F8).
2. Electrical prints, nameplate SCCR and the field-marked fault current with date (F19).
3. Parameter and program backup, passwords, restore procedure.
4. Service contacts and agreed response time (§4.1).
5. Spare-parts list with lead times (F35).
6. Risk assessment and safeguarding verification records (B11.TR8-2022 covers inspecting risk-reduction measures; not read).
7. Acceptance test records and the signed final acceptance.
8. Exposure monitoring or objective data (1910.1026).

**Retention periods:** not found for machine files, except as set by specific rules. One example: the AAM terms require the seller to keep documents "for a period of four (4) years following final payment" (INOAC terms [snippet]).\[69\] The Cr(VI) record-retention text was not checked.

### 4.9 Comparing quotes (Standard)

- **Items sellers often leave out** (from the Cummins §§3, 9 and 14 list of what a buyer must demand): rigging and freight, installation, start-up, training, taxes, testing at both sites, documentation, site specs, and long-term parts.\[1\]
- **Ten-year total cost:** build it from quote price plus foundation, electrical and air work, extraction, tooling, the spares kit, service contract, software subscriptions, consumables and energy. No published model specific to fabrication shops was found.
- **Evidence on how far real costs overrun quotes:** not found.

## 5. Forms and checklists

| Form | Purpose | Who publishes it | Date | License | Source |
|---|---|---|---|---|---|
| Standard Terms and Conditions for Purchase of Capital Equipment (rev B) | Model PO clauses: documentation, acceptance, software, spares | Cummins Inc. | undated, read 26 Dec 2026 | Copyright, no licence stated | https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf |
| Commercial Statement of Work: Capital Equipment (incl. Final Acceptance Runoff form, App. B Sched. II) | Runoff guidelines and payment milestones | AAM (former Metaldyne) | undated | Copyright, marked confidential | [link to a document marked confidential removed] |
| Pre-installation guides (mills, press brakes) | Site preparation | Haas Automation | 2026 (HPB manual rev D 10/2026) | Copyright | https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/minimill-install-guide.html |
| Plasma table manual, ch. 4 installation checklist | Site preparation | Piranha (MegaFab) | rev 11/9/2020 | All rights reserved; "No part… can be reproduced"\[40\] | https://piranhafab.com/pdf/manual/b-c-series-plasma-table-manual.pdf |
| LOTO periodic inspection certification (content set by rule; no OSHA form) | Yearly inspection record | OSHA (29 CFR 1910.147(c)(6)(ii)) | CFR current | Public domain | https://www.govinfo.gov/content/pkg/CFR-2018-title29-vol5/pdf/CFR-2018-title29-vol5-sec1910-147.pdf |
| On-Site Consultation request | Free hazard survey | OSHA | 2025 | Public domain | https://www.osha.gov/consultation |

## 6. Changing in the next 12 months

- **OSHA LOTO update (RIN 1218-AD00):** NPRM targeted for November 2026; publication not confirmed as of 26 Dec 2026. If published, expect a comment period. It is a proposal, not a rule.\[62\]
- **NFPA 79 2027 edition:** in the Fall 2026 cycle (F17).\[32\] A secondary source reports the Second Draft Report posted 22 Sep 2026.\[13\] A Google Books listing shows publication on 19 Feb 2027 (secondary).\[70\] Update module references when it is issued.
- **NFPA 660:** next revision in the Fall 2027 cycle (secondary),\[68\] so probably beyond 12 months.
- **B11 standards:** several were reaffirmed in 2026 (B11.7, B11.9, B11.10, B11.21, B11.22, B11.24, per b11standards.org [opened]).\[4\] No announced revision to B11.3, B11.2 or B11.19 was found.
- **OSHA mechanical power presses update** (RIN 1218-AC98): RFI at 86 FR 40651 (28 Jul 2021), comments closed 26 Oct 2021, and the Fall 2021 Unified Agenda listed "Analyze Comments 03/00/2022" (reginfo.gov [snippet]). Status after 2021 not checked.

## 7. Common mistakes (including AI assistants')

1. **"OSHA dropped its lockout rulemaking."** One vendor blog says the initiative "was dropped from active regulatory agenda" and that the 2025 deregulatory effort "did not include 1910.147" (printproaz.com, secondary [snippet]).\[71\] The Unified Agenda shows RIN 1218-AD00 at the Proposed Rule Stage, designated Deregulatory (F10).\[7\]\[72\]
2. **Citing B11.3-2012 as current.** It is B11.3-2022 (F13). One reseller dates the supersession to 29 Aug 2024 [snippet].\[73\]
3. **Citing NFPA 652, 654 or 484 as current** for collectors. They were replaced by NFPA 660 (F32).\[74\]
4. **Applying 1910.217's Ds = 63 in/s × Ts as law for press brakes.** It binds only mechanical power presses (F1, F44).\[3\]\[75\]
5. **"OSHA-approved guard" or "OSHA-compliant machine."** OSHA approves nothing (F2, F4).\[2\]\[76\]\[77\]
6. **"Grandfathered" old machines.** This run found no age exemption for Subpart O guarding (C5).\[78\]\[79\]
7. **Reading the 2004 laser LOI as a ban on all laser guarding.** It addressed one product. Check B11.3-2022 for current device requirements (contested in practice; the B11 text was not read).
8. **Confusing the maximum protective-device rating with SCCR** on the nameplate. Secondary: "Items 5 and 6 on the nameplate are different values" (wevolver [snippet]).\[13\]
9. **"Every machine needs a written LOTO procedure"** (ignores (c)(4)(i)), and **"annual review"** (it is a certified periodic inspection) (C2).
10. **"Never cut aluminium on a water table" or "always fine."** Hypertherm: fine with mitigation, except aluminium-lithium (F28, F29).\[22\]\[23\]\[24\]\[25\]
11. **Treating a CE mark as US acceptance.** US electrical acceptance runs through NRTL approval and the AHJ (F7, C6).\[9\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| osha.gov (standards, LOIs, consultation, eTool) | US government work, public domain (17 USC 105) | Yes | Yes | n/a | "Source: U.S. OSHA" + URL |
| ecfr.gov / govinfo.gov / federalregister.gov / reginfo.gov | Public domain | Yes | Yes | n/a | CFR section, FR citation or RIN + URL |
| NIST publications | Public domain (US gov) | Yes | Yes | n/a | NIST + pub ID |
| b11standards.org, nfpa.org, asme.org | Copyright; standards paywalled | Edition facts and brief quotes only | Yes | No | Name edition; link store page |
| Cummins terms; AAM/Metaldyne SOW | Copyright, no licence (AAM marked confidential) | Brief (fair use; ask counsel) | Yes | n/a | Company + document title + URL |
| Haas, Cincinnati Inc., Hypertherm manuals and pages | Copyright | Brief | Yes | No | Maker + doc ID or model + URL |
| Piranha/MegaFab manual | All rights reserved, reproduction barred without consent | Very brief only (fair use; ask counsel) | Yes | No | Piranha manual v2.7.1 |
| Eaton/NEMA SCCR decks (secondary) | Copyright | Brief | Yes | No | Eaton + title |
| Trade press and vendor blogs (Safety+Health, ISHN, isienvironmental, wevolver, ADH, Raymax, processingmagazine, printproaz) | Copyright | Brief | Yes | No | Publication + date; label "secondary" |
| ISO / ASTM standards | Bar AI use | No | No (name only) | No | Name the standard only |

## 9. Not found, contested, not covered

**Not found**
- An OSHA statement on CE marking.
- Who may sign a machine risk assessment under OSHA.
- Publication of the LOTO NPRM by 26 Dec 2026.
- Primary-source lead times for power, concrete or collectors.
- A US or ISO press brake acceptance standard.
- A maker's step-by-step plasma-table acceptance procedure.
- A standard count of acceptance parts.
- Evidence on quote-vs-actual cost overruns.
- A ten-year total-cost model for fab shops.
- Retention periods for machine files.
- US-voltage specs for the Haas press brake.
- Evidence that buying documentation before signing is cheaper (C8).

**Contested**
- Laser guarding on press brakes: OSHA's 2004 letter rejected one device, while the B11.3 editions since then address such devices. The B11 text was not read.
- Plasma noise "regularly" over the limit: maker worst-case data vs Hypertherm's own caveat (C9).
- Water-table aluminium risk: Hypertherm's formal warnings vs a Hypertherm employee's forum post saying most stories "have no basis" (weldingweb, secondary).\[43\]\[80\]

**Not covered (depth over breadth)**
- Unsupported controllers and drives.
- Asbestos and PCBs in old machines (EPA).
- Retrofit costs.
- Remote-access cybersecurity detail (B11.TR9).
- Oxyfuel-specific gas installation (NFPA 51/55).
- Hot work (NFPA 51B) and ANSI Z49.1 editions.
- Network requirements.
- Coolant and mist.
- State-plan differences.
- Tax, leasing and legal: ask a CPA for tax and leasing questions, and a business attorney for contract and UCC questions.

## Sources

1. <https://www.cummins.com/sites/default/files/jvs-suppliers/Equipment%20Terms%20and%20Conditions%20released%20rev%20B.pdf>
2. [Use of laser guarding systems with hydraulic press brakes](https://www.osha.gov/laws-regs/standardinterpretations/2004-02-11)
3. [Mechanical power presses. - 1910.217](https://www.osha.gov/pls/oshaweb/owadisp.show_document?p_id=9841&p_table=STANDARDS&p_text_version=FALSE)
4. [Current Standards — ANSI B11 Standards](https://www.b11standards.org/current-standards)
5. [Trump administration issues latest regulatory agenda - Safety+Health Magazine](https://www.safetyandhealthmagazine.com/trump-administration-issues-latest-regulatory-agenda/)
6. [Update on OSHA's Review of the Lockout/Tagout Rule 29 CFR 1910.147 - Novisal](https://novisal.com/oshas-review-of-loto-standard/)
7. [View Rule](https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202510&amp=&RIN=1218-AD00)
8. [Standard Interpretations (Archive)](https://www.osha.gov/laws-regs/standardinterpretations/archive/standardnumber/1910/1910.147%20-%20Index/result)
9. [Presence sensing devices (PSDs) for power presses](https://www.osha.gov/laws-regs/standardinterpretations/1994-08-11-2)
10. [Federal & State Regulations](https://jjkellercompliancenetwork.com/regsense/do-we-have-to-install-e-stops-on-older-equipment)
11. [Guarding requirements for package tying machines.](https://www.osha.gov/laws-regs/standardinterpretations/1985-07-01)
12. [2017 NEC® Code changes Code changes affecting Short-Circuit Current Ratings](https://www.eaton.com/content/dam/eaton/support/austria/downloads/Handbuch_Short_Circuit.pdf)
13. [NFPA 79: The Electrical Standard for Industrial Machinery](https://www.wevolver.com/article/nfpa-79-the-electrical-standard-for-industrial-machinery)
14. [Equipment Nameplate Requirements: US and EU Field Checklist](https://www.heatsign.com/equipment-nameplate-requirements/)
15. [ASME B5.54:2005(R2020) 2005](https://www.mystandards.biz/standard/asme-b5-54-2005_r2020-25.3.2005.html)
16. [Methods for Performance Evaluation of Computer Numerically Controlled Machining Centers - ASME](https://www.asme.org/codes-standards/find-codes-standards/b5-54-methods-performance-evaluation-computer-numerically-controlled-machining-centers)
17. [496 29 CFR Ch. XVII (7–1–18 Edition) § 1910.147 service should perform a](https://www.govinfo.gov/content/pkg/CFR-2018-title29-vol5/pdf/CFR-2018-title29-vol5-sec1910-147.pdf)
18. [Powermax125](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP118237)
19. [Hypertherm](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP310191)
20. [Stainless Welding Fume: When Cr(VI) Sampling Is Required](https://isienvironmental.com/blog/stainless-steel-welding-fume-hexavalent-chromium-monitoring/)
21. [Hexavalent Chromium Safety: A Complete OSHA Compliance Guide 2026](https://www.velsafe.com/guides/hexavalent-chromium-guide/)
22. [WARNING! Failure to follow operating instructions could result in personal](https://www.hypertherm.com/Download?fileId=HYP104686&zip=False)
23. [Powermax45/65/85/105 SYNC Mechanized Cutting Guide](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP254749)
24. [Plasma Cutting Stainless Steel](https://www.plazmax.com.au/articles/plasma-cutting-stainless-steel-hypertherm/)
25. [Can You Plasma Cut Aluminum on a Water Table?](https://www.piranhafab.com/feeds/blog/plasma-cutting-aluminum-water-table)
26. [What is NFPA 660 Standard for Combustible Dusts and Particulate Solids?](https://www.processingmagazine.com/maintenance-safety/standards-regulations/article/55264719/nfpa-660-what-processors-need-to-know-about-nfpas-new-consolidated-combustible-dust-standard)
27. [NFPA 660 Combustible Dust Rules: What Plants Must Do Now](https://www.cybernetik.com/blog/governmentgrants/nfpa-660-combustible-dust-us/)
28. [What resources are available to help small businesses and other employers comply with the standards?](https://www.osha.gov/node/999876837)
29. [On-Site Consultation](https://www.osha.gov/consultation)
30. [The Control of Hazardous Energy (Lockout/Tagout)](https://up.codes/s/the-control-of-hazardous-energy-lockout-tagout)
31. [OSHA Requirements for Lockout Tagout - The Control of Hazardous Energy (LOTO) 1910.147](https://www.jacmangroupsafety.com/osha-requirements-for-lockout-tagout-the-control-of-hazardous-energy-loto-1910-147/)
32. [NFPA 79 Standard Development](https://www.nfpa.org/79next)
33. [Metaldyne Confidential]([link to a document marked confidential removed])
34. [The Control of Hazardous Energy (Lockout/Tagout)](https://www.osha.gov/laws-regs/federalregister/2019-05-20)
35. [Mini Mill Pre-install Guide](https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/minimill-install-guide.html)
36. [EC-1600 Pre-install Guide](https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/EC-1600.html)
37. [HPB-170-10-CE Pre-Installation Guide](https://haascnc.com/pre-install-guide/hpb-170-10-ce)
38. [4 - HPB - Installation](https://haascnc.com/service/online-manuals/haas-press-brake---operator-s--service-manual/4---hpb---installation.html)
39. [C I N C I N N A T I I N C O R P O R A T E D C I N C I N N A T I , O H I O](https://wwwassets.e-ci.com/PDF/Manuals/EM-471.pdf)
40. [B-Series & C-Series Plasma Cutting System](https://piranhafab.com/pdf/manual/b-c-series-plasma-table-manual.pdf)
41. [eTool : Machine Guarding - Presses - Safety Distance](https://www.osha.gov/etools/machine-guarding/presses/safety-distance)
42. [4886-8262-4054.1 PURCHASE ORDER TERMS AND CONDITIONS CAPITAL EQUIPMENT](https://www.hennigesautomotive.com/wp-content/uploads/2022/11/Capital-and-Tooling-Terms-and-Conditions-EC-11031-v3-Bilingual.pdf)
43. [link to a document-sharing site removed]
44. [1 Foundation](http://wwwassets.e-ci.com/PDF/Preinstallation/Press-Brakes/press-brake-installation-90-350-ton.pdf)
45. [C I N C I N N A T I I N C O R P O R A T E D C I N C I N N A T I , O H I O](https://wwwassets.e-ci.com/PDF/Manuals/EM-472.pdf)
46. [GM-2 Pre-install Guide](https://www.haascnc.com/owners/pre-install-guide/mills-pre-install/GM-2.html)
47. [DEVELOPMENT OF A NEW STANDARD FOR THE PERFORMANCE](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930937)
48. [Technical white paper: Rev 1m TE336](https://www.renishaw.com/resourcecentre/download/white-paper-ballbar-testing-with-circle-diamond-square-machining-tests--99016?userLanguage=fr)
49. [How to Evaluate Press Brake Quality Before Buying - adhmt.uk](https://adhmt.uk/how-to-evaluate-press-brake-quality-before-buying/)
50. [How to Calibrate a Press Brake - ADH Press Brake](https://pressbrake.adhmt.com/how-to-calibrate-a-press-brake/)
51. [DIN 55189-2:1988-12 1.12.1988](https://www.mystandards.biz/standard/din-55189-2-1.12.1988.html)
52. [CNC Press Brake Accuracy Inspection Guide](https://mecacnc.com/cnc-press-brake-accuracy-inspection/)
53. [PRODUCT RANGE MESSER CUTTING SYSTEMS CREATING SOLUTIONS BEYOND MACHINES](https://sk.messer-cutting.com/fileadmin/Media_Center/Catalogues/Product_portfolio/260601_MCS_Gesamtkatalog_2025_EN_echo_Ansicht.pdf)
54. [CNC cutting machines www.koike-europe.com](https://masinelektro.com/wp-content/uploads/2018/02/Koike-CNC-Catalogue-English-V2017_10_03.pdf)
55. [Plasma Cutting vs. Laser Cutting](https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-vs-laser/)
56. [SHADOW 2 Dual Side Drive Cutting Machine ESAB CUTTING SYSTEMS](http://www.meta-lab.com/docs/ESABShadow2PDS.pdf)
57. [Press Brake Bending Accuracy Checklist: 10 Factors to Inspect for Angle, Length and Straightness - Raymax](https://www.raymaxtech.com/blog/press-brake-bending-accuracy-checklist.html)
58. [i ANSI B11.19-2019 (R2024) AMERICAN NATIONAL STANDARD FOR MACHINERY SAFETY](https://store.accuristech.com/products/preview/2095810)
59. [1910.217 - Mechanical power presses.](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.217)
60. [Lockout Tagout Documentation: What OSHA Requires You to Keep](https://mpulsesoftware.com/blog/cmms/lockout-tagout-documentation/)
61. [Lockout/Tagout (LOTO) Explained: OSHA 1910.147 and ISO 14118](https://iotdigitaltwinplm.com/lockout-tagout-loto-explained-osha-1910-147-iso-14118-energy-isolation-procedures-and-digital-loto-2026/)
62. [OSHA Targets November Proposal to Revisit Computer-Based LOTO Controls](https://fieldnews.net/news/osha-targets-november-proposal-to-revisit-computer-based-lot/)
63. [View Rule](https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202404&RIN=1218-AD00)
64. [Interlinking](<https://www.osha.gov/laws-regs/interlinking/standards/1910.1026(d)(3)/standard_interpretations>)
65. [link to a document-sharing site removed]
66. [EDGE ® Pro HyPath Shape Cutting Control Instruction Manual 807620](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP116284)
67. [NFPA 660 Explained: One Combustible Dust Standard to Rule Them All - The ACT Group](https://groupact.com/nfpa-660-explained/)
68. [What Is NFPA 660? Combustible Dust Standard Explained](https://filterful.com/learn/filters/what-is-nfpa-660)
69. [INOAC USA, Inc. • Machinery and Equipment Terms & Conditions • Page 1](https://inoacusa.com/wp-content/uploads/2021/07/INOAC-USA-Capital-Equipment-Terms-and-Conditions-01212019.pdf)
70. [NFPA 79 Electrical Standard for Industrial Machinery: 2027 Edition - National Fire Protection Association (NFPA) - Google Books](https://books.google.com/books/about/NFPA_79_Electrical_Standard_for_Industri.html?id=cLRL0gEACAAJ)
71. [Group Lockout/Tagout Procedure: OSHA 1910.147(f)(3) Guide](https://printproaz.com/blogs/news/group-lockout-tagout-procedure-osha-1910147)
72. [Unified Agenda - Current Agenda](https://osha.prod.pace.dol.gov/laws-regs/unifiedagenda/currentagenda)
73. [link to a document-sharing site removed]
74. [NFPA 660 — Combustible Dusts and Particulate Solids](https://ardt.com/codes-and-standards/nfpa-660/)
75. [29 CFR 1910.217: OSHA Mechanical Power Presses - SafetyIQ](https://www.safetyiq.com/regulations/osha-mechanical-power-presses)
76. [#10: OSHA’s Machine Guarding Standard: Part One](https://www.ehsinsight.com/blog/10-oshas-machine-guarding-standard-1)
77. [Recognized testing laboratories; Product certification program for machinery.](https://www.osha.gov/laws-regs/standardinterpretations/1992-06-01-1)
78. [Point of Operation Guarding](https://thesafetygeek.com/point-of-operation-guarding-standards/)
79. [Are older machines grandfathered from OSHA guarding rules?](https://powersafeautomation.com/faq/osha-and-ansi-compliance/are-older-machines-grandfathered-from-osha-guarding-rules)
80. [Water Table Questions](https://weldingweb.com/vbb/threads/49700-Water-Table-Questions)
