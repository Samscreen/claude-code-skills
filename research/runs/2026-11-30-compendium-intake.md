# Intake: an AI-written compendium on agents and audio archiving (2026-11-30)

Filed 2026-11-30 by the receiving session. The owner sent a Word file that day and chose to take
it in as a research lead: check each claim at its source, fold what holds up into the modules
that own it, and drop and list the rest.

## The document

- **What it is:** "The Master Compendium of Hybrid Intelligence, Agentic Engineering, and
  Archival Media Preservation", version 5.0, 1,133 lines as plain text. It names its audience as
  language models, custom agents and systems engineers.
- **Where it came from:** AI-generated. It cites no sources at all, and its file properties say
  a program wrote it (python-docx's default template, with that template's 2013 dates).
- **Its parts:** a self-help framework that maps thinking onto local and cloud models; Track A,
  agentic software engineering, with four Python listings; Track B, CD ripping and vinyl
  digitizing, with a Bash listing; Track C, three research prompts and a log template.
- **Not filed here:** its text. Its origin and license are unknown and this repository is
  public, so this record paraphrases each claim instead of keeping the original under the table,
  as `research/README.md` would for a research result. The decision is in `docs/decisions.md`.
- **Instructions in it:** none aimed at the session reading it. Hidden text, comments, tracked
  changes and hidden or bidirectional characters were looked for in the Word file's XML and the
  plain text: none, and the only white text is the log template's header row on a dark fill. Its
  audience line and Track C's three prompts were read as data. No prompt was run.

## Claims and verdicts

Each claim that could change a module was checked at a primary source on 2026-11-30. Code was
run where it could be: LangGraph 1.2.24, MoviePy 2.2.1, SpeechRecognition 3.18.0 and
Schemathesis 4.34.4 from PyPI, in a scratch environment, with a stand-in for the model.

### Track A: agentic software engineering

| Claim | Verdict | Checked against |
|---|---|---|
| LangGraph state is a persistent store | **contradicted:** a graph keeps state across runs only when compiled with a checkpointer, and the guide's graph has none: "LangGraph's persistence layer gives agents short-term memory through checkpointers" | [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) |
| The guide's ReAct graph runs on current LangGraph | **verified in part:** its shape ran to an answer on 1.2.24 (20 November 2026). `set_entry_point` still works, as "Equivalent to calling `add_edge(START, key)`", which the docs now show instead. The docs say to use `add_messages` because "Plain `operator.add` only appends". The graph sets no step limit, and "Starting in version 1.1.4, the default is 10,007 super-steps": a stand-in model that always asked for the tool made 5,004 model calls before `GraphRecursionError` | [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [PyPI](https://pypi.org/pypi/langgraph/json), the installed source |
| Snyk's CLI runs static analysis on a directory | verified: `snyk code test [<OPTIONS>] [<PATH>]`, "Static Application Security Testing" | [code test](https://docs.snyk.io/developer-tools/snyk-cli/commands/code-test) |
| The verifier reads Snyk Code's findings from a `vulnerabilities` key in its JSON | **contradicted:** "For `snyk code test`, the JSON and SARIF formats are the same", and SARIF holds its results under `runs`. The verifier also ignores the exit code, where Snyk documents "action_needed (scan completed), vulnerabilities found" for exit 1 | [View Snyk Code CLI results](https://docs.snyk.io/developer-tools/snyk-cli/scan-and-maintain-projects-using-the-cli/snyk-cli-for-snyk-code/view-snyk-code-cli-results), [code test](https://docs.snyk.io/developer-tools/snyk-cli/commands/code-test) |
| The verifier runs each scanner with `subprocess.run([...], shell=True)` | **contradicted** as working code: on POSIX "any additional items will be treated as additional arguments to the shell itself". Run here, `["ls", "/nonexistent-dir"]` listed the current directory and exited 0; the guide's Schemathesis call printed its usage and exited 2, so both checks fail every change | [subprocess](https://docs.python.org/3/library/subprocess.html); this session's run |
| Schemathesis takes `--base-url` | **contradicted:** 4.0 removed `-b` / `--base-url` for `-u` / `--url`; 4.34.4 (27 November 2026) lists only `-u, --url` | [Migration guide](https://schemathesis.readthedocs.io/en/stable/migration/); `schemathesis run --help` |
| Specialist agents each get their own Git worktree, against lock contention and file collisions | verified in part: Claude Code runs subagents in their own worktrees "so parallel edits don't conflict"; a linked worktree shares "everything except per-worktree files such as HEAD, index", so history and refs stay shared | [Worktrees](https://code.claude.com/docs/en/worktrees), [git-worktree](https://git-scm.com/docs/git-worktree) |
| Code runs in containers with CPU and memory limits | verified; already `docker-containers` rule 4 (fact `docker-no-limits`) and `ai-agent-security` rule 4 | covered |
| Every generation step runs a linter and formatter; SonarQube watches quality | not checked: general, and the `coding` skill's contract and `agent-context-files` rule 4 (hooks) already cover gates on each change | covered |
| MCP uses JSON-RPC 2.0 messages | verified: "The protocol uses JSON-RPC 2.0 messages" | [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) |
| MCP is stewarded by the Linux Foundation's Agentic AI Foundation | verified: announced 9 December 2025 with MCP, goose and AGENTS.md as founding projects | [Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) |
| Tool poisoning: instructions in a tool's description or metadata | verified, already `ai-agent-security` rule 6 (fact `aisec-tool-poisoning`); the specification says annotations are "untrusted unless they come from trusted servers" | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) |
| Hash and sign approved tools | **unverifiable** as a standard measure: the specification's security guidance doesn't name it. Pinning against a description that changes after approval is already `ai-agent-security` rule 6 | [Security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) |
| Scan tool descriptions for injection, and strip code-like instructions from resources | **contradicted** as a control: OWASP says "no reliable prevention mechanism exists today" (fact `aisec-owasp-llm01`), and the specification proposes neither | OWASP LLM01:2026; the specification |
| A person approves high-impact tool calls | verified: "there **SHOULD** always be a human in the loop with the ability to deny tool invocations"; already `ai-agent-security` rule 3 | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) |
| Least privilege: scoped, short-lived tokens | verified (the specification's *Scope Minimization*); already `ai-agent-security` rule 6. The same page adds what the guide misses: a server "MUST NOT accept any tokens that were not explicitly issued for the MCP server", and "Token passthrough is explicitly forbidden" | [Security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) |
| VRAM is the bottleneck; spilling to system RAM drops 45 to about 2 tokens a second, "90%" | **unverifiable:** no source, and the two figures disagree (45 to 2 is a 96% drop) | — |
| 4-bit models need about 6, 10, 24 and 48 GB for 7B, 13B, 34B and 70B | **unverifiable:** no source; roughly what 4-bit weights and a cache come to, but nothing to check against | — |
| Three workstation builds with prices | **unverifiable:** undated prices, no source; no module covers hardware | — |
| A local-first cascade escalates to a hosted model when a check fails | verified as a known pattern: FrugalGPT's "LLM cascade". The guide's check (refusal phrases, under ten words) is its own and untested; FrugalGPT learns its scorer. The LiteLLM call form matches its docs, which "recommend using ollama_chat" | [FrugalGPT](https://arxiv.org/abs/2305.05176), [LiteLLM: Ollama](https://docs.litellm.ai/docs/providers/ollama) |
| The video pipeline imports `moviepy.editor` | **contradicted:** MoviePy 2.0 removed it; on 2.2.1 the import fails with `ModuleNotFoundError` | [Updating to v2](https://zulko.github.io/moviepy/getting_started/updating_to_v2.html); this session's run |
| Its transcription is a local SpeechRecognition wrapper | **contradicted:** `recognize_google` sends the audio to the Google Speech Recognition API, with a shared key that "may be revoked by Google at any time" | SpeechRecognition 3.18.0's docstring |
| A verifier returns a counterexample for the agent to repair against | not checked: the idea is general; `review-loops` and `agent-written-tests` cover feeding a failure back | covered |

### Track B: CD ripping and vinyl

No audio skill lives here, so these were checked for the lead session to pass on, and nothing
from them went into a module.

| Claim | Verdict | Checked against |
|---|---|---|
| Drives interpolate when C2 correction fails; interpolation is unacceptable for an archive | verified in part: "Many CD/DVD drives silence errors (interpolate)" and no drive detects every error; C2 pointers tell the ripper of errors, but "Not all drives support C2 pointers, some drives support it badly". The CIRC layers weren't checked: the standard is sold | [AccurateRip](http://www.accuraterip.com/), [dBpoweramp setup guide](https://doc.dbpoweramp.com/dmc/en/cd-ripper-setup-guide.htm) |
| A drive's audio cache defeats re-reads unless flushed | verified: "For secure rippers to work correctly the cache must be invalidated" | dBpoweramp setup guide |
| Read offsets differ by manufacturing line, such as +667 | **contradicted in part:** the offset "tends to be the same for each particular make and model"; drives without a constant one are purged from the list. +667 is right for Pioneer's BDR-S13U | [AccurateRip offsets](http://www.accuraterip.com/driveoffsets.htm) |
| ASUS BW-16D1HT and LG WH16NS40 have consistent, documented offsets | verified: +6 for each | AccurateRip offsets |
| Their caching, and M-DISC support on all three drives | **unverifiable** at a maker's page today | — |
| Pioneer's PureRead 4+ adjusts laser power and speed on scratched sectors | **unverifiable** as worded: press coverage quoting Pioneer says it re-reads with an adjusted reading method; the maker's page wasn't reached | — |
| AccurateRip is pass or fail and can't repair | verified that it can't repair; **contradicted in part** on pass or fail: it reports how many others got the same data, a confidence | [CTDB](http://cue.tools/wiki/CUETools_Database), AccurateRip offsets |
| CTDB stores recovery data and repairs a rip without re-reading the disc | verified: a "180KB recovery record" and a CRC32 of the whole disc; "CUETools can repair a damaged CD image if the disc is in CTDB and if the damage is not too severe" | CTDB |
| CTDB holds that data per pressing | **contradicted:** "Different pressings of the same CD are treated as the same disc". The guide also leaves out its limits: about 30 to 40 continuous damaged sectors at best, as few as 4 scattered ones at worst, the whole rip needed, no HTOA | CTDB |
| CTDB repairs with Reed-Solomon decoding | **unverifiable** on the wiki page, which doesn't name the code | — |
| A Bash loop runs `mono cuetools --verify -p <cue>` over a library and trusts its exit code | **contradicted:** the usage is `CUETools.exe [/<profile>] <filename>`, with `/verify`; "CUETools will not close when complete so you can't run in a loop"; console verification is `CUETools.ARCUE.exe`, which "has far too many dependencies to use as a command line program outside of the CUETools suite"; under Mono "only WAV audio is supported"; no exit codes are documented | [Command-line tools](http://cue.tools/wiki/Command-line_Tools), [CUETools](http://cue.tools/wiki/CUETools) |
| Audacity's menu paths for Noise Reduction, Click Removal and Repair | verified: each under Effect, Noise Removal and Repair | [Noise reduction](https://www.audacityteam.org/manual/effects/noise-removal-and-repair/noise-reduction), [Click removal](https://www.audacityteam.org/manual/effects/noise-removal-and-repair/click-removal), [Repair](https://manual.audacityteam.org/man/repair.html) |
| Noise Reduction at 6 to 9 dB, Sensitivity 6.00, Frequency Smoothing 3; above 12 dB sounds watery | verified in part: the defaults are 6 dB, 6 and 6 bands; pushed too far it gives "metallic, watery artefacts", but the 12 dB figure has no source, and 3 bands is a choice the older manual supports ("lower than this tend to favor music") | Noise reduction, current and [older](https://manual.audacityteam.org/man/noise_reduction.html) manual |
| Click Removal: Threshold 200, Max Spike Width 2 ms | verified for the threshold, the default of 200 (0 to 900); **contradicted** for the width, which has no unit in milliseconds: range 0 to 40, default 20 | Click removal |
| Repair takes at most 128 samples | verified: "only be used on selection regions up to 128 samples long" | Repair |
| Turntables, cartridges, the RIAA curve, 24-bit 96 kHz capture | not checked at a primary source (the RIAA curve's standard is sold); the cartridge claim isn't the maker's: Audio-Technica describes MicroLinear contact as narrow and tall, not as reaching deeper | — |

### Track C and the first part

- **The self-help framework:** dropped. It's outside this repository's scope, and it rests on
  no source.
- **Research prompts:** not run. The gVisor prompt and the SWE-bench prompt are leads for the
  planned `agent-harness` module; the firmware prompt asks for a guide to cross-flashing drives
  to an "open firmware" that no source here shows exists, and is dropped.
- **The log template:** dropped; this directory's records already do its job.

## Tally

Of the 39 claims in the tables, 23 from Track A and 16 from Track B: 17 verified or verified in
part, 12 contradicted or contradicted in part, 7 unverifiable, and 3 not checked, two because a
module already covers them and one because its sources are sold.

## What was folded, and where

- `python-security` (`coding`): a mistake, a list passed with `shell=True`, and fact
  `py-subprocess-list-shell`.
- `test-gates` (`testing`): a mistake, a scanner gate that reads a key its report lacks and
  ignores the exit code; the verifier as a reason in *Seeing it fail*; fact `tg-snyk-exit`.
- `secure-coding` (`security`): a service taking bearer tokens accepts only its own and
  forwards none, from the MCP specification; fact `sec-mcp-token-audience`.
- `agent-context-files` (`agent-engineering`): rule 9, a worktree for each parallel helper that
  edits; fact `acf-worktree`.
- `ROADMAP.md`: a planned `agent-harness` module in `agent-engineering`, for building an agent on
  a framework or SDK. Its leads from this intake: LangGraph's default step limit of 10,007 and
  the 5,004 model calls it allowed here, `add_messages` over `operator.add`, a checkpointer for
  state that must last, and FrugalGPT's cascade with a learned scorer rather than refusal
  phrases.

## Dropped, and why

- The self-help framework: out of scope, no sources.
- The hardware guide: unsourced figures, one internally inconsistent; no module covers hardware.
- The four Python listings and the Bash listing: each had at least one defect above, and copying
  code of unknown origin and license into a public repository is ruled out. Their lessons are
  taken in the modules' own words.
- The Schemathesis option change: `testing-patterns` has no room left under the module limit; it
  waits for that module's next trim.
- Tool signing and description scanning: unverifiable or contradicted, as above.
- Track B: no audio skill here; reported to the owner's session for the project it serves.
