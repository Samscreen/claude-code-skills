# RESEARCH RUN R84: Pricing, selling and shipping made-to-order metalwork

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `quoting-and-selling`, in a skill on metal fabrication. The skills already hold job costs from an ERP, quoted against actual, lead times, steel buying with melt origin, drawings and quality. Missing is how a price is built and what rules follow the product out of the door. A company's own rates and margins are never part of it.

The reader runs or works in a metal fabrication shop of 20 to 200 people in the US that buys plate, sheet, bar and wire, cuts with plasma and oxy-fuel, bends, punches, welds and assembles, and has no safety, legal or engineering department to ask. Its products are replacement parts, screens, wear plate and weldments for quarries, mines and industry, some of which may cross a border. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: government pages first (CBP, the Federal Register and USITC on tariffs, BIS and DDTC on export control, the FTC and state tax departments, FMCSA, and the Incoterms summary on ICC's free pages), then the UCC as published by Cornell's LII, trade bodies (FMA, MSCI, NTMA) and their published surveys, peer-reviewed studies of cost estimation and pricing, and carriers' own rules. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eight runs, of 218 checked claims 30 were wrong in whole or part and 28 more couldn't be used, mostly versions, dates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R84 · FORM: research-result v1
Save as: R84-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about margin against markup, tariff rates and who pays them, whether ordinary steel parts need an export license, sales tax on resale and manufacturing, and what an expired quote obliges, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Markup and margin are confused often: a 25% markup is a 20% margin.
- Setup, handling and material yield decide small jobs, and arc or cutting time decides few of them.
- A quote with a short expiry and a steel-price clause is ordinary since prices began to swing.
- Tariffs on steel and on goods made of it changed several times in 2025 and 2026, so any rate must carry its date.
- Most plain steel parts are EAR99 and need no license to most places, but the customer, the use and the country still have to be checked.
- A drawing marked ITAR or CUI limits who may see it and which computer services may hold it.
- Sales tax follows where goods are delivered, and a resale or manufacturing exemption needs the customer's certificate on file.

## Questions

1. Building a price: what goes in (material with yield and drop, setup, run time, consumables, outside work, packing, overhead by hour or by machine), markup against margin, minimum charges, quantity breaks, rush work, and the accuracy of estimates before and after comparing with finished jobs, with measured results. Give a small worked example and a tested calculator with made-up rates.
2. The quote and the order: what a quote must say (scope, revision, tolerance, finish, melt origin, delivery term, expiry, price clause), whose terms win when each side sends its own, changes after the order, customer-supplied material, first articles, follow-up that wins work with its evidence, and reading a customer's terms for what a small shop shouldn't sign.
3. Rules that follow the product: tariffs on steel and steel goods as they stand on the day you run this, with dates and who pays; country-of-origin marking and Made in USA claims; USMCA certificates; export control in plain steps (classify, screen the customer, record), ITAR and controlled technical information on ordinary computers and in AI tools; and sales tax across state lines.
4. Getting it there: less-than-truckload against full truck, freight class and what changed in it, packing heavy plate and screens, who owns damage under each delivery term, claims and their time limits, a bill of lading, tie-down duties when the shop loads its own truck, and shipping to Canada and Mexico. Say what an ERP such as Epicor Kinetic can hold for each, and what an AI tool may draft but a person must check.
