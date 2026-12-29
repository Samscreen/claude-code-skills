---
name: mechanical-and-electrical-engineering
description: "Mechanical and electrical engineering: machine prints, faults, PLCs, motors, electronics, strength, machine parts, fatigue, materials, heat, fluids, controls, and the math. Read it before such a calculation, design or repair, or a question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-29"
---

# Mechanical and electrical engineering

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How machines are drawn, wired, controlled and found faulty, and the engineering under them at about
fifth-year level: strength, machine parts, materials, motors, electronics, heat, fluids, controls
and the math, with which method fits, where it stops, and how to catch a wrong answer. Part
drawings, processes, upkeep and lockout belong to `manufacturing`, and machines on the office
network, or their data in a database, to `operations`.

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
7. **The maker's manual for that model wins** over anything here, and so does the adopted code.
8. **For a calculation, give the assumptions, the units and a second check with the answer,** and
   say when it needs a licensed engineer. Compute in code where you can run it.
9. **If your organization has its own skill with company data or reference books, read it too.** It
   may hold a value or a page this one can't publish.

## What to know first

Open the earlier module too when a request leans on it.

- **Units and checking:** `engineering-calculations`, before any sum someone will rely on, and
  `property-data` for a material's or a fluid's numbers.
- **Math:** `applied-mathematics`, then `differential-equations` and `numerical-methods`.
- **Parts:** `statics-and-strength` and `dynamics-and-vibration`, then `machine-design`,
  `engineering-materials` and `fatigue-and-fracture`.
- **Heat and energy:** `heat-transfer` and `thermodynamics-and-fluids`, then `systems-and-energy`.
- **Electrical:** `circuits-and-motors`, then `electronics` and `controls-and-signals`.
- **Proving it by a test:** `designing-experiments` in `research-and-decisions`,
  `probability-and-statistics` in `data`, and `technical-reports` in `house-style` to write it up.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

| Module | Read it for |
|---|---|
| [`reading-electrical-prints`](references/reading-electrical-prints.md) | Ladder diagrams, schematics, wiring diagrams and one-lines: tags, wire numbers, line references, contacts drawn at rest, US and IEC styles; what an emergency stop really cuts; and how an AI tool should read a print |
| [`reading-fluid-schematics`](references/reading-fluid-schematics.md) | Air, hydraulic, gas and coolant drawings: valve boxes, ports and positions, cylinders, check valves, accumulators, pilot and drain lines; what moves or stays under pressure when power or air is lost; a cylinder that won't move |
| [`plc-and-machine-networks`](references/plc-and-machine-networks.md) | Matching a wire to a PLC address, ladder contacts against real switches, sinking and sourcing, forces, saved programs, safe torque off, emergency stops in control systems, and EtherCAT devices that drop out |
| [`tracing-a-machine-fault`](references/tracing-a-machine-fault.md) | Why a machine won't start or drops out: who may test, proving a circuit and a drive dead, where to put the meter, a motor that hums or trips, splitting a circuit in half, open or short, stray voltages, tripped breakers, and marking up a print |
| [`applied-mathematics`](references/applied-mathematics.md) | Angles between plates, valleys and rotations, flat patterns, vector and multivariable calculus, matrices, curve and circle fits, optimizing and integrating, and a math library that reports success with a wrong answer |
| [`differential-equations`](references/differential-equations.md) | Ordinary and partial differential equations by hand or code: choosing a solver, stiffness, tolerances, impacts and events, boundary-value problems, stability limits, grid convergence, and proving your own code |
| [`engineering-calculations`](references/engineering-calculations.md) | Making a calculation others can rely on: units, pound-force and pound-mass, significant digits, uncertainty, safety factors, independent checks, what to record, when a licensed engineer must sign, and AI tools doing engineering |
| [`statics-and-strength`](references/statics-and-strength.md) | Will it hold: reactions, frames, slings, beams, columns and shells that buckle, combined stress, bolt preload, weld fatigue, and whether a finite-element stress can be believed |
| [`dynamics-and-vibration`](references/dynamics-and-vibration.md) | Things that move or shake: linkages, cams, gears and inertia, natural frequency, mounts and springs, vibrating screens, G and stroke, coasting through resonance, balancing a fan, and measuring vibration |
| [`circuits-and-motors`](references/circuits-and-motors.md) | Three-phase power and motors: wire and overload sizing, voltage unbalance, a motor that runs hot, drives above base speed, long motor leads, bearing currents, open neutrals, harmonics, capacitors, and fault current |
| [`heat-transfer`](references/heat-transfer.md) | How hot, how fast: cooling plate or castings, preheat and weld cooling time, quenching, radiation and emissivity, infrared thermometers that read wrong, insulation, and surfaces people may touch |
| [`thermodynamics-and-fluids`](references/thermodynamics-and-fluids.md) | Compressed air, leaks and their cost, receivers, pressure and leak testing, stored energy, pumps and cavitation, cylinder gases, flames, steam and humid air, and property programs |
| [`controls-and-signals`](references/controls-and-signals.md) | Loops that hunt or overshoot, PID tuning and units, scan time, windup, filters, sampling and aliasing, vibration spectra, shield grounding, and noise from drives and plasma starts |
| [`electronics`](references/electronics.md) | Circuits on a board: data sheets, op-amps, bridges, thermocouples, RTDs, 4-20 mA, ADC accuracy, MOSFET drive and heat, regulators, capacitors under voltage, inductors, flyback, TVS, grounding, layout, ESD, isolation, termination, oscilloscope safety, lithium cells, what needs a listed product |
| [`numerical-methods`](references/numerical-methods.md) | Getting a trustworthy number out of a computer: float32 and GPU precision, comparing decimals, linear systems, least squares, sparse and iterative solvers, eigenvalues, rank, splines, roots, optimizers that stop at the start, derivatives, seeds, results that differ between machines, and undoing a blur |
| [`systems-and-energy`](references/systems-and-energy.md) | A whole machine or process: where the energy goes, whether a savings, COP or efficiency claim can be true, how fast coupled parts settle, and building, shrinking or checking a model that mixes mechanical, electrical, fluid and thermal parts; scale models, exergy |
| [`property-data`](references/property-data.md) | A number for a material or fluid: density, specific heat, conductivity, expansion, emissivity, viscosity, vapor pressure or stiffness of metals, plastics, glass, concrete, wood, air, water, steam, oils and refrigerants; converting Btu forms, interpolating, whether a table value can be trusted, and where to look up more |
| [`machine-design`](references/machine-design.md) | Sizing, choosing or fixing shafts, rolling and plain bearings, gears, belts, chains, couplings, seals, brakes, springs and power screws; bearing fits and clearance, grease amount and interval, minimum load, vibrating duty, alignment, press fits, tolerance stack-ups, reading a maker's catalog |
| [`fatigue-and-fracture`](references/fatigue-and-fracture.md) | Why a part cracked or snapped, and how long a crack has: stress-life, strain-life, notches, rainflow and damage sums, multiaxial loads, corrosion fatigue, toughness, crack growth and inspection intervals, cold brittle steel, Charpy, hydrogen cracking, creep, reading a fracture surface, keeping the evidence |
| [`engineering-materials`](references/engineering-materials.md) | Picking a metal, plastic, rubber, ceramic or coating, or why one failed: phase diagrams, hardenability, tempering ranges, stainless, duplex, aluminum and welding, cast iron, brass, creep, moisture, wear against corrosion, galvanic pairs, hardness conversion, typical and minimum values, certificates, printed parts |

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
