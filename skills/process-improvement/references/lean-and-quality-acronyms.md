# Lean and quality acronyms compared

Read this for telling apart lean, Six Sigma and quality names: PDCA, DMAIC and 8D; kaizen and
kaikaku; kanban, CONWIP, POLCA and drum-buffer-rope; waste words; work instructions and standard
work; Cp to Ppk and Cmk; yield, DPMO and PPM; FMEA and root cause tools; and goals.

`value-stream-mapping` and `six-sigma-and-variation` say how to do the work, and
`time-and-uptime-terms` compares times and machine measures. Each term's full entry is in the
glossary that `manufacturing-terms` looks up. It builds on `improvement-programs`, which compares
the programs side by side, and `workplace-and-flow-tools`, which has a table of the tools. The
worked numbers are made up.

## Rules

1. **Start from the trouble, not the name.** Find it in a table's last column.
2. **Spell a term out the first time.** Many letters here have two meanings.
3. **Use one name for one thing** in your own papers, and stay with it.
4. **Pick the lightest tool that fits.**

### Tables kept elsewhere

- **Which program:** TPS, lean, Six Sigma, the theory of constraints, TPM, TQM, QRM and ISO 9001 are
  side by side in `improvement-programs`. ISO 9001 is a standard a quality system can be certified
  to; Baldrige and Shingo are awards that look at the whole organization.
- **Which tool:** 5S, andon, jidoka, poka-yoke, SMED, kanban and CONWIP are in
  `workplace-and-flow-tools`.
- **Which map:** SIPOC, swimlane, spaghetti and value stream maps are in `value-stream-mapping`. A
  process flow diagram in automotive quality is a set document that feeds the FMEA and control plan,
  so use its full name.

### Step lists: PDCA, PDSA, SDCA, DMAIC, DMADV, 8D

| Term | In one line | Use it when |
| --- | --- | --- |
| PDCA | Plan, do, check, act | Everyday improvement |
| PDSA | The same, but predict first, then compare what happened (fact `lqa-study`) | You're testing an idea |
| SDCA | Standardize, do, check, act | Holding a gain |
| DMAIC | Define, measure, analyze, improve, control | The cause isn't known and there's data |
| DMADV | Define, measure, analyze, design, verify | There's no process yet, or it's past saving |
| 8D | Eight steps, with containment early | A customer got bad parts |

They're the same cycle at different weights. Pick the lightest that fits. An A3 is one sheet of
paper that tells the story, not a method, so it can hold any of them.

### Small steps and big ones

**Kaizen** is everyone improving their own work, all the time. A **kaizen event** is a team changing
one process in a few days; many shops say kaizen and mean this. **Kaikaku** is a large redesign done
at once, for when small steps have run out. **Business process reengineering** starts a process
again from a blank sheet. **Hoshin kanri** picks the few big goals; kaikaku and kaizen are ways to
reach them.

### What lets a new job start

- **Kanban:** someone used that part. It suits parts used steadily, not one-offs.
- **CONWIP,** constant work in process: any job left the system.
- **POLCA:** the job's release date has come and the next cell has room (fact `lqa-polca`).
- **Drum-buffer-rope:** the constraint will soon need it.
- **MRP,** material requirements planning: the plan says so.

The first four limit work in process; MRP doesn't, so most writers call it push. A shop can use MRP
to buy and CONWIP to release.

### Waste: muda, mura, muri and the value-added words

| Term | In one line | Ask |
| --- | --- | --- |
| Muda | Waste | Would the customer miss it? |
| Mura | Unevenness | Why is Friday worse than Monday? |
| Muri | Overload of a person or machine | Could you do this all day? |
| Value-added | It changes the product as the customer wants, right the first time | Would they pay for it? |
| Business value-added | They wouldn't pay, but the business needs it now | Who relies on it? |
| Non-value-added | Neither | How do we stop? |

Uneven work and overload cause much of the waste, so fix those first. The labels judge a step, never
a person. Moving, waiting, checking and rework are non-value-added even when they're charged to the
job.

### Written ways of working

| Term | Answers | Use it when |
| --- | --- | --- |
| Procedure (SOP) | Who does what, and when | Several people or departments |
| Work instruction | How to do this task | One task at one station |
| Standard work | The best known sequence, with its pace and stock | Repeating work paced to demand |
| Standard time | How long it should take | Planning and cost |
| Job breakdown sheet | Steps, key points and reasons | Teaching someone |

Standard work says how; a time standard says how long. In car making, SOP is also start of
production.

### Names easily mixed up

- **6S and 6σ:** 6S is 5S with safety added; 6σ is Six Sigma.
- **5C and 5S:** 5C is 5S in other English words. You meet it in someone else's text (fact
  `lqa-five`).
- **Poka-yoke, jidoka and andon** work in that order: the mistake can't be made, the machine or
  person stops at the first sign of trouble (fact `lqa-jidoka`), a light calls someone.
- **Jidoka and automation:** they sound alike in Japanese, but jidoka is written with the sign for
  "person" added.
- **Lean and just-in-time:** just-in-time is one part of lean, the timing of parts and work.

### Can the process hold the tolerance?

| Term | In one line | Use it when |
| --- | --- | --- |
| Cp | Tolerance over process spread, short term | Could it fit if centered? |
| Cpk | The same, but counts being off center | Does it fit now? |
| Pp and Ppk | The same two, with all the variation (fact `lqa-ppk`) | What the customer gets |
| Cm and Cmk | Cp and Cpk on one machine, over a short run (fact `lqa-cm`) | Accepting a machine |
| Cpm | Also charges for missing the target | The middle matters, not only the limits |
| Sigma level | Standard deviations from the mean to the nearest limit | Talking to Six Sigma people |

Guides differ on which pair a new job needs, so use your customer's. Check first that the process is
stable and roughly normal; otherwise Cp and Cpk mean nothing, and Ppk describes only what was made.
Without the 1.5 shift, sigma level is three times Cpk; `six-sigma-and-variation` explains the shift.
Control limits come from the process and specification limits from the customer; never swap them.

### Counting defects: yield, DPU, DPMO and PPM

| Term | Counts | Use it when |
| --- | --- | --- |
| First-pass yield | Good units, no rework, through one step | Watching a step |
| Rolled throughput yield | The yields of all steps multiplied (fact `lqa-roll`) | Seeing the whole route |
| PPM | Bad units in a million | Supplier scorecards |
| DPU | Defects for each unit | Units with several defects |
| DPMO | Defects in a million chances | Comparing unlike products |

Five steps at 95% each roll to 77%, so nearly one piece in four gets reworked or scrapped somewhere.
Say 500 units have 4 chances each and you find 30 defects on 25 units: DPU is 0.06, DPMO is 15,000
and PPM is 50,000. One batch, three numbers (fact `lqa-dpmo`). Listing more chances makes DPMO look
better and helps nobody.

### Finding causes: FMEA, fault tree, five whys and fishbone

| Tool | Starts from | Use it when |
| --- | --- | --- |
| FMEA, failure mode and effects analysis | Each part or step: how could it fail? | Before anything goes wrong |
| FMECA | The same, ranked by how likely and how serious | Machines and safety |
| Fault tree | One bad event, worked down to its causes | Accidents, and several causes together |
| Fishbone | A blank page: what could cause it? | The team has many ideas |
| Five whys | One known problem, asked down | A single chain of cause |
| Is and is-not | Where it happens and where it doesn't | It comes and goes |

Root cause analysis is the name for the whole job, not one of the tools. A fishbone gives guesses;
only a test shows which one is true. Five whys goes wrong when there are two causes.

### Goals and measures: KPI, OKR, MBO and scorecard

| Term | In one line | Use it when |
| --- | --- | --- |
| KPI, key performance indicator | A measure of how the business runs | Every day or week |
| OKR, objectives and key results | A goal with a few numbers, set afresh each quarter or year | Pushing a change |
| MBO, management by objectives | Goals set with each manager, who is judged by the result (fact `lqa-mbo`) | Reading older plans |
| Balanced scorecard | Measures in four views, not money alone | Money figures alone are steering the firm |

MBO agrees the number; hoshin kanri also agrees how it'll be reached. A leading measure can still be
acted on; a lagging one tells you how it went. A daily board usually runs safety, quality, delivery,
cost (SQDC), in that order.

### Going to look: audits and gemba walks

| Term | In one line | Use it when |
| --- | --- | --- |
| Layered process audit | Each level of management checks a few key steps, often (fact `lqa-layer`) | A step keeps slipping |
| Internal audit | A planned check against ISO 9001 or a procedure | The quality system needs proof |
| Leader standard work | A manager's own list of checks, walks and meetings | The checks keep getting skipped |

A gemba walk is a planned visit to see how things really are. One that turns into fault-finding ends
the honest answers.

### Letters with more than one meaning

| Letters | Can mean | Do this |
| --- | --- | --- |
| JIT | Just-in-time; job instruction training in TWI books | Spell out the second |
| SOP | Standard operating procedure; start of production | Spell out the second |
| VOC | Voice of the customer; volatile organic compound | Watch it near a paint line |
| ABC | ABC analysis of stock; activity-based costing | Spell out the second |
| TWI | Training Within Industry; The Welding Institute | Always say in a weld shop |
| OpEx | Operational excellence; operating expense | Spell it out near money |
| 3P | Production preparation process; third party | Spell it out |
| PFD | Process flow diagram; personal, fatigue and delay allowance | Spell it out |
| PPM | Parts per million; planned preventive maintenance | Spell out the second |
| CI | Continuous improvement; confidence interval | Spell it out |
| VA | Value-added; value analysis; vibration analysis | Spell it out |

## Mistakes

- **Comparing PPM with DPMO.** One counts bad units, the other chances.
- **Quoting Cpk from a process nobody has shown to be steady.**
- **Doing an FMEA after the failure** and calling it root cause analysis.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Capability | A customer report with an unexplained Cpk, Ppk or sigma level | GAP | Say which, and the data behind it |
| Containment | An 8D with no containment step | GAP | Sort or hold the suspect parts first |
| Limits | Specification limits drawn on a control chart as its limits | GAP | Work the limits out from the data |
| Defect counts | PPM compared with DPMO | GAP | Go back to the counts and work out one measure for both |
| Letters | One set of letters used for two things in a procedure | GAP | Spell both out |
| Program | A name on the wall with no problem it's fixing | DRIFT | Name the problem, or take it down |

## Why

### Sort by the trouble, not the program

**The advice.** Look down the last column for what hurts, then read across.

**The reason.** The programs share most of their tools under different names, so a name tells you
where a tool came from, not when to use it.

**What others do and why.** Large firms pick one program for everyone, so that people can move
between plants and still talk.

**What it costs.** No banner, and no belts to show a customer.

**When to choose differently.** A customer's contract names the method: use theirs, by its name.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `lqa-study` | Deming chose study over check | [Wikipedia](https://en.wikipedia.org/wiki/PDCA) | "Deming preferred plan, do, study, act" | 2026-12-30 | 2027-12-30 |
| `lqa-jidoka` | Jidoka stops on trouble | [Toyota](https://global.toyota/en/company/vision-and-philosophy/production-system/) | "stopping immediately when abnormalities are detected" | 2026-12-30 | 2028-12-30 |
| `lqa-ppk` | Pp and Ppk use all the variation | [Statistics guide](https://analyse-it.com/docs/user-guide/process-capability) | "includes both within-subgroup and between-subgroup variation" | 2026-12-30 | 2027-12-30 |
| `lqa-cm` | Machine capability has its own two limits | [Hilti](https://www.hilti.co.za/content/dam/documents/Media-Release/supplier_documents/en/Infomation%20Hilti%20Guideline%20Quality%20Capability%20Stat.pdf) | "Cm(LIMIT) ≥ 1.67 ≥ 2.00 Cmk(LIMIT) ≥ 1.33 ≥ 1.67" (table) | 2026-12-30 | 2027-12-30 |
| `lqa-roll` | Rolled yield is a product | [Wikipedia](https://en.wikipedia.org/wiki/Rolled_throughput_yield) | "It is the product of yields for each process step" | 2026-12-30 | 2027-12-30 |
| `lqa-dpmo` | DPMO and PPM differ | [Wikipedia](https://en.wikipedia.org/wiki/Defects_per_million_opportunities) | "DPMO differs from reporting defective parts per million (PPM)" | 2026-12-30 | 2027-12-30 |
| `lqa-polca` | POLCA waits for a date too | [allaboutlean](https://www.allaboutlean.com/what-is-polca/) | "the order release date for this product on M2 has passed" | 2026-12-30 | 2027-12-30 |
| `lqa-five` | 5C is 5S reworded | [allaboutlean](https://www.allaboutlean.com/lean-glossary/) | "Not so common English translation of 5 S" | 2026-12-30 | 2027-12-30 |
| `lqa-mbo` | MBO goals are agreed | [Wikipedia](https://en.wikipedia.org/wiki/Management_by_objectives) | "the superior and subordinate jointly identify common goals" | 2026-12-30 | 2027-12-30 |
| `lqa-layer` | Layers of management audit | [Nexteer](https://www.nexteer.com/wp-content/uploads/layered_audit.pdf) | "performed by various levels (layers) of management" | 2026-12-30 | 2027-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| [NIST on capability](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm), [EPA on kaizen](https://www.epa.gov/sustainability/lean-thinking-and-methods-kaizen), [PNNL](https://www.pnnl.gov/projects/om-best-practices/applying-key-performance-indicators) | Cp to Cpm, events, indicators | US government work |
| [Connecticut](https://portal.ct.gov/-/media/OPM/WhatisLeanpdf.pdf?la=en) | Value-added words | Cited |
| Roser's allaboutlean: glossary, POLCA, [three wastes](https://www.allaboutlean.com/muda-mura-muri/), [hoshin](https://www.allaboutlean.com/hoshin-kanri-1/) | Lean words | Cited |
| Wikipedia: [constraints](https://en.wikipedia.org/wiki/Theory_of_constraints), [A3](https://en.wikipedia.org/wiki/A3_problem_solving), [root cause](https://en.wikipedia.org/wiki/Root_cause_analysis), [fault trees](https://en.wikipedia.org/wiki/Fault_tree_analysis), [FMECA](https://en.wikipedia.org/wiki/Failure_mode,_effects,_and_criticality_analysis) | Step lists, cause tools | CC BY-SA; our words |
| Toyota, Hilti, Nexteer, analyse-it | Jidoka, capability, audits | Cited |

**Not read:** AIAG's manuals on FMEA, 8D and layered audits, and ISO 9001, all paid. "Pick the
lightest" is judgment. No licensed expert has reviewed this.
