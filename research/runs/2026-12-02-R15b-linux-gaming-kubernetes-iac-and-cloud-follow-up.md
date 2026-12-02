# Verification: R15b (2026-12-02)

Checked by the receiving session on 2026-12-02. R15b changes no shipped file: it is the research
for the planned `linux-gaming`, `kubernetes`, `infrastructure-as-code` and `cloud`, whose facts
are checked again when they're built. Its primary claims were spot-checked now. Its cloud and
infrastructure-as-code findings rest mostly on the vendors' own pages. Its Linux gaming
findings rest mostly on secondary sources, and its Kubernetes findings couldn't reach
kubernetes.io, so those two modules need their facts found at primary sources while they're
built.

| Claim | Status | Checked against |
|---|---|---|
| Proton's newest release is 11.0-3; GE-Proton's is 11-16 | verified (by tag) | `git ls-remote --tags` on ValveSoftware/Proton and GloriousEggroll/proton-ge-custom |
| Bazzite keeps 2 deployments and rolls back with `rpm-ostree rollback` | verified | [Bazzite docs](https://docs.bazzite.gg/Installing_and_Managing_Software/Updates_Rollbacks_and_Rebasing/rolling_back_system_updates/) |
| ntsync is in stable kernels from 6.14 | verified | [Fedora wiki](https://fedoraproject.org/wiki/Changes/NTSYNC) |
| Steam Deck's Verified, Playable, Unsupported and Unknown ratings | unverifiable by script: the page fills its text in with JavaScript | [Steam Support](https://help.steampowered.com/en/faqs/view/7DD4-C618-182E-0E49) |
| Helm 3's end of support was extended from November 2026 to 10 February 2027 | verified | [Helm blog](https://helm.sh/blog/helm-v3-end-of-life/) |
| OpenTofu stores sensitive values in plaintext in state and plan | verified | [OpenTofu ephemerality](https://opentofu.org/docs/language/ephemerality/) |
| Google Cloud's Data Access audit logs are off by default | verified | [Audit logging](https://docs.cloud.google.com/resource-manager/docs/audit-logging) |
| Azure keeps the activity log 90 days; an Azure budget doesn't stop spending | verified | [Activity log](https://learn.microsoft.com/azure/azure-monitor/fundamentals/activity-log); [Budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets) |
| Security Hub CSPM supports CIS AWS Foundations up to 5.0.0 | verified | [Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/cis-aws-foundations-benchmark.html) |
| CIS Benchmarks' PDFs are licensed CC BY-NC-SA 4.0 | verified | [CIS terms](https://www.cisecurity.org/terms-of-use-for-non-member-cis-products) |
| Everything else | not yet checked | checked when each module is built (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R15b · FORM: research-result v1
Save as: R15b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R15b: Linux gaming, Kubernetes practice, IaC practice and cloud baselines (2 December 2026)

Six of the seven "What we believe" items are wrong, incomplete or out of date. The most important corrections are these: CIS benchmarks are free only for non-commercial use under CC BY-NC-SA 4.0, so an Apache-2.0 repository may not adapt their text;\[1\]\[2\] Terraform now keeps secrets out of state with ephemeral values and write-only arguments, even though it still has no client-side state encryption; ntsync's speed-up is large against plain Wine but modest against Proton's existing fsync; and none of the three clouds' ordinary budgets stop spending.\[3\]\[4\] Every item is dealt with under Corrections below.

Read this first. Nearly every Linux-gaming fact here comes from secondary sources (GamingOnLinux, Phoronix, DistroWatch, Wikipedia) or from project GitHub pages that were found but not fetched in full. Kubernetes practice is thinner on primary sources than the brief asks for, because kubernetes.io could not be fetched in this run. Items with no source are marked "not found". Nothing has been filled in from memory.

## 1. Summary

- **Proton's stable release is 11.0-3, published 24 Nov 2026 (secondary).**\[5\] The 11.x series is based on Wine 11.0 and became stable with 11.0-1 on 7 Jul 2026 (secondary).\[6\] The newest community build is GE-Proton 11-16, released on 1 Dec 2026 according to the project's GitHub releases page ("GloriousEggroll released this 01 Dec 01:15"). It fixes DXVK/vkd3d-proton shader miscompiles that 11-15 introduced.
- **Anti-cheat under Proton is opt-in per game, and the developer does it.** Valve's partner documentation says Proton supports Easy Anti-Cheat and BattlEye but that support "requires you to manually enable support for your build".\[7\]\[8\] Valve does not support kernel-mode Windows anti-cheat drivers under Proton (secondary).\[9\]
- **Valve's ratings are Verified, Playable, Unsupported and Unknown.** They describe how a game behaves on Steam Deck hardware with default settings, not how well it runs on Linux in general. The definitions come from Steam Support.\[10\]
- **Bazzite's current release is 45.20261104, on Fedora 45 (secondary).**\[11\]\[12\] Rollback is `rpm-ostree rollback`, and the system keeps two deployments by default.\[13\] The ASUS and Surface images were dropped from the Fedora 43 release onwards.\[14\]
- **ntsync has been in the mainline kernel since 6.14.** Wine 11 and Proton 11 use it. It brings large gains over unmodified Wine, but only modest gains over Proton's existing fsync (secondary).\[15\]\[16\] Some sites claim gains of up to 678%; those figures were measured against vanilla Wine.\[17\]\[18\]
- **CIS Kubernetes Benchmark v2.1.0 is current (November 2026), and so is CIS AKS v2.1.0.**\[19\] CIS EKS v2.0.0 and GKE v1.9.0 are the latest of their lines found.\[20\]\[21\] The NSA/CISA Kubernetes Hardening Guide is still at v1.2 (August 2022).\[22\]
- **Helm 4.3.1 (15 Oct 2026) is current.** Helm 3 gets security fixes only until **10 Feb 2027**, which falls within 12 months. Many blogs still give the old November 2026 date.\[23\]\[24\]
- **Managed Kubernetes support windows:** EKS gives 14 months of standard support plus 12 months of paid extended support, at $0.60 rather than $0.10 per cluster-hour (secondary). AKS follows "a 12-month support policy for generally available (GA) Kubernetes versions", and LTS on the Premium tier "offers up to 12 additional months of support after community support ends" (AKS docs; AKS blog, 17 Nov 2026). Kubernetes 1.34 left EKS standard support on **2 Dec 2026** (today) and reached end of life on AKS on 30 Nov 2026.
- **State is plaintext by default in both Terraform and OpenTofu.** OpenTofu says `sensitive` values "will still be stored in plaintext in the state and plan". OpenTofu (1.7+) can encrypt state on the client.\[25\]\[26\] Both tools can keep values out of state altogether with ephemeral values and write-only arguments (Terraform 1.10+, OpenTofu 1.11+).\[27\]
- **Pin IaC scanners by digest.** Trivy's release pipeline was compromised on 19 Mar 2026 (CVE-2026-33634, secondary).\[28\] Current versions: Trivy v0.76.2 (5 Nov 2026), TFLint v0.66.0 (8 Nov 2026), Checkov 3.4.x and Conftest v0.71.1 (all secondary).\[29\]\[30\]\[31\]
- **CIS cloud benchmarks:** AWS Foundations v7.1.0, Azure Foundations v7.0.0, GCP Foundation v5.0.0. AWS Security Hub CSPM still supports only up to CIS AWS **v5.0.0**.\[20\]\[32\]\[33\]\[34\]
- **Microsoft cloud security benchmark v2 is still in preview.** Microsoft says the v2 service baselines "aren't yet available", so v1 is still the per-service baseline.\[35\]
- **What each cloud logs by default:** AWS keeps 90 days of CloudTrail management-event history, without data events.\[36\] On Google Cloud, Admin Activity logs are always on and Data Access logs are off.\[37\] Azure keeps its Activity log for 90 days.\[4\] S3 has encrypted new objects with SSE-S3 since 5 Jan 2023.\[38\]
- **Budgets alert but do not cap spending, unless you add actions or caps.** Azure: "Resources aren't affected, and your consumption isn't stopped."\[4\] Google Cloud: alerts-only budgets don't "automatically cap" spend, though separate spend-cap budgets now exist for some services.\[3\] AWS: you need budget actions.\[39\]\[40\]
- **What a small team should turn on first** (my synthesis of the sources above): a CloudTrail trail or event data store, Google Cloud Data Access logs for sensitive services, an Azure diagnostic setting for longer retention, a recurring budget with forecast alerts on every account, the AWS FSBP and CIS standards in Security Hub CSPM, and MCSB v1 in Defender for Cloud.

## 2. Corrections

| Belief | Verdict | Correct fact | Source |
|---|---|---|---|
| Proton is the supported way; Proton-GE is a community build with extra patches | **Confirmed, with additions** | Valve's Proton is the build Steam supports. GE-Proton is "unofficial" and "community maintained". It runs a newer Wine ("Wine updated to bleeding-edge 2026-11-28") plus extra patches, and its updates can break games: 11-15 introduced shader miscompiles that 11-16 fixed.\[41\]\[42\]\[43\] | GamingOnLinux 30 Nov 2026 and Dec 2026 (secondary); PlayingTux 3 Nov 2026 (secondary) |
| Bazzite is a Fedora Atomic image, updates as a whole, rolls back with `rpm-ostree rollback`, and has NVIDIA and handheld variants | **Confirmed, with additions** | Bazzite's docs: "you may use the following command to set the backup deployment as primary: `rpm-ostree rollback`". It keeps "2 deployments always available", and you can pin one with `sudo ostree admin pin`.\[13\] The variants include `-nvidia`, `-nvidia-open` and `-deck`.\[44\] The ASUS and Surface images were removed from Fedora 43 onwards.\[14\] | docs.bazzite.gg; Universal Blue Discourse; deepwiki (secondary) |
| Games whose anti-cheat isn't enabled won't run; EAC and BattlEye can be enabled per game | **Confirmed, with additions** | EAC is enabled per build on the EAC partner site. No recompilation is needed, only an updated depot.\[45\]\[46\] For BattlEye the developer asks BattlEye to enable it.\[47\] Valve gave tested games without it an "Unsupported" Deck rating.\[48\] Kernel-mode anti-cheat (e.g. RICOCHET, and EA Javelin, which needs Windows Secure Boot) has no Proton path.\[9\] | Steamworks Proton docs; Steamworks news (Jan 2022); steamgamer.com (secondary) |
| `ntsync` speeds up Windows games under Wine and Proton | **Partly wrong / overstated** | ntsync is in the mainline kernel from 6.14. It needs a Wine or Proton build that supports it: Wine 11, Proton 11, or GE-Proton 10-10 and later.\[49\] The big published gains were "measured against unmodified upstream Wine"; "Compared to fsync, NTSYNC's performance gains are far more modest."\[16\] Its main benefit over fsync is correctness, i.e. closer Windows semantics.\[50\] | XDA (secondary); GamingOnLinux Jan 2025 (secondary); Fedora wiki |
| Restricted PSS is the right default for application namespaces | **Confirmed as the target; adopt it in stages** | Restricted is the "heavily restricted" level that follows current hardening practice. A Pod with no security settings passes Baseline but fails Restricted, so existing workloads break if you enforce Restricted straight away.\[51\]\[52\] The documented pattern is `enforce=baseline` with `warn`/`audit=restricted`, then `enforce=restricted`. System namespaces stay Privileged or Baseline.\[53\]\[54\]\[55\] | cloudfleet.ai, k8s.guide (secondary); kubernetes.io PSS page not fetched |
| Terraform/OpenTofu state holds secrets in plain text unless encrypted; OpenTofu can encrypt, Terraform can't | **Out of date** | Plaintext by default: confirmed. OpenTofu has client-side state and plan encryption from 1.7, and it is off unless configured.\[26\]\[56\] Terraform has no client-side state encryption, but since 1.10 its ephemeral resources (and later its write-only arguments) keep chosen secrets out of state entirely. OpenTofu added the same in 1.11.0 (9 Dec 2025).\[27\] Remote backends can also encrypt at rest; S3 does so by default with SSE-S3.\[57\] | opentofu.org/docs/language/ephemerality; OpenTofu state_encryption.md; scalr.com (secondary); AWS S3 docs |
| Each major cloud has a free CIS benchmark of baseline settings | **Partly wrong** | The benchmarks exist: AWS v7.1.0, Azure v7.0.0, GCP v5.0.0. But they are free only "for non-commercial use", only as PDFs, only after you log in, and under CC BY-NC-SA 4.0.\[1\]\[2\]\[20\]\[32\]\[33\]\[58\] An Apache-2.0 repository can link to them and paraphrase them but **cannot adapt or redistribute** their text. Each vendor also publishes its own baseline: AWS FSBP, MCSB, and Google's enterprise foundations blueprint, formerly the "security foundations blueprint".\[59\]\[60\] | learn.cisecurity.org/benchmarks; cisecurity.org terms of use; Google Cloud architecture docs |

Other corrections to widely repeated claims:
- **Helm 3's end of life is 10 Feb 2027, not November 2026.** The project extended it.\[24\]\[61\]
- **ntsync was not merged "in January 2026".** It was merged for kernel 6.14 in the January 2025 merge window, according to GamingOnLinux on 28 Jan 2025. abit.ee and digitnaut.com have the year wrong.\[17\]\[49\]\[50\]
- **CIS Kubernetes v1.10 is not current,** although atmosly says it is. CIS released v2.0.0 in May 2026, v2.0.1 in June and v2.1.0 in November.\[19\]\[20\]\[62\]\[63\] Microsoft's AKS attestation still cites v1.12.0.\[64\]

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Proton current stable | 11.0-3 | https://en.wikipedia.org/wiki/Proton_(software) (secondary) | "Stable release: 11.0-3 / 24 November 2026"\[5\] | 24 Nov 2026 |
| 2 | Proton 11 first stable | 11.0-1, 7 Jul 2026 | https://www.linuxcompatible.org/story/valve-drops-proton-1101-wine-110-upgrade-ea-fixes-and-expanded-game-support/ (secondary) | "It landed July 7 at 20:55 UTC"\[6\] | Jul 2026 |
| 3 | Proton 11 components | Wine 11.0, vkd3d-proton 20260410 | https://www.phoronix.com/news/Proton-11.0-1 (secondary) | "Since April the Proton 11.0 series has been available in beta as a re-base of this key Steam Play component against Wine 11.0 upstream."\[65\] | Jul 2026 |
| 4 | Latest GE-Proton | 11-16 | https://www.gamingonlinux.com/2026/12/ge-proton-11-16-brings-upgrades-for-dxvk-vkd3d-proton-and-more-wayland-fixes/ (secondary) | "Both now carry the upstream dxbc-spirv fix for the shader miscompiles introduced in 11-15"\[42\] | Dec 2026 |
| 5 | GE-Proton 11-15 | DXVK 3.2 | https://www.gamingonlinux.com/2026/11/ge-proton-11-15-out-with-dxvk-v3-2-and-numerous-bug-fixes-for-windows-games-on-steamos-linux/ (secondary) | "Wine updated to bleeding-edge 2026-11-28. DXVK updated to v3.2."\[41\] | 30 Nov 2026 |
| 6 | GE-Proton HDR | Auto-detected from 11-9 | https://www.gamingonlinux.com/2026/10/ge-proton-11-9-arrives-with-improvements-for-video-playback-wayland-controllers-and-more/ (secondary) | "PROTON_ENABLE_HDR=1 and PROTON_USE_HDR=1 are no longer required."\[66\] | Oct 2026 |
| 7 | DXVK current | 3.2 | https://en.wikipedia.org/wiki/DXVK (secondary) | "Stable release: 3.2 / 26 November 2026"\[67\] | 26 Nov 2026 |
| 8 | Deck Verified categories | 4 | https://help.steampowered.com/en/faqs/view/7DD4-C618-182E-0E49 | "Verified - The game works great on Steam Deck by default. No additional modification is necessary."\[10\] | read 2 Dec 2026 |
| 9 | Unsupported definition | — | same | "Unsupported - The game is currently not considered playable on Steam Deck."\[10\] | read 2 Dec 2026 |
| 10 | EAC on Proton | per-build enablement | https://partner.steamgames.com/doc/steamhardware/proton?language=french (French text; English page not fetched) | "Proton prend en charge Easy Anti-Cheat (EAC) sans nécessiter de recompilation supplémentaire, mais vous devez l'activer manuellement pour votre build."\[7\] | read 2 Dec 2026 |
| 11 | BattlEye on Proton | developer asks BattlEye | https://store.steampowered.com/news/group/4145017/view/3104663180636096966 | "all a developer needs to do is reach out BattlEye to enable it for their title"\[47\] | 2021 |
| 12 | Anti-cheat and Deck rating | Unsupported if not enabled | https://store.steampowered.com/news/group/4145017/view/3137321254689909033 | "Any tested games that don't enable EAC/BattlEye for Proton will temporarily have an Unsupported rating until they do."\[48\] | Jan 2022 |
| 13 | Proton gamepad fix | 10.0-1f | https://github.com/ValveSoftware/Proton/releases/tag/proton-10.0-1f | "Fixed gamepads randomly stopping working on some setups."\[68\] | 2025 |
| 14 | Lost Steam Cloud saves (Proton 10) | look for corrupted_pfx | same | "check for directories containing corrupted_pfx in the name in your Steam Library"\[68\] | 2025 |
| 15 | DualSense touchpad fix | Proton 10.0-3 | https://github.com/ValveSoftware/Proton/releases/tag/proton-10.0-3 | "Fixed DualSense controllers registering spurious touchpad clicks over Bluetooth."\[69\] | 2025 |
| 16 | Bazzite current | 45.20261104 | https://distrowatch.com/?newsid=13023 (secondary) | "Distribution Release: Bazzite 45.20261104"\[11\] | 4 Nov 2026 |
| 17 | Bazzite base | Fedora 45 | https://www.techspot.com/downloads/7796-bazzite-gaming-os.html (secondary) | "Bazzite is now based on Fedora 45!"\[12\] | 5 Nov 2026 |
| 18 | Fedora 43 EOL | 9 Dec 2026 | https://en.wikipedia.org/wiki/Fedora_Linux_release_history (secondary) | "43 \| 2025-10-28 \| 2026-12-09"\[70\] | read 2 Dec 2026 |
| 19 | Bazzite rollback | `rpm-ostree rollback` | https://docs.bazzite.gg/Installing_and_Managing_Software/Updates_Rollbacks_and_Rebasing/rolling_back_system_updates/ | "By default, the system will have 2 deployments always available."\[13\] | read 2 Dec 2026 |
| 20 | Bazzite removed images | ASUS, Surface | https://universal-blue.discourse.group/t/bazzite-fall-update-fedora-43-xbox-allies-legion-go-2-nvidia-gtx/10948 | "In this release, we say goodbye to the ASUS and Surface images."\[14\] | Oct 2025 |
| 21 | Bazzite NVIDIA driver (Mar 2026) | 595.45.04 | https://lunar.computer/bazzite-linux-gaming-distribution-updates-to-20260309 (secondary) | "the distribution now ships with driver version 595.45.04"\[71\] | 9 Mar 2026 |
| 22 | ntsync kernel | 6.14+ | https://fedoraproject.org/wiki/Changes/NTSYNC | "It is present on stable kernel versions starting from 6.14."\[15\] | Fedora 42 cycle |
| 23 | ntsync vs fsync | modest | https://www.xda-developers.com/linux-gaming-is-getting-faster-because-windows-apis-are-becoming-linux-kernel-features/ (secondary) | "Compared to fsync, NTSYNC's performance gains are far more modest." | 2026 |
| 24 | ntsync merge date | Linux 6.14 merge window, Jan 2025 | https://www.gamingonlinux.com/2025/01/ntsync-for-proton-wine-now-in-linux-kernel-6-14-that-should-make-many-steamos-users-happy/ (secondary) | "the NTSYNC code has now been properly merged in ready"\[50\] | Jan 2025 |
| 25 | CIS Kubernetes Benchmark | v2.1.0 | https://www.cisecurity.org/insights/blog/cis-benchmarks-november-2026-update | "We are pleased to announce the publication of the updated CIS Kubernetes Benchmark v2.1.0."\[19\] | Nov 2026 |
| 26 | CIS AKS / AKS Automatic | v2.1.0 / v1.0.0 | same | "CIS Azure Kubernetes Service (AKS) Automatic Benchmark v1.0.0"\[19\] | Nov 2026 |
| 27 | CIS EKS | v2.0.0 | https://www.cisecurity.org/insights/blog/cis-benchmarks-june-2026-update | "We're happy to announce the publication of CIS Amazon Elastic Kubernetes Service (EKS) Benchmark v2.0.0."\[20\] | Jun 2026 |
| 28 | CIS GKE / GKE Autopilot | v1.9.0 / v1.3.0 | https://www.cisecurity.org/insights/blog/cis-benchmarks-january-2026-update | "CIS Google Kubernetes Engine (GKE) Benchmark v1.9.0"\[21\] | Jan 2026 |
| 29 | NSA/CISA hardening guide | v1.2 | https://media.defense.gov/2022/Aug/29/2003066362/-1/-1/0/CTR_KUBERNETES_HARDENING_GUIDANCE_1.2_20220829.PDF | "August 2022 1.2 Corrected automountServiceAccountToken (Authentication and Authorization), clarified ClusterRoleBinding (Appendix K)"\[72\] | Aug 2022 |
| 30 | Helm current | 4.3.1 | https://www.k8wiz.com/articles/helm-4-3-what-changed-and-how-to-upgrade (secondary) | "Helm 4.3.0 came out on September 9, 2026, and the first patch, 4.3.1, followed on October 15."\[23\] | Oct 2026 |
| 31 | Helm 3 EOL | 10 Feb 2027 | https://helm.sh/blog/helm-v3-end-of-life/ | "Security fixes end February 10th, 2027 (extended from November 2026)."\[24\] | 2 Jun 2026 |
| 32 | EKS support | 14 + 12 months | https://endoflife.ai/article-amazon-eks-eol (secondary) | "Amazon EKS wraps that in 14 months of standard support plus 12 months of paid extended support"\[73\] | 2026 |
| 33 | 1.34 end dates | EKS 2 Dec 2026; GKE 25 Jan 2027; AKS 30 Nov 2026 | https://radarhq.io/blog/kubernetes-1-34-end-of-life (secondary) | "EKS: standard support ends December 2, 2026; extended support ends December 2, 2027."\[74\] | 2026 |
| 34 | OpenTofu sensitive values | plaintext | https://opentofu.org/docs/language/ephemerality/ | "Sensitive values will still be stored in plaintext in the state and plan."\[25\] | read 2 Dec 2026 |
| 35 | OpenTofu ephemeral | never stored | same | "Ephemeral values only exist for the duration of single execution of the tofu command and are never stored in state or plan data."\[25\] | read 2 Dec 2026 |
| 36 | OpenTofu encryption is opt-in | — | https://github.com/opentofu/opentofu/blob/main/docs/state_encryption.md | "Unless the user explicitly specifies encryption options, no encryption will take place"\[56\] | read 2 Dec 2026 |
| 37 | OpenTofu 1.11 ephemeral | 9 Dec 2025 | https://scalr.com/learning-center/secrets-in-terraform-state (secondary) | "OpenTofu didn't ship its own ephemeral resources and write-only attributes until v1.11.0, released December 9, 2025"\[27\] | 2026 |
| 38 | Trivy current | v0.76.2 | https://whatsnew.fyi/product/trivy/latest (secondary) | "Trivy v0.76.2 shipped Nov 5, 2026."\[31\] | 5 Nov 2026 |
| 39 | Trivy compromise | CVE-2026-33634 | https://github.com/INTENTIUS/terragucci/issues/169 (secondary) | "Trivy's release pipeline was compromised on 2026-03-19 (CVE-2026-33634; trivy-action tags 0.0.1 to 0.34.2 and v0.69.4 stole secrets)"\[28\] | 6 Oct 2026 |
| 40 | TFLint current | v0.66.0 | https://github.com/gergodrazsdik/weesite/pull/434 (secondary) | "TFLint \| v0.65.0 \| v0.66.0 \| 2026-11-08"\[30\] | 23 Nov 2026 |
| 41 | Checkov current | 3.4.11 | https://github.com/gergodrazsdik/tf-review/pull/158 (secondary) | "Checkov 3.4.11 (uv lock -P checkov; soupsieve stays at 4.0.1)"\[29\] | 27 Nov 2026 |
| 42 | Conftest current | v0.71.1 | same | "conftest has had no release since v0.71.1"\[29\] | 27 Nov 2026 |
| 43 | CIS AWS Foundations | v7.1.0 | https://www.cisecurity.org/benchmark/amazon_web_services | "Amazon Web Services Foundations (7.1.0)"\[33\] | read 2 Dec 2026 |
| 44 | CIS Azure Foundations | v7.0.0 | https://www.cisecurity.org/benchmark/azure | "Microsoft Azure Foundations (7.0.0)"\[32\] | read 2 Dec 2026 |
| 45 | CIS GCP Foundation | v5.0.0 | https://www.cisecurity.org/insights/blog/cis-benchmarks-june-2026-update | "We are happy to announce the release of the CIS Google Cloud Platform Foundation Benchmark v5.0.0"\[20\] | Jun 2026 |
| 46 | CIS licence | CC BY-NC-SA 4.0 | https://www.cisecurity.org/terms-of-use-for-non-member-cis-products | "PDF versions of the CIS Benchmarks in accordance with the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International Public License"\[2\] | read 2 Dec 2026 |
| 47 | Security Hub CIS support | up to v5.0.0 | https://docs.aws.amazon.com/securityhub/latest/userguide/cis-aws-foundations-benchmark.html | "AWS Security Hub CSPM supports CIS AWS Foundations Benchmark versions 5.0.0, 3.0.0, 1.4.0, and 1.2.0"\[34\] | read 2 Dec 2026 |
| 48 | AWS FSBP | definition | https://docs.aws.amazon.com/securityhub/latest/userguide/fsbp-standard.html | "It provides a set of controls that detect when AWS accounts and resources deviate from security best practices."\[60\] | read 2 Dec 2026 |
| 49 | CloudTrail default | 90-day event history | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html | "The event history is limited to the past 90 days of events. For an ongoing record of events in your AWS account, create an event data store or a trail."\[75\] | read 2 Dec 2026 |
| 50 | S3 default encryption | SSE-S3 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html | "Starting January 5, 2023, all new object uploads to Amazon S3 are automatically encrypted at no additional cost and with no impact on performance."\[38\] | 5 Jan 2023 |
| 51 | GCP audit logs | Data Access off | https://docs.cloud.google.com/resource-manager/docs/audit-logging | "Data Access audit logs are disabled by default and aren't written unless explicitly enabled"\[37\] | read 2 Dec 2026 |
| 52 | Google blueprint | renamed | https://docs.cloud.google.com/architecture/blueprints/security-foundations | "The enterprise foundations blueprint (formerly known as the security foundations blueprint)"\[59\] | read 2 Dec 2026 |
| 53 | MCSB v2 | preview | https://learn.microsoft.com/en-us/security/benchmark/azure/introduction | "While baselines for MCSB v2 (preview) aren't yet available, you can find information on the MCSB v1 baselines"\[35\] | read 2 Dec 2026 |
| 54 | Azure Activity log | 90 days | https://learn.microsoft.com/azure/azure-monitor/fundamentals/activity-log | "Azure retains activity log events for 90 days and then deletes them."\[4\] | read 2 Dec 2026 |
| 55 | Azure budgets | don't stop | https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets | "Resources aren't affected, and your consumption isn't stopped." | read 2 Dec 2026 |
| 56 | GCP budgets | alerts-only don't cap | https://docs.cloud.google.com/billing/docs/how-to/budgets | "Setting an alerts-only budget doesn't automatically cap Google Cloud or Google Maps Platform usage or spending."\[3\] | read 2 Dec 2026 |
| 57 | AWS budget recurring | best practice | https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-best-practices.html | "we recommend setting your budget on a recurring basis so that you don't unexpectedly stop receiving budget alerts."\[76\] | read 2 Dec 2026 |

## 4. Findings

### 4.1 Linux gaming (Priority 1)

**Proton.** Valve's stable line is 11.x, which is based on Wine 11.0.\[77\] It went stable with 11.0-1 on 7 Jul 2026, after a beta that started in April (secondary).\[6\]\[78\] 11.0-3 followed on 24 Nov 2026;\[5\] one secondary source says it "reverts about twenty regressions that the original Proton 11 launch introduced".\[79\] The authoritative release notes are the ValveSoftware/Proton GitHub releases. This run quotes the 10.0-x pages directly. The 11.0-3 page was not fetched, so the 11.x facts above are secondary. **Proton Experimental** is the "perpetual beta" branch, according to Wikipedia (secondary).\[5\] **End of support:** Valve publishes none (not found). **Next release:** not found.

**GE-Proton.** GloriousEggroll's build rebases onto bleeding-edge Wine. It adds patches such as Wine-Wayland, FSR4 upgrade and automatic HDR detection (from 11-9),\[66\] and it uses ntsync automatically when the kernel has it (secondary).\[49\]\[80\] Releases come about weekly; according to the project's GitHub releases page, 11-15 was released on 29 Nov ("29 Nov 05:11") and 11-16 on 1 Dec 2026 ("01 Dec 01:15"). GE-Proton can also break things: 11-15's DXVK 3.2 brought shader miscompiles that 11-16 fixed. **End of support:** not applicable (rolling).

**How Steam chooses between them:** not found in primary sources this run. How Steam picks a default per game, how you force a version under *Properties → Compatibility*, and where GE-Proton gets installed are all unsourced here. Do not state them as fact until they are sourced.

**Compatibility ratings.** Valve's Deck Verified (Steam Support) has four categories. Verified means "works great on Steam Deck by default". Playable means it "may require some manual configuration". Unsupported means "currently not considered playable on Steam Deck". Unknown means "We haven't tested this game".\[10\] The ratings measure behaviour on Deck hardware: controller support, legibility, default settings, and whether the game works under Proton. A secondary source adds that Steam Machine has separate ratings.\[9\] **ProtonDB** (crowd-sourced user reports): its methodology was not found in this run.

**Anti-cheat.** Easy Anti-Cheat and BattlEye both run under Proton, but only when the developer turns them on for that game.\[8\]\[9\] For EAC (Kamu version) the steps are: enable Linux on the EAC partner site, add the Linux library to the depot, and publish a new build with no executable change.\[7\]\[45\] For BattlEye the developer asks BattlEye to enable it. Kernel-mode anti-cheat has no Proton path (steamgamer.com, secondary).\[9\] **Where to check a game's status:** the Steam Deck Compatibility section on the store page shows which requirements a game fails.\[10\] A dedicated anti-cheat tracker was not found in this run.

**Bazzite.** The current image is 45.20261104 (4–5 Nov 2026), on Fedora 45 (secondary).\[11\]\[12\] One DistroWatch excerpt says "brings Bazzite up to Fedora 43"; that looks like recycled release text, because the version number and TechSpot both say Fedora 45.\[11\]\[12\] **Updates:** each update stages a whole new image as a new deployment, and a reboot applies it.\[81\]\[82\] **Rollback:** pick the previous deployment in GRUB, or run `rpm-ostree rollback` and reboot. Two deployments are kept, and you can pin one with `sudo ostree admin pin <id>` (Bazzite docs).\[13\] To move to a specific older build, Bazzite's release notes show `bazzite-rollback-helper rebase <version>`.\[83\]\[84\] **Variants:** desktop (KDE/GNOME), `-nvidia` (proprietary), `-nvidia-open`, and `-deck` for handhelds and HTPCs, which boots into Steam Gaming Mode (deepwiki, secondary). There are 10 variants in all.\[44\]\[85\] **NVIDIA:** the driver is pre-installed in the `-nvidia` images; the March 2026 build shipped 595.45.04 (secondary).\[71\] **Secure Boot:** the README tells Secure Boot users to "Follow our secure boot documentation prior to rebasing" (seen in a fork's copy, secondary).\[86\] The steps themselves were not found. **Support:** Bazzite follows Fedora. Fedora 43 reaches end of life on 9 Dec 2026 (secondary), and Fedora targets releases in "spring and fall".\[70\] Bazzite 46's date was not found.

**Lutris, Heroic, Bottles.** Bazzite shipped Lutris 0.5.22 in March 2026 (secondary).\[71\] Current versions and recommended use: not found.

**ntsync.** This kernel driver implements Windows NT synchronisation primitives through `/dev/ntsync`. It has been in the mainline kernel since 6.14.\[49\]\[80\] Fedora enables the module by default.\[15\] Wine 11.0 uses it, as do Proton 11 and GE-Proton 10-10 and later (secondary).\[49\]\[87\] To check for it: `ls -l /dev/ntsync`.\[80\] Its effect depends on what you compare it with; see Corrections. One secondary source says SteamOS 3.7.20 beta enabled it.\[18\]

**gamescope and MangoHud:** current state and versions not found in this run.

**Documented fixes found**
- **Controllers:** Proton 10.0-1f fixed "gamepads randomly stopping working".\[68\] Proton 10.0-3 fixed spurious DualSense touchpad clicks over Bluetooth.\[69\]
- **Lost saves after moving to Proton 10:** look for directories with `corrupted_pfx` in their names.\[68\]
- **HDR:** GE-Proton 11-9 and later detect HDR automatically, so the `PROTON_ENABLE_HDR` and `PROTON_USE_HDR` variables are no longer needed.\[66\]
- **Shader cache and VRR:** not found.

### 4.2 Kubernetes practice (Priority 2)

**Pod Security Standards and admission.** There are three levels: Privileged, Baseline and Restricted. Each builds on the one before, so Restricted includes everything in Baseline.\[51\] The built-in Pod Security Admission controller enforces them per namespace through `pod-security.kubernetes.io/<mode>=<level>` labels, where the mode is enforce, audit or warn. You can pin each mode to a version with `-version` labels.\[55\]\[88\] Restricted requires `runAsNonRoot`, `allowPrivilegeEscalation: false`, dropping ALL capabilities, and a `seccompProfile` of `RuntimeDefault` or `Localhost` (k8s.guide, secondary).\[55\] To find existing Pods that would fail a level, use a server-side dry run: `kubectl label --dry-run=server --overwrite ns --all pod-security.kubernetes.io/enforce=baseline` (cloudfleet.ai, secondary).\[51\] The primary kubernetes.io page could not be fetched in this run, so confirm these quotes against it.

**NSA/CISA Hardening Guide v1.2 (August 2022)** is still the latest version found. Its summary mitigations include "Run containers and Pods with the least privileges possible", "Use network separation to control the amount of damage a compromise can cause" and "Use strong authentication and authorization to limit user and administrator access".\[22\] **CIS Kubernetes Benchmark v2.1.0** came out in November 2026.\[19\] v2.0.0 (May 2026) added support for Kubernetes 1.34 and 1.35.\[62\] A secondary source says kube-bench's `cis-2.0` config was not in a published image as of August 2026, so scanners may lag the benchmark.\[64\]

**Resource requests and limits, probes, NetworkPolicy, Secrets encryption at rest, RBAC least privilege, image pinning by digest:** no primary kubernetes.io text was retrieved in this run, so these are **not covered**; see section 9. The one relevant point found: Helm 4.1 added "OCI digest-based chart installs" (versionlog.com, secondary).\[89\]

**Helm 4 against Kustomize.** Helm 4.0.0 shipped on 12 Nov 2025. 4.3.0 followed on 9 Sep 2026 and 4.3.1 on 15 Oct 2026.\[23\]\[90\] Helm 4 brings WebAssembly plugins, server-side apply as the default for new releases, kstatus-based waiting, and multi-document values files. Breaking changes: post-renderers became plugins, and `helm registry login` now accepts a domain only (secondary).\[91\] Helm 3 is security-only until 10 Feb 2027, and its last minor was 3.22.0.\[92\] Helm 4 minors came out on 21 Jan (4.1.0, secondary), 14 May (4.2.0; its GitHub release says "released this 14 May… Helm v4.2.0 is a feature release") and 9 Sep 2026 (4.3.0, which the v4.2.2 notes had "scheduled for September 9, 2026"). That suggests the next one in about January 2027; this is an inference, with no announced date. Kustomize: current version and a sourced comparison not found.

**Managed cluster windows (EKS secondary; GKE and AKS from vendor docs)**
- **EKS:** 14 months of standard support, then 12 months of extended support. Extended support is on by default and costs $0.60 instead of $0.10 per cluster-hour. When it ends, EKS upgrades the control plane automatically.\[93\]
- **GKE:** Google Cloud's "About release channels" page says "you can stay on a minor version for up to 24 months. After the 14-month standard support period, your cluster receives security patches for approximately 10 more months during the extended support period." Pay-per-use charges apply during the extended period.
- **AKS:** the AKS docs say "AKS follows a 12-month support policy for generally available (GA) Kubernetes versions". The AKS blog (17 Nov 2026) says "LTS requires the AKS Premium tier and explicit enrollment in the LTS support plan. It offers up to 12 additional months of support after community support ends for that version."
- **Kubernetes 1.34:** EKS standard support ends 2 Dec 2026 and extended support 2 Dec 2027. GKE standard support ends 25 Jan 2027; on the Extended channel it lasts until 25 Nov 2027. AKS end of life is 30 Nov 2026; LTS lasts until November 2027.\[74\]

### 4.3 Infrastructure as code practice (Priority 3)

**State.** Both tools write state as plaintext JSON. Marking a value `sensitive` only hides it from the CLI. OpenTofu: "Sensitive values will still be stored in plaintext in the state and plan."\[25\]\[94\]
- **Encryption.** OpenTofu has client-side state and plan encryption from 1.7. It encrypts nothing unless configured, and it covers state, plan and `remote_state_data_sources`.\[26\]\[56\] Turn it on with a `fallback {}` block so the existing plaintext state can still be read, then remove the fallback. Set `enforced = true` so OpenTofu refuses to write plaintext (secondary guides).\[95\]\[96\]
- **Keeping secrets out of state.** Ephemeral variables, resources and outputs, plus write-only attributes (stored as null), are available in Terraform from 1.10 and OpenTofu from 1.11.0.\[27\]\[97\] Use them where providers support them.
- **Storage and locking:** not found at primary depth in this run.

**Testing:** `terraform test` and `tofu test` were not covered in this run.

**Scanners (all versions secondary)**
- **TFLint v0.66.0** (8 Nov 2026). TFLint is MPL-2.0, but its terraform package is BUSL-1.1.\[28\]\[30\]
- **Checkov 3.4.x.** PyPI lists checkov 3.4.11 as released on 25 Nov 2026. A search snippet of the bridgecrewio/checkov GitHub repo shows "3.4.14 Latest Dec 1, 2026", but the repo page did not render, so 3.4.14 is unconfirmed. Check PyPI before pinning.
- **Trivy v0.76.2** (5 Nov 2026). It now holds tfsec's checks. Pin it by digest, never by tag, because of the March 2026 compromise.\[28\]\[31\]
- **Conftest v0.71.1.** It has had no release since, and one project builds it from source to pick up Go dependency fixes.\[29\]
- **OPA:** version not found.
- **Example pipeline** (secondary): `tflint --init && tflint --recursive`, `checkov -d .`, `trivy config --severity HIGH,CRITICAL --exit-code 1 .`, `conftest test tfplan.json --policy policy/`.\[98\]

**Module versioning and drift detection:** not covered. **Pulumi, Bicep, AWS CDK:** versions and fit not found in this run.

### 4.4 Cloud baselines (Standard)

**Vendor baselines**
- **AWS:** the Foundational Security Best Practices (FSBP) standard runs in Security Hub CSPM. It and CIS v5.0.0 are selected by default. CIS AWS v7.1.0 now exists, but Security Hub supports only up to v5.0.0.\[99\]\[100\]
- **Azure:** MCSB is on by default in Defender for Cloud. v2 is in preview with 12 domains, including AI security, and v1 is still the per-service baseline.\[101\]\[102\]
- **Google Cloud:** the enterprise foundations blueprint.\[59\]
- **CIS:** AWS v7.1.0 (about October/November 2026), Azure v7.0.0 (NIST catalogue date 2 Dec 2026; the CIS release date is not stated) and GCP v5.0.0 (NIST date 12 May 2026).\[19\]\[103\]\[104\] Licence terms are covered under Corrections.

**Logging on by default, and what isn't**
- **AWS:** CloudTrail event history covers 90 days of management events and does not show data events. You need a trail or event data store for a durable record, and trails do not log data events by default.\[36\]\[75\]\[105\]
- **Google Cloud:** Admin Activity logs are always on. Data Access logs are off, except for BigQuery.\[37\]\[106\]
- **Azure:** the Activity log is collected by default and kept for 90 days. You need a diagnostic setting to keep it longer.\[4\]

**Encryption by default:** S3 encrypts new objects with SSE-S3 from 5 Jan 2023. This does not apply to objects uploaded before then.\[107\] Azure and Google Cloud defaults were not covered.

**Identity** (no long-lived keys, workload identity federation): **not found** in this run.

**Turn on first** (synthesis): 1) CloudTrail trail or event data store, Data Access logs for key services, Activity log export; 2) recurring budgets with actual and forecast alerts to a monitored inbox; 3) FSBP + CIS in Security Hub CSPM, MCSB in Defender for Cloud.

### 4.5 Cost and lock-in (Standard)

**Budgets and alerts**
- **AWS:** budgets alert on actual or forecast spend. Data refreshes up to three times a day, and budget actions are needed to apply IAM or SCP restrictions or to stop EC2 and RDS instances (secondary).\[40\]\[108\] AWS recommends recurring budgets.\[76\] A secondary source puts action-enabled budgets at "the first two each month are free, then $0.10 a day each".\[109\]
- **Azure:** budgets are evaluated every 24 hours and do not stop consumption. Automated action through action groups is the documented route.\[4\]
- **Google Cloud:** alerts-only budgets don't cap spend. Separate spend-cap budgets pause supported services in a project until you lift the cap.\[3\] A secondary source says spend caps became generally available on 13 Oct 2026 for services such as Cloud Run and Vertex AI.\[110\]

**Egress charges and moving between clouds:** not found.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| Proton | Run Windows games through Steam Play | 11.0-3 | 24 Nov 2026\[5\] | Steam → Properties → Compatibility (not sourced) | not found | Wikipedia (secondary) |
| GE-Proton | Community Proton build | 11-16 | 1 Dec 2026 | not found | env vars, e.g. `PROTON_ENABLE_WINEBTH=1` | GamingOnLinux (secondary); GloriousEggroll/proton-ge-custom GitHub releases |
| DXVK | Translates D3D8–11 to Vulkan | 3.2 | 26 Nov 2026\[67\] | bundled with Proton | not found | Wikipedia (secondary) |
| Bazzite | Atomic gaming OS | 45.20261104 | 4 Nov 2026 | `rpm-ostree rollback`; `bazzite-rollback-helper rebase <ver>` | not applicable | DistroWatch (secondary); docs.bazzite.gg |
| ntsync | NT synchronisation primitives in the kernel | Linux 6.14+ | 2025 | `ls -l /dev/ntsync` | not applicable | Fedora wiki; pbxscience (secondary) |
| Helm | Kubernetes package manager | 4.3.1 | 15 Oct 2026 | not sourced | `values.yaml` | k8wiz (secondary); helm.sh |
| kube-bench | CIS Kubernetes scanner | v0.16.0 | 5 Aug 2026 | `--benchmark cis-1.12` | `cfg/` | stribog.com (secondary) |
| TFLint | Terraform linter | 0.66.0 | 8 Nov 2026 | `tflint --init && tflint --recursive` | not sourced | GitHub PR (secondary) |
| Checkov | IaC policy scanner | 3.4.11 (3.4.14 unconfirmed) | 25 Nov 2026 (PyPI) | `checkov -d .` | not sourced | PyPI; GitHub search snippet (unconfirmed) |
| Trivy | IaC and image scanner | 0.76.2 | 5 Nov 2026 | `trivy config --severity HIGH,CRITICAL --exit-code 1 .` | not sourced | whatsnew.fyi (secondary) |
| Conftest | OPA/Rego policy tests | 0.71.1 | not found | `conftest test tfplan.json --policy policy/` | `policy/*.rego` | GitHub PR (secondary) |
| OpenTofu | IaC engine | 1.13.10 (patch) | ~27 Nov 2026 | not sourced | `terraform { encryption {...} }` | GitHub PR (secondary) |
| Terraform | IaC engine | 1.16.6 | ~Nov 2026 | not sourced | not applicable | GitHub issue (secondary) |

## 6. Changing in the next 12 months

- **2 Dec 2026 (today):** Kubernetes 1.34 leaves EKS standard support. Clusters still on it move to extended support at six times the hourly price.\[93\]\[111\]
- **30 Nov 2026 (already passed):** Kubernetes 1.34 reached end of life on AKS; LTS lasts until November 2027.\[74\]
- **9 Dec 2026:** Fedora 43 reaches end of life (secondary).\[70\] This matters to anyone pinned to Bazzite 43 images.
- **25 Jan 2027:** Kubernetes 1.34 leaves GKE standard support.\[74\]
- **10 Feb 2027:** Helm 3 security fixes end.\[24\] ⚠ This is within 12 months.
- **Helm 5:** the no-op `--hide-notes` and `--render-subchart-notes` flags "will be removed in Helm 5" (secondary).\[89\] No date was found.
- **MCSB v2** general availability: not announced.
- **Security Hub CSPM** support for CIS AWS v6 or v7: not announced (not found).\[100\]
- **Fedora 44** reaches end of life on 2 Jun 2027 and **Fedora 45** on 8 Dec 2027 (secondary).\[70\] These dates set Bazzite's support.
- **Proton, GE-Proton, Bazzite 46, TFLint, Checkov, Trivy:** no announced dates were found.

## 7. Common mistakes, including AI assistants'

- **Treating `sensitive = true` as protection for state.** It only hides values from the CLI. Use ephemeral values and write-only arguments, and turn on OpenTofu encryption (OpenTofu docs; scalr, secondary).\[27\]\[94\]
- **Pinning Trivy or other scanners by tag.** The tags were hijacked on 19 Mar 2026; pin by digest instead (secondary).\[28\]
- **Giving Helm 3's end of life as November 2026.** It was extended to 10 Feb 2027 (helm.sh).\[24\]
- **Citing CIS Kubernetes v1.10 or v1.12 as current.** The current version is v2.1.0. Also check that your scanner actually implements the version you cite.
- **Assuming AWS Security Hub checks the latest CIS AWS benchmark.** It stops at v5.0.0.\[34\]\[100\]
- **Calling MCSB v2 GA, or using v2 service baselines.** v2 is in preview and its baselines don't exist yet.\[35\]
- **Assuming budgets stop spending** on any of the three clouds. They don't without actions or caps.\[3\]\[4\]
- **Copying CIS benchmark text into an Apache-2.0 repository.** It is NC-SA licensed.\[2\]
- **Repeating "up to 678%" ntsync gains.** Those were measured against vanilla Wine.\[16\]\[17\] Also wrong: claiming ntsync was merged in January 2026.
- **Telling players they can fix anti-cheat themselves.** Enablement is done by the developer, and kernel-mode anti-cheat cannot run under Proton.\[8\]\[112\]
- **Still setting `PROTON_ENABLE_HDR` on GE-Proton 11-9 and later.** It is no longer required.\[66\]
- **Enforcing Restricted PSS on existing namespaces without a dry run.** Default Pods fail Restricted.\[51\]
- **AI-generated Terraform is valid but insecure.** A study reported by a secondary source (ajayk.sh, citing arXiv 2608.02672) found Claude Opus 4 reached "23.1% Checkov compliance" even with a security prompt. Its conclusion: "Validity and security turned out to be largely independent." Run TFLint, a scanner, and a human review of the plan.\[98\]

## 8. Sources and licences

Only CIS's licence was verified in this run. All other licences are marked "not verified". Where a licence is not verified, the safe course is: quote briefly with a link, paraphrase freely with attribution, and do not adapt code.

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| CIS Benchmarks (PDF) | CC BY-NC-SA 4.0 (verified)\[2\] | Brief, with link | Yes | **No** (NC and SA are incompatible with Apache-2.0) | "CIS® Benchmark name and version, cisecurity.org" |
| CIS blog posts | not verified | Brief | Yes | No | Title, URL, date |
| NSA/CISA Hardening Guide | US government work; not verified | Yes | Yes | YAML examples likely OK; confirm | NSA/CISA, v1.2, Aug 2022 |
| kubernetes.io docs | not verified this run | Brief | Yes | Only after the licence is confirmed | Page URL |
| helm.sh blog and docs | not verified | Brief | Yes | No, until checked | helm.sh URL, date |
| opentofu.org docs; OpenTofu repo | not verified | Brief | Yes | No, until checked | URL |
| AWS docs | not verified | Brief | Yes | No, until checked | "AWS documentation", URL |
| Microsoft Learn | not verified | Brief | Yes | No, until checked | URL |
| Google Cloud docs | not verified | Brief | Yes | No, until checked | URL |
| Steam Support / Steamworks / Steam news | Valve; not verified | Brief | Yes | n/a | URL |
| ValveSoftware/Proton releases | not verified | Brief | Yes | n/a | Release tag URL |
| docs.bazzite.gg; Universal Blue Discourse | not verified | Brief | Yes | Commands are trivial facts | URL |
| Fedora wiki | not verified | Brief | Yes | n/a | URL |
| Secondary (GamingOnLinux, Phoronix, XDA, DistroWatch, TechSpot, Wikipedia, blogs, GitHub issues and PRs) | All rights reserved unless stated; Wikipedia CC BY-SA (not verified) | Brief | Yes | No | Mark "secondary", with URL and date |

## 9. Not found, contested, not covered

**Not found**
- **Linux gaming:**
  - How Steam chooses a Proton version, and where GE-Proton installs
  - ProtonDB's methodology
  - An anti-cheat status tracker
  - Bazzite's Secure Boot steps
  - Heroic and Bottles versions
  - The state of gamescope and MangoHud
  - Shader cache and VRR fixes
  - Proton's support policy and next release dates
- **Kubernetes and IaC:**
  - Kustomize's version
  - OPA's version
  - Pulumi, Bicep and CDK versions
- **Cloud:**
  - Identity and workload identity federation guidance
  - Azure and Google Cloud encryption defaults
  - Egress and cloud-migration guidance

**Contested**
- **Bazzite's Fedora base:** DistroWatch's excerpt says Fedora 43 (probably recycled text), while TechSpot and the version number say 45.\[11\]\[12\]
- **Checkov's latest version:** 3.4.11 (PyPI, released 25 Nov 2026) or 3.4.14 (GitHub search snippet, "Latest Dec 1, 2026", unconfirmed because the repo page did not render).
- **ntsync's merge date:** January 2025 (GamingOnLinux) against January 2026 (abit.ee, digitnaut).\[17\]\[49\]\[50\] The 2025 date is better supported.
- **CIS Kubernetes version in scanners:** v1.10 (atmosly), v1.12 (Microsoft's AKS attestation) and v2.x (CIS).\[19\]\[63\]\[64\]

**Not covered** (no primary text retrieved in this run)
- **Kubernetes:** resource requests and limits, probes, NetworkPolicy, Secrets encryption at rest, RBAC least privilege, image digest pinning
- **IaC:** state storage and locking, `terraform test`/`tofu test`, module versioning, drift detection, when to use Pulumi, Bicep or CDK

Recommend a follow-up run, R15c, that fetches kubernetes.io, developer.hashicorp.com and opentofu.org directly.

## Sources

1. [CIS Benchmarks](https://learn.cisecurity.org/benchmarks)
2. [Terms of Use for Non-Member CIS Products](https://www.cisecurity.org/terms-of-use-for-non-member-cis-products)
3. [Create, edit, or delete budgets and budget alerts | Cloud Billing | Google Cloud Documentation](https://docs.cloud.google.com/billing/docs/how-to/budgets)
4. Microsoft Learn
5. [Proton (software)](<https://en.wikipedia.org/wiki/Proton_(software)>)
6. [Valve Drops Proton 11.0-1: Wine 11.0 Upgrade, EA Fixes, and Expanded Game Support](https://www.linuxcompatible.org/story/valve-drops-proton-1101-wine-110-upgrade-ea-fixes-and-expanded-game-support/)
7. [Matériel Steam et Proton (Steamworks Documentation)](https://partner.steamgames.com/doc/steamhardware/proton?language=french)
8. [SteamOS Anti-Cheat Problems Explained](https://www.vpnunlimited.com/help/gaming/steamos-anti-cheat-problem)
9. [Steam Machine Multiplayer and Anti-Cheat Guide](https://steamgamer.com/articles/machine/steam-machine-anti-cheat-multiplayer/)
10. [Steam Support :: Steam Deck - Software Info & Troubleshooting Guide](https://help.steampowered.com/en/faqs/view/7DD4-C618-182E-0E49)
11. [Distribution Release: Bazzite 45.20261104 (DistroWatch.com News)](https://distrowatch.com/?newsid=13023)
12. [Bazzite Gaming OS Download - TechSpot](https://www.techspot.com/downloads/7796-bazzite-gaming-os.html)
13. [Rollbacks - Bazzite Documentation](https://docs.bazzite.gg/Installing_and_Managing_Software/Updates_Rollbacks_and_Rebasing/rolling_back_system_updates/)
14. [Bazzite Fall Update: Fedora 43, Xbox Allies, Legion Go 2, Nvidia GTX - Bazzite - Universal Blue](https://universal-blue.discourse.group/t/bazzite-fall-update-fedora-43-xbox-allies-legion-go-2-nvidia-gtx/10948)
15. [Changes/NTSYNC - Fedora Project Wiki](https://fedoraproject.org/wiki/Changes/NTSYNC)
16. [Linux gaming is getting faster because Windows APIs are becoming Linux kernel features](https://www.xda-developers.com/linux-gaming-is-getting-faster-because-windows-apis-are-becoming-linux-kernel-features/)
17. [Linux embeds Windows NT synchronisation mechanisms directly in the kernel — gaming performance up to 678%](https://abit.ee/en/soft/operating-systems/linux-ntsync-wine-11-proton-11-gaming-performance-linux-kernel-windows-2026-en)
18. [NTSync Lands in Linux 6.14:How a Kernel Driver Changed Windows Gaming on Linux Forever](https://pbxscience.com/ntsync-lands-in-linux-6-14how-a-kernel-driver-changed-windows-gaming-on-linux-forever/)
19. [CIS Benchmarks November 2026 Update](https://www.cisecurity.org/insights/blog/cis-benchmarks-november-2026-update)
20. [CIS Benchmarks June 2026 Update](https://www.cisecurity.org/insights/blog/cis-benchmarks-june-2026-update)
21. [CIS Benchmarks January 2026 Update](https://www.cisecurity.org/insights/blog/cis-benchmarks-january-2026-update)
22. [National Security Agency Cybersecurity and Infrastructure Security Agency](https://media.defense.gov/2022/Aug/29/2003066362/-1/-1/0/CTR_KUBERNETES_HARDENING_GUIDANCE_1.2_20220829.PDF)
23. [Helm 4.3: what changed and how to upgrade](https://www.k8wiz.com/articles/helm-4-3-what-changed-and-how-to-upgrade)
24. [Helm 3 End of Life](https://helm.sh/blog/helm-v3-end-of-life/)
25. [Ephemerality](https://opentofu.org/docs/language/ephemerality/)
26. [OpenTofu State File Encryption Overview](https://spacelift.io/blog/opentofu-state-encryption)
27. [Terraform Secrets in State: Ephemeral Values & Write-Only Args](https://scalr.com/learning-center/secrets-in-terraform-state)
28. [epic (deferred): more policy engines: TFLint in tf-check, Checkov and Trivy over the plan · Issue #169 · INTENTIUS/terragucci · GitHub](https://github.com/INTENTIUS/terragucci/issues/169)
29. [Update round 2026-11-27: OpenTofu 1.13.10, Infracost 2.21.0, Checkov 3.4.11, base images, actions by gergodrazsdik · Pull Request #158 · gergodrazsdik/tf-review · GitHub](https://github.com/gergodrazsdik/tf-review/pull/158)
30. [ci: TFLint 0.66.0, typos 1.52.2, Checkov 3.4.5, k6 2.4.0, markdownlint-cli2 0.24.1 by gergodrazsdik · Pull Request #434 · gergodrazsdik/weesite · GitHub](https://github.com/gergodrazsdik/weesite/pull/434)
31. [Latest Trivy version: v0.76.2 · What's New](https://whatsnew.fyi/product/trivy/latest)
32. [CIS Microsoft Azure Benchmarks](https://www.cisecurity.org/benchmark/azure)
33. [CIS Amazon Web Services Benchmarks](https://www.cisecurity.org/benchmark/amazon_web_services)
34. [CIS AWS Foundations Benchmark in Security Hub CSPM - AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/cis-aws-foundations-benchmark.html)
35. [Microsoft cloud security benchmark introduction](https://learn.microsoft.com/en-us/security/benchmark/azure/introduction)
36. [Viewing recent management events with the console - AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events-console.html)
37. [Resource Manager audit logging | Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/docs/audit-logging)
38. [Using server-side encryption with Amazon S3 managed keys (SSE-S3) - Amazon Simple Storage Service](https://docs.aws.amazon.com/us_en/AmazonS3/latest/userguide/UsingServerSideEncryption.html)
39. [How to Set an AWS Budget to Control Your Cloud Costs ⚡🚀🚀🚀](https://builder.aws.com/content/3J1zRxVS5SwfbWP3IB1uvv4Rtpf)
40. [AWS Budgets and Billing Alerts: Setup Guide](https://www.epifive.com/blog/aws-budgets-billing-alerts-setup)
41. [GE-Proton 11-15 out with DXVK v3.2 and numerous bug fixes for Windows games on SteamOS / Linux](https://www.gamingonlinux.com/2026/11/ge-proton-11-15-out-with-dxvk-v3-2-and-numerous-bug-fixes-for-windows-games-on-steamos-linux/)
42. [GE-Proton 11-16 brings upgrades for DXVK, VKD3D-Proton and more Wayland fixes](https://www.gamingonlinux.com/2026/12/ge-proton-11-16-brings-upgrades-for-dxvk-vkd3d-proton-and-more-wayland-fixes/)
43. [GE-Proton: version 11-12 with new Wine, DXVK and VKD3D-Proton released](https://playingtux.com/en/articles/2026/11/ge-proton11-12-released/)
44. [Image Variants and Selection](https://deepwiki.com/ublue-os/bazzite/1.1-image-variants-and-selection)
45. [Steam-hardware en Proton (Steamworks Documentation)](https://partner.steamgames.com/doc/steamhardware/proton?language=dutch)
46. [Enabling EAC Support Through Proton Is Even Easier](https://boilingsteam.com/enabling-eac-support-on-linux-now-easier/)
47. [Steamworks Development - Update on BattlEye + Proton support - Steam News](https://store.steampowered.com/news/group/4145017/view/3104663180636096966)
48. [Steamworks Development - Steam Deck Anti-Cheat Update - Steam News](https://store.steampowered.com/news/group/4145017/view/3137321254689909033)
49. [NTSYNC Linux Gaming: What It Is and Why It Changes Everything in 2026](https://www.digitnaut.com/2026/05/ntsync-linux-gaming.html)
50. [NTSYNC for Proton / Wine now in Linux kernel 6.14 that "Should make many SteamOS users happy"](https://www.gamingonlinux.com/2025/01/ntsync-for-proton-wine-now-in-linux-kernel-6-14-that-should-make-many-steamos-users-happy/)
51. [What are Pod Security Standards and Pod Security Admission?](https://cloudfleet.ai/learning/kubernetes-security/what-are-pod-security-standards/)
52. [Kubernetes Pod Security Standards: A Complete Guide](https://devopsil.com/articles/kubernetes-pod-security-standards-complete-guide)
53. [Pod Security Standards on Kubernetes: PSS Setup](https://computingforgeeks.com/kubernetes-pod-security-standards/)
54. [kindatechnical()](https://kindatechnical.com/kubernetes-fundamentals/lesson-72-pod-security-standards-enforcing-restricted-baseline-and-privileged-profiles.html)
55. [Kubernetes Pod Security Standards Explained (Restricted, Baseline, Privileged) - k8s.guide](https://www.k8s.guide/security/psa/)
56. [opentofu/docs/state\_encryption.md at main · opentofu/opentofu · GitHub](https://github.com/opentofu/opentofu/blob/main/docs/state_encryption.md)
57. [Using server-side encryption with Amazon S3 managed keys (SSE-S3) - Amazon Simple Storage Service](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html)
58. [CIS Benchmarks](https://portal.cisecurity.org/benchmarks)
59. [Enterprise foundations blueprint | Cloud Architecture Center | Google Cloud Documentation](https://docs.cloud.google.com/architecture/blueprints/security-foundations)
60. [AWS Foundational Security Best Practices standard in Security Hub CSPM - AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/fsbp-standard.html)
61. [Helm v4: changes, breaking changes and migration from Helm v3](https://www.stephane-robert.info/en/docs/conteneurs/orchestrateurs/tools/helm/helm-v4-migration/)
62. [CIS Benchmarks May 2026 Update](https://www.cisecurity.org/insights/blog/cis-benchmarks-may-2026-update)
63. [CIS Kubernetes Benchmark: Practical Implementation Guide](https://atmosly.com/blog/cis-kubernetes-benchmark)
64. [The CIS Kubernetes Benchmark as Evidence, Not a Checklist](https://stribog.com/blog/cis-kubernetes-benchmark-kube-bench-hardening-audit-evidence)
65. [Proton 11.0-1 Released To Advance Valve's Steam Play For The Best Linux Experience Yet - Phoronix](https://www.phoronix.com/news/Proton-11.0-1)
66. [GE-Proton 11-9 arrives with improvements for Video Playback, Wayland, Controllers and more](https://www.gamingonlinux.com/2026/10/ge-proton-11-9-arrives-with-improvements-for-video-playback-wayland-controllers-and-more/)
67. [DXVK](https://en.wikipedia.org/wiki/DXVK)
68. [Release Proton 10.0-1f (beta) · ValveSoftware/Proton · GitHub](https://github.com/ValveSoftware/Proton/releases/tag/proton-10.0-1f)
69. [Release Proton 10.0-3 · ValveSoftware/Proton · GitHub](https://github.com/ValveSoftware/Proton/releases/tag/proton-10.0-3)
70. [Fedora Linux release history](https://en.wikipedia.org/wiki/Fedora_Linux_release_history)
71. [Bazzite Linux Gaming Distribution Updates to Version 43.20260309 — Lunar Computer](https://lunar.computer/bazzite-linux-gaming-distribution-updates-to-20260309)
72. [CTR KUBERNETES HARDENING GUIDANCE 1.2 20220829](https://media.defense.gov/2022/Aug/29/2003066362/1/1/0/CTR_KUBERNETES_HARDENING_GUIDANCE_1.2_20220829.PDF)
73. [Amazon EKS Version End of Life: 14 Months of Standard Support, Then the Bill Is the Notification](https://endoflife.ai/article-amazon-eks-eol)
74. [Kubernetes 1.34 End of Life: What Actually Happens on EKS, GKE, and AKS](https://radarhq.io/blog/kubernetes-1-34-end-of-life)
75. [Working with CloudTrail event history - AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
76. [Best practices for AWS Budgets - AWS Cost Management](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-best-practices.html)
77. [Valve Proton 11 released, adds support for Resident Evil and Dino Crisis - VideoCardz.com](https://videocardz.com/newz/valve-proton-11-released-adds-support-for-resident-evil-and-dino-crisis)
78. [Valve Proton 11.0-1 stable release delviers improvements to game compatibility on Linux - PC Masters](https://www.pcmasters.net/news/133716113-valve-proton-11-0-1-stable-release-delviers-improvements-to-game-compatibility-on-linux.html)
79. [Proton 11.0-3 Release: Valve Ships Major Windows-to-Linux Compatibility Update for Steam Deck](https://www.linuxcompatible.org/story/proton-1103-release-valve-ships-major-windowstolinux-compatibility-update-for-steam-deck)
80. [KDE Linux Enables NTSYNC by Default for Smoother Windows Gaming on Wine and Proton](https://pbxscience.com/kde-linux-enables-ntsync-by-default-for-smoother-windows-gaming-on-wine-and-proton/)
81. [Bazzite Setup: 6 Editions, 13 Steps, 30 Min \[2026\]](https://shattered.io/bazzite-setup-guide/)
82. [Bazzite Rollback and Rebase Guide: Undo Updates Safely](https://gamingpcguru.com/bazzite-rollback-and-rebase-guide/)
83. [Release 43.20260210: Stable (F43.20260210) · ublue-os/bazzite · GitHub](https://github.com/ublue-os/bazzite/releases/tag/43.20260210)
84. [Bazzite vs. Nobara (2026): Which Gaming Linux Distro Should You Choose? - sudowheel.com](https://sudowheel.com/bazzite-vs-nobara.html)
85. [Bazzite (operating system)](<https://en.wikipedia.org/wiki/Bazzite_(operating_system)>)
86. [bazzite-nvidia/README.md at main · jarjarfinks/bazzite-nvidia · GitHub](https://github.com/jarjarfinks/bazzite-nvidia/blob/main/README.md)
87. [NTSYNC on Linux 6.14: frame stutter fix with Wine 11.0 and Proton 11 beta](https://lilting.ch/en/articles/linux-gaming-ntsync-kernel-windows-api)
88. [Pod Security Standards](https://cloudsecdocs.com/containers/theory/secure_components/pod_security_standards/)
89. [Helm 4.1 - What's New, Release History & EOL — VersionLog](https://versionlog.com/helm/4.1/)
90. [Helm 4 Migration Guide: What's New and How to Upgrade](https://www.matthewswong.com/en/blog/helm-4-migration-guide/)
91. [Helm 3 End of Life](https://daily.dev/posts/helm-3-end-of-life-ggtvs9oag)
92. [Migrating Helm 3 to Helm 4: Breaking Changes](https://wz-it.com/en/knowledge/kubernetes/migrate-helm-3-to-helm-4/)
93. [Kubernetes 1.34 Hit End of Life on EKS: Find Every Affected Cluster Before the 6x Bill Lands - Qovery Blog](https://www.qovery.com/blog/kubernetes-1-34-eks-end-of-life-extended-support-6x-cost-audit)
94. [State Encryption in OpenTofu: How It Works and How to Roll It Out - DEV Community](https://dev.to/jjoyneriv/state-encryption-in-opentofu-how-it-works-and-how-to-roll-it-out-2fj2)
95. [How to Use OpenTofu State Encryption](https://oneuptime.com/blog/post/2026-02-23-use-opentofu-state-encryption/view)
96. [Encrypting Terraform State at the Source With OpenTofu State](https://devopsaitoolkit.com/blog/encrypting-terraform-state-at-the-source-with-opentofu-state-encryption/)
97. [OpenTofu Ephemeral Resources and Write-Only Attributes](https://www.matthewswong.com/en/blog/opentofu-ephemeral-resources-write-only-attributes/)
98. [AI-Generated Terraform in 2026: Benchmarks, Failure Modes, Guardrails · Ajay Kumar](https://www.ajayk.sh/blog/llms-writing-infrastructure-code-safely-2026/)
99. [AWS Security Hub - User Guide](https://docs.aws.amazon.com/pdfs/securityhub/latest/userguide/securityhub.pdf)
100. [CIS AWS Foundations Benchmark v5.0.0 in Security Hub CSPM - What Each Control Checks and What Is Left to You](https://hidekazu-konishi.com/entry/cis_aws_foundations_benchmark_in_security_hub_cspm.html)
101. [The Microsoft cloud security benchmark in Microsoft Defender for Cloud - Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance)
102. [Microsoft Cloud Security Benchmark v2: Domains and Mapping](https://nhimg.org/microsoft-cloud-security-benchmark-guide)
103. [CIS Google Cloud Platform Foundation Benchmark 5.0 ... - NCP](https://ncp.nist.gov/checklist/1282)
104. [CIS Microsoft Azure Foundations Benchmark (7.0.0) - NCP](https://ncp.nist.gov/checklist/1371)
105. [CloudTrail concepts - AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html)
106. [Best practices for Cloud Audit Logs | Cloud Logging | Google Cloud Documentation](https://docs.cloud.google.com/logging/docs/audit/best-practices)
107. [Default encryption FAQ - Amazon Simple Storage Service](https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html)
108. [How to set up AWS budget alerts - DEV Community](https://dev.to/codelevel/how-to-set-up-aws-budget-alerts-39al)
109. [AWS Budget Alerts Explained - Unified Path Media](https://unifiedpathmedia.com/finops-budgets-and-billing-alerts-in-10-minutes/)
110. [Google Cloud Spending Limit: How to Cap Billing for Real](https://leanopstech.com/blog/google-cloud-spending-limit/)
111. [Kubernetes 1.37 on EKS, AKS, and GKE: Upgrade Deadlines and Support Costs in 2026 - DEV Community](https://dev.to/saaro_net/kubernetes-137-on-eks-aks-and-gke-upgrade-deadlines-and-support-costs-in-2026-1ld7)
112. [How to Test Proton Compatibility Without Buying a Steam Machine](https://www.strayspark.studio/blog/test-proton-compatibility-without-steam-machine-2026)
