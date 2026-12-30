---
name: crushing-and-screening
description: "Crushing and screening rock, gravel, recycled concrete, topsoil: rock tests, sieves, crushers and settings, screen sizing and blinding, conveyors, hoppers, dust, plant balance, mine safety. Read it before advising on any, and for a question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-29"
---

# Crushing and screening

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How rock and other loose material is broken, sorted, moved and sold: the basics a mineral-processing
graduate knows, and what goes wrong in a working plant. The screen itself, its wire, plate, hooks
and drawings, belongs to `screen-media` in `manufacturing`. Shaking, bearings, wear and motors
belong to `mechanical-and-electrical-engineering`.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one that
fits before answering.

1. **Lock it out before anyone reaches in.** A blocked crusher, a loaded belt and a full bin all
   hold energy, and people die clearing them. Nobody enters a bin that holds material.
2. **Ask what the material is first:** rock, top size, moisture, clay, and how much is already finer
   than the cut. Without these, a size or a tonnage is a guess.
3. **Get a sieve analysis from a fair sample.** A bad sample misleads more than none.
4. **Find what limits the plant before changing anything.** More from a stage that isn't the limit
   adds nothing.
5. **Balance the tons.** What goes in comes out, and numbers that don't add up have a wrong meter,
   a wrong sample or a leak.
6. **A maker's table is for its own test rock.** Give the range, the assumptions and the trial that
   would settle it.
7. **Silica dust shortens lives.** Water, enclosure and ventilation come before a respirator.
8. **Engineering picks the machine and signs the size.** This gives the first estimate and the
   check.
9. **If your organization has its own skill with company data, read it too.** It may hold sizes,
   products or machine records this one can't publish.

## What to know first

`rock-and-particles` comes before the rest. Then `crushing` and `screening-and-sizing`, and
`bulk-solids-handling` for everything between them. `plant-flow-and-balance` puts them together.
`friction-and-wear` and `dynamics-and-vibration` hold how long parts last and why machines shake,
and `designing-experiments` how to run a fair trial. Open the earlier one too when a request leans
on it.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`rock-and-particles`](references/rock-and-particles.md) | What rock is and how its size is measured: hardness, strength and abrasiveness, Los Angeles loss, Mohs, work and abrasion index, bulk density, swell, sieve curves, P80, fineness modulus, stone sizes such as No. 57, belt and stockpile sampling, silica dust limits |
| [`crushing`](references/crushing.md) | Picking, setting and troubleshooting a crusher: jaw, gyratory, cone, impactor, roll, hammermill; reduction ratio, stages, closed-side setting, choke feed, Bond power, recirculating load, reading a capacity table, liners, packing, ring bounce, flaky stone, too many fines, tramp steel, a jam |
| [`screening-and-sizing`](references/screening-and-sizing.md) | Is a screen big enough and doing its job: efficiency tests, screen area, bed depth, which deck limits, stroke and speed, horizontal, inclined or trommel, pegged or blinded decks, wet screening, media by duty |
| [`plant-flow-and-balance`](references/plant-flow-and-balance.md) | A whole crushing, screening or washing plant: tons that don't add up, circulating load, the bottleneck, surge piles, sizes that won't sell, wash water and ponds, belt scales, rain, and whether MSHA or OSHA covers a site, down to one portable screen |
| [`bulk-solids-handling`](references/bulk-solids-handling.md) | Hoppers and bins that bridge, rathole or collapse, feeders, belt conveyors (capacity, slope, power, tracking, slip, holdbacks), chutes and transfer points, stockpiles, segregation, bucket elevators, screws, dust at transfers, and bin and conveyor safety |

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
