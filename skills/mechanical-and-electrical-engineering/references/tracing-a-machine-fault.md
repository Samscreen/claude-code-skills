# Tracing a machine fault

Read this for finding why a machine won't start, stops or drops out: where to put the meter first,
splitting a circuit in half, open or short, what a reading of 0 V or a stray voltage means, tripped
breakers, faults that come and go, marking up a print, and who may do the testing.

`machine-upkeep` in `manufacturing` takes fault logs and how many clean starts prove a fix, and
`machine-safety` there takes lockout. `reading-electrical-prints` and `plc-and-machine-networks`
give the places to measure.

## Rules

### Who, and what stops you

1. **Testing inside a cabinet is for a qualified person,** trained on that equipment (fact
   `tf-qualified`). Running the machine doesn't make someone qualified. Everyone else reads
   lights, screens and prints with the door shut, and that finds a lot.
2. **Dead first.** Shut it off and lock it out before working on it, unless that adds danger or
   can't be done (fact `tf-dead`). Some testing needs power: that's an exception for the test, not
   for the repair. **Live testing, the dead test included, needs** a meter and leads rated for the
   circuit (fact `tf-rated`), sound leads, and the shock and arc-flash gear the job calls for (fact
   `tf-ppe`).
3. **Under 50 volts isn't always fine.** The rule's condition is no added risk of burns or of an arc
   (fact `tf-fifty`). A battery or a big DC supply can do both.
4. **A stop button isn't off,** and neither is a gate switch or a selector (fact `tf-stop`).
5. **Prove it's dead, in this order:** tester on a known live source, then every phase to every
   other and to ground, then the known source again. Look for power fed back from another source too
   (fact `tf-backfeed`). **A drive stays charged after the power is off** (fact `tf-capacitor`):
   wait the time on its own label, five minutes on one (fact `tf-wait`), then test its DC bus, plus
   to minus and each to ground. The phases read dead while the bus can still kill. The federal rule
   asks for the tester check over 600 volts (fact `tf-prove`). Do it at any voltage: a blown lead
   reads 0 V on a live bus.
6. **Never bypass a safety device to see if it's the problem.** The law lets a qualified person
   defeat an electrical interlock for a time, under conditions (fact `tf-interlock`). An operator
   never does, and an AI tool never suggests it. The safety relay's lights often say which channel
   is missing.
7. **One trip, then find out why.** A breaker may not be reset until the equipment is known to be
   safe (fact `tf-breaker`). Resetting it over and over is prohibited. The exception is a trip shown
   to be an overload and not a fault.

### Finding it

8. **Write down what it does before touching it,** and what changed since it last ran right.
9. **Decide which half works.** Is the supply good? Is the command there? Is the load getting it?
   Each answer drops half the suspects.
10. **Then split the path** (fact `tf-half`). For a string of contacts, measure in the middle, not
    from one end. Ten in series take about four readings.
11. **Split switches and wires dead,** by continuity (fact `tf-half-dead`), with the string lifted
    off anything in parallel. First mark which contacts should be closed at rest: with the power
    off, a relay contact or PLC output that closes when energized reads open and is fine. Never put
    ohms or continuity on a live circuit (fact `tf-continuity`).
12. **Measure across the supply first.** If that isn't right, nothing after it means anything. Keep
    the black lead on the circuit's own return, not on the nearest bolt.
13. **Read what the number says:**

    | Reading, with power on | Usually means |
    |---|---|
    | Full supply across a contact or fuse | It's open, and the rest of the path is complete |
    | Near zero across a closed contact, current flowing | Good (fact `tf-drop`) |
    | More across one pole than its neighbors, current flowing | Dirty or worn. On a power pole, compare in millivolts (fact `tf-poles`). A healthy solid-state output can drop over a volt |
    | Near zero across it, no current | Nothing: a break elsewhere reads the same |
    | A steady odd voltage on a wire that's connected to nothing | Often a ghost (rule 15) |
    | Full supply across the load's own terminals, and it doesn't work | The load, or what it needs: every phase, a drive's enable, air at a valve, a free shaft |

14. **Open and short are different hunts.** An open stops current: the load is dead and the fuse is
    good. A short usually opens the fuse or breaker, but an electronic 24 V supply may only sag or
    pulse. On an ungrounded control circuit the first short to ground trips nothing, and a second
    can bypass a stop contact. Find a short dead, by disconnecting branches and measuring each,
    never by trying the breaker. Unplug drives and electronics before any insulation test.
15. **A modern meter can show voltage on a dead wire** (fact `tf-ghost`), picked up from a live one
    beside it. A low-impedance setting tells them apart, but don't use such an adapter on a
    low-voltage control circuit (fact `tf-lowz`): it can load the circuit or switch an input on.
16. **A non-contact tester is only a first look** (fact `tf-pen`).
17. **A beep isn't a good contact.** One meter beeps at up to 40 ohms (fact `tf-beep`), far too much
    for a power contact. Read the number.

### A three-phase motor that hums, trips or won't start

18. **Look for a lost phase first.** Measure all three, line to line, at the starter's output, then
    the current in each leg with it running. The other two windings carry more, and it may keep
    running (fact `tf-single`).
19. **Find why the overload tripped before resetting it:** a jam, a lost phase, a wrong setting,
    heat.

### Faults that come and go

20. **Look at what moves and what heats:** cable chains, plugs, terminals near a door hinge,
    contactors.
21. **Record, don't watch.** Use the meter's minimum and maximum, the drive's fault history, or a
    video of the lights.
22. **Stop and lock out before you wiggle a cable.** Reaching blind into live parts is prohibited
    (fact `tf-blind`).

### Writing it down

23. **Mark a copy of the print:** each point, its reading, what it was measured to, the machine's
    state, the time and your initials.
24. **List every jumper you fit and every wire you lift.** Clear the list before power goes back on:
    the law wants that checked (fact `tf-jumpers`).
25. **Mark where the print is wrong,** and give it to whoever keeps the master.

### Worked example: ten contacts, four readings

A made-up 24 V DC string runs from the supply through ten contacts to a relay coil that won't pull
in. The supply reads 24.1 V. A qualified person measures to the return:

| Reading | After contact | Volts | Still suspect |
|---|---|---|---|
| 1 | 5 | 24.0 | 6 to 10, the coil and its return |
| 2 | 8 | 0.0 | 6 to 8 |
| 3 | 7 | 0.0 | 6 and 7 |
| 4 | 6 | 23.9 | 7, or the wire on either side of it |

Reading from the supply end would have taken seven, and up to ten for a later contact. Contact 7 is
the guard on the rear door. The next step is to look at that door, not to put a jumper across it.

## Mistakes

- **Swapping parts before measuring.** It costs money and hides the evidence.
- **Assuming control power is low voltage.** From memory, many US cabinets control at 120 V AC. Read
  the transformer on the print, then measure.
- **Stopping at the first thing found wrong.** Say what the reading rules out and what it doesn't.
- **An AI tool that names a part from a fault code.** A code names a symptom.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Who tests | An unqualified person in an open, live cabinet | `BLOCKER` | Stop. Rule 1 |
| Bypass | A jumper across a guard, rope or emergency stop | `BLOCKER` | Stop the machine and put it right before it runs |
| Breaker | Reset more than once with no cause written | `BLOCKER` | Rule 7 |
| Dead test | No check of the tester, or a drive opened with no wait and no DC bus test | `BLOCKER` | Rule 5 |
| Record | A part changed with no reading that points to it | `DRIFT` | Rules 23 to 25 |

## Why

### Split the path in half

- **The advice:** measure in the middle first.
- **The reason:** each reading drops half of what's left, so a long string takes few.
- **What others do, and why:** they start at the usual suspect. That's faster when a machine has a
  known weak spot, and its log proves it.
- **What it costs:** a print, and access to a point in the middle.
- **When to choose differently:** try the known weak spot once, then split.

### Never jump a safety device

- **The advice:** diagnose it from its lights and with the power off.
- **The reason:** a jumper that proves the guard was at fault also leaves a machine that runs with
  the guard open. It gets forgotten.
- **What others do, and why:** the law allows a qualified person to do it for a short time. This
  module is stricter, because its reader may not be one.
- **What it costs:** a slower answer.
- **When to choose differently:** a qualified person, following the rule and the maker's own test
  procedure.

## Facts

OSHA's text was read in the government's own copy (eCFR), as of 2026-12-01.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tf-qualified` | Who may test | [29 CFR 1910.334](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.334) | "Only qualified persons may perform testing work on electric circuits or equipment." | 2026-12-29 | 2027-06-29 |
| `tf-dead` | Dead before working on it | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "shall be deenergized before the employee works on or near them" | 2026-12-29 | 2027-06-29 |
| `tf-fifty` | The 50 volt condition | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "if there will be no increased exposure to electrical burns or to explosion due to electric arcs." | 2026-12-29 | 2027-06-29 |
| `tf-rated` | The meter's rating | [29 CFR 1910.334](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.334) | "shall be rated for the circuits and equipment to which they will be connected" | 2026-12-29 | 2027-06-29 |
| `tf-ppe` | Protective gear | [29 CFR 1910.335](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.335) | "appropriate for the specific parts of the body to be protected and for the work to be performed." | 2026-12-29 | 2027-06-29 |
| `tf-capacitor` | Stored charge | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "Stored electric energy which might endanger personnel shall be released. Capacitors shall be discharged" | 2026-12-29 | 2027-06-29 |
| `tf-wait` | One drive's wait | [ABB ACS380 manual](https://library.e.abb.com/public/2a86caefc9a646d6ba6be02a51401d7c/EN_ACS380_HW_H.pdf) | "wait 5 minutes to let the intermediate circuit capacitors discharge before you continue." | 2026-12-29 | 2027-12-29 |
| `tf-single` | One phase lost | [EC&M, 1999-06-01](https://www.ecmweb.com/content/article/20888346/troubleshooting-your-way-through-electrical-problems) | "the other two phase windings in the motor have significantly increased current, and the motor keeps running." | 2026-12-29 | 2028-12-29 |
| `tf-stop` | A stop button isn't isolation | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "may not be used as the sole means for deenergizing circuits or equipment." | 2026-12-29 | 2027-06-29 |
| `tf-backfeed` | Look for backfeed | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "as a result of inadvertently induced voltage or unrelated voltage backfeed" | 2026-12-29 | 2027-06-29 |
| `tf-prove` | Where the tester check is required | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "over 600 volts, nominal" | 2026-12-29 | 2027-06-29 |
| `tf-interlock` | Defeating an electrical interlock | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "may defeat an electrical safety interlock, and then only temporarily while he or she is working on the equipment." | 2026-12-29 | 2027-06-29 |
| `tf-breaker` | After a trip | [29 CFR 1910.334](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.334) | "until it has been determined that the equipment and circuit can be safely energized." | 2026-12-29 | 2027-06-29 |
| `tf-blind` | Reaching blind | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "blindly into areas which may contain energized parts." | 2026-12-29 | 2027-06-29 |
| `tf-jumpers` | Clear jumpers before power | [29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333) | "all tools, electrical jumpers, shorts, grounds, and other such devices have been removed" | 2026-12-29 | 2027-06-29 |
| `tf-half` | Half the circuit each time | [EC&M, 2006-11-01](https://www.ecmweb.com/maintenance-repair-operations/article/20889049/the-beauty-of-half-splitting) | "the troubleshooter eliminates half the circuit as the cause of the problem." | 2026-12-29 | 2028-12-29 |
| `tf-half-dead` | It can be done dead | [EC&M, 2006-11-01](https://www.ecmweb.com/maintenance-repair-operations/article/20889049/the-beauty-of-half-splitting) | "with the power locked out using a simple continuity test." | 2026-12-29 | 2028-12-29 |
| `tf-continuity` | Continuity on a dead part | [Fluke, continuity](https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-test-for-continuity) | "With the circuit de-energized, connect the test leads across the component being tested." | 2026-12-29 | 2028-12-29 |
| `tf-beep` | One meter's beep, on its 400 ohm range | [Fluke, continuity](https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-test-for-continuity) | "40 Ω or less resistance." | 2026-12-29 | 2028-12-29 |
| `tf-drop` | A closed contact | [Fluke 3105934, 2007-09](https://media.fluke.com/b62556c1-b59a-4976-a018-b10600676913_original%20file.pdf) | "Voltage drop should be negligible." | 2026-12-29 | 2028-12-29 |
| `tf-poles` | Compare poles, live work | [EC&M, 1999-06-01](https://www.ecmweb.com/content/article/20888346/troubleshooting-your-way-through-electrical-problems) | "relay poles and compare them with one another" | 2026-12-29 | 2028-12-29 |
| `tf-ghost` | Ghost voltage | [Fluke 2105317, 2003-08](https://media.fluke.com/493a7acd-f9e0-48c7-9495-b10600669529_original%20file.pdf) | "measuring voltage coupled into the disconnected conductor." | 2026-12-29 | 2028-12-29 |
| `tf-lowz` | Where not to use a low-impedance adapter | [Fluke 2514193](https://media.fluke.com/0e76ffe6-557c-474e-beb5-b1060066e152_original%20file.pdf) | "should not be used on low voltage control circuits" | 2026-12-29 | 2028-12-29 |
| `tf-pen` | Follow a non-contact tester with a meter | [Fluke, absence of voltage](https://www.fluke.com/en-gb/learn/blog/electrical/part-1-electrical-testing-safety-preparing-for-absence-of-voltage-testing) | "should always be followed up with a direct-contact meter." | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| 29 CFR 1910.333, 1910.334 and 1910.335 | What the law requires | US government work |
| [EC&M](https://www.ecmweb.com/), two articles | Splitting a circuit and comparing poles | Copyrighted, short quotes |
| Fluke's notes, linked in the table | What a meter's reading means | Copyrighted, short quotes |

These are US federal rules. A state plan, Canada, the UK and the EU have their own. NFPA 70E is sold
and wasn't read: it's a consensus standard, which a contract or a site can still make binding. Rules
8, 9, 12, 14, 19 to 21, 23 and 25, the solid-state figure and the example are this module's
judgment. No electrician reviewed it.
