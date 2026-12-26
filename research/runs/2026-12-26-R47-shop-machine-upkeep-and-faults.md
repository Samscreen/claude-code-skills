# Verification: R47 shop machine upkeep and faults that come and go (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`machine-upkeep`
were checked at their sources the same day, and each has a fact row in its module. Links to copies on document-sharing and reseller sites were removed; nothing else in the report was changed.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| 45, 59 and 90 clean starts for a fault once in 20; 114, 149, 228 for 50; 460, 598, 919 for 200; the 36% and 25% | Verified | Recomputed |
| 77% to 92% of failures are random; overhaul can add failures; three checks inside the warning period | Verified | NASA's reliability-centered maintenance guide, 2008 |
| 12% to 18% saved by preventive maintenance; no 3 to 5 times figure | Verified, in chapter 5 alone | The Energy Department's guide |
| Star bar on the table, gantry bar, rod within 6 m, brass or copper, braid, 150 mm between leads, shields | Verified | Hypertherm's bulletin 805400 and XPR guide |
| The XPR guide gives the lifter's ground two routes | Verified: both sentences are on one page | The XPR guide's grounding page |
| Arc hours are the most accurate basis; 500 a shift a year; covers off only for a qualified technician | Verified | The XPR guide's schedule |
| A ground rod can't clear a fault | Verified, from Mike Holt's text on NEC 250.54, not the code itself | The linked PDF |
| One shift assumed; 2,000 hours or six months; 8,000 hours or a year | Verified | Cincinnati EM-560 and Sullair's manual |
| Discharge capacitors, test for dead, interlocks aren't lockout | Verified | 29 CFR 1910.333 on OSHA's site |
| Cables fail where they bend | Verified. That faults at one place point to them first is reasoning, and the module says so | igus |
| ESAB's 3 ohms, 1/0 cable and second rod | Not used: seen only in unofficial copies | None |
| FlashCut's newsletter on the lifter's route | Not used: no link given | None |

Not found by the report, and so not in the module: a study that logging beats swapping parts, and any maker's rule that
faults at one rail position mean a cable. Maintenance software, obsolete controls and NFPA 70E weren't researched.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R47 · FORM: research-result v1
Save as: R47-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R47: Keeping shop machines running and finding faults that come and go

The short version: to call a fault that showed up once in N starts fixed, you need about 3N clean starts at 95% confidence (59, 149 and 598 for N = 20, 50 and 200), counted only under the conditions where the fault used to happen. For plasma tables, the makers want a star ground built around a bus bar on the cutting table. Hypertherm's version has two levels (gantry bus first, then the table bus), plus a code-compliant ground rod within 6 m (20 ft).\[1\]\[2\] The rod adds to the equipment grounding conductor; it never replaces it.\[3\]

**TL;DR**
- **Intermittent faults:** log each one (position, time, setting, part, temperature) and change one thing at a time. Count a fix as proven only after a clean run of n ≥ ln(1−C)/ln(1−1/N) starts, for example 45/59/90 at N = 20 or 460/598/919 at N = 200 (90/95/99%). Count those starts only under the fault's trigger conditions, and make the run longer than the longest quiet spell before the fix, because faults cluster.
- **Plasma grounding:** Hypertherm's current XPR guidance (published 3 May 2025) runs gantry components to a gantry bus bar, then one heavy 4 AWG cable to the table star bus. Rails take the shortest path to the table. Under 1 ohm is "satisfactory." The ground rod must be within 6 m of the table, and it adds to the code-required equipment grounding conductor without replacing it.
- **Most of what we believed holds, with corrections.** The airline data show a clear wear-out zone in 6% of items (11% counting any age-related pattern), but the 1982 US Navy study found 20–23%. The "3–5× reactive cost" figure is not in the DOE guide; DOE's own example is $18 vs $13 per hp-year (1.38×) and 12–18% savings. Hypertherm schedules relays, contactors, leads and boards by arc hours, not just consumables.

## 1. Summary

1. To show a fix worked against a 1-in-N fault, you need n ≥ ln(1−C)/ln(1−1/N) clean starts: about 2.3N at 90%, 3N at 95% and 4.6N at 99%. This assumes independent starts and a constant rate.
2. Clustered faults (heat, shift, program, rail position) break the independence assumption. Count clean starts only under trigger conditions, and run past the longest fault-free stretch seen before the fix.
3. Across three studies NASA summarizes, 77–92% of failures were random and 8–23% age-related. The UAL airline data had 6% with a clear wear-out zone, while the 1982 Navy data had about 20%.\[4\] Shop machinery may sit nearer the Navy figure than the airline one.
4. NASA states that scheduled overhaul can raise failure rates by adding infant mortality.\[4\] Drop age-based overhauls of complex assemblies unless your own records show wear-out.
5. Hypertherm says arc hours are "the most accurate method" for timing replacements. It also gives a fallback of 500 arc hours per year per daily shift.\[5\]
6. Hypertherm's XPR schedule replaces the electronics kit (pilot arc relay, primary contactor, torch main body) at each 1,000 arc-hour mark. Torch leads go at 2,000, pilot arc and gas leads at 3,000, and the HF transformer at 6,000.\[5\]
7. The star ground point is a copper bus bar on studs welded to the cutting table.\[1\]\[2\] All ground hardware must be brass or copper, never aluminum or steel (Hypertherm).\[1\]\[2\]
8. Every Hypertherm component and every CNC or drive cabinet gets its own cable to the star. Gantry-mounted items go to a gantry bus first, and that bus connects to the table bus with one heavy cable.\[1\]\[2\]
9. Keep torch, work and pilot-arc leads at least 150 mm (6 in) from other cables, and use separate cable tracks for power and signal where possible (Hypertherm).\[2\]
10. Hypertherm's shield rule depends on the cable. Arc-voltage divider cable is grounded at the power supply chassis only.\[1\] Other signal cables bond the shield to metal connector shells at both ends, and never through a pin.\[2\]
11. A ground rod on a machine is an "auxiliary electrode" under NEC 250.54. The earth cannot be the fault-clearing path, so the breaker will not trip through a rod.\[3\]\[6\]
12. OSHA 29 CFR 1910.333 requires stored energy to be released before work. It also requires a qualified person to verify the circuit is de-energized with test equipment, and interlocks cannot substitute for lockout.\[7\]
13. "Reactive costs 3–5× planned" has no checkable source. DOE FEMP's guide gives 12–18% savings for preventive over reactive, plus a per-horsepower table of $18/$13/$9/$6.\[8\]\[9\]\[10\]
14. Maker intervals assume a duty level. Cincinnati's press brake checklist is "based on one shift,"\[11\] and Sullair gives "hours or once a year."\[12\]\[13\] If you run 2–4× the assumed hours, convert to hours and keep the calendar cap for time-driven tasks.
15. Flexing cables fail by conductor breaks, insulation damage and shield breaks (igus). A broken shield shows up as noise faults that look like electronics failures.\[14\]

## 2. Corrections

| # | What we believed | Verdict | Correct fact and source |
|---|---|---|---|
| C1 | Only about one component type in ten showed a clear wear-out age | Partly wrong (imprecise) | In the UAL data that NASA reproduces, 4% (bathtub) + 2% (wear-out) = 6% show a clear wear-out zone, and 11% show any age-related rise.\[15\] Bromberg (Sweden 1973) found about 4% and 8%. The US Navy (1982) found 3% + 17% = 20% with a wear-out zone and 23% age-related. NASA sums this up as "random failures are between 77 and 92 percent" (NASA RCM Guide, Sept 2008).\[4\] "One in ten" fits the airline data only; heavy mechanical equipment can be higher. |
| C2 | Replacing good parts on a schedule often doesn't help and sometimes causes faults | Confirmed, with source | NASA: "scheduled overhaul increases the overall failure rate" by adding infant mortality.\[4\] DOE FEMP lists "Potential for incidental damage to components in conducting unneeded maintenance."\[10\] |
| C3 | Cutting-table wear parts are the exception and should be counted by arc hours, starts or pierces | Confirmed but too narrow | Hypertherm schedules relays, contactors, torch and pilot-arc leads, fans, PCBs, the HF transformer and coolant by arc hours, not only consumables. Its stated reason is that "The use of arc hours is the most accurate method."\[5\] |
| C4 | "Reactive costs 3–5× planned" has no study behind it | Confirmed | The phrase does not appear in DOE FEMP O&M Guide Release 3.0, chapter 5.\[8\]\[16\] That chapter gives "Estimated 12% to 18% cost savings over reactive maintenance program" and cost figures of $18 vs $13/hp/yr, about 1.38×, credited to a 2001 Pump-Zone trade article (Piotrowski).\[8\]\[9\]\[10\]\[17\] We read chapter 5 only, not every chapter. |
| C5 | Logging where, when and at what setting finds the cause faster than swapping parts | Plausible, not measured | We found no controlled study comparing the two. The No-Fault-Found review literature (Khan et al., 2014) is the closest evidence,\[18\] but we could not open it (the host blocks automated access). Treat this as reasoned practice, not a measured effect. |
| C6 | Swapping parts without a test makes intermittent faults harder to find | Plausible, not measured | Not found as a measured effect. NASA's infant-mortality point supports part of it: a swap adds new early-life failure risk while the fault may simply be in a quiet spell.\[4\] |
| C7 | Makers want a star ground with table, gantry, power supply and controls each run to one point, and a ground rod nearby; daisy-chaining adds noise | Partly wrong | Hypertherm uses a two-level star. Gantry-mounted parts go to a gantry bus, then "A single heavy cable then connects the gantry ground bus to the table ground bus." Rails "need not go to the common (star) point." The rod must be "within 6m (20 feet) of the table."\[1\]\[2\] Hypertherm requires a "separate ground cable" per cabinet but does not itself say chaining "adds noise." |
| C8 | A ground rod doesn't clear a fault and doesn't replace the equipment grounding conductor | Confirmed | NEC 250.54 (2023), as explained by Mike Holt (secondary): a rod "will not open and clear the ground fault" if earth is the only return path.\[3\]\[6\] Hypertherm likewise requires AC power, PE and service grounds "according to national and local codes."\[1\] |
| C9 | Gantry cables fail inside the insulation where they bend, so faults clustered at one rail position point to the cable or hose first | Mechanism confirmed; diagnostic rule not found | igus lists loss of continuity, insulation damage and shield breaks "due to continuous bending."\[14\] We found no maker document that states the rail-position rule. Rail ground straps and rail joints (Hypertherm requires end-of-rail ground cables) are also position-dependent suspects.\[2\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Random vs age-related failure share (3 studies) | 77–92% random | https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf | "random failures are between 77 and 92 percent of the total failures"\[4\] | Sept 2008 |
| F2 | Replication of UAL patterns | Sweden 1973, US Navy 1982 | same | "Follow-on studies in Sweden in 1973, and by the U.S. Navy in 1982"\[4\] | Sept 2008 |
| F3 | Overhaul can add failures | Infant mortality | same | "scheduled overhaul increases the overall failure rate"\[4\] | Sept 2008 |
| F4 | Hardware with no adverse age relationship | >90% | same | "more than 90 percent of the hardware analyzed showed no adverse age-reliability relationship"\[4\] | Sept 2008 |
| F5 | Where interval tasks still fit | Wear, fatigue, corrosion | same | "abrasive, erosive, or corrosive wear takes place"\[4\] | Sept 2008 |
| F6 | Inspection interval vs P-F window | ≥3 tasks | same | "At least three maintenance tasks should be performed between"\[4\] | Sept 2008 |
| F7 | Interval after alert limit | ⅓–¼ of prior | same | "reduced to between one-third and one-quarter of the prior interval"\[4\] | Sept 2008 |
| F8 | PM vs reactive savings (DOE) | 12–18% | https://www1.eere.energy.gov/femp/pdfs/om_5.pdf | "Estimated 12% to 18% cost savings over reactive maintenance program."\[9\]\[10\] | Release 3.0, Aug 2010 |
| F9 | Reactive cost per hp-yr | $18 | same | "Cost: $18/hp/yr"\[10\] | Aug 2010 |
| F10 | Preventive cost per hp-yr | $13 | same | "Cost: $13/hp/yr"\[8\]\[10\] | Aug 2010 |
| F11 | PM disadvantage | Incidental damage | same | "Potential for incidental damage to components in conducting unneeded maintenance."\[10\] | Aug 2010 |
| F12 | Hypertherm star point | Table bus bar | https://www.hypertherm.com/Download?fileId=HYP103900&zip=False | "must have a separate ground cable to the common (star) point on the table"\[2\] | FSB 805400 Rev 0, Nov 2006 |
| F13 | Gantry bus bar | Near drive motors | same | "A separate bus bar(s) should be mounted on the gantry"\[2\] | Nov 2006 |
| F14 | Ground rod distance | ≤6 m (20 ft) | same | "must be installed within 6m (20 feet) of the table"\[2\] | Nov 2006 |
| F15 | Ground hardware material | Brass/copper only | same | "Under no circumstances should aluminum or steel hardware be used."\[2\] | Nov 2006 |
| F16 | Lead separation | ≥150 mm (6 in) | same | "separated by at least 150 mm (6\")"\[2\] | Nov 2006 |
| F17 | Divider cable shield | One end (PS chassis) | same | "left unconnected at the other end"\[1\]\[2\] | Nov 2006 |
| F18 | Other signal shields | Shell at each end, never a pin | same | "Never run the shield or the drain through the connector"\[2\] | Nov 2006 |
| F19 | Hypertherm caveat | Not guaranteed | same | "These procedures and practices are not known to succeed in every case"\[2\] | Nov 2006 |
| F20 | Rail grounding | Shortest path, not star | same | "This need not go to the common (star) point"\[2\] | Nov 2006 |
| F21 | Acceptable ground resistance (Hypertherm) | <1 ohm | https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/iap1699399529180.html | "under 1 ohm resistance is satisfactory for most applications"\[1\] | 3 May 2025 |
| F22 | XPR EMI cable size | ≥4 AWG (21.2 mm²) | same | "minimum gauge of 21.2 mm2 (4 AWG)"\[1\] | 3 May 2025 |
| F23 | Gantry-to-table link | One heavy cable | same | "A single heavy cable then connects the gantry ground bus to the table ground bus."\[1\] | 3 May 2025 |
| F24 | Lifter ground (XPR) | To gantry bus | same | "A separate cable must run from the lifter to the gantry ground bus bar."\[1\] | 3 May 2025 |
| F25 | Arc hours as replacement basis | Most accurate | https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/jaa1695735143553.html | "The use of arc hours is the most accurate method"\[5\] | 3 May 2025 |
| F26 | Arc hours per shift-year | 500 / 1,000 / 1,500 | same | "use the information below to make an estimate of arc hours per year"\[5\] | 3 May 2025 |
| F27 | XPR170 electronics kit contents | Relay, contactor, torch body | same | "includes a pilot arc relay (003277), primary contactor (003276), and torch main body"\[5\] | 3 May 2025 |
| F28 | Who opens the power supply | Qualified technician | same | "must be done by a qualified technician"\[5\] | 3 May 2025 |
| F29 | Stored energy before work | Discharge, short, ground | https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol5/pdf/CFR-2025-title29-vol5-sec1910-333.pdf | "Capacitors shall be discharged and high capacitance elements shall be short-circuited and grounded"\[7\] | 29 CFR, 7-1-25 ed. |
| F30 | Verify de-energized | Qualified person, test equipment | same | "A qualified person shall use test equipment to test the circuit elements"\[7\] | 7-1-25 ed. |
| F31 | Interlocks ≠ lockout | Prohibited substitute | same | "Interlocks for electric equipment may not be used as a substitute for lockout"\[7\] | 7-1-25 ed. |
| F32 | Auxiliary rod has no safety role (secondary) | NEC 250.54 | https://www.mikeholt.com/files/PDF/23_BG_250.54.pdf | "Since they serve no purpose related to the electrical safety addressed by the Code"\[3\] | 2023 NEC text |
| F33 | Rod cannot clear fault (secondary) | Breaker won't trip | same | "the circuit overcurrent protective device will not open and clear the ground fault"\[3\]\[6\] | 2023 NEC text |
| F34 | 25-ohm rule not for auxiliary rods (secondary) | Exempt | same | "nor must it comply with the 25Ω single ground rod requirement"\[3\] | 2023 NEC text |
| F35 | Flex-cable insulation failure | Fatigue/abrasion | https://www.igus.com/_wpck/pdf/US_en/TechTalk-6-Common-Cable-Failure-Modes.pdf | "Insulation damage occurs when the insulation integrity of the conductors is compromised."\[14\] | read 26 Dec 2026 |
| F36 | Flex-cable shield failure → EMI | Shield breaks | same | "breaks and abrasions due to continuous bending"\[14\] | read 26 Dec 2026 |
| F37 | Press brake intervals basis | One shift | https://wwwassets.e-ci.com/PDF/Preinstallation/Press-Brakes/em-560-n-06-14-osmm-90-350-proform-plus.pdf | "ABOVE INTERVALS ARE BASED ON ONE SHIFT AND NORMAL PRESS BRAKE OPERATION."\[11\] | EM-560 (N-06-14), ©2013\[13\] |
| F38 | Press brake hydraulic oil | 1 year | same | "The oil should be drained and replaced after one year of service."\[11\] | ©2013\[19\] |
| F39 | Press brake air breather | ~2,000 h | same | "should be replaced about every 2000 hours of machine operation."\[11\] | ©2013 |
| F40 | Screw compressor separator | 8,000 h / 1 yr | https://www.sullair.com/sites/default/files/support/products/manuals/02250231-030(r12).pdf | "Change the separator element every 8000 hours or 1 year" | 02250231-030 R12, 30 May 2025\[12\] |
| F41 | Compressor fluid filter/sample | 2,000 h / 6 months | same | "After 2000 hours of normal operation, or at a minimum every six months" | 30 May 2025\[12\] |

Rows F37–F41 were opened and quoted by this run's research subagent from the makers' own servers.

## 4. Findings

### 4.1 Finding a fault that comes and goes (Priority 1)

**Method a non-engineer can follow.** These steps synthesize the sources cited in each step. Where no source covers a step, it is marked as our reasoning.

1. **Make it safe first.** Any check inside a power supply or drive cabinet falls under 4.9. Hypertherm says work behind the covers "must be done by a qualified technician."\[5\]
2. **Write down the failure exactly.** Record the error code and its text, the machine state (pierce, transfer, mid-cut, rapid), the X/Y position, program and line, process (amps, gas, material, thickness), consumable arc-hours or starts, time, minutes since power-on, shop temperature, and what else was running (welders, compressor start). This mirrors NASA's PT&I list of "Trend analysis," "Pattern recognition" and "Data comparison" as the ways to use condition data.\[4\] The list of fields is our reasoning.
3. **Log good runs too.** Without a count of starts, a fault count has no denominator, so you cannot compute "1 in N." The CNC's start or arc-hour counters (Hypertherm notes arc hours are available from its CNC) give you that denominator.\[5\]
4. **Count faults by position, time, setting and part** in a spreadsheet pivot. Read it this way (our reasoning):
   - Faults that cluster at one rail position point to moving cables and hoses (igus failure modes), rail ground straps (Hypertherm requires end-of-rail ground cables) or a rail joint.\[2\]\[14\]
   - Faults that cluster at pierce or transfer point to the work-lead path and table contact.\[2\] Hypertherm's DC "cutting current ground" "requires that the slats make good contact with the table and the workpiece."\[2\]
   - Faults that cluster in time point to heat or power quality.
   - Faults that cluster on one program or setting point to process parameters.
5. **Change one thing at a time,** and log the date and start count when you change it. Otherwise any later clean run cannot be credited to one cause.
6. **Try to make the fault appear on demand** (our reasoning; no maker procedure was opened this run):
   - With power off and the machine locked out, flex the cable track by hand at the suspect position while watching continuity on a multimeter.
   - Jog repeatedly over the suspect position.
   - Run the suspect program warm and cold.
   - Fire near a known noise source.
   A fault you can trigger on demand can be fixed and proven in a few tries instead of hundreds of starts.
7. **When a swap is a fair test:**
   - The part is cheap and fast to swap.
   - You swap one part only.
   - You can trigger the fault on demand, or the baseline rate is high enough to prove the result within a reasonable number of starts (see the table below).
   - You keep the removed part, labeled, so you can swap it back to confirm.
   A swap is not a fair test when the fault is in a quiet spell, because any swap will look like a fix (C6).
8. **When to stop and call the maker:**
   - The fault needs measurements inside the power supply.
   - It survives the documented grounding checks (4.2).
   - Its rate is too low to prove a fix within your patience.
   - It involves safety interlocks.
   Bring the fault log; it is the most useful thing you can give a field service engineer.

**How many clean starts show the fix worked.** If the fix did nothing and the fault still occurs with probability p = 1/N per start, the chance of seeing n clean starts in a row is (1 − 1/N)^n. To be C confident (90/95/99%) that a clean run is not luck, require (1 − 1/N)^n ≤ 1 − C, which gives n ≥ ln(1 − C) / ln(1 − 1/N). Round up.

- ln(0.10) = −2.302585; ln(0.05) = −2.995732; ln(0.01) = −4.605170
- N = 20: ln(0.95) = −0.051293 → 2.302585/0.051293 = 44.89 → **45**; 2.995732/0.051293 = 58.40 → **59**; 4.605170/0.051293 = 89.78 → **90**
- N = 50: ln(0.98) = −0.020203 → 113.97 → **114**; 148.28 → **149**; 227.94 → **228**
- N = 200: ln(0.995) = −0.0050125 → 459.37 → **460**; 597.65 → **598**; 918.73 → **919**

| Fault rate before fix | 90% | 95% | 99% |
|---|---|---|---|
| 1 in 20 | 45 | 59 | 90 |
| 1 in 50 | 114 | 149 | 228 |
| 1 in 200 | 460 | 598 | 919 |

Check: 0.95^59 = e^(−3.026) = 0.0485, which is below 0.05, while 0.95^58 = 0.0510, which is above. The rule of thumb is n ≈ 2.3N (90%), 3N (95%) or 4.6N (99%). For contrast, 20 clean starts against a 1-in-20 fault happen 0.95^20 = 36% of the time even with no fix at all.

**Assumptions.**
- Starts are independent, and the fault rate is constant over time.
- N comes from your own log. If N rests on only two or three faults, it is uncertain; use the longer end of the plausible range.
- The confidence is the chance of a false "fixed" verdict. It is not the probability that the fix worked.

**When faults cluster** (heat, time of day, a program, a rail position, a nearby welder), starts are not independent, and the formula overstates your evidence. Worked example: say the fault occurs only on hot-afternoon starts, at 1 in 15, and those starts are 30% of the total, so the overall rate is about 1 in 50. You log 149 clean starts, but only 20 were hot-afternoon starts. The relevant chance of a clean run with no fix is (14/15)^20 = e^(20 × −0.06899) = 0.25, not 0.05. To reach 95% you need ln(0.05)/ln(14/15) = 43.4, so **44 clean hot-afternoon starts**. Two practical rules follow (our reasoning):
- Count only starts made under the fault's trigger conditions.
- Make the clean run longer than the longest fault-free stretch in the log before the fix, so you are not just sitting inside a quiet spell.

### 4.2 Grounding and electrical noise on CNC plasma tables (Priority 2)

**Hypertherm, FSB 805400 Rev 0 (November 2006)**. It separates three systems: safety/PE ground, DC cutting-current ground, and RFI/EMI grounding and shielding.\[2\]
- **Star point.** The cutting table is "the common, or star, EMI ground point," made from a copper bus bar on studs welded to the table.\[2\]
- **Gantry.** A bus bar sits on the gantry near the drive motor(s), with a separate wire from the far motor. The gantry bus runs to the table bus with AWG #4 (047031).\[2\]
- **Torch area.** The torch holder and breakaway connect to the lifter's stationary part with copper braid at least 12.7 mm (½ in) wide. The valve assembly grounds to the gantry bus.\[1\]\[2\]
- **Ignition/RHF console.** Mount it close to the torch, with its own wire to the table bus,\[2\] "even if it is bolted to the power supply."\[2\]
- **Torch-lead shield.** The braided shield connects at the ignition console and at the torch, and must be "electrically insulated from any metal and from any contact with the floor."\[2\]
- **Cable sizes.** EMI cables are AWG #6 (16 mm²) welding cable (047040). The PE link from the rod to the table bus is AWG #6 green/yellow (047121).\[2\]
- **Hardware.** Brass or copper only, except the steel studs welded to the table.\[2\]

**Hypertherm XPR PMP guide, "Grounding practices" (published 3 May 2025).** It keeps the same structure but raises the EMI and rod cables to a minimum of 4 AWG (21.2 mm²).\[1\] It adds a 10 AWG cable to the torch mounting sleeve. It gives a resistance target: "Ideally a ground should be zero ohms resistance," with under 1 ohm "satisfactory." It tells users to "Consult an electrician in your location."\[1\]

**Inconsistency to note (contested within Hypertherm).** The 2006 bulletin says the lifter and RHF EMI wires "must each run separately to the table ground bus." The current XPR text still says both things. The Hypertherm XPR300 Instruction Manual, "Grounding practices" (published 9 Nov 2025), says the EMI ground cables for the torch lifter and the RHF console "must each run separately to the table ground bus." The same page also says "A separate cable must run from the lifter to the gantry ground bus bar." So following the current XPR text does not settle the lifter route; ask the table builder. FlashCut, a CNC-control maker, settles it its own way in its April 2024 newsletter ("Tech Tip: Eliminating EMI Noise"): "the connection between the star ground and the lifter should be made directly instead of connecting the lifter to the gantry ground point and relying on its connection to the star ground." FlashCut also specifies "10 AWG or greater" from the star to machine parts, and motor-cable shields "connected at one end, preferably the controller side."

**ESAB / Thermal Dynamics.** Our subagent could not open an ESAB-hosted copy. A third-party (manualzz) copy of ESAB manual 0-5056 says:
- "Ideally, a properly installed ground rod will have a resistance of three ohms or less";
- "1/0 AWG (European 50 mm2) or greater, between the ground rod and the star ground point";
- "Do Not connect the work cable directly to the ground rod."
Other third-party copies reportedly add that the rod should ideally be within 0–3 m of the star, and that a second rod near the power supply "could be detrimental," though one may help if the supply is far away. Under Rule 9 / unofficial-copy policy we do not link these; verify them on manuals.esab.com before use. If confirmed, ESAB and Hypertherm disagree on the resistance target (3 ohms vs 1 ohm).

**Ground rods and the code.** NEC 250.54 allows auxiliary electrodes but says the earth "shall not be used as an effective ground-fault current path" (via Mike Holt, secondary; NFPA's free view needs a login and was not opened). Auxiliary rods are exempt from the 25-ohm rule.\[3\]\[20\] So a rod that meets the 1-ohm plasma noise target is a noise-control measure, not a safety ground. The equipment grounding conductor run with each supply circuit still does the fault clearing.\[21\]\[22\]

**Bonding vs isolation.** Hypertherm bonds everything, with "AC power, PE, and service grounds must be connected to all equipment."\[1\]\[2\] We found no maker document recommending isolating the table from the building ground. Forum advice to do so is a common mistake (section 7).

**Shields: which end.** For Hypertherm's arc-voltage divider output (Belden 1800F or equivalent, braided rather than foil), ground the shield at the power supply chassis only.\[1\] For all other analog, digital, serial and encoder signals, use twisted pairs in shielded cable with the shield (not the drain) bonded to metal connector housings at each end.\[2\] ESAB reportedly grounds the control cable shield only at the cutting-machine end;\[23\] this is unverified (see above).\[24\]\[25\]

**Power vs signal separation.** Bundle the positive, negative and pilot leads together. Keep torch, work and pilot leads at least 150 mm (6 in) from other cables. Use separate cable tracks for power and signal "If possible."\[2\]

**Ferrites and line filters.** No maker statement was found in the documents opened.

**Measuring with ordinary instruments** (our reasoning, except where cited):
- **Bond continuity.** Use a multimeter on its lowest ohms range with leads zeroed, power off and locked out. Measure from each cabinet and from the gantry bus to the table bus. Readings should be a small fraction of an ohm; anything that changes when you wiggle the connection is a finding.
- **Rod-to-earth resistance.** An ordinary multimeter cannot measure this. It needs a fall-of-potential or clamp-on ground tester. No source opened gives the method.
- **Check frequency.** Hypertherm's XPR schedule puts "Examine the ground connections" and "Examine the table-to-workpiece connection" under monthly tasks.\[1\]

### 4.3 Pilot arc and arc transfer faults (Priority 3)

**What was sourced.** Hypertherm's XPR component-replacement table (published 3 May 2025) lists arc-hour columns from 500 to 6,000. The column header reads "Number of arc hours in each year,"\[5\] which is ambiguous; we read the marks as recurring arc-hour points, and the receiving session should confirm that reading against 809490.

| Part | Marked at | Implied interval |
|---|---|---|
| Torch-rebuild kit with air filter (011110) and coolant filter (027005) | Every column | 500 arc hours\[5\] |
| Coolant, 6–12 US gal | Every column | 500 arc hours\[5\] |
| Electronics kit (pilot arc relay 003277, primary contactor, inrush contactor on XPR300, torch main body) | 1,000, 2,000, … | 1,000 arc hours\[5\] |
| Quick-disconnect receptacle; torch lead | 2,000, 4,000, 6,000 | 2,000 arc hours\[5\] |
| Bevel or robotic torch lead | Every 1,000 | 1,000 arc hours\[5\] |
| Coolant check valve, fans, coolant flow meter, gas lead, pilot arc lead, power distribution PCB, spark gap PCB | 3,000, 6,000 | 3,000 arc hours\[5\] |
| HF transformer (T1), I/O PCB, chopper | 6,000 | 6,000 arc hours\[5\] |
| 24 V and 48 V power sources, ohmic contact PCB and relay | 5,500 | —\[5\] |

The same guide lists "Examine the contactors" and "Examine the relays" as monthly tasks, and "Tasks for six-month intervals – coolant maintenance."\[1\]\[26\]

**How starting works, and the full list of causes and check order.** Not verified this run. The Hypertherm Powermax and HPR/XPR troubleshooting pages that list "arc does not transfer" causes (work clamp contact, torch-to-work distance, table grounding) appeared only as third-party snippets.\[27\]\[28\]\[29\] Only one item has a source we opened: the DC cutting-current path needs the positive lead "firmly connected" to the table bus and slats in good contact with the table and workpiece (FSB 805400).\[2\] Until the maker troubleshooting tables are opened, a sensible check order (our reasoning) runs from cheap and external to internal:
1. Consumables and their seating.
2. Gas pressure and flow at the console.
3. Work lead, table bus and slat contact.
4. Pierce height and program settings.
5. Lead and hose damage along the track.
6. Coolant level and condition.
7. Only then, with a qualified technician, the pilot arc relay contacts, spark gap and ignition board.

### 4.4 An upkeep plan for a small shop (Priority 4)

**Principles (sourced).**
- **Match the task to the failure pattern.** Use intervals where wear, fatigue or corrosion is the failure mode (NASA).\[4\] Use condition checks for "Equipment with random failure patterns" (DOE Table 5.5.1). Run to failure for "Small parts and equipment," "Non-critical equipment" and "Redundant systems" (DOE).\[10\]
- **Set inspection intervals so at least three checks fall inside the warning window** (NASA). Once a reading passes its alert limit, cut the interval to ⅓–¼ of what it was.\[4\]
- **Convert calendar intervals to the duty they assume.** Cincinnati's press brake intervals are "BASED ON ONE SHIFT."\[11\]\[13\] Hypertherm equates one shift to 500 arc hours a year.\[5\] Sullair uses hours "or once a year."\[12\]
  - At 2–4× the assumed hours, divide hour-driven calendar intervals by 2–4.
  - Keep calendar caps for aging-driven items: oil, coolant and compressor fluid.
  This conversion is our reasoning from these sources.
- **What to drop.** Age-based overhauls of complex assemblies with no wear-out evidence in your own log (NASA, >90% no adverse age relationship).\[4\] Keep anything the maker ties to safety or warranty.

**Sample plan.** Each line is sourced; items marked † were opened by the subagent.

| Machine | Task | Interval | Basis | Source |
|---|---|---|---|---|
| Plasma (XPR) | Examine contactors, relays, gas connections, ground connections, table-to-workpiece connection | Monthly | Calendar | Hypertherm XPR PMP (3 May 2025)\[1\]\[26\] |
| Plasma (XPR) | Coolant maintenance | 6 months; table also marks coolant at each 500 arc h | Calendar + arc h | same\[5\] |
| Plasma (XPR) | Torch rebuild kit + air and coolant filters | 500 arc h | Arc hours | same\[5\] |
| Plasma (XPR) | Electronics kit (relay, contactor, torch body) | 1,000 arc h | Arc hours | same\[5\] |
| Plasma (XPR) | Torch lead | 2,000 arc h | Arc hours | same\[5\] |
| Plasma (XPR) | Pilot arc lead, gas lead, fans, spark gap PCB | 3,000 arc h | Arc hours | same\[5\] |
| Press brake (Cincinnati Proform+) | Check hydraulic oil level | Daily | Calendar | EM-560 (N-06-14)†\[11\] |
| Press brake | Crack reservoir drain valve to remove moisture | Monthly | Calendar | same†\[11\] |
| Press brake | Lubricate clevis pins; flush ram guides | Monthly | Calendar | same†\[11\]\[19\] |
| Press brake | Backgage lubrication and cleaning | 200 h | Hours | same†\[11\]\[19\] |
| Press brake | Check machine level | 3 months | Calendar | same†\[11\] |
| Press brake | Replace air breather | ~2,000 h | Hours | same†\[11\] |
| Press brake | Replace pressure-line filter element | When indicated | Condition | same†\[11\] |
| Press brake | Drain and replace hydraulic oil (sooner if contaminated) | 1 year | Calendar + condition | same†\[11\]\[19\] |
| Screw compressor (Sullair LS90–110) | Change fluid filter after break-in | First 50 h | Hours | 02250231-030 R12 (30 May 2025)†\[12\] |
| Compressor | Replace fluid filter, take oil sample, check air filter | 2,000 h or 6 months | Hours/calendar | same†\[12\] |
| Compressor | Replace separator element | 8,000 h or 1 yr (or >10 psig drop) | Hours/condition | same†\[12\] |
| Compressor | Replace air filter | Controller indication or 1 yr | Condition/calendar | same†\[12\] |
| Compressor | Clean control line strainer | 12 months | Calendar | same†\[12\] |
| CNC mill (Haas VMC) | Maker schedule RD0080 | — | — | Not verified: haascnc.com blocked automated access. Open RD0080 manually.\[30\]\[31\] |

### 4.5 Spare parts (Priority 5)

**Sourced.** NASA notes that under purely reactive maintenance, when critical parts are missing, "a premium for expedited delivery must be paid."\[4\] That is why criticality and lead time drive shelf stock. Hypertherm's arc-hour schedule gives predictable wear items to stock ahead (electronics kit at 1,000 arc h, torch lead at 2,000 arc h).\[5\]

**Decision rule (our reasoning; no study found).**
1. Stock a part if (chance it fails within its lead time) × (downtime cost per day × lead-time days) exceeds its holding cost plus the risk of it expiring on the shelf.
2. Always stock cheap, predictable wear items in the maker's kits.
3. For expensive, long-lead parts, prefer a vendor exchange agreement over shelf stock.

**Not found this run:**
- shelf-life rules for elastomers, coolant, batteries or electrolytic capacitors;
- Fanuc, Siemens and Rockwell lifecycle and discontinuation notices;
- data on board repair vs exchange;
- controller backup procedures.
See section 9.

### 4.6–4.9 Standard questions

- **4.6 Records.** The smallest useful log is the one in 4.1, plus a start or arc-hour counter. Hypertherm supplies a "Maintenance log for cutting systems."\[5\] Software prices for under ten users and evidence on whether small shops keep using it: not covered.
- **4.7 Measures.** NASA uses OEE and MTTR as its framework and warns that MTBF "provides only the average age at which failure occurs, not the most likely age."\[4\] The origin of the 85% OEE target: not covered.
- **4.8 Condition checks.** NASA lists vibration, infrared thermography, ultrasonics, lubricant and wear-particle analysis, and electrical condition monitoring as PT&I tools. It reports "approximately 10,000 PT&I finds with average cost avoidance per find of $2,724" (1996–2000, NASA self-reported, not independently replicated).\[4\] Specific tools and prices for small shops: not covered.
- **4.9 Qualified-person work.** OSHA 1910.333 requires:
  - written procedures;
  - disconnecting all sources, where control-circuit devices alone are not enough;
  - releasing stored energy by discharging capacitors and shorting and grounding high-capacitance elements;
  - lock and tag;
  - verification by a qualified person using test equipment.
  Only qualified persons may work on parts that have not been de-energized.\[7\] Hypertherm warns that the power supply can shock "Even if the plasma power supply is turned OFF" while it is still connected, and limits cover-off work to a qualified technician.\[5\] Arc-flash rules (current NFPA 70E edition and its tables): not verified this run.

## 5. Tools and instruments

| Tool | Purpose | Current version or model | Price and date | License | Source |
|---|---|---|---|---|---|
| Spreadsheet fault log + pivot | Count faults by position, time, setting, part | Any | Not found | n/a | Method, 4.1 |
| Digital multimeter (low-ohm range) | Bond continuity, lead continuity while flexing | Any CAT III rated | Not found | n/a | Our reasoning |
| Ground resistance tester (fall-of-potential or clamp) | Rod-to-earth resistance vs 1-ohm target | Not researched | Not found | n/a | Target: Hypertherm XPR (2025) |
| Hypertherm 047031 cable | EMI and rod cables, 4 AWG (XPR)\[1\] | Part 047031 | Not found | Proprietary | Hypertherm XPR (2025) |
| Hypertherm 047121 cable | PE rod link, #6 green/yellow (FSB 2006)\[2\] | Part 047121 | Not found | Proprietary | FSB 805400 |
| Belden 1800F or equivalent | Arc-voltage signal, braided shield\[2\] | 1800F | Not found | Proprietary | FSB 805400 |
| Hypertherm XPR electronics kits | Relay + contactor + torch body | 428878/428879 (XPR170), 428641/428642 (XPR300), 10083902/10083903 (XPR460)\[5\] | Not found | Proprietary | Hypertherm XPR (2025) |

## 6. Changing in the next 12 months

- **NEC 2026 edition.** Adoption is under way. EnergyScape Renewables (3 Dec 2026) reports: "As of December 2026, nine states enforce it: Massachusetts, Maine, North Dakota, Wyoming, Colorado, Minnesota, Texas, Arkansas, and Oregon. Washington joins on December 31, 2026." Michigan, Iowa, Kentucky and Oklahoma have proposals in progress, and California is aiming for 1 January 2029. Section numbering around 250.4(A)(5) may change: an NFPA working-draft search result showed it split into lettered sub-items.\[32\] That draft was not opened. Re-check every NEC citation against your jurisdiction's adopted edition.
- **Hypertherm XPR PMP.** The online guide was republished 3 May 2025, and manual 809490 R3 exists (seen as a search result title; not opened). Revision changes from R2 were not compared.
- **NFPA 70E next edition.** Not verified.
- **Fanuc, Siemens and Rockwell end-of-support dates.** Not researched.

## 7. Common mistakes, including AI assistants'

1. **Calling the plasma work lead a "ground"** and bolting it to the ground rod. Hypertherm treats it as the DC cutting-current path, "the positive lead," to the table bus.\[2\] ESAB reportedly says not to connect it to the rod\[33\] (unverified, section 4.2).\[23\]\[34\]
2. **Treating a ground rod as a safety ground,** or applying the 25-ohm rule to it. Under NEC 250.54 an auxiliary rod has no Code safety role and cannot clear a fault (Mike Holt, secondary).\[3\]
3. **Isolating the table from building ground "to stop noise."** No maker document we opened says this. Hypertherm requires PE and service grounds on all equipment.\[1\]\[2\]
4. **Quoting "3–5× reactive cost" as DOE fact.** DOE's chapter 5 gives 12–18% and $18 vs $13/hp-yr.\[8\]\[9\]\[10\]
5. **Quoting "only 11%" or "89% random" as universal.** The 1982 Navy data had about 20% in wear-out patterns, and the Nowlan and Heap figures are 1960s airline components.\[4\]
6. **Applying one shield rule everywhere.** Hypertherm grounds the divider cable at one end and other signal shields at both ends via connector shells.\[2\]
7. **Declaring a fix after a short clean run.** 20 clean starts against a 1-in-20 fault happen 36% of the time with no fix (section 4.1).
8. **Mislabeling NASA's pattern letters.** NASA's lettering (A = wear-out, B = infant mortality) differs from the common Moubray lettering.\[4\] Quote percentages with the pattern described, not just the letter.
9. **Trusting a single maker document as consistent.** Hypertherm's own 2006 bulletin routes the lifter ground two ways.\[2\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| NASA RCM Guide (Sept 2008) | US federal government work; generally public domain in the US (it contains cited third-party material) | Yes | Yes | n/a | "NASA Reliability-Centered Maintenance Guide for Facilities and Collateral Equipment, Sept 2008" |
| DOE FEMP O&M Best Practices Guide Release 3.0, ch. 5 (Aug 2010) | Prepared for US DOE; reuse generally permitted; Piotrowski table is reprinted with permission of Pump-Zone.com\[10\] | Brief | Yes | n/a | "US DOE FEMP, O&M Best Practices Guide R3.0"; credit Piotrowski 2001 for the $/hp table |
| Hypertherm FSB 805400 Rev 0 (2006) | © Hypertherm, all rights reserved | Brief, with attribution (fair use) | Yes | No | "Hypertherm Field Service Bulletin 805400 Rev 0" |
| Hypertherm XPR PMP online guide (2025) | © 2018–2025 Hypertherm | Brief | Yes | No | "Hypertherm XPR Preventive Maintenance Program" |
| 29 CFR 1910.333 (govinfo, 7-1-25 ed.) | US government, public domain | Yes | Yes | n/a | "29 CFR 1910.333" |
| Mike Holt, 2023 NEC 250.54 excerpt (secondary) | © Mike Holt Enterprises | Brief | Yes | No | "Mike Holt Enterprises, Understanding 2023 NEC, 250.54" |
| igus TechTalk: 6 Common Cable Failure Modes | © igus | Brief | Yes | No | "igus Inc., TechTalk" |
| Cincinnati EM-560 (N-06-14) | © 2013 Cincinnati Inc. | Brief | Yes | No | "Cincinnati Inc. EM-560" |
| Sullair 02250231-030 R12 (2025) | © Sullair | Brief | Yes | No | "Sullair User Manual 02250231-030 R12" |

## 9. Not found, contested, not covered

**Contested**
- Lifter ground route: to the table bus or to the gantry bus. Hypertherm says both, in the 2006 bulletin and again in the XPR300 Instruction Manual (9 Nov 2025). FlashCut (April 2024 newsletter) says to wire the lifter directly to the star.
- Acceptable ground resistance: under 1 ohm (Hypertherm) vs under 3 ohms (ESAB, unverified copies).\[24\]\[34\]\[35\]\[36\]
- A second ground rod at the power supply: "detrimental" vs "may help" (ESAB, unverified copies).\[23\]\[34\]\[37\]

**Not found / not opened**
- Khan et al. 2014 No-Fault-Found reviews: the Cranfield host blocked automated access.\[38\]\[39\]
- The Nowlan & Heap original (DTIC ADA066579): not opened; percentages taken from NASA's reproduction.
- Original Bromberg 1973 and US Navy 1982 reports.
- A controlled study of logging vs part swapping.
- Haas RD0080: blocked.
- ESAB official grounding text.
- Hypertherm troubleshooting tables for no-transfer.
- Maker statements on ferrites and filters.
- Published service life for contactors outside Hypertherm.
- The "corkscrew" diagnostic rule tying rail-position clusters to cables.

**Not covered**
- Controller and drive obsolescence and backups (Q5 part).
- CMMS prices and adoption (Q6).
- Origin of the 85% OEE target (Q7).
- Condition-monitoring costs and evidence (Q8).
- NFPA 70E arc-flash tables (Q9).
- Kjellberg, Lincoln, Koike, Messer, Mazak, Siemens, Fanuc and Rockwell documents.

## Sources

1. [Grounding practices](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/iap1699399529180.html)
2. [Recommended Grounding and Shielding Practices Field Service Bulletin 805400 –](https://www.hypertherm.com/Download?fileId=HYP103900&zip=False)
3. <https://www.mikeholt.com/files/PDF/23_BG_250.54.pdf>
4. <https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf>
5. [Component-replacement schedule and its significance](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/jaa1695735143553.html)
6. [Stumped by the Code? Grounding, Conduits, Overcurrent Protection & More](https://www.ecmweb.com/national-electrical-code/qa/article/20896528/stumped-by-the-code-grounding-conduits-overcurrent-protection-more)
7. <https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol5/pdf/CFR-2025-title29-vol5-sec1910-333.pdf>
8. [Fleet Maintenance: Preventive vs. Reactive for Rental Fleets](https://www.rentworksplus.com/blog/fleet-maintenance-preventive-vs-reactive)
9. [Operations & Maintenance Best Practices Guide: Release 3.0](https://www.energy.gov/sites/prod/files/2020/04/f74/omguide_complete_w-eo-disclaimer.pdf)
10. [Operations & Maintenance Best Practices Guide: Release 3.0](https://www1.eere.energy.gov/femp/pdfs/om_5.pdf)
11. <https://wwwassets.e-ci.com/PDF/Preinstallation/Press-Brakes/em-560-n-06-14-osmm-90-350-proform-plus.pdf>
12. [LS90-110\_User\_02250231-030(r02)\_en-US.book](<https://www.sullair.com/sites/default/files/support/products/manuals/02250231-030(r12).pdf>)
13. [OPERATION, MAINTENANCE AND SAFETY MANUAL FOR @D\~@D\~IN!I\~ifD CB HYDRAULIC PRESS](https://www.exfactory.com/Literature/CINCIN/CB-PDFa.pdf)
14. <https://www.igus.com/_wpck/pdf/US_en/TechTalk-6-Common-Cable-Failure-Modes.pdf>
15. [Nowlan & Heap 1978, Reliability-Centered Maintenance - Summary](https://reliabilityfactory.com/resources/nowlan-heap-rcm-1978.html)
16. [Reactive Maintenance Costs 3 to 5x More: Tracing the DOE Claim](https://reliamag.com/topics/guides/reactive-maintenance-cost-multiplier)
17. [Reactive vs Planned Maintenance: What Running on Breakdowns Really Costs a Building](https://mybos.com/blogs/maintenance-operations/reactive-vs-planned-maintenance)
18. [No Fault Found events in maintenance engineering Part 1: Current trends, implications and organizational practices - Samir Khan](https://drsamirkhan.github.io/tkhan.github.io/publication/2009-10-01-paper-title-number-8)
19. [link to a document-sharing site removed]
20. [2018 International Solar Energy Provisions (ISEP) - 250.54 Auxiliary Grounding Electrodes.](https://codes.iccsafe.org/s/ISEP2018/national-electrical-code-nec-solar-provisions/ISEP2018-NEC-Sec250.54)
21. [Earth Does Not Equal Ground - Electrical Contractor Magazine](https://www.ecmag.com/magazine/articles/article-detail/codes-standards-earth-does-not-equal-ground)
22. [Mike Holt Enterprises • www.MikeHolt.com • 888.NEC.CODE (632.2633)](https://www.mikeholt.com/instructor2/img/product/pdf/17NCT2-1475-sample.pdf)
23. [link to a document-sharing site removed]
24. [link to a document-sharing site removed]
25. [link to a document-sharing site removed]
26. [Examine the relays](https://xnet.hypertherm.com/docs/en/XPR_PMP_Guide/nzr1695735143678.html)
27. [link to a document-sharing site removed]
28. [link to a document-sharing site removed]
29. [link to a document-sharing site removed]
30. [VMC Maintenance Schedule - RD0080](https://haascnc.com/service/troubleshooting-and-how-to/reference-documents/vmc-maintenance-schedule.html)
31. [Preventive Maintenance Schedule for CNC Machines](https://blog.availzye-machinist-pro.com/blog/preventive-maintenance-schedule)
32. [WORKING DRAFT OF NEC CODE-MAKING PANEL 5 MEETING OUTPUT](https://docinfofiles.nfpa.org/files/AboutTheCodes/70/70_A2025_NEC_P05_SD_PrelimSR.pdf)
33. [link to a document-sharing site removed]
34. [link to a document-sharing site removed]
35. [link to a document-sharing site removed]
36. [link to a document-sharing site removed]
37. [link to a document-sharing site removed]
38. [No Fault Found Events in Maintenance Engineering Part 2: Root Causes, Technical](https://dspace.lib.cranfield.ac.uk/server/api/core/bitstreams/5825742b-c494-4995-9e05-cec8c6f03202/content)
39. [No Fault Found events in maintenance engineering Part 1: current trends, implications and organizational practices](https://dspace.lib.cranfield.ac.uk/items/63729d66-65f8-446a-98d7-9c84c4c1e5ec)
