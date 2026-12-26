# Verification: R48 searching company documents (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`document-search`
were checked at their sources the same day, and each has a fact row in its module. The report below is unedited but for one setting's spelling, which the secret scanner took for a key.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| FTS5 is built into SQLite; its default tokenizer splits on punctuation; other characters need quotes; trigram needs three characters | Verified, and run | SQLite's FTS5 page; SQLite 3.45 and 3.53 |
| `tokenchars '-/._'` keeps a part number whole | Refined: it also keeps a sentence's full stop, so `12-3456/A.` is missed | Run on SQLite 3.45 and 3.53. The module extracts codes to a table of their own instead |
| An unquoted code "fails or is misread" | Verified and refined: `/` is a syntax error, `-` says "no such column", and an apostrophe fails too | Run |
| The report's example schema | Runs, but finds nothing until a rebuild or triggers, and a deletion corrupts what it returns | Run. The module's script has the triggers |
| Context added to passages: 35%, 49% and 67% fewer failures; the 200,000-token threshold | Verified | Anthropic's post |
| Plain matching beats vectors for agents; 69.0% to 80.0% | Verified, as preprints on other kinds of text | arXiv 2605.15184 and 2605.05242 |
| 51.5% and 74.5%; 17% to 33%; the 80% judge agreement | Verified | arXiv 2304.09848, 2405.20362 and 2306.05685 |
| Reciprocal rank fusion's 60 "was not critical" | Verified | Cormack, Clarke and Büttcher, 2009 |
| A reranker can lower a score | Verified, as the vendor's own runs | Qwen3-Reranker-0.6B's model card |
| Claude's citations point at real text, with page numbers | Verified. It also says that images in PDFs can't be cited | Claude's documentation |
| pypdf's newest version is contested | Settled: 7.4.2 of 2026-12-19 | PyPI |
| PyMuPDF 2.3's release date: not found | Found: 2026-12-18 | PyPI |
| PyMuPDF 2.0 lost decimal points in tables | Verified | Its change log |
| How fast a NumPy scan is: not found | Measured: 13 ms over 100,000 vectors of 1,024 numbers | Run on a cloud machine |
| A quote is checked by a substring match | Contradicted: `55 N-m` is inside `155 N-m` | Run. The script checks the edges |

Not used from the report: prices and limits of Microsoft's and Google's products, from secondary pages; page-image search,
which it couldn't test on drawings; and embedding models by name.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R48 · FORM: research-result v1
Save as: R48-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R48: Searching a company's own documents and answering questions from them

For a few thousand manuals, procedures and transcripts on one PC, SQLite FTS5 with BM25, set up with a separate exact-code index and a hard filter for the current revision, is a sound first build, and the best 2026 evidence favours letting a model search that index with tools over a pure-embedding pipeline. Add embeddings and a reranker only once a measured test set shows keyword misses. Four of the ten "What we believe" items need correcting. The biggest corrections: Anthropic's "about half" figure needs both contextual embeddings and contextual BM25 (embeddings alone gave 35%),\[1\] and the claim that a reranker beats a bigger embedding model is contested.

Quotation note: every quote below is verbatim from the opened page but kept under 15 words. Where the source sentence was longer we quote the shortest distinctive phrase, so it can be found with a text search, and paraphrase the rest. Pages marked "search result only" could not be opened in this run's budget. Their quotes come from the search tool's extract, so check them before relying on them.

## 1. Summary

- FTS5 is built into SQLite and needs no server. It has been part of the SQLite amalgamation since 3.9.0 (2015-10-14).\[2\] The current SQLite release is 3.55.0, dated 2026-12-07.\[3\]
- FTS5's default tokenizer, unicode61, treats all punctuation as a separator. So `12-3456/A` is indexed as three tokens, `12`, `3456` and `a`. In a query, a string containing `-` or `/` must be put in double quotes, or FTS5 rejects it or reads it differently.\[2\]
- A quoted phrase also matches `12 3456 A` and `12-3456-A`. That is a false positive on safety-relevant part numbers. Use a separate column with `tokenchars '-/._'`, or the trigram tokenizer, for exact codes.\[2\]
- Anthropic's 2024 numbers are top-20 retrieval failures: 35% fewer with contextual embeddings alone, 49% fewer when contextual BM25 is added, and 67% fewer with reranking on top. The baseline failure rate was 5.7%. The added context is 50 to 100 tokens per chunk, not one sentence.\[1\]
- Anthropic itself says a knowledge base under 200,000 tokens (about 500 pages) can go straight into the prompt.\[1\] A few thousand documents is far larger, so you need search. Putting all of it in context is not an option at this size.
- Long inputs still degrade answers. "Lost in the Middle" (2023, published in TACL 2024) measured it. So did Chroma's July 2025 technical report "Context Rot: How Increasing Input Tokens Impacts LLM Performance" (Hong, Troynikov and Huber), described as "An evaluation across 18 LLMs… revealing nonuniform performance with increasing input length" (search result only); secondary write-ups say the models included GPT-4.1, Claude 4, Gemini 2.5 and Qwen3.
- Agentic search: a May 2026 study (Sen et al., PwC) found grep beat vector retrieval inside agent harnesses on 116 LongMemEval questions. Another May 2026 study found that letting Claude Sonnet 4.6 search the raw corpus with grep and shell tools raised BrowseComp-Plus accuracy from 69.0% to 80.0%, compared with an 8B embedding retriever.\[4\]\[5\]
- The harness matters as much as the retriever. Sen et al. found scores "depend strongly" on harness and tool-calling style.\[4\]
- Whether a reranker beats a bigger embedder is contested. In Qwen's own 2025 model cards, a 4B or 8B embedding model alone beats a 0.6B embedder plus a 0.6B reranker on English MTEB retrieval (68.46 or 69.44 against 65.80). bge-reranker-v2-m3 lowered that English score.\[6\]\[7\]
- Citation accuracy has been measured. Human auditors (Liu, Zhang and Liang, 2023) found only 51.5% of generative-search sentences fully supported by their citations, and only 74.5% of citations supporting their sentence.\[8\]
- Claude's Citations API guarantees that every citation points at real text in the documents you sent.\[9\] It does not guarantee that the cited text supports the claim. Code can check presence; checking support needs a person or a separately tested judge.
- PyMuPDF is AGPL-3.0 or commercial. Version 2.0 (2026-10-19) bundles PyMuPDF4LLM and the Layout module, and the latest version is 2.3.\[10\]\[11\]\[12\]\[13\] The permissive options are Docling (MIT, 2.159.2), pdfplumber (MIT, 0.11.11) and pypdf (BSD-3-Clause).\[14\]\[15\]\[16\]\[17\]
- sqlite-vec is still before 1.0: the stable release is 0.1.9 (2026-03-31), and a 0.1.10 alpha series adds ANN indexes, including DiskANN. Its pre-v1 status means you should plan to rebuild the vector table after upgrades.\[18\]\[19\]\[20\]
- Vision retrieval works on benchmarks. ColPali (ICLR 2025) indexes page images directly and beat text pipelines on its ViDoRe benchmark.\[21\]\[22\] No source in this run measured it on wiring diagrams or on a 6 to 16 GB card.
- An LLM judge agreed with humans more than 80% of the time on chat preference (Zheng et al., 2023). That was not a test of judging whether facts are supported, and every judge they tested showed position bias.\[23\]\[24\] Check a judge against your own labelled answers before trusting it.

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | Adding a sentence of context cuts failed retrievals by about half (Anthropic 2024). | **Wrong in detail** | The context is "usually 50-100 tokens", not one sentence. Context added to the embeddings alone cut top-20 failures by 35% (5.7% → 3.7%). The 49% figure (5.7% → 2.9%) needs contextual embeddings *plus* contextual BM25. Adding a reranker reached 67% (5.7% → 1.9%). The test corpora were codebases, fiction, arXiv papers and science papers, not manuals.\[1\] We found no independent replication. | anthropic.com/research/contextual-retrieval |
| C2 | A reranking step improves results more than a bigger embedding model. | **Contested** | Anthropic found reranking took the failure reduction from 49% to 67%.\[1\] But Qwen's model cards show the 4B or 8B embedder alone (68.46 or 69.44) beating the 0.6B embedder plus the 0.6B reranker (65.80) on English MTEB retrieval, and bge-reranker-v2-m3 lowering that score (61.82 → 57.03). On long documents (MLDR), the 0.6B reranker added about 17 points. All of these are vendor-run numbers.\[6\]\[7\] | huggingface.co/Qwen/Qwen3-Reranker-0.6B; huggingface.co/Qwen/Qwen3-Embedding-8B |
| C3 | Phrase query, trigram or own column for part numbers. | **Incomplete** | Two things are missing. Unquoted strings containing `-` or `/` "must be quoted". And a phrase query also matches the same tokens separated by any other punctuation, so `12-3456/A` will match `12-3456-A`. A fourth option is unicode61 `tokenchars`, which makes `-` and `/` part of the token. Trigram can't match strings shorter than 3 characters.\[2\] | sqlite.org/fts5.html |
| C4 | When everything fits in context, putting it all in is simpler. | **True but not applicable** | Anthropic's threshold is under 200,000 tokens, which it calls "about 500 pages".\[1\] A few thousand documents is far over that, so the shortcut applies per document or per small set, not to the whole corpus. | anthropic.com/research/contextual-retrieval |
| C5 | sqlite-vec is before 1.0; a NumPy scan is fast enough below 100,000 chunks. | **First half confirmed; second half not found** | sqlite-vec 0.1.9 (2026-03-31) is the latest stable release, and the 0.1.10 alphas add ANN indexes.\[18\]\[19\] We found no primary benchmark for NumPy brute-force speed. Our own arithmetic, not a source: 100,000 vectors × 1,024 dimensions × 4 bytes is about 410 MB, so one query is a single matrix-vector product. | PyPI and npm via secondary trackers; GitHub releases (search result only) |
| C6 | PyMuPDF is AGPL or paid, so use pypdf, pdfplumber or Docling. | **Confirmed, with an update** | PyMuPDF 2.0 (2026-10-19) folded PyMuPDF4LLM into the main package, so the AGPL now covers the Markdown/RAG path too.\[11\]\[12\] PyMuPDF's FAQ says the AGPL applies even when "just parsing PDFs for a RAG system".\[25\] | pymupdf.readthedocs.io FAQ (search result only); PyPI |
| C7 | Chunk size matters less than keeping headings, table headers and page numbers. | **Not found** | No source compared the two. Anthropic says only that chunk size, boundary and overlap "can affect retrieval performance".\[1\] Treat this as an untested design rule and test it on your own set. | anthropic.com/research/contextual-retrieval |

Items confirmed without correction: FTS5 is enough and needs no server; embeddings are weak on exact codes and hybrid beats either alone, with RRF a fair default; models miss facts in the middle; code checks presence but not support.

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | FTS5 ships in the amalgamation | since 3.9.0 | https://sqlite.org/fts5.html | "FTS5 is included as part of the SQLite amalgamation"\[2\] | read 2026-12-26 |
| 2 | Default tokenizer | unicode61 | https://sqlite.org/fts5.html | "based on the Unicode 6.1 standard. This is the default."\[2\] | read 2026-12-26 |
| 3 | Punctuation splits tokens | all space and punctuation | https://sqlite.org/fts5.html | "all space and punctuation characters, as defined by Unicode 6.1"\[2\] | read 2026-12-26 |
| 4 | Non-bareword query strings need quotes | `-`, `/`, `.` etc. | https://sqlite.org/fts5.html | "Strings that include any other characters must be quoted."\[2\] | read 2026-12-26 |
| 5 | tokenchars option | adds token characters | https://sqlite.org/fts5.html | "additional unicode characters that should be considered token characters"\[2\] | read 2026-12-26 |
| 6 | Trigram minimum length | 3 characters | https://sqlite.org/fts5.html | "fewer than 3 unicode characters do not match any rows"\[2\] | read 2026-12-26 |
| 7 | Trigram indexes LIKE/GLOB | yes, unless remove_diacritics | https://sqlite.org/fts5.html | "also support indexed GLOB and LIKE pattern matching"\[2\] | read 2026-12-26 |
| 8 | External-content consistency is your job | — | https://sqlite.org/fts5.html | "If they are not, query results may be unpredictable."\[2\] | read 2026-12-26 |
| 9 | Prefer contentless-delete for new code | since 3.43.0 | https://sqlite.org/fts5.html | "new code should prefer contentless-delete tables to contentless tables"\[2\] | read 2026-12-26 |
| 10 | Current SQLite | 3.55.0 | https://www.sqlite.org/news.html (via subagent) | "This is a patch release, mostly. It is delivered from trunk"\[3\] | 2026-12-07 |
| 11 | Contextual embeddings alone | −35% failures | https://www.anthropic.com/research/contextual-retrieval | "Contextual Embeddings reduced the top-20-chunk retrieval failure rate by 35%"\[1\] | 2024-09-19 |
| 12 | Contextual embeddings + BM25 | −49% | same | "reduce the number of failed retrievals by 49%"\[1\] | 2024-09-19 |
| 13 | With reranking | −67% (5.7% → 1.9%) | same | "retrieval failure rate by 67% (5.7% → 1.9%)"\[1\] | 2024-09-19 |
| 14 | Context length added | 50–100 tokens | same | "The resulting contextual text, usually 50-100 tokens"\[1\] | 2024-09-19 |
| 15 | Whole-corpus-in-prompt threshold | <200,000 tokens | same | "smaller than 200,000 tokens (about 500 pages of material)"\[1\] | 2024-09-19 |
| 16 | Embeddings miss exact matches | — | same | "they can miss crucial exact matches"\[1\] | 2024-09-19 |
| 17 | Hybrid beats embeddings | — | same | "Embeddings+BM25 is better than embeddings on their own"\[1\] | 2024-09-19 |
| 18 | One-time contextualization cost | $1.02 per M doc tokens | same | "$1.02 per million document tokens"\[1\] | 2024-09-19 |
| 19 | RRF constant | k = 60, not critical | https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf (search result only) | "k = 60 was near-optimal, but that the choice was not critical" | 2009\[26\] |
| 20 | Grep vs vector in agents | grep generally higher | https://arxiv.org/abs/2605.15184 | "grep generally yields higher accuracy than vector retrieval" | 2026-05-14\[4\] |
| 21 | Harness effect | strong | same | "overall scores still depend strongly on which harness" | 2026-05-14\[4\] |
| 22 | Direct corpus interaction | 69.0% → 80.0% | https://arxiv.org/abs/2605.05242 | "improves accuracy from 69.0% to 80.0% (+11.0 points)" | 2026-05-03\[5\] |
| 23 | Lost in the middle | middle is worst | https://arxiv.org/abs/2307.03172 | "significantly degrades when models must access relevant information in the middle"\[27\]\[28\] | 2023-07-06\[29\] |
| 24 | Citation support rate | 51.5% of sentences | https://arxiv.org/abs/2304.09848 | "a mere 51.5% of generated sentences are fully supported by citations" | 2023-04-19\[8\] |
| 25 | Citation precision | 74.5% | same | "only 74.5% of citations support their associated sentence" | 2023-04-19\[8\] |
| 26 | Claude citations point to real text | guaranteed pointers | https://platform.claude.com/docs/en/build-with-claude/citations.md | "citations are guaranteed to contain valid pointers to the provided documents" | read 2026-12-26\[9\] |
| 27 | Claude citations availability | all active models | same | "All active models support citations." | read 2026-12-26\[9\] |
| 28 | PDF citations give pages | 1-indexed page range | https://platform.claude.com/docs/en/build-with-claude/citations (search result only) | "Citations include the page number range (1-indexed)." | read 2026-12-26\[30\] |
| 29 | LLM judge agreement | >80% (chat preference) | https://arxiv.org/abs/2306.05685 | "achieving over 80% agreement, the same level of agreement between humans" | 2023-06-09\[24\] |
| 30 | ColPali approach | embeds page images | https://arxiv.org/abs/2407.01449 | "doing document retrieval by directly embedding the images of the document pages" | 2024-06-27 (ICLR 2025)\[21\] |
| 31 | nomic-embed-text-v1.5 prefix | required | https://huggingface.co/nomic-ai/nomic-embed-text-v1.5 (search result only) | "search_query: Who is Laurens van Der Maaten?" | read 2026-12-26\[31\] |
| 32 | Qwen3-Embedding query instruction | queries only | https://huggingface.co/Qwen/Qwen3-Embedding-0.6B (search result only) | "Each query must come with a one-sentence instruction"\[7\] | read 2026-12-26\[32\] |
| 33 | Qwen3 reranker eval set-up | top-100 from dense model | https://huggingface.co/Qwen/Qwen3-Reranker-0.6B (via subagent) | "based on the top-100 candidates retrieved by dense embedding model"\[6\] | 2025 |
| 34 | PyMuPDF latest | 2.3 | https://pypi.org/project/pymupdf/ | "pymupdf 2.3"\[13\] | read 2026-12-26 |
| 35 | Docling latest | 2.159.2, MIT | https://pypi.org/project/docling/ | "docling 2.159.2"\[15\] | read 2026-12-26 |
| 36 | sqlite-vec latest stable | 0.1.9 | https://vigia.coredls.cloud/pypi/sqlite-vec (secondary) | "The latest stable version of sqlite-vec is 0.1.9"\[19\] | 2026-03-31 |
| 37 | M365 Copilot list price | $30/user/month, paid yearly, plus a qualifying Microsoft 365 plan | https://www.microsoft.com/en-us/copilot/pricing/enterprise | "Microsoft 365 Copilot (add-on) $30.00 user/month, paid yearly" | read 2026-12-26 |
| 38 | NotebookLM limits | 50 sources free; 500,000 words or 200 MB each | https://notebookbloom.com/blog/notebooklm-source-limits/ (secondary, search result only) | "each source can be up to 500,000 words or 200 MB" | Nov 2026\[33\] |

## 4. Findings

### 4.1 When plain keyword search is enough

**Decision rule (our synthesis from the sources below):**

| Situation | Use | Why |
|---|---|---|
| Under about 200k tokens in total (about 500 pages), such as one machine's manual set | Give the model the files, with prompt caching | Anthropic's own threshold.\[1\] Lost-in-the-middle still applies, so ask for quotes. |
| A few thousand documents; questions name a part, error code, model or torque spec | FTS5 + BM25 with an exact-code column; the model calls it as a tool | Codes are lexical, and embeddings "can miss crucial exact matches".\[1\] |
| Questions are paraphrased ("why does the press stall when cold?") and keyword recall is measured as poor | Add embeddings, merge with RRF (k=60) | Hybrid beats embeddings alone (Anthropic);\[1\] RRF's k is "not critical" (Cormack 2009).\[26\] |
| High risk (torque, voltage, lockout steps) | Any of the above, plus quote verification, a refusal path, and the page image shown beside the answer | 74.5% citation precision in audited systems is not good enough for safety.\[8\] |

**Tools compared.** FTS5 runs in-process, ranks with BM25 through `ORDER BY rank`, and supports phrase, NEAR, prefix and column filters (sqlite.org/fts5.html).\[2\] ripgrep needs no index and works well for a model calling a tool, but it doesn't rank and it re-reads files on every query. Version: not found in this run. Windows Search and SharePoint search: we found no primary documentation on how they tokenize part numbers, so not found. Treat them as user-facing search, not as an API for your tool.

**2025–2026 evidence on agents searching with tools.** Sen et al. (PwC, arXiv 2605.15184, 2026-05-14) tested 116 LongMemEval questions in a custom harness and in Claude Code, Codex and Gemini CLI. "grep generally yields higher accuracy than vector retrieval", but scores "depend strongly on which harness" is used.\[4\] The data is conversational memory, not manuals, and we know of no replication.\[34\] Li et al. (arXiv 2605.05242, 2026-05-03) let an agent search the raw corpus with grep, file reads and shell, "without any embedding model, vector index, or retrieval API". With the same Claude Sonnet 4.6 model, BrowseComp-Plus accuracy rose from 69.0% to 80.0% and cost fell 29.4% compared with a Qwen3-Embedding-8B retriever.\[5\] Both are recent preprints. Our reading: give the model an FTS5 search tool plus a "read page N of document D" tool. That gets the agentic benefit while keeping ranking, revision filtering and permission checks inside your code.

### 4.2 Getting text out without losing meaning

| Library | Version (date) | License | Strength | Windows |
|---|---|---|---|---|
| PyMuPDF | 2.3 (date not found; 2.0 = 2026-10-19)\[12\]\[13\] | AGPL-3.0 or commercial\[10\] | Fast; 2.x adds ML layout analysis and Markdown output\[13\] | Wheels for Windows (2.0 release notes, search result only)\[35\] |
| Docling | 2.159.2 (Dec 2026; exact date not confirmed) | MIT | Layout, reading order, table structure, OCR; reads DOCX, XLSX, PPTX, images\[15\] | not verified this run |
| pdfplumber | 0.11.11 (2026-11-21, PyPI search result)\[16\]\[36\] | MIT | Character and line geometry, table finder; no OCR | pure Python on pdfminer.six\[14\]\[17\] |
| pypdf | 7.x (7.3.0 dated 2026-12-06 per py-pdf/benchmarks README, search result only; Snyk listed 7.1.1, so contested)\[17\]\[37\] | BSD-3-Clause | Pure Python, simple text layer | pure Python |

We found no measured accuracy comparison between these libraries on manuals or drawings from a primary source. PyMuPDF 2.0 had a regression in which `Table.extract()` split "0.74" into "0 74" and "." (fixed in a later release, per the changelog, search result only).\[38\] That is exactly the decimal-point corruption that changes a torque value. Pin versions and re-run your tests on every upgrade.

**Cheap check for badly read pages (our recommendation; not sourced):**
1. For each page, count extracted characters. Flag any page under about 200 characters that the renderer shows contains ink, since it probably has no text layer and needs OCR.
2. Extract each page with two engines (for example pdfplumber and Docling) and compare their numeric tokens. Any number in one output but not the other sends the page for review.
3. Count the U+FFFD replacement character and runs of single letters ("T o r q u e"). Both signal broken encoding or letter spacing.
4. For tables, check that every row has the same number of cells as the header row.
5. Store the page image hash with the text, so a reviewer can see the page next to the extracted text.

Two-column pages, headers and footers, and wiring diagrams: Docling and PyMuPDF 2.x both claim layout and reading-order handling (Docling's PyPI description: "page layout, reading order, table structure").\[13\]\[15\] No source in this run measured either on schematics, so treat diagrams as images (see 4.8).

### 4.3 Building the index

**Schema with working FTS5 examples (tokenizer syntax taken from sqlite.org/fts5.html):**

```sql
CREATE TABLE chunk(
  id INTEGER PRIMARY KEY, doc_id TEXT, revision TEXT, is_current INTEGER,
  page INTEGER, heading_path TEXT, body TEXT, codes TEXT, sha256 TEXT);

-- prose: stemming over unicode61
CREATE VIRTUAL TABLE prose_fts USING fts5(heading_path, body,
  content='chunk', content_rowid='id',
  tokenize='porter unicode61 remove_diacritics 2');

-- exact codes: '-', '/', '.', '_' become part of the token
CREATE VIRTUAL TABLE code_fts USING fts5(codes,
  content='chunk', content_rowid='id',
  tokenize="unicode61 tokenchars '-/._'");

-- substring fallback (>= 3 chars)
CREATE VIRTUAL TABLE tri_fts USING fts5(codes,
  content='chunk', content_rowid='id', tokenize='trigram');
```

Query the code index with the string always double-quoted (FTS5 strings containing other characters "must be quoted"):\[2\]

```python
def fts_quote(s): return '"' + s.replace('"', '""') + '"'
rows = db.execute("""SELECT c.doc_id, c.revision, c.page FROM code_fts
  JOIN chunk c ON c.id = code_fts.rowid
  WHERE code_fts MATCH ? AND c.is_current = 1 ORDER BY rank""",
  (fts_quote("12-3456/A"),)).fetchall()
```

With `tokenchars '-/._'`, the string `12-3456/A` is a single token, so `12-3456-A` no longer matches. Without it, the phrase `"12-3456/A"` becomes `12 + 3456 + a` and matches any separator (the docs show `'one.two.three'` matching the same phrase as `"one two three"`).\[2\] Also store a normalized form, such as `123456A`, to catch typing variants, and show the user the exact form found.

**Chunks.** Put the heading path (for example "Section 7 › Hydraulics › Torque table") and the page number in the chunk record. That is a cheap, deterministic version of Anthropic's contextual prefix. Their LLM-written prefix is 50–100 tokens and cost $1.02 per million document tokens with caching (2024 pricing).\[1\] Keep each table whole with its header row; never split a table across chunks.

**Local embeddings and required prefixes.**
- nomic-embed-text-v1.5: documents must start with `search_document: ` and queries with `search_query: ` (model card, search result only). Leaving them out still runs, but retrieves worse.\[39\]
- Qwen3-Embedding-0.6B/4B/8B (Apache-2.0): queries take `Instruct: {task}\nQuery:{query}`, and documents take no instruction (model card, search result only).\[7\]\[32\]
- Re-embed everything if you change a prefix.\[39\]

**Merging and reranking.** RRF: score = Σ 1/(k + rank), with k = 60 (Cormack, Clarke and Büttcher, SIGIR 2009).\[26\]\[40\] Reranking: Anthropic re-scored the top 150 and kept 20.\[1\] Whether a small local reranker is worth it is contested (C2), so measure on your own set.

**Updating only what changed, and making the current revision win.**
1. Hash each file. Re-extract only files whose hash changed.
2. Store `doc_id` and `revision`. When a new revision arrives, set `is_current = 0` on the old revision's chunks in the same transaction that inserts the new ones.
3. Filter `is_current = 1` in SQL *before* ranking. Do not rely on a ranking boost, because BM25 or embeddings can rank an old revision higher.
4. External-content FTS5 tables don't sync themselves ("query results may be unpredictable" if they drift).\[2\] Use triggers or run `INSERT INTO prose_fts(prose_fts) VALUES('rebuild')`.
5. Deleted files: delete their chunks, FTS rows and vectors. Log the deletion, so a citation to a removed document can be explained.

### 4.4 Answers people can trust

- **Cite document, revision and page.** Claude's Citations API returns a 1-indexed page range for PDFs, and `cited_text` is extracted by the API itself, so pointers are "guaranteed" valid.\[9\]\[30\] If you send chunks as custom-content or search-result blocks with your own `doc_id`, revision and page in the title, the citation carries them through.
- **Check each quote with code.** Normalize whitespace and hyphenation, then confirm the quote is a substring of the stored page text for that exact revision. Reject the answer if it isn't.
- **Numbers and units.** Extract every number and unit from the answer and require each one to appear verbatim in a cited quote. Otherwise show "value not found in source".
- **Refuse when nothing supports the answer.** If no chunk passes a retrieval threshold or the quote check, answer "not found in the indexed documents" and list the closest documents.
- **Show the page image** next to the answer, rendered from the stored PDF page, so a technician checks the source rather than the model's text.
- **Measured rates of wrong citations.**
  - Liu, Zhang and Liang (Stanford, arXiv 2304.09848, 2023): human audit of Bing Chat, NeevaAI, perplexity.ai and YouChat. 51.5% of sentences were fully supported and 74.5% of citations supported their sentence.\[8\] Later work has cited it widely; we did not check for an exact repeat.
  - Magesh et al. (Stanford RegLab, arXiv 2405.20362, 2024): a preregistered evaluation of legal RAG tools from LexisNexis and Thomson Reuters. Hallucinations were lower than with GPT-4 but still present: per the full abstract on arXiv (paper licensed CC BY 4.0), Lexis+ AI and Thomson Reuters' Westlaw AI-Assisted Research and Ask Practical Law AI "each hallucinate between 17% and 33% of the time".

### 4.5 Measuring it

- **Size of test set:** no primary source found. Our recommendation: start with 50 to 100 real questions taken from maintenance logs and from the people who will use the tool. Include about 10% that should be refused, and more than 20% that contain part numbers or error codes.
- **Writing the questions with users:** for each question record the expected document, revision and page, and the exact value. That makes retrieval scoring automatic.
- **Score retrieval separately from the answer:** use recall@k, meaning whether the right page is in the top k. Anthropic used 1 − recall@20 as its failure metric.\[1\]
- **Model as judge:** Zheng et al. (2023) found over 80% agreement with humans on chat preference. The same paper reports position, verbosity and self-enhancement biases.\[24\] That is not evidence the judge can tell whether a torque value is supported. Label 50 answers yourself and measure the judge against your labels before using it.
- **Test on every change:** run 20 questions as a pytest suite: exact-code lookups, superseded-revision traps, one refusal, and one table value. Make the build fail on any recall miss or quote-check failure.

### 4.6–4.9 Standard questions (partial)

- **4.7 Buy or build.** Microsoft's own pricing page lists "Microsoft 365 Copilot (add-on) $30.00 user/month, paid yearly (Annual subscription–auto renews)" and says "A separate license for a qualifying Microsoft 365 plan is required." Microsoft's Copilot Business page (search result only) says "Originally starting from $21.00 now starting from $18.00… For up to 300 users", and a Microsoft Tech Community post announced Copilot Business "priced at a competitive $21 per user per month", available "December 1, 2025". SharePoint agents run pay-as-you-go at $0.01 per Copilot credit (secondary, search result only). Several secondary sites citing Google's Gemini Notebook Help (search results only; not confirmed on Google's own page) list NotebookLM sources per notebook as 50 free, 100 on Google AI Plus, 300 on Google AI Pro, and 500 or 600 on the Ultra 20 TB or 30 TB plans, with "Each source can contain up to 500,000 words or up to 200MB for uploaded files." The same sources say NotebookLM was renamed Gemini Notebook in July 2026. Neither was checked for page-level citations or data retention this run. A 50-source cap rules NotebookLM out for a few thousand documents unless you merge files.
- **4.8 Image-based page search.** ColPali embeds page images and outperformed text pipelines on ViDoRe (ICLR 2025).\[22\] ColQwen2's backbone is Apache-2.0 (model card, search result only).\[41\] VRAM needs on a 6 to 16 GB card, and accuracy on wiring diagrams, were not found.
- **4.9 Keeping it alive.** Store `embedding_model` and `prefix_version` on every vector row. Build a new vector table side by side, compare recall on the test set, then switch over. Size, by our arithmetic and not from a source: at 3 chunks per page with 1,024-dimension float32 vectors (4 KB each), 1,000 pages ≈ 12 MB, 10,000 ≈ 120 MB and 100,000 ≈ 1.2 GB of vectors. Back up with SQLite's online backup API or `VACUUM INTO` (not verified this run). Signs that people have stopped trusting the tool: falling daily queries, more searches retyped as exact codes, and more page-image views per answer. These are our suggestions, unsourced.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| SQLite (FTS5) | Index + BM25 | 3.55.0 | 2026-12-07\[3\] | bundled with Python's sqlite3; check with `SELECT sqlite_version()` | Public domain (not opened) | sqlite.org/news.html |
| sqlite-vec | Vectors in SQLite | 0.1.9 (0.1.10-alpha.4 pre-release) | 2026-03-31 (alpha 2026-05-18) | `pip install sqlite-vec` | MIT or Apache-2.0\[19\]\[42\] | PyPI via trackers |
| PyMuPDF | PDF text, layout, render | 2.3 | not found (2.0: 2026-10-19) | `pip install pymupdf` | AGPL-3.0 or commercial | pypi.org/project/pymupdf |
| Docling | Layout-aware conversion, OCR | 2.159.2 | Dec 2026 (exact date not confirmed) | `pip install docling` | MIT | pypi.org/project/docling |
| pdfplumber | Geometry, tables | 0.11.11 | 2026-11-21\[17\] | `pip install pdfplumber` | MIT | PyPI (search result)\[14\] |
| pypdf | Text layer | 7.3.0 (contested) | 2026-12-06 (contested)\[17\] | `pip install pypdf` | BSD-3-Clause | py-pdf/benchmarks (search result) |
| nomic-embed-text-v1.5 | Local embeddings | v1.5 | not found | sentence-transformers | Apache-2.0 (secondary) | HF card |
| Qwen3-Embedding-0.6B | Local embeddings | — | 2025 | sentence-transformers | Apache-2.0 | HF card / arXiv 2506.05176 |
| Qwen3-Reranker-0.6B | Reranker | — | 2025 | transformers | Apache-2.0 | HF card |
| ColPali / ColQwen2 | Page-image retrieval | colpali-v1.3 listed | not found | `pip install colpali-engine` | varies by backbone | github.com/illuin-tech/colpali (search result)\[43\] |
| Claude Citations API | Page-cited answers | stable | — | Messages API, `citations.enabled` set to `true` | Anthropic terms | platform.claude.com\[9\] |

End-of-support dates: none of these libraries publishes one; not found. PyMuPDF 2.x supports Python 3.11–3.15 per its 2.0 release notes (search result only),\[13\]\[35\] so a Python 3.10 environment cannot upgrade.

## 6. Changing in the next 12 months

- **sqlite-vec 0.1.10**, now in alpha, adds ANN indexes ("rescore, ivf (experimental, not enabled), and DiskANN"). As a pre-v1 project its SQL may change, so pin the version and plan a rebuild.\[18\]\[20\]
- **PyMuPDF 2.x**: PyMuPDF4LLM and Layout are now inside `pymupdf`. A secondary source says the `pymupdf4llm` 2.0 package is an empty placeholder.\[11\]\[44\] Check your imports.
- **Docling** releases every few days,\[45\] so pin it and re-run the extraction tests.
- **FTS5 query syntax**: the docs warn that characters not currently allowed in barewords "may at some point in the future be allowed".\[2\] Always quote user input.
- **Microsoft 365 Copilot Business**: Microsoft's Copilot Business pricing page (search result only) says "Originally starting from $21.00 now starting from $18.00… For up to 300 users"; secondary sources say the $18 price ends 2026-12-31.
- Nothing on this list reaches a published end-of-support date within 12 months (none found).

## 7. Common mistakes

1. **Searching an unquoted code.** `MATCH '12-3456/A'` fails or is misread, because FTS5 strings with other characters "must be quoted" (sqlite.org).\[2\]
2. **Trusting a phrase match for part numbers.** Separators are thrown away, so `12-3456/A` matches `12-3456-A` (sqlite.org, phrase rules).\[2\]
3. **Porter-stemming the code column.** Keep codes in their own unstemmed column. That is our design rule, not sourced.
4. **Leaving out embedding prefixes,** or putting the query prefix on documents. nomic needs `search_document:` and `search_query:`, and Qwen3 instructs queries only (model cards).\[7\]\[32\]\[39\]
5. **Quoting "contextual retrieval halves failures" for embeddings alone.** It was 35% for embeddings alone. The 49% needed BM25 as well (Anthropic).\[1\] AI assistants often repeat the 49% or 67% without this condition.
6. **Treating a valid citation pointer as proof of support.** The API guarantees the pointer, not support. In human audits, only 74.5% of citations supported their sentence (Liu et al., 2023).\[8\]\[9\]
7. **Ranking old revisions with a boost instead of filtering them out.** Filter `is_current` in SQL.
8. **Using an LLM judge validated only on chat preference** (Zheng et al.) to grade whether facts are supported.\[24\]
9. **Assuming bigger context removes the need for retrieval.** Degradation with length is measured (Liu et al., 2023; Chroma, 2025).\[29\]\[46\]\[47\]
10. **Assuming every reranker helps.** bge-reranker-v2-m3 lowered English MTEB-R in Qwen's runs (vendor-reported).\[6\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| sqlite.org/fts5.html, news.html | Public domain (per sqlite.org copyright page; not opened this run) | Yes | Yes | Yes (SQL examples) | Courtesy credit "SQLite documentation" + URL |
| anthropic.com/research/contextual-retrieval | © Anthropic, all rights reserved | Brief only | Yes | Cookbook license not checked: no | "Anthropic, Introducing Contextual Retrieval, 2024" + URL |
| platform.claude.com docs | © Anthropic | Brief only | Yes | Short API snippets as usage; licence not checked | Title + URL |
| arXiv 2605.15184, 2605.05242, 2307.03172, 2304.09848, 2405.20362, 2306.05685, 2407.01449, 2506.05176 | Per-paper arXiv licence, not checked; treat as all rights reserved | Brief only | Yes | No | Authors, title, year, arXiv ID |
| Cormack et al. SIGIR 2009 PDF | © ACM 2009 | Brief only | Yes | Formula is a fact: yes | Full citation |
| Hugging Face cards (Qwen3, nomic) | Apache-2.0 (model; card text assumed the same, not verified) | Yes | Yes | Yes | Keep NOTICE; name the model card |
| PyPI pages (pymupdf, docling, pdfplumber) | Project metadata; package licences as listed | Yes (facts) | Yes | n/a | URL |
| PyMuPDF FAQ | Docs licence not checked | Brief only | Yes | No (AGPL code) | URL |
| Secondary trackers and blogs (vigia, getsharepoint, notebookbloom, parsebridge) | All rights reserved | Brief only | Yes | No | Mark "secondary" + URL |

## 9. Not found, contested, not covered

**Not found:** ripgrep's current version; how Windows Search and SharePoint search tokenize part numbers; a NumPy brute-force speed benchmark; an independent replication of contextual retrieval; a comparison of chunk size against keeping headings; a primary accuracy comparison of PDF libraries on manuals or schematics; an evidence-based test-set size; ColPali VRAM and accuracy on wiring diagrams; end-of-support dates for every library; the PyMuPDF 2.3 release date.

**Contested:** reranker against bigger embedder (C2); the latest pypdf version (7.3.0 in the py-pdf/benchmarks README against 7.1.1 on Snyk);\[17\]\[37\] whether AGPL obligations apply to a purely internal, undistributed tool. PyMuPDF's FAQ says they apply to a RAG pipeline,\[25\] which is a legal question to put to counsel.

**Not covered (depth over breadth):** Q6 permissions in full (ACL inheritance, leaks through embeddings, instructions hidden in documents, copyright on makers' manuals); Q7 Gemini Enterprise, Claude projects and connectors, and open-source tools, with what each retains; Q8 vision-language models reading schematics on small GPUs; Q9 backup procedures and SQLite backup API verification.

## Sources

1. [Contextual retrieval in AI systems](https://www.anthropic.com/research/contextual-retrieval)
2. [SQLite FTS5 Extension](https://sqlite.org/fts5.html)
3. [Recent SQLite News](https://www.sqlite.org/news.html)
4. <https://arxiv.org/pdf/2605.15184>
5. <https://arxiv.org/pdf/2605.05242>
6. [Qwen/Qwen3-Reranker-0.6B · Hugging Face](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B)
7. <https://huggingface.co/Qwen/Qwen3-Embedding-8B/raw/main/README.md>
8. [Evaluating Verifiability in Generative Search Engines](https://arxiv.org/abs/2304.09848)
9. <https://platform.claude.com/docs/en/build-with-claude/citations.md>
10. [Licensing](https://pymupdf.io/licensing)
11. [PyMuPDF-2.0 released · pymupdf/PyMuPDF · Discussion #5191 · GitHub](https://github.com/pymupdf/PyMuPDF/discussions/5191)
12. [build(deps-dev): bump pymupdf from 1.28.2 to 2.0 by dependabot\[bot\] · Pull Request #13 · xenstalker02/punchlist · GitHub](https://github.com/xenstalker02/punchlist/pull/13)
13. [pymupdf](https://pypi.org/project/pymupdf/)
14. [pdfplumber changelog and release notes](https://packagetrack.dev/pypi/pdfplumber)
15. [docling](https://pypi.org/project/docling/)
16. [pdfplumber — PyPI package · v0.11.11](https://fossa.com/packages/pypi/pdfplumber/)
17. [GitHub - py-pdf/benchmarks: Benchmarking PDF libraries · GitHub](https://github.com/py-pdf/benchmarks)
18. [Releases · asg017/sqlite-vec · GitHub](https://github.com/asg017/sqlite-vec/releases)
19. [sqlite-vec (PyPI) — latest version 0.1.9](https://vigia.coredls.cloud/pypi/sqlite-vec)
20. [sqlite-vec: pure C, one virtual table, pre-v1](https://hysenlabs.com/projects/asg017-sqlite-vec)
21. [\[2407.01449\] ColPali: Efficient Document Retrieval with Vision Language Models](https://arxiv.org/abs/2407.01449)
22. [ColPali: Efficient Document Retrieval with Vision Language Models](https://arxiv.org/html/2407.01449v6)
23. [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena Lianmin Zheng1∗ |](https://arxiv.org/pdf/2306.05685)
24. [\[2306.05685\] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)
25. [FAQ - PyMuPDF documentation](https://pymupdf.readthedocs.io/en/latest/faq/index.html)
26. [Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)
27. [Lost in the Middle: How Language Models Use Long Contexts](https://dx.doi.org/10.1162/tacl_a_00638)
28. [Lost in the Middle: How Language Models Use Long Contexts Nelson F. Liu1∗](https://cs.stanford.edu/~nfliu/papers/lost-in-the-middle.arxiv2023.pdf)
29. [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
30. [Citations - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/citations)
31. [nomic-ai/nomic-embed-text-v1.5 · Hugging Face](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5)
32. [README.md · Qwen/Qwen3-Embedding-0.6B at f57bff507cba2367b3afbfbc9847736d3f2479cb](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/blob/f57bff507cba2367b3afbfbc9847736d3f2479cb/README.md)
33. [NotebookLM Source Limits: How Many Sources and How Big](https://notebookbloom.com/blog/notebooklm-source-limits/)
34. [Deep Agentic Search for Repository-Level Code Question Answering: An Empirical Study](https://arxiv.org/pdf/2608.01507)
35. [Release PyMuPDF-2.0 released · pymupdf/PyMuPDF · GitHub](https://github.com/pymupdf/PyMuPDF/releases/tag/2.0)
36. [pdfplumber · PyPI](https://pypi.org/project/pdfplumber/)
37. [pypdf](https://security.snyk.io/package/pip/pypdf)
38. [Change Log - PyMuPDF documentation](https://pymupdf.readthedocs.io/en/latest/changes.html)
39. [nomic-embed-text-v1.5 by nomic-ai](https://mixpeek.com/model/nomic-ai/nomic-embed-text-v1.5)
40. [Reciprocal Rank Fusion: the one-line algorithm behind hybrid search](https://blog.serghei.pl/posts/reciprocal-rank-fusion-explained/)
41. [colqwen2 ba64](https://huggingface.co/manu/colqwen2-ba64)
42. [sqlite-vec latest version 0.1.9 (Mar 31, 2026)](https://javascriptlibraries.com/package/sqlite-vec/versions)
43. [GitHub - illuin-tech/colpali: The code used to train and run inference with the ColVision models, e.g. ColPali, ColQwen2, and ColSmol. · GitHub](https://github.com/illuin-tech/colpali)
44. [PyMuPDF License: AGPL, Commercial Use and Pricing - Parsebridge](https://parsebridge.com/blog/pymupdf-license/)
45. [Docling Guide: What It Is, Install, CLI, OCR & RAG (2026)](https://docling.org/)
46. [Lost in the Middle: How Language Models Use Long Contexts](https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00638/119630/Lost-in-the-Middle-How-Language-Models-Use-Long)
47. [Context Rot Is Real: What Chroma's 18-Model Study Found](https://hivetrail.com/blog/context-rot-chroma-study)
