# Checking and deciding

Read this for planning research, judging a source, checking a report before anyone relies on it,
handling sources that disagree, choosing between options, and starting on a subject you don't know.

It covers any subject. How to interview people about their work is `studying-work`; decision
records for software are `architecture-and-design`; asking a model to review code without leading
it is `ai-code-review`.

## Rules

### Before searching

1. **Write down the decision, who makes it and by when.** Then list what would change it. Research
   that couldn't change the choice is reading, not research.
2. **Write what you already believe, as claims to correct.** Ask for each to be confirmed or
   corrected with a source. The corrections are usually worth the most.
3. **Ask who is placed to know.** The maker knows its product's limits, a standards body its
   current edition, a regulator its rule, and the shop its own results. A blog post about any of
   them is a lead to the page it came from.

### Checking

4. **Open every source you'll rely on and find the sentence.** A link that works and a page on the
   right subject prove nothing (fact `res-link-not-support`). Compare the number, the unit, the
   scope and the date, not the gist.
5. **Check hardest what would cost most if wrong:** a figure someone will build, buy, dose or sign
   by; anything surprising; anything that happens to support what you wanted.
6. **Leave a page to judge it.** Look up who runs it, who pays and what others say before reading
   it closely. Fact checkers do this and are both faster and more often right (fact `res-lateral`).
7. **Treat a vendor's claim as a claim.** Report it as "the maker says". Look for the test, the
   conditions and who paid: sponsored studies lean toward the sponsor even when their methods pass
   the usual checks (fact `res-sponsor`).
8. **Follow a citation to its first source.** Several pages repeating one number are one source.
   Even in medical journals, a sixth of citations misstate their source, about half of them
   seriously (fact `res-quote-error`).
9. **For a study, ask five things:** what was measured, on whom, how big the effect is in plain
   units, how wide its range is, and whether anyone repeated it. Look the paper up for a
   retraction, since papers that cite a retracted one almost never say so (fact `res-retracted`).
10. **"No difference found" isn't "no difference".** A small study can miss a real effect (fact
    `res-absence`). Likewise, "I found nothing" is about the search: say where you looked.

### When sources disagree

11. **First check that they answer the same question:** the same edition, year, unit, material,
    country and definition. Most conflicts end there. If your own count differs from someone's,
    repeat theirs their way before calling it wrong: the method usually differs, not the number.
12. **Then rank by who is placed to know, how directly they measured, and how recent it is.** Don't
    count votes and don't average. If it stays open, write "contested", give both sides, and say
    what would settle it.

### Reports an AI wrote

13. **Check the report claim by claim before using any of it,** in a session that didn't write it.
    Mark each claim verified, contradicted, not found or not checked, and keep the list above the
    report.
14. **Don't take length or a long source list for quality.** In one test, accuracy fell as the
    number of searches grew (fact `res-more-search`). Ask for fewer questions answered fully.
15. **Ask for the case against.** Research agents tend to answer a debated question from one side
    (fact `res-one-sided`), and models judge a page by how well it matches the question, not by
    whether it cites anything (fact `res-convincing`).
16. **Quotes can be checked by code;** meaning can't. This finds a quote that isn't on its page:

```python
import html
import re

BLOCK = r"(?i)</?(?:p|div|br|li|[uod]l|d[td]|t[rdh]|table|h[1-6]|section|article|pre|blockquote)\b[^>]*>"


def plain(text: str) -> str:
    """Visible text: no tags, plain quotes, single spaces, lower case."""
    text = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", text)
    text = re.sub(BLOCK, " ", text)  # a space where a block starts, and none inside a word
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = text.translate(str.maketrans("\u201c\u201d\u2018\u2019\u00a0", "\"\"'' "))
    return " ".join(text.split()).casefold()


def quoted(page: str, quote: str) -> bool | None:
    """True or False, or None when the page or the quote is empty and proves nothing."""
    body, wanted = plain(page), plain(quote)
    return wanted in body if body and wanted else None
```

    False means look: a page that asks whether you're a robot gives it too.

### Deciding

17. **Sort the choice by whether it can be undone** (fact `res-doors`). If it can, pick, set a date
    to look again, and move. If it can't, slow down, and first look for a version that can: a
    trial, a rental, one machine, one customer, a pilot week.
18. **Compare against doing nothing,** and name what each option gives up. Two or three real
    options beat a table of twelve criteria.
19. **Start an estimate from what similar jobs took,** then adjust for this one (fact
    `res-outside`).
20. **Imagine it failed and list why,** before committing. Use it to lower confidence and to find
    causes within your control: people doing it tend to blame luck (facts `res-premortem`,
    `res-premortem-limit`).
21. **Write down the choice, the reason, what was rejected, what you weren't sure of, and what
    would change your mind.** Judge it later by what was known then, not by how it came out.
22. **Stop when** the next source wouldn't change the choice, new sources only repeat old ones, or
    waiting costs more than being wrong. Say which.

### A first week on a new subject

23. **Day one, learn the words and the map:** the field's own terms, its standards body, its
    regulator and its main trade group. Searches get better once they use the field's words.
24. **Then find one good textbook, handbook or official guide, and one person who does the work.**
    Ask them what beginners get wrong, what the books leave out, and what they check first.
25. **Do one small, safe, real piece of it early,** and compare the result with a known answer.
26. **Keep three lists:** facts with their source and the date you checked, questions still open,
    and beliefs you've had to correct. Give each fact that can go stale a date to check it again.

## Mistakes

- **Citing the search result.** A snippet or an AI summary isn't the page. Open it.
- **A true quote for a different claim:** right sentence, wrong grade, year, size or country.
- **Reading an error page as an answer.** A blocked, empty or sign-in page says nothing either way.
- **Asking a model whether its own report is right.** It has the same blind spots and tends to
  agree.
- **Precision nobody measured.** "87%" with no sample is a slogan.
- **Hiding the gaps.** A report with no "not found" list hasn't said what it missed.
- **Research as a way to put off a choice** that could be tried this afternoon.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No decision named | A report that doesn't say what it's for | `GAP` | Rule 1 |
| Unopened sources | A claim with a link nobody has read against it | `BLOCKER` where money, safety or law rests on it, else `GAP` | Rules 4 and 5 |
| One source counted as many | Pages that all trace to one press release or paper | `GAP` | Rule 8 |
| Vendor claim stated as fact | A maker's figure with no "the maker says" and no test | `GAP` | Rule 7 |
| Old facts | A price, version, rule or edition with no date checked | `GAP` | Rule 26 |
| Conflict smoothed over | An average, or one side given alone | `GAP` | Rules 11 and 12 |
| No way back | A choice that can't be undone, made without a trial or a written reason | `GAP` | Rules 17 and 21 |
| Too much process | Weeks of study for a choice that costs nothing to reverse | `OVER` | Rule 22 |

## Why

### Open the source

- **The advice:** check each claim you'll use against the page it cites.
- **The reason:** links work and pages are on the subject far more often than they support the
  claim. Across 14 models, the best kept links above 94% and accuracy between 39% and 77% (fact
  `res-link-not-support`). In medical answers, half to nine tenths weren't fully supported (fact
  `res-medical`). We saw the same: in the first 23 reports this library took in from 24 December
  2026, sources contradicted 102 of the 494 rows we checked, though we chose which to check.
- **What others do:** fact checkers look outside the page first (fact `res-lateral`). Expertise
  alone isn't enough: specialists checking such reports unaided were right 61% of the time (fact
  `res-experts`).
- **What it costs:** minutes a claim. That's why rule 5 says which ones first.
- **When to choose differently:** for ideas and leads, where nothing will be built on the claim,
  skip it and label the result unchecked.

### Sort by whether it can be undone

- **The advice:** move fast on choices you can reverse, and carefully on the few you can't.
- **The reason:** the same slow process for everything makes people avoid trying things (fact
  `res-doors`).
- **What others do:** Amazon's founder popularized the split. It's one executive's experience, not
  a measured result.
- **What it costs:** some quick choices will be wrong. That's the price of learning sooner.
- **When to choose differently:** a small choice repeated a thousand times, such as a default
  setting, deserves more care than its size suggests.

### A premortem, with its limits

- **The advice:** five minutes listing why it failed, before you commit.
- **The reason:** it cut confidence in a plan more than critique or listing pros and cons did (fact
  `res-premortem`).
- **What others do:** psychologists endorse it broadly. Later work found it also made people blame
  luck, and act no differently afterward (fact `res-premortem-limit`).
- **What it costs:** little, if each cause gets an owner or is dropped.
- **When to choose differently:** skip it for choices you can undo.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `res-link-not-support` | 14 models' cited reports, 2026: links and topic mostly right, facts often not | [Onweller et al.](https://arxiv.org/abs/2605.06635) | "maintain link validity above 94% and relevance above 80%, yet achieve only 39-77% factual accuracy" | 2026-12-26 | 2027-06-26 |
| `res-more-search` | Same study, two models: accuracy fell as searches rose from 2 to 150 | [Onweller et al.](https://arxiv.org/abs/2605.06635) | "Fact Check accuracy drops by approximately 42% on average across two frontier models as tool calls scale from 2 to 150" | 2026-12-26 | 2027-06-26 |
| `res-one-sided` | Deep research systems, 2025: one-sided on debated questions, citation accuracy 40% to 80% | [DeepTRACE](https://arxiv.org/abs/2509.04499) | "they remain highly one-sided on debate queries and still exhibit large fractions of unsupported statements" | 2026-12-26 | 2027-06-26 |
| `res-medical` | Seven models on 800 medical questions, 2025 | [Wu et al.](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40240349&rettype=abstract&retmode=text) | "between 50% and 90% of LLM responses are not fully supported, and sometimes contradicted, by the sources they cite" | 2026-12-26 | 2027-12-26 |
| `res-experts` | Specialists checking such reports unaided, 2026 | [ACL 2026](https://aclanthology.org/2026.acl-long.1586/) | "unassisted experts achieve only 60.8% accuracy on hidden known-answer claims" | 2026-12-26 | 2027-12-26 |
| `res-convincing` | Models of 2024 weighed relevance, not references or tone | [Wan et al.](https://arxiv.org/abs/2402.11782) | "largely ignoring stylistic features that humans find important such as whether a text contains scientific references" | 2026-12-26 | 2027-12-26 |
| `res-quote-error` | Citation errors in medical papers: 46 studies, 32,000 citations; half of the errors major | [Baethge and Jergas, 2025](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40696441&rettype=abstract&retmode=text) | "16.9% (95% CI: 14.1%-20.0%) of quotations were incorrect" | 2026-12-26 | 2027-12-26 |
| `res-lateral` | 45 people judging websites, 2019 | [Wineburg and McGrew](https://journals.sagepub.com/doi/10.1177/016146811912101102) | Checked by hand, 2026-12-26: “fact checkers arrived at more warranted conclusions in a fraction of the time” | 2026-12-26 | 2027-12-26 |
| `res-sponsor` | Drug and device studies, 75 papers, 2017: sponsored ones favored the sponsor 1.27 times as often | [Cochrane review](https://www.cochrane.org/MR000033) | "more often had efficacy results that were favorable to the sponsors' products" | 2026-12-26 | 2027-12-26 |
| `res-retracted` | 13,252 citations made after a retraction: 5.4% said so | [Hsiao and Schneider, 2021](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36186715&rettype=abstract&retmode=text) | "only 722 (5.4%) citation contexts acknowledged the retraction" | 2026-12-26 | 2027-12-26 |
| `res-absence` | A result that isn't significant may be a study too small | [Altman and Bland, 1995](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7647644&rettype=abstract&retmode=text) | "Absence of evidence is not evidence of absence" | 2026-12-26 | 2027-12-26 |
| `res-doors` | Amazon's 2015 letter: decide quickly what can be undone | [SEC exhibit](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm) | Checked by hand, 2026-12-26: “Type 2 decisions can and should be made quickly by high judgment individuals or small groups” | 2026-12-26 | 2027-12-26 |
| `res-outside` | Forecasting from comparable projects | [Flyvbjerg](https://arxiv.org/abs/1302.3642) | "basing forecasts on actual performance in a reference class of comparable projects" | 2026-12-26 | 2027-12-26 |
| `res-premortem` | 178 students, one flu plan, 2010 | [Veinott, Klein and Wiggins](https://idl.iscram.org/files/veinott/2010/1049_Veinott_etal2010.pdf) | Checked by hand, 2026-12-26: “reliably reduced confidence more than each of the other conditions” | 2026-12-26 | 2027-12-26 |
| `res-premortem-limit` | A poster, 2021: three preregistered studies and a pilot, 2,345 people | [Gandhi and others](https://dlab.sauder.ubc.ca/sjdm/presentations/2021-Poster-Gandhi-Linnea-debiasing-premortem-selfserving~.pdf) | Checked by hand, 2026-12-26: “while the premortem debiases overconfidence, it magnifies attribution bias” and “No differences emerged in taking action to improve results” | 2026-12-26 | 2027-12-26 |

## Sources

Rules are in our own words, from checking the reports this library was built from. The code is
ours, tested on made-up pages.

| Source | Used for | License |
|---|---|---|
| arXiv, ACL Anthology and Nature Communications papers | How often AI citations hold | CC BY 4.0 or arXiv's license: short quotes, cited |
| PubMed abstracts, Cochrane, SAGE | Human citation errors, sponsorship, fact checkers | All rights reserved or CC BY: short quotes, cited |
| Amazon's letter at the SEC; the premortem paper and poster | Deciding | All rights reserved: short quotes, cited |
