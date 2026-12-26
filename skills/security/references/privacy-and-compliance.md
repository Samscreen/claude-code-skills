# Privacy and compliance

Read this for collecting, storing, sharing, exporting or deleting data about people; cookies,
analytics and telemetry; what the GDPR, California's CCPA, the EU's Cyber Resilience Act and AI
Act ask of a software project; and publishing a security contact.

Personal data in logs, and how long to keep them, is `coding`'s `logging-and-observability`.
SBOM formats and scanning are `supply-chain-security`; a leak that happened is `git-workflows`'
`leaked-data`; what licenses ask is `software-licenses`. **This is engineering guidance, not
legal advice:** it finds the question, and a lawyer answers it where money, health, children or
employees are involved.

## Rules

1. **Know what personal data you hold:** each field, why, where, who receives it, how long. It's
   any information about an identifiable person, work email and device ID included.
2. **Don't collect what the purpose doesn't need** (fact `pc-minimize`). A field never collected
   can't leak, be requested or go stale.
3. **Give every kind of data an end date, and code that enforces it** (fact `pc-minimize`).
4. **Build export and erase before launch,** across backups, logs, search indexes, caches and
   processors. Say in writing how backups age out.
5. **Hashed or tokenized isn't anonymous.** If someone holding more can link it back, it's still
   personal data (fact `pc-pseudonym`).
6. **Telemetry is off, or asks first,** and says what it sends. Reading or storing on a user's
   device needs consent in the EU unless strictly necessary, personal data or not (facts
   `pc-eprivacy`, `pc-wp194`).
7. **Publish a security contact that somebody reads** (facts `pc-securitytxt`, `pc-github-policy`).
8. **Check a law's date and who it covers at its own text.** Several here moved in 2026.

### Which law might apply

| Law | Who it reaches | Dates | Facts |
|---|---|---|---|
| GDPR | Anyone handling data of people in the EU in offering them goods or services, or watching them; not purely household use | In force | `pc-minimize`, `pc-household` |
| ePrivacy, Art. 5(3) | Anyone storing or reading on a user's device | In force | `pc-eprivacy` |
| CCPA, California | A business past one threshold: revenue over $28,488,750 ($26,625,000 until 2026-12-31), data on 100,000 residents or households, or half its revenue from selling data | In force; employees and business contacts since 2023 | `pc-ccpa`, `pc-ccpa-scope` |
| Other US states | It varies. Virginia leaves out people acting for work | Check each | `pc-virginia` |
| Cyber Resilience Act | Makers of products with digital elements sold in the EU | Reporting since 2026-09-11; the rest 2027-12-11 | `pc-cra-report`, `pc-cra-dates` |
| AI Act | Providers and users of AI systems in the EU | Mostly since 2026-08-02; high-risk uses from 2027-12-02, or 2028-08-02 inside regulated products | `pc-ai-dates`, `pc-ai-high-risk` |

**The EU is rewriting parts of this.** A "digital omnibus" would change the GDPR and the cookie
rules; it was still in committee in Parliament on 2026-12-24 (fact `pc-omnibus`). Don't build for
the draft.

### Designing for people's data

- **Keep a small record,** one row per kind of data: field, purpose, legal basis, where it lives,
  who receives it, end date, how it's erased. A firm under 250 people is excused from the GDPR's
  version only for occasional, low-risk handling (fact `pc-records`), which payroll and customer
  lists aren't.
- **Defaults are the private choice:** nothing public, shared or tracked until chosen.
- **Test data is made up,** never a copy of production.
- **Separate identity from activity:** a random key in one table, the name in another. Erasing the
  name then leaves the totals.
- **A breach has a clock:** in the EU, 72 hours to tell the authority once you know of it, unless
  a risk to people is unlikely (fact `pc-breach`). Write who calls whom before it happens.
- **A prompt sent to a model is a disclosure** to that provider. Check its terms, retention and
  training setting first, as for any processor.

### Cookies, analytics and telemetry

EU regulators read the device rule as wider than personal data (fact `pc-edpb-eprivacy`): local
storage, pixels and device identifiers count. Analytics isn't "strictly necessary", nor is product
improvement (fact `pc-wp194`). France exempts audience measurement under conditions that most
large tools miss (fact `pc-cnil`). Server logs you'd write anyway answer many questions.

For a program or library: no telemetry by default, one documented switch, a printed notice of what
is sent, and no names, paths or addresses in it.

### Publishing software in the EU

- **Selling, or charging around it, may make you a manufacturer** under the Cyber Resilience Act:
  security updates, a list of components covering at least the top-level dependencies, a way to
  report flaws, and reports of exploited ones in 24 hours (facts `pc-cra-report`, `pc-cra-sbom`).
- **Free, open software that its maker doesn't monetize is outside,** and so is contributing to
  somebody else's project (fact `pc-cra-oss`). Donations beyond what the work costs can count as
  monetizing; donations without a wish for profit don't (fact `pc-cra-donations`).
- **A foundation or company that sustains open source** for commercial use is a "steward", with
  lighter duties; reporting starts for it on 2027-12-11 (fact `pc-cra-steward`).
- **A chatbot says it's a machine, and generated media is marked,** under Article 50 of the AI
  Act; systems already on the market before August 2026 had until 2026-12-02 for the marking
  (fact `pc-ai-marking`). An open source license doesn't exempt from Article 50 (fact
  `pc-ai-oss`).

### A security contact

`SECURITY.md` says which versions get fixes, where to report in private, and when you'll answer
(fact `pc-github-policy`). A website adds `/.well-known/security.txt`, with `Contact` and an
`Expires` date somebody renews (fact `pc-securitytxt`).

## Mistakes

- **"We don't sell data, so privacy law doesn't apply."** Holding it is enough.
- **"It's only an IP address, a hash or an employee's record."** Each can be personal data.
- **Consent for everything.** Use another legal basis where it fits: consent can be withdrawn.
- **Soft delete called erasure.** A `deleted` flag keeps it all.
- **A cookie banner that loads the trackers first.**
- **"Open source is exempt from the EU's laws",** or "no hobby project is". Ask who monetizes it.
- **A model's summary of a law.** Dates and thresholds here changed within the year.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Personal data in the repository | Real names, emails, exports in fixtures or history | `BLOCKER` | Remove, then treat as a leak |
| No record of personal data | Tables about people, and no list | `GAP` | The small record above |
| No end date | People's data with no deletion job | `GAP` | A period and code (rule 3) |
| Undisclosed telemetry | Network calls or trackers not documented, or before consent | `BLOCKER` | Off by default, documented (rule 6) |
| No security contact | No `SECURITY.md` or private route; an expired `security.txt` | `GAP` | Publish one (rule 7) |
| Compliance nobody needs | Consent tools and processor agreements for a tool that holds nothing | `OVER` | Remove |

## Why

### Collect little, and end it

- **The reason:** the GDPR asks for data "limited to what is necessary" and kept no longer (fact
  `pc-minimize`); it's the cheapest defense anywhere, since what isn't there can't leak.
- **What it costs:** some later questions.
- **When to choose differently:** tax, payroll, safety and quality records have legal minimums.

### Telemetry off by default

- **The reason:** the device rule covers any information (fact `pc-edpb-eprivacy`), and users leave
  tools that report on them in silence.
- **What others do:** some large tools send usage unless told not to.
- **What it costs:** little knowledge of real use. Ask people.
- **When to choose differently:** an internal tool whose users have been told.

## Facts

Each named elsewhere in this module by its ID. Checked 2026-12-24. EU laws were read at the EU
Publications Office, since EUR-Lex refuses scripts.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pc-minimize` | GDPR Art. 5(1)(c) and (e) | [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679) | "adequate, relevant and limited to what is necessary in relation to the purposes for which they are processed" | 2026-12-24 | 2027-12-24 |
| `pc-household` | GDPR leaves out household use by a person | [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679) | "in the course of a purely personal or household activity" | 2026-12-24 | 2027-12-24 |
| `pc-pseudonym` | Pseudonymized data is still personal data | [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679) | "which could be attributed to a natural person by the use of additional information should be considered to be information on an identifiable natural person" | 2026-12-24 | 2027-12-24 |
| `pc-records` | GDPR Art. 30(5): the small firm's exemption and its limits | [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679) | "employing fewer than 250 persons unless" and "the processing is not occasional" | 2026-12-24 | 2027-06-24 |
| `pc-breach` | GDPR Art. 33: breach notice | [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679) | "not later than 72 hours after having become aware of it" | 2026-12-24 | 2027-06-24 |
| `pc-eprivacy` | ePrivacy Art. 5(3): consent to store or read on a device | [Directive 2002/58/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02002L0058-20091219) | "the storing of information, or the gaining of access to information already stored, in the terminal equipment" | 2026-12-24 | 2027-06-24 |
| `pc-edpb-eprivacy` | EDPB: that rule is wider than personal data | [Guidelines 2/2023, PDF](https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf) | "regardless of whether or not it is personal data" and "they do not analyse the application of the exemptions" | 2026-12-24 | 2027-12-24 |
| `pc-wp194` | EU regulators: analytics needs consent | [WP194, PDF](https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2012/wp194_en.pdf) | "not strictly necessary to provide a functionality explicitly requested by the user" | 2026-12-24 | 2027-12-24 |
| `pc-cnil` | France exempts some audience measurement | [CNIL](https://www.cnil.fr/en/sheet-ndeg16-use-analytics-your-websites-and-applications) | "cookies used for audience measurement are exempt from consent" and "Most large audience measurement offerings do not fall within the scope of the exemption" | 2026-12-24 | 2027-06-24 |
| `pc-ccpa` | The CCPA's revenue threshold for 2027 and 2028 is $28,488,750; it changes every odd-numbered year | [California Privacy Protection Agency](https://cppa.ca.gov/regulations/cpi_adjustment.html) | "$28,488,750" | 2026-12-26 | 2028-12-26 |
| `pc-ccpa-scope` | CCPA covers employees and business contacts | [Attorney General](https://oag.ca.gov/privacy/ccpa) | "expired on December 31, 2022" | 2026-12-24 | 2027-12-24 |
| `pc-virginia` | Virginia leaves out people acting for work | [Code of Virginia](https://law.lis.virginia.gov/vacodefull/title59.1/chapter53/) | "does not include a natural person acting in a commercial or employment context" | 2026-12-24 | 2027-12-24 |
| `pc-omnibus` | The digital omnibus is in committee | [Parliament, 2025/0360(COD)](https://oeil.secure.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360%28COD%29) | "Awaiting committee decision" | 2026-12-24 | 2027-02-24 |
| `pc-cra-report` | CRA reporting since 2026-09-11, first warning in 24 hours | [Commission](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) | "As of 11 September 2026, manufacturers are required to report actively exploited vulnerabilities and severe incidents" and "early warning within 24 hours" | 2026-12-24 | 2027-06-24 |
| `pc-cra-dates` | CRA Art. 71: applies in full from 2027-12-11 | [Regulation 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R2847) | "This Regulation shall apply from 11 December 2027." | 2026-12-24 | 2027-06-24 |
| `pc-cra-sbom` | CRA Annex I: a bill of materials | [Regulation 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R2847) | "covering at the very least the top-level dependencies of the products" | 2026-12-24 | 2027-12-24 |
| `pc-cra-oss` | CRA and open source | [Commission](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source) | "not monetised by their manufacturers should not be considered to be a commercial activity" and "does not apply to developers who contribute with source code to free and open-source software that are not under their responsibility" | 2026-12-24 | 2027-06-24 |
| `pc-cra-donations` | CRA recitals: when donations are commercial | [Regulation 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R2847) | "accepting donations exceeding the costs" and "Accepting donations without the intention of making a profit should not be considered to be a commercial activity." | 2026-12-24 | 2027-12-24 |
| `pc-cra-steward` | CRA: stewards report from 2027-12-11 | [Commission](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) | "open-source software stewards are subject to reporting obligations (Article 24(3)) from 11 December 2027" | 2026-12-24 | 2027-06-24 |
| `pc-ai-dates` | AI Act: applicable since 2026-08-02; high-risk uses from 2027-12-02 | [Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | "became applicable on 2 August 2026" and "Starting on 2 December 2027, high-risk AI systems will be subject to strict obligations" | 2026-12-24 | 2027-06-24 |
| `pc-ai-high-risk` | High-risk dates as amended: Annex III uses, then AI in regulated products | [Regulation 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026R1744) | "2 December 2027 as regards AI systems" and "2 August 2028 as regards AI systems" | 2026-12-26 | 2027-06-26 |
| `pc-ai-marking` | Marking was due by 2026-12-02 on older systems | [Regulation 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026R1744) | "by 2 December 2026" | 2026-12-24 | 2027-06-24 |
| `pc-ai-oss` | AI Act Art. 2(12): open source and Article 50 | [Regulation 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689) | "unless they are placed on the market or put into service as high-risk AI systems or as an AI system that falls under Article 5 or 50" | 2026-12-24 | 2027-06-24 |
| `pc-securitytxt` | `Contact` and `Expires` are required | [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.txt) | "MUST always be present" | 2026-12-24 | 2027-12-24 |
| `pc-github-policy` | What goes in `SECURITY.md` | [GitHub](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository) | "add information about supported versions of your project and how to report a vulnerability" | 2026-12-24 | 2027-06-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| EU law and the Commission's policy pages | GDPR, ePrivacy, Cyber Resilience Act, AI Act | Reuse allowed with the source named; the Commission's pages CC BY 4.0 |
| EDPB, Article 29 Working Party, CNIL | Reading of the device rule | Reuse with the source named: short quotes |
| California and Virginia | Thresholds and scope | Public law and agency pages |
| RFC 9116, GitHub Docs | Security contacts | IETF Trust; CC BY 4.0: short quotes |
| This repository's practice | Telemetry default, separate identity, small record | Our own words |
