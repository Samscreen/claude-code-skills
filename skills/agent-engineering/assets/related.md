# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `review-loops` **See:** `agent-context-files`, `agent-harness`, `ai-agent-security`, `ai-code-review`, `ai-running-costs`, `session-reports`, `specialist-reviews`; git-workflows: `pr-stewardship`.
- `ai-code-review` **With:** `pr-stewardship` (git-workflows): whether an AI's approval lets a pull request merge. **See:** `ai-agent-security`, `review-loops`, `specialist-reviews`; research-and-decisions: `checking-and-deciding`; git-workflows: `commits-and-pull-requests`; security: `secure-coding`.
- `agent-context-files` **With:** `coding-agent-hardening`: settings, hooks and permission rules an agent obeys; `skill-builder`: whether a rule belongs in a skill or an always-read file. **See:** `agent-harness`, `ai-agent-security`, `ai-running-costs`, `goals-and-requests`, `review-loops`, `saved-assistants`, `skills-across-tools`; user-experience: `design-systems`.
- `ai-agent-security` **With:** `agent-harness`: limiting what an agent you build can read and do. **See:** `agent-context-files`, `ai-code-review`, `model-choice`, `review-loops`, `skill-builder`; git-workflows: `actions-security`, `issue-triage`, `leaked-data`; data: `data-intake`, `document-search`; coding: `input-handling`; security: `outbound-requests`. **Leads to:** `coding-agent-hardening`.
- `coding-agent-hardening` **First:** `ai-agent-security`: prompt injection and what limits its reach. **With:** `agent-context-files`: settings, hooks and permission rules an agent obeys. **See:** git-workflows: `actions-security`.
- `skill-builder` **With:** `agent-context-files`: whether a rule belongs in a skill or an always-read file. **See:** `ai-agent-security`, `saved-assistants`, `session-reports`. **Leads to:** `skills-across-tools`.
- `skills-across-tools` **First:** `skill-builder`: writing, describing and testing the skill itself. **See:** `agent-context-files`.
- `model-choice` **With:** `ai-running-costs`: which model does the job for the least money; `multimodal-pipelines`: a hosted or local model for speech and images. **See:** `agent-harness`, `ai-agent-security`; data: `data-intake`, `document-search`; security: `supply-chain-security`.
- `ai-running-costs` **With:** `agent-harness`: step and spending limits that stop a runaway agent; `model-choice`: which model does the job for the least money. **See:** `agent-context-files`, `goals-and-requests`, `review-loops`, `specialist-reviews`.
- `agent-harness` **With:** `ai-agent-security`: limiting what an agent you build can read and do; `ai-running-costs`: step and spending limits that stop a runaway agent. **See:** `agent-context-files`, `model-choice`, `multimodal-pipelines`, `review-loops`; data: `document-search`; performance: `optimizing-with-agents`.
- `multimodal-pipelines` **With:** `model-choice`: a hosted or local model for speech and images. **See:** `agent-harness`; data: `document-search`; security: `privacy-and-compliance`; audio-and-acoustics: `sound-for-video-and-podcasts`.
- `session-reports` **See:** `review-loops`, `skill-builder`.
- `specialist-reviews` **See:** `ai-code-review`, `ai-running-costs`, `goals-and-requests`, `review-loops`.
- `goals-and-requests` **See:** `agent-context-files`, `ai-running-costs`, `specialist-reviews`. **Leads to:** `saved-assistants`.
- `saved-assistants` **First:** `goals-and-requests`: saying the result you want and how to check it. **See:** `agent-context-files`, `skill-builder`.
