# Reading fluid schematics

Read this for reading a diagram of air, gas, coolant, vacuum or hydraulics: valve symbols and their
positions, ports, pumps, check valves and accumulators, P&IDs and their tags, and where pressure
stays after the supply is off.

`reading-electrical-prints` takes the wiring that drives the valves, `tracing-a-machine-fault` how
to narrow a fault, and `machine-safety` lockout. `shop-safety-program` takes gas cylinders and
compressed air.

## Rules

### Read a valve in this order

1. **Count the boxes: one for each position** (fact `fs-boxes`).
2. **Find the box the lines touch.** On a spring-return valve that's the valve at rest (fact
   `fs-rest`), on the spring's side (fact `fs-spring`). **A detented valve, often one with two coils
   and no spring, has no rest position:** it stays where it was last sent (fact `fs-detent`), so
   the machine may not match the drawing when the air comes back.
3. **Read the arrows inside it.** A tee is a blocked port (fact `fs-tee`).
4. **Slide the other box over the lines in your head.** Now you have the valve when it's shifted.
   Never mix the two boxes.
5. **See what moves it:** a coil, a lever, air pressure, a spring. Some valves need supply pressure
   to shift even with a good coil, and not every maker draws that (fact `fs-pilot`).

A name such as 5/2 counts ports, then positions (fact `fs-name`). On five-port air valves, port 1 is
supply, 2 and 4 go to the work, and 3 and 5 are exhausts (fact `fs-ports`). A control marked 14
joins 1 to 4 (fact `fs-control`). Hydraulic valves use P for pressure, T for tank, A and B for
the work, from memory.

### Read the whole diagram

6. **"Normally closed" means the opposite of what an electrician means by it.** A normally closed
   contact passes current at rest. A normally closed valve blocks flow (fact `fs-nc`). Write "blocks
   at rest" or "passes at rest" in anything two trades will read.
7. **Lines that cross aren't joined unless there's a dot** (fact `fs-dot`).
8. **On a pump, compressor or motor, a solid triangle is hydraulic and a hollow one air** (fact
   `fs-solid`). The arrows inside a valve box don't say. A dashed line is usually a pilot signal
   (fact `fs-dashed`) or, on hydraulics, a drain: the legend decides.
9. **It shows logic, not pipe runs** (fact `fs-notpiping`). Length, height and size are on the
   machine.
10. **A P&ID shows normal running, not rest,** except safety systems, which are drawn in standby
    (fact `fs-pid`). Its notes say how fail-safe valves are drawn. A P&ID tag gives what's measured,
    then what's done with it: FIC is a flow indicating controller (fact `fs-tag`).
11. **Don't guess which way a valve fails.** The symbol alone may not say (fact `fs-fail`). Look for
    a note, the spring, or the part number.

### Find the trapped pressure

12. **Shutting off the supply doesn't empty the system.** Before anyone opens a fitting, walk the
    diagram and mark each place that can hold pressure:
    - behind a check valve, which passes flow one way only
    - on the cylinder side of a pilot-operated check, which traps it on purpose (fact `fs-poc`)
    - in an accumulator, even one with an automatic unloader (fact `fs-accumulator`)
    - between two blocked ports, as with a center position that closes all ports
    - under a load that a cylinder is holding up
13. **A gauge shows the pressure where the gauge is.** One upstream of a check valve says nothing
    about the cylinder.
14. **Block or lower the load first, then release the pressure, then prove it.** The other way
    round, the pressure you let go is what was holding the load up. OSHA requires stored energy to
    be made safe after lockout, and watched if it can build up again (fact `fs-stored`). Someone
    authorized under the shop's lockout procedure does that work.
15. **Closing a regulator isn't isolation.** From memory, one that doesn't relieve holds its
    downstream pressure.
16. **On hydraulics, never feel for a leak by hand** (fact `fs-leak`). A fine jet goes through skin
    and can cost the limb (fact `fs-inject`). It's an emergency even if it looks like a pinprick.
    Take the pressure off and inspect, or use cardboard at a distance. An accumulator keeps its gas
    charge after the oil is drained: that's for its maker or a trained shop.

### A cylinder that won't move

17. **Go along the drawing from the supply, and stop at the first thing that's wrong.** A person
    qualified on the machine does this, clear of whatever could move:
    - pressure at the machine's inlet, then after the regulator
    - the coil: the light on its plug, then voltage (`tracing-a-machine-fault`)
    - the valve: a coil that's good with a spool that doesn't shift is a stuck spool or no pilot air
    - pressure at the cylinder's own port, on both sides: a blocked exhaust holds it as well as no
      supply
    - the cylinder: air at the exhaust with it stopped means its seal leaks. Equal pressure on both
      sides may be that, a valve feeding both ports, or a shut exhaust. After that, a jammed load
18. **A valve's manual button moves the machine,** past every guard and program. Treat pressing it
    as a start.

### Worked example: a clamp that stays shut

A 5/2 valve with a spring feeds a clamp. Its lines touch the spring-side box, where 1 joins 2 and 4
joins 5. Port 2 goes to the "open" side of the cylinder and port 4 to the "close" side, through a
pilot-operated check.

The clamp is shut, coil on, when the air supply is lost.

1. The check holds the closing side until pilot air from the opening line lifts it.
2. With no air there's no pilot, whatever the coil does. The clamp stays shut, under pressure.
3. **When the air comes back with the coil off,** the valve is at rest: it sends air to open the
   clamp. The part drops.

So "the air is off, it's safe to pull the hose" is wrong, and so is "turn the air back on and see".
Support the part first.

## Mistakes

- **Tracing flow through both boxes at once,** or through one no line touches.
- **Assuming a part that isn't drawn isn't there.** Authors leave out relief valves "for
  simplicity".
- **Matching a valve by its US name.** What the US calls 2-way, 2-position is 2-port, 2-position
  elsewhere (fact `fs-way`). Match the symbol and the ports.
- **Reading one maker's symbol as the standard.** Most match ISO 1219, and the exceptions bite.
- **An AI tool naming flow through a valve without saying which box it read.** Ask it to list, for
  each valve, the ports joined at rest and when shifted.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Stored energy | A service step that says only "turn off the air" | `BLOCKER` | List each trap, block the load, release, prove: rules 12 to 14 |
| "Normally closed" | Used with no trade or flow named | `GAP` | Rule 6 |
| Rest state | A description that doesn't say which position it means | `GAP` | Give ports joined at rest and shifted |
| Drawing kind | Rest positions read off a P&ID | `DRIFT` | Read its notes for the state it shows |

## Why

### Say what the flow does, not "normally closed"

- **The advice:** write "blocks at rest" or "passes at rest".
- **The reason:** the same two words mean opposite things to an electrician and a pipefitter, and
  one machine has both.
- **What others do, and why:** each trade keeps its own words, which work inside the trade.
- **What it costs:** two extra words.
- **When to choose differently:** a parts order needs the maker's own term.

### Mark the traps before opening anything

- **The advice:** find every place pressure can stay, on the diagram, first.
- **The reason:** a check valve or accumulator does its job best when the supply is off. The machine
  looks dead.
- **What others do, and why:** many bleed the supply line and watch its gauge, which is
  enough only on a circuit with no traps.
- **What it costs:** ten minutes with the diagram.
- **When to choose differently:** never. The clamp above runs on air.

### Read the rest box, then the shifted one

- **The advice:** finish one position before starting the other.
- **The reason:** a sound two-position valve rests in one, so a path through both isn't a working
  state.
- **What others do, and why:** practiced readers see both at once.
- **What it costs:** nothing.
- **When to choose differently:** a three-position valve needs all three. A proportional valve works
  between boxes, and a spool stuck partway joins ports the drawing never does.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `fs-boxes` | A box for each position | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "The number of adjacent boxes indicates whether a valve is a two or three position valve." | 2026-12-29 | 2028-12-29 |
| `fs-rest` | Lines touch the rest box | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "drawn to the normal unactuated valve position." | 2026-12-29 | 2028-12-29 |
| `fs-spring` | Usually the spring's side | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "the spring position is usually the normal position." | 2026-12-29 | 2028-12-29 |
| `fs-detent` | A detented valve stays put | [Power & Motion, 2012-01-01](https://www.powermotiontech.com/pneumatics/pneumatic-valves/article/21884993/engineering-essentials-directional-control-valves) | "Detents are locks that hold a valve in its last position after the actuating force is removed" | 2026-12-29 | 2028-12-29 |
| `fs-dashed` | Dashed is a pilot | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "Dashed lines are used to indicate a pilot signal (not mandatory)." | 2026-12-29 | 2028-12-29 |
| `fs-tee` | A tee is blocked | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "indicates that a port or 'way' is blocked" | 2026-12-29 | 2028-12-29 |
| `fs-dot` | Joined at a dot | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "Intersecting Lines are shown to be connected by using a dot" | 2026-12-29 | 2028-12-29 |
| `fs-notpiping` | Not a piping drawing | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "Schematic drawings document the machine logic only and are never to be used as a piping diagram." | 2026-12-29 | 2028-12-29 |
| `fs-nc` | A normally closed valve blocks | [Clippard](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | "normally closed (non passing) or normally open (passing)" | 2026-12-29 | 2028-12-29 |
| `fs-name` | Ports, then positions | [Norgren](https://www.norgren.com/en/resources/blog/what-is-a-pneumatic-symbol) | "the first number gives the number of ports in the valve body and the second, the number of positions" | 2026-12-29 | 2028-12-29 |
| `fs-ports` | Air port numbers | [Norgren](https://www.norgren.com/en/resources/blog/what-is-a-pneumatic-symbol) | "port 1 is supply; 2 and 4 are outlets and 3 and 5 are exhausts, for ports 2 and 4 respectively" | 2026-12-29 | 2028-12-29 |
| `fs-control` | A control names what it joins | [Norgren](https://www.norgren.com/en/resources/blog/what-is-a-pneumatic-symbol) | "Each operator is labelled (for example 12 or 14) to show the connection made between ports." | 2026-12-29 | 2028-12-29 |
| `fs-pilot` | Some pilots aren't drawn | [Power & Motion, 2020-03-30](https://www.powermotiontech.com/fluid-power-basics/pneumatics/article/21127489/untangling-pneumatic-circuit-symbols) | "Not all manufacturers add dashed lines in their symbols to identify internal air supplies to a pilot" | 2026-12-29 | 2028-12-29 |
| `fs-way` | Ways and ports | [Power & Motion, 2012-01-01](https://www.powermotiontech.com/pneumatics/pneumatic-valves/article/21884993/engineering-essentials-directional-control-valves) | "called a 2-port, 2-position valve internationally" | 2026-12-29 | 2028-12-29 |
| `fs-solid` | Pumps and compressors | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "Hydraulic pumps are shown by solid arrow heads. Pneumatic compressors are represented by hollow arrow heads." | 2026-12-29 | 2028-12-29 |
| `fs-pid` | A P&ID shows normal running | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "This is usually interpreted as the normal or primary flowpath for the system. An exception is safety systems" | 2026-12-29 | 2028-12-29 |
| `fs-tag` | Tag letters | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "FIC = flow indicating controller" | 2026-12-29 | 2028-12-29 |
| `fs-fail` | The symbol may not say | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "whether energizing the solenoid pressurizes or vents the diaphragm" | 2026-12-29 | 2028-12-29 |
| `fs-poc` | Pressure trapped on purpose | [ROSS 27 Series](https://www.rosscontrols.com/en/series/1305-27-series-pilot-operated-check-valves) | "When supply is removed, the poppet closes and traps pressure on the cylinder side" | 2026-12-29 | 2027-12-29 |
| `fs-accumulator` | Don't trust the unloader | [Power & Motion, 2011-11-21](https://www.powermotiontech.com/learning-resources/ebooks/article/21880508/fluid-power-ebook-edition-2-chapter-1-accumulator-circuits-part-1) | "NEVER ASSUME THE AUTOMATIC UNLOADING SYSTEM WORKED!" | 2026-12-29 | 2028-12-29 |
| `fs-leak` | Never by hand | [University of Minnesota, hydraulic safety](https://hsrm.umn.edu/hydraulic-safety) | "Never check for leaks using your hands." | 2026-12-29 | 2028-12-29 |
| `fs-inject` | Oil under the skin | [HSE, fluid injection](https://www.hse.gov.uk/agriculture/topics/machinery/fluid.htm) | "can be injected under the skin and lead to injury which may need amputation or major surgery." | 2026-12-29 | 2028-12-29 |
| `fs-stored` | Stored energy made safe | [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) | "shall be relieved, disconnected, restrained, and otherwise rendered safe" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Clippard, *Schematic symbols*](https://www.clippard.com/downloads/PDF_Documents/Application_and_Training/Clippard%20Schematic%20symbols.pdf) | How a valve is drawn | Copyrighted, short quotes |
| [Norgren on pneumatic symbols](https://www.norgren.com/en/resources/blog/what-is-a-pneumatic-symbol) | Names and port numbers | Copyrighted, short quotes |
| [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf), 1993, archived | P&IDs and hydraulics | US government work, quoted briefly |
| [University of Minnesota](https://hsrm.umn.edu/hydraulic-safety) and [HSE](https://www.hse.gov.uk/agriculture/topics/machinery/fluid.htm) | Injection injury | Copyrighted, and Open Government Licence, short quotes |
| [29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147), read in the eCFR as of 2026-12-01 | Stored energy | US government work |

ISO 1219 and ANSI/ISA-5.1-2024 are sold and weren't read. Rules 4, 13 and 16 to 18, the drain line
and the worked example are this module's own judgment. No good source was found for regulator
symbols.
