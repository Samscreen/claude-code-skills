# RESEARCH RUN R48: Searching a company's own documents and answering questions from them

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on finding answers in a few thousand company documents: machine manuals, procedures, drawings lists, spreadsheets and meeting transcripts. The skills already hold choosing local and hosted models, sizing a GPU, what each provider keeps, OCR engines and vision limits, agent harnesses, prompt injection and SQL, so leave those out except where search depends on them. The reader is one developer at a small manufacturer building a command-line or web tool in Python. It runs on one PC with SQLite, a local model on a 6 to 16 GB graphics card or a hosted one, for 1 to 50 users. A wrong torque, part number or voltage can hurt someone or stop a machine.

## Rules

1. Primary sources first: SQLite's own documentation, each library's and model's documentation, repository and model card, the papers themselves, and Anthropic's, OpenAI's, Google's and Microsoft's documentation. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every library, model and service, give the current stable version and its release date, its license, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Don't quote or summarize iso.org or ASTM's standards: both bar AI use of their content. Name the standard and cite someone else who describes it. Never link an unofficial copy of a standard or a manual.
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R48 · FORM: research-result v1
Save as: R48-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about retrieval, embeddings and citations, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- SQLite's FTS5 with its built-in BM25 ranking is enough for a few thousand documents, and needs no server.
- FTS5's default tokenizer splits a part number such as 12-3456/A at the punctuation, so part numbers need a phrase query, the trigram tokenizer or their own indexed column.
- Embeddings are weak on exact codes, part numbers and error numbers. Combining them with keyword search beats either one alone, and reciprocal rank fusion is a fair default for merging the two lists.
- A reranking step improves results more than a bigger embedding model does.
- Adding a sentence of context to each chunk before indexing cuts failed retrievals by about half, by Anthropic's own 2024 tests, which few others have repeated.
- Chunk size matters less than keeping headings, table headers and page numbers with the text.
- When everything fits in a model's context, putting it all in is simpler, but models still miss facts in the middle of long inputs.
- Code can check that a quoted sentence is on the cited page. It can't check that the sentence supports the answer.
- sqlite-vec is still before version 1.0, and a plain scan in NumPy is fast enough below about 100,000 chunks.
- PyMuPDF is AGPL or paid, so a company's closed program should use pypdf, pdfplumber or Docling instead.

## Questions

### Priority

1. When plain keyword search is enough: a decision by number of documents, kind of question and risk, comparing FTS5, ripgrep, Windows Search and SharePoint search with embeddings and with simply giving a model the files or search tools. Include what 2025 and 2026 evidence says about agents that search with tools against a prepared index.
2. Getting text out of PDFs, scans, Word, Excel and drawings without losing meaning: tables whose columns shift, two-column pages, headers and footers, part number lists, wiring diagrams, and pages with no text layer. Compare current libraries on accuracy, speed, license and Windows support, and give a cheap check that finds badly read pages.
3. Building the index: chunks that keep headings and page numbers, exact codes and part numbers, FTS5 tokenizers with working examples, embeddings that run locally and their required prefixes, merging the lists, reranking, and updating only what changed, including deleted and superseded documents. Say how to make sure the current revision wins over an old one.
4. Answers people can trust: citing document, revision and page, checking each quote by code, refusing when nothing supports an answer, showing the page image beside the answer, and numbers and units copied exactly. Give measured rates of wrong or unsupported citations, with who measured them and how.
5. Measuring it: how many real questions make a useful test set, writing them with the people who will use the tool, scoring retrieval separately from the answer, using a model as the judge and how far it can be trusted, and a small test that runs on every change.

### Standard

6. Who may see what: permissions kept from the source folder, separate indexes, leaks through search results and embeddings, instructions hidden in a document, and makers' manuals under copyright kept for internal use.
7. Buy or build: Microsoft 365 Copilot and SharePoint agents, Google's NotebookLM and Gemini Enterprise, Claude's projects and connectors, and open-source tools, with price per user, limits on files, whether they cite the page, and what each keeps.
8. Image-based page search and vision models for drawings and schematics: what works today on a small graphics card, and what doesn't.
9. Keeping it alive: changing the embedding model without breaking the index, size and speed at 1,000, 10,000 and 100,000 pages, backups, and signs that people have stopped trusting it.
