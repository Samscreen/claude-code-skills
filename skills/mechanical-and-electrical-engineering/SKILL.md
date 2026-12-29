---
name: mechanical-and-electrical-engineering
description: "Machine schematics and faults: electrical prints, ladder diagrams, hydraulic, air and gas drawings, PLCs, drives, EtherCAT, meter readings. Read it before reading a schematic or finding why a machine stopped, and for any question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-29"
---

# Mechanical and electrical engineering

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How machines are drawn, wired, controlled and found faulty, for the person at the machine and for
an AI tool reading its prints. Part drawings, processes, upkeep and lockout belong to
`manufacturing`, and machines on the office network, or their data in a database, to `operations`.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one that
fits before answering.

1. **Say which print, sheet and line each claim comes from,** and what couldn't be read. A
   connection nobody saw isn't reported.
2. **A print shows what was meant.** The machine shows what is. Where they differ, say so and tell
   whoever keeps the print.
3. **Stopped isn't dead.** After an emergency stop, safe torque off or a closed valve, name what
   still holds power, pressure, height or heat.
4. **Work inside a cabinet or on a pressure line is for a qualified person,** locked out. Ask who
   will do it before saying where to measure.
5. **Never suggest bypassing a safety device,** changing a machine's program or forcing a point to
   find a fault.
6. **Measure before replacing.** Give the next reading to take and what each result would mean,
   not a list of parts.
7. **The maker's manual for that model wins** over anything here.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

| Module | Read it for |
|---|---|
| [`reading-electrical-prints`](references/reading-electrical-prints.md) | Ladder diagrams, schematics, wiring diagrams and one-lines: tags, wire numbers, line references, contacts drawn at rest, US and IEC styles; what an emergency stop really cuts; and how an AI tool should read a print |
| [`reading-fluid-schematics`](references/reading-fluid-schematics.md) | Air, hydraulic, gas and coolant drawings: valve boxes, ports and positions, cylinders, check valves, accumulators, pilot and drain lines; what moves or stays under pressure when power or air is lost; a cylinder that won't move |
| [`plc-and-machine-networks`](references/plc-and-machine-networks.md) | Matching a wire to a PLC address, ladder contacts against real switches, sinking and sourcing, forces, saved programs, safe torque off, emergency stops in control systems, and EtherCAT devices that drop out |
| [`tracing-a-machine-fault`](references/tracing-a-machine-fault.md) | Why a machine won't start or drops out: who may test, proving a circuit and a drive dead, where to put the meter, a motor that hums or trips, splitting a circuit in half, open or short, stray voltages, tripped breakers, and marking up a print |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
