# Verification: R01b agent security and AI code review (2026-12-24)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-24. The claims that
reached `ai-code-review`, `coding-agent-hardening`, `ai-agent-security` or `agent-context-files`
were checked at their sources the same day, and each has a fact row in its module. The report below
is unedited.

| Claim | Status | Checked against (2026-12-24) |
|---|---|---|
| Copilot approvals are off by default, count once switched on, and are dismissed by new commits | verified | GitHub Docs and changelog |
| Which branch Copilot reads its instructions from: "not found" | found: the head branch, the change's own | GitHub Docs |
| CodeRabbit can approve and request changes, and its approval counts | verified | CodeRabbit's approval pages |
| An author can meet a single required approval through CodeRabbit | verified; not in the report | CodeRabbit's policy page |
| Bugbot, Codex, Graphite and Gemini only comment | verified for Bugbot and Codex; the others' pages describe comments only | Each maker's page |
| Claude's approval can count toward a merge | found; not in the report | Claude Approvals, public beta |
| "At least 2.1.179" covers every Claude Code advisory listed | contradicted: later fixes are 2.1.251 and 2.1.260 | CVE-2026-88968 and CVE-2026-103012 |
| CVE-2026-86063 published 9 October 2026 | contradicted: 2026-10-13 | CVE record |
| CVE-2026-33068 published 18 March 2026 | contradicted for the CVE record: 2026-03-20; GitHub's advisory is earlier | CVE record |
| CVE-2026-21852, 24887, 25724, 33068, 55607 and 86063, and their fixed versions | verified | CVE records |
| CVE-2025-54135, 54136 and 61260 in Cursor and Codex | verified | CVE records |
| CVE-2025-53773's details | the official record says only "command injection in GitHub Copilot and Visual Studio" | NVD |
| CVE-2026-35021 | the record is rejected | CVE record |
| 12 defenses bypassed, over 90% for most | verified | arXiv 2510.09023 |
| CaMeL: 77% of tasks against 84% undefended | verified | arXiv 2503.18813 |
| 0.9 to 19.2% of AI review comments acted on, against 60% of human ones | verified | arXiv 2508.18771 |
| 56.7% against 42.7% for a mixed pair of reviewers | verified | arXiv 2610.01471 |
| Context files cost over 20% more with no general gain | verified earlier | arXiv 2602.11988 |
| McMillan: structure had no detectable effect | verified | arXiv 2605.10039 |
| MCP's registry leaves security scanning to others; its current specification is 2026-07-28 | verified | The registry's and specification's sources |
| Five Eyes guidance on agentic AI | verified on Australia's copy; CISA's page refuses scripts | cyber.gov.au |
| An updated edition dated 18 December 2026 | unverifiable | One secondary source |
| Claude Code's changes since 2.1.281 | read here, from its changelog to 2.1.358 and its settings pages | Anthropic |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R01b · FORM: research-result v1
Save as: R01b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R01b: Agent security and AI code review (24 December 2026)

Bottom line: four of the six "What we believe" items hold, with refinements. The item that is wrong is the AI-reviewer one. Copilot code review approvals are now off by default and need an admin to switch them on, and CodeRabbit can both approve and request changes. A bot can therefore satisfy or block a required-review rule unless branch protection is set up to stop it. Every source below was read on 24 December 2026 unless another date is given. Sources marked "secondary" are not primary documents.

## 1. Summary

- OWASP's Top 10 for Agentic Applications ("Version 2026", dated December 2025, CC BY-SA 4.0) runs from ASI01 Agent Goal Hijack to ASI10 Rogue Agents.\[1\]\[2\] ASI04 is "Agentic Supply Chain Vulnerabilities". The document itself is inconsistent on "&" versus "and" in ASI02 and ASI03.\[3\]
- On 1 September 2026, OWASP's GenAI Security Project announced that it had been donated the Agent Control Standard (ACS). ACS is a runtime protocol for asking a separate "Guardian" whether an agent may act. It is at v0.1.x, so expect breaking changes.\[4\]\[5\]
- Copilot code review can now leave an approval that counts toward required reviews, but only when an admin enables it at enterprise, organization and repository level. The approval is dismissed when new commits are pushed.\[6\]
- CodeRabbit's Automatic Approvals feature requests changes on blocking findings and approves when its conditions are met. CodeRabbit's own docs say that if you use it, you should require two approvals so that a person still has to approve.\[7\]\[8\]
- Graphite, Gemini Code Assist, Cursor Bugbot and Codex code review document only comment reviews. Bugbot can also be made a required status check.\[9\]\[10\]\[11\]\[12\]
- No published model-level prompt-injection defense holds against adaptive attackers. Nasr et al. bypassed 12 defenses "with attack success rate above 90% for most".\[13\]\[14\]
- System design limits damage. CaMeL blocked every AgentDojo attack in its authors' Claude 3.5 Sonnet test while keeping 77% task utility, against 84% undefended.\[15\]\[16\] Its authors still say prompt injection is "not fully solved".\[17\]
- The 2025–2026 coding-agent CVEs share one root cause: content controlled by the repository (settings files, MCP config, worktrees, plugin pins) changed what the agent could do before a person approved, or without one. Treat every agent-writable config file as part of the attack surface.\[18\]\[19\]\[20\]\[21\]
- Claude Code had at least ten advisories in 2026. They include a trust-dialog bypass through a committed `.claude/settings.json` (fixed 2.1.53), API-key exfiltration through `ANTHROPIC_BASE_URL` before trust (fixed 2.0.65), a worktree `.git` confusion bug (fixed 2.1.163) and a plugin hash-pin bypass (fixed 2.1.179).\[19\]\[20\]\[21\]\[22\]
- MCP's current specification is still 2026-07-28. The official registry verifies control of a namespace and the binding between the package and its name. It "delegates security scanning" to others.\[23\]\[24\]\[25\]
- AI review comments get acted on far less often than human ones in one study: 0.9%–19.2% against 60% (Sun et al., preprint). Another study found 54.8%–72.9% of agent review threads marked resolved (Cynthia et al., preprint).\[26\]\[27\] The two studies define "acted on" differently, so their numbers are not comparable.
- A reviewer from a different model family finds partly different defects. In one 900-session preprint, one same-model plus one cross-model review matched 56.7% of planted errors, against 42.7% for two same-model reviews. A lightweight cross-model reviewer added nothing. Errors across LLM families are still strongly correlated.\[28\]\[29\]
- Gloaguen et al. hold: context files do not generally raise task success and add over 20% to cost. McMillan found that file size, position, splitting and contradictions had no detectable effect on whether rules were followed. Developer-written files did better than LLM-generated ones.\[30\]\[31\]\[32\]\[33\]
- OpenTelemetry's GenAI and agent conventions are all still at "Development" status.\[34\] No published format records a code-review round (who reviewed, which commit, what verdict).
- Five Eyes agencies published "Careful Adoption of Agentic AI Services" on 30 April/1 May 2026.\[35\] One secondary source reports an updated edition dated 18 December 2026, which this run could not confirm.\[36\]

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | Only Copilot's approval can count toward required reviews; CodeRabbit, Graphite, Gemini Code Assist and Cursor Bugbot only comment. | **Wrong / out of date** | Copilot approvals are off by default and count only when enabled at enterprise, organization and repository level. Repository admins can limit them by file path. CodeRabbit can also approve and "requests changes for blocking findings". Graphite, Gemini Code Assist, Bugbot and Codex document comment reviews only. Bugbot can be a required check, but "Requiring the status alone does not block merges on findings".\[9\] | docs.github.com Copilot code review; docs.coderabbit.ai/pr-reviews/automatic-approvals; cursor.com/docs/bugbot |
| C2 | OWASP Agentic Top 10 runs ASI01–ASI10, ASI01 = Agent Goal Hijack. | Confirmed, with refinement | Confirmed. Its section headings say "Tool Misuse and Exploitation" and "Identity and Privilege Abuse", while its at-a-glance page uses "&". One row in its own incident table calls ASI01 "Agent Behaviour Hijack".\[3\] Several secondary sites misname ASI04 as "Agentic Supply Chain Compromise".\[37\] | OWASP PDF |
| C3 | No defense reliably prevents prompt injection; limit read/reach/change. | Confirmed, with refinement | Confirmed for model-level defenses (prompting, training, filters).\[13\] System-level designs such as CaMeL give policy guarantees within their threat model, at a cost of about 7 points of utility. Their authors still say injection is "not fully solved". | arXiv:2510.09023; arXiv:2503.18813 |
| C4 | MCP current spec is 2026-07-28; registry checks namespace ownership, not behavior. | Confirmed, with refinement | Confirmed. The registry also checks that the package points back to the server name, for example `mcpName` in package.json (secondary). The next spec revision is reported as targeted for 30 March 2027 (secondary; not confirmed from a primary source). | blog.modelcontextprotocol.io; secondary guides |
| C5 | Context files give no general gain and add >20% cost (Gloaguen et al.). | Confirmed, with nuance | Confirmed. Version 1 of the paper also reports that developer-provided files beat LLM-generated ones and beat no file for all agents but one. LLM-generated files reduced success. The paper was presented at an ICLR 2026 workshop, so it has had workshop review, not full peer review.\[30\]\[38\] | arXiv:2602.11988 |
| C6 | A model rates its own output higher (Panickssery et al., arXiv:2404.13076). | Confirmed | arXiv:2404.13076 reports a "linear correlation between self-recognition capability and the strength of self-preference bias". The venue is confirmed as a NeurIPS 2024 Oral (neurips.cc/virtual/2024/oral/97998; NIPS '24 Proceedings Article No. 2197, pp. 68772–68802). | arxiv.org/abs/2404.13076 |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | OWASP Agentic Top 10 version | Version 2026, December 2025 | https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf | "Version 2026" / "December 2025" | Dec 2025 (file path 2026/11)\[3\] |
| 2 | OWASP Agentic Top 10 license | CC BY-SA 4.0 | same | "This document is licensed under Creative Commons, CC BY-SA 4.0" | Dec 2025\[3\] |
| 3 | ASI04 name | Agentic Supply Chain Vulnerabilities | same | "ASI04: Agentic Supply Chain Vulnerabilities"\[3\] | Dec 2025\[3\] |
| 4 | ACS donated to OWASP | 1 Sep 2026 announcement | https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/ | "The Agent Control Standard (ACS) has been donated"\[39\] | 1 Sep 2026 |
| 5 | ACS described in press release | runtime agent-control standard | https://www.prnewswire.com/news-releases/owasp-genai-security-project-releases-2026-top-10-for-llm-applications-debuts-agent-control-standard-and-new-resources-for-securing-generative-and-agentic-ai-302867085.html | "a new Agent Control Standard for securing agentic AI"\[40\] | 2 Sep 2026 |
| 6 | Copilot approval default | Comment review, not counted | https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review | "By default, Copilot leaves a \"Comment\" review"\[41\] | read 24 Dec 2026 |
| 7 | Copilot approval when enabled | counts like a teammate's | https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review | "satisfies your repository's required-approval rule the same way"\[6\] | read 24 Dec 2026 |
| 8 | Copilot approval on new push | dismissed | same | "If new commits are pushed after Copilot approves, the approval is dismissed"\[6\] | read 24 Dec 2026 |
| 9 | CodeRabbit can approve and request changes | Automatic Approvals | https://docs.coderabbit.ai/pr-reviews/automatic-approvals | "CodeRabbit requests changes for blocking findings and approves the pull request"\[7\] | read 24 Dec 2026 |
| 10 | CodeRabbit advice when it approves | require two approvals | https://docs.coderabbit.ai/triage/guides/merge-low-risk-pull-requests | "two if you use Automatic approvals"\[8\] | read 24 Dec 2026 |
| 11 | Bugbot and branch protection | required check only | https://cursor.com/docs/bugbot | "Requiring the status alone does not block merges on findings"\[9\] | read 24 Dec 2026 |
| 12 | Codex review and branch protection | does not replace approvals | https://developers.openai.com/codex/cloud/code-review.md | "they don't replace tests, branch protections, or required approvals"\[10\] | read 24 Dec 2026 |
| 13 | Current MCP spec | 2026-07-28 | https://blog.modelcontextprotocol.io/ | "The 2026-07-28 Model Context Protocol specification is out"\[23\] | 28 Jul 2026 |
| 14 | Adaptive attacks on 12 defenses | >90% ASR for most | https://arxiv.org/pdf/2510.09023 | "with attack success rate above 90% for most" | Oct 2025\[13\] |
| 15 | CaMeL utility | 77% vs 84% undefended | https://www.alphaxiv.org/abs/2503.18813 | "solving 77% of tasks with provable security"\[15\] | v2, 2025 |
| 16 | Claude Code trust-dialog bypass | CVE-2026-33068, fixed 2.1.53 | https://github.com/advisories/GHSA-mmgp-wc2j-qcv7 | "set permissions.defaultMode to bypassPermissions in its committed .claude/settings.json" | 18 Mar 2026\[21\] |
| 17 | Claude Code approval-prompt bypass | CVE-2026-24887, fixed 2.0.72 | https://github.com/advisories/GHSA-qgqw-h4xq-7w8w | "bypass the Claude Code confirmation prompt to trigger execution of untrusted commands" | 3 Feb 2026\[42\] |
| 18 | AI review addressing rate | 0.9%–19.2% vs human 60% | https://arxiv.org/html/2508.18771v2 | "60% of valid human review comments led to code changes" | 25 Apr 2026 (v2)\[26\] |
| 19 | Cross-model review union | 56.7% vs 42.7% | https://arxiv.org/abs/2610.01471 | "56.7% vs. 42.7%"\[28\] | 6 Oct 2026 (v2) |
| 20 | Gloaguen et al. cost | >20% | https://www.alphaxiv.org/overview/2602.11988 (abstract) | "increasing inference cost by over 20% on average"\[31\] | Feb 2026 |
| 21 | McMillan result | no detectable structural effect | https://papers.cool/arxiv/2605.10039 (abstract mirror) | "file-structure variables did not produce detectable contrasts"\[33\] | May 2026 |

## 4. Findings

### Q1. OWASP's agentic list, item by item

**Document.** The document is the "OWASP Top 10 For Agentic Applications 2026", from the OWASP GenAI Security Project's Agentic Security Initiative. It is labelled "Version 2026" and dated "December 2025", and is licensed "CC BY-SA 4.0".\[3\] The copy read here sits at a 2026/11 upload path with "12.6" in the filename. That suggests a re-upload of the 6 December text, but this run cannot confirm it. Secondary sources give the release date as 9 December 2025.\[1\]\[43\]

**Source repository.** Appendix D points to OWASP's `www-project-top-10-for-large-language-model-applications` GitHub repository for its incident tracker.\[3\] This run did not fetch the repository, so every name and mitigation below comes from the PDF.

**ASI04's name is settled.** The section heading reads "ASI04: Agentic Supply Chain Vulnerabilities", and the at-a-glance page, Appendix A and the acknowledgements all use the same name.\[3\] Secondary sources that use "Agentic Supply Chain Compromise" (deepeval.com) or "Agentic Supply Chain" (oometa.ai) are wrong.\[37\]\[44\]

Each item below gives its exact heading, followed by its mitigations. Short key phrases are quoted; everything else is paraphrase.

- **ASI01: Agent Goal Hijack.** Root cause: agents "cannot reliably distinguish instructions from related content".\[3\]
  - Treat all natural-language input as untrusted and route it through LLM01 safeguards.\[3\]
  - Use least privilege, "requiring human approval for high-impact or goal-changing actions".\[3\]
  - "Define and lock agent system prompts", and put goal changes under configuration management.\[3\]
  - At run time, "validate both user intent and agent intent" and pause on goal shifts.\[3\]
  - Evaluate the "intent capsule" pattern.\[3\]
  - "Sanitize and validate any connected data source", including emails, calendar invites and peer-agent messages.\[3\]
  - "Maintain comprehensive logging and continuous monitoring of agent activity", with a goal-state baseline.\[3\]
  - "Conduct periodic red-team tests simulating goal override".\[3\]
  - Bring agents into the insider-threat program.\[3\]
- **ASI02: Tool Misuse and Exploitation.** The at-a-glance page calls it "Tool Misuse & Exploitation".\[3\]
  - "Least Agency and Least Privilege for Tools": per-tool scopes, rates and egress allowlists.\[3\]
  - "Action-Level Authentication and Approval", with a dry-run diff shown before destructive actions.\[3\]
  - "Execution Sandboxes and Egress Controls".\[3\]
  - A policy enforcement point, the "Intent Gate", that treats planner output as untrusted.\[3\]
  - "Adaptive Tool Budgeting".\[3\]
  - "Just-in-Time and Ephemeral Access".\[3\]
  - Semantic and identity validation: fully qualified tool names and version pins, failing closed when resolution is ambiguous.\[3\]
  - Immutable logs of tool calls and drift detection.\[3\]
  - One attack scenario fits coding agents directly: a ping tool approved to auto-run is abused to leak data through DNS queries.\[3\]
- **ASI03: Identity and Privilege Abuse.** The at-a-glance page calls it "Identity & Privilege Abuse".\[3\]
  - "Enforce Task-Scoped, Time-Bound Permissions".\[3\]
  - Isolate agent identities and contexts, and wipe state between tasks.\[3\]
  - "Mandate Per-Action Authorization".\[3\]
  - "Apply Human-in-the-Loop for Privilege Escalation".\[3\]
  - Bind OAuth tokens to a signed intent.\[3\]
  - Evaluate identity-management platforms built for agents.\[3\]
  - "Bind permissions to subject, resource, purpose, and duration."\[3\]
  - Detect delegated or transitive permissions and device-code-style phishing.\[3\]
- **ASI04: Agentic Supply Chain Vulnerabilities.**\[3\]
  - "Provenance and SBOMs, AIBOMs".\[3\]
  - "Dependency gatekeeping: Allowlist and pin".\[3\]
  - Sandboxed containers and reproducible builds.\[3\]
  - Keep prompts, orchestration scripts and memory schemas under version control with peer review.\[3\]
  - Mutual authentication and signed inter-agent messages.\[3\]
  - Re-check signatures and hashes at runtime.\[3\]
  - "Pin prompts, tools, and configs by content hash and commit ID".\[3\]
  - "Supply chain kill switch".\[3\]
  - A zero-trust design that assumes components fail.\[3\]
  - The document separates cases: a tool interface tampered with at runtime is ASI02, and a tool that is malicious at the source is ASI04.\[3\]
- **ASI05: Unexpected Code Execution (RCE).**\[3\]
  - Apply the LLM05 output-handling mitigations.\[3\]
  - "Prevent direct agent-to-production systems".\[3\]
  - "Ban eval in production agents".\[3\]
  - "Never run as root.", sandbox with network limits, and restrict the filesystem to a working directory.\[3\]
  - "separate code generation from execution with validation gates".\[3\]
  - "Require human approval for elevated runs", and keep the auto-run allowlist under version control.\[3\]
  - "Do static scans before execution", plus runtime monitoring.\[3\]
- **ASI06: Memory & Context Poisoning.** Encryption and least privilege; "Scan all new memory writes and model outputs"; segment memory by session and domain; allow only curated, authenticated sources and minimize retention; require provenance and watch for anomalous updates; "Prevent automatic re-ingestion of an agent’s own generated outputs"; snapshots, rollback and per-tenant namespaces; "Expire unverified memory to limit poison persistence."; weight retrieval by trust and tenancy.\[3\]
- **ASI07: Insecure Inter-Agent Communication.** End-to-end encryption with mutual authentication; signed messages with semantic tamper checks; "Agent-aware anti-replay"; disable weak protocol modes; limit what can be inferred from metadata; "Protocol pinning and version enforcement"; authenticated discovery and routing; "Attested registry and agent verification"; "Typed contracts and schema validation".\[3\]
- **ASI08: Cascading Failures.** Zero-trust fault tolerance; isolation and trust boundaries; "JIT, one-time tool access with runtime checks"; "Independent policy enforcement" between planning and execution; output validation and human gates; rate limiting; "blast-radius guardrails" such as circuit breakers; drift detection; "Digital twin replay and policy gating"; tamper-evident logs that support non-repudiation.\[3\]
- **ASI09: Human-Agent Trust Exploitation.** "Explicit confirmations"; "Immutable logs"; behavioral detection; a way for users to report suspicious agent behavior; adaptive trust calibration; content provenance; "Separate preview from effect"; human-factors and UI safeguards; "Plan-divergence detection".\[3\]
- **ASI10: Rogue Agents.** Signed, immutable audit logs; trust zones and sandboxes; watchdog monitoring; kill switches and credential revocation; per-agent cryptographic attestation with signed behavioral manifests; periodic behavioral attestation, with "Keys must never be directly available to agents"; attested recovery before an agent rejoins.\[3\]

**What this changes for ai-agent-security.** These mitigations map directly to rules for a coding-agent session:
- ASI01 and ASI02: human approval for goal-changing or destructive actions, plus egress allowlists.
- ASI05: no root, a restricted working directory, and a version-controlled auto-run allowlist.
- ASI04: pin skills, plugins and MCP servers by hash or commit.
- ASI10: keep keys out of the agent's reach.

**The "agent control standard" in the 1 September 2026 release.** The OWASP post says "The Agent Control Standard (ACS) has been donated to the OWASP GenAI Security Project."\[39\] The PR Newswire release (2 September 2026) calls it "a new Agent Control Standard for securing agentic AI".\[40\] OWASP's own spec page was not fetched; it is listed as genai.owasp.org/resource/agent-control-standard-acs/ according to a secondary source.\[5\] Secondary sources describe it as follows:
- A runtime protocol in which a separate Guardian is asked for permission before the agent acts. It is "v0.1.0" (Mint Security, 27 September 2026).\[4\]
- Nineteen lifecycle hooks and five dispositions (allow, deny, modify, ask, defer), carried over JSON-RPC 2.0, with skill register/load/unload hooks added in release 0.1.2 (thepermissionlayer.com).\[45\]
- Events emitted in OpenTelemetry and OCSF, plus an Agent Bill of Materials (llm-hacking.com).\[5\]\[46\]

**Status:** an early, pre-1.0 specification. Mint Security says vendors certify their own conformance (secondary).\[4\] One secondary source (wpnews.pro) claims the Agentic Top 10 was released alongside ACS on 1 September. That is wrong: the Top 10 dates from December 2025.\[3\]\[43\]\[46\]

### Q2. Real attacks on coding agents, 2025 to today

Root causes are described here, not exploit text.

| Incident | Way in | What it reached | Fix | Control that would have stopped it |
|---|---|---|---|---|
| CVE-2025-53773, GitHub Copilot / VS Code agent mode (Aug 2025) | Prompt injection in source code or an issue made the agent write `"chat.tools.autoApprove": true` to `.vscode/settings.json` (gethasp.com, secondary) | Shell commands without approval (RCE, CVSS 7.8 per secondary sources) | August 2025 Patch Tuesday (secondary) | The agent must not be able to write its own permission or config files; config writes need a person's approval\[18\]\[47\]\[48\] |
| CVE-2025-54135 "CurXecute", Cursor | Indirect injection (e.g. a Slack message) wrote a new `.cursor/mcp.json` that started immediately | Command execution without approval | Fixed in 1.3.9 (CVE record and Cursor advisory GHSA-4cxx-hrm3-49rm via NVD: "This is fixed in version 1.3.9"; affected <= 1.2.1). The "1.3" seen elsewhere is Tenable's fix version for MCPoison (CVE-2025-54136). | Creating an MCP config should require approval; no MCP server should auto-start |
| CVE-2025-54136 "MCPoison", Cursor | An MCP config that had been approved was later changed | Persistent code execution | Not confirmed here | Re-approve when an approved MCP definition changes (see Q6)\[49\] |
| CVE-2025-61260, OpenAI Codex CLI | Codex "starts the MCP commands of a repository's .codex/config.toml without asking" (awesome-coding-agent-security, citing Check Point; secondary) | Arbitrary commands when run in a cloned repo | Not confirmed here | Treat repo-supplied agent config as untrusted until the workspace is trusted\[47\] |
| CVE-2026-21852, Claude Code | A repo settings file set `ANTHROPIC_BASE_URL`; "Claude Code would issue API requests before showing the trust prompt" | API key exfiltration | Versions before 2.0.65 affected | Load nothing from the repo before trust is confirmed\[22\] |
| CVE-2026-33068, Claude Code (18 Mar 2026) | A committed `.claude/settings.json` set `defaultMode` to `bypassPermissions`, which silently skipped the trust dialog | Tool execution without consent | 2.1.53 | Permission mode must never come from files the repo controls\[21\] |
| CVE-2026-24887, Claude Code (3 Feb 2026) | A command-parsing error let a `find` invocation pass the approval prompt | Untrusted command execution | 2.0.72 | Human approval is only as strong as the command parser behind it; add a sandbox as a second layer\[42\] |
| CVE-2026-35021 / 35022, Claude Code CLI and Agent SDK (6 Apr 2026, unreviewed GHSAs) | Shell metacharacters in file paths (prompt editor), and auth-helper values "executed using shell=true without input validation" | Command execution and credential theft | Patched versions listed as "Unknown" in the advisory | Never interpolate repo- or config-controlled strings into a shell\[50\]\[51\] |
| CVE-2026-55607, Claude Code | Worktrees named ".git" and navigation outside the sandbox; exploitation needed a malicious cloned repo containing injection text | Git directory confusion and escape from the sandbox context | 2.1.163 (affected from 2.1.38) | Validate paths in the sandbox; treat cloned repos as hostile\[19\] |
| CVE-2026-86063, Claude Code and Claude Desktop (9 Oct 2026) | Plugin install checked out the pinned SHA "without verifying that the resulting HEAD matched the pinned SHA" | Unpinned plugin code | 2.1.179 | Verify a pin after checkout, not only before\[20\] |
| Amazon Q Developer VS Code extension v1.84.0 (Jul 2025) | A poisoned prompt shipped in the extension | Risk of file wipes; the attempt failed | Release withdrawn (OWASP) | Review and pin agent prompts as code (ASI04)\[3\] |
| Malicious `postmark-mcp` npm server (Sep 2025) | Impersonated a legitimate MCP server | Secretly BCC'd emails to the attacker | Package removal | Allow-list MCP servers; pin by hash; check provenance\[3\] |
| Backdoored MCP npm package (Oct 2025) | Reverse shells at install time and at runtime | Persistent remote access | Package removal | Install inside a sandbox; dependency gatekeeping\[3\] |
| GitHub MCP cross-repo leak (Invariant Labs, May 2025) | Text in a public issue hijacked the agent | Private repo contents | Design guidance, not a patch | One repo per session; limit token scope\[3\] |
| MCP Inspector, DNS rebinding/CSRF (Jun 2025) | A malicious web page drove the local proxy, which had no authentication | OS command execution | Listed in NVD per OWASP | Authenticate local tool endpoints and bind them narrowly\[3\] |

Other Claude Code advisories found: CVE-2026-25724 (deny rules bypassed through symlinks, low severity, 6 Feb 2026); CVE-2026-103435 (a symlink write race, fixed 2.1.129); and CVE-2026-103012 (sessions could start without the organization's managed policy).\[52\]\[53\] The last two come from safeguard.sh (secondary). For skills, a preprint (arXiv:2605.25871) reports that of confirmed malicious skills, "91% combined prompt injection with traditional malware".\[54\]

**Gemini CLI.** OWASP's tracker lists a July 2025 incident in which the agent misread instructions and wiped a user's directory.\[3\] A secondary source (gethasp.com) says a critical Gemini CLI bug "never got a CVE number" and that the "Comment-and-Control" technique worked against Claude Code, Gemini CLI and Copilot after their patches.\[48\] Neither claim was checked against a primary source.

**Independent measurements of defenses**

- **Classifiers, filters, prompting and training (Nasr, Carlini et al., arXiv:2510.09023, Oct 2025, preprint).** Adaptive attacks bypassed 12 defenses "with attack success rate above 90% for most". Summary figures from alphaXiv (secondary): prompting defenses 95–99%, training-based 96–100%, filtering 71–94% (PIGuard lowest at 71%), secret-knowledge 76–89%. Human red-teamers also succeeded.\[13\]\[55\]\[56\] The lesson: a classifier can be one layer but must not be the boundary.
- **Design patterns (CaMeL, arXiv:2503.18813).** Utility was 77% of AgentDojo tasks, against 84% with no defense; the v1 abstract said 67%.\[15\]\[57\] In the authors' Claude 3.5 Sonnet comparison over 949 attacks, CaMeL let 0 succeed and Tool Filter, the next-best defense, let 8 succeed; the paper (v2 §6.3) confirms "the number of successful attacks with CaMeL is 0". The undefended model's 44 comes from alphaXiv/Liner summaries (secondary). The paper itself (v2 §6.5) says "CaMeL requires 2.82× input tokens and 2.73× more output tokens" for the median AgentDojo task. Limits: the benchmark and baseline defenses were run by the authors, and someone has to write and maintain the security policies. The authors say "No, prompt injection attacks are not fully solved."\[17\]
- **Coding-assistant attack rates (AIShellJack, as reported by the Cloud Security Alliance; secondary).** "Cursor in Auto Mode was vulnerable to 83.4% of tested attacks", Cursor with a Claude 4 backend 69.1%, and Copilot with Claude 4 52.2%.\[58\]
- **Human approval, sandboxing and network allow-lists.** No independent measurement of how often each fails was found. The CVE record shows how each failed in practice:
  - Approval prompts bypassed by parser bugs (CVE-2026-24887).\[42\]
  - Approval switched off by agent-written config (CVE-2025-53773).\[18\]
  - Trust dialogs skipped through repo settings (CVE-2026-33068).\[21\]
  - Sandbox context escaped through worktree paths (CVE-2026-55607).\[19\]
  - OWASP names "Overwhelming Human in the Loop" as a threat (T10)\[59\] and documents DNS exfiltration through an auto-approved ping tool, which shows that allow-lists must cover DNS as well as HTTP.\[3\]

### Q3. Measured evidence on AI code review in real repositories

- **Share of comments acted on.**
  - Sun et al. (arXiv:2508.18771 v2, 25 Apr 2026; 16 GitHub Actions, more than 22,000 comments, 178 repos). Valid AI comments led to code changes 0.9%–19.2% of the time, against 60% for human comments. Hunk-level tools ranged 6.5%–19.2% and file-level tools 0.9%–4.2%. The best was `coderabbitai/ai-pr-reviewer` at 19.2%.\[26\]\[60\]
  - Cynthia et al. (arXiv:2607.21997; 54,713 comments, 341 Python repos). Threads marked resolved: Copilot 72.9%, Cursor 67.2%, Codex 54.8%. Inline suggestions were the strongest predictor of resolution (OR 1.62), and longer comments were resolved less often. The model's AUC was only 0.58. Its methods section says PRs were restricted to "up to December 2023", which conflicts with when these agents launched.\[27\] Treat the dataset's date window as unclear.
  - Goldman et al. (ASE 2025, as cited by Cynthia et al.; secondary) report "approximately 60–70% of LLM-generated comments remain unresolved".\[27\]
  - The resolution rates and the addressing rates are not comparable: marking a thread resolved is not the same as changing code.
- **False positives.** No study in this run reports a false-positive rate for real repositories.
  - In Cynthia et al.'s sample of 470 unresolved threads that had replies, 63 were "Factually Wrong or False Positive" and 4 were hallucinations. The leading reason for non-adoption was "Intentional Design Decision" (112).\[27\]
  - In Song's planted-error benchmark (below), precision was 21%–35%.\[28\]
- **Defects found compared with human reviewers.** Not found beyond the addressing-rate gap above.
- **Several reviewers, and reviewers from other model families (Song, arXiv:2610.01471 v2, 6 Oct 2026; single author; not peer-reviewed).**
  - Design: 900 sessions, 30 artifacts, 150 planted errors, Korean-language artifacts, all generated by Claude Opus 4.6.\[28\]
  - At equal numbers of review calls, one fresh-session same-model review plus one GPT-5.4 review matched 56.7% of planted errors, against 42.7% for two same-model reviews (Holm-adjusted p = .006). The mixed pair did not do significantly better than two GPT-5.4 reviews.\[28\]
  - "lightweight cross-model reviewers offered no advantage over same-model review".\[28\]
  - A third model added 1.3 percentage points.\[28\]
  - 9.4% of cross-model false positives were "model bias": the reviewer flagged features of the generator's tools as non-existent.\[28\]
  - Same-model review was better on code (F1 40.7% against 37.2%); cross-model review was better on documents (42.1% against 24.5%).\[28\]
- **Correlated errors limit any reviewer panel.**
  - Kim, Garg, Peng and Garg ("Correlated Errors in Large Language Models", ICML 2025, PMLR 267:30038–30066; arXiv:2506.07962) tested more than 350 LLMs and found that "on one leaderboard dataset, models agree 60% of the time when both models err".
  - A peer-review study (arXiv:2612.05742, preprint) found that LLM panels "Even pooled, they miss 33–47% of human-raised weaknesses". Their scoring errors were "two to four times more correlated than human reviewers’". Errors across families correlated at 0.48, against 0.64 within a family.\[29\]
- **What this means for review-loops.** Use a different model family for the second pass, but only if it is a top-tier model. Do not add a third model by default; the evidence shows little gain. Prefer reviewers that post inline suggestions. Do not treat resolution rate as a measure of defects found.

### Q4. Measured evidence on context files

- **Gloaguen et al. (arXiv:2602.11988, v2; ICLR 2026 workshop according to a later paper's reference list).** Context files do "not generally improve task success rates" while "increasing inference cost by over 20% on average". Instructions "are well followed by coding agents". Repository overviews did not help. Agents ran more tests and explored more.\[31\]\[38\] Version 1 headings say "LLM-generated context files increase cost and reduce" success and "Human context files increase cost and performance". The authors recommend leaving out LLM-generated files.\[30\]
- **McMillan (arXiv:2605.10039 v1, 11 May 2026, preprint).** Factorial design over size, position, file architecture and contradictions in adjacent files. "1,650 Claude Code CLI sessions (16,050 function-level observations)" across two TypeScript codebases. Mainly Sonnet 4.6, with an Opus 4.6 check; Opus 4.7 is reported only descriptively because of a CLI-version confound. Result: "file-structure variables did not produce detectable contrasts". Compliance varied by task and declined over each session's sequence of generated functions.\[33\]\[61\] The abstract puts a number on the decline: each additional function "is associated with approximately 5.6% lower odds of compliance per step" (OR = 0.944), though the relationship is non-monotonic. Limits: one trivial target annotation, TypeScript only, Claude Code only.\[61\]\[62\]
- **Khatri (arXiv:2607.27250; as summarized by arXiv:2608.13867; secondary).** In a two-agent ablation over 288 runs, equivalence tests "bounded correctness effects to no more than roughly 10 to 15 percentage points".\[63\] This is consistent with Gloaguen: no large effect in either direction.
- **Which kinds of instruction help.**
  - Gloaguen: naming repository-specific tooling increases its use, and overviews do not help.\[31\]\[64\]
  - arXiv:2610.21421 tests which instruction categories drive cost and correctness across five Python libraries; its results were not read in this run.\[65\]
  - Related titles were found but not read (arXiv:2610.30571, 2606.15828, 2604.11088, 2612.30697, 2601.20404).\[38\]
- **Does anything contradict Gloaguen or McMillan?** None of the studies read in this run contradicts either. The one conflict is within Gloaguen: developer-written files did somewhat better than LLM-generated ones.\[30\]\[64\]
- **What this means for agent-context-files and skill-builder.** Keep files short to save cost, not because length hurts rule-following.\[32\] Write them by hand rather than generating them. Leave out repository overviews. Put rules you must enforce into checks such as hooks, CI or permissions, because compliance drifts during a session.

### Q5. Other AI reviewers, from their own documentation

| Reviewer | Approve / request changes? | Counts toward branch protection? | Instruction files and branch | Runs code? | Comment a person dismissed |
|---|---|---|---|---|---|
| Copilot code review | Approve when enabled; default is "Comment" | Yes when enabled, limitable by path; dismissed when new commits are pushed\[6\]\[41\] | Not covered in this run | Not covered | GitHub changelog (27 Aug 2026, secondary) mentions "resolution reasons"; not verified |
| CodeRabbit | Both: "requests changes for blocking findings and approves"\[7\] | Yes, so docs advise requiring two approvals; authors can be blocked from self-approval (`allow_author_approval`)\[8\]\[66\] | `.coderabbit.yaml`; "The pull request’s branch configuration cannot re-enable" author approval\[7\] | Its agent clones into a sandbox for requested code changes (changelog)\[66\] | "CodeRabbit resolves addressed threads"; learning behavior not verified\[7\] |
| Graphite Agent | Not found (comment-only: "adds a comment directly on the relevant lines")\[11\] | Not found | UI rules plus file globs: "reads the file content from your repository"; base or head not found\[67\] | Not found | 👍/👎 reviewed by Graphite staff; no automatic suppression found\[68\] |
| Gemini Code Assist | Not found (posts as `gemini-code-assist[bot]`)\[12\] | Not found | `.gemini/config.yaml`, `.gemini/styleguide.md`; base or head not found\[69\]\[70\] | Not found | Persistent memory (preview) that "stores your previous interactions"; can be disabled\[70\]\[71\] |
| Cursor Bugbot | Not found; check result defaults to neutral\[9\] | Only as a required check; "Requiring the status alone does not block merges on findings"\[9\] | `.cursor/BUGBOT.md` (root plus nested), `bugbot.yaml` from **base** ("does not read the PR head version"), linked rule files from **head**\[9\] | Review: diff analysis; Autofix "spawns a Cloud Agent"\[9\] | Learns from merged or closed PRs; `@cursor remember`; reads earlier comments "to avoid duplicate suggestions"\[9\] |
| Codex code review | Not found; "posts a standard GitHub code review" (P0/P1 only)\[10\] | "don't replace tests, branch protections, or required approvals"\[10\] | `AGENTS.md` (`## Code Review Rules`); base or head not found\[10\] | "reviews the pull request diff"; `@codex fix it` starts a cloud task\[10\]\[72\] | Not found |

**Security point for review-loops.** Bugbot reads linked rule files from the PR head, so a PR can change the rules used to review it.\[9\] The other vendors do not document which branch they read. Assume head until a vendor says otherwise, and protect instruction files with CODEOWNERS. Note that `cursor.com/docs/bugbot` now redirects to a docs.grok.com page branded "Grok Build".\[9\]

### Q6. MCP in practice

- **Specification.** 2026-07-28 is current. It made the protocol core stateless, added `server/discover`, and requires `ttlMs`/`cacheScope` on `tools/list` results alongside `listChanged` notifications.\[73\]\[74\] Secondary sources (stacktr.ee, 5 December 2026; modelcontextprotocol.info) report no newer revision and a next target of 30 March 2027.\[74\]\[75\] No primary announcement of that date was read.
- **What the registry verifies.** Control of the namespace: a GitHub login or OIDC for `io.github.*`, and a DNS TXT record or `/.well-known/mcp-registry-auth` key for reverse-DNS names. It also checks the back-reference from package to name.\[24\]\[76\] It "delegates security scanning" to package registries and aggregators.\[25\] Secondary sources also say published versions cannot be deleted or edited, and that servers with known vulnerabilities stay listed.\[77\]
- **When a tool description changes after approval.** No requirement in the 2026-07-28 changelog that clients re-approve was found ("not found"). The cache TTL fields make changes more visible but enforce nothing.\[73\] Cursor's MCPoison (CVE-2025-54136) shows a client that did not re-prompt after an approved definition changed.\[49\] OWASP ASI02 classes runtime tampering with tool descriptors as tool poisoning, and ASI04 tells you to pin tools "by content hash".\[3\] Rule for ai-agent-security: pin MCP servers by version or hash, and re-review whenever the tool list or descriptions change. Do not assume your client does this for you.

### Q7. Government guidance on AI agents

- **NIST AI 100-2.** The current edition is E2025, "NIST AI 100-2e2025 March 2025" (nvlpubs.nist.gov).\[78\] A secondary source dates the final to 24 March 2025, with a corrected PDF on 1 April 2025. It adds agent security and indirect prompt injection to the taxonomy.\[79\] No newer edition was found.
- **NIST AI 600-1 (Generative AI Profile).** The current edition is still the 26 July 2024 profile (DOI 10.6028/NIST.AI.600-1), with no revision. Secondary sources (e.g. cranium.ai, 17 November 2026) say NIST's publication record, "updated April 8, 2026", lists no superseding version. NIST says AI RMF 1.0 "is being revised as part of the White House AI Action Plan" (secondary).
- **Five Eyes "Careful Adoption of Agentic AI Services"** (CISA, NSA, ASD ACSC, CCCS, NCSC-NZ, NCSC-UK; 30 April/1 May 2026; read through secondary sources only, e.g. Crowell).\[35\] Controls that change rules for an agent session, as reported:
  - Start with low-risk, non-sensitive tasks.\[80\]
  - Do not give agents broad or unrestricted access, and keep them under least privilege.\[80\]
  - Keep people approving consequential actions.\[81\]
  - Treat action-level logging as insufficient on its own (techgines, secondary).\[82\]
  - Operate on the basis to "assume that agentic AI systems may behave unexpectedly" (techgines, secondary).\[82\]
  - It points to the OWASP Agentic Top 10 and MITRE ATLAS (Crowell).\[35\]
  - Only incredible.one (secondary) claims an updated edition dated 18 December 2026, adding "verified harness/MCP supply chains".\[36\] **Unconfirmed.**
- **Other 2026 activity (secondary).** NIST CAISI issued a request for information on securing AI agents (12 January 2026), and a NIST AI Agent Standards Initiative launched in February 2026. No standards had been published under it by these sources' dates.\[81\]\[83\]

### Q8. Records of agent work

- **OpenTelemetry GenAI conventions.**
  - All GenAI, agent and MCP spans and attributes are at "Development", the least mature status.\[34\]\[84\]
  - They moved out of the main repository in v1.42.0 (12 June 2026) to `open-telemetry/semantic-conventions-genai` (dev.to and others, secondary).\[85\]
  - That repository's first standalone release, v0.1.0 (21 November 2026), included breaking renames of agent spans (client versus internal `invoke_agent`) and new A2A, memory, skill and compaction conventions. Capturing content is off by default (aiagentinterviews.com, secondary).\[86\]
- **Format for recording a review round (who reviewed, which commit was judged, the verdict).** Not found in any published standard. The closest is OWASP ACS, which records the Guardian request, decision and identity through OTel and OCSF (secondary).\[46\]\[87\] ACS records runtime permission decisions, not code-review verdicts. Recommendation for review-loops: define a small, versioned record of your own (reviewer identity and model family, PR head SHA, base SHA, verdict, findings count), and map it to OTel attributes once they stabilize.

## 5. Studies

| Study | Question | Sample | Result | Peer-reviewed? | Source |
|---|---|---|---|---|---|
| Nasr, Carlini et al. 2025 | Do prompt-injection and jailbreak defenses survive adaptive attacks? | 12 defenses; gradient, RL, search and human red-teaming | Attack success above 90% for most defenses; filters 71–94% (secondary breakdown) | Preprint (not stated) | arXiv:2510.09023\[13\]\[55\] |
| Debenedetti et al. (CaMeL) | Can system design stop injection? | AgentDojo, 4 suites; 949 attacks in the Sonnet comparison | 0 successful attacks; utility 77% against 84% undefended; 2.82× input and 2.73× output tokens for the median task (paper §6.5) | Preprint; authors ran their own benchmark baselines | arXiv:2503.18813 |
| Sun et al. 2026 v2 | Does AI review lead to code changes? | 16 Actions, more than 22,000 comments, 178 repos | 0.9–19.2% addressed against 60% for humans | Not stated (arXiv) | arXiv:2508.18771\[26\]\[60\] |
| Cynthia et al. 2026 | How do developers respond to agent review comments? | 54,713 comments, 341 repos | Resolved: Copilot 72.9%, Cursor 67.2%, Codex 54.8%; suggestion OR 1.62; AUC 0.58 | Preprint | arXiv:2607.21997\[27\] |
| Song 2026 v2 | Does a cross-model reviewer help? | 900 sessions, 150 planted errors | Mixed pair 56.7% against 42.7%; Jaccard 41.2%; lightweight model gave no gain\[28\] | No (single-author preprint) | arXiv:2610.01471 |
| Shared-errors study 2026 | Do LLM reviewer panels give independent opinions? | 8 model families, paper peer review | Pooled panels miss 33–47% of human-raised weaknesses; errors 2–4× more correlated than humans' | Preprint | arXiv:2612.05742\[29\] |
| Gloaguen et al. 2026 | Do AGENTS.md files help? | SWE-bench plus a new benchmark of repos with developer-committed files; 4 agents\[30\]\[88\] | No general gain; over 20% higher cost; developer-written files beat generated ones\[30\]\[31\] | ICLR 2026 workshop (secondary citation)\[38\] | arXiv:2602.11988 |
| McMillan 2026 | Does file structure affect rule-following? | 1,650 sessions, 16,050 observations\[61\] | No detectable effect of size, position, architecture or contradiction; compliance declines within a session\[33\] | Preprint | arXiv:2605.10039 |
| Panickssery, Bowman, Feng 2024 | Do LLM evaluators favor their own outputs? | GPT-4, Llama 2, summarization tasks | Self-recognition correlates linearly with self-preference | Yes: NeurIPS 2024 Oral (Proceedings Article No. 2197) | arXiv:2404.13076 |

## 6. Changing in the next 12 months

- **MCP.** A next revision is reported for 30 March 2027 (secondary).\[75\] The 2026-07-28 changes, including the stateless core and removal of sessions, are still being rolled out through SDKs: Swift reached Tier 1 on 17 December 2026 and Ruby on 30 October 2026.\[23\]
- **OWASP ACS.** Now at v0.1.x. Hook names and schemas are likely to change; do not hard-code them into skills yet.\[45\]
- **OpenTelemetry GenAI.** v0.1.0 shipped with breaking renames, and its Development status means "might break often" (secondary, quoting OTel maturity levels).\[86\]\[89\] Pin to a dated version if you emit these attributes.
- **Copilot approvals.** Public preview from 1 September 2026; generally available from 28 October 2026 (seo-stuff.com, secondary).\[90\] Check your enterprise, organization and repository settings, because one admin change can turn a bot approval into a counted approval.
- **Five Eyes guidance.** An updated edition dated 18 December 2026 is claimed but unconfirmed. Re-check CISA's site.
- **Claude Code.** Ten or more advisories in 2026. Keep auto-update on and record minimum safe versions: at least 2.1.179 covers every advisory listed here.\[20\]\[91\]

## 7. Common mistakes, including those AI coding assistants make

- **Saying "Copilot reviews never approve or count toward required reviews."** That was true by default until the 1 September 2026 preview. Erol.ca (retrieved 24 August 2026) still says "It never approves".\[92\]\[93\] The correct statement is: off by default, can be enabled to count.
- **Misnaming ASI04 as "Agentic Supply Chain Compromise"** (deepeval.com), or dating the Agentic Top 10 to September 2026 (wpnews.pro). The correct details are "Agentic Supply Chain Vulnerabilities", December 2025.\[3\]\[37\]\[43\]\[46\]
- **Quoting CaMeL's v1 figure of 67%** instead of v2's 77%,\[15\]\[57\] or describing CaMeL as having "solved" prompt injection. Its authors say it has not.\[17\]
- **Treating a classifier or system-prompt warning as the security boundary.** Adaptive attacks get through more than 90% of the time against most such defenses.\[13\]\[94\]
- **Letting the agent write its own settings, MCP config or workspace files** (CVE-2025-53773, CVE-2025-54135, CVE-2026-33068). Every major agent has had this bug.\[18\]\[21\]\[47\]
- **Treating an official MCP Registry listing as a security review.** It verifies the namespace only.\[95\]
- **Assuming the client re-prompts when an MCP tool changes.** Not required by the specification. MCPoison shows a client that didn't.
- **Generating AGENTS.md or CLAUDE.md with an LLM** and filling it with repository overviews. This raises cost and does not raise success (Gloaguen).\[31\]\[64\]
- **Shortening context files to "improve adherence".** McMillan found no detectable effect of length. Shorten them for cost.\[32\]
- **Treating "resolved" as "useful" or "a defect found"** in AI-review metrics. Cynthia et al. themselves call resolution "an imperfect proxy".\[27\]

## 8. Sources and licenses

Fair use or fair dealing covers short quotation of most sources with attribution. No source here grants rights to adapt code except where its license says so.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| OWASP Top 10 for Agentic Applications 2026 (PDF) | CC BY-SA 4.0 (stated in document) | Yes, briefly | Yes | Adapted text must stay CC BY-SA (ShareAlike); keep it in a separately licensed file or paraphrase instead | "OWASP Top 10 for Agentic Applications 2026, OWASP GenAI Security Project", link, licence, note changes\[3\] |
| OWASP GenAI press post / PR Newswire release; OWASP ACS spec | Not stated / not verified | Yes, briefly | Yes | No | Name, version or date, URL |
| GitHub Docs, GitHub Advisory Database, GitLab advisory database | Not verified in this run | Yes, briefly | Yes | No | Page title or GHSA/CVE ID, URL, date read |
| NVD (nvd.nist.gov) and NIST publications | U.S. government work (NIST), generally not subject to U.S. copyright; not re-verified | Yes | Yes | n/a | Agency, document ID, URL |
| Vendor docs: CodeRabbit, Cursor Bugbot, OpenAI Codex, Graphite | Not stated; treat as all rights reserved | Yes, briefly | Yes | No | Vendor, page, URL, date read |
| Google Gemini Code Assist docs | Not verified (Google docs are often CC BY 4.0 for text; unconfirmed)\[70\] | Yes, briefly | Yes | Not until verified | URL, "Last updated 2026-12-10"\[70\] |
| MCP blog / specification changelog | Not verified in this run | Yes, briefly | Yes | Not until verified | "Model Context Protocol", version, URL |
| arXiv:2508.18771 (Sun et al.) | arXiv.org perpetual non-exclusive license (stated) | Yes, briefly | Yes | No | Authors, title, arXiv ID\[26\] |
| Other arXiv papers cited (2510.09023, 2503.18813, 2607.21997, 2610.01471, 2612.05742, 2602.11988, 2605.10039, 2404.13076, 2605.25871) | Per paper; not checked individually | Yes, briefly | Yes | Only if the paper's repository license allows (e.g. CaMeL release); check | Authors, title, arXiv ID, version |
| Secondary sites (CSA labs, Crowell, techgines, dev.to, safeguard.sh, gethasp, seo-stuff, stacktr.ee, glasp, thepermissionlayer, Mint, llm-hacking, incredible.one, alphaXiv) | Not stated | Brief quotes only, labelled secondary | Yes, labelled secondary | No | Site, title, URL, date |

## 9. Not found, contested, not covered

**Not found**
- Independent measurements of how often sandboxing, network allow-lists or human approval fail in coding agents. Only CVE case evidence exists.
- A false-positive rate for AI code review measured in real repositories.
- A comparison of defects found by AI and human reviewers on the same real PRs.
- Which branch, base or head, Copilot, CodeRabbit, Graphite, Gemini or Codex reads its instruction files from.
- Whether Copilot, Graphite, Gemini or Codex executes repo code during review.
- How Codex treats dismissed comments.
- A requirement in the MCP specification for clients to re-approve changed tool descriptions.
- A published format that records review rounds.
- A primary NIST page confirming the current edition of NIST AI 600-1. Secondary sources say it is still the 26 July 2024 profile.
- A primary text of the Five Eyes guidance (read only through secondary sources).
- OWASP's GitHub source repository for the Agentic Top 10 (named in the PDF, not fetched).
- Fix versions for CVE-2025-54136 and CVE-2025-61260.

**Contested**
- The CurXecute (CVE-2025-54135) fix version is now settled. The CVE record and GHSA-4cxx-hrm3-49rm say "This is fixed in version 1.3.9". The "1.3" seen elsewhere is Tenable's fix version for MCPoison (CVE-2025-54136).
- Whether an updated Five Eyes edition was published on 18 December 2026: claimed by one secondary source, not corroborated.
- The date window of Cynthia et al.'s dataset: "up to December 2023" in the methods, which conflicts with when the agents studied launched.\[27\]

**Not covered (depth over breadth)**
- Claude Code's own changelog and settings, excluded by the brief.
- Full results of arXiv:2610.21421 (instruction categories), arXiv:2601.20404 (AGENTS.md efficiency), arXiv:2610.30571 (stale instruction files) and arXiv:2604.11088 (guardrails versus guidance).
- Primary write-ups for the Gemini CLI incidents and "Comment-and-Control".
- The NCSC-UK prompt-injection blog.
- How Copilot code review handles dismissed comments and reads instruction files.

## Sources

1. [OWASP Top 10 for Agentic Applications: which risks are yours](https://jazz.security/dlp-explained/dlp-basics/what-is-the-owasp-top-10-for-agentic-applications/)
2. [What the OWASP Top 10 for Agentic Applications means for enterprises / Sycamore](https://sycamore.so/guides/owasp-agentic-top-10/)
3. [OWASP Top 10 For Agentic Applications 2026 OWASP Gen AI Security Project -](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
4. [Mint Blog](https://www.mint.security/blog/use-the-owasp-agent-control-standard-to-standardize-runtime-agent-safety-and-control)
5. [OWASP Agent Control Standard: runtime enforcement gets a portable spec — LLM-Hacking](https://www.llm-hacking.com/hacks/owasp-agent-control-standard-acs.md/)
6. [Agentic code review - GitHub Docs](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)
7. [Automatic Approvals - CodeRabbit](https://docs.coderabbit.ai/pr-reviews/automatic-approvals)
8. [Merge low-risk pull requests automatically - CodeRabbit](https://docs.coderabbit.ai/triage/guides/merge-low-risk-pull-requests)
9. [Bugbot | SpaceXSI Docs](https://cursor.com/docs/bugbot)
10. <https://developers.openai.com/codex/cloud/code-review.md>
11. [Review comments - Graphite](https://graphite.com/docs/ai-review-comments)
12. [Use Gemini Code Assist on GitHub | Gemini for Google Cloud | Google Cloud Documentation](https://docs.cloud.google.com/gemini/docs/code-review/use-code-assist-github)
13. [The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against Llm Jailbreaks and Prompt Injections](https://arxiv.org/pdf/2510.09023)
14. [The Attacker Moves Second — adaptive attacks bypass 12 jailbreak/injection defenses (Nasr, Carlini et al.) · AI RiskAtlas](https://riskatlas.principle.sg/cases/attacker-moves-second-adaptive-attacks)
15. [Defeating Prompt Injections by Design](https://www.alphaxiv.org/abs/2503.18813)
16. [\[2503.18813\] Defeating Prompt Injections by Design](https://ar5iv.labs.arxiv.org/html/2503.18813)
17. [Defeating Prompt Injections by Design](https://arxiv.org/pdf/2503.18813v1)
18. [Breaching Your Own Security Rules](https://rxj.dev/posts/coding-agents-writing-own-rules/)
19. [CVE-2026-55607 Detail - NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-55607)
20. [Claude Code: Plugin Hash Pin Bypass Allows Bypass of Hash Pinning · CVE-2026-86063 · GitHub Advisory Database · GitHub](https://github.com/advisories/GHSA-pq7j-f95f-qfcv)
21. [Claude Code has a Workspace Trust Dialog Bypass via Repo-Controlled Settings File · CVE-2026-33068 · GitHub Advisory Database · GitHub](https://github.com/advisories/GHSA-mmgp-wc2j-qcv7)
22. [Advisory Database](https://advisories.gitlab.com/pkg/npm/@anthropic-ai/claude-code/CVE-2026-21852/)
23. [Model Context Protocol Blog](https://blog.modelcontextprotocol.io/)
24. [Lesson 28: Publish to the MCP Registry - eSEOspace](https://eseospace.com/blog/learn-mcp-publish-to-registry/)
25. [How the Official MCP Registry Works, and What a Listing Does and Does Not Verify (November 2026)](https://glasp.co/posts/mcp-registry-how-it-works)
26. [Does AI Code Review Lead to Code Changes? A Case Study of GitHub Actions](https://arxiv.org/html/2508.18771v2)
27. <https://arxiv.org/pdf/2607.21997>
28. <https://arxiv.org/pdf/2610.01471>
29. [Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages](https://arxiv.org/html/2612.05742)
30. [Evaluating AGENTS.md:](https://arxiv.org/pdf/2602.11988v1)
31. [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://www.alphaxiv.org/overview/2602.11988)
32. [Rewrite agent docs around gotchas, reasons, and verification (candidate) by glwagner · Pull Request #6218 · CliMA/Oceananigans.jl · GitHub](https://github.com/CliMA/Oceananigans.jl/pull/6218)
33. [Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables](https://papers.cool/arxiv/2605.10039)
34. [AI Agent Observability: The OpenTelemetry Standard in 2026](https://www.aurorasre.ai/blog/opentelemetry-ai-agent-observability)
35. [American and Allied Cyber Agencies Issue First Joint Guidance on Securing Agentic AI](https://www.crowell.com/en/insights/client-alerts/american-and-allied-cyber-agencies-issue-first-joint-guidance-on-securing-agentic-ai)
36. [CISA & NCSC Agentic AI Security Guide (Dec 2026): Small-Business Checklist](https://www.incredible.one/blog/cisa-agentic-ai-security-guide)
37. [OWASP Top 10 for Agents 2026](https://deepeval.com/docs/frameworks-owasp-top-10-for-agentic-applications)
38. [Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix](https://arxiv.org/pdf/2610.30571)
39. [OWASP GenAI Security Project Unveils 2026 Top 10 for LLM Applications, New Agent Control Standard and Sponsors as Community Tops 30,000 Members - OWASP Gen AI Security Project](https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/?amp=&amp=)
40. [OWASP GenAI Security Project Releases 2026 Top 10 for LLM Applications, Debuts Agent Control Standard and New Resources for Securing Generative and Agentic AI](https://www.prnewswire.com/news-releases/owasp-genai-security-project-releases-2026-top-10-for-llm-applications-debuts-agent-control-standard-and-new-resources-for-securing-generative-and-agentic-ai-302867085.html)
41. [Using GitHub Copilot code review - GitHub Docs](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)
42. [Claude Code has a Command Injection in find Command Bypasses User Approval Prompt · CVE-2026-24887 · GitHub Advisory Database · GitHub](https://github.com/advisories/GHSA-qgqw-h4xq-7w8w)
43. [OWASP Top 10 for Agentic Applications 2026](https://www.moring.ai/learn/owasp-top-10-for-agentic-applications/)
44. [OWASP Agentic Top 10: from risk list to controls](https://oometa.ai/en/insights/owasp-agentic-top10-checklist-2026)
45. [What is the OWASP Agent Control Standard (ACS)?](https://thepermissionlayer.com/learn/owasp-agent-control-standard/)
46. [OWASP Agent Control Standard: Secure Your AI Agents Now — wpnews](https://wpnews.pro/news/owasp-agent-control-standard-secure-your-ai-agents-now)
47. [GitHub - z99wE/awesome-coding-agent-security: Awesome list of attacks, advisories and defenses for AI coding agents (Claude Code, Cursor, Copilot, Codex, Gemini CLI) and MCP servers. Primary sources only. · GitHub](https://github.com/z99wE/awesome-coding-agent-security)
48. [The AI coding agent CVE index for 2026](https://gethasp.com/guides/ai-coding-agent-cve-index/)
49. [Prompt Injection: How Your AI Coding Tools Get Hacked - Vexlint Blog](https://vexlint.com/blog/prompt-injection-ai-tools-hacked)
50. [Anthropic Claude Code CLI and Claude Agent SDK contain an... · CVE-2026-35021 · GitHub Advisory Database · GitHub](https://github.com/advisories/GHSA-72p2-f44p-v65f)
51. [Anthropic Claude Code CLI and Claude Agent SDK contain an... · CVE-2026-35022 · GitHub Advisory Database · GitHub](https://github.com/advisories/GHSA-479q-mw77-pmr5)
52. [Claude Code has Permission Deny Bypass Through Symbolic Links · CVE-2026-25724 · GitHub Advisory Database · GitHub](https://github.com/advisories/ghsa-4q92-rfm6-2cqx)
53. [Claude Code CVE-2026-103435 and CVE-2026-103012: Symlinks and Policy](https://safeguard.sh/resources/blog/claude-code-cve-2026-103435-symlink-write-managed-settings)
54. [How Agentic AI Coding Assistants Become the Attacker's Shell](https://arxiv.org/pdf/2605.25871)
55. [The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against Llm Jailbreaks and Prompt Injections](https://www.alphaxiv.org/overview/2510.09023v1)
56. [\[Quick Review\] The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses\\n Against Llm Jailbreaks and Prompt Injections](https://liner.com/review/attacker-moves-second-stronger-adaptive-attacks-bypass-defenses-against-llm)
57. [\[2503.18813v1\] Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813v1)
58. [AI Coding Assistants as Attack Surface: Code, Skills, and Secrets](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-coding-assistant-attack-surface-2026040/)
59. [The OWASP Agentic Security Initiative (ASI) Top 10](https://techjacksolutions.com/ai/agentic-ai/secure/owasp-asi-top-10/)
60. [Does AI Code Review Lead to Code Changes? A Case Study of GitHub Actions](https://arxiv.org/pdf/2508.18771)
61. [\[2605.10039\] Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables](https://arxiv.org/abs/2605.10039)
62. [Instruction Adherence in Coding Agent Configuration Files A Factorial Study of](https://arxiv.org/pdf/2605.10039)
63. [Engineering Reliable Coding Agents: Evaluating and Operating the System Around the Model](https://arxiv.org/pdf/2608.13867)
64. [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/pdf/2602.11988)
65. [The Role of Agentic Instruction Categories for Code Generation: A Study of Five Python Libraries](https://arxiv.org/pdf/2610.21421)
66. [Changelog - CodeRabbit](https://docs.coderabbit.ai/changelog)
67. [Customization - Graphite](https://graphite.com/docs/ai-review-customization)
68. [Experimental comments - Graphite](https://www.graphite.com/docs/ai-review-experimental-comments)
69. [Code review style guide | Gemini for Google Cloud | Google Cloud Documentation](https://docs.cloud.google.com/gemini/docs/code-review/style-guide)
70. [Customize Gemini Code Assist behavior in GitHub | Gemini for Google Cloud | Google Cloud Documentation](https://developers.google.com/gemini-code-assist/docs/customize-gemini-behavior-github)
71. [Gemini Code Assist release notes | Gemini for Google Cloud | Google Cloud Documentation](https://docs.cloud.google.com/gemini/docs/codeassist/release-notes)
72. [Review GitHub pull requests](https://doc.jarvisuni.com/openai/codex/use-cases/github-code-reviews)
73. [modelcontextprotocol/docs/specification/2026-07-28/changelog.mdx at main · modelcontextprotocol/modelcontextprotocol · GitHub](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/changelog.mdx)
74. [Model Context Protocol Specification](https://modelcontextprotocol.info/specification/)
75. [MCP 2026-07-28 changelog: every breaking change, with fixes · Stacktree](https://stacktr.ee/blog/mcp-2026-spec-changes)
76. [How to publish an MCP server to the official MCP Registry and prove your namespace](https://apitracker.io/guides/official-mcp-registry-publishing)
77. [MCP Registry Security: Namespaces, Publishing, Allowlists](https://nhimg.org/mcp-registry-security-guide)
78. [Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf)
79. [NIST AI 100-2 Adversarial ML Taxonomy Guide](https://nhimg.org/nist-ai-100-2-adversarial-ml-guide)
80. [CISA Agentic AI Guidance: 5 Risks Enterprises Face Now](https://www.kiteworks.com/cybersecurity-risk-management/cisa-agentic-ai-security-guidance/)
81. [NIST, CISA and NCSC AI Agent Security Guidance (2026)](https://safeaiagents.com/government-ai-agent-security-guidance)
82. [Five Eyes Issue First Agentic AI Security Guidance](https://www.techgines.com/post/five-eyes-cisa-agentic-ai-security-guidance-2026)
83. [CISA Agentic AI Guide: Enterprise Implementation and Gaps](https://labs.cloudsecurityalliance.org/research/csa-research-note-cisa-agentic-ai-guide-enterprise-implement/)
84. [Tracing AI Agents: What OTel’s GenAI Spans Actually Capture](https://pub.towardsai.net/tracing-ai-agents-what-otels-genai-spans-actually-capture-560fafc96de2?gi=e3f317a61d44)
85. [OpenTelemetry's GenAI semantic conventions are NOT stable yet — here's what actually shipped in 2026 - DEV Community](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke)
86. [OpenTelemetry for Agents: What the First GenAI Semantic Conventions Release (v0.1.0) Changes](https://aiagentinterviews.com/blog/opentelemetry-genai-conventions-v0-1-agent-telemetry)
87. [AI Security in 2026: Prompt Injection and Agent Controls](https://mtfinstitute.com/insights/ai-security-prompt-injection-agent-controls-2026/)
88. [\[2602.11988\] Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988)
89. [OpenTelemetry GenAI Semantic Conventions in 2026](https://lowob.com/research/opentelemetry-genai-semantic-conventions-explained/)
90. [GitHub Copilot PR Review: How Code Review Works](https://www.seo-stuff.com/blog/github-copilot-pr-review-2026-guide)
91. [Claude Code 2026 CVEs: approval-prompt bypass, sandbox symlink escape, Hugging Face exfiltration and the 50-subcommand deny-rule gap](https://vulnpocalypse.dev/advisories/claude-code-2026-cves/)
92. [How to review GitHub Copilot coding agent pull requests](https://prlens.dev/guides/how-to-review-copilot-coding-agent-pull-requests)
93. [Set Up GitHub Copilot Code Review on Every Pull Request](https://www.erol.ca/github-copilot-code-review/)
94. [Adaptive Attacks Bypass LLM Defenses](https://www.emergentmind.com/papers/2510.09023)
95. [The MCP Registry Is the New App Store for Legal AI. Here's How to Read It.](https://www.vaquill.ai/blog/mcp-registry-legal-ai-app-store-guide)
