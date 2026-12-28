# RESEARCH RUN R79: Protecting a small company's PCs, and the first day after one is broken into

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `endpoint-protection-and-response`. The skills already hold email authentication, payment fraud and insurance questions, backups, restoring and the first day of a ransomware attack, the first hour after money is sent to a thief, Active Directory and Microsoft 365 hardening, server patching, networks, logs and people leaving. What's missing is the ordinary PC: what protects it, what's on it, and what to do in the first hours when something is wrong.

The reader is the one person who looks after IT for a company of 20 to 200 people, with no security team, often with an outside IT firm to call. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: CISA's and NIST's guides (SP 800-61, SP 800-40, the CSF small-business guide), the UK NCSC, Microsoft Learn, each security product's own documentation and license pages, the FBI's IC3 and FTC, state attorneys general on breach notice, CIS Controls, and published independent test results with their methods. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R79 · FORM: research-result v1
Save as: R79-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about what antivirus and EDR each do, whether to turn a PC off, paying a ransom, who must be told, and patching, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Microsoft Defender Antivirus is enough by itself for a home PC, and a company also needs EDR that somebody watches.
- A tool nobody watches at night does little, so a managed service (MDR) is worth more to a small company than a better product.
- Most break-ins start with a stolen sign-in or an unpatched program that faces the internet, not a clever virus.
- A PC that may be infected should be taken off the network and left on, since turning it off loses evidence.
- Browsers, PDF readers and remote-support tools go unpatched longest, because Windows Update doesn't cover them.
- Taking away local administrator rights stops more than any single product.
- The insurer and a lawyer are called before anyone cleans a machine.
- Linux desktops need less antivirus, and as much patching and sign-in care.

## Questions

1. What protects a PC: antivirus, EDR, MDR, application control (App Control for Business, AppLocker), attack surface reduction rules, removing administrator rights, disk encryption, browser and extension control, and USB rules. For each: what it stops with evidence, what it breaks, its cost for 50 PCs, who has to watch it, and its Linux equal. End with an order to do them in.
2. Knowing what's there and keeping it patched: a list of PCs, programs and owners that keeps itself current; updating programs Windows Update doesn't; how fast to patch, by CISA's exploited list; PCs that can't be patched, such as one that runs a machine; old hardware after Windows 10's end; and proof an insurer or customer accepts.
3. The first day: signs that matter, and the first hour step by step for a stolen mailbox or session, an infected PC, a lost laptop or phone, and a break-in through a remote-support tool or an outside firm. Ransomware and stolen payments are already covered: say only where these steps lead into those. Who to call and in what order, what to write down, what evidence to keep and how, what not to do, who must be told by when in the US, and how to know it's over. Give a one-page sheet that can be printed and works with every PC off.
4. Practicing and people: a one-hour tabletop exercise with a script, whether phishing tests and training change what people do, with measured results on both sides, making it safe to report a mistake, remote-support and AI-voice scams, and checking or choosing an outside IT firm or MDR service, with the questions to ask and what the contract must say.
