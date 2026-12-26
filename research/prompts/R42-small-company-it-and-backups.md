# RESEARCH RUN R42: IT for a small company: Microsoft 365, Entra ID, devices, backups and people leaving

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional administrators will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs two new modules, on running Microsoft 365 and Entra ID, and on backup and recovery. The skills already hold on-premises Active Directory, Group Policy, NTLM and LDAP signing, certificate services, Windows Server upgrades, Linux administration, passkeys and two-factor codes, and Azure subscriptions and budgets, so leave those out. The reader is a company of 20 to 200 people with one or two people doing IT, a local Active Directory, Windows PCs, Microsoft 365, and one business system that runs on SQL Server.

## Rules

1. Primary sources first: Microsoft Learn and Microsoft's licensing pages, CISA and its SCuBA baselines, NIST, the UK's NCSC, the CIS Benchmarks' free pages, and each backup maker's own documentation. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R42 · FORM: research-result v1
Save as: R42-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make in PowerShell for Microsoft Graph and Exchange Online, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Security defaults and Conditional Access can't be used together, and Conditional Access needs Entra ID P1, which Microsoft 365 Business Premium includes.
- Two emergency access accounts, left out of Conditional Access and signed in with FIDO2 keys, are Microsoft's advice, and Microsoft now requires multifactor sign-in for its admin portals, those accounts included.
- Disabling a user doesn't end the sessions they already have: tokens must be revoked too, and access tokens can last about an hour unless continuous access evaluation applies.
- Microsoft 365's recycle bins and retention aren't a backup, and Microsoft sells a separate Microsoft 365 Backup.
- 3-2-1-1-0 (one copy offline or immutable, no errors on a restore test) comes from a backup maker and not from a standards body.
- Ransomware crews go for the backups first, and a backup server joined to the domain is the usual way in.

## Questions

### Priority

1. Entra ID and Microsoft 365, the first ten settings: what Microsoft, CISA's SCuBA baselines and the NCSC each ask for, quoted, with the license each setting needs: multifactor sign-in that resists phishing, legacy sign-in, admin roles, emergency accounts, consent to apps, sharing outside, mail forwarding, and audit log retention.
2. A person leaves, friendly or not: the exact order of steps for a hybrid Active Directory and Entra company, how long each takes to work, what stays signed in on a phone or an offline PC, their mailbox, files, shared passwords, app registrations, API keys and MFA devices, and what to do when the one leaving is the administrator.
3. Backup: what NIST, CISA and the NCSC say about offline and immutable copies, how often to test a restore and what counts as a test; what to back up in Microsoft 365, Active Directory and SQL Server; and how to set recovery time and recovery point targets with a small budget.
4. The first day of ransomware: CISA's and the NCSC's steps, quoted, in the order a two-person IT team can do them, with what to print and keep on paper, and published figures for how often backups were hit and restores failed, with who paid for each study.
5. Windows PCs: Intune against Group Policy for a company of this size, with current licensing; Windows LAPS, BitLocker keys, Autopatch or Windows Update for Business, local administrator rights, and what each costs to run.

### Standard

6. Mail that arrives: SPF, DKIM and DMARC with Google's, Yahoo's and Microsoft's current sender rules, and moving DMARC to reject without losing invoices.
7. Lists a small company needs: hardware, software, accounts, domains, certificates and renewal dates, with the least tooling that keeps them true.
8. Insurance and rules: what cyber insurers and, for a maker of parts, CMMC and NIST SP 800-171 ask of a company this size, from primary sources.
