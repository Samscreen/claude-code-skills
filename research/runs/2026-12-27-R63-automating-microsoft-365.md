# Verification: R63 automating Microsoft 365 (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `microsoft-365-automation`. Of 31 claims, 21 were
verified, 8 were contradicted in whole or part, and 2 couldn't be verified and aren't used. 6 more
rows are gaps in the report that a source filled. Exchange Team posts were read by hand, since their site
can't be checked by a program. "Our run" is the module's Python example against a local stub on Linux,
never a real tenant.

| Claim | Result | Source opened |
|---|---|---|
| C1, F1 to F3: SMTP passwords go off by default from late January 2027, and 50 mailboxes may keep them until 2027-03-31 | verified | Exchange Team, post of 2026-12-16 |
| F4: the final removal date will be announced in the second half of 2027 | verified | Exchange Team, timeline post, version 5.0 |
| Contested: whether administrators can turn SMTP passwords back on after the default changes | verified as a conflict: the timeline post says they can, the later reminder says no setting grants it. The module plans on the stricter | both posts |
| F5: EWS starts being turned off in October 2026 and ends in April 2027 | verified | Microsoft Learn, EWS deprecation |
| Section 6: 2027-04-01 as the last day, from a secondary source | verified at the primary source | Exchange Team, "Your Time is Almost Up" |
| Mistake 9: EWS is "being disabled now" | contradicted in part: an administrator can turn it back on until 2027-04-01, with an allow list built from the last 60 days of use | Exchange Team, "application stopped working?" |
| C4, F6 to F8: RBAC for Applications, grants that add up, and the delay | verified | Microsoft Learn, RBAC for Applications |
| Section 6: Application Access Policies' end date, "not found" | verified: Microsoft says a date will come, and to create no new ones | Microsoft Learn, Application Access Policies |
| C2, F19, F20: personal accounts can't use Power Automate's website, and the desktop app still works | verified | Microsoft Learn, important changes |
| F21: developer environments suspended since 2026-12-15 and deleted from 2027-01-15 | contradicted in part: "suspended" is a warning, and everything keeps running until deletion; only unmanaged ones go, and an administrator has 28 days to recover them. The same page still recommends the Developer Plan to people leaving personal accounts | Microsoft Learn, important changes |
| C5, F36: a premium flow owned by a service principal needs a Process license | contradicted: a flow group with one, or a named co-owner whose license covers the flow, also works | Microsoft Learn, service principal support, and assigning a user license |
| C5: a service principal's flow can't have co-owners | contradicted: it can. A service principal can't itself be a co-owner | Microsoft Learn, service principal support |
| Missing: whether its connections must be shared | found while checking, and Microsoft conflicts: one page says not in a solution, another says yes. Not used | Microsoft Learn, service principal support, and changing an owner |
| F26: the transition on request limits ends from April 2027 | verified | Microsoft Learn, request limits |
| F27: 6,000 actions a day on Microsoft 365 plans | contradicted in part: that's the figure after the transition. Until then it's 10,000 for each flow | Microsoft Learn, request limits |
| F23, F24: flows turned off after 90 days without a trigger, and 14 days of errors | verified; owners get 30 days' notice of the first | Microsoft Learn, limits |
| Q5: no built-in alert that a flow was turned off, "not found" | contradicted in part: there's that notice, a weekly digest, failure emails with gaps, and a `Suspended` state in the administrators' list | Microsoft Learn, failure notifications, and limits |
| F35: a flow outside a solution can't change owner | verified | Microsoft Learn, changing an owner |
| Missing: how long a premium flow runs after its owner leaves | found while checking: 14 days in the licensing questions, and 30 days when a new owner lacks a license. The module names the 14 | Microsoft Learn, licensing FAQ, and changing an owner |
| C6, F28, F30: standard connectors on Microsoft 365 plans, and one license shared by many | verified | Microsoft Learn, licensing FAQ |
| F33, F34: $15 and $150 a month (search excerpt) | verified; US list, paid yearly | Microsoft's pricing page |
| C3, F10, F11: how long subscriptions last | verified | Microsoft Learn, subscription |
| The delta query's `410 Gone` (secondary in the report) | verified at the primary source | Microsoft Learn, delta query |
| C9, F14, F15: `Retry-After`, and refused calls that count | verified; our run waited 2.01 seconds when told 2 | Microsoft Learn, throttling |
| C8, F40, F41: the order of credentials | contradicted in part: the page quoted puts federated first, but it and the registration page also call a certificate "the recommended credential type". Both rank above a secret | Microsoft Learn, MSAL configuration, and app registration |
| C7, F42: selected SharePoint permissions give nothing until granted | verified | Microsoft Learn, selected permissions |
| C10, F16, F17: add-ins and ACS ended in SharePoint Online on 2026-04-02 | verified | Microsoft Learn, ACS retirement |
| C10: SharePoint 2013 workflows ended the same day (secondary) | unverifiable: no Microsoft page opened; not used | none |
| F37: 30 messages a minute and 10,000 recipients a day | verified | Microsoft Learn, Exchange Online limits |
| F43: 5,000 items in a view, and no new index past 20,000 | verified | Microsoft Learn, SharePoint troubleshooting |
| "Not found": unique permissions in SharePoint Online | found while checking: 50,000 in a list, 5,000 advised; not used | Microsoft Learn, SharePoint limits |
| "Not found": sending large attachments through Graph | found while checking: one request under 3 MB, an upload session up to 150 MB; not used | Microsoft Learn, large attachments |
| Windows Home and desktop flows (search excerpt) | verified | Microsoft Learn, desktop flow requirements |
| "Not verified": Exchange Online PowerShell on Linux | found while checking: supported in PowerShell 7 | Microsoft Learn, Exchange Online PowerShell |
| Q5: what blocks a flow without warning | found while checking: a changed data policy, at once | Microsoft Learn, fixing connection failures |
| F45 and section 5: versions of the Graph PowerShell SDK and PnP PowerShell | unverifiable: not opened; not used | none |
| C11: "about 20 steps" as the point to move to code | contradicted: the report found no source, so the module gives no number | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R63 · FORM: research-result v1
Save as: R63-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R63: Automating Microsoft 365 (Power Automate, Graph, SharePoint, Outlook): research result for `microsoft-365-automation`

The most urgent finding is that three things a small-company automation estate relies on are being switched off now: Basic sign-in over SMTP AUTH begins to be disabled from the end of January 2027 (Microsoft moved it from December 2026 on 16 December 2026), Exchange Web Services has been switched off by default since October 2026 and goes for good on 1 April 2027,\[1\]\[2\] and Power Automate cloud flows stopped accepting personal Microsoft accounts in July 2025. Of the eleven "What we believe" items, five are wrong or out of date.

**TL;DR**
- Move every scanner, script and ERP mail job off SMTP AUTH with a password and off EWS before February 2027. Use Graph `sendMail`, or OAuth SMTP. For anything that can't move in time, use Microsoft's 50-mailbox exemption, which only runs to 31 March 2027.
- Run app-only Graph code under its own Entra app. Give it federated credentials or a certificate, scope it with Exchange RBAC for Applications (mail) or `Sites.Selected` (SharePoint), and remove the tenant-wide Entra grant, because the two grants add together.
- Choose Power Automate when someone who isn't a developer will look after the flow and its connectors are standard. Choose a small Graph service or PowerShell 7 job when you need loops, tests, version control or premium-connector volume. Business-critical flows need a service-principal or licensed owner, and premium flows with many users need a Process license ($150 per flow per month, vendor list price).

## 1. Summary

1. Basic sign-in for SMTP AUTH: Microsoft's timeline was revised on 22–24 December 2026. Disable-by-default for existing tenants now begins at the **end of January 2027**, as a gradual rollout, not December 2026.\[1\]\[3\]
2. Self-service exemption: up to 50 mailboxes, requested 10 at a time, valid until **31 March 2027**. `SmtpClientAuthenticationDisabled = $false` does **not** exempt a mailbox. Microsoft says blocked mail "will be by design" and won't get urgent escalation.\[1\]
3. EWS in Exchange Online started being disabled in October 2026 and is fully disabled in April 2027.\[4\] Anything still on EWS (old CRM plug-ins, archivers, ERP mail add-ons) must move to Graph.
4. Power Automate cloud flows dropped personal Microsoft accounts between 27 May and 26 July 2025.\[5\] Only Power Automate for desktop still works with a personal account, and it has no cloud-flow connectivity.\[6\]
5. The free Power Apps Developer Plan environments that Microsoft offered as the escape route are being suspended from 15 December 2026 and deleted from **15 January 2027**.\[6\]
6. Application permissions such as `Mail.Read` or `Mail.Send` reach every mailbox. The current way to restrict them is **RBAC for Applications**, which "replaces Application Access Policies". Entra grants and RBAC grants are a union, so you must remove the Entra grant.\[6\]\[7\]
7. `Sites.Selected` works at the site-collection level and gives no access until someone grants a role. Finer scopes now exist: `Lists.SelectedOperations.Selected`, `ListItems.SelectedOperations.Selected` and `Files.SelectedOperations.Selected`.\[8\]\[9\]
8. Credentials: Microsoft lists federated credentials as "recommended", certificates next, and secrets last. Secrets are capped at 24 months, and Microsoft recommends less than 12.\[6\]
9. Graph throttling: 429 with `Retry-After`. Graph "continues to log resource usage while a client is being throttled", and SDKs do **not** auto-retry 429s inside a JSON batch.\[6\]
10. Change-notification lifetimes vary a lot: Outlook mail/event/contact under 7 days (1 day with resource data), OneDrive/SharePoint list under 30 days, Teams 3 days, presence 1 hour. driveItem notifications can lag up to 6 hours.\[6\]
11. Power Automate: Microsoft 365 licenses give standard connectors and 6,000 actions per 24 h. Premium is $15/user/month and Process $150/bot/month (vendor list prices).\[10\]\[11\]\[12\] Approvers don't need Premium. A shared service account with one Premium license is "multiplexing" and isn't compliant.\[6\]\[13\]
12. Flows with no trigger activity for 90 days might be turned off (owners get 30 days' notice) unless the owner has Premium or the flow has Process. Failing or consistently throttled flows are turned off after 14 days. Runs and their history last 30 days.\[6\]
13. The Power Platform request-limit "transition period" ends for flows under user licenses in a phased rollout starting April 2027. After that, the published 6,000/40,000 daily action limits will actually bite.\[6\]
14. SharePoint Add-ins and Azure ACS were retired in SharePoint Online on 2 April 2026. So were SharePoint 2013 workflows (that one rests on secondary sources). REST, CSOM, JSOM and SPFx were not retired.\[6\]\[14\]
15. Audit: Purview Audit (Standard) keeps records for 180 days. Longer retention needs E5-level licensing.\[15\] Business Premium and E3 tenants should export logs if they need more than 180 days.\[16\]\[17\]\[18\]

## 2. Corrections

| # | What we believed | Verdict | Correct fact and source |
|---|---|---|---|
| C1 | "Basic sign-in for SMTP is ending" (implied: end of December 2026) | **Out of date** | Rollout "will begin rolling out toward the end of January 2027". There is a 50-mailbox exemption to 31 March 2027, and the final removal date will be announced in H2 2027.\[19\] Sources: Exchange Team, "Reminder: SMTP AUTH Basic Authentication Will Be Disabled by Default Soon", 16 Dec 2026; timeline post v5.0, 24 Dec 2026.\[1\]\[3\] |
| C2 | "Power Automate for a home account has fewer connectors" | **Wrong** | Cloud flows no longer support personal accounts at all: "Users can't log into the Power Automate portal or mobile app with personal email accounts, such as gmail.com or outlook.com." Only Power Automate for desktop is left.\[6\]\[20\] Source: Learn, Important changes (deprecations) coming in Power Platform, 14 Dec 2026. |
| C3 | "Change notifications expire within days" | **Partly wrong** | It depends on the resource: Outlook message/event/contact up to 10,080 min (under 7 days), 1,440 min with resource data; driveItem and SharePoint list 42,300 min (under 30 days); Teams chat/channel 4,320 min; presence 60 min. Source: Learn, subscription resource type.\[6\] The delta backstop is still correct. |
| C4 | "An app with application permissions can read every mailbox, unless it's held to some of them" | **Right, but the mechanism changed** | Restrict with RBAC for Applications, which "replaces Application Access Policies". Grants are a union with Entra, so a leftover Entra `Mail.Read` cancels the scoping. Changes take 30 minutes to 2 hours to apply.\[7\]\[21\] Source: Learn, Role Based Access Control for Applications in Exchange Online.\[6\] |
| C5 | "A flow belongs to the person who made it… unless a service principal or a shared owner holds it" | **Incomplete** | A co-owner restores editing, but automated and scheduled flows still run on the owner's licence context and connections. A non-solution flow's owner "can't" be changed in place. A service-principal owner can't have co-owners, and premium SP-owned flows need a Process license.\[6\]\[22\]\[23\]\[24\] Sources: Learn, Change the owner of a cloud flow; Power Automate licensing FAQ. |
| C6 | "Premium connectors… need a paid license for each user or each flow" | **Right, with additions** | Per-flow is now the **Process** license. One Process license can cover a flow group of up to 25 solution-aware flows. Pay-as-you-go also exists. Approvers don't need Premium, and premium flows owned by a service principal need Process. Source: Learn, Power Automate licensing FAQ. The generic HTTP connector is Premium: Learn's classic-workflow migration guidance says "Flow also has a generic HTTP connector (as an action), but it is a Premium connector." |
| C7 | "`Sites.Selected` limits an app to named SharePoint sites" | **Right, with refinements** | It works at site-collection scope. Subsites inherit the grant. Granting needs `Sites.FullControl.All`. List, item and file-level scopes now exist.\[8\]\[25\] Source: Learn, Overview of Selected Permissions in OneDrive and SharePoint (search excerpt; reopen). |
| C8 | "Certificates or managed identities are better than client secrets" | **Right; add federated credentials** | Microsoft's order is "federated credentials (recommended), a certificate, or a client secret". Secrets are "limited to two years (24 months)", and Microsoft recommends "less than 12 months". Sources: Learn, MSAL application configuration options; Register an application (Graph).\[6\] |
| C9 | "Graph… 429 and `Retry-After`, and a client that ignores it is slowed for longer" | **Confirmed** | "Microsoft Graph continues to log resource usage while a client is being throttled." Also: throttled requests inside a batch aren't auto-retried by the SDKs. Source: Learn, Microsoft Graph throttling guidance.\[6\] |
| C10 | "SharePoint 2013 workflows, add-ins and Azure ACS have been retired" | **Confirmed for SharePoint Online only** | ACS and Add-ins were retired 2 April 2026, but "SharePoint Server Add-ins deployed through an on-premises app catalog are not retired".\[6\] The 2013 workflows retirement date (2 April 2026) comes from secondary sources; we didn't open a Microsoft page for it.\[14\]\[26\] |
| C11 | "Power Automate suits short flows… Code on Graph suits anything with loops, tests or more than about 20 steps" | **Not found as a sourced rule** | No Microsoft source sets a step threshold. Treat it as our heuristic, not a fact. The sourced hard limits that drive the choice are in §4 Q1. |
| C12 | "Graph covers personal Microsoft accounts only in part" | **Confirmed** | Delegated only. Mail and OneDrive are supported. SharePoint site APIs, Teams and Planner are "Not supported". App-only permissions can't be used by an app registered only for personal accounts (signInAudience table).\[6\] Source: Learn, Graph permissions overview and reference (read via Learn search by the subagent). |

## 3. Facts table

"Search excerpt" means the quote was copied from a search engine's extract of the named page, not from the page itself. The receiving session must reopen those pages before relying on them (rule 10). Every other quote was copied from the page, or from the Microsoft Learn docs tool's extract of the page, on 27 Dec 2026.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | SMTP AUTH Basic: start of default-off | End of January 2027, gradual | https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078 | "The change will begin rolling out toward the end of January 2027. This will be a slow, gradual rollout rather than a change applied to all tenants and traffic at once."\[1\] | 16 Dec 2026 |
| F2 | SMTP AUTH exemption | ≤50 mailboxes until 31 Mar 2027 | same as F1 | "we've added a self-service option for any remaining customers to exempt up to 50 mailboxes to continue using basic authentication until **March 31, 2027**."\[1\] | 16 Dec 2026 |
| F3 | Tenant setting doesn't exempt | — | same as F1 | "Settings such as *SmtpClientAuthenticationDisabled = $false* do not apply to this change and exempt your mailboxes."\[1\] | 16 Dec 2026 |
| F4 | Final removal date | To be announced H2 2027 | https://techcommunity.microsoft.com/blog/exchange/exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835 | "Second half of 2027: Microsoft will announce the final removal date for SMTP AUTH Basic Authentication."\[3\]\[19\] | v5.0, 24 Dec 2026 |
| F5 | EWS disablement | Starts Oct 2026, full Apr 2027 | https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-ews-exchange-online | "October 2026: EWS starts to be disabled globally for all organizations." / "April 2027: EWS is fully disabled." (search excerpt)\[4\] | read 27 Dec 2026 |
| F6 | RBAC for Applications replaces AAP | — | https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac | "This feature extends the current RBAC model in Exchange Online and it replaces Application Access Policies."\[6\]\[7\] | read 27 Dec 2026 |
| F7 | Entra + RBAC grants add | Union | same as F6 | "the assigned permissions are a union operation on the permissions from Microsoft Entra ID and the permissions assigned in Exchange Online RBAC."\[6\]\[7\] | read 27 Dec 2026 |
| F8 | RBAC change latency | 30 min–2 h | same as F6 | "Changes to app permissions are subject to cache maintenance that varies between 30 minutes and 2 hours depending on the app's recent usage."\[6\] | read 27 Dec 2026 |
| F9 | RBAC app limit | 10,000 apps/org | same as F6 | "You can have up to 10,000 applications per organization using RBAC for Applications."\[6\]\[27\] | read 27 Dec 2026 |
| F10 | Subscription lifetime, Outlook | <7 days; <1 day with data | https://learn.microsoft.com/en-us/graph/api/resources/subscription | "10,080 minutes (under seven days) For subscriptions with resource data (rich notification subscriptions), subscription lifetime is 1440 minutes (under one day)."\[6\] | read 27 Dec 2026 |
| F11 | Subscription lifetime, driveItem/list | 42,300 min | same as F10 | "OneDrive driveItem | 42,300 minutes (under 30 days)" / "SharePoint list | 42,300 minutes (under 30 days)"\[6\] | read 27 Dec 2026 |
| F12 | Notification delivery | At least once | same as F10 | "Microsoft Graph sends the app at least one changeNotificationCollection object every time there's a change in the subscribed resource."\[6\] | read 27 Dec 2026 |
| F13 | driveItem/list latency | Max 6 hours | same as F10 | "driveItem | Less than 1 minute | 6 hours"\[6\] | read 27 Dec 2026 |
| F14 | Throttling keeps counting | — | https://learn.microsoft.com/en-us/graph/throttling | "Backing off requests using the `Retry-After` delay is the fastest way to recover from throttling because Microsoft Graph continues to log resource usage while a client is being throttled."\[6\] | read 27 Dec 2026 |
| F15 | Batch 429s not auto-retried | — | same as F14 | "If SDKs retry throttled requests automatically when they aren't batched, throttled requests that were part of a batch aren't retried automatically."\[6\] | read 27 Dec 2026 |
| F16 | ACS retired | 2 Apr 2026 | https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-azure-acs | "Azure ACS (Access Control Services) authentication for SharePoint Online was retired on April 2, 2026."\[28\] | read 27 Dec 2026 |
| F17 | Add-ins retired (Online only) | 2 Apr 2026 | same as F16 | "SharePoint Server Add-ins deployed through an on-premises app catalog are not retired by this change."\[28\] | read 27 Dec 2026 |
| F18 | APIs not retired | REST/CSOM/JSOM/SPFx | same as F16 | "This retirement does not retire SharePoint REST APIs, CSOM, JSOM, or SharePoint Framework (SPFx)."\[6\] | read 27 Dec 2026 |
| F19 | Personal accounts out of PA cloud | 27 May–26 Jul 2025 | https://learn.microsoft.com/en-us/power-platform/important-changes-coming | "Starting May 27, 2025, support for personal Microsoft service accounts will be deprecated in Power Automate. This deprecation will end July 26, 2025."\[6\] | 14 Dec 2026 |
| F20 | PA desktop still works with MSA | — | same as F19 | "Power Automate for desktop won't be affected and will continue to work with personal email accounts."\[6\] | 14 Dec 2026 |
| F21 | Developer environments deleted | From 15 Jan 2027 | same as F19 | "Existing unmanaged developer environments are marked as suspended starting December 15, 2026… The environments are deleted starting January 15, 2027."\[6\] | 14 Dec 2026 |
| F22 | PA desktop with MSA cost | No extra cost | https://learn.microsoft.com/en-us/power-automate/desktop-flows/getting-started-msa | "Using Power Automate with a Microsoft account is available at no extra cost."\[29\] | 17 Feb 2023 (updated 8 May 2025) |
| F23 | Inactive flow suspension | 90 days | https://learn.microsoft.com/power-automate/limits-and-config | "A cloud flow that isn't triggered within a 90 day period might be turned off. Flows owned by users with premium licenses or assigned capacity licenses (Power Automate Process, per flow) aren't subject to this suspension."\[6\] | read 27 Dec 2026 |
| F24 | Failing flows turned off | 14 days | same as F23 | "Flows with errors | 14 days | A cloud flow that has a trigger or actions that fail continuously is turned off."\[6\] | read 27 Dec 2026 |
| F25 | Run duration/retention | 30 days each | same as F23 | "Run duration is calculated using a run's start time and includes flows with pending steps like approvals. After 30 days, any pending steps time out."\[6\] | read 27 Dec 2026 |
| F26 | Request-limit transition ends | Phased from Apr 2027 | same as F23 | "the licensing transition period… ends for cloud flows that run under user licenses in a phased rollout starting April 2027."\[6\] | read 27 Dec 2026 |
| F27 | M365 base action limit | 6,000 / 24 h | https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs | "Every user has a base limit of 6,000 actions in a rolling 24-hour period, which comes with Power Automate Free and seeded licenses such as Microsoft 365."\[6\] | read 27 Dec 2026\[11\] |
| F28 | M365 = standard connectors only | — | same as F27 | "Users with the free plan or one of the Microsoft 365 license plans can only access standard connectors"\[6\] | read 27 Dec 2026\[11\] |
| F29 | Approvers need no Premium | — | same as F27 | "Users who respond to approval requests don't need a Premium license."\[6\] | read 27 Dec 2026 |
| F30 | Multiplexing | Non-compliant | same as F27 | "Assigning a single Power Automate Premium license to a service account that many users share is multiplexing, and the flow isn't compliant."\[6\] | read 27 Dec 2026 |
| F31 | SP owner recommended | — | same as F27 | "Microsoft recommends using a Microsoft Entra service principal as the flow owner rather than a shared service account."\[6\] | read 27 Dec 2026 |
| F32 | Process license capacity | 250,000 actions/day; 25-flow group | same as F27 | "A flow group lets up to 25 solution-aware cloud flows share one Process license."\[6\] | read 27 Dec 2026 |
| F33 | Premium price (vendor) | $15/user/month | https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/bizapps/PowerPlatformLicensingGuide.pdf | "Power Automate Premium $15 per user/month*1" (search excerpt)\[13\] | read 27 Dec 2026\[10\]\[12\] |
| F34 | Process price (vendor) | $150/bot/month | same as F33 | "Power Automate Process $150 per bot/month*2" (search excerpt)\[13\] | read 27 Dec 2026\[10\] |
| F35 | Non-solution owner fixed | — | https://learn.microsoft.com/power-automate/change-cloud-flow-owner | "You can't change the owner of a non-solution cloud flow in place because the owner is part of the flow identity."\[6\] | read 27 Dec 2026 |
| F36 | SP-owned premium flows | Need Process | https://learn.microsoft.com/en-us/power-automate/service-principal-support | "Premium service principal application user-owned flows need a Power Automate Process/Power Automate per-flow license." (search excerpt)\[24\] | read 27 Dec 2026 |
| F37 | Mail sending limits | 10,000 recipients/day; 30 msgs/min | https://learn.microsoft.com/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits | "Recipient rate limit^1^ | 10,000 recipients per day" … "Message rate limit^4^ | 30 messages per minute" | read 27 Dec 2026\[6\] |
| F38 | Send-as counted against delegate | — | same as F37 | "Sending from another mailbox via permissions is counted for the delegate with rights and not the mailbox that is being sent from." | read 27 Dec 2026\[6\] |
| F39 | SMTP AUTH concurrency | 3 connections | https://learn.microsoft.com/troubleshoot/exchange/send-emails/smtp-submission-improvements | "Up to three concurrent connections are allowed to send email messages at the same time." | read 27 Dec 2026\[6\] |
| F40 | Secret lifetime | ≤24 months; <12 recommended | https://learn.microsoft.com/graph/auth-register-app-v2 | "Client secret lifetime is limited to two years (24 months) or less." / "Microsoft recommends that you set an expiration value of less than 12 months." | read 27 Dec 2026\[6\] |
| F41 | Credential order | Federated > cert > secret | https://learn.microsoft.com/entra/identity-platform/msal-client-application-configuration | "The credentials can be federated credentials (recommended), a certificate, or a client secret." | read 27 Dec 2026\[6\] |
| F42 | Sites.Selected needs a grant | — | https://learn.microsoft.com/en-us/graph/permissions-selected-overview | "Selected scopes require an explicit assignment action; an application consented for Lists.SelectedOperations.Selected would initially have no access." (search excerpt)\[8\] | read 27 Dec 2026 |
| F43 | List view threshold | 5,000; index change ≤20,000 | https://learn.microsoft.com/troubleshoot/sharepoint/lists-and-libraries/fails-filtering-sharepoint-column | "The list limit to add or remove an indexed column is 20,000 items." | read 27 Dec 2026\[6\] |
| F44 | Audit Standard retention | 180 days | https://learn.microsoft.com/en-us/purview/audit-log-retention-policies | "The default retention period for Audit (Standard) changed from 90 days to 180 days." (search excerpt)\[15\] | read 27 Dec 2026\[17\]\[30\] |
| F45 | Graph PowerShell SDK current | 2.42.0, 2 Dec 2026 | https://www.powershellgallery.com/packages/Microsoft.Graph/2.31.0 | "2.42.0 | 319,864 | 12/2/2026" (search excerpt; version-history table)\[31\] | read 27 Dec 2026 |
| F46 | DLP endpoint filtering gap | Not runtime-dynamic | https://learn.microsoft.com/power-platform/admin/connector-endpoint-filtering/ | "Endpoint filtering rules are not enforced on environment variables, custom inputs, or any endpoint that is dynamically created at run-time." (search excerpt) | read 27 Dec 2026\[32\] |
| F47 | Graph personal accounts: SharePoint | Not supported | https://learn.microsoft.com/graph/api/site-list-permissions?view=graph-rest-1.0 | "Delegated (personal Microsoft account) | Not supported. | Not supported." (via subagent)\[6\] | read 27 Dec 2026 |

## 4. Findings

### Q1. Choosing a tool

**Bottom line:** For a 20–100-user company on Business or E3, a cloud flow with standard connectors is the right default for simple notifications and approvals that someone else will look after. Anything that touches SQL Server or the ERP, runs at volume, or needs tests and Git belongs in a small service or PowerShell 7 job on Graph, with its own app registration. Premium flows owned by a service principal cost a Process license each (F36).\[24\] A flow run is capped at 30 days, and pending approvals time out at that point (F25).\[6\]

| Option | Who looks after it | Cost today | Hard limits (sourced) | Testing and version control |
|---|---|---|---|---|
| Power Automate cloud flow, standard connectors | Non-developer | Included in M365 (F28) | 6,000 actions/24 h per user (F27); 30-day run; 90-day inactivity suspension (F23); 600 flows per owner ("Use flows under solutions if you need more than 600", Learn limits page) | Solutions + pipelines for ALM (Learn FAQ mentions "DevOps pipelines to export and deploy flows"); no unit-test framework found |
| Cloud flow with premium (SQL Server, custom, gateway) | Non-developer + admin | Premium $15/user/mo or Process $150/flow/mo (vendor, F33–F34) | 40,000 actions/day across a user's flows with Premium (Learn, "Troubleshoot slow running flows"); 250,000 per Process license (F32) | As above |
| Desktop flow (Power Automate for desktop) | Power user | Attended RPA in Premium; unattended needs Process | Windows only; with a personal account: no cloud connectivity, no premium connectors (subagent, Learn requirements page)\[6\] | Not found |
| Logic Apps | Developer/admin | Not found (not researched this run) | Not found | Not found |
| Azure Functions | Developer | Not found | Not found | Ordinary code: Git, unit tests |
| Office Scripts | Excel power user | Not found | Not found | Not found |
| PowerShell 7 + Graph SDK / PnP | Admin-developer | Free modules; run host costs extra | Graph throttling (F14) | Git, Pester (Pester not sourced) |
| Small service on Graph (.NET/Python/JS SDK) | Developer | Hosting only | Graph throttling; mail limits (F37) | Git, CI, unit tests |

Recommendation: write a one-page owner sheet for each automation (owner, identity, licence, secrets expiry). Don't let anything with ERP or SQL Server writes live in a personally owned flow.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Cloud flows (browser) | Yes | Yes (browser) | Personal accounts no longer supported (F19); a work account is needed\[6\] | Yes, subject to the tenant's data policies |
| Power Automate for desktop | Yes; "Windows 11 allows you to create automations through the preinstalled Power Automate for desktop app" (Learn, Get started with Power Automate in Windows 11) | No Microsoft equivalent found (not found) | Works with a personal account at no extra cost (F22) | IT may block install or registration (not verified) |
| PowerShell 7 + Graph/PnP | Yes | Yes; PnP says "Windows, Linux and Mac" (PnP blog, search excerpt)\[33\] | Admin not needed for `-Scope CurrentUser` (not sourced this run) | Execution policy may be AllSigned; PnP releases are signed (PnP install page, search excerpt)\[34\] |
| Logic Apps/Functions authoring | Browser/VS Code | Browser/VS Code | Needs an Azure subscription | Needs an Azure subscription and IT approval |

### Q2. Graph done safely

**Bottom line:** Delegated permissions act as the signed-in user and are limited by what that user can do. Application permissions act tenant-wide. For a job that sends as one mailbox, the least privilege is an app with **no** Entra `Mail.Send`, plus an Exchange RBAC for Applications assignment of `Application Mail.Send` scoped to that mailbox, checked with `Test-ServicePrincipalAuthorization` (F6–F8). The same pattern covers reading one mailbox (`Application Mail.Read` or `Mail.ReadBasic`).\[6\] For one site, use `Sites.Selected` with a `read` or `write` grant (F42). For one list, use `Lists.SelectedOperations.Selected`.\[8\]\[35\] For one team, no single-team app scope was confirmed this run (not found).

- **RBAC for Applications steps** (Learn, F6): `New-ServicePrincipal -AppId … -ObjectId …` (use the **Enterprise applications** IDs, not App registrations), `New-ManagementScope` or an admin unit, then `New-ManagementRoleAssignment -App … -Role "Application Mail.Send" -CustomResourceScope …`, then test. It covers Graph and EWS.\[27\] It also has `Application SMTP.SendAsApp` for OAuth SMTP. Limits: "Exclusive management scopes don't restrict app access", and nested group members are out of scope.\[6\]
- **Consent:** secondary sources (AppGov Score, topedia.com) report that Microsoft moved tenants on default settings to a Microsoft-managed user-consent policy from July 2025, and added eight more delegated Graph permissions in June 2026.\[36\]\[37\]\[38\] We didn't open the Microsoft message center posts (MC1097272 and others), so treat this as secondary. Recommendation: set user consent to "Do not allow" or "verified publishers, low-impact", and turn on the admin consent workflow.\[39\]
- **Credentials:** federated (workload identity federation) for GitHub Actions, Kubernetes or another cloud. Managed identity inside Azure.\[6\] Certificate for an on-premises server next to the ERP. A secret only for development (F40–F41). The WIF page warns that secrets bring a risk of "service downtime if the credentials expire".\[6\]
- **Checking existing apps:** `Test-ServicePrincipalAuthorization` covers only the Exchange side. It "excludes permissions that might be granted separately in Microsoft Entra ID".\[6\] Also list Entra app-role assignments with the Graph PowerShell SDK (exact cmdlets not verified this run).

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Exchange Online PowerShell for RBAC | Yes (module version not found) | PowerShell 7 module; Linux support not verified this run | N/A: needs a tenant admin | Needs Organization Management + Exchange Administrator (F6 page)\[6\] |
| Certificate storage | CurrentUser\My store | PEM/PFX file with tight permissions (not sourced) | You control it | IT may enforce TPM or Key Vault (not verified) |
| Federated credentials | Same on both (cloud-side config) | Same on both | Same on both | Same on both |

### Q3. SharePoint and OneDrive from code

**Bottom line:** A SharePoint list is fine as a small operational table, but it is not a database. The list view threshold of 5,000 can't be raised in SharePoint Online, and you can only add an index while a list has 20,000 items or fewer (F43).\[6\] So **create indexed columns before a list grows**, and keep the ERP and SQL Server as the system of record. Sync with a "delta + webhook" pair: subscriptions on driveItem/list last under 30 days and can lag up to 6 hours (F11, F13).\[6\] Always finish with a delta query, and treat HTTP 410 as "full resync".\[40\]\[41\]\[42\] The 410 behaviour comes from Microsoft Q&A answers (secondary; the Learn delta-query page wasn't opened).\[40\]\[43\]

- Large uploads (upload sessions, chunk sizes): **not found** this run.
- Versions and retention, inherited versus broken permissions at scale in SharePoint Online: **not found** this run. The 50,000 unique scopes per list figure we saw is for SharePoint Server 2016/2019, not Online.\[6\]
- Syncing with a server's folder: no Microsoft-recommended pattern found (not found). Our recommendation: one-way, driven by delta, with a checksum or eTag ledger in SQL Server.
- SharePoint triggers in Power Automate don't fire for subfolders: "SharePoint triggers… don't fire if a file is added or updated in a subfolder" (Learn trigger troubleshooting, docs-tool extract).\[6\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| PnP PowerShell | Yes | Yes (PowerShell 7) | Personal OneDrive isn't SharePoint; Graph SharePoint APIs don't support personal accounts (F47)\[6\] | Needs your own Entra app since PnP v3 (`-ClientId`)\[33\] |
| OneDrive sync client vs Graph | Sync client available | No Microsoft sync client found (not found); use Graph/rclone (rclone not sourced) | Personal OneDrive: Graph delegated works (subagent)\[6\] | Sync may be restricted by policy (not verified) |

### Q4. Mail and calendars from code

**Bottom line:** Send with Graph `sendMail` under an app scoped by RBAC to a shared or service mailbox (F6). Every mailbox is held to 10,000 recipients a day and 30 messages a minute, and send-as counts against the **delegate** (F37–F38).\[6\] For scanners and old programs, the options before the January 2027 rollout are, in order: OAuth SMTP if the device supports it (`SMTP.SendAsApp` exists as an RBAC role, F6), SMTP relay through a connector, or the 50-mailbox exemption to 31 March 2027 (F2).\[1\]\[6\] Microsoft also documents Direct Send (internal recipients only, unauthenticated) and High Volume Email.\[6\] HVE Basic-auth support "until September 2028" appears only in a Microsoft Q&A answer (secondary; not opened).\[44\]

- **Reading a mailbox without missing or repeating mail:** use a `messages` subscription (renew before 7 days) as the trigger and a delta query on the folder as the truth. Notifications arrive "at least one" per change (F12),\[6\] so key processing on the message `id` or `internetMessageId` and keep a processed ledger. The ledger is our recommendation; no Microsoft source names a key.
- **SQL Server Database Mail** doesn't support OAuth for SMTP. Microsoft's Azure SQL blog says so for Managed Instance ("Database Mail does not support OAuth authentication for SMTP", 22 Dec 2026, search excerpt).\[45\] Expect the same problem with on-premises SQL Server Database Mail. That last part is our inference, not verified.
- **Approvals:** approvers need no Premium (F29). Pending approvals time out at 30 days (F25).\[6\] Teams approvals subscriptions last under 30 days.\[6\]
- **Personal Outlook.com:** Graph delegated mail works (subagent: `Mail.Read` "valid for both Microsoft accounts and work or school accounts"). App-only doesn't.\[6\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Graph `sendMail` from script | Same on both | Same on both | Delegated only for Outlook.com\[6\] | App-only allowed if admin scopes it |
| OAuth SMTP from a device | Device-dependent | Device-dependent | N/A | Exchange admin must enable SMTP AUTH per mailbox (not verified) |
| Exemption diagnostic | Admin center in browser; same on both | Same on both | N/A | Global or Exchange Admin only (F1 page)\[1\] |

### Q5. Keeping it running

**Bottom line:** Three Power Automate rules silently kill small-company flows. A flow with no trigger for 90 days is turned off unless Premium or Process covers it. A flow that fails or is throttled for 14 days is turned off. A premium flow whose owner loses Premium is turned off after 14 days (F23–F24; licensing FAQ).\[6\] Put every flow that matters in a **solution**, give it a service-principal owner with a Process license or a licensed human owner, and monitor it.

- **Ownership:** a non-solution flow's owner can't be changed in place (F35). Co-owners fix editing but not the licence context. If the owner changes to someone without Premium, "The flow runs for 30 days, giving the new owner time to purchase a license" (Learn, change owner).\[6\]\[23\]
- **Alerts:** no built-in alert for "flow turned off" was found on Microsoft pages (not found). Community pattern: a daily flow that queries the Dataverse `workflows` table for deactivated flows (dev.to, secondary).\[46\]
- **Secrets that expire:** prefer federated credentials or managed identity (F41). For each remaining secret or certificate, alert 30 days before expiry. That interval is our recommendation.
- **Throttling and retries:** honour `Retry-After`. Retry batched 429s yourself (F15). Power Automate actions, retries and pagination all count as requests ("Retries and requests from pagination also count as action runs", limits page).\[6\]
- **Doing each thing once:** notifications are at-least-once (F12). Make each write idempotent: upsert by business key, or check-then-act with an eTag.
- **Version control:** export solutions to Git through pipelines. The licensing FAQ notes service principals are used "to avoid giving access to users in production environments".\[6\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Admin cmdlets (`Set-AdminFlowOwnerRole`) | Windows PowerShell module (Learn troubleshooting page)\[47\] | Not verified | N/A | Needs Power Platform admin |
| Scheduling a Graph job | Task Scheduler | systemd timer/cron (not sourced) | You control it | IT may forbid scheduled tasks on laptops; use a server or Azure |
| Graph PowerShell SDK on Windows PowerShell 5.1 | Works now; 12-month retirement of 5.1 support announced 16 Sep 2026 (office365itpros, secondary)\[48\] | N/A (PowerShell 7) | — | Plan the move to PowerShell 7 |

### Q6. Safety and records

**Bottom line:** In order, switch off: (1) user consent to apps (admin consent workflow instead); (2) open connectors in the **default environment**, with a strict data (DLP) policy that blocks or isolates HTTP and consumer connectors; (3) SMTP AUTH Basic and EWS wherever the reports show no need; (4) unscoped application mail permissions, using RBAC for Applications.\[49\]\[50\]\[51\]\[52\] Then make sure the 180-day audit window is enough, or export (F44).\[18\]\[53\]

- **Data policies:** Microsoft now calls DLP policies "data policies".\[49\]\[50\] Endpoint filtering covers only some connectors and isn't enforced on runtime-dynamic endpoints (F46).\[32\]\[54\] Secondary sources say "advanced connector policies" (default-deny) reached GA in June 2026 and don't yet cover HTTP or custom connectors (learnpower.ai, secondary).\[54\]\[55\] Not confirmed on a Microsoft page.
- **Flows that send data out:** watch for flows combining a business connector with an HTTP, consumer or email-to-external connector. The tenant external recipient rate limit stops mass sends at tenant level; trial tenants get 5,000 a day (Learn).\[6\]
- **Malicious consent:** see Q2. Microsoft security blog evidence for consent phishing wasn't gathered this run (not covered).
- **Logs:** Purview Audit Standard keeps 180 days. Premium's default policy "retains all Exchange Online, SharePoint, OneDrive, and Microsoft Entra audit records for one year", while non-E5 and guest users' records stay at 180 days (Microsoft Learn, "Manage audit log retention policies"). Entra sign-in logs: 7 days on Free, 30 days on P1/P2 (Microsoft Learn, "Microsoft Entra data retention": "Sign-ins | Seven days | 30 days | 30 days"). Power Automate run history: 30 days (F25).\[6\]
- **AI agents and assistants:** what holds for every tool (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models): an agent that calls Graph or an MCP server acts with exactly the identity and token you give it. Graph has no "AI" permission tier, so the controls are the same ones above: a dedicated app, the smallest Selected scope or RBAC scope, no secrets in prompts or repos, and audit through the same logs. Vendor-specific differences (which agents support Entra sign-in, MCP connectors or tenant admin controls) were **not researched** this run. We present no vendor feature as universal.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Data policy admin | Browser; same on both | Browser | N/A | Power Platform admin role |
| Audit search | Browser/`Search-UnifiedAuditLog` | Browser; PowerShell 7 module not verified | N/A | Needs audit roles |
| Local AI agent with Graph token | Token in OS credential store (not sourced) | Keyring/secret file (not sourced) | Personal data only | Company policy may ban agent tools; check before use |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Microsoft Graph PowerShell SDK | Graph from PowerShell | 2.42.0 (V3 for PowerShell 7 announced for Q4 2026, secondary; not released as of 2 Dec 2026)\[31\]\[48\] | 2 Dec 2026 | `Install-Module Microsoft.Graph -Scope CurrentUser` | Same in `pwsh` | License not verified this run; free to use | PowerShell Gallery (search excerpt); office365itpros (secondary) |
| PnP PowerShell | SharePoint/Teams admin and automation | **Contested:** 3.4.1 (365fanatic, secondary, Sep 2026) vs 3.2.0 "Latest", 11 May 2026 (GitHub excerpt)\[56\]\[57\] | see version | `Install-Module PnP.PowerShell -Scope CurrentUser` | Same in `pwsh` | License not verified; community, free | pnp.github.io; GitHub pnp/powershell (excerpts) |
| PowerShell 7 | Runtime for both | **Not verified:** 7.7.0 (Wikipedia, secondary). 7.4 reached end of support 10 Nov 2026 per PnP docs (excerpt)\[58\]\[59\] | not verified | Not sourced this run | Not sourced this run | Not verified | PnP Azure Automation article (excerpt) |
| Exchange Online PowerShell | RBAC for Applications, SMTP settings | Not found | Not found | Not found | Not found | Not found | — |
| Power Automate for desktop | Desktop flows | Not found | — | Preinstalled on Windows 11\[6\] | Not available (not found) | Free with Microsoft account (F22); premium RPA needs licence\[6\]\[29\] | Learn |
| Graph SDKs (.NET, Python, JS) | Small services | Not found | — | — | — | Not found | — |

## 6. Changing in the next 12 months

| Date | Change | Flag |
|---|---|---|
| 15 Jan 2027 | Unmanaged developer environments (including the Developer Plan) deleted; suspended since 15 Dec 2026 (F21)\[6\] | **Within 12 months** |
| End of Jan 2027 → | SMTP AUTH Basic disabled by default, gradual (F1)\[1\] | **Within 12 months** |
| 31 Mar 2027 | SMTP AUTH exemptions end (F2)\[1\] | **Within 12 months** |
| 1 Apr 2027 | EWS fully disabled in Exchange Online (F5; date "April 1, 2027" from message center MC1227454 via mc.merill.net, secondary)\[60\] | **Within 12 months** |
| Apr 2027 → | Power Platform request-limit transition ends for user-licensed flows, phased (F26)\[6\] | **Within 12 months** |
| H2 2027 | Microsoft to announce final SMTP AUTH Basic removal date (F4)\[3\]\[19\] | Announcement only |
| ~Sep 2027 | End of the 12-month retirement of Graph PowerShell SDK support on Windows PowerShell 5.1 (announced 16 Sep 2026; secondary)\[48\] | **Within 12 months** |
| Q4 2026 (due) | Graph PowerShell SDK V3, PowerShell 7 only (secondary);\[48\] not seen on the Gallery as of 2 Dec 2026 | Release due within 6 months |
| Already passed | PowerShell 7.4 end of support, 10 Nov 2026 (PnP docs, excerpt); Azure Automation PowerShell 7.1/7.2 runtimes unsupported since 30 Sep 2026 (same source)\[58\] | Act now |
| Undated | Deprecation of Exchange Application Access Policies after RBAC for Applications GA (Exchange Team blog, preview announcement)\[61\] | Date not found |

## 7. Common mistakes (including ones AI assistants make)

1. **"Application Access Policies are how you restrict an app to some mailboxes."** They have been replaced by RBAC for Applications (F6). Adding RBAC without removing the Entra grant gives no scoping at all (F7).\[6\]\[7\]
2. **"Set `SmtpClientAuthenticationDisabled` to false and the scanner keeps working."** Microsoft says this does not exempt mailboxes; only the diagnostic does (F3).\[1\]
3. **"SMTP Basic auth ends 30 April 2026" or "ends December 2026".** Both are stale. Current: rollout from the end of January 2027 (F1).\[1\]\[62\] Note the conflict in §9 about re-enabling.
4. **"Sign in to Power Automate with your Outlook.com account."** Not possible since July 2025 (F19).\[5\]\[6\]\[63\]
5. **"Microsoft 365 includes premium connectors" / "one Premium license on a service account covers everyone."** Standard only (F28).\[11\]\[12\] A shared service account is multiplexing (F30).\[6\]
6. **"A 429 inside a batch is retried by the SDK."** It isn't (F15).\[6\]
7. **"Webhooks last 3 days" (or 30 days) for everything.** It depends on the resource (F10–F11). Outlook rich notifications last under 1 day.\[6\]
8. **"Use ACS app-only (`appregnew.aspx`) for SharePoint scripts."** Retired 2 April 2026 (F16).\[64\] Use Entra apps with `Sites.Selected`.
9. **"Use EWS to read the mailbox."** Being disabled now (F5).\[4\]
10. **"Client secrets can be set to never expire."** Capped at 24 months (F40).\[6\]
11. **"`Sites.Selected` grants access as soon as consented."** Not until a grant is made (F42).\[8\]\[65\]
12. **"Add an index later when the list is big."** Not possible on lists over 20,000 items (F43).\[6\]

## 8. Sources and licenses

No license text was opened this run for any source below. Each "License" entry is therefore "not verified", and the safe default for an Apache-2.0 repository is to **paraphrase with a link and date**, and quote only a sentence or two with attribution. The receiving session should confirm licenses (Microsoft Learn content is commonly published from MicrosoftDocs GitHub repos with separate docs and code licenses; unverified here).

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (Exchange, Graph, Power Platform, SharePoint, Entra, Purview pages) | Not verified | Short quotes, attributed | Yes | Only after confirming the code-sample license | "Microsoft Learn, <title>, <URL>, read 27 Dec 2026" |
| Exchange Team Blog (Tech Community) | Not verified (Microsoft Terms of Use likely) | Short quotes | Yes | No | Post title, date, URL |
| Power Platform Licensing Guide (PDF) | Not verified | Prices only, labelled vendor | Yes | N/A | Guide title, URL, date read |
| PnP PowerShell docs/blog (pnp.github.io) | Not verified | Short quotes | Yes | Not verified | PnP, page title, URL |
| PowerShell Gallery | Not verified | Version numbers only | Yes | N/A | Gallery URL, date |
| Microsoft security blog | Not verified | Short quotes | Yes | N/A | Post title, date |
| Secondary: office365itpros, practical365, mc.merill.net, topedia, AppGov Score, learnpower.ai, community forums | Not verified | Avoid | Paraphrase, labelled "secondary" | No | Site, title, date |

## 9. Not found, contested, not covered

**Contested**
- *Can admins re-enable SMTP AUTH Basic after the default flips?* The timeline post v5.0 says "Administrators will still be able to enable it if needed".\[66\]\[67\] The 16 Dec 2026 reminder says "No settings available in the service grant this exemption" and points only to the 50-mailbox diagnostic.\[1\]\[3\] Treat the diagnostic as the only dependable route.\[68\]
- *Personal-account cutoff date for Power Automate:* the deprecation notice gives 26 July 2025, and the Power Automate FAQ gives 27 July 2025 (subagent). An earlier Microsoft text said 30 June 2025.\[5\]\[6\]\[69\]
- *PnP PowerShell's minimum PowerShell:* the README/3.2.0 notes say 7.4.0, while the installation page says "You need PowerShell 7.6.0 or later" (both search excerpts).\[34\]\[70\] The current stable version is also contested (§5).

**Not found** (sourced searches made, nothing primary opened): Logic Apps, Azure Functions and Office Scripts prices and limits. Graph large-file upload session limits. SharePoint Online unique-permission limits. Single-team app scope for Teams. Built-in alert when a flow is turned off. Exchange Online PowerShell module version. Graph SDK versions for .NET, Python and JS. A Learn sentence literally stating app-only permissions are unsupported for personal accounts. A Microsoft page for the SharePoint 2013 workflow retirement (secondary only). Message center text for the consent-policy changes (secondary only). Studies (rule 8): no measured studies on these topics were sought or found.

**Not covered** (depth limit reached): per-vendor AI assistant differences (rule 7, beyond the common rules). Microsoft security blog material on consent phishing. Windows Home vs Pro for Power Automate for desktop is now partly sourced: "If your device runs Windows 10 Home or Windows 11 Home… you can't trigger desktop flows from the cloud" (Microsoft Learn, "Prerequisites and limitations"); machine-registration details remain not covered. Exact install commands for PowerShell 7 on each Linux distribution, including immutable Fedora/Bazzite (rpm-ostree or toolbox). Conditional Access effects on device-code sign-in for scripts. Office Scripts with Power Automate. Retention labels and versioning from code. Sending large attachments through Graph.

## Sources

1. [Reminder: SMTP AUTH Basic Authentication Will Be Disabled by Default Soon | Microsoft Community Hub](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078)
2. [Exchange Web Services Ends April 1, 2027: Move to Graph](https://www.metwaves.com/blog/exchange-web-services-retirement)
3. [Exchange Online SMTP AUTH Basic Authentication Deprecation Timeline | Microsoft Community Hub](https://techcommunity.microsoft.com/blog/exchange/exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835)
4. [Deprecation of Exchange Web Services in Exchange Online](https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-ews-exchange-online)
5. [Power automate on personal account - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5443592/power-automate-on-personal-account)
6. Microsoft Learn
7. [Role Based Access Control for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac)
8. [Overview of Selected Permissions in OneDrive and SharePoint - Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-selected-overview)
9. [Sites.Selected related content - Vladilen](https://vladilen.com/tag/sites-selected/)
10. [Power Automate Limitations: 9 Reasons Teams Look for Alternatives](https://zenphi.com/power-automate-limitations/)
11. [Power Automate licensing FAQ - Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/faqs)
12. [Power Automate Licensing: Premium Connectors Explained](https://www.epifive.com/blog/power-automate-licensing-premium-connectors)
13. [Power Platform Licenisng Guide](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/bizapps/PowerPlatformLicensingGuide.pdf)
14. [SharePoint Workflows in 2026: What Replaced Them](https://www.spguides.com/sharepoint-workflows/)
15. [Manage audit log retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)
16. [Microsoft 365 Audit Log Retention for Financial Institutions](https://www.myabt.com/blog/microsoft-365-audit-log-retention-financial-institutions)
17. [Microsoft Purview Audit: Find Who Did What in 2026](https://techcertguide.blog/microsoft-purview-audit/)
18. [Microsoft 365 audit log retention: 180 days and what to](https://safeguard.sh/resources/blog/purview-audit-log-retention-180-days-what-to-export)
19. [MC786329 - Exchange Online to retire Basic Auth for Client Submission (SMTP AUTH)](https://mc.merill.net/message/MC786329)
20. [Important changes (deprecations) coming in Power Platform - Power Platform](https://learn.microsoft.com/en-us/power-platform/important-changes-coming)
21. [RBAC for Applications in Exchange Online: Step by Step](https://www.creodata.com/blog/rbac-for-applications-exchange-online-limit-app-to-mailboxes/)
22. [power-automate-docs/articles/change-cloud-flow-owner.md at main · MicrosoftDocs/power-automate-docs · GitHub](https://github.com/MicrosoftDocs/power-automate-docs/blob/main/articles/change-cloud-flow-owner.md)
23. [Power Automate Flow Owner Leaves](https://microsoftmadeeasy.com/power-automate-flow-owner-leaves)
24. [Support for service principal owned flows](https://learn.microsoft.com/en-us/power-automate/service-principal-support)
25. [Granular permissions for working with files, list items and lists added to the Graph API! - Blog](https://michev.info/blog/post/6074/granular-permissions-for-working-with-files-list-items-and-lists-added-to-the-graph-api)
26. [SharePoint Workflows vs Power Automate After 2026](https://www.netsysgroup.com/blog/sharepoint-workflows-vs-power-automate)
27. [Limit Mail.Read & Mail.Send With Exchange App RBAC](https://www.iampathway.com/blog/14ba1083-67d9-433d-87f3-fff1baf6d12a)
28. [Azure ACS retirement in Microsoft 365](https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-azure-acs)
29. [Get started with a Microsoft account - Power Automate](https://learn.microsoft.com/en-us/power-automate/desktop-flows/getting-started-msa)
30. [Microsoft Purview Audit Retention Explained: 180 Days vs. 1 Year](https://www.cloudspress.com/microsoft-purview-audit-retention-what-the-180-day-default-means-in-2026/)
31. [PowerShell Gallery](https://www.powershellgallery.com/packages/Microsoft.Graph/2.31.0)
32. [Connector endpoint filtering (preview)](https://learn.microsoft.com/power-platform/admin/connector-endpoint-filtering/?wt.mc_id=MVP_371015)
33. [PnP PowerShell v3 released!](https://pnp.github.io/blog/pnp-powershell/pnp-powershell-v3-0-0/)
34. [Installing PnP PowerShell](https://pnp.github.io/powershell/articles/installation.html)
35. [How to scope permissions to a Sharepoint subsite using Graph API - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5954434/how-to-scope-permissions-to-a-sharepoint-subsite-u)
36. [Three defaults. Three deadlines. - by Charles Garrett](https://adversarylab.substack.com/p/three-defaults-three-deadlines)
37. [Microsoft Changes Entra App Consent Default Settings - July 16, 2025 - Tenant Settings - AppGov Score Forum](https://community.appgovscore.com/t/microsoft-changes-entra-app-consent-default-settings-july-16-2025/118)
38. [Microsoft-managed default app consent policy will block 8 additional permissions](https://blog-en.topedia.com/2026/05/microsoft-managed-default-app-consent-policy-will-block-8-additional-permissions/)
39. [Block Malicious OAuth App Consent in Microsoft 365 & Google](https://www.technologysage.com/block-oauth-consent-phishing/)
40. [Microsoft Graph Delta API](https://learn.microsoft.com/en-us/answers/questions/5856875/microsoft-graph-delta-api-clarification-on-delta-t)
41. [Mastering Delta SharePoint Synchronization: The Complete Guide To Microsoft Graph Delta Queries In 2026 - FBASD](https://blog.fbasd.org/complete-guide-microsoft-graph-delta-3olx.html)
42. [Microsoft Graph Delta Query: Track and Sync Changes](https://www.m365.fm/show/episodes/microsoft-graph-delta-queries-simply-explained/)
43. [Microsoft Graph Delta API](https://learn.microsoft.com/en-ca/answers/questions/5856205/microsoft-graph-delta-api-clarification-on-delta-t)
44. [Exchange Online to retire Basic auth for Client Submission (SMTP AUTH) - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5645009/exchange-online-to-retire-basic-auth-for-client-su)
45. [Action required: Prepare Database Mail for upcoming Exchange Online authentication changes](https://techcommunity.microsoft.com/blog/azuresqlblog/action-required-prepare-database-mail-for-upcoming-exchange-online-authenticatio/4583670)
46. [DEV Community](https://dev.to/nikhildynamicsce/monitor-alert-notify-admins-when-scheduled-power-automate-flows-are-deactivated-using-fetchxml-5gne)
47. [manage orphan flow when owner leaves org](https://learn.microsoft.com/el-gr/troubleshoot/power-platform/power-automate/flow-management/manage-orphan-flow-when-owner-leaves-org)
48. [Microsoft Graph PowerShell SDK Dumps PowerShell V5.1](https://office365itpros.com/2026/09/17/microsoft-graph-powershell-sdkv3/?amp=&amp=)
49. [Power Platform Data Policies and Managed Environments](https://nhimg.org/power-platform-data-policies-and-environment-strategy-guide)
50. [DLP policies: what you must configure](https://powerplatformgovernance.com/knowledge/dlp-policies/)
51. [Power Platform governance: environments, DLP policies and maker inventory](https://m365expertise.com/power-platform-environnements-dlp.html)
52. [Power Platform DLP policies — Solving Microsoft 365](https://www.solvingmicrosoft365.com/guides/power-platform-dlp-policies/)
53. [Audit log retention is not what you think](https://www.thepurviewpractitioner.com/learn/audit-log-retention-not-what-you-think)
54. [DLP Is a Guardrail, Not a Wall: The Mechanics That Actually Matter](https://powerplatformgovernance.com/en/posts/gov-dlp-in-practice/)
55. [Advanced Connector Policies in Power Platform, Explained — LearnPower](https://learnpower.ai/articles/advanced-connector-policies-explained)
56. [GitHub - pnp/powershell: PnP PowerShell · GitHub](https://github.com/pnp/powershell?WT.mc_id=OSS-MVP-5003816)
57. [PnP PowerShell releases](https://www.365fanatic.com/pnp-powershell/)
58. [Using PnP PowerShell in Azure Automation Runbooks](https://pnp.github.io/powershell/articles/azureautomationrunbook.html)
59. [PowerShell](https://en.wikipedia.org/wiki/PowerShell)
60. [MC1227454 - Exchange Web Services (EWS) retirement update](https://mc.merill.net/message/MC1227454)
61. [Announcing Public Preview of Role Based Access Control for Applications in Exchange Online](https://techcommunity.microsoft.com/blog/exchange/announcing-public-preview-of-role-based-access-control-for-applications-in-excha/3688228)
62. [Basic Authentication for SMTP Deprecation - Microsoft Q&A](https://learn.microsoft.com/en-au/answers/questions/2202498/basic-authentication-for-smtp-deprecation)
63. [Power Automate - Personal M365 Account - Microsoft Q&A](https://learn.microsoft.com/en-ca/answers/questions/5829225/power-automate-personal-m365-account)
64. [SharePoint Add-ins and Azure ACS](https://www.ph7x.com/tools/sharepoint-retirement/sharepoint-add-ins-azure-acs/)
65. [SharePoint MCP and Sites.Selected: Limit AI to Chosen Sites](https://fast.io/resources/sharepoint-mcp-sites-selected/)
66. [SMTP AUTH Basic Authentication Retirement: Find Every Sender](https://www.brocent.com/blog/posts/exchange-online-smtp-auth-basic-auth-retirement-2026)
67. [Exchange Online SMTP Basic Auth end: OAuth migration](https://www.captaindns.com/en/blog/microsoft-exchange-basic-auth-smtp-end)
68. [SMTP AUTH Basic Auth Exemption - Keep It Until March 2027](https://lazyadmin.nl/office-365/smtp-auth-basic-auth-exemption/)
69. [lobe overview](https://learn.microsoft.com/en-us/ai-builder/lobe-overview)
70. [PnP PowerShell v3.2 released!](https://pnp.github.io/blog/pnp-powershell/pnp-powershell-v3-2-0/)
