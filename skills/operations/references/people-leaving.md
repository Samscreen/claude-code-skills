# When a person leaves

Read this for ending someone's access when they leave: the order across Active Directory and Entra
ID, how long each step takes, what stays signed in, their mailbox, files, devices and keys, and a
leaver who was an administrator.

Setting up Entra ID and Microsoft 365, emergency accounts included, is `microsoft-365-admin`.
Restoring what a leaver deleted is `backup-and-recovery`. Service accounts are
`active-directory-security`'s, and a key that reached a commit is `git-workflows`' `leaked-data`.

## Rules

1. **Close both directories in the same sitting.** Disabling in Active Directory alone can take 3
   hours or more to reach the mailbox, and a block made only in the cloud is overwritten by the next
   sync (fact `leave-both`).
2. **Active Directory first, then Entra ID, then revoke the sessions.** That order stops the sync
   from undoing your work.
3. **Reset the password as well as blocking the account.** Microsoft says a block can take up to 24
   hours, and a reset ends sign-in at once (fact `leave-block`).
4. **Always revoke sessions.** A reset leaves some sessions that began with a passkey or Windows
   Hello alive (fact `leave-revoke`).
5. **Never rely on an account's expiry date** in a synced domain. Entra ID doesn't see it (fact
   `leave-expiry`).
6. **Block the account; don't delete it yet.** Deletion starts clocks on the mailbox and files (fact
   `leave-files`).
7. **Change every shared secret the person knew,** the same day. No directory can revoke those.
8. **When the leaver is the administrator, someone else does this,** from an account and a device
   the leaver never controlled.

### Before the day

- **Agree the minute with whoever runs the meeting.** For a dismissal, access ends as it starts.
- **List what the person holds:** admin roles, app registrations they own, shared passwords,
  vendor portals, the domain registrar, phone numbers used for codes, keys and badges.
- **Ask whether a dispute is likely.** If so, set the hold before touching the mailbox, and don't
  wipe or reuse the computer.
- **Move what runs under their account:** scheduled tasks, flows
  (`microsoft-365-automation`), scripts and services stop with it.

### The order

| Step | Where | Takes effect |
|---|---|---|
| 1. Disable the account, reset its password twice | Active Directory | At once at that domain controller, then as it replicates |
| 2. Block sign-in | Entra ID | Minutes in most apps; up to 24 hours by Microsoft's own word (fact `leave-block`) |
| 3. Revoke sessions | Entra ID | See the next table |
| 4. Disable the mailbox's sign-in and phone sync | Exchange Online | Within 30 minutes (fact `leave-both`) |
| 5. Disable or wipe their devices | Entra ID, Intune | When the device is next online (fact `leave-app`) |
| 6. End what has its own sign-in: VPN, remote support, SaaS, Wi-Fi | Each system | At once, each by hand |
| 7. Change shared secrets | Everywhere on the list | At once |
| 8. Read the sign-in and audit logs | Entra ID, Purview | Do it the next day, and a week later |

Without a synced domain, start at step 2, and reset the password there. The two resets clear the old
password's hash where on-premises replication lags (fact `leave-twice`).

**What the sync adds:** it runs every 30 minutes by default, and password hashes go every 2 minutes
(fact `leave-sync`). `Start-ADSyncSyncCycle -PolicyType Delta` on the sync server starts one now.
It helps, but doesn't replace steps 2 to 4.

The commands, first as a preview. Read the output, set `WhatIf` to `$false`, and run them again:

```powershell
$sam = 'jdoe'; $upn = 'jdoe@example.com'
$preview = @{ WhatIf = $true }

# On a machine with the ActiveDirectory module
Disable-ADAccount -Identity $sam @preview
foreach ($i in 1..2) {
    $bytes = [byte[]]::new(32)
    [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes)
    $new = ConvertTo-SecureString ([Convert]::ToBase64String($bytes)) -AsPlainText -Force
    Set-ADAccountPassword -Identity $sam -Reset -NewPassword $new @preview
}

# Microsoft Graph, then Exchange Online. Cloud-only: first reset the password in the Microsoft 365
# admin center, since nothing below does it
Connect-MgGraph -Scopes 'User.ReadWrite.All', 'Directory.AccessAsUser.All'
Update-MgUser -UserId $upn -AccountEnabled:$false @preview
Revoke-MgUserSignInSession -UserId $upn @preview
Get-MgUserRegisteredDevice -UserId $upn -All |
    ForEach-Object { Update-MgDevice -DeviceId $_.Id -AccountEnabled:$false @preview }

Connect-ExchangeOnline
Set-Mailbox -Identity $upn -AccountDisabled:$true @preview
Set-CASMailbox -Identity $upn -ActiveSyncEnabled $false @preview
Get-InboxRule -Mailbox $upn | Format-Table Name, Enabled, ForwardTo, RedirectTo
```

Check the device list before disabling: a shared PC they registered is on it too. Blocking an
administrator's account takes the Privileged Authentication Administrator role.

### What stays signed in

| What | For how long |
|---|---|
| Outlook, Teams and SharePoint in clients that support continuous access evaluation | Up to 15 minutes (fact `leave-cae`) |
| Other apps that use Entra ID tokens | Until the token ends, 60 to 90 minutes by default (fact `leave-token`) |
| An app with its own session, such as a SaaS tool | Until that app ends it; Entra ID can't (fact `leave-app`) |
| File shares and other domain services | Until the Kerberos ticket ends, 10 hours by default (fact `leave-cached`) |
| A Windows PC off the network | No time limit: cached sign-ins don't expire (fact `leave-cached`) |
| Other companies' tenants, where they were a guest | Until their home sessions are revoked |

For a hostile leaver, don't wait 10 hours. Close their open sessions on each file server
(`Get-SmbSession`, then `Close-SmbSession`), and take the PC.

### Mailbox and files

- **Convert the mailbox to a shared one while it still has a license.** After that it needs none up
  to 50 GB. The old password still works on it, so keep the account blocked, and don't delete it
  (fact `leave-shared`).
- **With Exchange on-premises in the picture, convert both sides.** Otherwise the sync can turn the
  mailbox back, unlicensed, and its contents can be lost after 30 days. Run
  `Set-RemoteMailbox -Type Shared` on-premises and `Set-Mailbox -Type Shared` online (fact
  `leave-hybrid`).
- **Look for forwarding before you hand it over.** Inbox rules survive the conversion.
- **Copy the OneDrive files someone needs before you remove the license,** or within 60 days of it.
  Unlicensed, a OneDrive turns read-only at 60 days and is archived at 93, out of everyone's reach
  until you pay, even while the blocked account exists (fact `leave-onedrive-unlicensed`). Delete
  the account and the default is 30 days (fact `leave-files`).
- **Set a hold before removing a license** where the law or a dispute needs the mail. A held mailbox
  needs Exchange Online Plan 2, or Plan 1 with archiving.
- **Don't move the disabled account to an OU outside the sync's scope.** That deletes the cloud
  account, and starts the same clocks (fact `leave-ou`).
- **Who may read the mail is a legal question** that differs by country. Ask before opening it.

### When the leaver was an administrator

They may know passwords no account shows, and could have left a way back in. Before step 1, have a
second working administrator and both emergency accounts, with passwords the leaver hasn't seen.
Then, the same day, change or remove:

- the emergency accounts' credentials, and any admin password in a shared vault;
- the domain registrar, DNS host, firewall, VPN, backup console and remote support tool;
- app registrations' secrets and certificates, and API keys in scripts and pipelines;
- service account passwords, the domain controllers' restore-mode password, and local
  administrators;
- for a domain admin you don't trust, the `krbtgt` password, twice, at least 10 hours apart (fact
  `leave-krbtgt`).

Then look for what they may have added: new accounts, role assignments, app consents, mail
forwarding, scheduled tasks, and backup jobs that quietly stopped.

## Mistakes

- **Disabling in Active Directory and going home.** The mailbox can stay open for hours (fact
  `leave-both`).
- **Blocking only in Microsoft 365.** The next sync turns the account back on.
- **Setting an expiry date for the last day.** The cloud account stays active (fact `leave-expiry`).
- **Resetting the password without revoking sessions.** The phone may keep its session (fact
  `leave-revoke`).
- **Deleting the account to save a license.** A shared mailbox and any forwarding go with it.
- **Wiping the laptop first.** Evidence and files go with it.
- **Leaving the administrator to disable themselves.**
- **Forgetting the shared passwords.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Leavers still enabled | HR's leavers against enabled accounts in both directories | `BLOCKER` | The order above, now |
| One directory only | Accounts disabled on-premises and enabled in Entra ID, or the reverse | `BLOCKER` | Do both; check the sync |
| Expiry dates in use | `AccountExpirationDate` set on synced accounts | `GAP` | Disable by task, not by date |
| Shared mailboxes that can sign in | Shared mailboxes whose account is enabled | `DRIFT` | Block sign-in |
| Shared secrets unchanged | Vault entries older than the last leaver who knew them | `GAP` | Change them; one account each |
| Nobody else is an administrator | One person holds every admin role | `GAP` | A second administrator and two emergency accounts |
| No written list | No leaver checklist with times and names | `GAP` | Write one from the order above |

## Why

- **The reason for the order:** the on-premises directory wins in a synced setup, so it goes first
  or it undoes the rest. Revoking comes after blocking, or the app signs in again.
- **What others do:** disable the account. That leaves sessions, devices and shared passwords.
- **What it costs:** about an hour a person, and a list kept current.
- **When to choose differently:** a friendly leaver needs the same steps at the end of the last day,
  and a handover first.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `leave-both` | On-premises alone is slow, cloud alone is undone, Exchange takes 30 minutes | [Microsoft 365 admin, step 7](https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee-step-7) | "Expected delay is 3 hours or more" and "is overwritten by Microsoft Entra Connect" and "Expected delay is within 30 min" | 2026-12-26 | 2027-06-26 |
| `leave-block` | A block is slow; a password reset is at once | [Microsoft 365 admin, step 1](https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee-step-1) | "Blocking an account can take up to 24 hours to take effect." and "To immediately prevent a user's sign-in access" | 2026-12-26 | 2027-06-26 |
| `leave-twice` | Reset twice on-premises, against pass-the-hash | [Revoke user access](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) | "Reset the user's password twice in the Active Directory." | 2026-12-26 | 2027-12-26 |
| `leave-app` | An app's own session, and an offline device, are out of Entra ID's reach | [Revoke user access](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) | "can't directly revoke a session token issued by an application" and "If the device is offline, it still has access to any locally stored data." | 2026-12-26 | 2027-12-26 |
| `leave-revoke` | Revoking reaches sessions a password reset leaves | [Refresh tokens](https://learn.microsoft.com/en-us/entra/identity-platform/refresh-tokens) | "This action revokes all refresh tokens, including tokens issued through non-password authentication." | 2026-12-26 | 2027-06-26 |
| `leave-sync` | Sync runs every 30 minutes, password hashes every 2 | [Scheduler](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler); [Password hash sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization) | "By default every 30 minutes a synchronization cycle is run." and "The password hash synchronization process runs every 2 minutes." | 2026-12-26 | 2027-12-26 |
| `leave-expiry` | An expired account stays active in the cloud | [Password hash sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization) | "will still be active in Microsoft Entra ID" | 2026-12-26 | 2027-12-26 |
| `leave-cae` | Clients that support it hear of a disabled account in minutes | [Continuous access evaluation](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation) | "latency of up to 15 minutes might be observed because of event propagation time" | 2026-12-26 | 2027-06-26 |
| `leave-token` | An access token lasts 60 to 90 minutes by default | [Token lifetimes](https://learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes) | "a random value ranging between 60-90 minutes" | 2026-12-26 | 2027-06-26 |
| `leave-cached` | Cached sign-ins don't expire; Kerberos tickets last 10 hours | [Cached logons](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/interactive-logon-number-of-previous-logons-to-cache-in-case-domain-controller-is-not-available); [krbtgt](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password) | "The cached account information does not expire" and "10 hours are the default" | 2026-12-26 | 2027-12-26 |
| `leave-ou` | An account filtered out of the sync is deleted in Entra ID | [Sync filtering](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering) | "previously synchronized but were then filtered are deleted in Microsoft Entra ID" | 2026-12-26 | 2027-12-26 |
| `leave-shared` | A shared mailbox: 50 GB unlicensed, and the old password still works | [Convert a mailbox](https://learn.microsoft.com/en-us/microsoft-365/admin/email/convert-user-mailbox-to-shared-mailbox) | "Without a license, shared mailboxes are limited to 50 GB." and "the original username and password will continue to work on the shared mailbox" | 2026-12-26 | 2027-06-26 |
| `leave-hybrid` | A sync can undo a cloud-only conversion | [Exchange troubleshooting](https://learn.microsoft.com/en-us/exchange/troubleshoot/user-and-shared-mailboxes/shared-mailboxes-unexpectedly-converted-to-user-mailboxes) | "Permanent loss of the mailbox contents can occur if these steps aren't completed within 30 days" | 2026-12-26 | 2027-12-26 |
| `leave-files` | OneDrive files stay 30 days after deletion by default | [Microsoft 365 admin, step 5](https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee-step-5) | "you have 30 days by default to access the former user's OneDrive data" | 2026-12-26 | 2027-06-26 |
| `leave-onedrive-unlicensed` | An unlicensed OneDrive turns read-only, then is archived; unpaid for 365 days, it may be deleted | [Microsoft Learn](https://learn.microsoft.com/en-us/sharepoint/unlicensed-onedrive-accounts) | "read-only mode after 60 unlicensed days and archived after 93 unlicensed days" | 2026-12-26 | 2027-06-26 |
| `leave-krbtgt` | Wait between the two `krbtgt` resets | [krbtgt](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password) | "You must wait 10 hours between password resets." | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/) | Every fact and cmdlet above | CC BY 4.0 where stated: short quotes, attributed |
