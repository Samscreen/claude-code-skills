---
name: manufacturing
description: "Metal fabrication: plate, wire, tool steel, plastics; drawings, DXF, cutting, bending, machining, welding, bolts, quality; stock, quotes, tariffs, work instructions, OSHA, buying and guarding machines. Read it before planning such work or a question."
license: Apache-2.0
metadata:
  reviewed: "2026-12-29"
---

# Manufacturing

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Load this for the engineering side of making metal parts: what a shop, a drawing, a weld procedure,
a mill certificate, a nesting program or an ERP screen calls a thing, what that means, and what it's
called in a metric or foreign file. It holds the glossary and the shop's practice for plate, sheet,
spring wire, tool steel and plastics: drawing them, getting the file to the cutting table, choosing,
cutting, punching, forming, rolling and welding them, bolting and coating what's built, protecting
it from wear, checking it, and the screen media made from wire and plate. It also covers the
machines themselves, buying them, starting them safely and keeping them running, and running the
shop around them: stock, quotes and shipping, safety and its records, and instructions people
follow, in an office too. `business-apps` takes the code that automates SOLIDWORKS, Excel and
Epicor; `data` takes the databases behind them. `hands-on-trades` takes the steps at the machine or
bench: someone asking how to lift, drive, measure, cut, weld, bolt or free something, now, with
their own hands. Open it first for those. A company's own words for these terms belong in its own
repository, as a map onto this glossary's IDs.

## What applies to every module

- **Name things by the standard term,** and say which standard: an ASME, AWS or ASTM word and
  its ISO or EN counterpart often name different quantities.
- **Look a term up rather than recall it,** by the way `manufacturing-terms` gives: a
  remembered definition misses the trap the glossary records.
- **Keep units with every number,** and an inch value and its metric source side by side when a
  file came in metric.
- **Take a setting from its maker:** a bend radius, preheat, heat input or cutting limit for a
  given grade and thickness comes from that mill's current data sheet; a figure here is a check
  on it, not a substitute.
- **Say what a shop must test:** where only the shop's own machine, tooling or consumable can
  settle a number, such as a K-factor or a weld procedure, say so, and give the test.
- **Write definitions in your own words:** the standards' own definitions are copyrighted;
  cite the standard and link a free source.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`manufacturing-terms`](references/manufacturing-terms.md) | What a fabrication term means, its standard and international names, its translations and traps; looking one up; adding terms; mapping a company's words onto the glossary |
| [`engineering-drawings`](references/engineering-drawings.md) | Fabrication drawings: standards, title block, tolerances, GD&T, stack-ups, bend and weld notes, foreign prints, which file governs, release review |
| [`cad-to-cut`](references/cad-to-cut.md) | Getting a part from CAD to the cutting table: flat pattern, DXF units and layers, revision, nesting, ProNest, release and first-part checks |
| [`structural-and-wear-plate`](references/structural-and-wear-plate.md) | Choosing and specifying A36, A572, A514, AR and branded wear plate: strength against hardness, purchase order content, thickness effects, EN equivalents, substitution and melt origin |
| [`plate-cutting-and-machining`](references/plate-cutting-and-machining.md) | Choosing a cutting process for structural or AR plate, the hard cut edge and when to grind it, oxyfuel preheat and delayed cracking, small parts that soften, plasma hole limits, ISO 9013, and drilling or tapping AR plate |
| [`plate-and-sheet-forming`](references/plate-and-sheet-forming.md) | Bending and rolling sheet, structural and AR plate: die opening, minimum radius by mill and direction, force and tooling load, springback, edge grinding, K-factor, gauge against decimal, galvanized bends |
| [`welding-procedures`](references/welding-procedures.md) | Which code governs (D1.1, D14.0, ISO), prequalified WPS or PQR, WPS and welder qualification, preheat, interpass and heat input on AR plate, filler and hydrogen, dissimilar joints, fatigue, visual acceptance |
| [`wear-surfacing`](references/wear-surfacing.md) | Choosing a wear surface by mechanism (AR plate, carbide overlay, hardfacing, rubber, polyurethane, ceramic), hardfacing alloys and AWS classes, check cracks, layers, buffers, G65 and buying overlay |
| [`screen-media`](references/screen-media.md) | Woven wire cloth and wire callouts, weaves, open area, self-cleaning and piano-wire screens, perforated plate, hooks, deck tension, rubber and polyurethane panels, and paired media trials |
| [`spring-wire`](references/spring-wire.md) | Grade choice (A227, A228, A313 302/304), tensile by diameter, wrap and torsion tests, hook radius and first-article bends, springback, stress relief, galvanizing and hydrogen, tool marks, callouts and certificates |
| [`tool-steel-tooling`](references/tool-steel-tooling.md) | Choosing steel for a shop's own press tooling: grade by failure mode, tough body with hard edge, buying to ASTM A681, heat treatment, decarb, EDM and grinding damage, zinc galling, struck tools |
| [`plate-rolling`](references/plate-rolling.md) | Rolling cylinders and cones on 3- and 4-roll machines: flat ends, chart basis and yield derating, minimum diameter, springback, AR and Hardox practice, rims, guarding, bend radii by grade |
| [`sheet-metal-forming`](references/sheet-metal-forming.md) | Forming 10 to 22 gauge sheet on a press brake or folder: stainless and aluminum gauges, die, radius and force by gauge, K-factor, springback, hems, offsets, holes, reliefs, zinc and stainless damage, oil canning |
| [`punching-and-perforating`](references/punching-and-perforating.md) | Punching force and press share, die clearance, minimum hole and spacing, nibbling, perforating hit order and warp, galling, stainless, burr, sharpening, punched-hole fatigue, when to cut instead |
| [`plastics-forming`](references/plastics-forming.md) | Cold and hot bending of rigid PVC: strain limits, cold weather, temperatures, heat times, radii, memory, whitening, a bend test plan; HDPE, UHMW-PE, urethane and polycarbonate |
| [`cutting-process-settings`](references/cutting-process-settings.md) | Setting plasma and oxyfuel by thickness: reading cut charts, gas and amperage, pierce limits, kerf, True Hole, bevel, consumable life, oxyfuel tips and fuel gas, preheat and postheat for thick AR |
| [`everyday-process-settings`](references/everyday-process-settings.md) | The first setting to try, and the test piece that proves it: MIG and flux-core on carbon steel, stainless, galvanized and aluminum; drill, mill, lathe and saw speeds and feeds with the rpm sums; what to tell a laser or waterjet shop |
| [`wire-welding`](references/wire-welding.md) | Welding 0.030 to 0.250 in wire to steel by TIG: wire-to-plate joints and pull tests, tungsten, current, pulse, filler (309L, never 308, to carbon), spring wire, 304 HAZ, stainless care, which code |
| [`tool-steel-and-thick-plate-welding`](references/tool-steel-and-thick-plate-welding.md) | Repair and build-up welding of hardened or annealed tool steel (D2, A2, H13, prehard), thick AR and Hardox preheat windows and austenitic-only grades, and welding plasma- or oxyfuel-cut edges |
| [`fasteners-and-finishes`](references/fasteners-and-finishes.md) | Bolt grades and swaps, torque, loosening, galvanized bolts, hot-dip galvanizing, paint, powder, pickling |
| [`shop-quality`](references/shop-quality.md) | First-piece checks, AS9102 and PPAP, gauges and calibration, mill certificates at receiving, nonconforming parts, root cause, sampling, records, ISO 9001 |
| [`machine-upkeep`](references/machine-upkeep.md) | Faults that come and go, how many clean starts prove a fix, plasma table grounding and electrical noise, what to maintain by hours, spares and machine records |
| [`machine-safety`](references/machine-safety.md) | Before a machine runs: guarding by machine and the rule that applies, press brake lasers, lockout with a set of draft forms, CE marks, noise, chromium, hydrogen over water, free OSHA help |
| [`shop-safety-program`](references/shop-safety-program.md) | Shop dangers beyond the machine, and OSHA's records: cranes, slings, shop-made lifters, forklifts, hot-work permits, gas, dust, air, chemicals, cords, injuries. Twenty draft forms in `assets/safety-forms/` |
| [`work-instructions`](references/work-instructions.md) | Work instructions, procedures and checklists people follow, shop or office: detail, pictures, translation, teaching a job, sign-off, keeping pages true, AI drafts |
| [`stock-and-material-planning`](references/stock-and-material-planning.md) | Trusting plate and hardware counts: cycle counting, tolerances, units, which remnants to keep, buying for steady or uneven demand, labels, and a script that checks a stock export |
| [`quoting-and-selling`](references/quoting-and-selling.md) | Pricing a custom job by quantity, margin or markup, what a quote says, whose terms win, steel tariffs in and out, export control, sales tax certificates, freight class, damage claims, tie-down |
| [`buying-machines`](references/buying-machines.md) | Buying a new or used shop machine: what the order says, power and fault current, floor and air, acceptance tests, holding back payment |
| [`work-methods-and-layout`](references/work-methods-and-layout.md) | How to arrange work, and what a standard time is made of: rating and allowances, work sampling, TMU, learning curves, takt and line balance, bottlenecks, Little's law, one worker on several machines, cells, aisles and layout, critical path, float, earned value, and the law on changing standards with a union |
| [`precision-measurement-and-flaw-detection`](references/precision-measurement-and-flaw-detection.md) | A part that passes here and fails at the customer, heat and error budgets, a hole pattern that won't line up, plate thickness and flatness, CMMs, strain gauges, and finding cracks: dye, magnetic particle, ultrasonic, X-ray, eddy current, who may do it |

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
