# Verification: R79 protecting company pcs and the first day (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited.

Checked 2026-12-28 for the module `endpoint-protection-and-response`. The table has 36 rows: 26
verified, 5 contradicted or incomplete, 3 found while checking, and 2 for what couldn't be checked or
wasn't used. cisa.gov, nysenate.gov, ftc.gov and ic3.gov refuse scripts, so those pages were read
through a page reader that quotes them. Nothing was run on Windows or against a Microsoft tenant.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| Flaws 31% of breaches, stolen sign-ins 13%, in Verizon's 2026 report | verified in a partner's release; the report itself wasn't opened | CIS |
| Defender for Business $3.00, Business Premium $22.00, paid yearly | verified, US list | Microsoft pricing page |
| 300 users, five devices each, servers extra | verified | same page; Defender for Business FAQ |
| No six-month history or advanced hunting in Defender for Business | verified | Microsoft Learn, overview |
| BOD 26-04 replaced 22-01 and binds only federal agencies | verified | CISA, the directive |
| Its dates are 3, 14 or 60 days, or the next upgrade | incomplete: the table is an image we couldn't read. The page gives 3 days and "system upgrade"; 14 and 60 are from Tenable's summary. The module gives its own dates and says so | CISA; Tenable |
| How the exploited list dates its entries now | found while checking: of 250 added since 2026-06-10, 199 have 3 days and 51 have 14 (list of 2026-12-23) | CISA's KEV data file; our count |
| The UK's NCSC advises 14 days for critical and high-risk fixes | verified; used for the module's 14 days, not a fact row | NCSC, choosing a provider |
| winget updates programs, with gaps | verified: it skips pinned programs and unknown versions | Microsoft Learn, `winget upgrade` |
| Intune's app catalog costs extra | verified; not in the module | Microsoft Learn |
| Windows 11 24H2 Home and Pro ended; 25H2 ends 2027-10-12, 26H2 2028-10-10 | verified; 24H2's date is the 13 October 2026 update day, and the page now says "End of updates" | Microsoft release information |
| Windows 10 paid updates: by year, three at most, cumulative | verified; the module says only that Windows 10 must be paid for | Microsoft Learn |
| ASR needs Defender Antivirus active | verified; it also needs real-time protection on | Microsoft Learn, ASR overview |
| ASR's editions | verified: any edition with Defender, Home included | same |
| Audit every ASR rule first | contradicted: Microsoft says the three standard rules can usually go straight to block | Microsoft Learn, ASR deployment |
| The PsExec and WMI rule and Configuration Manager | verified | Microsoft Learn, ASR reference |
| App Control on Pro, Enterprise and Education, effective on Home | verified; the module leaves editions out | Microsoft Learn |
| Smart App Control is for consumers and some small businesses | verified | Microsoft Learn |
| Remote-support tools generally don't trigger antivirus | verified | CISA AA23-025A |
| Voice cloning; call back on a known number | verified | FBI PSA250515 |
| Phishing training: 19,500 staff, limited value | verified: 1.7% on average, "only 2%" in the introduction, in absolute terms | Ho and others, 2025 |
| Voluntary embedded training made people more susceptible | verified in the abstract; not used | Lain and others |
| Defender for Endpoint supports Linux desktops, Fedora 33 to 44 | verified; Bazzite and Fedora 45 aren't named | Microsoft Learn |
| One console can therefore cover mixed fleets for this price | contradicted in part: no page says Defender for Business covers Linux desktops. Servers need an add-on | Microsoft Learn, four pages |
| Isolate, don't turn off | verified | Microsoft's ransomware playbook |
| Power down only if you can't disconnect | verified; the FTC also says don't turn machines off | CISA guide; FTC guide |
| Isolation from the console holds until you release it (implied) | contradicted: it lifts by itself after seven days | Microsoft Learn, response actions |
| Steps for a stolen Microsoft 365 account | found while checking: disable, end sessions, then methods, consents, roles, forwarding, rules | Microsoft Learn |
| A remote wipe waits for the PC | found while checking | Microsoft Learn, Intune |
| New York: 30 days from discovery; the attorney general, Department of State and State Police | verified | GBL 899-aa, nysenate.gov and newyork.public.law |
| New York: tell Financial Services too | incomplete: only a company that department regulates | same, subdivision 8(a) |
| FTC Safeguards: 500 consumers, 30 days | verified, tax preparers included | 16 CFR 314.4 and 314.2 |
| Defense contracts: 72 hours, images 90 days | verified | DFARS 252.204-7012 |
| CIRCIA isn't in effect | verified on CISA's page; the Federal Register shows no final rule | CISA; Federal Register |
| MDR beats a better product; no administrator rights beat any product; the insurer must be called first | couldn't be checked: no independent study or regulator found. The module calls the first judgment, and gives the third as advice | none |
| Other states' deadlines, consumer Windows 10 updates, Fedora's 13 months (page refused), NIST SP 800-61r3, Texas and California rules | not opened or not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R79 · FORM: research-result v1
Save as: R79-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R79: Protecting a small company's PCs, and the first day after one is broken into

For a 20–200 person company, the best-value protection on 28 December 2026 is the EDR you probably already pay for (Microsoft Defender for Business, included in Microsoft 365 Business Premium), switched fully on, plus fast patching driven by CISA's exploited list, plus removing everyday administrator rights. Behind that sits a written first-hour plan: "disconnect, don't switch off, call the insurer, keep evidence." The biggest changes since our beliefs were written: getting in through an unpatched flaw has overtaken stolen sign-ins as the most common first step in breaches, and CISA's two-week patch rule has been replaced by a 3/14/60-day risk table.

Module named: `endpoint-protection-and-response` (new). Facts also touch the ransomware first-day module (hand-off points) and `ad-m365-hardening` (sign-in steps).

**How to read the quotes.** Many official sites (cisa.gov, nist.gov, ftc.gov, cisecurity.org, computer.org) refused automated reading or returned only navigation. Each quote is tagged: **[opened]** means copied from page text I retrieved; **[MS Learn tool]** means official Microsoft Learn text returned by Microsoft's documentation tool; **[snippet]** means the wording appeared in the search engine's extract of that exact URL but I could not see it in a fetched page, so it is unverified. Treat [snippet] items as "verify before relying."

## 1. Summary

- Exploiting a software flaw is now the most common way in: 31% of breaches in Verizon's 2026 report, against 13% for stolen or guessed sign-ins. For SMBs specifically, the top vectors were "vulnerability exploitation at 26 percent and credential abuse at 13 percent," and "Ninety-six percent of ransomware victims where organizational size was known were SMBs" (Cyber Insurance News summary of the 2026 DBIR; secondary). Stolen credentials still appear somewhere in 39% of breaches, so sign-in protection stays a top job.
- CISA revoked BOD 22-01 (flat two-week deadline) when it issued BOD 26-04 on 10 June 2026. BOD 26-04 sets 3, 14 or 60 days, or "fix at next upgrade", from four questions: is it on the internet, is it on the exploited list, can the attack be automated, and does it give total control?\[1\]\[2\]\[3\] It binds only federal agencies, but it is the best public yardstick.\[4\]
- Defender for Business costs $3.00 per user per month on an annual plan, and is included in Microsoft 365 Business Premium at $22.00 (vendor list prices, US).\[5\]\[6\] For 50 users that is $1,800 a year standalone.\[7\]
- An EDR tool nobody reads is close to useless. Decide in writing who sees alerts out of hours: you, your IT firm, or an MDR service.
- Microsoft Defender for Endpoint now supports Linux desktops as generally available from version 101.26102.0001, including Fedora 33–44 and Ubuntu LTS up to 26.04, so one console can cover mixed fleets.\[8\]
- App Control for Business is licensed on Windows Pro, Enterprise and Education (policies also take effect on Home). It is the strongest single control against unknown programs and costs staff time, not licences.\[8\]
- Attack surface reduction (ASR) rules need Microsoft Defender Antivirus active. Run them in audit mode first; some business apps legitimately do what the rules block.\[8\]
- Windows 11 24H2 Home and Pro stopped getting updates on 13 October 2026; 25H2 Home and Pro end on 12 October 2027. Consumer Windows 10 ESU ended 13 October 2026;\[9\]\[10\] business ESU can run to October 2028.\[8\]
- First hour after a suspected infection: isolate the PC from the network and leave it on. CISA says power down only if you cannot disconnect; Microsoft says "isolate… but don't turn them off."\[8\]\[11\]\[12\]\[13\]\[14\]
- Every US state has a breach-notice law. Common deadlines are 30 days (Colorado, Florida, Washington) or 60 days (Texas individuals), with AG notice above 250–500 residents.\[15\]\[16\]\[17\]\[18\]\[19\] FTC-regulated financial firms, including tax preparers, report breaches of 500+ consumers to the FTC within 30 days.\[20\]\[21\]
- Phishing training changes behaviour little. A randomized study of 19,500 healthcare staff (IEEE S&P 2025) found limited value;\[22\] an ETH Zürich study of 14,773 employees (2022) found voluntary embedded training made people more susceptible.\[23\]\[24\] Spend effort on easy reporting and controls instead.
- Remote-support (RMM) tools such as ScreenConnect and AnyDesk are a favourite way in and a favourite way to stay in; CISA notes they "generally" do not trigger antivirus.\[25\] Allow only your IT firm's tool and block the rest.
- AI voice cloning is used in real impersonation scams (FBI PSA, May 2025). Any voice request for money, credentials or remote access gets a call-back on a number you already hold.\[26\]
- Fedora Docs states that "Fedora provides approximately 13 months of support for each release" (Fedora 43 ended 2 December 2026). A Linux desktop on an old release is unpatched, whatever antivirus it runs.
- MDR value, phishing-test results and admin-rights claims are where vendor statistics dominate. Treat any single vendor percentage as marketing until you see the method.

## 2. Corrections

| # | What we believed | Verdict | Correct fact and source |
|---|---|---|---|
| C1 | Most break-ins start with a stolen sign-in or an unpatched internet-facing program, not a clever virus. | **Out of date in its order; core still right.** | Verizon 2026 DBIR: vulnerability exploitation 31%, credential abuse 13% (16% without the new "pretexting" category); credential abuse appears somewhere in 39% of breaches. The 2025 DBIR had credentials first (22% vs 20%).\[27\]\[28\]\[29\] Sources: CIS press release on the 2026 DBIR; Verizon 2025 DBIR news release. |
| C2 | (Implicit) CISA's exploited-list rule is "two weeks." | **Wrong since 10 June 2026.** | BOD 26-04 replaced BOD 22-01: 3, 14 or 60 days or "next upgrade", by exposure, KEV status, automatability and impact; federal agencies on it by 7 December 2026.\[2\]\[30\] CISA's BOD 22-01 page is titled "(Revoked)".\[31\] |
| C3 | An infected PC should be taken off the network and left on, since turning it off loses evidence. | **Confirmed, with one exception.** | CISA: power down only "if you are unable to disconnect them from the network".\[14\] Microsoft: "Isolate compromised systems from the network, but don't turn them off."\[8\] Exception: if it can't be disconnected and is actively encrypting, stop the damage.\[11\]\[12\]\[32\]\[33\] Lost laptops follow other rules (Q3). |
| C4 | Defender Antivirus is enough for a home PC; a company also needs EDR that somebody watches. | **Mostly confirmed; "somebody watches" is the key condition.** | Defender for Business adds EDR for $3/user/month and is in Business Premium.\[6\] No independent 2026 test result was opened to support "enough" for home use. |
| C5 | A tool nobody watches at night does little, so MDR is worth more to a small company than a better product. | **Plausible but unproven.** | No study measuring MDR against product quality for small firms was found. NCSC MSP guidance asks about logging, alerting and incident notice but sets no 24/7 requirement (secondary summary).\[34\] A reasoned opinion, not a fact. |
| C6 | Browsers, PDF readers and remote-support tools go unpatched longest, because Windows Update doesn't cover them. | **Not found as a measured claim.** | Windows Update does not patch most third-party programs, but no source measuring "longest unpatched by category" was opened. CISA's RMM advisory confirms remote tools are an abuse path.\[25\] Keep the advice, drop "longest". |
| C7 | Taking away local admin rights stops more than any single product. | **Not found / contested.** | The common percentages are vendor figures, not verified here. Microsoft's App Control page says the Australian Signals Directorate cites application control as "one of the most effective ways" against executable malware.\[8\] Removing admin rights is necessary; no source shows it beats every product. |
| C8 | The insurer and a lawyer are called before anyone cleans a machine. | **Confirmed as practice; primary source not found.** | Policies usually require prompt notice and panel responders; check yours. No regulator text requiring this order was opened. |
| C9 | Linux desktops need less antivirus, and as much patching and sign-in care. | **Partly out of date.** | Defender for Endpoint now supports Linux desktops (GA, v101.26102.0001). Fedora Docs: "Fedora provides approximately 13 months of support for each release," so upgrades are part of patching. No study of Linux desktop malware rates was opened. |
| C10 | (Implicit) Windows 10 can stay on ESU "for a while." | **Changed.** | Consumer ESU ended 13 October 2026.\[9\] Business ESU is bought by the year, up to three years after 14 October 2025, and is cumulative: "If you decide to purchase the program in Year Two, you have to pay for Year One too."\[8\] |
| C11 | (Implicit) Phishing simulation plus training reduces clicks. | **Contested; weight of evidence against.** | Ho et al. 2025 found limited value;\[22\] Lain et al. 2022 found voluntary embedded training increased susceptibility.\[24\] Large-reduction claims come from vendors. See Q4. |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Top initial access vector, 2026 DBIR | Exploitation 31%, credential abuse 13%\[29\] | https://www.cisecurity.org/about-us/media/press-release/cis-controls-and-ms-isac-insights-featured-in-verizons-2026-data-breach-investigations-report | [snippet] "most common initial access vector, accounting for 31% of breaches" | 2026-05; read 2026-12-28 |
| 2 | Remediation in 2025 | 26% of critical vulns fully fixed; median 43 days\[29\] | same as #1 | [snippet] "only 26% of critical vulnerabilities were fully remediated in 2025" | read 2026-12-28 |
| 3 | 2025 DBIR baseline | Credential abuse 22%, exploitation 20%\[27\] | https://www.verizon.com/about/news/2025-data-breach-investigations-report | [snippet] "credential abuse (22%) and exploitation of vulnerabilities (20%)" | 2025-04-23 |
| 4 | BOD 22-01 status | Revoked; KEV still top priority\[31\] | https://www.cisa.gov/news-events/directives/bod-22-01-reducing-significant-risk-known-exploited-vulnerabilities-revoked | [snippet] "Known exploited vulnerabilities should be the top priority for remediation." | read 2026-12-28 (fetch refused) |
| 5 | BOD 26-04 | Issued 10 June 2026; 3/14/60 days or next upgrade\[2\]\[35\] | https://www.attackiq.com/2026/10/13/cisa-bod-26-04/ (secondary) | [snippet] "The highest-risk combinations must be remediated in three days" | 2026-10-13 |
| 6 | Defender for Business price | $3.00/user/month, annual\[5\] | https://www.microsoft.com/en-us/security/pricing/small-medium-business | [snippet] "$3.00 user/month, paid yearly" (vendor) | read 2026-12-28 |
| 7 | Business Premium price | $22.00/user/month, annual; up to 300 employees\[5\] | same as #6 | [snippet] "designed for up to 300 employees. $22.00 user/month, paid yearly" (vendor) | read 2026-12-28 |
| 8 | MDE supports Linux desktops | GA from v101.26102.0001 | https://learn.microsoft.com/defender-endpoint/mde-linux-prerequisites | [MS Learn tool] "now extends support to Linux desktops (GA)" | read 2026-12-28\[8\] |
| 9 | MDE Linux distros | Fedora 33–44 (x64); Ubuntu LTS to 26.04; Debian 9–13 | same as #8 | [MS Learn tool] "Fedora | 33–44 | 40–44" | read 2026-12-28\[8\] |
| 10 | MDE Linux + fapolicyd | Supported on RHEL and Fedora | same as #8 | [MS Learn tool] "FAPolicyD … is supported with Defender for Endpoint in active mode" | read 2026-12-28\[8\] |
| 11 | App Control editions | Pro, Enterprise, Education: yes | https://learn.microsoft.com/windows/security/application-security/application-control/app-control-for-business/appcontrol | [MS Learn tool] "Windows Pro | Windows Enterprise … Yes | Yes" | read 2026-12-28\[8\] |
| 12 | App Control on Home | Policies effective; cmdlets absent | https://learn.microsoft.com/windows/security/application-security/application-control/app-control-for-business/feature-availability | [MS Learn tool] "cmdlets aren't available on Home edition, but policies are effective" | read 2026-12-28\[8\] |
| 13 | App Control is not antivirus | Keep AV alongside | same as #11 | [MS Learn tool] "it's not a replacement for antivirus" | read 2026-12-28\[8\] |
| 14 | ASR dependency | Needs Defender Antivirus | https://learn.microsoft.com/defender-endpoint/attack-surface-reduction-rules-reference | [MS Learn tool] "Dependencies: Microsoft Defender Antivirus" | read 2026-12-28\[8\] |
| 15 | ASR can break legit apps | e.g. business apps spawning PowerShell | same as #14 | [MS Learn tool] "some legitimate line-of-business apps might also generate child processes" | read 2026-12-28\[8\] |
| 16 | Windows 11 26H2 | GA 2026-09-29; Home/Pro EOS 2028-10-10\[36\] | https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information | [MS Learn tool] "26H2 | General Availability Channel | 2026-09-29 | 2028-10-10" | read 2026-12-28\[8\] |
| 17 | Windows 11 25H2 | Home/Pro EOS 2027-10-12; Ent/Edu 2028-10-10\[9\] | same as #16 | [MS Learn tool] "25H2 | General Availability Channel | 2025-09-30 | 2027-10-12" | read 2026-12-28\[8\] |
| 18 | Windows 11 24H2 | Home/Pro ended; Ent/Edu to 2027-10-12\[37\] | same as #16 | [MS Learn tool] "24H2 | General Availability Channel | 2024-10-01 | End of updates | 2027-10-12" | read 2026-12-28\[8\] |
| 19 | 26H1 not for existing PCs | New devices only\[38\] | same as #16 | [MS Learn tool] "not offered as an in-place update from 24H2 or 25H2" | read 2026-12-28\[8\] |
| 20 | Windows 10 business ESU | Up to 3 years; by year, cumulative | https://learn.microsoft.com/windows/whats-new/extended-security-updates | [MS Learn tool] "maximum of three years after end of support for Windows 10" | read 2026-12-28\[8\] |
| 21 | CISA: power down only if can't disconnect | — | https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf | [snippet] "Power down devices if you are unable to disconnect them from the network"\[14\] | Oct 2023 guide\[11\]\[12\] |
| 22 | Why: memory evidence | — | https://www.cisa.gov/stopransomware/ransomware-guide | [snippet] "potential evidence stored in volatile memory."\[39\] | updated May 2023\[11\]\[12\] |
| 23 | Microsoft: isolate, don't power off | — | https://learn.microsoft.com/security/ransomware/incident-response-playbook-dart-ransomware-approach | [MS Learn tool] "Isolate compromised systems from the network, but don't turn them off."\[8\] | read 2026-12-28\[13\] |
| 24 | RMM tools evade AV | — | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-025a | [snippet] "The use of RMM software generally does not trigger antivirus or antimalware defenses." | 2023-01-25\[25\] |
| 25 | FTC Safeguards Rule notice | 500+ consumers, ≤30 days | https://www.ftc.gov/business-guidance/blog/2024/05/safeguards-rule-notification-requirement-now-effect | [snippet] "no later than 30 days after discovery – of a security breach involving the information of at least 500 consumers" | 2024-05-14\[21\] |
| 26 | All states have breach laws | 50 states + DC, Guam, PR, USVI\[40\] | https://www.ncsl.org/technology-and-communication/security-breach-notification-laws | [snippet] "All 50 states, the District of Columbia, Guam, Puerto Rico and the Virgin Islands have laws" | read 2026-12-28 |
| 27 | Texas | Individuals ≤60 days; AG ≤30 days if 250+\[15\]\[41\] | https://www.texasattorneygeneral.gov/consumer-protection/data-breach-reporting | [snippet] "affects 250 or more Texans" … "no later than 30 days after the discovery of the breach" | read 2026-12-28 |
| 28 | Colorado | Individuals and AG ≤30 days; AG if 500+\[42\] | https://coag.gov/app/uploads/2022/01/Data-Security-Best-Practices.pdf | [snippet] "notify the Department of Law within 30 days" | 2022-01 |
| 29 | Washington | Individuals and AG ≤30 days; AG if >500\[17\] | https://www.atg.wa.gov/washington-s-data-breach-notification-laws | [snippet] "This notice is also due within 30 days of discovery of the breach." | read 2026-12-28 |
| 30 | Florida | Individuals ≤30 days; AG if 500+\[16\] | https://www.myfloridalegal.com/consumer-protection/how-to-protect-yourself-data-security | [snippet] "notice to be provided to consumers within 30 days unless good cause is shown" | read 2026-12-28 |
| 31 | California | AG sample notice if >500 residents\[43\] | https://oag.ca.gov/privacy/databreach/reporting | [snippet] "security breach notification to more than 500 California residents" | read 2026-12-28 |
| 32 | New York | Most expedient; AG, DoS, State Police\[44\] | https://ag.ny.gov/resources/organizations/data-breach-reporting/shield-act | [snippet] "The disclosure must be made in the most expedient time possible" | read 2026-12-28 |
| 33 | Massachusetts | As soon as practicable; AG and OCABR, any size\[45\]\[46\] | https://www.mass.gov/doc/frequently-asked-questions-regarding-data-breach-notifications-and-changes-to-the-data-breach-notification-law-mgl-chapter-93h/download | [snippet] "reported to the AGO, the OCABR, and the resident as soon as practicable" | read 2026-12-28 |
| 34 | Phishing training RCT | 19,500 staff, 8 months, limited value\[22\]\[47\] | https://people.cs.uchicago.edu/~grantho/papers/oakland2025_phishing-training.pdf | [snippet] "simulated phishing campaigns sent to over 19,500 employees" | IEEE S&P, 2025-05-12 |
| 35 | Embedded training backfire | 14,773 staff, 15 months | https://www.research-collection.ethz.ch/server/api/core/bitstreams/89ab459f-f6b9-4f3e-b2f9-2f99ae283aed/content | [snippet] "does not make employees more resilient to phishing" | IEEE S&P 2022\[23\]\[48\] |
| 36 | AI voice impersonation | Active since April 2025 | https://www.ic3.gov/PSA/2025/PSA250515 | [opened] "malicious actors are more frequently exploiting AI-generated audio to impersonate" | 2025-05-15\[26\] |
| 37 | NIST SP 800-61r3 | Final 3 April 2025, supersedes r2\[49\] | https://csrc.nist.gov/news/2025/nist-revises-sp-800-61 | [snippet] "SP 800-61r3 supersedes SP 800-61r2 (Revision 2), Computer Security Incident Handling Guide." | 2025-04-03 |
| 38 | Fedora 43 / 44 EOL | 2026-12-02; 2027-06-02 | https://en.wikipedia.org/wiki/Fedora_Linux_release_history (secondary) | [snippet] "43 | 2025-10-28 | 2026-12-02" | read 2026-12-28\[50\] |

## 4. Findings

### Q1. What protects a PC

**Plain-language map.** Antivirus blocks known-bad files and behaviour. EDR (endpoint detection and response) records what every program does, raises alerts on suspicious chains of activity, and lets someone isolate a PC remotely. MDR is a paid service whose staff watch your EDR alerts and act, often around the clock. Application control flips the default from "everything runs unless known bad" to "only approved programs run." ASR rules are 19 narrow Windows blocks on attacker tricks, such as Word launching PowerShell (Microsoft Learn's ASR rules reference lists 3 "Standard protection rules" and 16 others, one of which, "Block Webshell creation for Servers," applies only to Exchange servers).

**Antivirus (Microsoft Defender Antivirus).** Stops commodity malware; built into Windows 11 Home, Pro and Enterprise at no cost; breaks little. Nobody needs to watch it at home; at work its alerts should feed the EDR console. For leftover Windows 10 PCs, Microsoft has said signature updates continue "through at least October 2028" (secondary: community answer quoting Microsoft).\[8\] Linux equal: ClamAV (1.5.5, 18 November 2026, secondary trackers) is an on-demand scanner,\[51\] not real-time behaviour protection; in a company, use Defender for Endpoint on Linux.

**EDR (Defender for Business / Defender for Endpoint).** Stops post-entry behaviour: credential theft, lateral movement, ransomware staging. Its most valuable feature is one-click device isolation.\[8\] Breaks little; admin tools need tuning. Cost for 50 PCs: $3 × 50 × 12 = **$1,800 per year** standalone (vendor list price, US, annual, read 28 December 2026), or included in Business Premium ($13,200 per year for 50, which also buys Intune, Entra ID P1 and Defender for Office 365).\[7\]\[52\]\[53\] Who watches: a named person or service. Linux equal: Defender for Endpoint on Linux desktops (GA from v101.26102.0001) across Fedora 33–44, Ubuntu LTS 16.04–26.04 and Debian 9–13. **Immutable distributions such as Bazzite are not on Microsoft's list.** Microsoft says customised OSes derived from supported distributions "can be installed and may function" but sit outside its validated support baseline.\[8\]

**MDR.** Closes the gap between an alert at 02:00 and a human acting on it. No independent study comparing MDR to "a better product" for small firms was found (C5), and no primary price page was opened. Contract must say what the provider may do without asking (isolate a PC, disable an account). Linux equal: the same service, if the EDR agent covers Linux.

**Application control (App Control for Business, AppLocker).** Stops unknown executables, unapproved remote-support tools and scripts. Microsoft notes "the Australian Signals Directorate, frequently cite application control as one of the most effective ways" against executable malware (MS Learn tool). Breaks any program you didn't approve, including updates from new publishers; Microsoft says failures usually stem from "business issues rather than technology challenges." App Control is licensed on Pro, Enterprise and Education; its policies take effect on all editions, but its PowerShell cmdlets are missing on Home. AppLocker policies work on all editions from Windows 10 2004 with KB5024351. App Control policies are device-wide; AppLocker can target users and groups.\[8\] Cost: included in Windows Pro; the cost is admin time, plus Intune if deployed that way. Start from Microsoft's Smart App Control example policy, or use the managed-installer and reputation (ISG) options so Intune-deployed software is trusted automatically.\[8\] Linux equal: fapolicyd on Fedora and RHEL (supported alongside Defender for Endpoint),\[8\] or SELinux/AppArmor confinement.

**ASR rules.** Stop Office macros spawning processes, executable content from email, credential theft from LSASS, vulnerable signed drivers, and untrusted programs from USB. Need Defender Antivirus active. Break business tools that spawn PowerShell; the "Office injection" rule conflicts with BeyondTrust Privilege Guard and Heimdal (Microsoft).\[8\] Audit 2–4 weeks, then Block; "Warn" lets users bypass.\[8\] Cost: included; central reporting needs Defender for Business or Endpoint. Linux equal: none direct; nearest are SELinux/AppArmor profiles.

**Removing local administrator rights.** Stops silent installs, disabling of security tools, and many privilege steps. The large percentages often quoted are vendor figures (C7). Breaks self-installed software and some old apps. Cost: free, plus helpdesk time. Windows LAPS randomises the built-in admin password per PC (not re-verified this run). Home PC: use a standard account daily and a separate admin account (the same on both systems). Linux equal: no `sudo`/`wheel` membership for daily users on company machines.

**Disk encryption (BitLocker / LUKS).** Stops data theft from a lost or stolen laptop, and usually takes the loss outside notice duties: the FTC trigger is "unencrypted" customer information (fact #25).\[54\]\[55\] Breaks recovery if keys are lost, so escrow them in Entra ID/Intune. Home versus Pro edition details were not re-verified this run. Cost: free. Linux equal: LUKS chosen at install, passphrase in the company password manager.

**Browser and extension control; USB rules.** Edge and Chrome support extension allowlists by policy through Intune or Group Policy, and Chrome/Firefox policy files work on Linux (not re-verified). For USB, the ASR rule "Block untrusted and unsigned processes that run from USB" is listed by Microsoft;\[8\] full device control (read-only, allowed IDs) is a Defender for Endpoint feature. Linux equal: USBGuard (not verified). Cost: included.

**Order to do them in (50 PCs, one IT person).** (1) Defender for Business EDR on every Windows PC, tamper and cloud protection on, named out-of-hours watcher. (2) Encrypt every laptop, keys escrowed. (3) Patch by the CISA list (Q2). (4) Remove daily admin rights; deploy LAPS. (5) ASR rules: audit, then block. (6) Extension allowlist. (7) Allow only your IT firm's remote tool; block others. (8) Full App Control allowlist. (9) USB device control. (10) Buy MDR if nobody can reliably act on alerts within an hour, day and night.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Antivirus | Defender AV built in | ClamAV on demand; MDE for companies | Defender AV enough if patched and non-admin | Feed into EDR |
| EDR | Defender for Business / MDE | MDE desktop GA (Fedora 33–44, Ubuntu to 26.04); Bazzite unsupported | Usually not needed | Needed, with a named watcher |
| App control | App Control (Pro+ licensed), AppLocker | fapolicyd, SELinux/AppArmor | Smart App Control (not re-verified) | App Control via Intune |
| ASR | Needs Defender AV | No equal | Rarely used | Audit, then block |
| Admin rights | Standard user plus LAPS | No sudo for daily users | Separate admin account | Removed by policy |
| Encryption | BitLocker | LUKS | Turn on | Enforced, key escrowed |

### Q2. Knowing what's there and keeping it patched

**A list that keeps itself current.** With PCs enrolled in Intune and onboarded to Defender, the Defender portal's device and software inventory and vulnerability view update themselves (named on vendor pricing page; detail not re-verified); owners come from Entra ID sign-ins. MDE Linux reports into the same inventory. Home PC: not needed.

**Updating what Windows Update doesn't.** Windows Update patches Windows and, optionally, Microsoft products. Third-party apps (Chrome, Firefox, Adobe Reader, Zoom, 7-Zip, remote-support tools) update through their own updaters, winget, or a paid catalogue in Intune; winget's current version was not found. On Linux the package manager covers almost everything (`dnf upgrade`, `apt upgrade`, `rpm-ostree upgrade` on Fedora Atomic/Bazzite, `pacman -Syu`) plus `flatpak update` (commands from general knowledge, not sourced this run).

**How fast.** BOD 26-04 (10 June 2026) replaced the flat two weeks. The fastest tier is 3 days, for an internet-facing system on the KEV list where exploitation can be automated and gives total control; that tier adds "forensic triage" to check for prior compromise.\[2\]\[56\] Many KEV entries get 14 days; lower-risk cases get 60 days or "next system upgrade" (CISA Table 1 via secondary sources).\[3\]\[30\] One analysis found 80% of entries added 10 June–4 October 2026 carried a three-day deadline (AttackIQ, secondary).\[35\] **Small-company rule we recommend:** internet-facing KEV items (VPN, firewall, remote-support server, web app) patched or switched off within 72 hours, followed by a check for signs of break-in; KEV items on ordinary PCs within 14 days; everything else monthly. The NCSC's "Choosing a managed service provider (MSP)" guidance (v1.0, 24 November 2025) recommends patching "within 14 days of an update being released" for critical or high-risk fixes (quoted via pk-sharma.com; secondary).

**PCs that can't be patched (e.g. one that runs a machine).** Put it on its own network segment with no internet or email, remove it from the domain if possible, block USB except a named stick, apply App Control in full allowlist mode (best suited to fixed-purpose PCs), and document the exception with an owner and review date. Windows 10 machines: business ESU, up to three years from 14 October 2025. Windows 10 LTSC/LTSB editions have their own lifecycles and are not covered by ESU (MS Learn tool).\[8\]

**Old hardware after Windows 10.** Options: business ESU for Windows 10 22H2; replacement; or Linux for staff whose apps are web-based. Microsoft recommends against installing Windows 11 on unsupported hardware (Microsoft Q&A, secondary).\[8\] The consumer ESU ended 13 October 2026, so a Windows 10 home PC is now unpatched.\[9\]

**Proof an insurer or customer accepts.** No primary insurer document was found. Practical proof: a Defender/Intune export showing EDR active on 100% of devices, MFA enforced, patch compliance, KEV closure dates and encryption status. The NCSC suggests asking an MSP for regular patch-compliance and backup-success reports (secondary summary).\[57\]\[58\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Inventory | Intune + Defender | MDE Linux or package exports | Not needed | Required |
| Third-party updates | winget / Intune / vendor updaters | Package manager covers most | Auto-update on | Managed, with reporting |
| OS version deadline | 25H2 Home/Pro ends 2027-10-12\[9\] | Fedora 44 ~2027-06-02; Ubuntu 26.04 standard to Apr 2031 (secondary)\[8\]\[59\]\[60\] | Install feature updates | IT schedules |
| Unpatchable PC | ESU / isolate / allowlist | Isolate | Replace | Documented exception |

### Q3. The first day

**Signs that matter.** High-severity EDR alerts; MFA prompts the user didn't trigger; new inbox rules that forward or delete mail; sign-ins from unusual countries; an unbooked remote-support session; security tools switched off; unknown admin accounts. Files suddenly renamed with odd extensions means ransomware: switch to that module.

**Stolen mailbox or session (first hour).** (1) Reset the password **and** revoke all sessions and refresh tokens; a password change alone does not kill a stolen session cookie (general practice; Entra steps in `ad-m365-hardening`). (2) Re-register MFA and remove unknown methods. (3) Screenshot and export malicious inbox rules and forwarding, then delete them. (4) Search sent items for fraudulent payment requests; if money moved, go to the "first hour after money is sent" module. (5) Export sign-in and audit logs now; retention is limited.

**Infected PC (first hour).** (1) Isolate it: EDR "isolate device", or pull the cable and turn off Wi-Fi. **Leave it on.** CISA: "Power down devices if you are unable to disconnect them from the network," because shutdown loses "potential evidence stored in volatile memory." Microsoft: "Isolate compromised systems from the network, but don't turn them off."\[8\]\[11\]\[12\]\[13\]\[14\]\[39\]\[61\] (2) Coordinate by phone, not company email; CISA advises out-of-band communication so attackers are not tipped off (secondary summaries).\[11\]\[33\]\[62\] (3) Photograph the screen; note time, user and what was seen. (4) Call your IT firm or MDR, then the insurer's hotline. (5) Don't run cleaners, reimage, or log in with a domain admin account on that PC.\[13\]\[63\]\[64\] (6) More than one PC encrypting: ransomware module.

**Lost laptop or phone (first hour).** The exception to "leave it on": you can't reach it. Sign the user out of all sessions, remote-lock, then wipe once you decide it won't be recovered. Confirm from the console that BitLocker/LUKS was on and the key is escrowed. Record serial number, last check-in and data held. If encrypted, notice duties usually fall away (FTC and most state triggers concern unencrypted data); confirm with counsel.

**Break-in through a remote-support tool or an outside firm.** (1) Disable the tool's account or tenant; block its executable and domains at the firewall and in App Control. (2) Rotate every credential the firm held: admin accounts, LAPS, VPN. (3) Ask the firm in writing what they saw and when; NCSC guidance says the contract should set how and when incidents are notified (secondary summary).\[58\]\[65\] (4) Hunt for other remote tools left as backdoors: CISA notes attackers use "legitimate RMM software as a backdoor for persistence" [snippet].\[25\]

**Who to call, in order.** (1) IT firm or MDR, to contain. (2) Insurer's breach hotline, before hiring anyone; panel firms are often a condition of cover. (3) Breach lawyer, usually via the insurer, so forensic work is commissioned under privilege (practice; not sourced). (4) Bank, if money moved. (5) FBI via ic3.gov or a field office. (6) Regulators and individuals, as counsel directs.

**What to write down; what evidence to keep.** A UTC timeline: who saw what and when, actions taken, by whom; devices and accounts affected; ransom note or messages as photos. Keep the running PC as it is for responders to take a memory capture and disk image.\[12\]\[33\]\[66\] Export cloud audit logs (M365, firewall, VPN, RMM) and phish email headers. NIST SP 800-61r3 (April 2025) is the current federal frame; it superseded the 2012 Rev. 2.\[67\]\[68\]

**What not to do.** Don't power off PCs you can isolate; don't reimage before evidence is taken; don't email about the incident from a possibly compromised mailbox; don't pay or negotiate yourself (ransomware module); don't announce anything before counsel.

**Who must be told, by when (US).** Every state has a law (NCSL).\[40\] From official pages, all [snippet], verify before use:

| State | Individuals | Attorney general |
|---|---|---|
| Texas | ≤60 days after determining a breach\[15\] | ≤30 days if 250+ Texans (SB 768 cut it from 60 to 30)\[41\]\[69\] |
| Colorado | ≤30 days | ≤30 days if 500+\[42\] |
| Washington | ≤30 days of discovery\[17\] | ≤30 days if >500\[17\] |
| Florida | ≤30 days unless good cause\[16\] | If 500+\[16\] |
| California | AG page gives no day count. A secondary source says SB 446 (effective 1 January 2026) set 30 calendar days, with the AG sample due 15 days after;\[70\] **not verified on a .gov page** | Sample notice if >500\[43\] |
| New York | "Most expedient time possible".\[44\] A secondary source says a 2024 amendment added a 30-day cap; **contested** | AG, Department of State and State Police via one portal; any breach requiring notice; if over 500 residents and notice is judged unnecessary, the written determination goes to the AG within 10 days\[44\] |
| Massachusetts | "As soon as practicable"\[45\] | AG and OCABR, any size\[46\] |

Federal: FTC Safeguards Rule entities (non-bank financial firms, including tax preparers and auto dealers) notify the FTC within 30 days of discovering a breach of unencrypted data on 500+ consumers (effective 13 May 2024).\[20\]\[54\]\[55\] HIPAA and SEC rules were not covered.

**How to know it's over.** The entry point is found and closed; every credential the attacker could have touched is rotated; EDR shows no new detections for a set period (we suggest 14 days; a recommendation, not a sourced standard); affected PCs are rebuilt from known-good media; notices are sent; a lessons-learned review is held (NIST SP 800-61r3 builds improvement into its profile).

**One-page sheet (print it; works with every PC off).**

```
IF YOU THINK A COMPUTER OR ACCOUNT IS HACKED — KEEP THIS ON PAPER
1. DO NOT switch the PC off. Unplug its network cable / turn off Wi-Fi.
   (Switch off ONLY if you cannot disconnect it and files are being scrambled.)
2. Don't log in, clean, or "fix" anything. Take phone photos of the screen.
3. Use your PHONE, not company email or Teams, to report.
4. CALL, in this order:
   a) IT person / IT firm: ____________ (24h: ____________)
   b) MDR service (if any): ____________  Contract #: ________
   c) Cyber insurer hotline: ____________  Policy #: ________
   d) Breach lawyer (via insurer): ____________
   e) Bank fraud line (if money sent): ____________
   f) FBI: ic3.gov / field office: ____________
5. WRITE DOWN (time, what you saw, who you told) on the back of this sheet.
6. Lost laptop/phone: call IT at once — they will lock and wipe it.
7. Strange call asking for money, passwords or remote access, even in a
   familiar voice? Hang up and call back on a number you already have.
Do not pay anyone. Do not post about it. Management speaks for the company.
```

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Isolate | EDR isolate or unplug | MDE isolate (if onboarded) or unplug | Unplug, leave on | EDR isolate |
| Lost device | Intune lock/wipe; BitLocker | LUKS; remote wipe needs MDM (not verified) | Account sign-out | Intune, key escrow |
| Notify | — | — | Bank, IC3 | Insurer, counsel, state AG, FTC if covered |

### Q4. Practicing and people

**One-hour tabletop (script).** Participants: owner or MD, finance lead, IT person, IT firm contact, office manager. A facilitator reads injects; one person keeps time and notes.

- 0:00–0:05 Rules: no blame, phones as in real life, paper sheet only.
- 0:05–0:15 **Inject 1.** "Monday 07:40. A colleague of the finance lead gets an odd Teams voice message from 'the MD' asking for an urgent supplier payment. The MD is on a flight." Who verifies, and how? (Expected: call-back on a known number; the FBI PSA says to "independently identify a phone number.")\[26\]
- 0:15–0:30 **Inject 2.** "08:10. EDR emails a high-severity alert: unknown remote-support tool on the receptionist's PC, session active." Who receives that email at 08:10? Who can isolate? Is the PC powered off? (Expected: isolate, don't power off.) Is the insurer's number on paper?
- 0:30–0:45 **Inject 3.** "09:00. The IT firm says their own remote tool account may have been used." What must they tell us under the contract, and when? Which credentials do we rotate? Do we have the logs?
- 0:45–0:55 **Inject 4.** "A customer spreadsheet was on that PC: 600 customers in Texas and Colorado." Which deadlines apply (Texas AG at 250+ within 30 days; Colorado 30 days at 500+)?\[41\]\[71\] Who decides? Was the laptop encrypted?
- 0:55–1:00 Three fixes, with owners and dates.

**Do phishing tests and training change what people do?**
- *Against:* Ho et al., "Understanding the Efficacy of Phishing Training in Practice," IEEE S&P 2025 (DOI 10.1109/SP61157.2025.00076). An 8-month randomized controlled trial: ten simulated campaigns to more than 19,500 UC San Diego Health employees. The authors conclude current programmes "are unlikely to offer significant practical value" [snippet].\[22\] Interactive embedded training users had "a 19% reduction in phishing failure rates if they previously completed the training (OR = 0.809, 95% CI: (0.730, 0.896))," but the overall effect was "a statistically-significant reduction in average failure rate, but of only 2%," and most users spent minimal time on the material (Ho et al., sysnet.ucsd.edu copy of the paper). Its findings align with Lain et al.
- *Against:* Lain, Kostiainen and Čapkun, "Phishing in Organizations," IEEE S&P 2022: 15 months (July 2019–October 2020), 14,773 employees. Voluntary embedded training "does not make employees more resilient" and made them more susceptible [snippet]. Crowd-sourced employee reporting proved practical for fast detection.\[23\]\[24\]\[48\]\[72\]
- *For (partial):* Lain et al., CHI 2024 (arXiv 2409.01378): the effect comes from periodic "nudging" reminders rather than training content [snippet].\[73\]
- Vendor click-rate claims were not treated as evidence (rule 11).
- **Recommendation:** a light annual briefing (insurers often require one), a one-click report button, and measuring how fast reports arrive rather than click rates. Put the money into MFA, App Control and call-back rules.

**Making it safe to report a mistake.** A public policy: "Report within 15 minutes and you will never be disciplined for clicking." Thank reporters visibly. Employee reports are a fast detection source (Lain et al. 2022),\[72\] which only works if people aren't afraid to report.

**Remote-support and AI-voice scams.** Two rules close most of this. (1) Staff never install or approve a remote session they didn't request through the helpdesk; CISA's RMM advisory recommends allowlisting approved RMM tools and blocking portable versions [snippet].\[74\] (2) Voice or video requests for money, credentials or MFA codes are verified by call-back on a number already held. The FBI also recommends "a secret word or phrase" for families [opened],\[26\] which works for a finance team too.

**Checking or choosing an outside IT firm or MDR.** Questions, from NCSC "Choosing a managed service provider" (snippet and secondary summaries) plus CISA AA23-025A: Which certifications (Cyber Essentials Plus, ISO 27001, SOC 2), and does their scope cover our service? Does every technician use a named account with MFA, and which remote tool do you use and how is it locked down? What is your patch policy for critical/high flaws (compare 14 days, and 72 hours for internet-facing KEV)? Who watches our alerts at night and weekends, how fast, and what may you do without asking? Are security logs kept, for how long, and can our insurer's responders access them? How and when will you tell us if *you* are breached? Have you had a material breach? Who are your subcontractors?\[75\]\[76\]\[77\]\[78\]

**What the contract must say.** Scope listing every device and account; security SLAs separate from helpdesk SLAs; incident notice within a set number of hours; log retention and our right to logs; right to audit; liability and the provider's own cyber cover; subcontractor flow-down; exit terms returning admin credentials, documentation and data within set days; MFA on all provider access; one named remote-support tool only.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Tabletop | The same on both | The same on both | Family "secret word" | Annual, 1 hour |
| Phishing training | The same on both | The same on both | n/a | Light; measure reporting |
| RMM control | App Control/AppLocker block | fapolicyd (not verified for RMM) | Never accept unsolicited support | Single approved tool |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Microsoft Defender Antivirus | Built-in AV | Platform version not found | Monthly | Built in; `Get-MpComputerStatus` (not sourced) | n/a | Included with Windows; free | MS Learn |
| Defender for Business | EDR + AV management | Service | n/a | Onboard via Intune or portal script | Onboard via MDE Linux deployment tool | Paid: $3/user/month annual (vendor)\[6\] | microsoft.com pricing |
| Defender for Endpoint on Linux | AV + EDR on Linux servers/desktops | ≥101.26102.0001 for desktop GA | Dec 2026 (per MS Learn) | n/a | Defender deployment tool script (Microsoft-recommended); `mdatp health` | Paid via Defender licence | MS Learn\[8\] |
| App Control for Business | Allowlisting | Part of Windows | n/a | Intune policy or App Control Wizard | Equal: fapolicyd | Included with Pro/Ent/Edu | MS Learn |
| AppLocker | Per-user allowlisting | Part of Windows | n/a | Group Policy / Intune OMA-URI | n/a | Included | MS Learn |
| ClamAV | On-demand AV scanner | 1.5.5 (1.4.7 LTS) | 2026-11-18 | Windows build exists (not verified) | `dnf install clamav` / `apt install clamav` (not sourced) | GPL-2.0; free for work | secondary trackers\[51\]\[79\] |
| Windows 11 | OS | 26H2 (build 26300)\[36\] | 2026-09-29 | Windows Update | n/a | Commercial licence | MS Learn\[8\] |
| Ubuntu | OS | 26.04 LTS (26.04.1) | 2026-04-23 (26.04.1: 2026-08-27) | n/a | `sudo apt update && sudo apt upgrade` (not sourced) | Free | secondary\[60\] |
| Fedora | OS | 45 (44 supported) | 2026-11-03 (secondary) | n/a | `sudo dnf upgrade --refresh` (not sourced) | Free | secondary\[80\] |
| winget | Third-party app updates | Not found | Not found | `winget upgrade --all` (not sourced) | n/a | Not verified; free | not found |

## 6. Changing in the next 12 months

- **2027-10-12:** Windows 11 25H2 Home/Pro and 24H2 Enterprise/Education end of updates.\[8\]\[9\]\[37\] **Flag: within 12 months.** Move to 26H2 during 2027.
- **~2027-06-02:** Fedora 44 end of life (secondary; about four weeks after Fedora 46).\[59\]\[81\] **Flag.**
- **2027-08-15:** ClamAV 1.4 LTS end of security support (secondary).\[51\] **Flag** if you pin LTS.
- **April 2027:** Ubuntu 22.04 LTS standard support ends (secondary: Ubuntu MATE table; Ubuntu's own page not opened).\[82\] **Flag.**
- **October 2027:** end of Windows 10 business ESU Year 2; Year 3 runs to October 2028 (MS Learn "maximum of three years"; exact dates not opened).\[8\] **Flag** for budget.
- **Done 7 December 2026:** federal agencies on BOD 26-04 timelines.\[30\] Expect insurers and customers to start quoting 3/14-day KEV expectations (our inference).
- **Already passed:** Windows 10 consumer ESU and Windows 11 24H2 Home/Pro ended 2026-10-13; Windows 11 23H2 Enterprise ended 2026-11-10 (secondary);\[9\]\[83\] Fedora 43 ended 2026-12-02; MDE on Amazon Linux 2 ARM64 deprecated 2026-10-31.\[8\]\[84\]
- **Rolling out:** tamper protection in audit mode for MDE on Linux, on by default with "gradual rollout beginning in early December 2026" (MS Learn tool).\[8\]
- **Within 6 months:** no announced Windows 11 feature release (annual releases come in the second half of the year, per MS Learn).\[8\] Fedora 46 is expected around April–May 2027 (inferred from cadence, not sourced).

## 7. Common mistakes

- **"Antivirus and EDR are the same thing."** Antivirus blocks known-bad things on one PC; EDR records behaviour, alerts, and lets someone isolate and investigate across all PCs. AI assistants often say "Defender is enough for business"; the free Defender Antivirus has no central console or EDR timeline, which is Defender for Business or Endpoint.
- **"App Control replaces antivirus."** Microsoft says it is "not a replacement for antivirus."\[8\]
- **"Turn the PC off immediately."** Wrong as a default: isolate and leave it on; power down only if you cannot disconnect it (CISA, Microsoft).\[11\]\[13\]\[14\]
- **"Paying the ransom gets your data back and ends it."** Covered in the ransomware module. The 2026 DBIR reports 69% of ransomware victims refused to pay (Keepnet citing "Verizon 2026 DBIR, p. 11"; TechTarget and SpyCloud agree, adding a median ransom paid of $139,875, down from $150,000, and non-payment up from 65% in 2025; all secondary), so refusal is common.
- **"Only big breaches must be reported."** Massachusetts requires AG and OCABR notice for any breach, and New York for any breach requiring resident notice; Texas's AG threshold is 250;\[41\]\[44\]\[46\] FTC-covered firms report at 500.
- **"Patch within 30 days" or "CISA says two weeks."** Out of date: BOD 26-04 uses 3/14/60 days;\[2\] internet-facing KEV flaws should be handled in days, with a compromise check.
- **"Windows 11 is supported, so we're fine."** Each version has its own end date; 24H2 Home/Pro is already unsupported.\[8\]\[83\]
- **"Linux doesn't need security tooling."** Linux desktops still need patching (Fedora Docs: "Fedora provides approximately 13 months of support for each release"), encryption and sign-in care; companies can now put them under MDE.
- **"Phishing simulations will fix clicking."** Two large controlled studies found little or negative effect.
- **AI assistants and coding agents (all of them).** Across Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor and local models: training data has a cut-off, so they often repeat the old two-week KEV rule, outdated Windows end dates or pre-2026 DBIR ordering, and can state vendor statistics as facts. Check every version, date or deadline against the sources here. During an incident, don't paste customer data, logs with personal data, or credentials into any assistant your company hasn't approved for such data. Vendor-specific differences (data retention, enterprise controls) were **not covered**; none was verified for any one vendor.

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| CISA (directives, advisories, #StopRansomware) | US federal work; generally public domain in the US (17 U.S.C. §105; not re-verified per page) | Yes | Yes | n/a | "Source: CISA" plus URL; no implied endorsement |
| NIST SP 800-61r3 | US government work (not re-verified) | Yes | Yes | n/a | NIST SP 800-61r3, DOI 10.6028/NIST.SP.800-61r3 |
| FTC, FBI/IC3 | US government works | Yes | Yes | n/a | Agency plus URL |
| Microsoft Learn | Commonly CC BY 4.0, code samples MIT (not verified for these pages) | Brief quotes | Yes | Only if marked MIT (verify) | "© Microsoft, Microsoft Learn" plus URL |
| Microsoft pricing pages | Microsoft copyright | Brief factual quote | Yes | No | Microsoft, URL, date read |
| Verizon DBIR (via CIS press release) | Copyright Verizon / CIS | Brief quote (fair use) | Yes | No | "Verizon 2026 DBIR" via CIS URL |
| NCSC (UK) | Most content OGL v3.0 (not verified for this page) | Yes | Yes | n/a | "Contains public sector information licensed under the OGL v3.0" |
| Ho et al. 2025; Lain et al. 2022 | © IEEE (author/repository copies) | Brief quote | Yes | No | Full citation plus DOI |
| State AG pages; NCSL | State works (status varies); © NCSL | Brief quote | Yes | No | Publisher plus URL |
| Secondary trackers and blogs (AttackIQ, latestat.com, Wikipedia, etc.) | Various; Wikipedia CC BY-SA 4.0 | Avoid; use as pointers | Yes, labelled secondary | No | Name plus URL, labelled secondary |

## 9. Not found, contested, not covered

**Pages that refused or returned no text (what I hoped to find):** cisa.gov BOD 22-01 page (revocation notice and BOD 26-04 Table 1); cisa.gov #StopRansomware HTML guide (Step 1 isolation wording); media.defense.gov AA23-025A PDF (full RMM mitigations); cisecurity.org DBIR press release (JavaScript only); computer.org Ho et al. abstract (exact effect sizes); csrc.nist.gov news (navigation only); ftc.gov Safeguards blog (navigation only); microsoft.com Defender for Business page (the five-devices-per-user and 300-user limits, seen only in secondary sources).

**Not found:** an independent 2026 AV-TEST/AV-Comparatives result for Defender with method; MDR prices from a primary page; any study showing MDR beats a better product; a measurement of which software categories stay unpatched longest; a non-vendor figure for admin-rights removal; insurer evidence requirements from an insurer's own document; current winget and Defender platform versions; Bazzite support status with any EDR vendor; BitLocker edition rules on Home (not re-verified); California SB 446's 30-day rule on a .gov page.

**Contested:** New York's deadline ("most expedient" on the AG page vs a secondary claim of a 30-day cap); California's deadline (AG page vs SB 446 claim); phishing training (academic RCTs show little or negative effect, vendors claim large reductions, CHI 2024 suggests a small nudging effect); Fedora 43 EOL (2 December 2026 per release-engineering notice, reported secondarily, vs the earlier scheduled 9 December).\[85\]\[86\]

**Not covered:** HIPAA, SEC 8-K and other sector rules; mobile MDM depth; macOS; vendor-specific AI data handling; detailed Intune steps; third-party patching tool costs; Windows LAPS and BitLocker re-verification; USBGuard and SELinux specifics for Bazzite or Arch.

**Changes for the receiving session:** add facts #1–#38 to `endpoint-protection-and-response`; replace any "two weeks for KEV" text in `server-patching` with BOD 26-04 tiers; add the "isolate, don't power off" quotes and the state notice table to the ransomware first-day module's hand-off section.

## Sources

1. [What Is BOD 22-01? The Revoked CISA KEV Directive](https://www.nullify.ai/glossary/bod-22-01)
2. [CISA BOD 26-04: Risk-Based Patch — Change Risk Intel](https://changeriskintel.com/posts/cisa-bod-26-04-risk-based-remediation-cabs/)
3. [CISA BOD 26-04: New KEV Deadlines and Forensic Triage](https://safeguard.sh/resources/blog/cisa-bod-26-04-kev-remediation-timelines-forensic-triage)
4. [AI-Era Compliance: Executive Order and CISA BOD 26-04](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-executive-order-cisa-bod26-04-complianc/)
5. [Microsoft 365 Security Pricing for Business](https://www.microsoft.com/en-us/security/pricing/small-medium-business)
6. [Microsoft Defender for Business Pricing 2026: \$3 a User or Business Premium?](https://cyberpresso.com/blog/microsoft-defender-for-business-pricing)
7. [Microsoft Defender for Business pricing, every plan](https://endpointindex.com/research/microsoft-defender-for-business-pricing/)
8. Microsoft Learn
9. [Windows 11 24H2 Support Ends October 13, 2026: Upgrade to 25H2](https://windowsforum.com/news/windows-11-24h2-support-ends-october-13-2026-upgrade-to-25h2.439828/)
10. [Windows 11 end of support: dates, editions, and upgrade guide (2026) - Techdows](https://techdows.com/windows-11-end-of-support-dates-editions-and-upgrade-guide-2025.html)
11. [Ransomware Recovery Steps: The First 72 Hours](https://eurokommerz.at/blog/ransomware-recovery-first-72-hours/)
12. [What to Do If You Get Ransomware](https://redrockit.com/blog/what-to-do-if-you-get-ransomware.html)
13. [Ransomware Attack: What to Do in the First 60 Minutes](https://ransomware-reverse.de/en/magazine/ransomware-first-60-minutes/)
14. [TLP:CLEAR #StopRansomware Guide Publication: October 2023](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf)
15. [Identity Theft Enforcement And Protection Act](https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-privacy-rights/identity-theft-enforcement-and-protection-act)
16. [How to Protect Yourself: Data Security](https://www.myfloridalegal.com/consumer-protection/how-to-protect-yourself-data-security)
17. [Washington’s Data Breach Notification Laws](https://www.atg.wa.gov/washington-s-data-breach-notification-laws)
18. [Data Privacy](https://coag.gov/file-a-complaint/data-privacy-data-breach/)
19. [2022 Security Breach Legislation](https://www.ncsl.org/technology-and-communication/2022-security-breach-legislation)
20. [FTC's 30-Day Breach Notification Rule for Tax Firms](https://verito.com/blog/ftc-safeguards-breach-notification-30-day-rule/)
21. [Safeguards Rule notification requirement now in effect](https://www.ftc.gov/business-guidance/blog/2024/05/safeguards-rule-notification-requirement-now-effect)
22. [Understanding the Efficacy of Phishing Training in Practice](https://www.computer.org/csdl/proceedings-article/sp/2025/223600a076/21B7RjYyG9q)
23. [ETH Library Phishing in Organizations: Findings from a Large-Scale and](https://www.research-collection.ethz.ch/server/api/core/bitstreams/89ab459f-f6b9-4f3e-b2f9-2f99ae283aed/content)
24. [Phishing in Organizations: Findings from a Large-Scale and Long-Term Study](https://www.computer.org/csdl/proceedings-article/sp/2022/131600b199/1FlQL20L5AI)
25. [Protecting Against Malicious Use of Remote Monitoring and Management Software](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-025a)
26. [Internet Crime Complaint Center (IC3) | Senior US Officials Impersonated in Malicious Messaging Campaign](https://www.ic3.gov/PSA/2025/PSA250515)
27. [Verizon’s 2025 Data Breach Investigations Report: Alarming surge in cyberattacks through third-parties](https://www.verizon.com/about/news/2025-data-breach-investigations-report)
28. [Verizon DBIR 2026: How to Read and Use the Report](https://nhimg.org/verizon-dbir-guide)
29. [CIS Controls and MS ISAC Insights Featured in Verizon’s 2026 Data Breach Investigations Report](https://www.cisecurity.org/about-us/media/press-release/cis-controls-and-ms-isac-insights-featured-in-verizons-2026-data-breach-investigations-report)
30. [How Due Dates in the CISA Known Exploited Vulnerabilities Catalog Work Under BOD 26-04](https://pyramidsystems.com/insights/blog/cisa-known-exploited-vulnerabilities-catalog-explained)
31. [BOD 22-01: Reducing the Significant Risk of Known Exploited Vulnerabilities (Revoked)](https://www.cisa.gov/news-events/directives/bod-22-01-reducing-significant-risk-known-exploited-vulnerabilities-revoked)
32. [How to Respond to a Ransomware Attack · PlayCISO](https://playciso.com/guides/how-to-respond-to-a-ransomware-attack)
33. [The First 24 Hours of an Enterprise Ransomware Incident](https://www.infosectoday.io/the-first-24-hours-of-an-enterprise-ransomware-incident/)
34. [NCSC IT Provider Guidance for Small Businesses](https://www.wavex.co.uk/insights/ncsc-it-provider-guidance-small-business)
35. [CISA BOD 26-04: A New Approach to Vulnerability Prioritization - AttackIQ](https://www.attackiq.com/2026/10/13/cisa-bod-26-04/)
36. [Windows 11 Release Date and Every Version Since 2021](https://betanews.com/article/windows-11-upgrade-guide/)
37. [Windows 11 End of Support: Version-by-Version Dates (2026)](https://licencehouse.com/blogs/guide/windows-11-end-of-support-dates)
38. [Windows 11 Support Timeline: End Dates for 24H2, 25H2 and 26H1](https://www.itechguides.com/windows-11-support-timeline-what-you-need-to-know/)
39. [#StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide)
40. [Summary Security Breach Notification Laws](https://www.ncsl.org/technology-and-communication/security-breach-notification-laws)
41. [Data Breach Reporting](https://www.texasattorneygeneral.gov/consumer-protection/data-breach-reporting)
42. [Data Security Best Practices](https://coag.gov/app/uploads/2022/01/Data-Security-Best-Practices.pdf)
43. [Data Security Breach Reporting](https://oag.ca.gov/privacy/databreach/reporting)
44. [SHIELD Act](https://ag.ny.gov/resources/organizations/data-breach-reporting/shield-act)
45. [www.mass.gov](https://www.mass.gov/doc/frequently-asked-questions-regarding-data-breach-notifications-and-changes-to-the-data-breach-notification-law-mgl-chapter-93h/download)
46. [Breach Notification Laws in All 50 States](https://jeffapierson.com/journal_tools/issues/69-privacy-data-security-laws/09-breach-notification-laws-in-all-50-states.html)
47. [Understanding the Efficacy of Phishing Training in Practice Grant Ho⋄†](https://people.cs.uchicago.edu/~grantho/papers/oakland2025_phishing-training.pdf)
48. [Phishing in Organizations: Findings from a Large-Scale and Long-Term Study](https://www.nhn.no/tjenester/helsecert/webinarer/_/attachment/inline/bf15ece3-ffdf-4333-b3b9-47a9ce51091e:372383e48fafbe3c45e820e9afdc970fecf8960a/2112.07498v1.pdf)
49. [Official websites use .gov](https://csrc.nist.gov/news/2025/nist-revises-sp-800-61)
50. [Fedora Linux release history](https://en.wikipedia.org/wiki/Fedora_Linux_release_history)
51. [ClamAV latest version 1.5.5, LTS 1.4.7 & EOL dates — latest@](https://latestat.com/clamav)
52. [Defender for Business Review 2026: Pricing, Pros, Cons](https://cyberpresso.com/reviews/microsoft-defender-for-business-review)
53. [Microsoft Defender for Business: Features, Cost, and Setup](https://coastalgrowthco.com/blog/microsoft-defender-for-business-small-business/)
54. [FTC Safeguards Rule breach notification: how to file](https://s90.com/insights/ftc-safeguards-rule-breach-notification-form)
55. [FTC Safeguards Rule: What Your Business Needs to Know](https://cnicsolutions.com/compliance-it-governance/ftc-safeguards-rule/)
56. [CISA BOD 26-04 Explained: How to Prioritize Security Based on Risk](https://swimlane.com/blog/cisa-bod-26-04-prioritizing-security-updates-based-on-risk/)
57. [MSP Risk Assessment Guide: Assess Your Provider](https://nhimg.org/msp-risk-assessment-guide)
58. [Choosing a managed service provider (MSP)](https://www.ncsc.gov.uk/sites/default/files/2026-06/Choosing-a-managed-service-provider-MSP.pdf)
59. [Fedora 44 download, release date and what's new](https://onlinux.site/fedora/44/)
60. [Ubuntu 26.04 LTS Features: Kernel 7.0, GNOME 50](https://computingforgeeks.com/ubuntu-2604-lts-features/)
61. [Ransomware Attack? What to Do in the First Hour](https://cyberunit.com/insights/first-hour-after-ransomware-attack-small-business/)
62. [How do ransomware attacks unfold, and what do you do first?](https://safeguard.sh/resources/blog/ransomware-attacks-how-they-unfold-and-what-to-do-first)
63. [Ransomware Through VPN or RDP: What to Do First and How to Recover](https://www.cloudspress.com/ransomware-via-vpn-or-rdp-the-first-steps-to-contain-investigate-and-recover/)
64. [NOTABLE INCIDENTS Water Treatment Facility: Control System Anomalies](https://www.cisa.gov/sites/default/files/Monitors/ICS-CERT_Monitor_May-Aug2014.pdf)
65. [Choosing an MSP? Five Questions To Ask](https://www.evolvenorth.com/choosing-an-msp-five-questions-to-ask/)
66. [TLP:CLEAR](<https://www.cisa.gov/sites/default/files/2023-05/StopRansomware_Guide_508c%20(1).pdf>)
67. [NIST Revises Incident Response Guidance Around CSF 2.0](https://samsearch.co/government-contracting-news/nist-revises-incident-response-guidance-around-csf-20-252354)
68. [Official websites use .gov](https://csrc.nist.gov/projects/incident-response)
69. [capitol.texas.gov](https://capitol.texas.gov/tlodocs/88R/billtext/html/SB00768F.htm)
70. [State Privacy, Breach Notice and Data Security Laws: What Bites on a Business](https://jeffapierson.com/journal_tools/issues/73-smb-privacy-security-management/07-state-privacy-and-breach-laws.html)
71. [Colorado’s Consumer Data Protection Laws: FAQ’s for Businesses and Government Agencies](https://coag.gov/resources/data-protection-laws/)
72. [\[PDF\] Phishing in Organizations: Findings from a Large-Scale and Long-Term Study](https://www.semanticscholar.org/paper/Phishing-in-Organizations:-Findings-from-a-and-Lain-Kostiainen/372383e48fafbe3c45e820e9afdc970fecf8960a)
73. [Content, Nudges and Incentives: A Study on the Effectiveness and Perception of Embedded Phishing Training](https://arxiv.org/html/2409.01378)
74. [RMM Tool Security Guide: Allowlisting, Detection, MSPs](https://nhimg.org/rmm-tool-security-guide)
75. [Choosing a managed service provider (MSP)](https://www.ncsc.gov.uk/guidance/choosing-a-managed-service-provider-msp)
76. [Choosing a Secure MSP: A Small Business Guide](https://nhimg.org/choosing-a-secure-msp-for-small-business-guide)
77. [Choosing an IT provider: the NCSC checklist for small businesses](https://www.turtletechnologies.co.uk/blog/choosing-an-it-provider-the-ncsc-checklist-for-small-businesses)
78. [SOC As A Service: How To Choose The Right Managed Security Provider](https://em360tech.com/tech-articles/soc-service-how-choose-right-managed-security-provider)
79. [Cisco Systems ClamAV releases, versions & end-of-life (EOL)](https://www.versio.io/en/product-release-end-of-life-eol-cisco-systems-clamav.html)
80. [Fedora server on a VPS: the 13-month clock · SSD Nodes](https://www.ssdnodes.com/learn/fedora-server-lifecycle-on-a-vps)
81. [Fedora 43 Reaches End of Life on December 2: Upgrade to Fedora 45 Now](https://pbxscience.com/fedora-43-reaches-end-of-life-on-december-2-upgrade-to-fedora-45-now/)
82. [Ubuntu MATE](https://en.wikipedia.org/wiki/Ubuntu_MATE)
83. [Windows 11 Version End Dates: 24H2, 25H2 and 26H2](https://smallbizitguide.com/windows-11-version-end-of-servicing-dates/)
84. [Fedora 43 End of Life (Dec 2026): Upgrade to 45](https://tecadmin.net/software/fedora/43/)
85. [Fedora Linux 43 Reaches End Of Life With No Further Security Updates From December 2](https://commandlinux.com/news/fedora-linux-43-reaches-end-of-life-with-no-further-security-updates-from-december-2/)
86. [Fedora, CentOS Stream and RHEL Release History: How the Pipeline Works](https://safeguard.sh/resources/blog/fedora-centos-stream-and-rhel-release-history-how-the-pipeline-works)
