# RESEARCH RUN R53: Staying up when the internet, the power or the phones go

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on keeping a small manufacturer working through an outage, and dealing with a customer's security questionnaire. The skills already hold backups and ransomware's first day, Active Directory, VPN, Wi-Fi, office network segmentation, the shop floor's network, email authentication and cyber insurance, so leave those out. The reader is a US manufacturer of 20 to 200 people with one or two people doing IT, one building with an office and a shop, a cloud ERP, Microsoft 365, servers on site, and welders and plasma cutters on the same electrical service.

## Rules

1. Primary sources first: the FCC's rules and orders, Starlink's, the cellular carriers' and Microsoft's own terms, prices and documentation, router and firewall makers' documentation, UPS makers' technical papers and runtime tables, IEEE, NEMA and NFPA pages that are free to read, Energy Star, the Uptime Institute, CIS, NIST and CISA. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Don't quote or summarize iso.org or ASTM's standards: both bar AI use of their content. Name the standard and cite someone else who describes it. Never link an unofficial copy of a standard or a manual.
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R53 · FORM: research-result v1
Save as: R53-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about failover, battery sizing and emergency calls, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- When a cable or fiber line fails over to a cellular or satellite line, sessions drop and inbound connections stop, because the public address changes and cellular and Starlink's cheaper plans share addresses among customers.
- Starlink sells a public IPv4 address only on its business plans, and that address isn't guaranteed to stay the same.
- A failover that checks only whether the port is up misses an outage further up the line. It has to test an address on the internet.
- A second line from another company often runs on the same poles or conduit as the first.
- A line-interactive battery is enough for desktops and network equipment, and a double-conversion one suits servers near welders and plasma cutters.
- UPS lead-acid batteries last three to five years, less in heat, and lithium ones about ten.
- A battery behind the servers is useless in a cloud company unless the router, the switches and the carrier's box have one too.
- Since 2020 and 2021, US phone systems for several lines must dial 911 without a prefix, notify someone on site, and send a location a responder can use, and older systems are exempt only until they're substantially upgraded.
- Copper phone lines are being retired, and alarm panels and elevators are the usual things left on them.

## Questions

### Priority

1. What stops, and for how long: a method to list what each outage takes away at a company like this (internet, power, phones, one switch, the cloud ERP itself), what it costs an hour, and which things deserve money. Include work the shop can do on paper, and how that's entered afterward without errors.
2. A second internet line: cable, fiber, fixed wireless, 5G and Starlink as main and backup, with current US business prices, data caps and terms. What fails over by itself and what breaks: VPN, Teams calls, allowed-address lists, inbound services, and shared addresses. How to choose lines that don't fail together, and how to test it with a real pulled cable.
3. Power: which equipment needs a battery, sizing one from measured watts, battery types and life, clean shutdown of Windows servers and virtual hosts by a named tool, testing and replacing batteries, and whether a generator pays. Then power near welders and plasma cutters: sags, harmonics and grounding, what a UPS does about each, and when to call an electrician.
4. Phones: Teams Phone, hosted systems and a system on site for an office and a loud shop. What each does when the internet or the power is out, paging and handsets on the floor, keeping numbers, fax, and current prices. The 911 duties under Kari's Law and RAY BAUM'S Act, in the FCC's own words, with who is exempt and how to test safely.
5. The end of copper lines: the FCC's current rules and dates, how to find every line still in use, and replacements a fire alarm, burglar alarm or elevator inspector accepts.

### Standard

6. Testing the plan: what to pull and when, how often, a one-page sheet for whoever is there when IT isn't, and published findings on how often untested failover fails.
7. When the cloud service is what's down: what Microsoft's and a cloud ERP's service agreements really pay, status pages against what users see, and keeping today's schedule, drawings and customer contacts readable offline.
8. A starting security framework for a company this size: CIS Controls Implementation Group 1, NIST CSF 2.0 and CISA's performance goals compared, with the current version of each, and which to start with.
9. Answering a customer's security questionnaire honestly: the usual forms, how to answer "not yet", what a wrong answer can cost, and keeping one set of answers with evidence.
