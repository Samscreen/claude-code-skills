# Microsoft 365 and Entra ID for a small company

Read this for setting up or checking Microsoft 365 and Entra ID in a company of about 20 to 200
people: what to turn on first and which license it needs, emergency accounts, moving from security
defaults to Conditional Access, the audit log, mail forwarding, app consent, sharing, and managing
Windows PCs with Intune.

Ending someone's access is `people-leaving`. Backing up mail and files is `backup-and-recovery`.
SPF, DKIM, DMARC and mail from scanners and apps are `email-authentication`. On-premises domains are
`windows-admin`'s and `active-directory-security`'s, Azure subscriptions `cloud`'s, and sign-in for
an application you write `security`'s `sign-in-and-recovery`.

## Rules

1. **Make two emergency accounts before any other change,** and test them every 90 days (fact
   `m365-emergency`).
2. **Everyone uses MFA.** Security defaults do it free; Conditional Access does it with exceptions
   you control, and needs a license (facts `m365-defaults`, `m365-ca-license`).
3. **Turn the audit log on by hand, and check it's on.** On Business Basic, Standard and Premium
   it's off until you do (fact `m365-audit-off`).
4. **Give administrators separate accounts,** used for nothing else, with a passkey. Keep Global
   Administrators between two and eight (fact `m365-scuba-admins`).
5. **Set mail forwarding to *Off* outright.** *Automatic* means different things in different
   organizations (fact `m365-forwarding`).
6. **Don't let people approve apps for themselves.** The default lets them (fact `m365-consent`).
7. **Try every Conditional Access policy in report-only mode for a week** before it enforces (fact
   `m365-report-only`).
8. **Escrow the BitLocker key before encrypting,** and manage each local administrator password with
   Windows LAPS.
9. **Measure against a published baseline, then write down where you differ.** CISA's SCuBA
   baselines are free; they bind only US federal agencies, so treat them as a reference.

### What each plan includes

| You want | Basic, Standard | Premium | Neither |
|---|---|---|---|
| MFA through security defaults | Yes | Yes | |
| Conditional Access (Entra ID P1) | No | Yes | |
| Intune, and Defender for Business | No | Yes | |
| Defender for Office 365 Plan 1 | No | Yes | |
| Risk-based policies, admin roles on request (Entra ID P2) | No | No | An add-on |
| LAPS passwords kept in Entra ID | Yes | Yes | |

The Business plans stop at 300 users (fact `m365-plans`). US list prices since 2026-07-01, per user
a month: Basic $7, Standard $14, Premium $22 (fact `m365-price`). An $8 step from Standard buys
Conditional Access, Intune and Defender, so Premium is the usual choice once PCs need managing.

### The first settings, in order

| # | Setting | Set it to | License |
|---|---|---|---|
| 1 | Emergency accounts | Two, as below | Any |
| 2 | MFA | Security defaults on, or Conditional Access for all users | Any, or P1 |
| 3 | Audit log | On (commands below) | Any |
| 4 | Admin accounts | Separate, cloud-only, passkey, fewest roles that work | Any |
| 5 | Old sign-in methods and device codes | Blocked; security defaults block both (test device codes in a tenant older than July 2026, fact `m365-device`) | Any, or P1 |
| 6 | Forwarding to outside addresses | *Off* in the outbound spam policy | Any |
| 7 | User consent to apps | Verified publishers and low-risk permissions at most; others ask | Any |
| 8 | App registration by users | Off | Any |
| 9 | SharePoint and OneDrive sharing | Existing guests, or guests who sign in; links default to *Specific people* | Any |
| 10 | SMTP AUTH | Off for the organization, on only for a mailbox that needs it. Passwords for it go off by default from January 2027 (fact `eml-smtp-jan`), so move devices first | Any |

Settings 4 to 10 match SCuBA's policies, with its wording softened where a small company needs guest
sharing. Before 5 and 10, read the sign-in log for a scanner or an old app that would stop.

```powershell
Connect-ExchangeOnline

# Read first
Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled
Get-HostedOutboundSpamFilterPolicy | Format-Table Name, AutoForwardingMode
Get-Mailbox -ResultSize Unlimited |
    Where-Object { $_.ForwardingSmtpAddress -or $_.ForwardingAddress } |
    Format-Table UserPrincipalName, ForwardingSmtpAddress, ForwardingAddress

# Then change. Remove -WhatIf once the preview is right.
Set-AdminAuditLogConfig -UnifiedAuditLogIngestionEnabled $true -WhatIf
Set-HostedOutboundSpamFilterPolicy -Identity Default -AutoForwardingMode Off -WhatIf
```

Run the audit check in Exchange Online PowerShell. The same command in Security & Compliance
PowerShell always answers `False` (fact `m365-audit-off`). Records last 180 days without an E5
license (fact `m365-audit-days`), so export what you'll need for longer.

### Emergency accounts

- **Two or more, cloud-only,** on the `onmicrosoft.com` domain, as permanent Global Administrators.
- **Each has its own passkey (FIDO2 key),** a different method from your daily admin accounts. They
  need MFA too: Microsoft now requires it for its admin portals (fact `m365-emergency-mfa`).
- **Leave them out of every Conditional Access policy that blocks or restricts sign-in** (fact
  `m365-emergency`). Report-only policies need no exclusion.
- **Keep the keys in two separate, fireproof places,** and alert on any sign-in.
- **Test at least every 90 days,** and when an administrator leaves.

### From security defaults to Conditional Access

The two can't run together: existing Conditional Access policies stop you turning security defaults
on, and while they're on you can create policies but not turn them on (fact `m365-either`). So
prepare for a week, then switch in one sitting:

1. Create the policies from Microsoft's templates in report-only mode: MFA for all users,
   phishing-resistant MFA for administrators, block legacy authentication, block device code flow.
2. Exclude the emergency accounts, and read the report-only results for a week.
3. Turn security defaults off and the policies on, one after the other, then sign in with a normal
   account, an administrator and an emergency account.

If the license lapses, the policies stay but can't be edited, so renew before you change plans.

### Windows PCs

- **Join new PCs to Entra ID and enroll them in Intune.** A PC only *registered* with Entra ID can't
  use LAPS there (fact `m365-laps`).
- **Require BitLocker by policy, with the option that won't encrypt until the key is stored** (fact
  `m365-bitlocker`). Read one key back as a test. Export keys before deleting any device record.
- **Turn on LAPS in Entra ID and by Intune policy.** Entra ID Free is enough to store the passwords;
  the Intune policy needs Intune Plan 1 (fact `m365-laps`).
- **Take away daily local administrator rights,** and keep one named way to get them back.
- **Update in rings:** IT first, a few volunteers next, then everyone. Windows Autopatch does this,
  and comes with Business Premium (fact `m365-autopatch`).

| Windows 11 version | Home and Pro | Enterprise |
|---|---|---|
| 24H2 | ended 2026-10-13 | ends 2027-10-12 |
| 25H2 | ends 2027-10-12 | ends 2028-10-10 |
| 26H2 | ends 2028-10-09 | ends 2029-10-09 |

The Pro dates are fact `m365-win11`, the Enterprise ones fact `m365-win11-ent`.

## Mistakes

- **Assuming the audit log is on.** On the Business plans, you find out after the incident (fact
  `m365-audit-off`).
- **An emergency account without MFA,** as older advice had it. It can't open the admin portals
  (fact `m365-emergency-mfa`).
- **Turning security defaults off "for now"** with no Conditional Access behind them.
- **A blocking policy for all users with nobody excluded.** That's how a company locks itself out.
- **A user account running a script.** Mandatory MFA stops it; use a workload identity (fact
  `m365-emergency-mfa`).
- **Scripts on the MSOnline module.** It retired on 2025-05-30 (fact `m365-msonline`); use
  Microsoft Graph PowerShell.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Audit log off | The check above prints `False` | `BLOCKER` | Turn it on |
| No MFA for all | Security defaults off and no enforced policy | `BLOCKER` | One or the other, today |
| Emergency accounts | Fewer than two, synced, or untested for 90 days | `BLOCKER` | As above |
| Too many Global Administrators | More than eight, or daily accounts holding it | `GAP` | Lesser roles, separate accounts |
| Forwarding outside | *Automatic* or *On*; mailboxes that forward, by setting or by inbox rule | `GAP` | *Off*; allow one policy per need |
| User consent open | Users can approve any unprivileged app | `GAP` | Restrict it; admin consent requests on |
| Keys not escrowed | Encrypted PCs with no key in Entra ID or AD | `GAP` | Back them up now |
| PCs past support | Versions past the table's dates | `BLOCKER` | Update, or replace |

## Why

- **The reason:** whoever holds a stolen sign-in is past most other defenses, so identity settings
  come before any product. Emergency accounts come first because later steps can lock you out.
- **What others do:** leave the defaults, which allow app consent and, on these plans, keep no
  searchable audit log.
- **What it costs:** a day or two, two or four security keys, and the step up to Premium. People
  meet an extra prompt.
- **When to choose differently:** under about 20 people with no managed PCs, security defaults and
  Standard are enough. Where P2 is bought, have people request admin roles instead of holding them.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `m365-emergency` | Two or more, excluded from blocking policies, tested every 90 days | [Emergency access](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) | "Create two or more emergency access accounts." and "Exclude emergency access accounts from Conditional Access policies that block or restrict sign-in." and "Validate account functionality at least every 90 days." | 2026-12-26 | 2027-06-26 |
| `m365-emergency-mfa` | Mandatory MFA covers emergency accounts, and users running scripts | [Mandatory MFA](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) | "are also required to sign in with MFA once enforcement begins" and "those user identities need to sign in with MFA once enforcement begins" | 2026-12-26 | 2027-03-26 |
| `m365-defaults` | Security defaults suit the free tier and block old sign-in | [Security defaults](https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults) | "Organizations using the free tier of Microsoft Entra ID licensing." and "Blocking device code flow" | 2026-12-26 | 2027-06-26 |
| `m365-either` | Not both at once | [Microsoft 365 admin](https://learn.microsoft.com/en-us/microsoft-365/admin/security-and-compliance/set-up-multi-factor-authentication) | "Conditional Access policies which prevents you from enabling security defaults" and "you can create new Conditional Access policies, but you can't turn them on" | 2026-12-26 | 2027-06-26 |
| `m365-device` | Device codes blocked by security defaults | [Security defaults](https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults) | "Starting July 1, 2026, all new Microsoft Entra tenants block device code flow" | 2026-12-26 | 2027-06-26 |
| `m365-ca-license` | Conditional Access needs P1 | [Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview) | "Using this feature requires Microsoft Entra ID P1 licenses." | 2026-12-26 | 2027-06-26 |
| `m365-report-only` | A week in report-only first | [Plan Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/plan-conditional-access) | "Enable each policy in report-only mode for at least one week before enforcement." | 2026-12-26 | 2027-06-26 |
| `m365-plans` | What the Business plans include | [Security overview](https://learn.microsoft.com/en-us/microsoft-365/admin/security-and-compliance/m365b-security-overview) | "small to medium sized businesses up to 300 users" and "Business Premium also includes Microsoft Entra ID P1" | 2026-12-26 | 2027-03-26 |
| `m365-price` | US list prices from July 2026 | [Microsoft licensing news](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates) | Checked by hand, 2026-12-26: “Pricing updates take effect July 1, 2026.” and “Existing customers remain on current pricing until renewal.” | 2026-12-26 | 2027-03-26 |
| `m365-audit-off` | Auditing is off by default on the Business plans | [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable) | "including Microsoft 365 Business Basic, Business Standard, and Business Premium" and "property is always False, even when auditing is turned on" | 2026-12-26 | 2027-03-26 |
| `m365-audit-days` | 180 days without E5 | [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search) | "retains audit records for 180 days" | 2026-12-26 | 2027-06-26 |
| `m365-forwarding` | *Automatic* varies | [External forwarding](https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding) | "Because the behavior can differ by organization" | 2026-12-26 | 2027-06-26 |
| `m365-consent` | Users can approve apps by default | [User consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent) | "By default, all users are allowed to consent to applications" | 2026-12-26 | 2027-06-26 |
| `m365-scuba-admins` | SCuBA's range for Global Administrators | [SCuBA, v2.0.0](https://raw.githubusercontent.com/cisagov/ScubaGear/v2.0.0/PowerShell/ScubaGear/baselines/aad.md) | "A minimum of two users and a maximum of eight users" | 2026-12-26 | 2027-06-26 |
| `m365-laps` | Free tier stores LAPS passwords; not for registered devices | [LAPS in Entra ID](https://learn.microsoft.com/en-us/entra/identity/devices/howto-manage-local-admin-passwords); [Intune LAPS](https://learn.microsoft.com/en-us/intune/device-security/laps/overview) | "LAPS is available to all customers with Microsoft Entra ID Free or higher licenses." and "Microsoft Entra registered devices aren't supported." | 2026-12-26 | 2027-06-26 |
| `m365-bitlocker` | A setting waits for the key to be stored | [BitLocker recovery](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview) | "Do not enable BitLocker until recovery information is stored" | 2026-12-26 | 2027-12-26 |
| `m365-autopatch` | Autopatch comes with Business Premium | [Windows Autopatch](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview) | "available to Business Premium and A3+ licenses" | 2026-12-26 | 2027-06-26 |
| `m365-win11` | Pro end dates, given as the next morning in UTC | [Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-11-home-and-pro) | "10/13/2027" and "10/10/2028" | 2026-12-26 | 2027-03-26 |
| `m365-win11-ent` | Enterprise end dates | [Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-11-enterprise-and-education) | "10/13/2027" and "10/11/2028" | 2026-12-26 | 2027-03-26 |
| `m365-msonline` | MSOnline is retired | [Migration FAQ](https://learn.microsoft.com/en-us/powershell/azure/active-directory/migration-faq) | "As of May 30, 2025, MSOnline is retired." | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/) | Settings, licenses, dates | CC BY 4.0 where stated: short quotes, attributed |
| [CISA ScubaGear](https://github.com/cisagov/ScubaGear) | The order of settings | CC0 1.0 |
| [Microsoft](https://www.microsoft.com/) | Prices | Copyright Microsoft: short quotes |
