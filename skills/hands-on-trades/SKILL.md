---
name: hands-on-trades
description: "How to do shop work by hand, from a first day: safe work, slings, forklifts, micrometers, reading a print, torch, saw, grinder, welding, bolting up, running a mill or lathe, or freeing one after a crash. Read it before showing or telling anyone how."
license: Apache-2.0
metadata:
  reviewed: "2026-12-30"
---

# Hands-on trades

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How the work is done at the machine and the bench, for the person doing it and the lead showing
them. `manufacturing` holds the engineer's and the planner's side: which process, what setting, what
it costs.

## What applies to every module

These summarize the modules; they hold the steps, the facts and the reasons, so read the one that
fits before answering.

1. **Say what can hurt them first,** then the steps. If the answer could cost a finger, an eye or a
   life, that comes before everything else.
2. **This never replaces training.** Someone not trained on a machine, a lift or a lockout gets
   their lead, and nothing here signs them off.
3. **Guards stay on, and hands go in only under lockout.** Never help anyone around either one.
4. **The machine's, tool's or consumable's own chart wins** over any number here. A starting
   setting is a start: try it on scrap.
5. **Ask what they have in front of them:** the machine, the material, the thickness, the tag or
   the mark. Don't guess a weight, a rating or a grade.
6. **Never invent the shop's own facts:** its capacities, settings, exits, procedures or who signs.
   Leave a blank and say who fills it.
7. **Say which advice is law and which is good practice,** with the section for law.
8. **Short steps, plain words,** in the order the hands do them, with what good and bad look like.
9. **A bad part or a wrong print goes to the lead,** never quietly into the pile.
10. **If your organization has its own skill with company data, read it too.** It may hold its
    procedures and limits.

## What to know first

`safe-work-by-task` comes before any other module here. `measuring-and-layout-by-hand` and
`reading-shop-prints` come before cutting, welding, fitting or machining a part someone will use.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`safe-work-by-task`](references/safe-work-by-task.md) | Staying whole at the machine or bench: gloves or bare hands by task, welding shade by process and amps, a tingle off the torch, cutting coil bands, carrying sheet by hand, heat, exits, solvent rags, who can call stop, a job hazard sheet |
| [`rigging-and-moving-loads`](references/rigging-and-moving-loads.md) | Lifting with a crane or hoist: reading a sling tag, hitches, pull per leg by angle, chain, wire rope or web, eyebolts and shackles, hand signals, tag lines, turning a plate over, two cranes on one load, a lift plan, and who must do it: operator, rigger or engineer |
| [`forklifts-ladders-and-machine-moves`](references/forklifts-ladders-and-machine-moves.md) | Forklifts, ladders, lifts and moving machines: the daily truck check, load center past the plate, horn and people on foot, tip-over, parking, trailer chocks and dock plates, step and leaning ladders, scissor and boom lifts, an open edge, jacks, cribbing and skates under a machine |
| [`measuring-and-layout-by-hand`](references/measuring-and-layout-by-hand.md) | Reading a tape, caliper or micrometer, burning an inch, fractions to decimals or millimeters, squaring a frame by diagonals or 3-4-5, laying out holes and bolt circles, thread pitch and go/no-go gauges, dial indicator and runout, and writing readings down |
| [`reading-shop-prints`](references/reading-shop-prints.md) | Making a part from a print: views and lines, title block and revision, why nobody scales a print, hole, thread and countersink callouts, a tolerance box in plain words, full weld symbols, bend notes, a cut list, and what to do when the print is wrong or two disagree |
| [`torch-saw-shear-and-grinder`](references/torch-saw-shear-and-grinder.md) | A cutting torch's leak check, lighting and shutdown, a flashback, a hot acetylene cylinder, propane near a pit, hand plasma, squaring and shearing sheet, blade gap, saw blade teeth, grinding wheels and the ring test, deburring, hot-work checks, and what a burr or dross says is wrong |
| [`welding-by-hand`](references/welding-by-hand.md) | Welding with the gun, rod or torch in hand: cleaning, gaps, tacks, polarity, gun angle, stick and TIG basics, positions, wire that won't feed, a frame pulled out of square, using a fillet gauge, porosity, undercut and cracks, gouging out a bad weld, whose card covers what, and when a repair needs a written procedure |
| [`fitting-and-assembly`](references/fitting-and-assembly.md) | Putting it together by hand: telling inch from metric bolts by gauge, head marks, a torque wrench, crossing pattern and anti-seize, rivets and rivet nuts, dowels, keys, shims, press and shrink fits, a seized or snapped bolt, tapping without breaking the tap, and proving an assembly before it ships |
| [`machining-at-the-machine`](references/machining-at-the-machine.md) | Running a drill press, mill, lathe or CNC: gloves and chuck keys, bar out the back, tramming a head and vise, edge finding, tap drills for cut and forming taps, speeds fixed by sound and chip, chatter, wear offsets, G-code and how controls differ, a safe first run, and what to do after a crash |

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
