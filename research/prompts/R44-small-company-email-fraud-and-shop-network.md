# RESEARCH RUN R44: What small-company IT still lacks: email, payment fraud, insurance, and the shop network

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs two new modules: one on email authentication, payment fraud, insurance and the lists to keep, and one on the shop floor's network. The skills already hold Microsoft 365 and Entra ID's first settings, the order of steps when someone leaves, backup and ransomware's first day, Active Directory, NTLM, certificate services, VPN, Wi-Fi and office network segmentation, and passkeys, so leave those out. The reader is a manufacturer of 20 to 200 people with one or two people doing IT, Microsoft 365, a local Active Directory, and machine tools or cutting tables whose controllers run old versions of Windows.

## Rules

1. Primary sources first: the RFCs, Google's, Yahoo's and Microsoft's sender rules, the FBI's IC3 reports, CISA, NIST (SP 800-82, SP 1800 series), the UK's NCSC, the CA/Browser Forum's ballots, the FCC, insurers' own application forms and policy wordings, and each vendor's documentation. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R44 · FORM: research-result v1
Save as: R44-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about DMARC, wire fraud and machine networks, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Google and Yahoo have required SPF, DKIM and DMARC of bulk senders since February 2024, and Microsoft has rejected mail that fails them at its consumer addresses since May 2025. A small company below the bulk threshold still needs SPF or DKIM.
- SPF allows ten DNS lookups, and a record that goes over it fails.
- DMARC has been revised by a newer RFC that replaces the pct tag.
- Business email compromise costs US companies more than ransomware does in the FBI's reports, and a call to a number already on file, before changing any payment detail, is the control that every source names.
- US cyber policies usually cap or exclude money sent willingly after a fake message, unless social engineering cover is added.
- Public TLS certificates last at most 200 days since March 2026, 100 from March 2027 and 47 from March 2029.
- A machine controller that can't be patched belongs on its own network with only the traffic it needs, and its maker's remote access should be off until someone asks for it.
- US phone systems must let a caller dial 911 without a prefix, notify someone on site, and send a location a responder can use.

## Questions

### Priority

1. Email that arrives and can't be faked: SPF, DKIM and DMARC with the current RFCs and each big provider's rules and thresholds, quoted. Then moving DMARC to reject step by step without losing invoices from the business system, scanners and marketing tools, reading the reports with free or cheap tools, and settings specific to Microsoft 365, including domains that never send.
2. Payment fraud: how changed bank details, fake invoices, payroll changes and a hijacked supplier mailbox work, with loss figures and who gathered them. The exact written rule for a small accounts team, what the bank can do and how fast it must be told, and the first hour after money has gone.
3. Cyber insurance: what US insurers ask of a company this size, from real application forms. What voids or shrinks a claim, limits on fraud by message, what a false answer costs, and what to have on paper before a renewal.
4. Machine controllers on the network: machines with Windows XP, 7 or 10 LTSC that the maker won't let anyone patch. Separating them, getting programs to them without USB sticks or old SMB, virus checks the maker allows, vendor remote access, and backing up a controller's disk and settings with a restore tested. NIST's, CISA's and the NCSC's advice, sized for two IT people.
5. The lists that keep a small company out of trouble: hardware, software and end-of-support dates, accounts, domains, certificates and renewals, vendors and contacts, with the fewest tools that keep them true and who checks them how often. Include getting, renewing and watching public certificates automatically as lifetimes shrink.

### Standard

6. A second internet line: cable or fiber with cellular or Starlink behind it, what fails over by itself and what breaks (VPN, phones, allowed addresses, carrier-grade NAT), how to test it, and Starlink's business terms and prices.
7. Phones: Teams Phone and hosted systems for an office and a shop, the 911 rules (Kari's Law and RAY BAUM'S Act) with dates and duties, paging, and the end of copper lines for alarms and elevators.
8. Power: which equipment needs a battery behind it, sizing and battery life, clean shutdown of servers, and power problems near welders and plasma cutters.
9. A starting framework for a company this size: CIS Controls Implementation Group 1 against NIST CSF 2.0 and CISA's performance goals, and how to answer a customer's security questionnaire honestly.
