# Cloud

Read this for setting up or reviewing an AWS, Azure or Google Cloud account: signing in without
long-lived keys, what each cloud logs by default and what it doesn't, encryption defaults,
budgets that don't stop spending, the vendors' baselines and the CIS Foundations Benchmarks,
and what a small team turns on first.

Writing the account's resources as code, and keeping that code's state safe, is
`infrastructure-as-code`; clusters on EKS, AKS or GKE are `kubernetes`. Signing in from GitHub
Actions with OIDC is `git-workflows`' `ci-cd`. Reading the logs once they're kept is
`log-analysis`; firewalls and VPNs are `networking-security`; secrets in application code are
`security`'s `secure-coding`.

## Rules

1. **No long-lived keys.** People sign in through a federated identity provider with MFA;
   workloads use roles, managed identities or workload identity federation (facts
   `cloud-aws-iam`, `cloud-azure-wif`, `cloud-gcp-wif`).
2. **Keep the audit log beyond its default, and turn on what's off:** a CloudTrail trail, Google
   Cloud's Data Access logs for services that hold data, and an Azure diagnostic setting (facts
   `cloud-aws-trail`, `cloud-gcp-audit`, `cloud-azure-activity`).
3. **Send those logs to an account or project the workloads' administrators can't change,** so
   one stolen administrator can't erase the record.
4. **Encryption at rest is on by default; decide who holds the key and who can read the data**
   (facts `cloud-s3-sse`, `cloud-azure-sse`, `cloud-gcp-encryption`).
5. **A budget warns; it doesn't stop spending.** Set a recurring budget with forecast alerts in
   every account, and add an action or a cap where a runaway bill would hurt (facts
   `cloud-azure-budget`, `cloud-gcp-budget`, `cloud-aws-budget-actions`).
6. **Measure against the vendor's own baseline first, then CIS,** and check which CIS version
   your tool checks (facts `cloud-aws-fsbp`, `cloud-mcsb`, `cloud-securityhub-cis`).

### Identity

| Cloud | People | Workloads in the cloud | Workloads outside it |
|---|---|---|---|
| AWS | Federation or IAM Identity Center, MFA (fact `cloud-aws-iam`) | IAM roles on the instance, task or function | OIDC federation to a role |
| Azure | Entra ID with MFA | Managed identities | Workload identity federation (fact `cloud-azure-wif`) |
| Google Cloud | Cloud Identity or a federated provider | An attached service account | Workload Identity Federation (fact `cloud-gcp-wif`) |

- **Google Cloud organizations created on or after 2024-05-03 block service account key
  creation** by default (fact `cloud-gcp-nokeys`). Lift it for one project at most, with a reason.
- **The root user and global administrators** get MFA, no access keys, and two named
  break-glass accounts whose use alerts someone.

### What's logged by default

| Cloud | On by default | Off, or short | Keep it with |
|---|---|---|---|
| AWS | CloudTrail event history: 90 days of management events (fact `cloud-aws-trail`) | Data events; anything older than 90 days | A trail, or an event data store |
| Google Cloud | Admin Activity audit logs, always | Data Access audit logs, except BigQuery's (fact `cloud-gcp-audit`) | The audit configuration, and a sink |
| Azure | The activity log, kept 90 days (fact `cloud-azure-activity`) | Anything past 90 days | A diagnostic setting to a workspace or storage account |

Read-only checks of what's kept now:

```bash
# AWS: a trail beyond the 90-day history, and any long-lived keys on a user
aws cloudtrail describe-trails --query 'trailList[].[Name,IsMultiRegionTrail]' --output table
aws iam list-access-keys --user-name deploy
# Google Cloud: which services write Data Access logs
gcloud projects get-iam-policy example-project --format='json(auditConfigs)'
# Azure: where the subscription's activity log goes
az monitor diagnostic-settings subscription list
```

### Encryption at rest

S3 encrypts every new object from 2023-01-05 (fact `cloud-s3-sse`), Azure Storage encryption can't
be turned off (fact `cloud-azure-sse`), and Google encrypts content at rest unasked (fact
`cloud-gcp-encryption`). The default guards against a stolen disk, not a reader with permission:
policies and roles decide who reads. Use a customer-managed key where a rule requires one, or to
revoke access by disabling the key.

### Budgets

| Cloud | What a budget does | What stops spending |
|---|---|---|
| AWS | Alerts on actual or forecast cost; AWS recommends a recurring budget (fact `cloud-aws-budget`) | A budget action: an IAM policy or SCP, or stopping EC2 and RDS instances (fact `cloud-aws-budget-actions`) |
| Azure | Evaluated every 24 hours; "Resources aren't affected" (fact `cloud-azure-budget`) | An action group the budget calls, with automation you write |
| Google Cloud | An alerts-only budget doesn't cap spending (fact `cloud-gcp-budget`) | A spend cap budget on a project, where the service supports one |

Alerts go to a shared inbox, never one person's mail.

### Baselines

| Cloud | The vendor's baseline | CIS Foundations, newest |
|---|---|---|
| AWS | Foundational Security Best Practices, in Security Hub CSPM (fact `cloud-aws-fsbp`) | 7.1.0 (fact `cloud-cis-aws`); Security Hub CSPM checks up to 5.0.0 (fact `cloud-securityhub-cis`) |
| Azure | Microsoft cloud security benchmark, on by default in Defender for Cloud (fact `cloud-defender-default`); v1's service baselines, v2 in preview (fact `cloud-mcsb`) | 7.0.0 (fact `cloud-cis-azure`) |
| Google Cloud | The enterprise foundations blueprint, formerly the security foundations blueprint (fact `cloud-gcp-blueprint`) | 5.0.1 (fact `cloud-cis-gcp`) |

CIS publishes its benchmark PDFs under CC BY-NC-SA 4.0 (fact `cloud-cis-license`): link to a
benchmark and describe it in your own words, but don't copy its controls into a repository,
a policy or a skill.

### What a small team turns on first

1. MFA for every person; federated sign-in; access keys and key files deleted.
2. A year of audit log in a separate account or project.
3. A recurring budget with forecast alerts in every account, to a shared inbox.
4. The vendor's baseline: FSBP, MCSB, and Google's blueprint for an organization's layout.
5. Production in its own account, subscription or project.

## Mistakes

- **An access key in CI, a laptop's profile or a container image.** It works from anywhere until
  someone rotates it. Use a role, a managed identity or federation.
- **Trusting CloudTrail's event history as the audit trail.** It holds 90 days of management
  events and no data events. Create a trail.
- **Assuming Google Cloud logs who read the data.** Data Access logs are off except for
  BigQuery. Turn them on for the services that hold it.
- **"The budget will stop it."** No cloud's ordinary budget stops spending.
- **Reporting "CIS compliant" from Security Hub CSPM** as the newest benchmark. It checks up to
  5.0.0.
- **Calling MCSB v2 the baseline in force.** Its service baselines aren't published yet.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Long-lived keys | Access keys on IAM users; service account keys; client secrets on app registrations | `GAP`; `BLOCKER` for a key in a repository or image | Roles, managed identities or federation, then revoke the key (rule 1) |
| Privileged accounts without MFA | Root user, global administrators, organization administrators | `BLOCKER` | MFA and break-glass accounts (rule 1) |
| Audit log only at its default | No trail; Data Access logs off; no activity log diagnostic setting | `GAP` | Turn each on, kept a year (rule 2) |
| Logs deletable by workload admins | The trail's bucket or sink in the workload's account | `GAP` | A separate account or project (rule 3) |
| No budget, or one that alerts nobody | Budgets per account; who receives them | `GAP` | A recurring budget with forecast alerts to a shared inbox (rule 5) |
| A baseline claimed but not measured | "CIS compliant" with no tool output, or the tool's CIS version unknown | `DRIFT` | Run the vendor's standard and name its version (rule 6) |

## Why

### No long-lived keys

- **The reason:** a stored key works from anywhere until rotated. All three vendors steer
  workloads to temporary credentials, and Google blocks keys in new organizations (fact
  `cloud-gcp-nokeys`).
- **What it costs:** a trust, with its subject conditions, for each outside system.
- **When to choose differently:** a system that can't present a token. Give its key one narrow
  role, an owner and a rotation date.

### Keep the audit log

- **The reason:** the defaults keep 90 days of changes and, on Google Cloud, no data reads
  (rule 2's facts). Incidents are often found months later.
- **What it costs:** storage; Data Access logs can be large, so turn them on per service.

### Budgets don't stop spending

- **The reason:** the vendors say an ordinary budget only alerts; stopping needs an action or
  a cap you set up, and a one-off budget stops alerting when it ends (fact `cloud-aws-budget`).
- **When to choose differently:** an action that stops instances can take production down.
  Alert on production and stop only sandboxes.

### The vendor's baseline before CIS

- **The reason:** the vendor's baseline runs in its own tool and tracks its services. CIS moves
  ahead of the tools that check it (facts `cloud-securityhub-cis`, `cloud-cis-aws`), so name
  the version measured.
- **What others do:** auditors often ask for CIS by name: map the vendor's findings to it.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked
2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cloud-aws-iam` | AWS workloads use roles | [IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) | "Require workloads to use temporary credentials with IAM roles to access AWS" | 2026-12-03 | 2027-06-03 |
| `cloud-azure-wif` | Entra federation needs no secrets | [Workload identity federation](https://learn.microsoft.com/en-us/entra/workload-id/workload-identity-federation) | "without managing secrets" | 2026-12-03 | 2027-06-03 |
| `cloud-gcp-wif` | Google federation replaces keys | [Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation) | "eliminates the maintenance and security burden associated with service account keys" | 2026-12-03 | 2027-06-03 |
| `cloud-gcp-nokeys` | New organizations block key creation | [Secure by default](https://docs.cloud.google.com/resource-manager/docs/secure-by-default-organizations) | "enforced for all organizations created on or after May 3, 2024" | 2026-12-03 | 2027-06-03 |
| `cloud-aws-trail` | Event history: 90 days, no data events | [Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) | "The event history is limited to the past 90 days of events." and "It does not show data events" | 2026-12-03 | 2027-06-03 |
| `cloud-gcp-audit` | Data Access logs are off by default | [Audit logging](https://docs.cloud.google.com/resource-manager/docs/audit-logging) | "Data Access audit logs are disabled by default and aren't written unless explicitly enabled" | 2026-12-03 | 2027-06-03 |
| `cloud-azure-activity` | Azure keeps the activity log 90 days | [Activity log](https://learn.microsoft.com/azure/azure-monitor/fundamentals/activity-log) | "Azure retains activity log events for 90 days and then deletes them." | 2026-12-03 | 2027-06-03 |
| `cloud-s3-sse` | S3 encrypts new uploads from 2023-01-05 | [S3 encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html) | "Starting January 5, 2023, all new object uploads" | 2026-12-03 | 2027-12-03 |
| `cloud-azure-sse` | Azure Storage encryption is always on | [Storage encryption](https://learn.microsoft.com/en-us/azure/storage/common/storage-service-encryption) | "You can't disable Azure Storage encryption." | 2026-12-03 | 2027-12-03 |
| `cloud-gcp-encryption` | Google encrypts content at rest | [Default encryption](https://docs.cloud.google.com/docs/security/encryption/default-encryption) | "Google encrypts all customer content stored at rest" | 2026-12-03 | 2027-12-03 |
| `cloud-aws-budget` | AWS recommends recurring budgets | [Budgets best practices](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-best-practices.html) | "we recommend setting your budget on a recurring basis" | 2026-12-03 | 2027-06-03 |
| `cloud-aws-budget-actions` | Budget actions apply policies | [Budget actions](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html) | "applying an IAM policy or a service control policy (SCP)" | 2026-12-03 | 2027-06-03 |
| `cloud-azure-budget` | An Azure budget doesn't stop consumption | [Budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets) | "Resources aren't affected, and your consumption isn't stopped." | 2026-12-03 | 2027-06-03 |
| `cloud-gcp-budget` | Alerts-only budgets don't cap | [Budgets](https://docs.cloud.google.com/billing/docs/how-to/budgets) | "Setting an alerts-only budget doesn't automatically cap" | 2026-12-03 | 2027-06-03 |
| `cloud-aws-fsbp` | FSBP checks AWS's practices | [FSBP standard](https://docs.aws.amazon.com/securityhub/latest/userguide/fsbp-standard.html) | "detect when AWS accounts and resources deviate from security best practices" | 2026-12-03 | 2027-06-03 |
| `cloud-securityhub-cis` | Security Hub CSPM checks CIS AWS up to 5.0.0 | [CIS in Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/cis-aws-foundations-benchmark.html) | "supports CIS AWS Foundations Benchmark versions 5.0.0, 3.0.0, 1.4.0, and 1.2.0" | 2026-12-03 | 2027-03-03 |
| `cloud-defender-default` | Defender for Cloud turns MCSB on by default | [Compliance standards](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance-standards) | "when you enable Defender for Cloud, the following standards are enabled" | 2026-12-03 | 2027-06-03 |
| `cloud-mcsb` | MCSB v2 is in preview, without baselines | [MCSB introduction](https://learn.microsoft.com/en-us/security/benchmark/azure/introduction) | "While baselines for MCSB v2 (preview) aren't yet available" | 2026-12-03 | 2027-03-03 |
| `cloud-gcp-blueprint` | Google's blueprint was renamed | [Blueprint](https://docs.cloud.google.com/architecture/blueprints/security-foundations) | "(formerly known as the security foundations blueprint)" | 2026-12-03 | 2027-06-03 |
| `cloud-cis-aws` | CIS AWS Foundations is at 7.1.0 | [CIS AWS](https://www.cisecurity.org/benchmark/amazon_web_services) | "Amazon Web Services Foundations (7.1.0)" | 2026-12-03 | 2027-03-03 |
| `cloud-cis-azure` | CIS Azure Foundations is at 7.0.0 | [CIS Azure](https://www.cisecurity.org/benchmark/azure) | "Microsoft Azure Foundations (7.0.0)" | 2026-12-03 | 2027-03-03 |
| `cloud-cis-gcp` | CIS Google Cloud is at 5.0.1 | [CIS Google Cloud](https://www.cisecurity.org/benchmark/google_cloud_computing_platform) | "Google Cloud Platform Foundation (5.0.1)" | 2026-12-03 | 2027-03-03 |
| `cloud-cis-license` | CIS Benchmark PDFs are CC BY-NC-SA 4.0 | [CIS terms](https://www.cisecurity.org/terms-of-use-for-non-member-cis-products) | "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International Public License" | 2026-12-03 | 2027-12-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| AWS, Microsoft Learn and Google Cloud documentation | Identity, logs, encryption, budgets, baselines | Short quotes, facts in our own words |
| [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) | Version numbers and the license only | CC BY-NC-SA 4.0 for the PDFs: linked, never adapted |
| Research R15b | Leads, each checked again at its source | Our own |
