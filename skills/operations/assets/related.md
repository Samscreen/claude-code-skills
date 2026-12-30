# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `windows-admin` **With:** `backup-and-recovery`: backing up and restoring a domain controller;
  `log-analysis`: Windows event logs: finding the fault, then fixing it; `powershell-scripts`
  (coding): scripts that change Windows servers and accounts. **See:** `cryptography` (security),
  `endpoint-protection-and-response`, `internal-tools-on-windows`, `microsoft-365-admin`,
  `mixed-windows-linux`, `networking-security`, `people-leaving`, `powershell-security` (coding),
  `shop-floor-network`. **Leads to:** `active-directory-security`, `windows-server-upgrades`.
- `active-directory-security` **First:** `windows-admin`: admin tiers, Group Policy and supported
  server versions. **With:** `internal-tools-on-windows`: service accounts and Windows sign-in for
  an in-house tool; `windows-server-upgrades`: sign-in defaults that change with a new domain
  controller. **See:** `endpoint-protection-and-response`, `log-analysis`, `microsoft-365-admin`,
  `mixed-windows-linux`, `people-leaving`, `shop-floor-network`, `sign-in-and-recovery` (security).
- `windows-server-upgrades` **First:** `windows-admin`: supported versions, roles and running a
  domain. **With:** `active-directory-security`: sign-in defaults that change with a new domain
  controller; `backup-and-recovery`: a tested way back before an upgrade begins.
- `microsoft-365-admin` **With:** `email-authentication`: tenant settings that send, forward or
  block mail; `endpoint-protection-and-response`: Intune, BitLocker keys and stolen sessions;
  `payment-fraud-and-insurance`: hijacked mailboxes and hidden forwarding rules; `people-leaving`:
  closing an account and handing over its mailbox. **See:** `active-directory-security`,
  `backup-and-recovery`, `business-phones`, `cloud`, `microsoft-365-automation` (business-apps),
  `sign-in-and-recovery` (security), `windows-admin`.
- `internal-tools-on-windows` **With:** `active-directory-security`: service accounts and Windows
  sign-in for an in-house tool; `careful-rollout` (git-workflows): updating an in-house tool and
  going back safely; `python-web-apps` (coding): writing an in-house web app and running it on
  Windows. **See:** `backup-and-recovery`, `email-authentication`, `load-testing` (testing),
  `log-analysis`, `machine-data`, `reporting-copy` (data), `wall-displays` (user-experience),
  `windows-admin`.
- `email-authentication` **With:** `microsoft-365-admin`: tenant settings that send, forward or
  block mail; `payment-fraud-and-insurance`: forged mail that asks for money. **See:**
  `endpoint-protection-and-response`, `internal-tools-on-windows`, `microsoft-365-automation`
  (business-apps).
- `payment-fraud-and-insurance` **With:** `email-authentication`: forged mail that asks for money;
  `microsoft-365-admin`: hijacked mailboxes and hidden forwarding rules. **See:**
  `backup-and-recovery`, `endpoint-protection-and-response`, `people-leaving`, `staying-up`.
- `endpoint-protection-and-response` **With:** `backup-and-recovery`: the first hours when infection
  may be ransomware; `log-analysis`: finding out what happened on an infected PC;
  `microsoft-365-admin`: Intune, BitLocker keys and stolen sessions. **See:**
  `active-directory-security`, `email-authentication`, `linux`, `mixed-windows-linux`,
  `payment-fraud-and-insurance`, `people-leaving`, `shop-floor-network`, `windows-admin`.
- `people-leaving` **With:** `microsoft-365-admin`: closing an account and handing over its mailbox;
  `microsoft-365-automation` (business-apps): flows that stop when their owner's account does.
  **See:** `active-directory-security`, `backup-and-recovery`, `endpoint-protection-and-response`,
  `leaked-data` (git-workflows), `payment-fraud-and-insurance`, `windows-admin`.
- `backup-and-recovery` **With:** `endpoint-protection-and-response`: the first hours when infection
  may be ransomware; `staying-up`: working through an outage, then restoring; `windows-admin`:
  backing up and restoring a domain controller; `windows-server-upgrades`: a tested way back before
  an upgrade begins. **See:** `computer-hardware` (computer-science), `distributed-systems`
  (computer-science), `internal-tools-on-windows`, `linux`, `microsoft-365-admin`,
  `payment-fraud-and-insurance`, `people-leaving`, `reporting-copy` (data), `shop-floor-network`.
- `linux` **With:** `log-analysis`: the journal: finding the fault, then fixing it. **See:**
  `backup-and-recovery`, `docker-containers`, `endpoint-protection-and-response`, `kubernetes`,
  `linux-app-shipping` (coding), `linux-gaming` (linux-gaming), `machine-data`,
  `mixed-windows-linux`, `networking-security`, `operating-systems` (computer-science),
  `optical-drives` (optical-discs), `windows-and-linux` (coding).
- `mixed-windows-linux` **See:** `active-directory-security`, `endpoint-protection-and-response`,
  `linux-gaming` (linux-gaming), `linux`, `windows-admin`, `windows-and-linux` (coding).
- `docker-containers` **With:** `networking-security`: published ports that slip past the host's
  firewall. **See:** `bash-coding` (coding), `ci-cd` (git-workflows), `ci-workflows`
  (git-workflows), `linux`, `log-analysis`, `operating-systems` (computer-science). **Leads to:**
  `kubernetes`.
- `networking-security` **With:** `docker-containers`: published ports that slip past the host's
  firewall. **See:** `business-phones`, `cloud`, `cryptography` (security), `linux`, `log-analysis`,
  `outbound-requests` (security), `staying-up`, `windows-admin`. **Leads to:** `shop-floor-network`.
- `shop-floor-network` **First:** `networking-security`: segmentation, default-deny firewalls and
  VPNs. **With:** `machine-data`: reaching machines without exposing them. **See:**
  `active-directory-security`, `backup-and-recovery`, `business-phones`, `cad-to-cut`
  (manufacturing), `digital-and-embedded-systems` (computer-science),
  `endpoint-protection-and-response`, `plc-and-machine-networks`
  (mechanical-and-electrical-engineering), `staying-up`, `windows-admin`.
- `machine-data` **With:** `shop-floor-network`: reaching machines without exposing them;
  `uptime-and-downtime` (process-improvement): turning run and stop signals into honest uptime.
  **See:** `digital-and-embedded-systems` (computer-science), `internal-tools-on-windows`, `linux`,
  `machine-upkeep` (manufacturing), `work-methods-and-layout` (manufacturing).
- `staying-up` **With:** `backup-and-recovery`: working through an outage, then restoring;
  `business-phones`: calls and alarm lines when power or internet fails. **See:**
  `computer-hardware` (computer-science), `distributed-systems` (computer-science),
  `electromagnetism-and-power` (mechanical-and-electrical-engineering), `networking-security`,
  `payment-fraud-and-insurance`, `python-web-apps` (coding), `shop-floor-network`.
- `business-phones` **With:** `staying-up`: calls and alarm lines when power or internet fails.
  **See:** `microsoft-365-admin`, `networking-security`, `shop-floor-network`.
- `log-analysis` **With:** `crash-reporting` (user-experience): opening a dump and reading its
  stack; `endpoint-protection-and-response`: finding out what happened on an infected PC; `linux`:
  the journal: finding the fault, then fixing it; `windows-admin`: Windows event logs: finding the
  fault, then fixing it. **See:** `active-directory-security`, `cloud`, `docker-containers`,
  `internal-tools-on-windows`, `linux-gaming` (linux-gaming), `logging-and-observability` (coding),
  `networking-security`.
- `cloud` **See:** `ci-cd` (git-workflows), `kubernetes`, `log-analysis`, `microsoft-365-admin`,
  `networking-security`, `outbound-requests` (security). **Leads to:** `infrastructure-as-code`.
- `infrastructure-as-code` **First:** `cloud`: the account's identity, logs and budgets the code
  sets up. **With:** `ci-cd` (git-workflows): running plan and apply from CI without stored keys.
  **See:** `action-pinning` (git-workflows), `kubernetes`, `supply-chain-security` (security).
- `kubernetes` **First:** `docker-containers`: images, users and digests that a Pod runs. **See:**
  `ci-cd` (git-workflows), `cloud`, `infrastructure-as-code`, `linux`.
