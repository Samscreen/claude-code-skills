# Time, machine use and maintenance terms compared

Read this for telling apart names that sound alike: takt, cycle and lead time; OEE, OOE and TEEP;
utilization and efficiency; the kinds of availability; MTBF, MTTF and MTTR; kinds of downtime;
arc-on and wrench time; normal, standard and ideal time; and kinds of maintenance.

`uptime-and-downtime` logs and computes, `machine-upkeep` in `manufacturing` sets the maintenance,
and `lean-and-quality-acronyms` compares the programs and quality terms. Each term's full entry is
in the glossary that `manufacturing-terms` looks up. It builds on `time-study`, whose readings are
what every time here starts from. The worked numbers are made up.

## Rules

1. **Ask "over what?"** before you compare, quote or argue about any percentage.
2. **Write down both numbers,** and when the clock starts and stops.
3. **Spell a term out the first time.**
4. **Compare a machine with its own past,** worked out the same way.

### How fast: takt time, cycle time, lead time and pitch

| Term | In one line | Use it when |
| --- | --- | --- |
| Takt time | Working time divided by what customers need: the pace you must keep | Balancing a steady line or cell |
| Cycle time | Time between finished pieces at a step: the pace you do keep | Checking a step against takt |
| Time in the step | How long one piece spends there, start to finish | Finding what a second machine or person would do |
| Lead time | How long one order or piece takes from start to finish, waiting included | Quoting, and judging flow |
| Pitch | Takt time times the pieces in a container | Timing pickups and checks |

Say a shift has 450 working minutes and customers need 90 pieces: takt is 5 minutes. A machine takes
8 minutes for each piece, so a second one is set beside it. Each piece still spends 8 minutes in the
step, but one comes off every 4 minutes. The cycle time is 4 minutes (fact `tut-ct`), and the step
keeps up. The two times match only when one piece at a time is in work.

The same piece can still have a lead time of three weeks, because it spends most of that waiting. A
faster cycle shortens lead time only at the constraint; less work in process does it anywhere, while
the constraint stays fed. In a shop with one-off jobs, takt means little.

People use cycle time for other things too: the fastest repeatable time, the average seen, or the
time in the step. Machine monitoring often counts from one start to the next on one machine, loading
included (fact `tut-cycle`). Say which.

### How well a machine is used: OEE, OOE and TEEP

All three put the same thing on top: good pieces times the ideal cycle time. They differ in the
hours underneath.

| Term | Hours underneath | Use it when |
| --- | --- | --- |
| OEE, overall equipment effectiveness | Time planned for production | Improving the shift you run |
| OOE, overall operations effectiveness | That, plus time first scheduled and later taken off | Lost orders or staff are the question |
| TEEP, total effective equipment performance | All hours, 168 a week | Deciding on a machine or another shift |

Say a machine is scheduled 100 hours in a week, and 10 are taken off for lack of orders. In the 90
left it runs 72, makes 1,944 pieces at an ideal 2 minutes each, and 1,847 are good. Availability is
80%, performance 90% and quality 95%, so OEE is 68%. OOE is 62% and TEEP is 37%.

OOE has no settled formula, so ask for it. ISO 22400, a paid standard, is said to give two versions
of OEE; ask which formula your software uses. Vorne, which sells OEE systems, says most plants are
nearer 60% than the 85% called "world class" (fact `tut-sixty`), and 23 Swedish companies averaged
65%, by a generous count. `uptime-and-downtime` has both stories.

### Four words for "busy"

| Term | In one line | Use it when |
| --- | --- | --- |
| Utilization | Time used over time available, good work or bad | Planning capacity |
| Efficiency | Standard hours earned over hours worked | Checking standards and estimates |
| Productivity | Output over input, such as pieces for each labor hour | Following a trend over months |
| Effectiveness | How far the goal was met, whatever it took | Asking if it was the right work |

All of these can rise while orders go out late. A machine that isn't the constraint should wait
sometimes; running it to look busy makes stock.

### Fit to run: the kinds of availability

| Term | What counts against it | Use it when |
| --- | --- | --- |
| OEE availability | Every logged stop, changeovers and no material included | Finding lost production time |
| Inherent availability | Failures and hands-on repair only | Comparing machine designs |
| Achieved availability | That, plus preventive maintenance | Judging a maintenance plan |
| Operational availability | That, plus waiting for parts, tools and people | Seeing what the floor gets |

Take a machine that fails every 100 hours and needs 4 hours of repair: inherent availability is 100
/ 104, or 96%. With all maintenance counted it stops every 50 hours for 3 hours of work, so achieved
is 50 / 53, or 94%. Add 5 hours of waiting each time and operational is 50 / 58, or 86%. The gap
between the last two (fact `tut-avail`) is spare parts and response, not the machine. A seller
quotes the first (fact `tut-ai`).

### How often it fails and how long it's down

| Term | In one line | Use it when |
| --- | --- | --- |
| MTBF, mean time between failures | Average running time from one failure to the next, for things you repair | Following a machine over time |
| MTTF, mean time to failure | Average running time until failure, for things you replace | Bearings, lamps, seals |
| MTTR, mean time to repair | Average time to fix it | Repair skill and access |
| MDT, mean down time | Average time out of service, waiting included | What production feels |

MTBF isn't a life, and MTTF is for things you don't repair (fact `tut-mttf`). If failures come at a
steady rate, only about 37% of units reach it. The R in MTTR is read as repair, recovery, restore,
respond or resolve, so write down when the clock starts and stops. Some people also count repair
time inside MTBF.

### Why a machine isn't making parts

| Term | In one line | Who can fix it |
| --- | --- | --- |
| Breakdown | It can't run | Maintenance |
| Planned stop | Stopped on purpose in planned time: changeover, cleaning | The crew and the planner |
| Starved | Ready, with nothing to work on | The step before it |
| Blocked | Ready, with nowhere to put the finished piece | The step after it |
| Idle or standby | Ready, with no job or no operator | The scheduler or supervisor |
| Schedule loss | The plant wasn't meant to run | Nobody today; it isn't in OEE |

Is waiting for work downtime? Maintenance says no, since the machine was fit; production says yes,
since nothing came off it. Record the reason and both can have their number. Moving a stop from
planned stop to schedule loss raises OEE and changes nothing. Writers split on service booked ahead:
many plants take it off the planned hours, and OEE.com counts it as a loss if the time could have
made parts. Pick one, write it down and keep to it.

### Running and working

| Term | In one line | Use it for |
| --- | --- | --- |
| In-cycle time | The program is running, rapid moves and tool changes included, loading left out | A first look at a machine |
| Spindle cut time | The tool is making chips | Machining programs and tooling |
| Arc-on time | The arc is lit, as a share of the welder's time | Fit-up, handling and fixtures |
| Wrench time | The mechanic has tools on the job, as a share of the shift | Maintenance planning |

All four look low at first. Miller puts average arc-on time in semi-automatic welding at 10% to 12%
(fact `tut-arc`). The Welding Institute gives about 45% for hand-held MIG in a workshop (fact
`tut-twi`). The time underneath differs, so ask over what. They measure how the job is set up, not
how hard anyone works. "Duty cycle" is a trap: British writers use it for the welder's arc time, but
on a power source it's a heat rating (fact `tut-duty`).

### From the stopwatch to the standard

| Term | In one line | Use it when |
| --- | --- | --- |
| Observed (actual) time | What the watch said | Raw data only |
| Normal time | Observed time corrected to a normal pace | A step in the sum |
| Standard time | Normal time plus allowances | Quoting, scheduling, staffing |
| Ideal cycle time | The best the machine can hold, no allowances | OEE performance |

Say an element averages 1.20 minutes at 110% of normal pace: normal time is 1.32 minutes. With a 15%
allowance on normal time the standard is 1.52 minutes. If the 15% is a share of the shift, it's 1.32
/ 0.85, or 1.55 minutes. State which. `time-study` compares the ways to get a time: watch, work
sampling, predetermined times and standard data.

### "Internal" and "external" mean opposite things

| Term | In setup reduction | In time study |
| --- | --- | --- |
| Internal | Done while the machine is stopped | Done while the machine runs |
| External | Done while the machine runs | Done while the machine is stopped |

Both uses are correct in their own field (fact `tut-internal`). Say "with the machine running" or
"stopped" instead.

### Setup time and changeover time

**Setup time** is the hours on the routing to prepare for a job, used for costing and scheduling.
**Changeover time** is old setup out and new setup in, often counted to the first good piece, and
it's the one to improve. SMED, single-minute exchange of die, is the method; it aims for under ten
minutes, since "single minute" means a single-digit number of them. One-touch exchange of die (OTED)
is the next goal, under 100 seconds. `workplace-and-flow-tools` says when SMED
pays.

### When to do maintenance

| Term | What starts the work | Use it for |
| --- | --- | --- |
| Reactive, or run to failure | It broke | Cheap parts with no safety or output effect |
| Preventive (PM) | A date or a number of hours | Wear that follows time or use |
| Condition-based (CBM) | A reading crossed a limit | Failures that give a warning |
| Predictive (PdM) | A trend says when it will fail | Costly machines worth measuring |
| Autonomous | The operator's daily round | Cleaning, checking, lubricating |

Reliability-centered maintenance (RCM) is how you choose among these for each machine. Total
productive maintenance (TPM) is how you get everyone to do it. Planned means the job is worked out
in advance; a repair can be planned too.

### Letters with more than one meaning

| Letters | Can mean | Do this |
| --- | --- | --- |
| CM | Corrective maintenance, condition monitoring, cellular or contract manufacturing, configuration management | Spell it out |
| PM | Preventive, planned, productive or predictive maintenance; project manager | PM for preventive, PdM for predictive |
| OLE | Overall labor effectiveness; overall line efficiency | Spell it out |
| CPM | Critical path method; cycles per minute; Cpm, a capability index | Spell it out |

## Mistakes

- **Using a standard time as OEE's ideal time.** Allowances are inside it, so performance looks
  better than it is.
- **Failing a pair of machines against takt** by reading one piece's time as the cycle time.
- **Buying on inherent availability.** The floor gets operational.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Base | A percentage with no base or formula | GAP | Write both numbers beside it |
| Cycle time | Used in two senses in one report | GAP | Name time in the step separately |
| Repair time | MTTR with no stated start and stop | GAP | Write when the clock runs |
| Ideal time | A standard time used as OEE's ideal | GAP | Use that part's best steady cycle, restate |

## Why

### Two numbers behind every percentage

**The advice.** Give both.

**The reason.** The same machine and week gave 68%, 62% and 37% above, all correct. Without the
base, a reader takes whichever they expected.

**What others do and why.** Dashboards show one figure, because it's quick to read.

**What it costs.** One more line in the report.

**When to choose differently.** On a board that shows one machine against its own past, with the
formula written once beside it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tut-ct` | How to see a cycle time | [LibreTexts](https://eng.libretexts.org/Under_Construction/Purgatory/Introduction_to_Operations_Management_1st_Ed./06:_Process_Design/6.05:_Some_important_Times_to_be_familiar_with-) | "measured the time between completion of each unit, that is the true cycle time" | 2026-12-30 | 2028-12-30 |
| `tut-cycle` | Monitoring counts start to start | [MachineMetrics](https://docs.machinemetrics.com/docs/getting-started/glossary-of-terms) | "The total elapsed time for a single cycle, measured start to start" | 2026-12-30 | 2027-12-30 |
| `tut-sixty` | Most plants near 60% OEE | [OEE.com](https://www.oee.com/world-class-oee/) | "have OEE scores closer to 60%" | 2026-12-30 | 2027-12-30 |
| `tut-ai` | Inherent availability counts repair alone | [SEBoK](https://sebokwiki.org/wiki/Availability_(glossary)) | "only downtime associated with corrective maintenance counts against the system" | 2026-12-30 | 2028-12-30 |
| `tut-avail` | Operational availability counts all downtime | [SEBoK](https://sebokwiki.org/wiki/Availability_(glossary)) | "operational availability counts all sources of downtime" | 2026-12-30 | 2028-12-30 |
| `tut-mttf` | MTTF is for what isn't repaired | [Wikipedia](https://en.wikipedia.org/wiki/Mean_time_between_failures) | "denotes the expected time to failure for a non-repairable system" | 2026-12-30 | 2027-12-30 |
| `tut-arc` | Average arc-on time | [Miller](https://www.millerwelds.com/resources/article-library/what-is-welding-arc-on-time-and-are-you-overestimating-it) | "is only 10-12%" | 2026-12-30 | 2027-12-30 |
| `tut-twi` | Arc time by hand in a workshop | [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-typical-duty-cycles-are-achieved-when-arc-welding) | "MIG/MAG (GMAW) - semi-automatic ~45% 15 to 60%" (table row) | 2026-12-30 | 2027-12-30 |
| `tut-duty` | Duty cycle has two uses | [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-typical-duty-cycles-are-achieved-when-arc-welding) | "the term duty cycle is also used to rate welding power sources" | 2026-12-30 | 2028-12-30 |
| `tut-internal` | Internal, in time study | [IISE, letter I](https://www.iise.org/Details.aspx?id=2584) | "while the machine or process is operating automatically" | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| NASA's [maintenance guide](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf), [PNNL](https://www.pnnl.gov/projects/om-best-practices/glossary), [EPA](https://www.epa.gov/sustainability/lean-thinking-and-methods-tpm) | Maintenance words | US government work |
| Wikipedia: [OEE](https://en.wikipedia.org/wiki/Overall_equipment_effectiveness), [MTBF](https://en.wikipedia.org/wiki/Mean_time_between_failures), [SMED](https://en.wikipedia.org/wiki/Single-minute_exchange_of_die) | OOE, failures, OTED | CC BY-SA; our words |
| [OEE.com](https://www.oee.com/faq/), [allaboutlean](https://www.allaboutlean.com/takt-times/), SEBoK | OEE, takt, availability | Cited |
| IISE's Z94.17, letters [N](https://www.iise.org/Details.aspx?id=2594) and [S](https://www.iise.org/Details.aspx?id=2604) | Stopwatch terms | Cited |
| MachineMetrics, [Makino](https://www.makino.com/makino-us/media/general/Makino-Real-Time-Production-Monitoring-White-Paper.pdf), Miller, TWI, [Reliamag](https://reliamag.com/topics/guides/wrench-time-benchmarks-typical-good-and-world-class-rates) | Running time | Cited |

**Not read:** ISO 22400, a paid standard. No licensed expert has reviewed this.
