---
name: operations
description: "Windows Server, Active Directory, Microsoft 365, email, fraud, break-ins, web tools, shop machines, outages, 911, Linux, dual boot, Docker, Kubernetes, AWS, Azure, Terraform, networks, backups, leavers, logs. Read it before a question on any."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Operations

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How to run, troubleshoot and harden the systems code runs on: Windows Server and Active Directory,
Linux hosts, containers and Kubernetes, cloud accounts and the Terraform or OpenTofu that builds
them, and the networks between them. It also covers what a small company's IT is asked for: email
that can't be faked, payment fraud and cyber insurance, protecting PCs and the first hours of a
break-in, a web tool kept running on one PC, the old Windows computers inside shop machines, working
through an outage, and the phones and 911. Scripting itself is `coding`'s `powershell-scripts` and
`bash-coding`, with their security modules; deploying from CI is `git-workflows`' `ci-cd`;
application security is `security`. Reading logs and crash dumps is `log-analysis`, here; what a
program should log is `coding`'s `logging-and-observability`. Bicep, Pulumi and the AWS CDK aren't
covered yet.

## What applies to every module

These summarize the modules; each module holds the commands, the checks and the reasons, so
read the one that fits before answering.

1. **Look before you change.** Read-only commands first: what changed, the logs, then the
   resources.
2. **Every change can be undone or was rehearsed:** a backup, a dry run, `-WhatIf`, a test
   command such as `sshd -t`, and a second session open before touching remote access.
3. **Run supported versions,** and plan each one's end of support a year ahead.
4. **Deny by default and grant the least access,** for accounts, ports, containers and
   networks alike.
5. **Never switch a protection off to make something work:** SELinux, AppArmor, the firewall,
   SMB signing. Find what it blocks and allow that.
6. **A backup counts once it has been restored.**
7. **Say which system a command is for, and whose PC.** Windows and Linux differ, and so do a home
   PC and one a company manages, where a person may have no administrator rights and policy decides
   updates and what may run. A `sh` block runs on Windows in Git Bash or WSL; run `docker` in
   PowerShell, since Git Bash rewrites container paths.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`windows-admin`](references/windows-admin.md) | Windows Server and Active Directory: supported versions, tiered admin accounts, Protected Users, LAPS, Group Policy changes, DNS and DHCP, AD CS, file shares and SMB, updates, baselines, PowerShell Remoting and JEA |
| [`active-directory-security`](references/active-directory-security.md) | How computers and services sign in to a Windows domain: NTLM signing before May 2027, LDAP signing and channel binding, mapping certificates to accounts, AD CS templates, and gMSA or dMSA service accounts |
| [`windows-server-upgrades`](references/windows-server-upgrades.md) | Getting off Windows Server 2016 or older: in place, a new server or migration, which version jumps and roles are allowed, replacing domain controllers, and what Extended Security Updates cost |
| [`microsoft-365-admin`](references/microsoft-365-admin.md) | Microsoft 365 and Entra ID for a small company: the first settings and the license each needs, emergency accounts, security defaults or Conditional Access, the audit log, mail forwarding, app consent, sharing, Intune, BitLocker keys and LAPS |
| [`internal-tools-on-windows`](references/internal-tools-on-windows.md) | Keeping a small in-house web app running on a Windows machine: a service or IIS, Windows sign-in, HTTPS, health checks and alerts, updates and going back, SQLite backups, and the handover page |
| [`email-authentication`](references/email-authentication.md) | Mail that arrives and can't be faked: SPF, DKIM and DMARC, moving to reject, mail in junk or refused, scanners and apps that send, and moving DNS or mail host |
| [`payment-fraud-and-insurance`](references/payment-fraud-and-insurance.md) | Money sent to a thief and the first hour after, changed bank details, fake invoices, payroll diversion, what a bank can recall, and cyber insurance forms and claims |
| [`endpoint-protection-and-response`](references/endpoint-protection-and-response.md) | Company PCs: EDR and who watches it, Defender for Business, a list of PCs, patching what Windows Update misses, CISA's exploited list, attack surface reduction, Linux desktops, and the first hours after an infected PC, a stolen session or a lost laptop, with who must be told |
| [`people-leaving`](references/people-leaving.md) | When a person leaves: the order for disabling accounts across Active Directory and Entra ID, how long each step takes, what stays signed in, their mailbox, files and devices, and a leaver who was the administrator |
| [`backup-and-recovery`](references/backup-and-recovery.md) | Backups that restore: a copy out of an attacker's reach, what to back up in Microsoft 365, Active Directory and SQL Server, restore tests, recovery targets, and the first day of ransomware |
| [`linux`](references/linux.md) | Linux hosts across distributions: support windows, troubleshooting in order, systemd units and the journal, updates, SSH and sudo, SELinux and AppArmor, disk full, time sync, and backups |
| [`mixed-windows-linux`](references/mixed-windows-linux.md) | Windows 11 and Linux on one PC or side by side: choosing WSL, a virtual machine or dual boot, and what IT objects to; a clock that's hours off after switching; BitLocker's recovery key, the 2026 Secure Boot certificates, Fast Startup and NTFS; and sharing files, screens and printers |
| [`docker-containers`](references/docker-containers.md) | Dockerfiles, Compose files and images: multi-stage builds, pinned bases, no secrets in layers, non-root and read-only containers, health checks, registries, signing and scanning, and debugging |
| [`networking-security`](references/networking-security.md) | Networks for an office or home: default-deny firewalls applied safely, VLAN segmentation, IDS, WireGuard and other VPNs, WPA3 Wi-Fi, encrypted DNS, exposing services, and packet capture |
| [`shop-floor-network`](references/shop-floor-network.md) | Machine controllers and cutting-table PCs on old Windows: when each edition ends, their own network, getting programs to them without USB or SMBv1, vendor remote access, backups that restore, and 911 on shop phones |
| [`machine-data`](references/machine-data.md) | Getting run time, starts, faults and part counts off shop machines: MTConnect, OPC UA, Haas, Hypertherm, Siemens and Fanuc interfaces, or a sensor and who may fit it; a collector that records restarts and gaps, storing raw readings, and measuring machines, not people |
| [`staying-up`](references/staying-up.md) | Working through an outage: a paper sheet for each, a second internet line and what its failover really checks, UPS sizing and shutdown, generators, a cloud vendor that's down, testing the plan, and a customer's security questionnaire |
| [`business-phones`](references/business-phones.md) | Office and shop phones: who owes what under Kari's Law and RAY BAUM's Act, the location 911 receives, Teams phones, calls with no power or internet, a copper line being withdrawn, and moving a fire alarm, elevator, burglar alarm or fax line |
| [`log-analysis`](references/log-analysis.md) | Reading logs as evidence: Windows event logs and `.evtx` triage, crash dumps and blue screens, the systemd journal and kernel log, IIS, JSON and CSV logs, time zones and clock skew across hosts, and reporting findings |
| [`cloud`](references/cloud.md) | AWS, Azure and Google Cloud accounts: signing in without long-lived keys, what each logs by default and what it doesn't, encryption defaults, budgets that don't stop spending, the vendors' baselines and CIS Foundations, and what a small team turns on first |
| [`infrastructure-as-code`](references/infrastructure-as-code.md) | Terraform and OpenTofu: state as a secret, ephemeral values and write-only arguments, OpenTofu state encryption, remote state and locking, `terraform test` and `tofu test`, TFLint, Checkov, Trivy and Conftest pinned by digest, and the two licenses |
| [`kubernetes`](references/kubernetes.md) | Kubernetes clusters and workloads: supported versions and EKS, AKS and GKE support windows, Pod Security Standards, requests, limits and probes, NetworkPolicy, Secrets at rest, RBAC, images by digest, the Gateway API after ingress-nginx, Helm 4, and the CIS and NSA/CISA guides |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
