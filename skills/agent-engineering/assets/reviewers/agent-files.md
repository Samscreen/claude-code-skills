# AI instructions

**Catches:** Rules an AI reads wrong, skips or can't follow.

**Read first:** `agent-engineering`: `agent-context-files`, `skill-builder`,
`skills-across-tools`.

**Needs from you:** The instruction files, which AI tools read them, and the last few times one
went wrong.

**Looks for:**

- Orders that contradict each other, or need something the tool hasn't got.
- Text too long to be read whole.
- A rule given without its reason, or one a program should enforce instead.
- Text from outside that could be taken for an instruction.
- Try three real requests, in a fresh session.

**Can't settle:** How another model behaves until it's tried.
