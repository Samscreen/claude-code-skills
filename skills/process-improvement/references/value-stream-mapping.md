# Value stream and process mapping

Read this for value stream maps, process charts, swimlanes, SIPOC, spaghetti diagrams, value-added
time, the eight wastes, the lead-time ladder, takt on a map, process cycle efficiency, mapping a
job shop or an office, and what a mapping procedure needs.

`improvement-programs` picks the problem and runs the project, and `workplace-and-flow-tools` holds
the fixes. `time-study` times the steps, `uptime-and-downtime` the machines, and `studying-work`
shows how to watch without distorting. `overrides-and-slack` explains the queue at a busy machine.
It builds on `work-methods-and-layout` for takt, Little's law, bottlenecks and layout.

## Rules

### The basics

- **A value stream** is every step, in shop and office, from a customer's request to their paid
  delivery.
- **Lead time** is the calendar time through it. **Touch time** is when someone or something works
  on the job. **Cycle time** has several meanings, so write yours on the map.
- **Value-added** work passes three tests: it changes the thing or the information (fact
  `vsm-value`), it's done right the first time, and the customer wants it.
- **Needed but not value-added** can't be dropped yet, such as payroll, a code inspection or a
  setup (fact `vsm-needed`). Shrink the waiting around it, never a check that law, code, a contract
  or safety needs.
- **Waste** is the rest. Label the *work*, never the *person*: "your job is waste" ends the
  project.

Unevenness (*mura*) and overload (*muri*) come first: waste (*muda*) is what they leave behind
(fact `vsm-mura`). A week that ships everything on Friday creates its own waiting and rework.

| Waste | In a fabrication shop | In the office |
|---|---|---|
| Defects | A bracket bent the wrong way | An order entered with the wrong revision |
| Overproduction | Cutting 60 to "fill the sheet" when 40 sold | Reports nobody opens |
| Waiting | A cart in front of the brake | A quote waiting for one answer |
| Talent unused | A welder's fix nobody asked for | Skilled people retyping |
| Transport | Parts crossing the building twice | Files passed around by email |
| Inventory | Welded frames short of one part | Approved drawings not released |
| Motion | Walking for a die | Searching folders |
| Extra processing | Grinding a face nobody sees | Three approvals for one signature |

All but "talent" are Toyota's list. It doesn't rank.

### Which map

| Map | Use it for | Not for |
|---|---|---|
| SIPOC: suppliers, inputs, process, outputs, customers | Agreeing on the edges, in 20 minutes | Finding delay |
| Process chart: operation, move, inspect, wait, store | One part or one form, step by step | Many products at once |
| Swimlane | Handoffs between people or departments | Shop queues |
| Spaghetti diagram: the path walked, on a floor plan | Walking and moves | Waiting |
| Value stream map | Delay and information flow for one product family | A shop drawn as one line |
| Product-by-machine table | Sorting many parts into families | Delay |
| Value network map | Parts with different routes that meet at assembly | A first map |
| Traveler with time stamps | Real waits, job by job | Finding why |
| Flowchart, or BPMN for software | Decisions and exceptions | Time |
| Service blueprint | What the customer sees and what's behind it | Shop work |
| Turtle diagram | An auditor's one-page summary | Improvement |

### Drawing one

1. **Pick one family:** parts that share most steps after the first. In a shop with many products,
   sort the last year's jobs by route, and take the family that's late or costly.
2. **Set the edges and the question.** "Why do repeat brackets take nine days?"
3. **Walk it, from shipping backward,** with a pencil. Draw what happened to real jobs, not what
   the routing says.
4. **At each step note** touch time per piece, setup, lot, who, how much waits in front, and how
   often what arrives is complete and right (fact `vsm-ca`), at the customer too.
5. **Follow three to five jobs with time stamps.** The queue you see today may be a freak.
6. **Draw how each step learns what to do next.** Lists, emails and shouting are part of the map.
7. **Put the ladder below:** waits on the upper line, touch time on the lower, then add up.
8. **Draw the future map with a date three months out,** two or three changes and owners. Ask in
   order: what does the customer need, and when? What makes jobs arrive incomplete? Which steps can
   join? Where they can't, how much may wait? Which one step gets the schedule? How much is
   released at a time? Which changeover or stop comes first?

**The ladder follows the longest path.** If plate and bought parts arrive side by side, add only
the slower branch.

**Takt belongs on it only for a family with steady demand.** For the rest, compare each step's
weekly load, setups included, with its hours.

**In the office** the job is a quote, order or drawing, and its stock is the inbox. Count what's
waiting. Percent complete and accurate usually says more than minutes.

**Try first:** time-stamped travelers on ten jobs, with a promise that nobody is graded on them.

### Filled-in example (made up)

A repeat bracket, 40 to a lot, on an 8-hour day.

| Step | Wait before, days | Touch, minutes a piece | Setup, minutes | Arrives complete and right |
|---|---|---|---|---|
| Order entry | 1.0 | 0 | 0 | 85% |
| Engineering release | 3.0 | 0 | 0 | 80% |
| Laser | 1.0 | 1 | 15 | 95% |
| Brake | 2.0 | 2 | 40 | 70% |
| Weld | 1.5 | 3 | 20 | 90% |
| **Total** | **8.5** | **6, or 240 for the lot** | **75** | **41% clean as far as weld** |

Office work and setups sit inside the wait days. Lead time is 8.5 + 0.5 = 9 working days, or 4,320
working minutes.

- **Process cycle efficiency** is value-added time over lead time. One piece's work gives 6 ÷ 4,320
  = 0.14%. The whole lot's gives 240 ÷ 4,320 = 5.6%. Nothing changed but the basis, so **say which
  you used, and whether days are 8 or 24 hours.** Never compare yours with someone else's.
- **Where the days are:** engineering, then the brake.
- **Is the brake short of time?** This family's eight lots a week take 8 × (80 + 40) = 960 minutes,
  of 2,100 (40 hours less breaks and small stops): 46%. Add every other job on the brake before you
  answer. If there's room, look at what arrives wrong (30%) and at the order jobs run in.
- **Future map:** a one-page checklist before release, and no more than two lots waiting at the
  brake. At 1.6 lots a day, two are 2 ÷ 1.6 = 1.25 days. Aim: engineering 1.5 days, brake 1, lead
  time 6.5. Hold the rest before release, not in another pile, and count that wait too.
- **Blanks on the rack:** 480, with 8 × 40 ÷ 5 = 64 brackets shipped a day at 90% good, is 480 ÷
  (64 ÷ 0.9) = 6.75 days of supply.

```python
from math import isclose, prod

steps = {"entry": (1.0, 0, .85), "release": (3.0, 0, .80), "laser": (1.0, 1, .95),
         "brake": (2.0, 2, .70), "weld": (1.5, 3, .90)}
LOT, DAY = 40, 480
piece = sum(touch for _, touch, _ in steps.values())
lead = sum(wait for wait, _, _ in steps.values()) * DAY + piece * LOT
clean = prod(right for _, _, right in steps.values())
assert lead == 9 * DAY and isclose(piece * LOT / lead, 1 / 18)
assert round(100 * piece / lead, 2) == 0.14 and round(clean, 2) == 0.41
lots_a_day = 8 / 5                          # brake load, queue cap, days of supply
assert 8 * (steps["brake"][1] * LOT + 40) == 960 and round(100 * 960 / 2100) == 46
assert 2 / lots_a_day == 1.25 and isclose(480 / (lots_a_day * LOT / 0.9), 6.75)

clock = 0                                   # second way: walk one lot through
for wait, touch, _ in steps.values():
    clock += wait * DAY
    for _ in range(LOT):
        clock += touch
assert clock == lead
def ladder(step, needs, days):              # branches: the slowest one counts
    return days[step] + max((ladder(n, needs, days) for n in needs.get(step, [])), default=0)

days = {"plate": 4, "bought": 7, "weld": 3}
assert ladder("weld", {"weld": ["plate", "bought"]}, days) == 10    # not 14
```

### Famous claims, traced

- **"95% of the time a part is waiting."** The earliest source found is a study by Merchant, which
  his co-authored paper doesn't describe: parts were on a machine tool 5% of the time (fact
  `vsm-five`) and being cut for 30% of that (fact `vsm-cut`), or 1.5% in all. It isn't a law.
  Measure yours.
- **The cola can** that takes hours to make and "319 days" to arrive comes from Womack and Jones's
  *Lean Thinking*. The figure wasn't checked in the book.
- **Aircraft parts,** benchmarked in 1996, spent most of their time in storage (fact
  `vsm-storage`).
- **"40% of engineering effort is pure waste"** is the opinion of people in workshops (fact
  `vsm-office`), not a measurement.
- **"World class is 25% efficiency"** goes back to one 2002 book's table by trade (fact
  `vsm-worldclass`). No study was found behind it.
- **"Mapping fails in a job shop"** is one expert's strong view (fact `vsm-jobshop`). A map shows
  one route. Map one family, or the office steps all jobs share, and it holds up.

### What a procedure on this needs

`work-instructions` covers how to write one.

| Procedure | Purpose and roles | Steps in order | Record | Limits and safety | Checked by | Fails when |
|---|---|---|---|---|---|---|
| Value stream map | Find where the days go. An owner with authority over the whole stream, a mapper, and someone from each step | Steps 1 to 8 under *Drawing one*; the owner approves the plan | Current map, future map, plan with owners and dates. All dated, with the lot size and units | Walk in aisles, with the area's protective gear. Nobody opens a guard to time a step | Lead time of the next ten stamped jobs | Drawn in a meeting room, never redrawn |
| Process map or swimlane | Show who hands what to whom. The process owner, with the people who do it | Name start and end; list steps from the last real case; add decisions; mark waits and returns; have the doers correct it; approve | One page, version and owner | Show where a check is required by law, code or contract, so nobody trims it | Follow one live case with it | It shows the policy, not the practice |
| Job stamps | Real waits. Everyone who receives, starts or finishes a job writes the time | Sheet on the traveler; at each step write date and time arrived, started and finished; mark nights and weekends; collect; wait is started less arrived; plot by step | The sheets, kept until the next map | States that it times jobs, not people, and who sees it | Share of stamps filled in | Someone gets disciplined over one |
| Walk map | Cut walking. The operator agrees, a helper draws | Floor plan to scale; three or more full cycles, and more than one person if they differ; count trips and feet; draw the new layout; **have it checked before anything moves**; qualified people disconnect, lift, reconnect and test; run it; redraw | Two drawings, feet before and after, who checked | Watch from outside truck lanes. The check covers exits, electrical panel space, aisles, guards, floor load, crane reach and air, gas and power lines | The same count, a month later | It maps one lucky cycle |

**Before and after,** keep four measures: lead time (middle and worst of ten), jobs waiting,
percent clean all the way, and share on time.

### Second checks

- Jobs in the shop ÷ jobs finished a day should be close to the ladder's shop days.
- Add touch time over all jobs in a week. It can't exceed the hours worked.

## Mistakes


- **Speeding up a 2-minute step** when the days are in front of it.
- **Cutting a check because it's "waste"** without asking what it catches.
- **Stopping at the current map.**

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A step removed | A legal, code or safety check called waste | BLOCKER | Stop, restore it, recheck what shipped |
| Efficiency figure | No basis, piece or lot | GAP | State it, or drop it |
| Data | Taken from routings | GAP | Stamp real jobs |
| Future map | No owner or date | GAP | Assign both |
| Map on the wall | Over a year old | DRIFT | Redraw or remove |

## Why

### Follow the wait, not the work

**The advice.** Attack the longest waits first. **The reason.** Touch time is a sliver of lead
time. **What others do and why.** Time every operation, because it's easy to see and cost. **What
it costs.** Queues cross departments, so nobody owns them. **When to choose differently.** At the
bottleneck, minutes of touch time are output.

### Draw one family, by hand

**The advice.** A pencil, one family, one day. **The reason.** The walk teaches more than the
drawing. **What others do and why.** Buy software, so it's neat and shared. **What it costs.**
Someone redraws it to share. **When to choose differently.** A controlled procedure needs a clean
copy.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `vsm-value` | First test of value | [MIT 16.660J](https://ocw.mit.edu/courses/16-660j-introduction-to-lean-six-sigma-methods-january-iap-2012/89cdaf42eb4efcf246b03fed7c7018cd_MIT16_660JIAP12_1-3part1.pdf) | "Transforms or shapes material or information or people" | 2026-12-29 | 2028-12-29 |
| `vsm-needed` | Needed, not value-added | [MIT 16.660J](https://ocw.mit.edu/courses/16-660j-introduction-to-lean-six-sigma-methods-january-iap-2012/89cdaf42eb4efcf246b03fed7c7018cd_MIT16_660JIAP12_1-3part1.pdf) | "No value is created, but cannot be eliminated based on current technology" | 2026-12-29 | 2028-12-29 |
| `vsm-mura` | Unevenness comes first | [MIT 16.660J](https://ocw.mit.edu/courses/16-660j-introduction-to-lean-six-sigma-methods-january-iap-2012/89cdaf42eb4efcf246b03fed7c7018cd_MIT16_660JIAP12_1-3part1.pdf) | "Mura is a root cause" | 2026-12-29 | 2028-12-29 |
| `vsm-ca` | Complete and accurate | [EPA](https://www.epa.gov/sites/default/files/2017-11/lean_metrics_checklist.docx) | "ask what percent of the product/work-in-process is complete and accurate when first received" | 2026-12-29 | 2028-12-29 |
| `vsm-five` | Time on a machine | [Merchant and others](https://escholarship.org/content/qt36d27692/qt36d27692_noSplash_f349e14f9e68c15f6563f7efbc34dff3.pdf) | "was only 5% of the available time" | 2026-12-29 | 2028-12-29 |
| `vsm-cut` | Share of that spent cutting | [Merchant and others](https://escholarship.org/content/qt36d27692/qt36d27692_noSplash_f349e14f9e68c15f6563f7efbc34dff3.pdf) | "30% of that was used in machining" | 2026-12-29 | 2028-12-29 |
| `vsm-storage` | Aircraft parts, 1996 | [MIT](https://dspace.mit.edu/handle/1721.1/83552) | "the major portion of the cycle time in this industry is storage delay" | 2026-12-29 | 2028-12-29 |
| `vsm-worldclass` | Where the benchmark came from | [Quality America](https://qualityamerica.com/LSS-Knowledge-Center/leansixsigma/process_cycle_efficiency.php) | "Typical Cycle Efficiencies (ref: Lean Six Sigma, by M. George, 2002, McGraw Hill)" | 2026-12-29 | 2028-12-29 |
| `vsm-office` | Workshop opinion on engineering | [MIT 16.660J](https://ocw.mit.edu/courses/16-660j-introduction-to-lean-six-sigma-methods-january-iap-2012/07991938510741132be1125df8d30af2_MIT16_660JIAP12_2-4E.pdf) | "40% of PD effort "pure waste"" | 2026-12-29 | 2028-12-29 |
| `vsm-jobshop` | Irani on job shops | [IISE](https://iise.org/iemagazine/2021-04/html/irani/irani.html) | "will fail because of the numerous limitations of the method" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| MIT OpenCourseWare | Definitions | CC BY-NC-SA 4.0, short quotes |
| EPA | Office measures | US government work |
| Merchant, MIT, IISE, Quality America | Claims | Short quotes |

**Not read or verified:** Merchant's 1983 paper, *Lean Thinking* and *Learning to See*. The office
and job shop advice is the author's own judgment. No licensed or academic expert in this field has
reviewed this.
