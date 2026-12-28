# RESEARCH RUN R81: A small manufacturer's public pages: website, product sheets and what they may claim

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 28 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `public-company-pages`. The skills already hold plain writing, a project's README, accessibility, web speed, visual design, search inside a company's own documents, quoting, terms of sale and tariffs, and PDF and Word from code. Nothing covers the pages customers and buyers read.

The reader looks after a website and product sheets for a manufacturer of 20 to 200 people that sells to other companies, with no marketing department. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Google Search Central and Bing's webmaster documentation, schema.org, the FTC's rules on advertising, endorsements and Made in USA claims, the ADA pages of the US Department of Justice, W3C and WCAG, US Copyright Office and USPTO pages, AI companies' crawler documentation, and peer-reviewed or published studies of how industrial buyers choose, with who paid for them. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eighteen runs, of 480 checked claims 71 were wrong in whole or part and 61 more couldn't be used, mostly versions, dates, rates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R81 · FORM: research-result v1
Save as: R81-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about search ranking, structured data, Made in USA, ADA duties for private companies, and AI search, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Buyers at other companies look for specifications, drawings, lead times and a named person before anything else.
- "Made in USA" without qualification needs all or virtually all of the product to be made here.
- A claim such as "lasts twice as long" needs proof held before it's published.
- Google doesn't punish text written with AI help, and does punish many thin pages.
- Structured data for products helps only when the page shows the same facts.
- A `llms.txt` file has no proven effect on AI search tools.
- A product sheet belongs on a web page first, with the PDF made from it.
- US courts disagree on whether a private company's website is covered by the ADA.

## Questions

1. What buyers need: evidence on what industrial buyers look for and leave over; the pages a small manufacturer should have and what each must answer; product pages and data sheets with specifications, units, tolerances and revision dates; photos of real work; and forms people finish. Include an outline of one complete product page.
2. What may be said: proof for performance and comparison claims, Made in USA and origin, certifications and standards named correctly, customer names, logos and reviews, competitors' trademarks, warranty and disclaimer wording, photos and AI-made pictures, and who should check a page before it's published. Quote the rule for each.
3. Being found: what Google and Bing say matters today, structured data, local listings, old pages and redirects, measuring without spying on visitors, consent rules, and AI answer tools: which crawlers to allow, what each does with a page, and any measured effect.
4. Keeping it right: a site one person can keep, with static, WordPress, Webflow and similar tools compared by yearly cost and upkeep; security and updates; accessibility and the legal position; one source for a specification that appears in several places; review dates; and checks a script or an AI tool can run each month.
