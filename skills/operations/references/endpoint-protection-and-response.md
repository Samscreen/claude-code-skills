# Protecting company PCs, and the first hours of a break-in

Read this for a small company's Windows and Linux PCs: which protection to buy and who watches it,
the list of PCs, patching what Windows Update misses, attack surface reduction, and the first hours
after an infected PC, a stolen session or a lost laptop.

Mailbox settings, LAPS and BitLocker keys are `microsoft-365-admin`'s, domain accounts
`active-directory-security`'s, Windows updates `windows-admin`'s, log searches `log-analysis`'s,
ransomware's first day `backup-and-recovery`'s, stolen money and the insurer
`payment-fraud-and-insurance`'s, ending sessions `people-leaving`'s, forged mail
`email-authentication`'s, shop machines `shop-floor-network`'s, and file sharing between the two
systems `mixed-windows-linux`'s.

The law here is US law, New York's as the example. Counsel decides what you must report.

## Rules

### What to do first, for 5 to 100 PCs

1. **Two-step sign-in (MFA) for everyone,** and separate accounts for administration. It costs
   hours, not money.
2. **A list of every PC.** You can't isolate one you don't know of.
3. **Patches:** what faces the internet, then browsers, remote tools and Windows. Flaws were the way
   in for 31% of breaches in one 2026 report, stolen sign-ins for 13% (fact `epr-dbir`).
4. **EDR on every PC and server,** with a named person to read it.
5. **Everyday accounts without administrator rights.**
6. **Attack surface reduction rules,** then a list of allowed programs.
7. **The paper sheet below,** and one practice a year.

**On a home PC,** the built-in Microsoft Defender Antivirus, automatic updates, a standard account
and a backup are a sound start. EDR is for a company, where someone answers it.

### Buy the watching, not only the tool

- **Antivirus blocks bad files. EDR** (endpoint detection and response) records what programs do,
  raises alerts and isolates a PC from afar. **MDR** is people who read those alerts for you.
- **Write down who reads alerts at 2 AM on a Sunday,** and what they may do without asking. If it's
  nobody, price MDR before a better product. That's judgment, not a finding.
- **Microsoft's EDR for small companies is Defender for Business:** $3.00 a user a month, or inside
  Business Premium at $22.00. For 50 people, $3 × 50 × 12 = $1,800 a year. It covers up to 300 users
  and five devices each. Servers, Windows or Linux, need an added license (fact `epr-price`). It
  leaves out the larger plan's six-month history, so export evidence early.
- **Send alerts to two people,** and to a phone too: a thief in the mailbox can delete a warning.
- **Ask an MDR seller:** do people watch all night? May they isolate a PC without calling? Do you
  cover Microsoft 365 sign-ins and Linux?

### Keep one list, and compare it

For each PC: name, serial number, person, version, encrypted or not, last seen, last patched.
Each month, compare the PCs you bought, the ones in your directory or management tool, and the ones
in EDR. **A PC on one list and not another is the finding.**

This reads one PC's state and changes nothing. Run it in PowerShell as administrator.

```powershell
$status = Get-MpComputerStatus
$rules = (Get-MpPreference).AttackSurfaceReductionRules_Ids | Where-Object { $_ }
[pscustomobject]@{
    Computer     = $env:COMPUTERNAME
    Mode         = $status.AMRunningMode
    RealTime     = $status.RealTimeProtectionEnabled
    Tamper       = $status.IsTamperProtected
    SignatureAge = $status.AntivirusSignatureAge
    AsrRules     = @($rules).Count
}
```

`Mode` is `Normal` when Defender is the main antivirus. `AsrRules` counts the rules set, audit mode
included.

### Patch by risk, with a date

In June 2026 CISA's patching order, BOD 26-04, replaced BOD 22-01 and its two weeks. It sets dates
by exposure, known attacks, automation and control gained (fact `epr-bod`), and binds only federal
agencies. These dates are ours, and lean on it:

| What | Fixed within |
|---|---|
| On the internet, and in CISA's list of exploited flaws (KEV) | 3 days, or take it offline |
| In KEV, inside the network; other critical fixes | 14 days |
| The rest | The monthly round |
| Can't be fixed | Replace it or cut it off, with a date and an owner |

**A patch closes the hole. It doesn't remove someone who already came through:** for the first row,
look for signs of entry too.

- **Windows Update leaves most other programs alone.** List browsers, PDF readers, VPN clients,
  remote-support tools and CAD add-ins, and how each one updates.
- **`winget upgrade` lists what's behind,** and `winget upgrade --all` installs it, but skips pinned
  programs and those whose version it can't read (fact `epr-winget`). Try it on two PCs first.
- **Watch the ends of support.** Windows 11 24H2 Home and Pro ended 2026-10-13, 25H2 ends 2027-10-12
  and 26H2 ends 2028-10-10 (fact `epr-win11`). Windows 10 gets fixes only through Extended Security
  Updates.
- **Linux:** turn on automatic security updates, restart for a new kernel, and upgrade the release
  before it ends. `linux` has the commands.

### Take away the easy moves

- **Attack surface reduction (ASR) rules** block tricks such as an Office file starting another
  program. They work only while Defender is the main antivirus with real-time protection on, in any
  Windows edition, Home included (fact `epr-asr`).
- **Turn on the three standard rules in block mode.** Test the others in audit mode (fact
  `epr-asr-audit`), and read event 1122 for a month that includes a month-end. The rule against
  PsExec and WMI can break Configuration Manager.
- **Turn on tamper protection,** so malware or a helpful user can't switch Defender off.
- **Allowing only known programs is stronger and slower.** Smart App Control suits home PCs and the
  smallest companies. App Control for Business needs someone to keep its policy.
- **Allow one remote-support tool, by name, and block the rest.** Antivirus generally doesn't react
  to them (fact `epr-rmm`).
- **Call back** anyone who phones for a code, a password reset or remote access, on a number you
  already hold. Voices can be cloned.
- **Don't lean on phishing tests.** Among 19,500 hospital staff, training cut failures by about 2 in
  100 (fact `epr-phish`). Make reporting one click, and thank those who do.

### Linux desktops

Defender for Endpoint supports Linux desktops from version 101.26102.0001, on listed systems: Fedora
33 to 44, not newer (fact `epr-linux`). Its page names Endpoint Plan 2 for these, not Defender
for Business.

### The first hour

1. **Write the time and what you saw,** on paper. Photograph the screen.
2. **Isolate it, and leave it on.** Use EDR's isolate button, or pull the cable and turn off Wi-Fi.
   Power off only if you can't disconnect it: that loses what's in memory (fact `epr-isolate`).
   Defender lifts isolation by itself after seven days (fact `epr-seven`): pull the cable by then.
3. **Move to phones.** Assume the intruder reads mail and chat.
4. **Call the lead, the insurer's hotline and counsel** before anyone cleans, wipes or hires.
5. **Ask how far it went.** Who signed in on that PC? Any administrators? Search every other PC for
   the same file, address and account.
6. **Delete nothing.** Export sign-in, EDR and firewall logs today, before they age out.

| What happened | Do, in this order |
|---|---|
| One infected PC | From a clean PC, reset the passwords and end the sessions of everyone who used it. Once evidence is kept, wipe and reinstall |
| Stolen sign-in or session | Disable the account, or reset its password. End its sessions. Then remove sign-in methods, app consents, roles, forwarding and inbox rules you don't know (fact `epr-account`) |
| Lost laptop | End the sessions and disable the PC in the directory. Find the record that it was encrypted. Send the wipe, which waits until it's online. File a police report |
| Someone let a caller in | Treat it as infected, and look for a remote tool left behind. If a bank page was open, use the fraud steps |
| Several PCs or a server | Stop here: use `backup-and-recovery`'s first day |

**It's over when** you know how they got in and closed it, every account they touched is reset,
every PC they touched is rebuilt, and two weeks of watching show nothing new. If you never learn
how, put that in the record.

### Who must be told

- **New York:** within 30 days of discovering the breach, tell the New York residents whose private
  information was taken. Tell the attorney general, the Department of State and the State Police
  too, and the Department of Financial Services only if it regulates you (fact `epr-ny`). Staff
  files count: names with Social Security numbers.
- **Other states have their own laws,** and it's where the person lives that counts.
- **Defense contracts** with DFARS 252.204-7012: 72 hours to report, and images kept for 90 days
  (fact `epr-dfars`). Read your customers' terms too.
- **Lenders, tax preparers and others under the FTC's Safeguards Rule:** 30 days, from 500 consumers
  (fact `epr-ftc`).
- **CIRCIA,** for critical infrastructure, requires no reports yet (fact `epr-circia`).

### The paper sheet, and the practice

One page, printed, in two places: who leads and who stands in, with mobile numbers; the insurer's
hotline and policy number; counsel; the IT firm or MDR; the bank's fraud desk; how to isolate a PC;
who may shut the network.

Once a year, read out: "It's Friday, 4 PM. A clerk's PC shows a strange window, and three customers
got odd mail from them." Ask who does what, by the sheet alone. Isolate a spare PC, timed.

## Mistakes

- **Wiping the PC at once.** Nobody can then say what was taken, or whether to notify.
- **Resetting the password and stopping.** The session, forwarding rule or consented app stays.
- **Signing in to the infected PC as a domain administrator.**

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Nobody watching | No name for nights and weekends | `BLOCKER` | Name one, or buy MDR |
| PCs without EDR | On the purchase list, missing in EDR | `BLOCKER` | Add it, or retire the PC |
| Exposed and exploited | A KEV flaw on something facing the internet | `BLOCKER` | Fix in 3 days, and look for entry |
| Ended systems | Windows 11 24H2 Pro, Windows 10 without extended updates, an ended Linux release | `BLOCKER` | Upgrade |
| Everyday administrators, or stray remote tools | The local administrators group; the program list | `GAP` | Remove them |
| ASR off or in audit for months | `AsrRules` is 0, or all audit | `GAP` | Block the three standard rules |
| Old rule quoted | A policy citing BOD 22-01 | `DRIFT` | Date by risk |
| No sheet | No print, or numbers that don't answer | `GAP` | Print it, call each |

## Why

- **The reason:** speed decides the damage, and speed comes from a list, a watcher and a sheet.
- **What others do:** buy a tool, and learn at the first break-in that the PC never had it.
- **What it costs:** licenses, more for MDR, and a few hours a month for the list and patches.
- **When to choose differently:** a firm of five may hand it all to an IT firm, with the night watch
  in the contract. Defense, health and banking rules come first where they apply.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `epr-dbir` | Ways in, Verizon's 2026 report | [CIS](https://www.cisecurity.org/about-us/media/press-release/cis-controls-and-ms-isac-insights-featured-in-verizons-2026-data-breach-investigations-report) | "accounting for 31% of breaches, while credential abuse has declined to 13%" | 2026-12-28 | 2027-06-28 |
| `epr-price` | US list prices and limits | [Microsoft](https://www.microsoft.com/en-us/security/pricing/small-medium-business) | "$3.00 user/month" and "$22.00 user/month" and "up to five devices for each user" and "an add-on server offering" | 2026-12-28 | 2027-03-28 |
| `epr-bod` | Revokes 19-02 and, further on in that sentence, 22-01; federal agencies only | [CISA](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) | Checked by hand, 2026-12-28: “This Directive supersedes and hereby revokes BOD 19-02” | 2026-12-28 | 2027-06-28 |
| `epr-winget` | What it skips | [winget upgrade](https://learn.microsoft.com/en-us/windows/package-manager/winget/upgrade) | "will not be upgraded if the --all option is specified" and "even if their current version cannot be determined" | 2026-12-28 | 2027-06-28 |
| `epr-win11` | Ends of support | [Release information](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information) | "2025-09-30 2027-10-12" and "2026-09-29 2028-10-10" | 2026-12-28 | 2027-06-28 |
| `epr-asr` | What ASR needs | [ASR rules](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-overview) | "must be enabled and in Active mode" and "available on any edition of Windows that includes Microsoft Defender Antivirus" | 2026-12-28 | 2027-06-28 |
| `epr-asr-audit` | Block three, test the rest | [Deployment](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-deployment) | "you can enable the standard protection rules in Block or Warn mode without testing" | 2026-12-28 | 2027-06-28 |
| `epr-rmm` | Remote tools go unnoticed | [CISA AA23-025A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-025a) | Checked by hand, 2026-12-28: “generally does not trigger antivirus or antimalware defenses” | 2026-12-28 | 2027-12-28 |
| `epr-phish` | A trial of 8 months, 2025 | [Ho and others](https://arianamirian.com/docs/ieee-25.pdf) | Checked by hand, 2026-12-28: “reduction in average failure rate, but of only 2%” | 2026-12-28 | 2027-12-28 |
| `epr-linux` | Desktops too | [Linux prerequisites](https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites) | "now extends support to Linux desktops (GA)" | 2026-12-28 | 2027-03-28 |
| `epr-isolate` | Isolate, don't turn off | [Microsoft](https://learn.microsoft.com/en-us/security/ransomware/incident-response-playbook-dart-ransomware-approach) | "Isolate compromised systems from the network, but don't turn them off." | 2026-12-28 | 2027-12-28 |
| `epr-seven` | Isolation ends itself | [Response actions](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) | "Device isolation is automatically lifted after seven days." | 2026-12-28 | 2027-06-28 |
| `epr-account` | Steps for a stolen account | [Microsoft](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account) | "Disabling the compromised account is preferred" | 2026-12-28 | 2027-06-28 |
| `epr-ny` | Thirty days, and whom to tell | [GBL 899-aa](https://newyork.public.law/laws/n.y._general_business_law_section_899-aa) | "within thirty days after the breach has been discovered" and "only be required if the person or business is a covered entity" | 2026-12-28 | 2027-06-28 |
| `epr-dfars` | Defense | [DFARS](https://www.acquisition.gov/dfars/252.204-7012-safeguarding-covered-defense-information-and-cyber-incident-reporting.) | "within 72 hours of discovery of any cyber incident" and "for at least 90 days" | 2026-12-28 | 2027-06-28 |
| `epr-ftc` | Safeguards Rule | [16 CFR 314.4](https://www.law.cornell.edu/cfr/text/16/314.4) | "at least 500 consumers" and "no later than 30 days after discovery" | 2026-12-28 | 2027-12-28 |
| `epr-circia` | No reports required yet | [CISA](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/cyber-incident-reporting-critical-infrastructure-act-2022-circia) | Checked by hand, 2026-12-28: “Until the effective date of the final rule, organizations are not required to submit” | 2026-12-28 | 2027-03-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/) | Products | Short quotes |
| CISA, DFARS, CFR | Duties | US government works |
| CIS, Ho and others | Figures | Short quotes |
