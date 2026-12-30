# Quoting and selling made-to-order metalwork

Read this for pricing a custom job, writing the quote, checking a customer's order terms, tariffs on
steel goods crossing a border, export control, sales tax, freight class, damage claims and tie-down.

Which plate and whose melt is `structural-and-wear-plate`'s, certificates and traceability
`shop-quality`'s, nesting and yield `cad-to-cut`'s, material counts `stock-and-material-planning`'s,
quote records `epicor-kinetic`'s, and buying a machine `buying-machines`'. US rules unless a line
says otherwise. It isn't legal, tax or customs advice: each part names who decides. Any computer
will do; at work, IT says which tools may hold a customer's file.

## Rules

1. **Build the price from its parts, for each quantity.** Material over yield, setup once a lot, run
   time a piece, outside work at its minimum, packing by the crate. Then margin, then the minimum.
2. **Margin divides, markup multiplies.** For a 20% margin, price = cost ÷ 0.80. Adding 20% to cost
   leaves a margin of 16.7%.
3. **Put a last date on the price, and tie it to the steel.** Under the Uniform Commercial Code a
   merchant's signed promise to hold an offer open binds, for up to three months (fact `qas-firm`).
4. **Read the customer's order before accepting it.** Its added terms can join the contract unless
   you limited acceptance to yours, they alter it materially, or you object in time (fact
   `qas-forms`).
5. **Classify before you quote a duty.** The tariff number decides between 50% and 15% on steel
   goods that look alike. A customs broker, or a binding ruling from US Customs, decides the number.
6. **Name who pays duty, freight and tax, and where the risk passes.** Silence means a fight.
7. **Never decide origin, export or exemption questions from this page or an AI tool.** Collect the
   facts, then ask the broker, the export counsel or the accountant.

### Building a price: a made-up job

Invented rates. One 24 × 36 × 1/2 in blank weighs 122.5 lb (0.2836 lb/in³); 80% yield; steel $0.60 a
pound; setup 1.5 h at $95 a lot; each part 0.25 h cutting at $120 and 0.5 h welding at $85, with $6
of consumables; paint $15 each, $150 minimum; a $40 crate holds ten; 20% margin.

| Quantity | Cost | Price | Each | Setup, paint and packing, share of cost |
|---:|---:|---:|---:|---:|
| 1 | $502.89 | $628.61 | $628.61 | 66% |
| 5 | $1,184.43 | $1,480.54 | $296.11 | 28% |
| 50 | $9,611.82 | $12,014.77 | $240.30 | 11% |

- **Quote each quantity on its own.** Selling one at the 50-piece price loses more than half its
  cost.
- **Test the steel price.** Here steel that costs 10% more adds 3.9% to cost at five pieces: hold
  the price and the margin falls from 20% to 16.9%.
- **Correct the rates from closed jobs,** and compare estimate with actual before changing the
  margin.

### What the quote says

Scope and drawing revision; what's left out; material grade and certificates; quantity breaks;
tolerances and inspection; who supplies hardware, paint and testing; lead time counted from approved
drawings and deposit, not from today; price's last date; what happens if steel or a duty moves
before the order; delivery term with its place; payment; tax; change orders in writing; and "This
offer is limited to these terms." A lawyer in your state writes the terms once, since each state
enacts its own text of the Code.

- **FOB (free on board) with its place, and who carries the risk.** FOB your dock puts carriage
  risk on the buyer once the carrier has it; FOB their site keeps it yours (fact `qas-fob`). Many
  customers now use Incoterms instead: write the edition, "FCA [your dock] Incoterms 2020".
- **DDP (delivered duty paid) makes the seller pay the buyer's import duty** (fact `qas-ddp`). Don't
  offer it to another country without a broker's figure.

### Tariffs: check the date before the number

As of 2026-12-28. Look for a newer proclamation in the Federal Register, and Customs' cargo
messages, before quoting an import. The importer owes the duty (fact `qas-importer`).

| Goods entering the US | Section 232 duty | Fact |
|---|---|---|
| Mill products, structures, steel woven cloth, forgings, the catch-all for steel articles (Annex I-A) | 50% added | `qas-232-50` |
| Listed derivatives (Annex I-B, and mobile machines in I-C) | 25% added; I-C until 2027-12-31 | `qas-232-ib` |
| Listed industrial machinery and its parts, crusher and screen parts of 8474.90 among them (Annex III) | 15% in total with the normal duty, until 2027-12-31 | `qas-232-iii` |
| Goods outside chapters 72, 73, 74 and 76, metal under 15% of weight | none | `qas-232-ib` |

- **The duty falls on the whole customs value,** labor and paint included, not the steel in it (fact
  `qas-232-full`).
- **Lower rates exist** for some UK goods, listed partners, USMCA machines and goods whose metal is
  US melted. That last test is now 85% of the metal's weight (fact `qas-232-us`): keep mill
  certificates.
- **Other duties:** goods of 60 economies pay 10% or 12.5% under Section 301 since 2026-07-24, but
  not steel articles or derivatives already under Section 232 (fact `qas-301`).
- **Goods of Canada on Customs' Section 338 list** pay 50% more since 2026-08-22, on top of
  Section 232 (fact `qas-338`). Some structures (7308.90) and welding electrodes are on it.
- **Pending:** 14 more derivatives, parts of welding machines among them, were proposed in August
  2026 (fact `qas-proposed`). No decision was found.
- **Selling to Canada:** its surtax on US steel goods is 25% or, on goods in a second list since
  2026-09-08, 50% (fact `qas-canada`). The Canadian importer pays it, and can ask about remission.
  Mexico wasn't checked.
- **USMCA origin** needs a certification with set data, in any format; one may cover repeat
  shipments for 12 months (fact `qas-usmca`). Being made here isn't proof.

### Export and drawings

- **Most fabricated parts are EAR99,** the export rules' catch-all class, which usually ships
  without a license, but not to a barred person, place or use (fact `qas-ear99`). Search the
  government's Consolidated Screening List for the buyer, consignee and end user, every order, and
  keep the result (fact `qas-csl`).
- **A drawing can be an export.** Under ITAR, which covers defense articles, showing controlled
  technical data to a foreign person inside the US counts (fact `qas-itar`), an employee or cloud
  administrator included. If a customer marks a drawing ITAR or CUI (controlled unclassified
  information), stop: no quoting site, no shared drive, no AI tool, until their export officer and
  your IT say where it may go.

### Sales tax and origin claims

- **Charge tax or hold a certificate.** New York gives the seller 90 days from delivery to get a
  properly completed one, and doesn't accept other states' certificates (fact `qas-ny-cert`). An
  out-of-state seller must register there past $500,000 **and** 100 sales in four sales tax quarters
  (fact `qas-ny-nexus`). Other states differ; the accountant keeps the list.
- **"Made in USA" on a label** needs all or virtually all US content (fact `qas-musa`). Imported
  steel in a mostly-steel part puts that in doubt; "Made in USA of imported steel" states what's
  true.

### Freight, packing and tie-down

- **Class follows density for most freight** (fact `qas-class`): weight ÷ volume of the whole skid
  or crate. Four 4 × 8 ft × 1/2 in sheets on a 60 lb skid 4 in high: 2,674 lb ÷ 16 ft³ = 167 lb/ft³,
  class 50. Weigh and measure it packed.
- **Count, look and write damage on the delivery receipt before signing.** A carrier can't set less
  than nine months to claim (fact `qas-claim`), but clean paper is hard to dispute. Photograph
  it at both ends.
- **Tie-downs on a truck in interstate commerce of 10,001 lb rating or more:** their combined
  working load limit is at least half the cargo's weight (fact `qas-wll`), each counted at its
  weakest part, anchor included (393.108), and length sets a minimum count (fact `qas-count`). A
  chain hooked to the load, or passed around it back to the same side, counts half; one over it to
  the other side counts whole. A 10,000 lb, 12 ft load needs 5,000 lb counted, and three if
  nothing blocks it in front; a machine on wheels or tracks, four (393.130). Coils differ.

## Mistakes

- **Marking up when the target was a margin.** At 20% it leaves 4% of the price on the table.
- **Pricing the piece and multiplying.** Setup, minimums and crates vanish from small lots.
- **Quoting "tariff included" with no number or date.**
- **Using the old steel-content sum for the duty.** That ended 2026-04-06.
- **Answering an order with "OK" and never reading its terms.**
- **Giving a quoting tool or AI chat a customer's drawing** before checking its markings and terms.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Controlled drawings | ITAR or CUI marked files in shared drives, quoting sites or AI chats | `BLOCKER` | Stop, tell the export officer |
| Tariff figures | A rate with no date, tariff number or source | `BLOCKER` | Date it; have the broker classify |
| Margin | Markup used where the policy says margin | `BLOCKER` | Divide by one minus the margin |
| Price expiry | Quotes with no last date or steel clause | `GAP` | Add both |
| Exemptions | Untaxed sales with no valid certificate on file | `GAP` | Get it, or bill the tax |
| Screening | Exports with no saved list search | `GAP` | Search and save it, every order |
| Rates | Shop rates never compared with closed jobs | `DRIFT` | Compare each quarter |
| Terms in force | What counsel approved, and when | `UNVERIFIABLE-HERE` | Ask for the dated copy |

## Why

- **The advice:** price from parts, date the price, classify before stating a duty, object to terms.
- **The reason:** fixed costs swamp small lots, and US steel duties were rewritten in April and June
  2026 and Canada's in September.
- **What others do:** many shops price by the pound or by last time's number. Quick, and fine for
  repeats.
- **What it costs:** minutes a quote, a broker's fee, and some lost customers.
- **When to choose differently:** a small, common part for a known customer can come off a price
  list built this way and reset when steel moves.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `qas-firm` | Firm offers | [UCC 2-205](https://www.law.cornell.edu/ucc/2/2-205) | "in no event may such period of irrevocability exceed three months" | 2026-12-28 | 2027-12-28 |
| `qas-forms` | Added terms between merchants | [UCC 2-207](https://www.law.cornell.edu/ucc/2/2-207) | "they materially alter it" | 2026-12-28 | 2027-12-28 |
| `qas-fob` | Risk by delivery place | [UCC 2-509](https://www.law.cornell.edu/ucc/2/2-509) | "the risk of loss passes to the buyer when the goods are duly delivered to the carrier" | 2026-12-28 | 2027-12-28 |
| `qas-ddp` | DDP seller pays duty | [ICC](https://iccwbo.org/business-solutions/incoterms-rules/) | "including import clearance and duties" | 2026-12-28 | 2027-12-28 |
| `qas-importer` | Importer owes duty | [19 CFR 141.1](https://www.law.cornell.edu/cfr/text/19/141.1) | "constitutes a personal debt due from the importer to the United States" | 2026-12-28 | 2027-12-28 |
| `qas-232-full` | Full value, from 2026-04-06 | [Proclamation 11021](https://www.govinfo.gov/content/pkg/FR-2026-04-09/html/2026-06960.htm) | "and their derivatives, regardless of metal content" | 2026-12-28 | 2027-02-28 |
| `qas-232-50` | 50% on Annex I-A | [Customs message 68253075](https://content.govdelivery.com/accounts/USDHSCBP/bulletins/4117593) | "50% additional ad valorem rate of duty" | 2026-12-28 | 2027-02-28 |
| `qas-232-ib` | 25%, and the 15% weight floor | [Customs message 68253075](https://content.govdelivery.com/accounts/USDHSCBP/bulletins/4117593) | "25% additional ad valorem rate of duty" | 2026-12-28 | 2027-02-28 |
| `qas-232-iii` | Annex III, 8474.90.00 listed | [Proclamation 11032's annexes](https://public-inspection.federalregister.gov/2026-11314.pdf) | Checked by hand, 2026-12-28: “Parts for the machinery of heading 8474” | 2026-12-28 | 2027-02-28 |
| `qas-232-us` | US-metal test, from 2026-06-08 | [Proclamation 11032](https://www.govinfo.gov/content/pkg/FR-2026-06-04/html/2026-11314.htm) | "copper account for at least 85 percent of weight" | 2026-12-28 | 2027-02-28 |
| `qas-301` | Steel exempt from the 10 or 12.5% | [Trade Representative, July 2026](https://www.govinfo.gov/content/pkg/FR-2026-07-28/html/2026-15181.htm) | "articles of aluminum, of steel or of copper, nor to derivative" | 2026-12-28 | 2027-02-28 |
| `qas-338` | Canada; its list, 2026-10-30 | [Customs message 70314289](https://content.govdelivery.com/accounts/USDHSCBP/bulletins/430e931) | "only goods subject to HTSUS 9903.03.13 are eligible to claim HTSUS 9903.03.15" | 2026-12-28 | 2027-02-28 |
| `qas-proposed` | 14 derivatives proposed | [Commerce, August 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-06/html/2026-15961.htm) | "parts of welding machines and apparatus" | 2026-12-28 | 2027-02-28 |
| `qas-canada` | Canada's 25% and 50% lists | [Customs Notice 25-11](https://www.cbsa-asfc.gc.ca/publications/cn-ad/cn25-11-eng.html) | "the surtax rate increases to 50% of the value for duty" | 2026-12-28 | 2027-02-28 |
| `qas-usmca` | Certification | [19 CFR 182.12](https://www.law.cornell.edu/cfr/text/19/182.12) | "Need not be in a prescribed format" | 2026-12-28 | 2027-06-28 |
| `qas-ear99` | EAR99 | [BIS](https://www.bis.gov/licensing/classify-your-item) | "EAR99 items do not require a license for export, reexport, or transfer (in country) in most situations" | 2026-12-28 | 2027-12-28 |
| `qas-csl` | One search, several lists | [Trade.gov](https://www.trade.gov/consolidated-screening-list) | "consolidation of multiple export screening lists" | 2026-12-28 | 2027-12-28 |
| `qas-itar` | Deemed export | [22 CFR 120.50](https://www.law.cornell.edu/cfr/text/22/120.50) | "technical data to a foreign person in the United States" | 2026-12-28 | 2027-12-28 |
| `qas-ny-cert` | New York certificates | [TB-ST-240](https://www.tax.ny.gov/pubs_and_bulls/tg_bulletins/st/exemption_certificates_for_sales_tax.htm) | "within 90 days" and "Exemption certificates of other states or countries are not valid" | 2026-12-28 | 2027-12-28 |
| `qas-ny-nexus` | New York registration | [Tax department](https://www.tax.ny.gov/pubs_and_bulls/publications/sales/nexus.htm) | "more than 100 sales" | 2026-12-28 | 2027-12-28 |
| `qas-musa` | US origin labels | [16 CFR 323.2](https://www.law.cornell.edu/cfr/text/16/323.2) | "all or virtually all ingredients or components of the product are made and sourced in the United States" | 2026-12-28 | 2027-12-28 |
| `qas-class` | 13 density classes | [Old Dominion](https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes.html) | "density" | 2026-12-28 | 2027-06-28 |
| `qas-claim` | Nine months to claim | [49 USC 14706](https://www.law.cornell.edu/uscode/text/49/14706) | "a period of less than 9 months for filing a claim" | 2026-12-28 | 2027-12-28 |
| `qas-wll` | Half the weight | [49 CFR 393.106](https://www.law.cornell.edu/cfr/text/49/393.106) | "at least one-half times the weight of the article or group of articles" | 2026-12-28 | 2027-12-28 |
| `qas-count` | Count by length | [49 CFR 393.110](https://www.law.cornell.edu/cfr/text/49/393.110) | "Two tiedowns" | 2026-12-28 | 2027-12-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal Register, US Customs, BIS, Trade.gov, US Code and CFR at Cornell | Tariffs, export, claims, tie-down, labels | US government works, public domain |
| Uniform Commercial Code at Cornell | Offers, forms, risk | Copyright of its sponsors; short quotes |
| New York tax department; Canada Border Services Agency | Certificates, nexus; surtax | State's and Crown's; short quotes |
| ICC; Old Dominion Freight Line | Incoterms summary; density classes | Theirs; own words, short quotes |
