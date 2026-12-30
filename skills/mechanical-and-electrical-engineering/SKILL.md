---
name: mechanical-and-electrical-engineering
description: "Mechanical and electrical engineering: prints, faults, PLCs, motors, strength, machine parts, wear, materials, corrosion, heat, fluids, power, controls, math, and the equation or theory behind any rule. Read it before such work or a question on it."
license: Apache-2.0
metadata:
  reviewed: "2026-12-30"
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
4. **Work inside a cabinet or on a pressure line is for a qualified person,** locked out and
   proven dead. A drive stays charged after lockout: wait the time on its label, then test its DC
   bus. Ask who will do it before saying where to measure.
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

- **Units and checking:** `engineering-calculations`, before any sum someone will rely on,
  `equations-and-theory` for the equation behind it and its source, and `property-data` for a
  material's or a fluid's numbers.
- **Math:** `applied-mathematics`, then `differential-equations`, `numerical-methods` and
  `transforms-and-partial-differential-equations`.
- **Parts:** `statics-and-strength` and `dynamics-and-vibration`, then `machine-design`,
  `engineering-materials` and `fatigue-and-fracture`. For a part that moves on purpose,
  `mechanisms-gears-and-robots`.
- **Heat and energy:** `heat-transfer` and `thermodynamics-and-fluids`, then `fluid-mechanics`,
  `power-cycles-exchangers-and-hvac` and `systems-and-energy`.
- **Electrical:** `circuits-and-motors` and `circuits-logic-and-power`, then `electronics` and
  `controls-and-signals`.
- **Proving it by a test:** `designing-experiments` in `research-and-decisions`,
  `probability-and-statistics` in `data`, and `technical-reports` in `house-style` to write it up.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`reading-electrical-prints`](references/reading-electrical-prints.md) | Ladder diagrams, schematics, wiring diagrams and one-lines: tags, wire numbers, line references, contacts drawn at rest, US and IEC styles; what an emergency stop really cuts; and how an AI tool should read a print |
| [`reading-fluid-schematics`](references/reading-fluid-schematics.md) | Air, hydraulic, gas and coolant drawings: valve boxes, ports and positions, cylinders, check valves, accumulators, pilot and drain lines; what moves or stays under pressure when power or air is lost; a cylinder that won't move |
| [`plc-and-machine-networks`](references/plc-and-machine-networks.md) | Matching a wire to a PLC address, ladder contacts against real switches, sinking and sourcing, forces, saved programs, safe torque off, emergency stops in control systems, and EtherCAT devices that drop out |
| [`tracing-a-machine-fault`](references/tracing-a-machine-fault.md) | Why a machine won't start or drops out: who may test, proving a circuit and a drive dead, where to put the meter, a motor that hums or trips, splitting a circuit in half, open or short, stray voltages, tripped breakers, and marking up a print |
| [`applied-mathematics`](references/applied-mathematics.md) | Angles between plates, valleys and rotations, flat patterns, vector and multivariable calculus, matrices, curve and circle fits, optimizing and integrating, and a math library that reports success with a wrong answer |
| [`differential-equations`](references/differential-equations.md) | Ordinary and partial differential equations by hand or code: choosing a solver, stiffness, tolerances, impacts and events, boundary-value problems, stability limits, grid convergence, and proving your own code |
| [`equations-and-theory`](references/equations-and-theory.md) | Which equation, theorem, law or theory an answer rests on, what each symbol means, when it holds and fails, who says so, whether a rule of thumb is true, and filing a new one; a lookup across every field here |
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
| [`friction-and-wear`](references/friction-and-wear.md) | Why something sticks, squeals, seizes or wears out: friction coefficients, stick-slip, abrasion, galling, erosion, fretting, Archard's wear equation, what a wear test can promise, a fair wear trial, oil film and viscosity at speed, grease mixing, coatings, and reading a worn surface |
| [`chemistry-and-corrosion`](references/chemistry-and-corrosion.md) | Moles, ppm, pH, limiting amounts, reaction heat and runaway, data sheets, chemicals never to mix; corrosion rates, pits, mixed metals, stainless cracking, insulated pipe, concrete, soil, zinc life, coatings, pickling, cathodic protection, cooling and boiler water |
| [`polymers-and-rubber`](references/polymers-and-rubber.md) | Plastics, rubber, cast urethane and adhesives: glass transition, creep, Shore hardness, pad stiffness and shape factor, polyester or polyether, hydrolysis, NCO ratios, chemical charts, bonding to steel, seal and shelf life, UV, unknown plastics, hot melt burns, isocyanates |
| [`finite-elements`](references/finite-elements.md) | Finite-element simulation, FEA: element choice, locking and hourglassing, restraints, loads, bonded contact, bolts and welds in a model, mesh convergence, averaging, buckling, modes, heat stress, checking a result or someone's report, CAD simulation, CalculiX, PrePoMax, FreeCAD, code_aster |
| [`electromagnetism-and-power`](references/electromagnetism-and-power.md) | Fields and power supply: Gauss, Ampere, Faraday, skin effect, a wire as an antenna; per unit, transformers, inrush, harmonics, generators, power factor, voltage drop, breaker coordination, arc flash, grounding and bonding, ground rods, lightning, surge, electrical noise, lifting magnets |
| [`reliability-and-risk`](references/reliability-and-risk.md) | How often equipment fails and what to do about it: MTBF, bathtub curve, series, parallel and backup units, common cause, availability, planned or condition-based replacement, how many spares, FMEA and action priority, fault trees, bow-ties, risk matrices, root cause without blame, and PL and SIL in outline |
| [`transforms-and-partial-differential-equations`](references/transforms-and-partial-differential-equations.md) | Laplace and Fourier transforms, separable equations, heat, wave and Laplace equations, Bessel and Legendre, which method fits which edges: how long a thick plate takes to cool through, a panel's natural frequencies, a tank that empties, a sensor's lag, ringing near a jump |
| [`circuits-logic-and-power`](references/circuits-logic-and-power.md) | A circuit misbehaving on a machine or bench: a sensor that reads wrong, a relay or solenoid that chatters, a supply that sags, a drive that trips, a phantom voltage, phases out of balance; picking node, Thevenin, transient, phasor or logic methods and the meter or scope reading that proves each |
| [`mechanisms-gears-and-robots`](references/mechanisms-gears-and-robots.md) | Picking or fixing something that moves on purpose: a gearmotor for an indexing table, inertia ratio, backlash, a gantry that loses position or racks, a chain that jumps, a gearbox that runs hot, a linkage, cam or planetary ratio, a robot's reach, payload, grip and singularities, and the current robot standard |
| [`fluid-mechanics`](references/fluid-mechanics.md) | A pump that won't make its flow, air pressure that sags at a tool, a slow air cylinder, dust left in a duct or a weak hood, a wash, coolant or spray line, water hammer, drains, a flow meter you doubt, pipe and fitting losses, or whether a CFD study is worth it |
| [`power-cycles-exchangers-and-hvac`](references/power-cycles-exchangers-and-hvac.md) | Heating, cooling or ventilating a shop: a cold shop, makeup air, an overheating control cabinet, a chiller that trips, sweating steel or air lines, an open door, heat exchangers, boilers, engine, steam and refrigeration cycles, or the US refrigerant, furnace and SEER2 rules in force |
| [`product-design-and-process-choice`](references/product-design-and-process-choice.md) | Turning a customer's words into requirements, picking a concept, design reviews, weld or bend, casting to weldment, cutting a part's cost without weakening it, a part that keeps breaking, cast, forge, mold, machine or print by quantity, prototypes, guards, warnings |
| [`trusses-frames-and-structures`](references/trusses-frames-and-structures.md) | The forces in something that holds something up: truss, machine stand, skid, frame, beam on several supports, bracket on a column; sway and bracing, a beam that could roll over sideways, uneven feet, a member cut out, load and bending together, and holding it up while it's built or taken down |
| [`stress-and-deflection`](references/stress-and-deflection.md) | The stress inside a part and how far it moves: bent bracket, frame rail with a hole, channel that twists, panel that pops, tube that kinks, plate under pressure, thick wall, hole or notch, stress left by bending or welding, a strain gauge that disagrees with the sum; Mohr's circle, energy methods |
| [`platforms-racks-and-lifting-frames`](references/platforms-racks-and-lifting-frames.md) | Built things a rule governs: storage platform, mezzanine, stair, guardrail, changed pallet rack, canopy uplift, anchors in concrete, gantry or hoist beam, spreader bar, lifting beam, lifeline or tight cable, chains and straps on a trailer; what each must hold, what fails first, and who signs |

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
