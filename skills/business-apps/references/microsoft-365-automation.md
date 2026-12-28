# Microsoft 365 automation

Read this to automate Outlook, SharePoint, OneDrive or Teams with a Power Automate flow or a program
on Microsoft Graph: permissions, credentials, limits, a flow whose owner leaves, noticing a stop,
and what's ending.

Running the tenant is `operations`' `microsoft-365-admin`, SMTP its `email-authentication`, and a
leaver's accounts its `people-leaving`. Scripts and HTTP calls in general are `coding`'s
`powershell-scripts` and `python-http-clients`; scripts in workbooks, `office-scripts-and-add-ins`'.

## Rules

1. **Use a flow for a small job between Microsoft 365 apps, and Graph for a program.**
2. **Build nothing on the methods that are ending,** and find their old uses now.
3. **Give an unattended job its own identity,** a service principal, not a person's account. MFA
   stops scripts that sign in as a user (fact `m365-emergency-mfa`).
4. **Limit that identity to the mailboxes and sites it needs.** Until you do, an application
   permission reaches all of them (fact `m3a-all`).
5. **Prefer a managed or federated identity, then a certificate, then a client secret** (fact
   `m3a-cred`). Put its expiry date in two people's calendars.
6. **On a 429, wait as long as `Retry-After` says** (fact `m3a-retry`), cap the attempts, and never
   resend mail after an unclear result.
7. **Give each flow that matters a second owner, and a failure message to a shared mailbox.**
8. **Watch for silence, not only for errors.**
9. **Keep a one-page list of automations:** purpose, two owners, identity, permissions, license,
   credential expiry, and what to do by hand when it's down.

### Choosing

| The job | Use |
|---|---|
| Approvals, reminders, "tell someone when a file arrives" | A cloud flow; Microsoft 365 plans include standard connectors |
| Many items, or logic that needs tests | Graph, from code in version control |
| A person is at the screen | Graph with delegated permissions: it sees what they see |
| An old Windows program with no API | A desktop flow, last: a changed window breaks it |

The HTTP action, custom connectors and the gateway are premium: $15 per user a month, or $150 for a
Process license on the flow, US list, paid yearly (fact `m3a-price`). Ask the administrator which
connectors are allowed: a data policy change stops a flow at once (fact `m3a-dlp`).

### What ends, and when

| Old method | Date | Instead |
|---|---|---|
| Exchange Web Services in Exchange Online | Being turned off since October 2026, for good on 2027-04-01 (fact `m3a-ews`) | Graph |
| SMTP with a password | Off by default from late January 2027 (facts `eml-smtp-jan`, `eml-smtp-exempt`) | Graph, or OAuth |
| Application Access Policies | No date yet, but don't create new ones (fact `m3a-aap`) | RBAC for Applications |
| SharePoint add-ins and ACS app sign-in | Stopped on 2026-04-02 (fact `m3a-acs`) | Entra ID apps |
| Unmanaged Power Platform developer environments | Deletion starts 2027-01-15, recoverable for 28 days (fact `m3a-dev`) | Export solutions, or make it managed |

- **EWS stopped already?** `Set-OrganizationConfig -EWSEnabled $true` brings it back until then. Its
  allow list comes from 60 days of use, so a quarterly job can be missing (fact `m3a-ews-list`).
- **Microsoft's pages disagree on SMTP:** one lets administrators turn passwords back on, another
  exempts only 50 mailboxes. Plan on the stricter.

### Limiting what an app can reach

**Mail:** use RBAC for Applications in Exchange Online. In PowerShell 7 on Windows or Linux:

```powershell
Connect-ExchangeOnline
# Both IDs come from Enterprise applications, not from App registrations.
New-ServicePrincipal -AppId $AppId -ObjectId $ObjectId -DisplayName 'Report mailer'
New-ManagementScope -Name 'Reports only' -RecipientRestrictionFilter "Alias -eq 'reports'"
New-ManagementRoleAssignment -App $ObjectId -Role 'Application Mail.Send' `
    -CustomResourceScope 'Reports only'
Test-ServicePrincipalAuthorization -Identity $ObjectId -Resource 'reports@example.com'
```

Then **remove the same permission from the app in Entra ID**. The two add up, so a leftover
`Mail.Send` there still reaches every mailbox (fact `m3a-union`), and the test doesn't show it.
Changes take up to 2 hours. This block was parsed, not run: it needs a tenant.

**SharePoint:** consent to `Sites.Selected`, then grant the app `read` or `write` on each site. It
starts with no access (fact `m3a-selected`).

### Sending mail from a program

Register the app, upload its certificate, and let only the job's account read the key.

```python
import random
import time
from pathlib import Path
from urllib.parse import quote

import msal
import requests

GRAPH = "https://graph.microsoft.com/v1.0"
LOGIN = "https://login.microsoftonline.com"


def make_app(tenant: str, client: str, key: Path, cert: Path) -> msal.ConfidentialClientApplication:
    pem = {"public_certificate": cert.read_text("utf-8")}
    pem["private_key"] = key.read_text("utf-8")
    return msal.ConfidentialClientApplication(client, pem, f"{LOGIN}/{tenant}")


def send_mail(
    app: msal.ConfidentialClientApplication, sender: str, to: str, subject: str, text: str,
    attempts: int = 5, longest_wait: float = 300,
) -> str:
    """Send one message; return Graph's request ID for the log."""
    body = {"contentType": "Text", "content": text}
    mail = {"subject": subject, "body": body, "toRecipients": [{"emailAddress": {"address": to}}]}
    for attempt in range(attempts):
        answer = app.acquire_token_for_client(["https://graph.microsoft.com/.default"])
        if "access_token" not in answer:
            raise RuntimeError(f"Sign-in failed: {answer.get('error_description')}")
        reply = requests.post(
            f"{GRAPH}/users/{quote(sender)}/sendMail",
            headers={"Authorization": f"Bearer {answer['access_token']}"},
            json={"message": mail}, timeout=(5, 30),
        )
        request_id = reply.headers.get("request-id", "none")
        if reply.status_code == 202:
            return request_id
        if reply.status_code != 429:
            raise RuntimeError(f"Graph: {reply.status_code}, {request_id}: {reply.text}")
        asked = reply.headers.get("Retry-After", "")
        wait = float(asked) if asked.isdecimal() else 2**attempt + random.random()
        if attempt + 1 == attempts or wait > longest_wait:
            break
        time.sleep(wait)
    raise RuntimeError(f"Still throttled, nothing sent, request {request_id}")
```

- **202 means accepted, not delivered** (fact `m3a-202`).
- **It retries a 429 only.** After a timeout or a 5xx the mail may have gone, so look in Sent Items
  before sending again.
- **Limits per mailbox:** 30 messages a minute and 10,000 recipients a day (fact `m3a-send`).
- **Tested** on Linux with Python 3.14, `msal` 1.40.0 and `requests` 2.34.2, against a local stub
  that checked the certificate's signature. Not run on Windows or a real tenant.

### Reading changes

Ask for a delta on a timer. Save its link after the work is done, expect a change twice, and
start over on `410 Gone` (fact `m3a-delta`). If minutes matter, add subscriptions: mail's end within
seven days (fact `m3a-sub`), so renew them, and keep the timer for what they miss.

### When a flow's owner leaves

1. **Before the account goes, list its flows** in the Power Platform admin center.
2. **Move each flow into a solution, then change its owner.** Outside one you can't (fact
   `m3a-owner`): export it, or save a copy.
3. **Replace the connections too.** They signed in as that person, and fail with the account.
4. **Check the license.** A premium flow is turned off 14 days after (fact `m3a-owner-14`).

A service principal owner avoids most of this. Its premium flow needs a Process license, or a named
co-owner whose license covers it (fact `m3a-sp-license`), and that person can leave too.

### Knowing when it stops

- **Built-in alerts miss a lot.** They're off for some flows, skip administrators, and come at most
  once in 28 days per flow (fact `m3a-alerts`).
- **Flows turn off** after 14 days of errors, or 90 without a trigger unless their license is
  premium (fact `m3a-off`). The admin list shows them as `Suspended`.
- **In the flow:** add a branch with "Configure run after" set to "has failed" and "has timed out".
- **Outside it:** record each success, and have a job elsewhere report when the last is too old.

### Windows or Linux, home or work

- **Cloud flows and Graph run the same from both systems.** Desktop flows need Windows, and on
  Windows Home the cloud can't start them (fact `m3a-home`).
- **Personal accounts:** Power Automate's website no longer takes them; the desktop app does (fact
  `m3a-msa`). Graph reaches personal mail only through its owner's sign-in.
- **At a company,** an administrator approves application permissions, and the data stays off
  private accounts and tools.

## Mistakes

- **One licensed account behind many people's flows.** Microsoft calls that a license violation.
- **Reading over 5,000 SharePoint items without an indexed filter** (fact `m3a-list`). Index the
  column before the list passes 20,000.
- **Sizing a flow by today's limits:** on Microsoft 365 plans, 10,000 actions a day per flow, but
  6,000 per user in a rollout from April 2027 (fact `m3a-limits`). Retries and pages count.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Old methods | EWS, SMTP passwords | `BLOCKER` | Move to Graph |
| Reach | App permissions on all mail or sites | `BLOCKER` | RBAC, `Sites.Selected` |
| Ownership | One owner, or one who left | `GAP` | Second owner or service principal |
| Silence | No check from outside | `GAP` | "Last success", watched |

## Why

### An identity of its own

- **The advice:** a service principal with narrow rights owns the job.
- **The reason:** people leave and change passwords, and a stolen credential reaches whatever its
  permissions allow.
- **What it costs:** an administrator's hour, and a secret to renew.
- **When to choose differently:** a personal reminder can run as its owner.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `m3a-all` | Reaches everything; an administrator grants it | [Learn](https://learn.microsoft.com/en-us/graph/permissions-overview) | "application permission can read any file in the organization" | 2026-12-27 | 2027-06-27 |
| `m3a-cred` | Order of credentials | [Learn](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-application-configuration) | "federated credentials (recommended), a certificate, or a client secret" | 2026-12-27 | 2027-06-27 |
| `m3a-retry` | Wait what the header says | [Learn](https://learn.microsoft.com/en-us/graph/throttling) | "is the fastest way to recover from throttling" | 2026-12-27 | 2027-09-27 |
| `m3a-price` | US list prices | [Microsoft](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing) | "$15.00" and "$150.00" | 2026-12-27 | 2027-03-27 |
| `m3a-dlp` | Policy changes act at once | [Learn](https://learn.microsoft.com/en-us/power-automate/fix-connection-failures) | "can block flows without warning" | 2026-12-27 | 2027-06-27 |
| `m3a-ews` | The last day | [Exchange Team](https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-your-time-is-almost-up/4492361) | Checked by hand, 2026-12-27: “Starting with April 1, 2027, EWS will be fully and permanently disabled” | 2026-12-27 | 2027-03-27 |
| `m3a-ews-list` | How the allow list is filled | [Exchange Team](https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-application-stopped-working-do-this-/4566215) | Checked by hand, 2026-12-27: “in use within last 60 days in your tenant” | 2026-12-27 | 2027-03-27 |
| `m3a-aap` | Replaced, no end date | [Learn](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-access-policies) | "will have deprecation announced in the future" | 2026-12-27 | 2027-03-27 |
| `m3a-acs` | Add-ins and ACS ended | [Learn](https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-azure-acs) | "was retired on April 2, 2026" | 2026-12-27 | 2027-12-27 |
| `m3a-dev` | Developer environments | [Learn](https://learn.microsoft.com/en-us/power-platform/important-changes-coming) | "The environments are deleted starting January 15, 2027" | 2026-12-27 | 2027-03-27 |
| `m3a-limits` | Per flow now, per user later | [Learn](https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations) | "10k per cloud flow" and "in a phased rollout starting April 2027" | 2026-12-27 | 2027-04-27 |
| `m3a-union` | Entra ID and Exchange grants add up | [Learn](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac) | "the assigned permissions are a union operation" | 2026-12-27 | 2027-06-27 |
| `m3a-selected` | No access until granted | [Learn](https://learn.microsoft.com/en-us/graph/permissions-selected-overview) | "would initially have no access" | 2026-12-27 | 2027-06-27 |
| `m3a-202` | 202 isn't delivery | [Learn](https://learn.microsoft.com/en-us/graph/api/user-sendmail) | "it doesn't indicate that the request processing has completed" | 2026-12-27 | 2027-12-27 |
| `m3a-send` | Sending limits | [Learn](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits) | "30 messages per minute" and "10,000 recipients per day" | 2026-12-27 | 2027-06-27 |
| `m3a-delta` | Replays and resets | [Learn](https://learn.microsoft.com/en-us/graph/delta-query-overview) | "Your application must be prepared for replays" | 2026-12-27 | 2027-12-27 |
| `m3a-sub` | Mail subscriptions | [Learn](https://learn.microsoft.com/en-us/graph/api/resources/subscription) | "10,080 minutes (under seven days)" | 2026-12-27 | 2027-06-27 |
| `m3a-owner` | Owner fixed outside a solution | [Learn](https://learn.microsoft.com/en-us/power-automate/change-cloud-flow-owner) | "You can't change the owner of a non-solution cloud flow in place" | 2026-12-27 | 2027-06-27 |
| `m3a-owner-14` | 14 days | [Learn](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/faqs) | "the flow is turned off in 14 days if no action is taken" | 2026-12-27 | 2027-03-27 |
| `m3a-sp-license` | A co-owner's license counts | [Learn](https://learn.microsoft.com/en-us/power-automate/service-principal-support) | "whose license covers every premium feature the flow uses" | 2026-12-27 | 2027-03-27 |
| `m3a-alerts` | Alerts and their gaps | [Learn](https://learn.microsoft.com/en-us/power-automate/understand-flow-failure-notifications) | "aren't enabled for all flows by default" and "never sent to environment admins" | 2026-12-27 | 2027-06-27 |
| `m3a-off` | When flows turn off | [Learn](https://learn.microsoft.com/en-us/power-automate/limits-and-config) | "isn't triggered within a 90 day period might be turned off" | 2026-12-27 | 2027-06-27 |
| `m3a-home` | Windows Home | [Learn](https://learn.microsoft.com/en-us/power-automate/desktop-flows/requirements) | "you can't trigger desktop flows from the cloud" | 2026-12-27 | 2027-06-27 |
| `m3a-msa` | Personal accounts | [Learn](https://learn.microsoft.com/en-us/power-platform/important-changes-coming) | "Power Automate for desktop won't be affected" | 2026-12-27 | 2027-06-27 |
| `m3a-list` | List view limit | [Learn](https://learn.microsoft.com/en-us/troubleshoot/sharepoint/lists-and-libraries/fails-filtering-sharepoint-column) | "list view threshold limit of 5,000 items" | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/) | Nearly all | All rights reserved, or CC BY 4.0 where a page says so: short quotes |
| [Exchange Team](https://techcommunity.microsoft.com/), [Microsoft](https://www.microsoft.com/) | EWS, prices | All rights reserved: short quotes |
