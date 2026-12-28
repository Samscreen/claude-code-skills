# Sending mail that arrives and can't be faked

Read this for SPF, DKIM and DMARC on a company's domain: moving to reject without losing invoices,
scanners, apps and outside services that send as you, reading reports and headers, and changing DNS
or mail host without a break.

Tenant settings and forwarding are `microsoft-365-admin`'s. What to do about a changed bank account
or a false invoice is `payment-fraud-and-insurance`'s. A leaver's mailbox is `people-leaving`'s.

## Rules

1. **Turn DKIM on first.** Microsoft 365 doesn't sign for your own domain until you set it up (fact
   `eml-dkim`), and a domain at reject must not rely on SPF alone (fact `eml-reject`).
2. **Use the 2026 DMARC standard,** RFC 9989. It dropped `pct` (fact `eml-rfc`), which Microsoft's
   DMARC page still shows.
3. **List every sender before you tighten.** Stay at `p=none` for at least a month, then
   `p=quarantine` as long (fact `eml-reject`), with a month-end invoice run inside each.
4. **Meet the bulk senders' rules at any size.** They cost little more.
5. **Move devices off a password for SMTP now.** Microsoft starts switching it off in January 2027
   (fact `eml-smtp-jan`).
6. **Lock every domain that sends nothing,** your `*.onmicrosoft.com` one included (fact
   `eml-parked`).

### The records

```text
example.com.                       TXT  "v=spf1 include:spf.protection.outlook.com ip4:198.51.100.25 ~all"
selector1._domainkey.example.com.  CNAME (copy from Get-DkimSigningConfig)
selector2._domainkey.example.com.  CNAME (copy from Get-DkimSigningConfig)
_dmarc.example.com.                TXT  "v=DMARC1; p=none; rua=mailto:dmarc@example.com"

example.net.                       TXT  "v=spf1 -all"
_dmarc.example.net.                TXT  "v=DMARC1; p=reject"
```

- **SPF:** one record per name, and ten lookups in all, nested ones counted (fact `eml-spf-ten`).
  `include`, `a`, `mx`, `ptr`, `exists` and `redirect` count; `ip4` and `ip6` don't. More than two
  that find nothing also break it. The result is *permerror*, so SPF can't pass. Don't replace
  Microsoft's include with addresses.
- **DKIM:** don't build the CNAME from an old guide. It changed for new domains in May 2025; working
  old records stay (fact `eml-dkim`). Keep both selectors, or keys can't rotate. Each subdomain that
  sends needs its own.
- **`~all` or `-all`:** Microsoft's SPF page recommends `-all`. The standard warns it can get mail
  refused before DMARC sees a good signature (fact `eml-reject`). Use `~all` where you send, and
  `-all` where you don't.

```bash
dig +short TXT example.com
dig +short TXT _dmarc.example.com
dig +short CNAME selector1._domainkey.example.com
```

<!-- example: unchecked, needs PowerShell and a Microsoft 365 tenant -->
```powershell
Resolve-DnsName -Name _dmarc.example.com -Type TXT | Select-Object -ExpandProperty Strings
Get-DkimSigningConfig | Format-List Name, Enabled, Status, Selector1CNAME, Selector2CNAME
# Not listed? Make its keys, 2048 bits rather than the default 1024, then read its CNAMEs again
New-DkimSigningConfig -DomainName example.com -KeySize 2048 -Enabled $false -WhatIf
# Once both CNAMEs answer: remove -WhatIf
Set-DkimSigningConfig -Identity example.com -Enabled $true -WhatIf
```

### What the big mailboxes ask

| | Everyone | Bulk | Bulk means |
|---|---|---|---|
| Gmail | SPF or DKIM, matching reverse DNS, TLS, spam under 0.3% (fact `eml-google`) | Both, with DMARC and one-click unsubscribe on marketing | About 5,000 a day to personal Gmail, subdomains added in. Once bulk, always bulk (fact `eml-google-bulk`) |
| Yahoo | SPF or DKIM, spam under 0.3% | Both, and DMARC passing | It won't say (fact `eml-yahoo`) |
| Outlook.com | Nothing published | Both, and DMARC passing | 5,000 a day (fact `eml-outlook`) |

Microsoft contradicts itself on failures: its error page says rejected with 550 5.7.515, and its
postmaster page says junk first (fact `eml-outlook-junk`). Plan for rejection.

### To reject, step by step

1. **List the senders:** ERP invoices and statements, scanners, website form, payroll, marketing,
   e-signature, ticketing, alerts. Ask accounting what goes out only once a quarter.
2. Publish `p=none` with `rua` and read the reports. They show the ones nobody named.
3. **Fix each sender:** it signs with DKIM as your domain, or it moves to a subdomain such as
   `news.example.com`, or it sends from its own domain with your address in Reply-To.
4. Go to `p=quarantine`, then `p=reject`. Before each step, send a real invoice to a Gmail, a Yahoo
   and an Outlook.com mailbox.
5. Add `np=reject`, for subdomains that don't exist. `sp` covers those that do.

- **`t=y` asks for one level less than `p`** (fact `eml-rfc`). A receiver on the old standard
  ignores it and applies `p` in full. One on the new standard does the same to an old `pct=10`. So
  never publish a `p` you couldn't stand at full strength.
- **A website form must never send as the visitor.** Use your own address in From and theirs in
  Reply-To, or their company's DMARC blocks it.
- **Mailing lists** are why the standard advises against reject where staff post to them. For most
  small companies faked invoices are the bigger risk. Look for lists in the reports first.

### Scanners, the ERP and other apps

| Way to send | Reaches | Notes |
|---|---|---|
| Connector relay, port 25 | Anyone | First choice on your own network. Needs a certificate, or a fixed public address nobody shares; add it to SPF |
| SMTP AUTH with OAuth | Anyone | For an app that supports it, hosted elsewhere or not. It has daily and per-minute limits |
| SMTP AUTH with a password | Anyone | Being switched off |
| High Volume Email | Your own people only | Paid by use. A password works until September 2028 (fact `eml-hve`) |
| Direct Send | Your own people only | No sign-in at all. Replace it, then block it |
| Azure Communication Services Email | Anyone | Ends 2028-09-30 (fact `eml-acs`). Microsoft's device page still suggests it. Don't start |

**Passwords for SMTP:**

- From late January 2027 they're off by default, tenant by tenant. Microsoft's timeline, revised
  2026-12-22, says an administrator can turn them back on.
- Its reminder of 2026-12-16 says no setting exempts you, only a diagnostic, for up to 50 mailboxes
  until 2027-03-31 (fact `eml-smtp-exempt`). Plan on that one.
- *SMTP AUTH Clients Submission* in the Exchange admin center shows who still uses one.

**Direct Send** lets anyone on the internet mail your staff as your staff. Existing tenants must
block it themselves. Read the *Change Optics Report* for what uses it, give each real sender a
partner connector, then run `Set-OrganizationConfig -RejectDirectSend $true`, with `-WhatIf` first.
It checks only the envelope sender, not the From people see (fact `eml-direct`), so DMARC is still
needed. With a mail filter in front of Microsoft 365, DMARC is applied only with *Enhanced Filtering
for Connectors*.

Don't send to customers from `*.onmicrosoft.com`: 100 outside recipients a day is the limit for the
whole company (fact `eml-moera`).

### Reports and headers

- Send reports to a shared mailbox. If it's on another domain, that domain must publish
  `example.com._report._dmarc.example.org` with `v=DMARC1`, or they never come (fact `eml-ext`).
- `parsedmarc` reads them for free (fact `eml-parsedmarc`). A source you know that fails needs
  fixing; one you don't is a forgotten service or a faker.
- In a message's headers, trust only the *Authentication-Results* your own server added:

```text
spf=fail smtp.mailfrom=example.com; dkim=pass header.d=example.com;
dmarc=pass action=none header.from=example.com
```

DMARC needs one pass whose domain matches `header.from`. Here DKIM's does, so a failed SPF is fine:
that's what forwarding looks like. `dmarc=bestguesspass` means there's no DMARC record.

### Changing DNS or mail host

1. Export the old zone. An import wizard misses names it can't guess: selectors, `_dmarc`, vendors'
   CNAMEs.
2. Lower the TTLs, and wait out the old ones. If the zone is signed with DNSSEC, remove the DS
   record at the registrar first and let it expire.
3. Fill the new zone and compare each record on both:
   `dig +short TXT _dmarc.example.com @ns1.example.net`.
4. Change the name servers. Leave the old zone answering, and edit neither for a few days.
5. For a new mail host, publish its SPF include and DKIM keys before its first message. Keep the old
   ones until the old host's last message has been delivered.

## Mistakes

- **"DMARC is on" at `p=none`.** That only reports.
- **Two SPF records,** one from each vendor's guide. Both stop working.
- **`selector1._domainkey.example.com.example.com`.** The DNS host added the domain again.
- **Trusting ARC to save forwarded mail.** It's an experiment few receivers use (fact `eml-reject`).
- **Thinking reject stops fraud.** It stops your exact domain. A look-alike domain, a display name,
  or a supplier's own hacked mailbox passes.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| DKIM off | `Enabled` false, or no signature with `d=` your domain | `BLOCKER` | Publish both CNAMEs, enable |
| No DMARC, or `p=none` for a year | `dig` on `_dmarc` | `GAP` | The steps above |
| SPF broken | Two records, or over ten lookups | `BLOCKER` | One record; drop old vendors |
| Passwords for SMTP | The report above | `BLOCKER` | Connector or OAuth |
| Direct Send open | `RejectDirectSend` false | `GAP` | Connectors, then block |
| Unused domains bare | No `p=reject` | `GAP` | Two records each |
| `pct` in a record | `dig` | `DRIFT` | Remove |

## Why

### DKIM first, then reject slowly

- **The reason:** forwarding changes the sending server, which breaks SPF. A signature travels with
  the message. Each step can lose real mail.
- **What others do:** add includes until SPF passes, then stop at `p=none`, or jump to reject in a
  week and lose forwarded invoices.
- **What it costs:** two months or more, and moving a vendor that can't sign.
- **When to choose differently:** a domain that never sent mail goes to reject today.

### What isn't settled

Microsoft's two notices on SMTP passwords disagree. The `dig` commands ran against a test server,
and the PowerShell was checked on Learn, not run.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eml-rfc` | DMARC is RFC 9989 since May 2026: no `pct`, new `t` | [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html) | "Obsoletes: 7489, 9091" and "usually not accurately applied" and "will be one level below the specified policy" | 2026-12-26 | 2027-12-26 |
| `eml-reject` | Reject needs DKIM and time; `-all` can refuse mail first; ARC and its like stay rare | [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html) | "MUST NOT rely solely on SPF to secure a DMARC pass" and "for at least a month, followed by publishing" and "before any DMARC processing takes place" and "none of the methods have become widely used" | 2026-12-26 | 2027-12-26 |
| `eml-ext` | The other domain must agree to get reports | [RFC 9990](https://www.rfc-editor.org/rfc/rfc9990.html) | "is willing to receive DMARC reports for any domain" | 2026-12-26 | 2027-12-26 |
| `eml-spf-ten` | Ten lookups, two of them empty | [RFC 7208](https://www.rfc-editor.org/rfc/rfc7208.html) | "MUST limit the total number of those terms to 10" and "a default of two is RECOMMENDED" | 2026-12-26 | 2027-12-26 |
| `eml-google` | Gmail's floor for every sender | [Google](https://support.google.com/mail/answer/81126?hl=en) | "Set up SPF or DKIM email authentication for your sending domains." and "Keep spam rates reported in Postmaster Tools below 0.3%" | 2026-12-26 | 2027-06-26 |
| `eml-google-bulk` | Bulk is near 5,000 in 24 hours, for good | [Google](https://support.google.com/mail/answer/14229414?hl=en) | "at least once are permanently considered bulk senders" | 2026-12-26 | 2027-06-26 |
| `eml-yahoo` | Yahoo's floor, and no bulk number | [FAQ](https://senders.yahooinc.com/faqs/), [rules](https://senders.yahooinc.com/best-practices/) | "We will not specify a volume threshold." and "Implement SPF or DKIM at a minimum" | 2026-12-26 | 2027-06-26 |
| `eml-outlook` | Outlook.com: 5,000, both checks, or refused | [Microsoft Support](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com) | "You send 5,000 or more email messages to Microsoft consumer email services." and "Both SPF and DKIM checks must pass." | 2026-12-26 | 2027-06-26 |
| `eml-outlook-junk` | The postmaster page says junk first | [Microsoft](https://substrate.office.com/ip-domain-management-snds/Postmaster/Policies) | Checked by hand, 2026-12-26: “will be sent to the junk folder” | 2026-12-26 | 2027-06-26 |
| `eml-dkim` | Your own domain isn't signed by default; new CNAME format for new domains; default key 1024 bits | [Learn](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dkim-configure) | "no DKIM signing occurs for outbound mail from custom domains", "introduced in May 2025" and "continue to use the old DKIM format" | 2026-12-26 | 2027-06-26 |
| `eml-parked` | Reject covers an unused onmicrosoft.com | [Learn](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure) | "if you aren't using it for email" | 2026-12-26 | 2027-12-26 |
| `eml-moera` | onmicrosoft.com: 100 outside recipients a day | [Learn](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits) | "100 external recipients per organization within a 24-hour rolling window" | 2026-12-26 | 2027-06-26 |
| `eml-smtp-jan` | SMTP passwords off by default from January 2027 | [Exchange Team](https://techcommunity.microsoft.com/blog/exchange/exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835) | Checked by hand, 2026-12-26: “will be disabled by default for existing tenants” | 2026-12-26 | 2027-03-26 |
| `eml-smtp-exempt` | 50 mailboxes may keep them to 2027-03-31 | [Exchange Team](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078) | Checked by hand, 2026-12-26: “up to 50 mailboxes to continue using basic authentication until March 31, 2027” | 2026-12-26 | 2027-03-26 |
| `eml-direct` | The Direct Send block is opt-in and ignores the visible From | [Exchange Team](https://techcommunity.microsoft.com/blog/exchange/reject-direct-send-now-generally-available-in-exchange-online/4573787) | Checked by hand, 2026-12-26: “opt-in and off by default for existing tenants”, “The P2 From header is not checked.” | 2026-12-26 | 2027-06-26 |
| `eml-hve` | High Volume Email takes passwords to September 2028 | [Exchange Team](https://techcommunity.microsoft.com/blog/exchange/high-volume-email-continued-support-for-basic-authentication--other-important-up/4411197) | Checked by hand, 2026-12-26: “Basic Authentication in High Volume Email until September 2028” | 2026-12-26 | 2027-06-26 |
| `eml-acs` | Azure's email service ends 2028-09-30 | [Learn](https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide) | "will no longer be available after September 30, 2028" | 2026-12-26 | 2027-06-26 |
| `eml-parsedmarc` | 11.3.0, 2026-11-11, Apache-2.0 | [PyPI](https://pypi.org/pypi/parsedmarc/json) | "11.3.0" | 2026-12-26 | 2027-04-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [RFC Editor](https://www.rfc-editor.org/) | SPF, DMARC | IETF Trust: short quotes |
| [Microsoft Learn](https://learn.microsoft.com/) | Microsoft 365 settings | CC BY 4.0: short quotes, attributed |
| Microsoft's Exchange blog, support and postmaster pages; Google; Yahoo | Dates and sender rules | All rights reserved: short quotes, our own words |
| [PyPI](https://pypi.org/project/parsedmarc/) | parsedmarc's release | Facts only |
