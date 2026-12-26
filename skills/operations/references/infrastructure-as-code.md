# Infrastructure as code

Read this for writing or reviewing Terraform or OpenTofu: what state holds and who can read it,
keeping secrets out of state, encrypting it, remote state and locking, `terraform test` and
`tofu test`, scanning with TFLint, Checkov, Trivy and Conftest, and choosing between the two
tools by license.

What the cloud account itself should look like, its identity, logs and budgets, is `cloud`;
manifests and Helm charts are `kubernetes`. Running a plan and apply from CI, with OIDC instead
of a stored key, is `git-workflows`' `ci-cd`, and pinning the actions that do it is
`action-pinning`. Vetting a dependency before adding it is `security`'s
`supply-chain-security`. Bicep, Pulumi and the AWS CDK aren't covered here yet.

## Rules

1. **Treat state as a secret.** It's plaintext by default, and `sensitive = true` only hides a
   value from the command line (facts `iac-tf-plaintext`, `iac-tofu-plaintext`).
2. **Keep secrets out of state:** ephemeral values and write-only arguments, where the provider
   offers them (facts `iac-tf-ephemeral`, `iac-tf-writeonly`, `iac-tofu-ephemeral`).
3. **Keep state remote, versioned, access-limited and locked** (fact `iac-s3-lockfile`).
4. **On OpenTofu, turn on state encryption, and enforce it** (facts `iac-tofu-encryption`,
   `iac-tofu-migrate`).
5. **Apply the plan that was reviewed:** `plan -out`, then apply that file, not a new plan.
6. **Test each module with `terraform test` or `tofu test`,** in an account built to be torn
   down (facts `iac-tf-test`, `iac-tofu-test`).
7. **Lint and scan every change, and pin each scanner by digest or hash** (fact
   `iac-trivy-compromise`).
8. **Pin providers and modules:** commit `.terraform.lock.hcl`, and give each module source an
   exact version.

### State

State records every attribute of every resource, so a database password set through a variable
sits in it in clear text. A backend for an S3 bucket, with versioning on the bucket:

```hcl
terraform {
  required_version = ">= 1.11"
  backend "s3" {
    bucket       = "example-tfstate"
    key          = "prod/network.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true
  }
}
```

- **Lock with `use_lockfile`;** DynamoDB locking is deprecated (fact `iac-s3-lockfile`).
- **Versioning on the bucket** lets you recover state that a bad apply or a delete broke.
- **Only the pipeline's role writes state;** people read it through the pipeline's output.
- **One state per environment and component,** so a mistake in one can't plan away another.
- **`force-unlock` only your own lock,** after checking that no run still holds it.

### Secrets out of state

An ephemeral value is never written to state or plan. A write-only argument takes one and keeps
nothing; bump its version to send a new value:

```hcl
ephemeral "random_password" "db" {
  length = 32
}

resource "aws_db_instance" "main" {
  # ...
  password_wo         = ephemeral.random_password.db.result
  password_wo_version = 1
}
```

Nobody can read that password again, so write it to a secret manager too, through that resource's own
write-only argument, in the same apply.

Terraform has ephemeral values from 1.10 and write-only arguments from 1.11 (facts
`iac-tf-ephemeral`, `iac-tf-writeonly`); OpenTofu has both from 1.11.0 (fact
`iac-tofu-ephemeral`). Where a provider has no write-only argument, create the secret in a
secret manager and pass the resource its name, not its value.

### Encrypting state

From 1.7, OpenTofu can encrypt state and plan files before they leave the machine; it's off
unless configured (fact `iac-tofu-encryption`). Keep the passphrase out of the code, in
`TF_VAR_state_passphrase` from a secret store, or use a cloud KMS key provider:

```hcl
variable "state_passphrase" {
  type      = string
  sensitive = true
}

terraform {
  encryption {
    key_provider "pbkdf2" "main" {
      passphrase = var.state_passphrase
    }
    method "aes_gcm" "main" {
      keys = key_provider.pbkdf2.main
    }
    state {
      method   = method.aes_gcm.main
      enforced = true
    }
    plan {
      method   = method.aes_gcm.main
      enforced = true
    }
  }
}
```

An existing plaintext state won't load until you add a `method "unencrypted"` as a `fallback`
for one apply (fact `iac-tofu-migrate`); remove it afterwards. Back up the state and the key
first: without the key, the state can't be read.

### Testing

Tests live in `*.tftest.hcl` files and, by default, create real resources and destroy them
afterwards (facts `iac-tf-test`, `iac-tofu-test`). Run them in a sandbox account with its own
budget. Terraform's mocked providers, from 1.7, test logic without creating anything.

### Scanners

| Tool | Checks | Newest | Install pinned |
|---|---|---|---|
| TFLint | Provider-aware lint: wrong instance types, deprecated syntax | v0.66.0 (fact `iac-tflint`) | A release binary checked against its checksum |
| Checkov | Policy checks on code and plans | 3.4.17 (fact `iac-checkov`) | `pip install --require-hashes` from a lock file |
| Trivy | Misconfiguration checks (`trivy config`) | v0.77.0 (fact `iac-trivy`) | Its image by digest |
| Conftest | Your own Rego policies against a plan | v0.71.1 (fact `iac-conftest`) | Its image by digest |

```bash
tflint --init && tflint --recursive
checkov -d . --quiet
docker run --rm -v "$PWD":/src aquasec/trivy@sha256:<digest> \
  config --severity HIGH,CRITICAL --exit-code 1 /src
trap 'rm -f tfplan.json' EXIT
tofu plan -out=tfplan && tofu show -json tfplan > tfplan.json
conftest test tfplan.json --policy policy/
```

`tfplan.json` is the plan in plaintext, secrets included, so the script deletes it: never upload it.

On 2026-03-19, stolen credentials published a malicious Trivy v0.69.4 and moved most of
`trivy-action`'s tags to code that stole secrets (fact `iac-trivy-compromise`). A tag can move
to new content; a digest can't.

### Choosing the tool

| | OpenTofu | Terraform |
|---|---|---|
| License | MPL-2.0 (fact `iac-tofu-license`) | Business Source License 1.1 from 1.6.0 (fact `iac-tf-license`) |
| Newest | v1.13.11 (fact `iac-tofu-current`) | v1.17.3 (fact `iac-tf-current`) |
| State encryption | Built in, opt-in | The backend's encryption only |

The BSL forbids offering Terraform to others in competition with IBM's paid versions; read its
Additional Use Grant before building such a service. Both read the same `.tf` files, but their
features have diverged, so pick one per repository and pin its version.

## Mistakes

- **`sensitive = true` as protection.** The value is still in state. Use an ephemeral value or
  a write-only argument.
- **State in Git,** or a `terraform.tfstate` left in a working tree. Add it to `.gitignore` and
  move it to a backend.
- **A new DynamoDB lock table.** S3 locks natively now.
- **`apply` without the reviewed plan file,** which plans again against whatever changed since.
- **Scanners pinned by tag,** or `latest`. Trivy's tags were rewritten in 2026.
- **Turning OpenTofu encryption on without a key backup.** A lost key is a lost state.
- **Assistant-written configuration taken as safe because it validates.** Valid and secure are
  separate questions: lint, scan and read the plan.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| State in the repository | `*.tfstate` tracked, or no backend block | `BLOCKER` | A remote backend; rotate secrets the state held (rules 1, 3) |
| Secrets in state | Passwords and tokens in variables or resource arguments | `GAP` | Ephemeral values, write-only arguments or a secret manager (rule 2) |
| No locking | An S3 backend without `use_lockfile`, or a backend without locks | `GAP` | `use_lockfile = true` (rule 3) |
| OpenTofu state unencrypted | No `encryption` block, or no `enforced = true` | `GAP` | Encrypt and enforce (rule 4) |
| Apply without a saved plan | `apply -auto-approve` with no plan file | `GAP` | `plan -out`, review, apply that file (rule 5) |
| Unpinned scanners | Tool images or actions by tag; `pip install` without hashes | `GAP` | Digests and hashes (rule 7) |
| Unpinned providers or modules | No `.terraform.lock.hcl`; module `?ref=main` | `DRIFT` | Commit the lock file; exact versions (rule 8) |

## Why

### State is a secret

- **The reason:** both tools write state as plaintext, and `sensitive` only changes what the
  command line prints (facts `iac-tf-plaintext`, `iac-tofu-plaintext`). Anyone who can read
  the bucket can read every secret in it.
- **What it costs:** a backend, a role that can reach it, and care in who else can.

### Ephemeral values and write-only arguments

- **The reason:** a value that's never written can't leak from state. Encryption protects a
  copy; this leaves no copy.
- **When to choose differently:** a provider without write-only arguments. Keep the secret in a
  secret manager and pass its name.

### Locking and a saved plan

- **The reason:** two applies on one state can corrupt it, and a plan made again at apply time
  isn't the plan anyone read.
- **What it costs:** a stale lock now and then, cleared with `force-unlock` once you know whose
  it is.

### Pinned scanners

- **The reason:** a scanner in CI sees the code and often the cloud credentials. Trivy's
  compromise reached every pipeline that ran it by tag (fact `iac-trivy-compromise`).
- **What it costs:** a bot or a person moves the digests.

### The license

- **The reason:** MPL-2.0 is an open-source license; the BSL isn't, and limits competing uses
  (facts `iac-tofu-license`, `iac-tf-license`).
- **When to choose differently:** HCP Terraform or Terraform-only features you need. Most teams
  using the tool for their own infrastructure can pick either.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked
2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `iac-tf-plaintext` | Terraform state is a plaintext file | [Sensitive data](https://developer.hashicorp.com/terraform/language/manage-sensitive-data) | "Terraform stores your state in a plaintext file" | 2026-12-03 | 2027-06-03 |
| `iac-tofu-plaintext` | OpenTofu keeps sensitive values in plaintext | [Ephemerality](https://opentofu.org/docs/language/ephemerality/) | "Sensitive values will still be stored in plaintext in the state and plan." | 2026-12-03 | 2027-06-03 |
| `iac-tf-ephemeral` | Terraform 1.10.0 added ephemeral values | [1.10 changelog](https://raw.githubusercontent.com/hashicorp/terraform/v1.10/CHANGELOG.md) | "1.10.0 (November 27, 2024)" and "cannot be persisted to state storage" | 2026-12-03 | 2027-12-03 |
| `iac-tf-writeonly` | Write-only arguments need Terraform 1.11 | [Write-only arguments](https://developer.hashicorp.com/terraform/language/manage-sensitive-data/write-only) | "you must use Terraform v.1.11 or later" | 2026-12-03 | 2027-06-03 |
| `iac-tofu-ephemeral` | OpenTofu 1.11.0 added both | [OpenTofu 1.11.0](https://opentofu.org/blog/opentofu-1-11-0/) | "Today we've released OpenTofu v1.11.0" and "Ephemeral resources and write-only attributes" | 2026-12-03 | 2027-12-03 |
| `iac-tofu-encryption` | OpenTofu 1.7 added state encryption, off unless configured | [1.7.0](https://opentofu.org/blog/opentofu-1-7-0/), [design](https://raw.githubusercontent.com/opentofu/opentofu/main/docs/state_encryption.md) | "OpenTofu 1.7.0 is out with State Encryption" and "Unless the user explicitly specifies encryption options, no encryption will take place" | 2026-12-03 | 2027-06-03 |
| `iac-tofu-migrate` | Encrypted OpenTofu refuses plaintext state | [State encryption](https://opentofu.org/docs/language/state/encryption/) | "OpenTofu will refuse to read plain text data" | 2026-12-03 | 2027-06-03 |
| `iac-s3-lockfile` | S3 locks natively; DynamoDB locking is deprecated | [S3 backend](https://developer.hashicorp.com/terraform/language/backend/s3) | "DynamoDB-based locking is deprecated and will be removed in a future minor version." | 2026-12-03 | 2027-06-03 |
| `iac-tf-test` | `terraform test` creates real resources by default; mocks from 1.7 | [Tests](https://developer.hashicorp.com/terraform/language/tests) | "By default, tests within Terraform create real infrastructure" and "Terraform v1.7.0 introduced the ability to mock data" | 2026-12-03 | 2027-06-03 |
| `iac-tofu-test` | `tofu test` creates real resources and destroys them | [tofu test](https://opentofu.org/docs/cli/commands/test/) | "OpenTofu destroys the resources it created" | 2026-12-03 | 2027-06-03 |
| `iac-trivy-compromise` | Trivy v0.69.4 and `trivy-action` tags were malicious (CVE-2026-33634) | [CVE-2026-33634](https://cveawg.mitre.org/api/cve/CVE-2026-33634) | "a threat actor used compromised credentials to publish a malicious Trivy v0.69.4 release" | 2026-12-03 | 2027-12-03 |
| `iac-tflint` | TFLint's newest tag is v0.66.0 | `git ls-remote --tags https://github.com/terraform-linters/tflint` | `refs/tags/v0.66.0` | 2026-12-03 | 2027-03-03 |
| `iac-checkov` | Checkov 3.4.17 is on PyPI | [PyPI](https://pypi.org/pypi/checkov/json) | "\"version\":\"3.4.17\"" | 2026-12-26 | 2027-03-26 |
| `iac-trivy` | Trivy's newest tag is v0.77.0 | `git ls-remote --tags https://github.com/aquasecurity/trivy` | `refs/tags/v0.77.0` | 2026-12-03 | 2027-03-03 |
| `iac-conftest` | Conftest's newest tag is v0.71.1 | `git ls-remote --tags https://github.com/open-policy-agent/conftest` | `refs/tags/v0.71.1` | 2026-12-03 | 2027-03-03 |
| `iac-tofu-license` | OpenTofu is MPL-2.0 | [LICENSE](https://raw.githubusercontent.com/opentofu/opentofu/main/LICENSE) | "Mozilla Public License, version 2.0" | 2026-12-03 | 2027-12-03 |
| `iac-tf-license` | Terraform 1.6.0 and later is under the BSL 1.1 | [LICENSE](https://raw.githubusercontent.com/hashicorp/terraform/main/LICENSE) | "Business Source License 1.1" and "Terraform Version 1.6.0 or later" | 2026-12-03 | 2027-12-03 |
| `iac-tofu-current` | OpenTofu's newest tag is v1.13.11 | `git ls-remote --tags https://github.com/opentofu/opentofu` | `refs/tags/v1.13.11` | 2026-12-03 | 2027-03-03 |
| `iac-tf-current` | Terraform's newest tag is v1.17.3 | `git ls-remote --tags https://github.com/hashicorp/terraform` | `refs/tags/v1.17.3` | 2026-12-03 | 2027-03-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| HashiCorp's Terraform documentation and changelog | State, ephemeral values, write-only arguments, the S3 backend, tests | Short quotes, facts in our own words |
| OpenTofu's documentation and blog | Ephemerality, state encryption, tests, releases | Short quotes, facts in our own words |
| The OpenTofu and Terraform `LICENSE` files | Licenses | Short quotes |
| [CVE-2026-33634](https://cveawg.mitre.org/api/cve/CVE-2026-33634) | The Trivy compromise | CVE's terms of use: a fact with a short quote |
| GitHub tags and PyPI | Current versions | Command output |
| Research R15 and R15b | Leads, each checked again at its source | Our own |
