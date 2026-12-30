# Mechanisms, gears and robots

Read this to pick or fix something that moves: a gearmotor for an indexing table, a gantry that
loses position or racks, a chain that jumps, a gearbox that runs hot, a linkage or cam, or a robot
that has to reach and lift a part.

`machine-design` holds shafts, bearings, gear and belt life and screws; `dynamics-and-vibration`
holds motion, impact and resonance; `circuits-and-motors` holds motors; `controls-and-signals`
holds tuning; `machine-safety` holds guards, lockout and risk assessment. It builds on statics,
dynamics and trigonometry.

## Rules

### The basics

**Safety first.** Only people trained and authorized for lockout do this work (fact `mgr-lockout`).
Lock out and block or lower anything that can fall, swing or unwind before you reach in. A brake
released, or a coupling undone, can drop a vertical axis or an arm: support it first. A servo drive
stays charged after lockout: wait the time on its label and have a qualified person prove its DC
bus dead before touching it, its motor or its leads. Rotating parts and pinch points need guards
(fact `mgr-guard`), and sprockets and chains within 7 ft of the floor must be enclosed (fact
`mgr-sprocket`). A worm box isn't a brake (fact `mgr-worm`).

**A still robot can start.** Go in only with it locked out, or, if you're trained to teach it, in
its reduced-speed teach mode with the enabling switch in your hand. Its risk assessment needs a
competent integrator or safety engineer.

### What to measure first

| Job | Measure or ask | Why |
|---|---|---|
| Pick a gearmotor | Inertia, angle, move time, dwell, allowed error at the part | Speeding up usually beats friction |
| Axis loses position | Error at two distances, from both sides, after 50 trips | Scale, slack and slip look different |
| Gantry racks | Both diagonals of its square | Splits squareness from scale |
| Chain jumps | Length of 24 pitches, teeth on the large sprocket, slack | The limit falls with tooth count |
| Gearbox hot | Input watts, output torque and speed, case and room degrees | Heat is the difference |
| Robot lift | Mass and center of the part and the gripper, from the flange | Moment runs out before payload |

### Choosing a method

| Method | Good for | Where it stops |
|---|---|---|
| Freedom count | Will it move, or bind? | Special geometry, such as parallel links, fools it |
| Grashof's test | Can a link turn all the way round? | Which one: a side link turns fully only if it or the frame is shortest. If the coupler is, both sides only rock |
| Slider-crank equations | Stroke, speed, shaking force | Slack and flexing |
| Cam motion curves | Rise without a jolt: cycloidal over constant acceleration | Contact stress, bounce |
| Tooth counts, arm held still | Any gear train, planetary too | Losses |
| Lewis beam on a tooth | A first look at tooth bending | Life: use ANSI/AGMA 2101-E25 |
| Torque over the whole cycle | Motor heating (fact `mgr-rms`) | Peaks: check those apart |
| Inverse kinematics | Joint angles for a point | Near a singularity, and wrist limits |

1. **Size by the move, not the friction.** For equal speeding up and slowing down, acceleration is
   4 × angle / time squared. Add the motor's own rotor, times the gear ratio squared.
2. **Gearing cuts the load's inertia by the ratio squared.** Makers give load-to-rotor limits such
   as 10 to 1. It's a tuning habit, not a law: a stiff drive takes more, a springy belt less.
3. **Turn backlash into millimeters at the part.** Arcminutes × 0.00029 × radius. Position by
   feedback on the load, or by always arriving from one side.
4. **Repeatable isn't accurate.** Accuracy is error against the commanded place, repeatability the
   scatter of its own tries. Points from a drawing or camera need both.
5. **Home to a fixed mark on the load side,** always from the same direction, and check it after
   any crash.
6. **Screws and guides have their own limits.** Keep a ball screw to 80% of its critical speed
   (fact `mgr-screw`), and check it as a column in push. A ball guide's life goes with (rating /
   load) cubed, on a 50 km basis (fact `mgr-guide`): double the load and an eighth is left.
7. **Side pull counts.** A chain, belt or pinion on an output shaft loads its bearing. Check the
   maker's overhung rating.
8. **Name the current robot standard.** In the US it's ANSI/A3 R15.06-2025 (fact `mgr-r1506`),
   whose Part 3 is for the plant that uses the cell. OSHA has no robot rule of its own: machine
   guarding, 29 CFR 1910.212 and 1910.219, and lockout, 1910.147, still bind.
9. **"Collaborative" describes the job, not the arm.** A sharp part or pinching gripper makes any
   arm unsafe, so every cell needs a risk assessment. The 2025 standard took in requirements from
   ISO/TS 15066, which is still listed: read both for contact limits.

### Jobs

Made-up numbers, each worked two ways.

**A gearmotor for an indexing table.** A 150 kg disk, 1.0 m across, carries six 12 kg fixtures at
0.42 m: 18.75 + 12.70 = 31.5 kg·m². It turns 60° in 0.8 s, every 3 s, against 25 N·m of friction. A
60:1 gearmotor's 0.0015 kg·m² rotor adds 5.4. Acceleration is 6.54 rad/s², so the peak is 241 + 25
= **266 N·m** at up to 25 rpm, and the heating torque is **125 N·m**. Friction times four would
have bought 100. The rotor's share never passes through the gears: their output carries **231
N·m,** and the motor makes 4.4 N·m at 1,500 rpm, about 4.9 with 90% efficient gears. Then slack: 8
arcminutes at 0.42 m is **0.98 mm**. If the fixture must stop within 0.1 mm, that needs under 0.8
arcminute: use a cam indexer, a shot pin or an encoder on the table.

**A gantry loses position.** Command 100 mm and 800 mm, from both sides, then run 50 fast trips and
return. Error that grows with distance is **scale**: 801.0 for 800 at 100 steps/mm means 99.88. A
fixed gap between directions is **slack**. A creeping return is **slip**: mark the shaft, coupling
and belt, locked out, before the 50 trips. If a mark moved, tighten or replace that part, never
slow down to hide it. If none did, the motor lost steps: lower the acceleration or fit more torque.

**A gantry racks.** Racking is the two sides getting out of step. On a 1,000 × 800 mm square,
diagonals of 1,281.5 and 1,279.8 mm mean 1.36 mrad: **1.1 mm** out across 800. Equal but binding:
check the rails are parallel along the travel. Cures, cheapest first: square the beam to its stops,
home each side to its own switch, drive both sides.

**A chain jumps.** Stretch puts the chain higher on the teeth, and large sprockets allow little of
it (fact `mgr-chain`). One maker's limits for roller drive chain are 1.5% to 60 teeth, 1.2% to 80,
1.0% to 99 and 0.8% from 100. **Lifting, leaf and sling chain have their own.** Locked out, pull it
lightly taut and measure in several places, averaging inside and outside the end rollers.
Twenty-four pitches of 3/4 in chain should be 457.2 mm. At 463.1 it's 1.3%, inside the usual 1.5%
and **past the limit for a 90-tooth sprocket**. Replace it, and any sprocket with hooked teeth:
tightening a worn chain adds load. If stretch is inside the limit, look for too much slack, fewer
than three teeth in contact, or overload.

**A gearbox runs hot.** A motor takes 2.50 kW at 86%, so 2.15 kW goes in. The output gives 380 N·m
at 35 rpm: 1.39 kW. Efficiency is **65%** and the box sheds **0.76 kW**, which can be normal for a
high-ratio worm. Too hot to touch proves nothing: one maker allows 225 °F (107 °C) on the case
(fact `mgr-hot`). Use a thermometer, not a hand. New worm sets run hotter until run in. Compare
with the maker's thermal rating, then look at oil, a blocked fan, dust and overload. A bearing
shows as one hot spot, noise or metal in the oil. Driven backward this box is 2 − 1/0.65, about 46%
efficient (fact `mgr-back`), so the load can run it down: fit a rated brake.

**Can the robot lift it?** A 9 kg part and 5 kg gripper make 14 kg. The part's center is 0.25 m
from the flange, the gripper's 0.09, and the flange is 0.12 beyond joint 5. Held out level that's
9.81 × (9 × 0.37 + 5 × 0.21) = **43 N·m**. A small arm may allow 36 there (fact `mgr-wrist`), so
**no**, whatever its payload line says, and moving adds more. The part could weigh 7.1 kg, or sit
closer. Check inertia (1.45 kg·m² here, plus the part's own), all three wrist joints, and the
maker's load tool.

**Can it hold it?** Two flat jaws lifting by friction each press mass × (g + acceleration) / (2 ×
friction). At 3 m/s², friction 0.2 and a factor of 2, that's **580 N**. Better, shape the jaws to
carry the part. Plan for lost air.

**Can it reach?** Being inside the circle isn't enough. At a singularity the tool can't move in
some direction (fact `mgr-singular`), and near one the joints race. Two links of 0.8 and 0.7 m:

```python
from math import acos, atan2, cos, hypot, sin


def elbow(x, y, a=0.8, b=0.7):
    """Joint angles for a two-link arm, or None when the point is out of reach."""
    c = (x * x + y * y - a * a - b * b) / (2 * a * b)
    if abs(c) > 1:
        return None
    q2 = acos(c)
    return atan2(y, x) - atan2(b * sin(q2), a + b * cos(q2)), q2


def elbow_speed(x, y, outward, a=0.8, b=0.7):
    """Joint 2 speed, rad/s, to move the tool straight out at this speed, m/s."""
    return outward * hypot(x, y) / (a * b * sin(elbow(x, y)[1]))


q1, q2 = elbow(1.1, 0.6)
assert abs(0.8 * cos(q1) + 0.7 * cos(q1 + q2) - 1.1) < 1e-9
assert elbow(1.3, 0.8) is None
speeds = [round(elbow_speed(r, 0, 0.25), 1) for r in (1.253, 1.45, 1.499)]
assert speeds == [0.6, 1.3, 9.2]  # 1 mm short of full reach, 15 times the speed
```

### When it fails in the field

| Symptom | Likely causes | Test that tells them apart |
|---|---|---|
| Table overshoots | Slack; inertia; tuning | Locked out, brake on: rock it with an indicator |
| Axis stalls at one place | Rail out of line; bent screw; dry guide | Locked out, load supported: uncouple, turn by hand |
| Gear whine, worse loaded | Misalignment; worn teeth | Locked out, marking blue: contact at one end or full |
| Robot misses after a crash | Tool bent; joint zero lost | In teach mode, touch a fixed pin with the tool, then the flange |
| Robot drops parts | Oil; low air; hard acceleration | Pull test with a scale at the lowest air, by the cell's written procedure |

### Second checks

- Torque × speed in = torque × speed out + heat.
- Turn it by hand, locked out and the load supported: binding and slack show at once.

## Mistakes

- Multiplying friction by a safety factor and calling it a motor size.
- Slowing down to cure a scale error or a loose coupling.
- Using one chain limit for every sprocket.
- Quoting R15.06-2012, or saying OSHA requires R15.06.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Worm or belt as the only thing holding a load | No brake, no counterweight | `BLOCKER` | Fit a rated brake |
| Drive or brake opened after lockout | No wait and bus test; load not held | `BLOCKER` | Wait, test, support it |
| Robot cell with no risk assessment | "It's a cobot" | `BLOCKER` | Assess the whole job, tool and part |
| Open chain, gears or pinch points | Guard missing | `BLOCKER` | Guard before running |
| Motor sized on friction | No cycle sum | `GAP` | Work peak and cycle torque |
| Wrist moment not checked | Payload only on the sheet | `GAP` | Moment and inertia, each wrist joint |
| Robot standard | 2012 edition named | `DRIFT` | Name ANSI/A3 R15.06-2025 |

## Why

**Check the chain against its sprocket.** Stretched links ride out by about stretch × teeth / 6.3
pitches, so the 1.3% a 20-tooth sprocket ignores lifts the chain 3.5 mm on a 90-tooth one. Shops
use one figure because it's easy to remember, and it's enough where every sprocket has under 60
teeth.

**Put feedback on the load when slack matters.** A motor's encoder can't see backlash. A
low-backlash gearbox is simpler and often enough; a second encoder costs money and can hunt.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mgr-r1506` | The 2025 US robot standard replaced the 2012 one, from a secondary source | [UTEC](https://resources.utec.co/mh-robot-safety/ansi-a3-r15-06-2025-iso-10218-2025-changes/) | "ANSI/A3 R15.06-2025 is a revision of the 2012 US industrial robot safety standard" | 2026-12-30 | 2027-12-30 |
| `mgr-guard` | US rule on machine guards | [29 CFR 1910.212](https://www.ecfr.gov/current/title-29/section-1910.212) | "One or more methods of machine guarding shall be provided" | 2026-12-29 | 2027-12-29 |
| `mgr-sprocket` | US rule on chains | [29 CFR 1910.219](https://www.ecfr.gov/current/title-29/section-1910.219) | "shall be enclosed unless they are more than seven (7) feet above the floor or platform" | 2026-12-30 | 2027-12-30 |
| `mgr-lockout` | US rule: who locks out | [29 CFR 1910.147](https://www.ecfr.gov/current/title-29/section-1910.147) | "Lockout or tagout shall be performed only by the authorized employees" | 2026-12-30 | 2027-12-30 |
| `mgr-worm` | A worm box isn't self-locking | [AutomationDirect](https://cdn.automationdirect.com/static/specs/ihiecwormgear.pdf) | "Worm gear reducers are not to be considered fail safe or self-locking devices." | 2026-12-29 | 2028-12-29 |
| `mgr-back` | Efficiency when the load drives | [SEW](https://download.sew-eurodrive.com/download/html/33346739/en-EN/891277837948168607755.html) | "the efficiency η’ = 2 - 1/η applies" | 2026-12-29 | 2028-12-29 |
| `mgr-hot` | One worm box's case limit | [AutomationDirect](https://cdn.automationdirect.com/static/manuals/wguserm/ch4.pdf) | "DO NOT ALLOW THE GEARBOX TO OPERATE CONTINUOUSLY ABOVE 225°F at the gear case" | 2026-12-30 | 2028-12-30 |
| `mgr-chain` | Large sprockets allow little stretch | [Tsubaki](https://www.ustsubaki.com/pdf/the-complete-guide.pdf) | "sprockets with large numbers of teeth are very limited in stretch percentage" | 2026-12-29 | 2028-12-29 |
| `mgr-rms` | Cycle torque stands for motor heating | [Motion Control Tips](https://www.motioncontroltips.com/how-to-calculate-continuous-and-peak-torque-values-for-servo-applications/) | "if applied constantly, would result in the same amount of motor heating" | 2026-12-30 | 2028-12-30 |
| `mgr-screw` | Margin on a ball screw's speed | [AutomationDirect](https://cdn.automationdirect.com/static/manuals/rbs/ballscrewcalculations.pdf) | "maximum linear velocity to 80% of the calculated critical" | 2026-12-29 | 2028-12-29 |
| `mgr-guide` | Basis of a ball guide's rating | [THK](https://www.thk.com/eu/en/products/lm_guide/selection/0007/) | "a reference distance of 50 km for an LM Guide with balls" | 2026-12-30 | 2028-12-30 |
| `mgr-singular` | What a singularity is | [Modern Robotics](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf) | "loses the ability to move instantaneously in one or more directions" | 2026-12-29 | 2028-12-29 |
| `mgr-wrist` | One small arm: 36 N·m and 1.6 kg·m² at each wrist joint, in the table on that page | [Doosan](https://manual.doosanrobotics.com/en/user-manual/3.3.0/1-m-h-series/max-payload-within-operating-space) | "The allowed moment and inertia for the J4-J6 robot are as follows" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules | Guards, lockout | Public domain |
| Carnegie Mellon; Modern Robotics preprint | Theory | Cited only |
| Makers, trade press and UTEC | Limits and current editions | Cited only |

No A3, ISO, AGMA or OSHA page was read. The robot edition comes from a trade reference, and the
notes on OSHA, collaborative work and teach mode have no quote. The stretch table is
[Tsubaki's](https://catalog.ustsubaki.com/view/303394094/18/), which heads it "driving sprocket";
its text ties the limit to tooth count, so use the largest. The jobs, code and tables are this
module's own. No licensed engineer or academic expert has reviewed it.
