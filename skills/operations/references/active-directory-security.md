# Sign-in security on a Windows domain

Read this for hardening how computers and services sign in to a Windows domain: NTLM signing, LDAP
signing and channel binding, matching certificates to accounts, AD CS templates, and choosing and
migrating service accounts (gMSA and dMSA).

Admin tiers, Protected Users, LAPS, Group Policy, RC4 and NTLMv1 are `windows-admin`'s. Moving
domain controllers to a newer Windows Server is `windows-server-upgrades`'. Reading event logs in
quantity is `log-analysis`', and sign-in for an application you write `security`'s
`sign-in-and-recovery`.

## Rules

1. **Audit, then enforce, one setting at a time.** Each one here logs who would break first.
2. **Finish NTLM signing before May 2027,** when servers start refusing clients that don't sign
   (fact `ads-ntlm-phase2`).
3. **Require LDAP signing on every domain controller,** and check after an upgrade: Server 2025
   requires it only where no policy already says otherwise (fact `ads-ldap-upgrade`).
4. **Set LDAP channel binding to *When supported*, then *Always*.** Signing doesn't protect a simple
   bind, so those need TLS (fact `ads-ldap-simple`).
5. **Map certificates to accounts strongly.** Domain controllers refuse weak mappings, and the
   setting that relaxed this is no longer supported (facts `ads-cert-enforce`, `ads-cert-key`).
6. **Run services under a gMSA.** Nobody knows its password, and Windows changes it (fact
   `ads-gmsa`). Choose a dMSA only on Server 2025, for a service that can't move to a gMSA.
7. **Treat dMSAs, their link attributes and AD CS as tier 0** (facts `ads-badsuccessor`,
   `ads-esc-sensor`).
8. **Date every exception.** A server left on a compatibility setting needs an owner and an end
   date.

### NTLM signing

The November 2026 updates made clients offer signing, and servers accept both for now (fact
`ads-ntlm-phase1`). Before May 2027:

1. Install the updates on servers and clients. The log is
   *Microsoft-Windows-NTLM/Operational*, on Server 2019 and later.
2. On servers, read event 4023, which names each client. Every one is logged as a warning, signed or
   not, so read the text and not the level.
3. Fix what doesn't sign: old NAS boxes, printers that scan to a share, proxies and single sign-on
   appliances. A device that sends no target information now fails to sign in; event 4021 on the
   client shows *Not Found*.
4. When event 4023 shows none unsigned for a full month, set `ServerRequireNtlmSign` to 1, on one
   server first. No restart is needed.

```powershell
# On a server: the last 200 NTLM sign-ins, newest first
Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-NTLM/Operational'
    Id      = 4023
} -MaxEvents 200 | Select-Object TimeCreated, Message

# Later, when no unsigned client is left: remove -WhatIf
$key = 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0'
Set-ItemProperty -Path $key -Name ServerRequireNtlmSign -Value 1 -Type DWord -WhatIf
```

`ClientAllowUnsignedNtlm` on a client turns the offer off. It's for a short exception only (fact
`ads-ntlm-client`). Signing isn't the end: Microsoft's target is to switch NTLM off by default in
the next major Windows release (fact `ads-ntlm-off`), so list what still uses it.

### LDAP

| Setting | Read first | Then |
|---|---|---|
| Signing | Event 2887 counts unsigned binds each day, and 2889 names each client | *Require signing* on the domain controllers |
| Channel binding | Event 3039 names clients that fail, and 3074 and 3075 those that would | *When supported*, later *Always* |

- Event 2889 needs *16 LDAP Interface Events* at level 2, under
  `HKLM\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics`. Turn it back down afterward.
- Events 3039, 3074 and 3075 are written only once channel binding isn't *Never*.
- **After the October 2026 updates, LDAP takes only a ticket made for LDAP** (fact `ads-ldap-spn`).
  Storage that used a file-sharing ticket, such as NetApp, lost access to its shares. Update the
  device, and don't leave `LdapSPNVerificationLevel` off.

### Certificates that sign people in

- A certificate from your own online template carries the account's SID, which is a strong mapping.
  Nothing more to do.
- One from another authority, or made offline, needs a line in the account's
  `altSecurityIdentities`. Use issuer and serial number; subject, and email address, are weak and
  refused (fact `ads-cert-strong`).
- Event 39 from *Kdcsvc* on a domain controller names a certificate that couldn't be matched.

### AD CS

- Defender for Identity rates nine known template and server mistakes, ESC1 to ESC4, ESC6 to ESC8,
  ESC11 and ESC15, for customers with its sensor on the certificate server (fact `ads-esc-sensor`).
- **It doesn't cover the rest,** ESC9, ESC10, ESC13, ESC14 and ESC16 among them, so a clean page
  isn't a clean server. ESC16, a server set to leave the SID out of every certificate, undoes the
  mapping above.
- Start with ESC1, a template that lets the requester name anyone, and ESC8, web enrollment over
  plain HTTP.

### Service accounts

| | gMSA | dMSA |
|---|---|---|
| Needs | Functional level 2012 or later | A Server 2025 domain controller, and hosts that support it |
| Use for | Any service that accepts one, on one server or many | Replacing an ordinary account you can't retire otherwise |
| The secret | Any host allowed to read it can | Stays on the domain controller (fact `ads-dmsa-secret`) |
| From the other | - | Can't replace a gMSA (fact `ads-dmsa-nomigrate`) |

To move an ordinary service account to a dMSA:

1. Check that **every** machine using the account supports dMSA and has `DelegatedMSAEnabled` set.
   One that doesn't fails as soon as the old account is disabled (fact `ads-dmsa-all`).
2. Create it, then link them:

```powershell
$account = @{
    Name                          = 'svc-reports'
    DNSHostName                   = 'svc-reports.corp.example.com'
    CreateDelegatedServiceAccount = $true
    KerberosEncryptionType        = 'AES256'
}
New-ADServiceAccount @account

$link = @{
    Identity          = 'svc-reports'
    SupersededAccount = 'CN=old-reports,OU=Service Accounts,DC=corp,DC=example,DC=com'
}
Start-ADServiceAccountMigration @link
```

3. Restart the services that use it, and no others.
4. Wait 28 days, at least 14 (fact `ads-dmsa-wait`), and read events 307 to 309 in
   *Security-Kerberos/Operational*, a log that's off by default.
5. Run `Complete-ADServiceAccountMigration`. It disables the old account. **Never delete that
   account**: it's the way back (fact `ads-dmsa-keep`), with `Undo-ADServiceAccountMigration`.

**BadSuccessor (CVE-2025-53779)** let anyone who could create a dMSA take over another account. The
August 2025 fix needs both accounts to point at each other, so someone who can write to both still
can (fact `ads-badsuccessor`). Remove *Create child* rights on OUs from everyone below tier 0.

## Mistakes

- **Counting event 4023 as failures.** Good sign-ins are logged at the same level.
- **"We upgraded to 2025, so LDAP signing is on."** An old policy was kept.
- **Signing on, and simple binds still in clear text.** The password crosses the network. Use LDAPS.
- **Turning `LdapSPNVerificationLevel` off to bring storage back.** Microsoft has withdrawn that
  workaround where the storage is fixed.
- **Running Learn's sample that restarts every running service** on the server during a dMSA move.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Unsigned NTLM | Event 4023 with signing absent; `ClientAllowUnsignedNtlm` at 1 | `GAP`, `BLOCKER` from May 2027 | Update or replace the client |
| LDAP signing not required | Policy *Domain controller: LDAP server signing requirements*; event 2886 | `BLOCKER` | Audit with 2889, then require it |
| Channel binding at *Never* | The matching policy; event 3041 | `GAP` | *When supported* |
| Weak certificate mapping | Event 39; `altSecurityIdentities` with a subject or email | `DRIFT` | Issuer and serial number |
| Template lets the requester name anyone | Supply in the request, client authentication, broad enrollment (ESC1) | `BLOCKER` | Remove one of the three |
| Services on ordinary accounts | Accounts with an SPN and an old `PasswordLastSet` | `GAP` | gMSA |
| Broad rights to create dMSAs | *Create child* on an OU for a group below tier 0 | `BLOCKER` | Remove it |
| Exceptions with no end | A compatibility value with no owner or date | `DRIFT` | Date it |

## Why

### Signing and binding

- **The reason:** NTLM and LDAP can be relayed. An attacker passes your sign-in on to another server
  and becomes you, without your password. Signing and channel binding tie it to one conversation.
- **What others do:** wait for the update that enforces it, and find the old scanner that morning.
- **What it costs:** a few weeks of reading logs, and some old devices.
- **When to choose differently:** a device that can't be updated or replaced goes on its own network
  segment, with its own account, for a fixed time.

### Prefer the older managed account

- **The reason:** gMSA works on every supported Windows Server and has a decade of use. dMSA keeps
  the secret safer, and its first year brought a full domain takeover.
- **What it costs:** the application must accept a gMSA.
- **When to choose differently:** hosts all on Server 2025 with Credential Guard, and an account
  nobody dares touch.

### What isn't settled

The dates are Microsoft's and have moved before. The rules for the attributes behind BadSuccessor
come from Akamai's testing, not from Microsoft's documents. The commands were checked against their
Learn pages and not run on a domain.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ads-ntlm-phase1` | Clients offer NTLM signing since 2026-11-10 | [KB5135557](https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/11/kb5135557-ntlm-signing-security-improvements) | "Windows client devices begin offering NTLM signing on all connections by default." | 2026-12-26 | 2027-04-26 |
| `ads-ntlm-phase2` | Servers refuse unsigned clients from May 2027 | [KB5135557](https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/11/kb5135557-ntlm-signing-security-improvements) | "Phase 2 (May 2027): Windows servers begin requiring NTLM signing by default." | 2026-12-26 | 2027-04-26 |
| `ads-ntlm-client` | The client exception is temporary | [KB5135557](https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/11/kb5135557-ntlm-signing-security-improvements) | "Client does NOT offer SIGN. Use only for temporary compatibility." | 2026-12-26 | 2027-04-26 |
| `ads-ntlm-off` | NTLM off by default is aimed at the next major release | [Windows IT Pro Blog](https://techcommunity.microsoft.com/blog/windows-itpro-blog/retiring-ntlm-frequently-asked-questions/4550522) | Checked by hand, as a script gets it garbled now and then: “current target for default disablement is the next major release” | 2026-12-26 | 2027-06-26 |
| `ads-ldap-upgrade` | An upgrade to Server 2025 keeps the old LDAP policy | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing) | "the upgrade maintains your current settings to prevent disruption" | 2026-12-26 | 2027-12-26 |
| `ads-ldap-simple` | Signing doesn't cover simple binds | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing) | "LDAP signing doesn't protect simple binds." | 2026-12-26 | 2027-12-26 |
| `ads-ldap-spn` | Since October 2026 LDAP takes only an LDAP ticket, on by default | [KB5134907](https://support.microsoft.com/help/5134907) | "LDAP binds are accepted only with a ticket for the LDAP service principal name" | 2026-12-26 | 2027-06-26 |
| `ads-cert-enforce` | Weak certificate mapping is refused by default since February 2025 | [KB5014754](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) | "domain controllers will move to Full Enforcement mode" | 2026-12-26 | 2027-12-26 |
| `ads-cert-key` | The setting that relaxed it is unsupported | [KB5014754](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) | "will be unsupported after installing updates for Windows released on or after September 2025" | 2026-12-26 | 2027-12-26 |
| `ads-cert-strong` | Three mapping forms are strong | [KB5014754](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) | "create a manual mapping by using one of the strong mappings" | 2026-12-26 | 2027-12-26 |
| `ads-gmsa` | A gMSA runs a service on many servers with no password to manage | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/getting-started-with-group-managed-service-accounts) | "can be used to run services on multiple servers without having to manage the password" | 2026-12-26 | 2027-12-26 |
| `ads-dmsa-secret` | A dMSA's secret stays on the domain controller | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview) | "can't be retrieved or found anywhere other than on the DC" | 2026-12-26 | 2027-12-26 |
| `ads-dmsa-nomigrate` | A gMSA can't be moved to a dMSA | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview) | "You can't migrate from a managed service account or a gMSA to a dMSA." | 2026-12-26 | 2027-06-26 |
| `ads-dmsa-all` | Every machine must support dMSA first | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview) | "all machines using the service account need to be updated to support dMSA" | 2026-12-26 | 2027-12-26 |
| `ads-dmsa-wait` | Wait 14 days at least, 28 recommended | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview) | "Keeping a service in the start state for four ticket lifetimes (28 days) is recommended." | 2026-12-26 | 2027-12-26 |
| `ads-dmsa-keep` | Never delete the old account | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-set-up-dmsa) | "never delete the original service account" | 2026-12-26 | 2027-12-26 |
| `ads-badsuccessor` | After the fix, abuse needs control of both accounts | [Akamai](https://www.akamai.com/blog/security-research/badsuccessor-is-dead-analyzing-badsuccessor-patch) | "only Tier 0 admins can create or modify dMSAs and their migration link attributes" | 2026-12-26 | 2027-06-26 |
| `ads-esc-sensor` | The AD CS server checks need a sensor on it | [Microsoft Learn](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates) | "available only to customers who have installed a sensor on an AD CS server" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/) | LDAP, gMSA, dMSA, AD CS | CC BY 4.0: short quotes, attributed |
| [Microsoft Support](https://support.microsoft.com/), [Windows IT Pro Blog](https://techcommunity.microsoft.com/) | NTLM and certificate changes | Copyright Microsoft: short quotes, our own words |
| [Akamai](https://www.akamai.com/blog/security-research) | BadSuccessor after the fix | Copyright Akamai: a short quote |
