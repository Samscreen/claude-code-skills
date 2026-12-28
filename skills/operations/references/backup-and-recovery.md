# Backup and recovery

Read this for backups a small company can count on: a copy an attacker can't reach, what to back up
in Microsoft 365, Active Directory, SQL Server and on file servers, how often to test a restore,
recovery targets, and what to do on the first day of a ransomware attack.

A database's design and code are `data`'s. Copying a Linux server is `linux`' and moving a domain
controller `windows-server-upgrades`'. Closing a leaver's access is `people-leaving`.

## Rules

1. **Keep one copy that nobody signed in to your network can change or delete:** disconnected, or
   locked against deletion for a fixed time. The old 3-2-1 rule doesn't ask for that (fact
   `bak-321`).
2. **Give the backup system its own administrator accounts, with MFA,** used for nothing else (fact
   `bak-separate`). Keep the backup server out of the domain: a domain admin's password then opens
   everything but the backups.
3. **A backup counts once it has been restored.** Test each kind at least once a year, and the ones
   you can't work without every quarter (facts `bak-annual`, `bak-sql-test`).
4. **Keep versions by time, not by count,** so an attacker can't push out the good ones with a burst
   of bad ones (fact `bak-time`).
5. **Agree two numbers for each system with whoever runs the business:** how much work may be lost,
   and how long it may be down. Then time a restore against them.
6. **Alert on silence as well as failure:** a job that didn't run, a size that jumps or drops, a
   changed schedule, a deletion.
7. **Keep the recovery plan and the phone numbers on paper** (fact `bak-paper`).
8. **On the day, isolate first, and restore only onto clean machines** (facts `bak-isolate`,
   `bak-clean`).

### What counts as out of reach

| Copy | Survives a stolen domain admin | Watch for |
|---|---|---|
| A share or NAS joined to the domain | No | It's the copy ransomware finds first |
| Disks or tapes, rotated and unplugged | Yes | Never have all of them connected at once (fact `bak-offline`) |
| Object storage locked for a fixed time | Yes, if its cloud account isn't yours to delete | Test the lock; the bill until it ends |
| A backup vendor's cloud with delayed deletion | Yes | Who can shorten the delay, and by what check |
| Snapshots on the same storage | No | Good for a mistake, not for an attack |

Two copies in one cloud service are one copy for this purpose (fact `bak-onecloud`).

### What to back up

| System | What | Mind |
|---|---|---|
| File servers | Data, share and NTFS permissions | Restore to a new place, then compare |
| Active Directory | System state and one full server backup, from two domain controllers, daily | Useless after 180 days (fact `bak-tombstone`); keep the restore-mode password as long as the backups (fact `bak-dsrm`) |
| SQL Server | Every database, with `master`, `msdb` and `model`; log backups in the full recovery model. **If a database or backup is encrypted, the certificate and its private key,** kept apart | The simple model loses everything since the last backup (fact `bak-sql-simple`). Without the key an encrypted one can't be opened on another server (fact `bak-sql-tde`) |
| Virtual machines | Whole machines, application-aware | A crash-consistent copy may not hold a usable database |
| Microsoft 365 | Mail, OneDrive, SharePoint and Teams files | Below |
| Entra ID | Conditional Access policies, groups, app registrations | Below |
| Devices | Firewall, switch and Wi-Fi settings; the licenses and keys to rebuild | Export after each change |
| The backup system | Its settings, catalog and encryption key | Keep the key on paper, away from the server |

- **Microsoft 365 Backup** costs $0.15 per GiB of protected content a month at list, so 3 TiB is
  about $460 (fact `bak-m365-price`). Its copies can't be altered, but they can be deleted, with 90
  days to change your mind, and they stay inside Microsoft 365 (fact `bak-m365`). It answers a mass
  deletion fast. It doesn't answer losing the tenant: for that, keep a copy elsewhere.
- **Entra ID keeps daily backups for up to seven days** with a P1 or P2 license, and no
  administrator can delete them. An object deleted for good can't come back from them (fact
  `bak-entra`). Export the policies as well.
- **Synced users come back from Active Directory,** not from Entra ID.

### Testing a restore

| How often | What | Passes when |
|---|---|---|
| Daily | Read the job report and the last copy's age | Nothing missing |
| Monthly | One file, one mailbox item, picked by someone else | It opens, and it's the right version |
| Quarterly | The main database, to another server | `DBCC CHECKDB` is clean, a person finds yesterday's orders, and it met the agreed time |
| Yearly | A domain controller and one whole server, on an isolated network | People can sign in and work |
| Yearly | A talk through a ransomware day, using only the paper | Every number answers |

The frequencies above yearly are this repository's practice. Write down the date, how long each took
and who did it.

For SQL Server, `RESTORE VERIFYONLY` checks that a file can be read, and doesn't check the data
inside (fact `bak-sql-verify`). A test is a real restore under another name:

```sql
-- On a test server. See the logical names first; they go in the MOVE clauses.
RESTORE FILELISTONLY FROM DISK = N'D:\restore\orders.bak';

RESTORE DATABASE orders_restore_test
FROM DISK = N'D:\restore\orders.bak'
WITH MOVE N'orders' TO N'D:\test\orders_restore_test.mdf',
     MOVE N'orders_log' TO N'D:\test\orders_restore_test.ldf',
     RECOVERY;

DBCC CHECKDB (N'orders_restore_test') WITH NO_INFOMSGS;
```

Leave out `REPLACE`: without it, the restore refuses to overwrite another database. Restore only
files you made; a backup file from a stranger can carry harm.

### The first day of ransomware

1. **Isolate.** Unplug the affected machines from the network, Wi-Fi too. If several are hit, take
   the network down at the switch (fact `bak-isolate`). Defender's own isolation ends by itself
   after seven days (fact `epr-seven`).
2. **Leave them powered on if they're off the network.** Turning one off destroys what was in
   memory, so do it only where you can't disconnect it.
3. **Disconnect the backups,** and check from a clean machine that the unreachable copy is whole.
4. **Move to phones.** Assume the attacker reads your mail and chat (fact `bak-isolate`).
5. **Call from the paper list:** the insurer first if the policy names responders, then an incident
   response firm, a lawyer, and the authorities: in the US the FBI, with CISA for help; in the UK
   the police and the NCSC.
6. **Lock out the accounts the attacker used,** and administrators, from a clean machine. Check that
   you won't lock yourself out of the recovery systems.
7. **Keep evidence:** an image and memory capture of a few affected machines, and the logs, before
   anything is wiped.
8. **Decide the order of recovery** by what the business needs: sign-in and DNS, then the system
   that takes orders, then the rest.
9. **Rebuild clean, scan the backup, then restore onto a clean network** (fact `bak-clean`). Pick a
   point before the attacker arrived, which can be weeks before the encryption.
10. **Reset every password again once it's clean,** service accounts and `krbtgt` (twice, by
    `people-leaving`) included, and find how they got in before reconnecting.

NCSC resets credentials early; CISA does it after the environment is clean. Do both: the early one
slows the attacker, and the late one catches what they took meanwhile. Paying doesn't guarantee your
data (fact `bak-pay`), and whether it's lawful depends on who gets the money: ask the lawyer.

**On paper, in two places:** the plan, the network diagram, phone numbers for staff, insurer,
responders and vendors, the policy number, where the copies are, the backup's encryption key, and
the restore-mode password, the last two sealed.

## Mistakes

- **The backup server in the domain, opened by the everyday admin account.** One password
  takes both.
- **Every rotated disk plugged in at once** (fact `bak-offline`).
- **Counting sync or a recycle bin as a backup.** Both pass on a deletion.
- **Restoring over the live system to test it.** Restore beside it, under another name.
- **The plan kept on the file server** that is now encrypted.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No copy out of reach | Could a domain or tenant administrator delete every copy? | `BLOCKER` | One disconnected or locked copy |
| Shared credentials | The backup console opens with a domain or everyday account | `BLOCKER` | Its own accounts, with MFA |
| Never restored | No dated restore in the past year for a kind of backup | `BLOCKER` | Restore it this week |
| Quiet jobs | No alert when a job doesn't run | `GAP` | Alert on age, not only on failure |
| Old AD backups | The newest is past 90 days | `BLOCKER` | Back up daily |
| No agreed targets | Nobody can say how long orders may be down | `GAP` | Ask, write, time a restore |
| Paper plan | Missing, or its numbers are a year old | `GAP` | Print it, call one number |

## Why

- **The reason:** ransomware goes for the backups first, because a company that can restore doesn't
  have to pay. In a survey Sophos paid for, 94% of organizations hit said the attackers tried, and
  57% of the attempts worked (fact `bak-sophos`). That's a vendor's survey: read it as direction.
- **What others do:** one backup to a NAS in the domain, watched by email, never restored.
- **When to choose differently:** data you can rebuild from elsewhere needs a tested rebuild, not a
  backup. A company wholly in the cloud skips Active Directory and still needs a copy elsewhere.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `bak-321` | 3-2-1 doesn't ask for an offline copy | [NCSC, 2019](https://www.ncsc.gov.uk/blog-post/offline-backups-in-an-online-world) | "it does not require any backup location to be offline" | 2026-12-26 | 2027-12-26 |
| `bak-offline` | Never all connected at once | [NCSC, 2019](https://www.ncsc.gov.uk/blog-post/offline-backups-in-an-online-world) | "never having all backups connected" | 2026-12-26 | 2027-12-26 |
| `bak-separate` | Separate accounts for backups | [NCSC principles](https://www.ncsc.gov.uk/collection/ransomware-resistant-backups/principles-for-ransomware-resistant-on-premises-backups) | "separate from those used to administer the rest of your network" | 2026-12-26 | 2027-12-26 |
| `bak-time` | Keep by time | [NCSC principles](https://www.ncsc.gov.uk/collection/ransomware-resistant-backups/principles-for-ransomware-resistant-on-premises-backups) | "a fixed time period, rather than a fixed number of backups" | 2026-12-26 | 2027-12-26 |
| `bak-onecloud` | One cloud service is one place | [NCSC, malware](https://www.ncsc.gov.uk/guidance/mitigating-malware-and-ransomware-attacks) | "nor should you rely on multiple copies in a single cloud service" | 2026-12-26 | 2027-12-26 |
| `bak-clean` | Restore clean data to clean machines | [NCSC, malware](https://www.ncsc.gov.uk/guidance/mitigating-malware-and-ransomware-attacks) | "Ensure that backups are only connected to known clean devices" and "Scan backups for malware before you restore files." | 2026-12-26 | 2027-12-26 |
| `bak-pay` | Paying guarantees nothing | [NCSC, sole traders](https://www.ncsc.gov.uk/section/respond-recover/sole-ransomware-attack) | "there is no guarantee that you will get access to your data or computer" | 2026-12-26 | 2027-12-26 |
| `bak-isolate` | Isolate, at the switch if several are hit; talk by phone | [CISA guide](https://www.cisa.gov/stopransomware/ransomware-guide) | Checked by hand, 2026-12-26: “take the network offline at the switch level” and “use out-of-band communication methods such as phone calls” | 2026-12-26 | 2027-12-26 |
| `bak-paper` | A paper copy of the plan | [CISA guide](https://www.cisa.gov/stopransomware/ransomware-guide) | Checked by hand, 2026-12-26: “Ensure a hard copy of the plan and an offline version is available.” | 2026-12-26 | 2027-12-26 |
| `bak-annual` | NIST's example: test yearly | [CSF 2.0 examples](https://csrc.nist.gov/extensions/nudp/services/json/csf/download?olirids=all) | Checked by hand, 2026-12-26: “Test backups and restores for all types of data sources at least annually” | 2026-12-26 | 2027-12-26 |
| `bak-sophos` | A vendor-paid survey of 2,974 people, early 2024 | [Sophos](https://www.sophos.com/en-us/blog/the-impact-of-compromised-backups-on-ransomware-outcomes) | Checked by hand, 2026-12-26: “94% of organizations hit by ransomware in the past year” and “57% of backup compromise attempts were successful” | 2026-12-26 | 2027-12-26 |
| `bak-m365` | Append-only, deletable, 90 days' grace, inside Microsoft 365 | [Microsoft 365 Backup](https://learn.microsoft.com/en-us/microsoft-365/backup/backup-overview) | "Deletion of the backups isn't blocked" and "a fixed 90-day existing backup recovery" and "Data never leaves the Microsoft 365 data trust boundary" | 2026-12-26 | 2027-04-26 |
| `bak-m365-price` | List price | [Pricing](https://learn.microsoft.com/en-us/microsoft-365/backup/backup-pricing) | "The list price is $0.15/GiB/month of protected content." | 2026-12-26 | 2027-04-26 |
| `bak-entra` | Seven days, undeletable, no hard-deleted objects | [Entra backup](https://learn.microsoft.com/en-us/entra/backup/overview) | "retains up to seven days of backup history" and "can turn off, delete, or modify Standard plan backups" and "doesn't support the recovery or re-creation of hard-deleted objects" | 2026-12-26 | 2027-04-26 |
| `bak-tombstone` | AD backups age out | [Restore a virtual DC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/virtual-dc/restore-virtualized-domain-controller) | "The default tombstone lifetime is 180 days." and "at least every 90 days" | 2026-12-26 | 2027-12-26 |
| `bak-dsrm` | Keep old restore-mode passwords | [AD forest recovery](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-determine-how-to-recover) | "DSRM password history in a safe place for as long as the backups are valid" | 2026-12-26 | 2027-12-26 |
| `bak-sql-test` | Test every kind of SQL Server backup | [Back up and restore](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases) | "You must test restoring every type of backup that you intend to use." | 2026-12-26 | 2027-12-26 |
| `bak-sql-verify` | VERIFYONLY isn't a test | [VERIFYONLY](https://learn.microsoft.com/en-us/sql/t-sql/statements/restore-statements-verifyonly-transact-sql) | "does not attempt to verify the structure of the data" | 2026-12-26 | 2027-12-26 |
| `bak-sql-tde` | An encrypted database needs its certificate and key | [TDE](https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption) | "you must have backups of both the certificate and the private key" | 2026-12-28 | 2027-12-28 |
| `bak-sql-simple` | The simple model | [Recovery models](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/recovery-models-sql-server) | "Changes since the most recent backup aren't protected." | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [NCSC](https://www.ncsc.gov.uk/) | Backup principles, the first day | Open Government Licence v3.0: quoted with attribution |
| [CISA](https://www.cisa.gov/stopransomware/ransomware-guide), [NIST CSF 2.0](https://www.nist.gov/cyberframework) | The first day, yearly tests | US government works: short quotes |
| [Microsoft Learn](https://learn.microsoft.com/en-us/) | AD, SQL Server, Microsoft 365, Entra ID | CC BY 4.0 where stated: short quotes, attributed |
| [Sophos](https://www.sophos.com/) | One vendor-paid survey | Copyright Sophos: short quotes |
