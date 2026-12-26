# Verification: R42 small-company IT and backups (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`microsoft-365-admin`, `backup-and-recovery` or `people-leaving` were checked at their sources the
same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Disabling on-premises syncs at once | Contradicted: password hashes 2 min, other changes every 30 min, and Microsoft expects 3 hours or more for an on-premises-only action | Entra Connect scheduler; password hash sync; remove-former-employee step 7 |
| Order: AD, Entra block, revoke, devices; reset twice on-premises | Verified. A cloud-only change is overwritten by the sync, so both sides | users-revoke-access; step 7 |
| Block takes effect | Verified: up to 24 hours by Microsoft's word; a reset is immediate | step 1 |
| What stays signed in (15 min CAE; 60 to 90 min tokens; app sessions; offline data) | Verified | CAE, token lifetimes, users-revoke-access |
| "Cached logons keep working until it reconnects" | Imprecise: cached information "does not expire" | Interactive logon policy page |
| New: a password reset leaves sessions begun without a password; revoke ends them | Verified | refresh-tokens |
| New: `accountExpires` isn't synced | Verified | password hash sync |
| New: moving a disabled account out of sync scope deletes the cloud user | Verified | sync filtering |
| Shared mailbox: 50 GB with no license, old password still works, don't delete the account | Verified | convert-user-mailbox |
| New: with Exchange hybrid a sync can undo the conversion, with loss after 30 days | Verified | Exchange troubleshooting |
| OneDrive 30 days after deletion | Verified as the default. Unlicensed but undeleted accounts follow another clock (read-only day 60, archived day 93), not used | step 5; unlicensed OneDrive |
| Two or more emergency accounts, 90-day test, excluded from blocking policies; mandatory MFA covers them | Verified | security-emergency-access; mandatory MFA |
| Security defaults and Conditional Access can't both run | Verified: existing policies stop you turning defaults on | set-up-multi-factor-authentication |
| Conditional Access needs P1; Premium has P1, Intune Plan 1, Defender for Business | Verified | CA overview; m365b-security-overview |
| Audit log on by default for Business plans ("most secondary sources say yes") | Contradicted: off by default on Basic, Standard and Premium | audit-log-enable-disable |
| SCuBA v2.0.0; MS.EXO.1.1v1 | Tag verified; the forwarding policy is now 1.1v2 | ScubaGear v2.0.0 baselines |
| Prices: $7, $14, $22 from 2026-07-01 | Verified, by WebFetch only (curl gets 403), so marked checked by hand | Microsoft licensing news |
| Windows 11 26H2 Pro ends 10 October 2028 | Contradicted: 2028-10-09 Pacific; the page's stamp is 6:59 AM the next day | Microsoft Lifecycle |
| Microsoft 365 Backup: $0.15, append-only, deletable, 90-day grace | Verified | backup-overview, backup-pricing |
| Entra Backup Standard keeps 5 days (doubt); Premium price "not found" | 7 days. Premium is a preview at $0.025 per object a month (not used) | Entra backup overview, plans |
| AD backup age, restore-mode password, `krbtgt` twice 10 hours apart | Verified | AD forest recovery pages |
| SQL restore tests; VERIFYONLY; simple model | Verified | SQL Server docs |
| 3-2-1 doesn't ask for an offline copy; separate accounts; keep by time | Verified | NCSC |
| First-day order | Verified. NCSC resets credentials early, CISA after cleaning; the module says both | NCSC page; CISA guide (WebFetch, by hand) |
| Test restores at least annually | Verified as a NIST example, not a rule | CSF 2.0 examples spreadsheet |
| Sophos survey | Verified; vendor-paid, and said so in the module | Sophos blog (WebFetch, by hand) |
| NCSC license "not confirmed" | Open Government Licence v3.0 | NCSC terms |
| A domain-joined backup server is the usual way in | No independent measurement found; written as design advice | none |
| Everything else in the report | Not used | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R42 · FORM: research-result v1
Save as: R42-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R42: Microsoft 365, Entra ID, devices, backups and leavers for a 20–200 person company

Most of the six "What we believe" items are right in direction, but five need corrections that change what an administrator does. The emergency-account rule is narrower than we wrote. Token lifetimes are 60–90 minutes, not "about an hour". Microsoft 365 Backup is append-only, not immutable, and lives inside the tenant it protects. 3-2-1-1-0 is Veeam's. The idea that a domain-joined backup server is "the usual way in" has no published measurement behind it.

Modules this run informs: **m365-entra** (new) and **backup-recovery** (new). Dates read: 25 December 2026 unless stated otherwise. "Snippet" means only the search-result text was read; "opened" means the page or Microsoft Learn excerpt was read in full or in part.

## 1. Summary

**TL;DR**
- Turn on Conditional Access with Entra ID P1 (security defaults and Conditional Access can't run together). Require phishing-resistant MFA, block legacy sign-in and keep two cloud-only emergency accounts that use passkeys. This matches Microsoft and CISA's SCuBA, and Microsoft's mandatory admin-portal MFA now applies to those emergency accounts too.
- When someone leaves: disable them in AD first, reset the password twice, then disable them in Entra, revoke sessions and disable their devices. Expect access tokens to live 60–90 minutes, except in services that support continuous access evaluation (CAE). A converted shared mailbox still accepts the old password until you reset it.
- Keep one backup copy that ordinary admin credentials can't delete or reach (offline or immutable), and restore-test every data type at least once a year. Do this because Sophos's vendor-commissioned 2024 survey of 2,974 victims found that 94% said attackers attempted to compromise their backups.

Further points:
- Microsoft enforces MFA for the Azure, Entra, Intune and Microsoft 365 admin portals (Phase 1, from October 2024 and February 2025). It also enforces MFA for Azure CLI, PowerShell and REST create, update and delete operations (Phase 2, from 1 October 2025). The last postponement date, 1 July 2026, has passed.\[1\]
- SCuBA requires 2 to 8 Global Administrators (MS.AAD.7.1v1), phishing-resistant MFA for all users (MS.AAD.3.1v1) and blocked legacy authentication (MS.AAD.1.1v1).\[2\]
- External auto-forwarding: set the outbound spam policy explicitly to **Off**. Microsoft now says "Automatic - System-controlled" behaves differently from tenant to tenant.\[1\]
- Audit (Standard), which comes with Business Premium, keeps 180 days. One year needs E5-level Audit (Premium) per user.\[3\]\[4\] Export or stream logs to a SIEM if you need more.
- Microsoft 365 Backup costs $0.15 per GB per month; Microsoft's product page says "As of July 31, 2024, the price is $0.15 per GB per month for Backup data storage." Exchange restore points are every 10 minutes, and SharePoint and OneDrive recovery windows can now run up to 10 years. Backups can still be deleted, with a 90-day grace period, so it doesn't count as your offline copy.
- Entra ID P1 and P2 include Entra Backup and Recovery Standard, which keeps directory objects for 7 days. Premium, in preview since 20 November 2026, keeps 30 days.\[1\]
- AD: back up system state at least daily (Microsoft Services Hub guidance), always inside the tombstone lifetime (default 180 days). Keep the DSRM and built-in Administrator passwords on paper for as long as the backups are valid.\[1\]
- SQL Server: Microsoft's own words are "You don't have a restore strategy until you test your backups." RESTORE VERIFYONLY is not a restore test. Restore to a test system and run DBCC CHECKDB.\[1\]
- Windows LAPS through Intune needs only Intune Plan 1 and Entra ID Free. Business Premium carries the rights to Windows Autopatch and the Windows Update for Business deployment service.\[1\]\[5\]
- Windows 11 24H2 Home and Pro left servicing on 13 October 2026. 25H2 Pro ends on 12 October 2027, which is inside 12 months.\[6\]\[7\]
- The MSOnline and AzureAD PowerShell modules were retired in 2025. AI-written scripts that call Connect-MsolService or Connect-AzureAD fail, so use Microsoft Graph PowerShell or Microsoft Entra PowerShell.\[8\]\[9\]
- On 1 July 2026 Business Standard rose to $14 while Business Premium stayed at $22. Microsoft announced this on 4 December 2025; its licensing news page lists "Microsoft 365 Business Standard 12% $12.50 $14.00 Microsoft 365 Business Premium -- $22.00" (quoted via saaspricealerts.com). That leaves Premium, with P1, Intune and Defender for Business, $8 a user dearer.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | Security defaults and Conditional Access can't be used together; CA needs P1, included in Business Premium | **Confirmed, with a detail added** | Both statements hold. To turn security defaults back on you must first delete *all* CA policies, including ones that are off or report-only. Microsoft's Business Premium page confirms the plan includes "Microsoft Entra ID Plan 1, Microsoft Intune Plan 1". | learn.microsoft.com/en-us/microsoft-365/security/set-up-multi-factor-authentication; microsoft.com/en-us/security/business/microsoft365-business-premium |
| C2 | Two emergency accounts, excluded from CA, using FIDO2; mandatory admin-portal MFA applies to them | **Partly out of date** | Microsoft says "two or more", cloud-only, on *.onmicrosoft.com, with a passkey (FIDO2, recommended) or certificate-based authentication. Exclude them only from CA policies "that block or restrict sign-in"; report-only policies need no exclusion.\[10\] Validate at least every 90 days. Make the Global Administrator assignment permanent active in PIM. Use methods that differ from your normal admins'.\[10\] Mandatory MFA does apply: Learn says these methods "satisfy the mandatory multifactor authentication requirements",\[10\] and secondary sources quote the mandatory-MFA page as saying CA exclusions don't exempt the accounts.\[11\]\[12\] | learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access (opened, ms.date 2026-06-04) |
| C3 | Disabling a user doesn't end existing sessions; revoke tokens; access tokens last about an hour unless CAE | **Imprecise** | The default access-token lifetime is a random 60–90 minutes (75 on average). Tenants without Conditional Access get 2 hours for clients such as Teams and Microsoft 365. Where both client and resource support CAE, tokens can last 20–28 hours but are revoked "in near real time" when the account is disabled or the password changes.\[13\]\[14\] For hybrid users Microsoft's order starts in on-premises AD: disable, then reset the password twice. Entra can't revoke session tokens that an app issued itself (secondary, quoting Learn).\[15\]\[16\]\[17\] | learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes; .../access-tokens; .../users/users-revoke-access |
| C4 | Recycle bins and retention aren't a backup; Microsoft sells Microsoft 365 Backup | **Confirmed, with an important caveat** | Microsoft 365 Backup exists and costs $0.15 per GB per month; Microsoft's product page says "As of July 31, 2024, the price is $0.15 per GB per month for Backup data storage." Its storage is append-only, and "Deletion of the backups isn't blocked" (90-day grace period). It runs on the same SharePoint and Exchange infrastructure. It is therefore **not** the offline or immutable copy that CISA and the NCSC ask for. | learn.microsoft.com/microsoft-365/backup/backup-overview; microsoft.com/en-us/microsoft-365/microsoft-365-backup |
| C5 | 3-2-1-1-0 comes from a backup maker, not a standards body | **Confirmed** | Veeam: "At Veeam, we extended the rule to 3-2-1-1-0."\[18\]\[19\] NIST, CISA and the NCSC don't use 3-2-1-1-0 (searched; not found). The NCSC does cite plain 3-2-1 as one of its four backup rules.\[20\] | veeam.com/blog/321-backup-rule.html; NCSC blog (via subagent) |
| C6 | Ransomware crews go for backups first; a domain-joined backup server is the usual way in | **First half supported by vendor surveys; second half unsupported** | Sophos (2024, 2,974 victims): attackers attempted to compromise backups in 94% of attacks, and "Across all sectors, 57% of backup compromise attempts were successful" (79% in energy and utilities, 30% in IT and telecoms). Veeam: 93% (2023), 96% (2024) and 89% (2025) of attacks targeted repositories. No published measurement found shows domain joining as "the usual way in". Treat it as design guidance: the NCSC asks for backup admin credentials "separate from those used to administer the rest of your network". | sophos.com blog; Veeam reports; NCSC on-premises principles |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Security defaults and CA together | Not possible | https://learn.microsoft.com/en-us/microsoft-365/security/set-up-multi-factor-authentication | "Security defaults and Conditional Access policies can't be turned on at the same time"\[21\] | read 2026-12-25 (snippet) |
| 2 | Re-enabling security defaults | Delete all CA policies first | same | "delete all existing Conditional Access policies before you can turn on security defaults"\[21\] | read 2026-12-25 (snippet) |
| 3 | Number of emergency accounts | Two or more | https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access | "creating two or more emergency access accounts in your organization" | page 2026-06-04 (opened) |
| 4 | Emergency account methods | Passkey (FIDO2) or CBA | same | "These methods satisfy the mandatory multifactor authentication requirements." | 2026-06-04 |
| 5 | CA exclusion scope | Blocking or restricting policies only | same | "Exclude emergency access accounts from Conditional Access policies that block or restrict sign-in."\[10\] | 2026-06-04 |
| 6 | Emergency account testing | At least every 90 days | same | "Validate account functionality at least every 90 days." | 2026-06-04 |
| 7 | PIM for emergency accounts | Permanent active | same | "assign the Global Administrator role as permanent active (not eligible)" | 2026-06-04\[10\] |
| 8 | Mandatory MFA, Microsoft 365 admin center | From February 2025 | https://learn.microsoft.com/entra/identity/authentication/concept-mandatory-multifactor-authentication | "MFA enforcement gradually begins for sign in to Microsoft 365 admin center" | read 2026-12-25 (Learn excerpt) |
| 9 | Mandatory MFA Phase 2 | From 1 Oct 2025, CLI/PowerShell/REST create, update, delete | same | "MFA enforcement will gradually begin for accounts that sign in to Azure CLI" | read 2026-12-25 |
| 10 | Latest Phase 2 postponement | 1 July 2026 (passed) | same | "postpone the enforcement of Phase 2 for their tenants until July 1st, 2026" | read 2026-12-25\[1\] |
| 11 | Access-token lifetime | 60–90 min, 75 on average | https://learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes | "a random value ranging between 60-90 minutes (75 minutes on average)"\[13\] | read 2026-12-25 (snippet) |
| 12 | Tenants without CA | 2 h for Teams and Microsoft 365 clients | https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens | "default access token lifetime of two hours for clients such as Microsoft Teams"\[14\] | read 2026-12-25 (snippet) |
| 13 | CAE tokens | 24–28 h, revoked on critical events | configurable-token-lifetimes (above) | "revoked in near real time in response to critical events such as account disablement"\[13\] | read 2026-12-25 |
| 14 | Hybrid leaver, AD step | Disable, then reset password twice | https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access | "Reset the user's password twice in the Active Directory." | read 2026-12-25 (snippet) |
| 15 | Entra steps | Disable, Revoke-MgUserSignInSession, disable devices | same | "Revoke the user's Microsoft Entra ID refresh tokens." | read 2026-12-25\[15\] |
| 16 | Converted shared mailbox | Old password still works unless reset | https://learn.microsoft.com/microsoft-365/admin/email/convert-user-mailbox-to-shared-mailbox | "the original username and password will continue to work on the shared mailbox" | read 2026-12-25 |
| 17 | Unlicensed shared mailbox size | 50 GB | same | "Without a license, shared mailboxes are limited to 50 GB." | read 2026-12-25 |
| 18 | Litigation hold on shared mailbox | Needs EXO Plan 2 or Plan 1 plus Archiving | same | "you must assign an Exchange Online Plan 2 license" | read 2026-12-25\[1\] |
| 19 | External auto-forwarding setting | Set explicitly On or Off | https://learn.microsoft.com/defender-office-365/outbound-spam-policies-external-email-forwarding | "configure On - Forwarding is enabled or Off - Forwarding is disabled instead" | read 2026-12-25\[1\] |
| 20 | SCuBA forwarding | MS.EXO.1.1v1 | https://www.cisa.gov/sites/default/files/2024-05/CISA%20SCuBA%20Microsoft%20Exchange%20Online%20SCB.pdf | "Automatic forwarding to external domains SHALL be disabled."\[22\] | file 2024-05 (snippet, via subagent) |
| 21 | SCuBA phishing-resistant MFA | MS.AAD.3.1v1 | https://www.cisa.gov/sites/default/files/2024-05/CISA%20SCuBA%20Microsoft%20Azure%20Active%20Directory%20SCB.pdf | "Phishing-resistant MFA SHALL be enforced for all users."\[2\] | file 2024-05 (snippet) |
| 22 | SCuBA legacy authentication | MS.AAD.1.1v1 | same | "Legacy authentication SHALL be blocked."\[2\] | 2024-05 (snippet) |
| 23 | SCuBA Global Admin count | 2–8 | same | "A minimum of two users and a maximum of eight users SHALL be provisioned"\[2\] | 2024-05 (snippet) |
| 24 | SCuBA admin roles | Phishing-resistant MFA for highly privileged roles (MS.AAD.3.6v1) | same | "Phishing-resistant MFA SHALL be required for highly privileged roles."\[2\] | 2024-05 (snippet) |
| 25 | Microsoft on user consent | Verified publishers, low-impact permissions | https://learn.microsoft.com/entra/identity/enterprise-apps/manage-consent-requests | "restrict user consent to allow users to consent only for apps from verified publishers" | read 2026-12-25\[1\] |
| 26 | SCuBA external sharing | Existing guests or org only (MS.SHAREPOINT.1.1v1) | https://www.tenable.com/audits/references/800-53/SA-9 (secondary) | "External sharing for SharePoint SHALL be limited to Existing guests"\[23\] | read 2026-12-25 (secondary) |
| 27 | Audit (Standard) retention | 180 days for records from 17 Oct 2023 | https://learn.microsoft.com/en-in/purview/audit-search | "follow the new default retention of 180 days"\[4\] | read 2026-12-25 (snippet) |
| 28 | Audit (Premium) | 1 year for E5-licensed users | same | "Entra ID, Exchange, and SharePoint activity are retained for one year"\[4\] | read 2026-12-25 |
| 29 | Microsoft 365 Backup price | $0.15 per GB per month; Azure subscription required | https://www.microsoft.com/en-us/microsoft-365/microsoft-365-backup | "the price is $0.15 per GB per month for Backup data storage" | read 2026-12-25 (via enricher) |
| 30 | Microsoft 365 Backup deletion | Not blocked; 90-day grace | https://learn.microsoft.com/microsoft-365/backup/backup-overview | "Deletion of the backups isn't blocked" | read 2026-12-25 |
| 31 | SharePoint/OneDrive recovery window | Up to 10 years (from 31 Oct 2026) | https://learn.microsoft.com/microsoft-365/backup/backup-whats-new | "any whole number of years from 1 through 10" | 2026-10-31 |
| 32 | Exchange backup RPO | 10 minutes | https://learn.microsoft.com/microsoft-365/backup/backup-faq | "For Exchange Online, the RPO is 10 minutes" | read 2026-12-25 |
| 33 | Entra Backup and Recovery Standard | 7 days, included with P1/P2 | backup-overview (above) | "Standard plan, included with Microsoft Entra ID P1 or P2, retains up to seven days" | read 2026-12-25\[1\] |
| 34 | 3-2-1-1-0 origin | Veeam | https://www.veeam.com/blog/321-backup-rule.html | "At Veeam, we extended the rule to 3-2-1-1-0." | read 2026-12-25 (snippet)\[18\] |
| 35 | NIST CSF 2.0 backups | PR.DS-11 | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf | "Backups of data are created, protected, maintained, and tested"\[24\] | 2024 (snippet) |
| 36 | NIST restore-test frequency | At least annually (implementation example) | https://security-resilience.ai/csf/pr.ds-11.html (secondary, citing NIST CPRT) | "Test backups and restores for all types of data sources at least annually" | read 2026-12-25 (secondary)\[25\]\[26\] |
| 37 | CISA backups | Offline, encrypted, tested | https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf | "Maintain offline, encrypted backups of critical data"\[27\] | Oct 2023 guide (snippet) |
| 38 | CISA first step | Isolate impacted systems | same | "Determine which systems were impacted, and immediately isolate them."\[28\] | Oct 2023 (snippet) |
| 39 | CISA power-down rule | Only if you can't disconnect | https://www.cisa.gov/sites/default/files/publications/Ransomware_Response_Checklist_508.pdf | "unable to disconnect devices from the network, power them down"\[29\] | read 2026-12-25 (snippet) |
| 40 | CISA paper copies | Network documentation | StopRansomware Guide (above) | "keep offline backups and hard copies on site"\[28\] | Oct 2023 (snippet) |
| 41 | NCSC offline rule | Never all backups connected | https://www.ncsc.gov.uk/pdfs/blog-post/offline-backups-in-an-online-world.pdf | "never having all backups connected (or 'hot') at the same time"\[20\] | 2019-08-13 (subagent) |
| 42 | NCSC backup principle | Resilient to destructive actions | https://www.ncsc.gov.uk/pdfs/guidance/principles-for-ransomware-resistant-cloud-backups.pdf | "Backups should be resilient to destructive actions"\[30\] | 2024-11-22 (subagent) |
| 43 | NCSC MFA on destruction | Required | https://www.ncsc.gov.uk/collection/ransomware-resistant-backups/principles-for-ransomware-resistant-on-premises-backups | "Mandate multi-factor authentication (MFA) for requests to alter or destroy data."\[31\] | v1.0 2024-11-22 (subagent) |
| 44 | NCSC before restoring | Check backup for malware | https://www.ncsc.gov.uk/section/respond-recover/sole-ransomware-attack | "Before you restore from a backup, confirm that it is free from any malware."\[32\] | no page date (snippet, via subagent) |
| 45 | NCSC on FIDO2 | Phishing resistant | https://www.ncsc.gov.uk/collection/mfa-for-your-corporate-online-services/recommended-types-of-mfa | "FIDO2 MFA provides guessing resistance, phishing resistance, and theft resistance."\[33\] | no page date (snippet, via subagent) |
| 46 | Sophos backup attempts | 94% (n=2,974) | https://www.sophos.com/en-us/blog/the-impact-of-compromised-backups-on-ransomware-outcomes | "attempted to compromise their backups during the attack"\[34\] | 2024 (snippet) |
| 47 | Veeam repositories targeted | 96% (2024) | https://www.primesys.co.uk/wp-content/uploads/2024/10/Veeam-2024-ransomware-trends-report.pdf (third-party copy) | "repositories are targeted in 96% of attacks"\[35\] | 2024 (snippet) |
| 48 | Windows LAPS via Intune | Intune Plan 1 plus Entra ID Free | https://learn.microsoft.com/intune/device-security/laps/overview | "Microsoft Intune Plan 1, which is the basic Intune subscription." | read 2026-12-25 |
| 49 | Entra LAPS licence | Entra ID Free | https://learn.microsoft.com/entra/identity/devices/howto-manage-local-admin-passwords | "LAPS is available to all customers with Microsoft Entra ID Free or higher licenses." | read 2026-12-25\[1\] |
| 50 | WUfB deployment service rights | Business Premium keeps them | https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-autopatch-microsoft-ignite-2023-edition/3982944 | "Microsoft 365 Business Premium subscriptions will retain the license rights" | 2023-11\[5\] |
| 51 | AD tombstone lifetime | 180 days; back up at least every 90 days\[1\] | https://learn.microsoft.com/windows-server/identity/ad-ds/manage/virtual-dc/restore-virtualized-domain-controller | "back up your DCs regularly and at least every 90 days" | read 2026-12-25 |
| 52 | AD backup frequency | At least daily\[1\] | https∶//learn.microsoft.com/services-hub/health/remediation-steps-ad/investigate-why-active-directory-directory-partitions-are-not-backed-up-for-longer-than-half-the-tom | "in almost all scenarios you should perform backups at least daily" | read 2026-12-25 |
| 53 | SQL restore testing | Restore to a test system, then DBCC CHECKDB | https://learn.microsoft.com/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases | "You don't have a restore strategy until you test your backups." | read 2026-12-25\[1\] |
| 54 | Windows 11 24H2 Home/Pro end | 13 Oct 2026 (UTC 14 Oct 06:59) | https://learn.microsoft.com/en-us/lifecycle/products/windows-11-home-and-pro | "10/14/2026 6:59:59 AM" | read 2026-12-25 (snippet) |
| 55 | Windows 11 25H2 Home/Pro end | 12 Oct 2027 (UTC 13 Oct 06:59) | same | "10/13/2027 6:59:59 AM" | read 2026-12-25 (snippet)\[36\] |
| 56 | ExchangeOnlineManagement | 3.11.1, 11 Nov 2026 | https://www.powershellgallery.com/packages/ExchangeOnlineManagement/3.11.1 | "3.11.1 (current version)" | 2026-11-11 |
| 57 | EXO module, PowerShell 7 floor | 7.6 from 3.10.0 | same | "the minimum required version of PowerShell 7 is now 7.6" | 2026-06-08\[37\] |
| 58 | MSOnline retired | April–May 2025 | https://techcommunity.microsoft.com/blog/microsoft-entra-blog/action-required-msonline-and-azuread-powershell-retirement---2025-info-and-resou/4364991 | "starts in early April 2025 and ends in late May 2025" | 2025 (snippet)\[38\] |
| 59 | AzureAD module retired | After 1 July 2025 | https://techcommunity.microsoft.com/blog/microsoft-entra-blog/what%E2%80%99s-new-in-microsoft-entra-%E2%80%93-march-2025/4352581 | "its retirement will happen after July 1, 2025" | 2025-03 (snippet)\[39\] |
| 60 | Business Premium price | $22, unchanged on 1 July 2026 | https://saaspricealerts.com/price-increases/microsoft-365-2026/ (secondary, quoting Microsoft licensing page) | "Existing customers remain on current pricing until renewal." | read 2026-12-25 (secondary)\[40\] |

## 4. Findings

### 4.1 Entra ID and Microsoft 365: the first ten settings

| # | Setting | Microsoft | CISA SCuBA | NCSC | Licence |
|---|---|---|---|---|---|
| 1 | Phishing-resistant MFA | Recommends it as the baseline, with an authentication strength in CA | MS.AAD.3.1v1 all users; MS.AAD.3.6v1 highly privileged roles; v2.0.0 adds MS.AAD.3.5v2 (SMS, voice and email OTP disabled; secondary)\[41\] | FIDO2 "guessing resistance, phishing resistance, and theft resistance"\[33\] | Entra ID P1 for CA authentication strengths; passkeys themselves need no extra licence |
| 2 | Any MFA as a stopgap | Security defaults are free | MS.AAD.3.2 | — | Free (security defaults) or P1 |
| 3 | Block legacy sign-in | CA template; security defaults also block it | MS.AAD.1.1v1 | Not found | Free (security defaults) or P1 |
| 4 | Admin roles | Use finer-grained roles | 2–8 Global Admins (7.1); finer-grained roles (7.2); approval and alert on GA activation (7.6, 7.8)\[42\] | Not found for Microsoft 365 specifically | PIM needs P2, which Business Premium lacks (secondary) |
| 5 | Emergency accounts | See C2 | Covered by 7.1's count | Not found | Free; budget for two or more FIDO2 keys each |
| 6 | Consent to apps | Restrict to verified publishers and low-impact permissions; turn on the admin consent workflow\[1\] | MS.AAD.5.x: only admins register or consent to apps (secondary wording) | Not found | Free |
| 7 | Sharing outside | — | MS.SHAREPOINT.1.1v1: existing guests or org only (secondary wording)\[23\] | Not found | All plans |
| 8 | Mail forwarding | Set outbound spam auto-forwarding to Off\[1\] | MS.EXO.1.1v1 | Not found | EOP, all plans |
| 9 | Audit log retention | Standard 180 days; Premium 1 year; 10-year add-on\[43\] | MS.EXO.17.x wording **not found** | Not found | Business Premium = Standard; Premium needs E5 or an add-on per user |
| 10 | Mandatory admin MFA readiness | Phase 1 and Phase 2 enforced\[1\] | — | — | Enforced on every tenant |

Our position: on Business Premium, build CA from Microsoft's templates in report-only mode while security defaults are still on, then switch both over in one change window. Several secondary guides warn that a gap leaves MFA unenforced.\[44\] Set an authentication strength of "Phishing-resistant MFA" for admin roles first and for everyone second. A SCuBA "SHALL" on P2-only features (risk policies, PIM approval) cannot be met on Business Premium alone. Record it as an accepted gap or buy Entra ID P2 for admins only.

### 4.2 A person leaves

**Order of steps (hybrid AD and Entra).** This is Microsoft's order, with timings added:
1. **AD:** `Disable-ADAccount`, then reset the password twice.\[16\]\[45\] The change takes effect on domain-joined PCs at the next authentication. Cached logons on an offline laptop keep working until it reconnects (not quantified by Microsoft; not found).
2. **Push sync:** Entra Connect Sync runs every 30 minutes by default (secondary: ezonboard.io), so run a delta sync. For a synced user, Microsoft says to change Account enabled in Entra itself only in an emergency (secondary summary of Learn).\[46\]\[47\]
3. **Entra:** disable the account, run `Revoke-MgUserSignInSession`, then disable the user's registered devices with `Get-MgUserRegisteredDevice -All | ForEach-Object { Update-MgDevice ... }`.\[48\] Refresh tokens and Entra cookies die within minutes. Access tokens live 60–90 minutes, or 2 hours for Teams and Microsoft 365 clients in tenants without CA.\[49\] CAE-aware services (Exchange Online, SharePoint Online, Teams, Graph) reject tokens in near real time.\[50\]\[51\]
4. **Phone:** an app's own session token, and any non-CAE app, outlives the revoke. Selective wipe (personal phone) or full wipe (company device) through Intune, then remove the device from Entra.
5. **Mailbox:** convert it to shared while it still has a licence, **reset the password** (otherwise the old credentials still work), grant Full Access to the manager, then remove the licence if the mailbox is under 50 GB. If litigation is possible, put a hold on it first. A shared mailbox needs Exchange Online Plan 2, or Plan 1 plus Archiving, for a hold. Inactive mailboxes need a hold set *before* the account is deleted.\[1\]
6. **Files:** give the manager the OneDrive (Microsoft's "remove former employee" step 4). Check for "Anyone" links the person created.
7. **MFA devices:** delete their authentication methods so a stolen phone or key can't be re-enrolled (secondary checklists; Microsoft's revoke page doesn't list this step).\[52\]
8. **Shared passwords, app registrations, API keys:** not covered by Microsoft's revoke page (not found). Our recommendation: rotate every secret in the shared vault that the person could read. List app registrations and service principals they own, reassign ownership, and rotate client secrets and certificates. Disabling an app's credentials "doesn't invalidate tokens already issued" (Microsoft Learn, AI-enabled intrusion containment page).\[50\]
9. **When the leaver is the administrator:** use an emergency account from the safe. Remove the person's roles. Rotate both emergency-account credentials and anything else they held: the DSRM password, built-in Administrator, backup console, registrar, DNS, the certificate authority account, and the SQL `sa` account if it is used. Microsoft lists "The person with the most recent Global Administrator access leaves" as a reason emergency accounts exist. On-premises, Microsoft warns that a cloud-synced admin "doesn't prevent the account from being deleted or disabled on-premises". This is one more reason emergency accounts must be cloud-only.\[10\]

Friendly versus hostile: same steps, different timing. For a hostile exit, do steps 1–4 *during* the exit meeting. Converting the mailbox beforehand is silent; Microsoft sends no notification (Microsoft Q&A, community answer, not documentation).\[1\]

### 4.3 Backup

**What the authorities ask.**
- **NIST** CSF 2.0 PR.DS-11: backups are "created, protected, maintained, and tested". RC.RP-03 asks for integrity checks before restoring.\[24\] The implementation examples (secondary copy of NIST CPRT) ask for restore tests of every data-source type "at least annually" and for some backups held offline and offsite. CSF sets no binding frequency.\[25\]\[53\]\[54\]\[55\]
- **CISA**: "Maintain offline, encrypted backups of critical data" and test them "in a disaster recovery scenario" (CPG 2.R).\[28\]
- **NCSC**: four rules (offline, recovery, 3-2-1, regular), with "never having all backups connected (or 'hot') at the same time". Six on-premises principles: isolate; update; resilient to destructive actions; restore from earlier versions; key management; alerts on privileged actions. Five cloud principles, including keeping backups "according to a fixed time period, rather than a fixed number of backups". MFA for any request to alter or destroy data. Backup admin credentials kept separate from the rest of the network.\[20\]\[30\]\[31\]

**What counts as a restore test.** It is a real restore into an isolated location, followed by a check that the restored thing works: SQL with `DBCC CHECKDB` and an application login, AD with a DC booted in an isolated network, Microsoft 365 with an item opened. A green job status, a checksum or `RESTORE VERIFYONLY` doesn't count; VERIFYONLY only checks that the backup set is readable, some headers, checksums and free space.\[1\] Our position: run a monthly small restore per system, and an annual full drill of SQL plus one DC plus one mailbox and site, timed against your RTO.

**What to back up.**
- *Microsoft 365*: Exchange, OneDrive, SharePoint and Teams files, plus Entra configuration (CA policies, app registrations). Entra Backup and Recovery Standard (7 days, P1) and Premium (preview, 30 days) cover directory objects.\[1\] For the offline copy, use a third-party backup that writes outside Microsoft's tenant. Microsoft 365 Backup alone is append-only and deletable.
- *Active Directory*: system state of at least one DC per domain, with an AD-aware (VSS) backup, daily, and never older than the tombstone lifetime (180 days). Keep the DSRM password and the built-in Administrator password history "for as long as the backups are valid". Turn on the AD Recycle Bin for single-object restores.\[1\]
- *SQL Server*: the full recovery model with log backups gives point-in-time restore. The simple recovery model loses everything since the last backup.\[1\] Back up master and msdb, the application's config, and its licence and installer media (CISA: store "source code or executables with offline backups").\[28\]

**RTO and RPO on a small budget.** Write one line per system: maximum tolerable data loss (RPO) and maximum tolerable downtime (RTO). Then pick the cheapest mechanism that meets each. Microsoft 365 Backup gives a 10-minute RPO for Exchange.\[1\] SQL log backups every 15 minutes give roughly a 15-minute RPO (our example, not a Microsoft figure). AD backed up daily gives 24 hours. Time an actual restore to prove the RTO. Microsoft tells SQL admins to record "the time required to restore the test backups".\[1\] Costs that are known: Microsoft 365 Backup at $0.15 per GB per month, so 300 GB comes to about $540 a year (secondary arithmetic).\[56\]

### 4.4 The first day of ransomware

**Order for a two-person team (CISA checklist first, NCSC added):**
1. One person isolates. CISA: "Determine which systems were impacted, and immediately isolate them". Take the network offline at the switch if several systems are hit, or unplug cables and Wi-Fi. NCSC: "Immediately disconnect the infected computers… from all network connections" (snippet).\[29\]\[32\]
2. Power devices down only if you can't disconnect them (CISA).\[29\]
3. Talk out of band, by phone. CISA warns attackers may be watching your email.\[57\]
4. The other person calls the insurer's hotline and the incident-response firm, then reports. In the US that is CISA, FBI or IC3. NCSC reporting steps: not found on a primary page.
5. Reset credentials, "especially for administrator and other system accounts" (NCSC, snippet).\[32\] Use an emergency account for Entra.
6. Preserve evidence, triage and restore by business priority. Restore "from offline, encrypted backups based on a prioritization of critical services" (CISA step 17). Check that the backup "is free from any malware" before restoring (NCSC).\[32\]\[57\]

**Keep on paper, in the safe and off site:** the incident response plan and contacts (CISA asks for a hard copy or offline version); network documentation ("keep offline backups and hard copies on site");\[27\]\[28\] emergency-account custody notes; DSRM and built-in Administrator passwords; backup console recovery codes; insurer policy number and hotline; the priority list of systems with restore order and RTO; SQL and DC restore runbooks.

**Published figures and who paid:**

| Study | Measured | Sample | Effect | Year | Funded by | Repeated? |
|---|---|---|---|---|---|---|
| Sophos, *Impact of compromised backups* | Attackers attempted to compromise backups | 2,974 victims, Vanson Bourne survey | 94% attempted; 57% succeeded across all sectors (79% energy and utilities, 30% IT and telecoms); 26% vs 46% fully recovered in a week | 2024 | Sophos (vendor-commissioned, "vendor-agnostic" survey) | Annual Sophos State of Ransomware |
| Veeam Ransomware Trends | Repositories targeted or affected | 1,200 (2023); 1,300 orgs including 900 attacked (2025, secondary) | 93% (2023), 96% with 76% affected (2024), 89% with 34% modified or deleted (2025)\[58\]\[59\]\[60\] | 2023–25 | Veeam (Vanson Bourne fieldwork) | Yes, yearly; figures stay in the 89–96% band |
| Veeam 2024 | Data not recoverable | as above | 43% of affected data not recovered (secondary)\[61\] | 2024 | Veeam | No independent replication |

These are self-reported surveys by backup and security vendors who sell the fix. They are not peer reviewed. The two vendors agree with each other, which helps, but neither study is independent. Restore-failure rates measured independently: not found.

### 4.5 Windows PCs

- **Intune or Group Policy:** Business Premium includes Intune Plan 1; Microsoft Learn's "Device management and application management in Microsoft 365 Business Premium" says "Business Premium includes Microsoft Intune Plan 1". For an estate that is hybrid-joined today, keep Group Policy for what already works. Use Intune for LAPS (backed up to Entra), BitLocker recovery-key escrow, compliance-based CA and updates. Move new PCs to Entra-joined with Autopilot as you replace them. Microsoft source for BitLocker key escrow and cost to run: not found this run.
- **Windows LAPS:** Intune Plan 1 plus Entra ID Free. It rotates on a schedule and backs up to Entra or AD. Contested: one Microsoft Q&A answer claims Windows 11 Pro lacks Windows LAPS. That conflicts with Microsoft listing LAPS as built into Windows.\[1\] Test on one Pro PC before relying on either.
- **Updates:** Business Premium carries rights to the Windows Update for Business deployment service (Microsoft, 2023).\[5\] Secondary sources say Windows Autopatch features came to Business Premium in April 2025, without support requests to Microsoft's Autopatch engineers. Windows Update for Business has been renamed "Windows Update client policies" (secondary).\[62\]\[63\]
- **Local admin rights:** remove them from users. Use LAPS for the built-in account and Intune endpoint privilege management only if budget allows (pricing not found).
- **Versions:** Windows 11 25H2 (released 30 Sept 2025). Pro reaches end of servicing on 12 October 2027 and Enterprise on 10 October 2028 (secondary for Enterprise). 26H2 exists, with Pro end 10 October 2028 (secondary). 24H2 Pro ended 13 October 2026, and 23H2 Enterprise ended 10 November 2026 (secondary).\[6\]\[7\]\[64\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| ExchangeOnlineManagement | Exchange Online and Purview PowerShell | 3.11.1 | 2026-11-11 | `Install-Module ExchangeOnlineManagement -Scope CurrentUser` | Not found | powershellgallery.com\[37\]\[65\] |
| Microsoft.Graph PowerShell SDK | Entra and Microsoft 365 automation | 2.41.2 (secondary: icewolf blog) | ~Oct 2026 (secondary) | `Install-Module Microsoft.Graph -Scope CurrentUser` | Not verified this run | blog.icewolf.ch |
| Microsoft Entra PowerShell | AzureAD-alias migration (`Enable-EntraAzureADAlias`) | Not found | GA early 2025 (secondary) | `Import-Module Microsoft.Entra.Users` | Not found | techcommunity.microsoft.com |
| ScubaGear | Checks a tenant against SCuBA | v2.0.0 (secondary)\[41\] | 2026-10-22 (secondary)\[41\] | Not verified | Not verified | stingrai.io (secondary) |
| Windows LAPS | Local admin password rotation | Built into Windows | — | Intune > Endpoint security > Account protection | Windows licence | learn.microsoft.com |
| Microsoft 365 Backup | In-tenant backup | Service | GA 2024 (secondary) | Microsoft 365 admin center > Settings > Microsoft 365 Backup | Pay as you go | learn.microsoft.com |
| repadmin | AD backup age check | Built into Windows Server | — | `repadmin /showbackup`\[1\] | Windows Server | learn.microsoft.com |
| DBCC CHECKDB | Consistency check after a test restore | SQL Server built-in | — | `DBCC CHECKDB (N'db') WITH NO_INFOMSGS` | SQL Server | learn.microsoft.com |
| PowerShell 7 | Runtime for the EXO module (7.6 minimum) | 7.7.0 (secondary) | Nov 2026 (secondary) | `winget install Microsoft.PowerShell` (not verified) | Not verified | blog.icewolf.ch |

## 6. Changing in the next 12 months

- **12 Oct 2027:** Windows 11 25H2 Home and Pro, and 24H2 Enterprise and Education, reach end of servicing.\[64\]\[66\] **Flag: within 12 months.**
- **Renewals from now on:** the 1 July 2026 list prices apply at each customer's first renewal (Business Standard $14, Business Basic $7; Business Premium unchanged at $22; Microsoft licensing news, announced 4 December 2025, quoted via saaspricealerts.com).
- **Entra Backup and Recovery Premium** is in public preview (from 20 Nov 2026).\[1\] Its GA date and price were not found.
- **ExchangeOnlineManagement:** `UseRpsSession` was deprecated in 3.9.2, and 3.10.0+ needs PowerShell 7.6 on PS7.\[37\] Remove `-UseRPSSession` from scripts.
- **Already past and still biting:** MSOnline retired (May 2025). AzureAD retired (after July 2025; secondary says scripts stopped in mid-October 2025). Mandatory MFA Phase 2 postponement ended 1 July 2026. Windows 11 24H2 Pro ended 13 Oct 2026. Windows 10 consumer ESU ended 13 Oct 2026 (secondary).\[64\]\[67\]\[68\] Commercial ESU dates were not found this run.
- **SCuBA v2.0.0** (22 Oct 2026, secondary) moved Defender into a Security Suite baseline and added MS.AAD.9.1v1 for AI agents.\[41\] Re-map the module's SCuBA IDs to v2.0.0 before publishing.

## 7. Common mistakes

1. **AI-written scripts call retired modules.** `Connect-MsolService`, `Set-MsolUser -BlockCredential` and `Connect-AzureAD` stopped working in 2025. Use `Update-MgUser -AccountEnabled:$false` (Microsoft Entra blog).\[9\]\[48\]
2. **Disabling a synced user only in Entra.** The next sync can undo it. Disable in AD (Microsoft revoke page).\[52\]\[69\]
3. **Treating `Revoke-MgUserSignInSession` as instant.** Access tokens live 60–90 minutes outside CAE (Learn).\[14\]\[70\]
4. **Passing an array to `Update-MgDevice`.** A widely copied snippet does `$Device = Get-MgUserRegisteredDevice …; Update-MgDevice -DeviceId $Device.Id`, which fails when a user has more than one device. Microsoft's current page uses `-All | ForEach-Object`.\[45\]\[48\]
5. **Using `Get-MgUser -Search` without `-ConsistencyLevel eventual`.** Microsoft's example includes the parameter.\[48\] Advanced queries need it.
6. **Converting to a shared mailbox without resetting the password.** The old login keeps working (Learn).\[1\]
7. **Leaving auto-forwarding on "Automatic - System-controlled".** Microsoft says its behaviour differs by tenant; set Off.\[1\]
8. **Leaving `-UseRPSSession` in scripts on EXO module 3.9.2+,** and running the module on PowerShell 7 older than 7.6.\[37\]
9. **Excluding emergency accounts from *every* policy and forgetting mandatory MFA.** Without a registered passkey they stall at an MFA registration prompt (secondary, Microsoft Q&A case).\[12\]\[71\]
10. **Taking `RESTORE VERIFYONLY` or a green backup job as a restore test** (SQL Server docs).\[1\]
11. **Trusting "60 days" for the AD tombstone lifetime.** An old Win32 VSS page still says 60. New forests since Windows Server 2003 SP1 default to 180; check yours with the PowerShell query Microsoft gives.\[1\]
12. **Restoring a `.bak` file from outside your trust boundary.** Microsoft warns a malicious backup can "Take over the entire SQL Server instance."\[1\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (learn.microsoft.com) | Terms not opened this run; MicrosoftDocs GitHub repos are commonly CC BY 4.0 (text) and MIT (code), so verify per repo | Yes, short | Yes | Code samples only if the repo shows MIT | "Source: Microsoft Learn, <title>, <URL>, read <date>" |
| Microsoft Tech Community blogs | Microsoft copyright; terms not checked | Short quotes (fair use) | Yes | No | Title, author, URL, date |
| CISA (#StopRansomware, SCuBA PDFs) | US federal works, generally not under US copyright (17 U.S.C. §105); ScubaGear repo licence not verified | Yes | Yes | Only after checking the repo licence | "CISA, <doc>, <date>" |
| NIST (CSF 2.0) | US federal work | Yes | Yes | n/a | "NIST CSWP 29 (CSF 2.0)" |
| NCSC (ncsc.gov.uk) | Not found (Open Government Licence not confirmed) | Short quotes only until confirmed | Yes | n/a | "© Crown copyright, NCSC, <page>, <date>" |
| Veeam blog and reports | Veeam copyright | Short quotes | Yes | No | Vendor, title, year |
| Sophos blog and report | Sophos copyright | Short quotes | Yes | No | Vendor, title, year |
| PowerShell Gallery pages | Gallery terms; package licences vary | Version facts only | Yes | No | Package page URL |
| Secondary blogs (office365itpros, icewolf, tenable, saaspricealerts, others) | Copyrighted | Short quotes, labelled secondary | Yes | No | Site, URL, date |

## 9. Not found, contested, not covered

**Not found:** SCuBA MS.EXO.17.x audit wording. NCSC guidance on Microsoft 365 administrator accounts, not paying ransoms, reporting routes and paper copies. NCSC website licence. A Microsoft source on shared-vault rotation, API keys and app-registration ownership at offboarding. Offline-PC cached-logon duration. Microsoft.Graph version on the Gallery. Microsoft Entra PowerShell version. Licences of the PowerShell modules and ScubaGear. Independent (non-vendor) studies of backup compromise or restore failure. Any measurement that a domain-joined backup server is the usual entry point. The origin of the plain 3-2-1 rule. Commercial Windows 10 ESU dates. SQL Server current versions and end-of-support dates (not researched).

**Contested:**
- Entra Backup and Recovery history: the Microsoft 365 Backup overview says Standard keeps "up to seven days". The Graph API overview says it "retains up to five days of history".\[1\] Use 5 days for planning until Microsoft reconciles them.
- Microsoft 365 Backup retention: the Graph API overview says "up to one year". The Backup overview and What's new say up to 10 years for SharePoint and OneDrive (from 31 Oct 2026).\[1\] The newer pages are probably right; the Graph page appears stale.
- AD tombstone default: 60 days (Win32 VSS page) against 180 days (Windows Server pages). 180 applies to forests created since Windows Server 2003 SP1.\[1\]
- Whether auditing is on by default in Business plans: most secondary sources say yes; hard2bit.com (secondary) says it must be switched on by hand.\[72\] Check with `Get-AdminAuditLogConfig` (not verified this run).
- "Sophos 2026: 96% targeted, 76% compromised" (cyberfortress.com, secondary). These figures exactly match Veeam 2024 and are probably misattributed.\[35\]\[73\] Don't use them.
- Windows LAPS on Windows 11 Pro (see 4.5).

**Not covered (Standard questions, for a later run):** 6. Mail that arrives: SPF, DKIM and DMARC, Google, Yahoo and Microsoft sender rules, moving to p=reject. 7. Lists a small company needs: assets, accounts, domains, certificates, renewal dates. 8. Insurance, CMMC and NIST SP 800-171 requirements.

## Sources

1. Microsoft Learn
2. [Azure Active Directory: Secure Cloud Business Applications Minimum Viable Secure Configuration Baselines](https://www.cisa.gov/sites/default/files/2024-05/CISA%20SCuBA%20Microsoft%20Azure%20Active%20Directory%20SCB.pdf)
3. [Microsoft 365 Audit Log Retention (2026): 180 Days vs 1 Year](https://www.brocent.com/blog/posts/microsoft-365-unified-audit-log-retention-check)
4. [audit search](https://learn.microsoft.com/en-in/purview/audit-search)
5. [What’s New in Windows Autopatch: Microsoft Ignite 2023 Edition](https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-autopatch-microsoft-ignite-2023-edition/3982944)
6. [Windows 11 Version End Dates: 24H2, 25H2 and 26H2](https://smallbizitguide.com/windows-11-version-end-of-servicing-dates/)
7. [Windows 11 25H2 End of Support: October 12, 2027 (Home and Pro)](https://endoflife.ai/article-windows-11-25h2-eol)
8. [MSOnline and AzureAD PowerShell retirement - Act Fast!](https://blog.admindroid.com/azure-ad-msol-modules-retirement-upgrade-to-microsoft-graph-powershell/)
9. [The End of AzureAD PowerShell - What Now? - pr0mpt](https://www.pr0mpt.com/2025-11-05-the-end-of-azuread-powershell/)
10. [Manage emergency access admin accounts - Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access)
11. [Break-Glass Accounts: When Conditional Access Locks Everyone Out](https://leonidastek.com/blog/conditional-access-break-glass-account)
12. [Break-glass accounts in Entra: passkeys, exclusions, alerts](https://cloudrunbook.com/blog/break-glass-accounts-done-properly/)
13. [Configurable Token Lifetimes - Microsoft identity platform](https://learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes)
14. [Access tokens in the Microsoft identity platform - Microsoft identity platform](https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens)
15. [Revoke user access in an emergency in Microsoft Entra ID - Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)
16. [Revoke a Departed Administrator's Access Across a Hosted Estate](https://netleverage.com/ffb9917-articles/revoke-departed-administrator-access-checklist.html)
17. [Revoke Sessions Isn't Enough: What Ends M365 Access](https://www.iampathway.com/blog/revoke-sessions-attacker-still-in-microsoft-365)
18. [3-2-1 Backup Rule Explained: Do I Need One?](https://www.veeam.com/blog/321-backup-rule.html)
19. [The 3-2-1-1-0 backup rule, explained](https://servatum.io/guides/3-2-1-1-0/)
20. <https://www.ncsc.gov.uk/pdfs/blog-post/offline-backups-in-an-online-world.pdf>
21. [Set up multifactor authentication for users](https://learn.microsoft.com/en-us/microsoft-365/security/set-up-multi-factor-authentication?view=o365-worldwide)
22. [Exchange Online: Secure Cloud Business Applications Minimum Viable Secure Configuration Baselines](https://www.cisa.gov/sites/default/files/2024-05/CISA%20SCuBA%20Microsoft%20Exchange%20Online%20SCB.pdf)
23. [800-53|SA-9\<!-- --\>](https://www.tenable.com/audits/references/800-53/SA-9)
24. [The NIST Cybersecurity Framework (CSF) 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
25. [PR.DS-11](https://security-resilience.ai/csf/pr.ds-11.html)
26. [NIST-CSF-PR.DS-11: PR.DS-11](https://muonpartners.au/frameworks/nist-csf/NIST-CSF-PR.DS-11)
27. [TLP:CLEAR #StopRansomware Guide Publication: October 2023](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf)
28. [TLP:CLEAR Disclaimer: This document is marked TLP:CLEAR. Disclosure is not](https://media.defense.gov/2023/May/23/2003227891/-1/-1/0/CSI-StopRansomware-Guide.PDF)
29. [cisa.gov central@cisa.dhs.gov Linkedin.com/company/cisagov](https://www.cisa.gov/sites/default/files/publications/Ransomware_Response_Checklist_508.pdf)
30. <https://www.ncsc.gov.uk/pdfs/guidance/principles-for-ransomware-resistant-cloud-backups.pdf>
31. [Principles for ransomware-resistant on premises backups](https://www.ncsc.gov.uk/collection/ransomware-resistant-backups/principles-for-ransomware-resistant-on-premises-backups)
32. [Ransomware attack](https://www.ncsc.gov.uk/section/respond-recover/sole-ransomware-attack)
33. [Multi-factor authentication for your corporate online services](https://www.ncsc.gov.uk/collection/mfa-for-your-corporate-online-services/recommended-types-of-mfa)
34. [The impact of compromised backups on ransomware outcomes](https://www.sophos.com/en-us/blog/the-impact-of-compromised-backups-on-ransomware-outcomes)
35. [Insights Insights Ransomware Trends Report](https://www.primesys.co.uk/wp-content/uploads/2024/10/Veeam-2024-ransomware-trends-report.pdf)
36. [Windows 11 Home and Pro - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-11-home-and-pro)
37. [PowerShell Gallery](https://www.powershellgallery.com/packages/ExchangeOnlineManagement/3.11.1)
38. [Action required: MSOnline and AzureAD PowerShell retirement - 2025 info and resources](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/action-required-msonline-and-azuread-powershell-retirement---2025-info-and-resou/4364991)
39. [What’s new in Microsoft Entra](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/what%E2%80%99s-new-in-microsoft-entra-%E2%80%93-march-2025/4352581)
40. [Microsoft 365 price increase 2026: Business Basic, Standard, E3 and more (from July 1)](https://saaspricealerts.com/price-increases/microsoft-365-2026/)
41. [Microsoft 365 Security Assessment: Scope and Cost (2026)](https://www.stingrai.io/blog/microsoft-365-security-assessment-2026)
42. [CISA SCuBA Microsoft 365 Entra ID v1.5.0\<!-- --\>](https://www.tenable.com/audits/CISA_SCuBA_M365_Entra_ID_v1.5.0)
43. [Microsoft Purview Audit: Find Who Did What in 2026](https://techcertguide.blog/microsoft-purview-audit/)
44. [Conditional Access Policies Every Business Should Consider in Microsoft 365](https://cybernerds.io/blog/conditional-access-policies-m365)
45. [Revoke Access in Microsoft Entra ID](https://dynamicendpoints.com/revoke-user-access-in-microsoft-entra-id-a-comprehensive-security-measure/)
46. [Removing Access for Terminated Employees: A Termination-Day Plan](https://ezonboard.io/articles/removing-access-for-terminated-employees)
47. [Entra ID Revoke User Sessions: Block Sign-In and Prove It](https://www.kbytechnologies.com/graduate/identity-and-access-management/revoke-user-sessions-microsoft-entra-id-suspected-account-compromise)
48. [entra-docs/docs/identity/users/users-revoke-access.md at main · MicrosoftDocs/entra-docs · GitHub](https://github.com/MicrosoftDocs/entra-docs/blob/main/docs/identity/users/users-revoke-access.md)
49. [What Revoke Sessions Actually Stops in Microsoft Entra ID](https://ridgelinecyber.com/blog/entra-id-revoke-sessions-what-keeps-working/)
50. [Contain and recover from an active AI-enabled intrusion in Microsoft cloud](https://learn.microsoft.com/en-us/security/saf/scenarios/minimize-damage/ai-enabled-attacks-contain-recover)
51. [Continuous Access Evaluation explained — Solving Microsoft 365](https://www.solvingmicrosoft365.com/guides/continuous-access-evaluation-explained/)
52. [How to offboard a user in Microsoft 365: MSP guide (2026) - Rallied](https://rallied.ai/blog/microsoft-365-user-offboarding-msp/)
53. [NIST CSF 2.0 Protect Function: All 22 Outcomes Explained](https://nhimg.org/nist-csf-2-0-protect-function-guide)
54. [NIST CSF 2.0 PR.DS Data Security: Outcomes and Evidence](https://nhimg.org/nist-csf-2-0-pr-ds-data-security-category-guide)
55. [NIST CSF 2.0 Recover function: backup and recovery testing](https://s90.com/insights/nist-csf-backup-and-recovery-testing)
56. [Backup solutions for small business (2027 prices)](https://www.flamingo.run/blog/backup-solutions-for-small-business)
57. [CISA MS-ISAC Ransomware Guide](https://www.cisa.gov/sites/default/files/2023-01/CISA_MS-ISAC_Ransomware%20Guide_S508C.pdf)
58. [Backup Repositories Targeted in 93% of Ransomware Attacks - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/backup-targeted-93-per-cent/)
59. [Insights Insights Ransomware Trends Report RANSOMWARE TRENDS REPORT 2024](https://webobjects2.cdw.com/is/content/CDW/cdw/on-domain-ca/brand/veeam/dec-2024/veeam-dec-2024-2024-ransomware-trends-report.pdf)
60. [Building ransomware-resilient backups](https://kb.backupsec.com/en/blog/ransomware-resilient-backups)
61. [Veeam Publishes Ransomware Trends Report, Debuts 'Data Cloud Vault' -- Virtualization Review](https://virtualizationreview.com/articles/2024/06/04/veeam-data-cloud.aspx)
62. [Windows Autopatch for Financial Institutions: Patch Eligible Windows Devices in Rings](https://www.myabt.com/blog/windows-autopatch-financial-institutions)
63. [Windows Autopatch vs Intune Update Rings: 3 Checks](https://www.netsysgroup.com/blog/intune-vs-windows-autopatch-for-business)
64. [Windows 11 24H2 Support Ends October 13, 2026: Upgrade to 25H2](https://windowsforum.com/news/windows-11-24h2-support-ends-october-13-2026-upgrade-to-25h2.439828/)
65. [ExchangeOnlineManagement 3.11.1 released - Icewolf Blog](https://blog.icewolf.ch/archive/2026/11/11/exchangeonlinemanagement-3-11-1-released/)
66. [Windows 11 24H2 Home and Pro Updates Have Ended, and 25H2 Buys Less Than a Year](https://www.digitalcitizen.life/windows-11-24h2-end-of-updates-25h2-26h2-support-dates/)
67. [Action required: MSOnline and AzureAD PowerShell retirement - 2025 info and resources - Argon Systems](https://argonsys.com/microsoft-cloud/library/action-required-msonline-and-azuread-powershell-retirement-2025-info-and-resources/)
68. [Azure AD Graph and MSOnline Retirement: Migrate to Graph](https://nhimg.org/azure-ad-graph-and-msonline-retirement-guide)
69. [Microsoft Entra ID Session Revocation: Does It Sign Out Every App?](https://en.ittrip.xyz/windows/troubleshooting/entra-session-revocation)
70. [The Malware Is Gone. The Token Still Works. Limiting Token Lifetimes in Entra ID](https://www.modern42.com/blog/entra-id-token-lifetime-controls-cae-sign-in-frequency)
71. [Break-Glass Accounts in 2026: What Mandatory MFA Enforcement Means for Your Emergency Access Design](https://www.cloudharborconsulting.cloud/post/break-glass-accounts-in-2026-what-mandatory-mfa-enforcement-means-for-your-emergency-access-design)
72. [Purview Audit: 5 checks and alerts for Microsoft 365](https://hard2bit.com/en/blog/purview-audit-microsoft-365-checks-retention-alerts-kql/)
73. [Ransomware Targets Backups in 96% of Attacks: 2026 Data](https://cyberfortress.com/blog/your-backups-are-the-target-not-the-safety-net/)
