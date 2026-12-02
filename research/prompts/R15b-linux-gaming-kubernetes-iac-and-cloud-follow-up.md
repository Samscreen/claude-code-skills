# RESEARCH RUN R15b: Linux gaming, Kubernetes, IaC and cloud, what R15 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 2 December 2026

Paste this whole file into a new chat with Research turned on. Nothing else is needed.

## Who this is for

A public repository that is the reference other code repositories are set up, audited and kept
current against. It holds Agent Skills for Claude Code (Markdown guidance plus small scripts), the
checks that test them, and research like this. Professional developers will judge it, so it must
be current, precise and sourced. Today is 2 December 2026.

This run informs these categories: linux-gaming, kubernetes, infrastructure-as-code, cloud.

## What this run is for

A follow-up to R15 (filed 26 October 2026). R15 said "not found" for Linux gaming and cloud
baselines, and for Kubernetes and infrastructure as code it gave versions and dates but not the
practice: Pod Security, state, testing, policy. This run covers those. Don't repeat what R15
settled from primary sources: Kubernetes' release dates and end-of-life calendar, ingress-nginx's
retirement, Gateway API 1.4 and 1.5, and the OpenTofu 1.13 and Terraform 1.16 releases.

## Rules

1. **Primary sources first:** official documentation, specifications and standards bodies, and
   each project's own release notes, changelogs and security advisories. Use secondary sources
   (respected books, well-known engineering blogs, surveys) only where no primary source covers
   the point, and label them "secondary".
2. **Cite every fact:** the URL, the exact sentence you relied on in quotation marks, and a date
   (the source's own date, otherwise the date you read it).
3. **Never guess.** Write "not found" when you can't source something. Write "contested" when good
   sources disagree, and give each side with its source.
4. **Versions:** for every product, give
   - the current stable version and its release date;
   - its end-of-support date;
   - any release due within 6 months, with the expected date and its source.

   Flag anything that reaches end of support within 12 months.
5. **"What we believe" is my current understanding and may be wrong or out of date.** Confirm or
   correct every item, each with a source. The corrections are the most valuable part of this run.
6. **Licences:** for each source, name its licence and say what an Apache-2.0 repository may do
   with it: quote briefly, paraphrase, or adapt its code examples, and with what attribution.
7. **Depth over breadth.** Finish the Priority questions fully. If you run out of room, list the
   rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

```text
RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R15b · FORM: research-result v1
Save as: R15b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.
```

Then these sections, in this order:

1. **Summary:** at most 15 bullets a professional must know today.
2. **Corrections:** every "What we believe" item that was wrong or out of date, with the right
   fact and its source.
3. **Facts table:** `| # | Fact | Value | Source URL | Exact quote | Date |`
4. **Findings:** one section per question below, numbered to match.
5. **Tools:** `| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |`
6. **Changing in the next 12 months:** deprecations, end-of-support dates, announced breaking
   changes.
7. **Common mistakes,** including those AI coding assistants make in this area, with sources.
8. **Sources and licences:** `| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |`
9. **Not found, contested, not covered.**

## What we believe (confirm or correct each)

- Valve's Proton is the supported way to run Windows games on Linux, and Proton-GE is a
  community build with extra patches.
- Bazzite is a Fedora Atomic image; it updates as a whole image and rolls back with
  `rpm-ostree rollback`, and it ships NVIDIA and handheld variants.
- Games whose anti-cheat isn't enabled for Proton won't run; Easy Anti-Cheat and BattlEye can be
  enabled per game by its developer.
- The Linux kernel's `ntsync` driver speeds up Windows games under Wine and Proton.
- Kubernetes' restricted Pod Security Standard is the right default for application namespaces.
- Terraform and OpenTofu state holds secrets in plain text unless it's encrypted; OpenTofu can
  encrypt state, Terraform can't.
- Each major cloud has a free benchmark of baseline settings from the Center for Internet
  Security.

## Questions

### Priority

1. **Linux gaming:** Proton's current version and release notes, Proton-GE's, and how Steam
   chooses between them. ProtonDB and Valve's own compatibility ratings (Steam Deck Verified)
   and what each measures. Anti-cheat: which systems run under Proton, and where to check a
   game's status. Bazzite: current release, its image variants, updates and rollback, NVIDIA
   drivers and Secure Boot, and its handheld mode. Lutris, Heroic and Bottles for games outside
   Steam. `ntsync`, gamescope and MangoHud: what each does and its current state. Common
   problems and their documented fixes (shader cache, controllers, HDR, variable refresh rate).
2. **Kubernetes practice:** Pod Security Standards and admission, resource requests and
   limits, liveness and readiness probes, NetworkPolicy, Secrets and their encryption at rest,
   RBAC least privilege, image pinning by digest, and the CIS Kubernetes Benchmark's and the
   NSA and CISA hardening guide's current versions. Helm 4 against Kustomize. Managed clusters'
   (EKS, AKS, GKE) current support windows.
3. **Infrastructure as code practice:** State storage, locking and encryption for Terraform and
   OpenTofu; `terraform test` and `tofu test`; policy and scanning tools (tflint, checkov, trivy
   config, OPA and Conftest) with current versions; module versioning; drift detection.
   Pulumi, Bicep and the AWS CDK: when each fits, and current versions.

### Standard

4. **Cloud baselines:** For AWS, Azure and Google Cloud: identity (no long-lived keys, workload
   identity federation), logging that is on by default and what isn't, encryption defaults,
   budget alerts, and the free baseline each vendor publishes (AWS Security Hub's foundational
   standard, Microsoft cloud security benchmark, Google's security foundations), plus the CIS
   benchmarks' current versions. What a small team should turn on first.
5. **Cost and lock-in:** Published guidance on estimating and capping cloud spend, egress
   charges, and moving between clouds; each vendor's own pages for budgets and alerts.