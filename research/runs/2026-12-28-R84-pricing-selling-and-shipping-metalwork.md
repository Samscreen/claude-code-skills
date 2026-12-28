# Verification: R84 pricing selling and shipping metalwork (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited, but for one document-sharing link, now a plain note, and
four words in its table of quote templates, reworded to the general case.

Checked 2026-12-28 for the module `quoting-and-selling`. The table has 33 claims and gaps: 25 verified, 3
contradicted in whole or part, 3 gaps a source filled, and 2 rows of claims not verified and not used.
"Our run" is Python 3 on Linux. Tariff facts carry a check-by date of 2027-02-28. Legal text was read at
Cornell's copy of the US Code, the CFR and the Uniform Commercial Code, tariff text at govinfo.gov.

| Claim | Result | Source opened (2026-12-28) |
|---|---|---|
| Steel duty falls on the whole customs value from 2026-04-06, not the metal in it | verified | Proclamation 11021, 91 FR 18201 |
| Annex I-A steel goods pay 50% | verified | Customs message 68253075; Proclamation 11032's annexes |
| Fabricated structures and parts all pay 50% | contradicted in part: parts of crushers and screens (8474.90.00) are on Annex III, 15% in total with the normal duty until 2027-12-31. Classification decides, and the module says a broker or a Customs ruling does that | Proclamation 11032's annexes |
| Annex I-B derivatives pay 25% | verified | Customs message 68253075 |
| Mobile machinery (Annex I-C) pays 25% until 2027-12-31 | verified | Proclamation 11032, 91 FR 34085 |
| US-melted metal test cut from 95% to 85% of the metal's weight, 2026-06-08 | verified | Proclamation 11032 |
| Goods outside chapters 72, 73, 74 and 76 with under 15% metal by weight pay none | verified | Customs message 68253075 |
| Changes after August 2026: unverified | gap filled: none found to steel rates. The 14 proposed derivatives (2026-08-06, parts of welding machines among them) are still a proposal; robots and industrial machinery (Proclamation 11077, 2026-10-28) got negotiations and no duty, with an update due by 2027-04-26 | Federal Register search; FR 2026-15961, 2026-22385 |
| Section 122 and Section 301 duties "not found in a primary source" | contradicted: both are in the Federal Register. Section 301 duties of 10% or 12.5% on 60 economies began 2026-07-24 and exempt steel articles and derivatives under Section 232 | FR 2026-15181, 2026-03824 |
| Canada's countermeasures: not found | gap filled: 25% on one list of US steel goods, and 50% on a second list since 2026-09-08 | Customs Notice 25-11; SOR/2026-187 |
| Emergency-powers tariffs struck down | verified; not used, since no steel duty rested on them | Supreme Court, 24-1287 |
| The importer owes the duty | verified | 19 CFR 141.1 |
| A merchant's firm offer binds for up to three months | verified | UCC 2-205 |
| Added terms between merchants join unless limited, material or objected to | verified | UCC 2-207 |
| FOB and when risk passes | verified | UCC 2-319, 2-509 |
| DDP seller pays import duty; DAP doesn't | verified | ICC's Incoterms page |
| Most fabricated goods are EAR99, screening still needed | verified: EAR99 needs no license in most situations, with exceptions by person, place and use. "Most fabricated parts" is our reading of "the majority of commercial products" | BIS; Trade.gov |
| Consolidated Screening List | verified | Trade.gov |
| Showing ITAR data to a foreign person in the US is an export (secondary in the report) | verified at the primary source | 22 CFR 120.50 |
| New York: 90 days to get a certificate | verified | New York TB-ST-240 |
| The multistate resale certificate can't be used for a manufacturing exemption | verified, but incomplete: New York doesn't accept other states' certificates at all, and the module says so | Multistate Tax Commission form; New York TB-ST-240 |
| New York registration at $500,000 and more than 100 sales | verified: both, over four sales tax quarters | New York tax department |
| Unqualified "Made in USA" needs all or virtually all US content | verified | 16 CFR 323.2; FTC guidance |
| USMCA certification: no set form, a 12-month blanket, nine data elements (snippet in the report) | verified for the form and the blanket. The rule's own list is numbered past nine, so the module gives no count | 19 CFR 182.12 |
| 13 density classes since 2025-07-19 | verified | Old Dominion's page, updated 2026-12-22 |
| Docket 2026-3 changes mixed-shipment rules on 2027-01-23 | contradicted: disapproved, nothing changes | Old Dominion's page |
| Nine months to file a cargo claim | verified: a floor under what a carrier may set | 49 USC 14706 |
| Tie-downs hold half the cargo's weight | verified | 49 CFR 393.106 |
| Tie-down count by length | verified | 49 CFR 393.110 |
| The price calculator and its table | verified by our run: $628.61, $1,480.54 and $12,014.77 for 1, 5 and 50. The report's last figure is a cent higher, from rounding | our run |
| Class and tie-down examples; a 10% steel rise | gap filled: worked out for the module | our run |
| Short-validity habits, setup against arc time, quoting studies (Knoblach; Gonzalez and Butler; Verlinden), FMA figures | not verified: pages refused or only secondary; not used | none |
| Everything else in the report (ERP release claims, FTC penalty sum, load crossover points, bill of lading text, Mexico) | not checked and not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R84 · FORM: research-result v1
Save as: R84-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R84: Pricing, selling and shipping made-to-order metalwork (state on 28 December 2026)

The single most important finding is about tariffs. Since 6 April 2026 the Section 232 steel duty has been charged on the **full customs value** of the article.\[1\] Imported plain steel parts, structures, woven screen cloth and "articles of iron or steel, nesoi" are on the **50% list (Annex I-A)**.\[2\] That puts any steel-goods competitor or imported input you price against at 50% on 28 December 2026. Only a named list of mobile industrial equipment and machinery has a temporary 25% rate, which runs to 31 December 2027.\[2\] Most of the seven "What we believe" items hold. Two need correcting: the tariff picture is more severe and more specific than "rates changed", and a manufacturing exemption needs a state-specific certificate, not just "the customer's certificate". Two items, the setup-versus-arc-time claim and the "short expiry is ordinary" claim, have no measured source and are marked not found.

How to read this report: **[opened]** means I opened the page and copied the quote from it. **[snippet only]** means the text came from a search result because the page did not open or render. Under rule 10 snippet-only claims are not sources, so each is repeated under "Not found" for the receiving session to confirm.

## TL;DR

- Price from cost with margin, not markup: price = cost ÷ (1 − margin). A 25% markup equals a 20% margin. Setup, minimum lot charges and packing make up about 28% of cost at quantity 5 in the made-up example, and that share falls as quantity rises.
- On 28 December 2026, steel mill products and listed steel derivatives (including HTS 7308.90.95 structures/parts, 7314.19.01 woven cloth and 7326.90.86.88 articles nesoi) carry a 50% Section 232 duty on full value. The importer of record pays it. Your domestic sale carries no duty, but every imported input and import-competing quote does.
- Ordinary steel parts are usually EAR99 and need no license to most places. You must still screen every buyer against the denied-party lists and keep the record. Sales tax follows the delivery state unless a valid certificate is on file: a resale form for resale, and a state-specific form for a manufacturing exemption.

## 1. Summary (what a professional must know today)

1. **Margin ≠ markup.** Margin m and markup k are linked by m = k/(1+k), so a 25% markup is a 20% margin. A calculator should take one of them, never both. (Arithmetic identity; shown in the calculator below.)
2. **The Section 232 duty is charged on full value, not metal content.** This has been true for entries since 6 April 2026 under Proclamation 11021\[1\]\[3\] [opened, via Proclamation 11032's recital].
3. **Plain steel goods are at 50%.** Annex I-A lists 7308.90.95 (structures and parts), 7314.19.01 (woven cloth, which covers screen media), 7325.99.50 (cast steel articles), 7326.19.00 (forged articles) and 7326.90.86.88 (articles nesoi) at 50%\[2\] [opened].
4. **A temporary 25% applies only to the products listed in Annex I-C** (mobile industrial equipment and machinery). It runs from 8 June 2026 to 31 December 2027 and reverts on 1 January 2028\[2\] [opened]. One secondary tracker reads this as a general "base rate reset to 25%".\[4\] That is wrong (see Corrections).
5. **The "made entirely of US steel" threshold dropped from 95% to 85% by weight** of the metal content on 8 June 2026\[2\] [opened]. Your melt-origin records are now worth money to customers who import derivatives.
6. **The IEEPA tariffs are gone.** In Learning Resources v. Trump, 607 U.S. 229 (2026), decided 20 February 2026, "the U.S. Supreme Court held 6-3 that IEEPA does not authorize the President to impose tariffs" (Cornell LII Wex, opened by the enricher). Section 232 steel duties were not IEEPA tariffs and remain.
7. **The importer pays duty.** Under Incoterms 2020 DDP the seller takes on import clearance and duties. Under DAP the buyer does [snippet only for the ICC text].\[5\]
8. **Export control:** "The majority of commercial products are designated EAR99 and generally will not require a license" (ITA/BIS guidance)\[6\] [opened]. Screening the buyer is still required for every sale.\[6\]
9. **ITAR technical data:** releasing it to a foreign person is an export. Cloud storage avoids being an export only if it meets the 22 CFR 120.54(a)(5) end-to-end encryption conditions. A hosted AI tool that decrypts your drawing to read it does not meet them [secondary, snippet only].\[7\]
10. **Sales tax:** without a certificate the seller "is obliged to collect the tax for the state in which the property or service is delivered" (MTC uniform certificate) [opened]. Illinois does not use a good-faith standard [opened].\[8\]
11. **Battle of the forms:** under UCC 2-207 a buyer's purchase order or a seller's acknowledgment can form a contract even when it adds terms. Between merchants, added terms become part of the deal unless they materially alter it, the offer limited acceptance to its own terms, or someone objected in time\[9\] [opened].
12. **Freight class:** NMFTA Docket 2025-1 took effect on 19 July 2025. In Old Dominion's words, "About 2,000 commodity listings moved from commodity-based to density-based classes, and a new 13-tier density scale added classes 50 and 55." The densest band is class 50 at 50 lb/ft³ or more, which is where crated plate usually lands [snippet only].
13. **Freight claims:** under 49 U.S.C. 14706(e)(1), "A carrier may not provide by rule, contract, or otherwise, a period of less than 9 months for filing a claim against it under this section and a period of less than 2 years for bringing a civil action." The 2 years run from the carrier's written notice disallowing the claim (uscode.house.gov, current through Pub. L. 119-124, opened by the enricher).
14. **Loading your own truck:** the aggregate working load limit of the tiedowns "must be at least one-half times the weight of the article or group of articles" (49 CFR 393.106(d), govinfo 10-1-25 edition, opened by the enricher).
15. **Epicor Kinetic:** Epicor's own Kinetic Browser UX page says 2025.2 is "the final Kinetic release where the Smart Client… will still be available". It also says "With the 2026.1 release, we are replacing the Smart Client (classic forms) with the browser forms" [snippet only]. Kinetic is therefore browser-only on Windows and Linux alike. KORE1 cites Epicor's 2026.100 announcement for "May 2026: Kinetic moves from semi-annual releases to a monthly CI/CD cadence" [secondary].

## 2. Corrections to "What we believe"

| # | Belief | Verdict | Right fact and source |
|---|---|---|---|
| 1 | A 25% markup is a 20% margin | **Confirmed** | 0.25 ÷ 1.25 = 0.20. Arithmetic identity, reproduced in the calculator's assert line. No external source needed. |
| 2 | Setup, handling and yield decide small jobs; arc or cutting time decides few | **Not confirmed: not found** | No measured study was found that apportions small-job cost this way. In the made-up worked example at quantity 5, run time (cutting plus welding) is 30.6% of cost and setup + lot minimums + packing are 28.1%, so arc and cutting time is not negligible. The belief may hold for parts with short run times, but it is unsourced. Treat it as a hypothesis to test against the ERP's quoted-vs-actual data. |
| 3 | A short expiry and a steel-price clause are ordinary since prices began to swing | **Not found** | No survey measuring how common expiry periods or price clauses are was found. FMA's 2023 benchmarking survey tracks quote turnaround time and win-to-bid ratio, not expiry or clauses (subagent, FMA 2023 sample report).\[10\] Legal background only: a merchant's signed firm offer is held open for its stated time, capped at three months, under UCC 2-205\[11\] [snippet only]. |
| 4 | Steel tariffs changed several times in 2025–2026, so any rate must carry its date | **Confirmed and understated** | Proclamation 11021 (2 April 2026, effective 6 April 2026) moved to full customs value with 50% / 25% / 15% tiers. Proclamation 11032 (1 June 2026, effective 8 June 2026) added the temporary 25% Annex I-C list, cut the US-melt threshold from 95% to 85%, and added steel racks\[1\]\[2\] [opened]. A BIS notice of 6 August 2026 proposed 14 more derivatives, including parts of welding machines\[4\]\[12\] [snippet only; the page refused the fetch]. A rate must now carry its **date, its annex (I-A, I-B, I-C or III) and the country of origin**, not just a date. |
| 5 | Most plain steel parts are EAR99 and need no license to most places, but customer, use and country still have to be checked | **Confirmed** | ITA/BIS: EAR99 items "generally will not require a license to be exported or reexported. However, if you plan to export an EAR99 item to an embargoed or sanctioned country, to a party of concern, or in support of a prohibited end-use, you may be required to obtain a license"\[6\] [opened]. |
| 6 | A drawing marked ITAR or CUI limits who may see it and which computer services may hold it | **Partly confirmed; CUI part not found** | ITAR: releasing technical data to a foreign person is an export. Storage or transmission is not an export only if the data is unclassified, end-to-end encrypted with FIPS 140-2 (or successor) modules or equivalent, kept out of § 126.1 countries, and no third party holds the decryption means (22 CFR 120.54(a)(5)) [secondary, snippet only].\[13\] The test is therefore *how* the service holds the data, not which brand it is. CUI handling rules (NIST SP 800-171, DFARS) were not opened this run: not found. |
| 7 | Sales tax follows where goods are delivered, and a resale or manufacturing exemption needs the customer's certificate on file | **Confirmed with a correction** | The delivery-state rule is confirmed by the MTC uniform certificate [opened]. The correction is that the multistate *resale* certificate cannot be used for a manufacturing exemption: "If the Buyer purchases tax free for a reason other than resale, ingredient or component exemption, the Buyer cannot use this form and must provide to the Seller the proper state exemption certificate for that specific exemption" [opened]. Timing rules vary by state; Kansas, for example, requires the certificate no later than 90 days after the sale [opened].\[8\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Section 232 tiers set by Proc. 11021 | 50% metals, 25% derivatives, 15% subset\[2\] | https://public-inspection.federalregister.gov/2026-11314.pdf | "I imposed an ad valorem duty of 50 percent on products made of those metals; an ad valorem duty of 25 percent on derivative products that tend to be predominately composed of those metals"\[2\] | Signed 1 Jun 2026; FR 4 Jun 2026 |
| 2 | Annex I-A basis | 50% on full value | same | "A 50% ad valorem Section 232 tariff shall apply to the full value of the following articles."\[2\] | 4 Jun 2026 |
| 3 | Woven steel cloth (screens) in Annex I-A | 50% | same | "7314.19.01 Iron or steel (other than stainless), woven cloth"\[2\] | 4 Jun 2026 |
| 4 | Steel structures/parts in Annex I-A | 50% | same | "Iron or steel, structures (excluding prefab structures of heading 9406) and parts of structures, nesoi"\[2\] | 4 Jun 2026 |
| 5 | Articles of steel nesoi in Annex I-A | 50% | same | "7326.90.86.88 Articles of iron or steel, nesoi"\[2\] | 4 Jun 2026 |
| 6 | Temporary Annex I-C window | 8 Jun 2026 – 31 Dec 2027 | same | "on or after 12:01 a.m. eastern daylight time on June 8, 2026, until 11:59 p.m. eastern standard time on December 31, 2027"\[2\] | 4 Jun 2026 |
| 7 | Annex I-C rate | 25% (lower for listed partners) | same | "25 percent, unless a lower rate of duty applies"\[2\] | 4 Jun 2026 |
| 8 | What Annex I-C covers | Mobile industrial equipment and machinery | same | "temporarily modify the tariffs imposed on mobile industrial equipment and machinery"\[2\] | 4 Jun 2026 |
| 9 | 15% subset | Fixed industrial machinery and power equipment (+ ag equipment, residential HVAC) | same | "a temporarily-reduced ad valorem duty of 15 percent on a subset of derivative products, namely fixed industrial machinery and power equipment"\[2\] | 4 Jun 2026 |
| 10 | US-melt threshold | 85% by weight (was 95%) | same | "The current threshold of 95 percent shall be modified to 85 percent."\[2\] | 4 Jun 2026 |
| 11 | USMCA goods (Annex I-C) | 25% on non-US content only, 15% floor | same | "a duty of 25 percent shall apply only to the non-U.S. content of the product"\[2\] | 4 Jun 2026 |
| 12 | EAR99 default | Generally no license | https://www.trade.gov/print/pdf/node/111 | "The majority of commercial products are designated EAR99 and generally will not require a license to be exported or reexported."\[6\] | Read 28 Dec 2026 |
| 13 | Screening is required regardless | Denied-party check every sale | same | "you will need to be sure the company/ individual(s) you sell to is not on any denied parties lists"\[6\] | Read 28 Dec 2026 |
| 14 | Made in USA standard | "All or virtually all" | https://www.ftc.gov/made-in-usa-rule | "marketers making unqualified Made in USA claims on labels should be able to prove that their products are “all or virtually all” made in the United States"\[14\] | Page modified 22 Jul 2026 |
| 15 | Penalty for unmarked imports | 10% additional duty | https://www.ecfr.gov/current/title-19/chapter-I/part-134 | "Articles not marked as required by this part shall be subject to additional duties of 10 percent of the final appraised value" | eCFR current to 6 Aug 2026\[15\] |
| 16 | Origin test for marking | Substantial transformation (Part 102 rules for USMCA goods) | same | "Further work or material added to an article in another country must effect a substantial transformation" | eCFR current to 6 Aug 2026\[15\] |
| 17 | Acceptance with extra terms still forms a contract | UCC 2-207(1) | https://www.law.cornell.edu/ucc/2/2-207 | "operates as an acceptance even though it states terms additional to or different from"\[9\] | Read 28 Dec 2026 |
| 18 | Between merchants, added terms join unless… | 2-207(2)(a)–(c) | same | "Between merchants such terms become part of the contract unless"\[9\] | Read 28 Dec 2026 |
| 19 | No certificate means tax at delivery state | Seller collects | https://www.mtc.gov/wp-content/uploads/2023/01/Unif-Resale-Cert-revised-10-14-22.pdf | "obliged to collect the tax for the state in which the property or service is delivered" | Form rev. 14 Oct 2022\[8\] |
| 20 | Manufacturing exemption needs a state form | Not the MTC resale form | same | "the Buyer cannot use this form and must provide to the Seller the proper state exemption certificate" | 14 Oct 2022\[8\] |
| 21 | Illinois exception | No good-faith standard | same | "“Good faith” is not the standard of care to be exercised by a retailer in Illinois." | 14 Oct 2022\[8\] |
| 22 | Economic nexus | Thresholds vary by state | same | "The threshold of sales activity needed to establish sales/use tax economic nexus may differ by state." | 14 Oct 2022\[8\] |
| 23 | Quote spread between toolmakers | 112% to 332% per tool (6 parts, 6 toolmakers)\[16\] | https://www.jknoblach.de/download/Knoblach_SheMet97.pdf | "the range of the offer prices per tool varies between 112%"\[16\] | c. 1997 (subagent)\[17\] |
| 24 | Automated vs experience-based estimating, 50 parts | Smaller mean deviation from actual, significant\[18\] | https://iser.sisengr.org/index.php/iser/article/view/11 | "Standard deviation for the automation is also less"\[18\] | 2013 (subagent) |
| 25 | FMA benchmarking survey size | 28 completed surveys\[10\] | https://cdn.fmamfg.org/uploads/24FMA-773_2023FROB_Sample_VFW.pdf | "a total of 28 completed surveys"\[10\] | 2023 (subagent) |
| 26 | NMFC density scale | 13 bands since 19 Jul 2025 (NMFTA Docket 2025-1) [snippet only] | https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes.html | Snippet: "About 2,000 commodity listings moved from commodity-based to density-based classes, and a new 13-tier density scale added classes 50 and 55." (page body did not render; verify) | Page 24 Nov 2026 |
| 27 | Next NMFC docket | 2026-3, rule 640 (mixed shipments), scheduled 23 Jan 2027\[19\] [snippet only] | same | Snippet: "January 23, 2027 (scheduled, if approved)"\[19\] (verify) | 24 Nov 2026 |
| 28 | Tie-down rule | Aggregate WLL ≥ ½ cargo weight | govinfo, 49 CFR Ch. III (10-1-25 ed.) §393.106(d) (opened by the enricher) | "must be at least one-half times the weight of the article or group of articles" | 10-1-25 edition |
| 29 | Carmack time floors | 9 months to claim, 2 years to sue from written disallowance | uscode.house.gov, 49 U.S.C. 14706(e)(1) (opened by the enricher) | "A carrier may not provide by rule, contract, or otherwise, a period of less than 9 months for filing a claim against it under this section and a period of less than 2 years for bringing a civil action" | Current through Pub. L. 119-124 (15 Oct 2026) |
| 30 | IEEPA tariffs | Unlawful, 20 Feb 2026, 6–3 | Cornell LII Wex, Learning Resources v. Trump (2026) (opened by the enricher) | "the U.S. Supreme Court held 6-3 that IEEPA does not authorize the President to impose tariffs." | 20 Feb 2026 |
| 31 | USMCA certification | No form; 9 data elements; blanket ≤ 12 months [snippet only] | https://trade.cbp.gov/USMCA/s/faqs | Page needs script and refused; snippet: "nine minimum data elements" (verify) | —\[20\] |
| 32 | Epicor Kinetic 2025.2 | Released 15 Oct 2025; last release with Smart Client [snippet only] | https://www.epicor.com/en-us/blog/industries/release-2025-2-of-kinetic/ | Snippet: "2025.2 as the final release supporting Smart Client" (body truncated; verify) | 15 Oct 2025\[21\] |
| 33 | DAP risk point | At destination, before unloading [snippet only] | https://iccwbo.org/business-solutions/incoterms-rules/incoterms-2020/ | Redirected to another ICC page; snippet only (verify) | —\[5\]\[22\] |

## 4. Findings

### 4.1 Question 1: Building a price

**What goes in.** A job price has these parts. Each one should be a separate line in the estimate so it can be compared against actual cost later.

- **Material, with yield and drop.** Charge the steel *consumed* (part weight ÷ nest yield), not the part weight. Price the drop: credit it if it goes back to stock, or charge it as scrap at the scrap price. Steel price must carry its date and melt origin, because both now move with tariffs (see 4.3).
- **Setup**, once per lot: programming, nesting, fixture build and first-piece check.
- **Run time** per part, for each machine or work centre: plasma or oxy-fuel cut, brake, punch, fit, weld, grind.
- **Consumables**: gas, wire, tips, discs. Charge them per part or per arc-hour.
- **Outside work** (paint, galvanising, machining, heat treat), with the vendor's lot minimum.
- **Packing**: crates, skids, banding, and a strongback for long weldments.
- **Overhead.** Apply it either as a plant-wide labour-hour rate or as a machine-hour rate per work centre. Machine-hour rates are better when one cell (for example CNC plasma) carries far more capital than another (a manual weld booth). *No peer-reviewed comparison of the two for fabrication shops was found: not found.*

**Markup against margin.** Margin = (price − cost) ÷ price. Markup = (price − cost) ÷ cost. Price = cost ÷ (1 − margin) = cost × (1 + markup). A 20% margin target entered as "20% markup" under-prices by about 4% of the price, because 1.20 ÷ 1.25 = 0.96.

**Minimum charges, quantity breaks, rush.** A minimum charge stops a one-off from being priced below the cost of opening the job. Quantity breaks come out of the arithmetic, because setup and lot minimums spread over more parts. Rush is a multiplier on the price. *Typical shop minimums or rush premiums from a trade-body survey: not found.* The figures below are made up.

**Accuracy of estimates (measured results).** The evidence is thin, small and unreplicated:

- **Geiger & Knoblach (c. 1997), University of Erlangen-Nuremberg.**
  - Spread between quotes: six toolmakers quoted progressive dies for six sheet-metal parts. Offer prices for the same tool ranged by 112% to 332%.\[16\] This measures quote dispersion, not error against actual cost.
  - Model accuracy: a neural-net model trained on 41 post-calculated tools aimed at about 10% accuracy.\[16\] Snippets report 5–15%,\[16\] but the subagent could not reach that section.\[17\]
  - Replication: none.
- **Gonzalez & Butler (2013), Industrial and Systems Engineering Review 1(2):132–143.**
  - What was measured: in a small machine shop, 50 parts, automated knowledge-based estimating of time to manufacture, compared with experience-based estimating and with actual time.\[18\]
  - Result: the automated method had a smaller mean deviation from actual time, the difference was statistically significant, and its spread was lower.\[18\]\[23\] The abstract gives no percentage, and machining is not fabrication.
  - Replication: none.
- **Verlinden, Duflou, Collin & Cattrysse (2008), Int. J. Production Economics 111(2):484–492.** This is a sheet-metal regression and neural-network case study. Its sample and error figures were not confirmed (no abstract on RePEc): not found.\[24\]
- **The effect of feeding actual job costs back into estimates** (the skill's quoted-against-actual loop): **no measured study found.**
- **FMA's Financial Ratios & Operational Benchmarking Survey (2023 report, fiscal 2022)** had 28 respondents. It tracks quote turnaround and win-to-bid ratio but no estimate-accuracy measure.\[10\]
  - Do not use the secondary report that turnaround rose from 4.5 to 5.7 days and win-to-bid fell from 37% to 24%. FMA's 2019 survey workbook uses 4.5 and 37 as made-up worked examples: "Average Quote Time = 4633 / 1022 = 4.5 (days)" and "Win to Bid ratio = (377/1022) x 100 = 37(%)".
  - FMA's store page gives "42 participating" fabricators for the 2022 edition, not 28.

**Worked example (made-up rates; no company's data).** The part is a wear-plate weldment, blank 24 × 36 × 0.5 in, steel at 0.2836 lb/in³.

- **Material.**
  - Part weight: 24 × 36 × 0.5 × 0.2836 = **122.5152 lb**.
  - Steel consumed at 80% nest yield: 122.5152 ÷ 0.80 = 153.144 lb.
  - At a made-up $0.60/lb: **$91.8864 per part**.
- **Setup:** 1.5 h × $95 = **$142.50 per lot**.
- **Run:**
  - Cutting: 0.25 h × $120 machine-hour = $30.00.
  - Fit and weld: 0.5 h × $85 = $42.50.
  - Total **$72.50 per part**.
- **Consumables:** $6.00 per part.
- **Paint (outside work):** $15 per part, with a $150 lot minimum.
- **Packing:** $40 per crate, 10 parts per crate.
- **Pricing:** target margin 20%, shop minimum charge $250 (made up).

| Qty | Material | Setup | Run | Consum. | Paint | Packing | **Cost** | **Price @20% margin** | **Each** |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 91.89 | 142.50 | 72.50 | 6.00 | 150.00 (min) | 40.00 | **502.89** | **628.61** | 628.61 |
| 5 | 459.43 | 142.50 | 362.50 | 30.00 | 150.00 (min) | 40.00 | **1,184.43** | **1,480.54** | 296.11 |
| 50 | 4,594.32 | 142.50 | 3,625.00 | 300.00 | 750.00 | 200.00 | **9,611.82** | **12,014.78** | 240.30 |

**Reading the example:**

- **Markup check:** at quantity 5, a 25% markup gives 1,184.43 × 1.25 = 1,480.54, the same price as the 20% margin.
- **Rush:** at quantity 5, a +25% rush gives 1,480.54 × 1.25 = **1,850.68**.
- **Setup + paint minimum + packing:**
  - at quantity 5: 332.50 ÷ 1,184.43 = **28.1%** of cost;
  - at quantity 50: 1,092.50 ÷ 9,611.82 = 11.4%.
- **Run time** stays at about 30.6% (quantity 5) to 37.7% (quantity 50) of cost. In this example cutting and welding time matters at every quantity (see Correction 2).

**Calculator (Python 3, standard library only). UNTESTED: it was not executed in this run.** It should reproduce the table above exactly. One caveat: Python's `round` on binary floats may print 12014.77 instead of 12014.78 for the quantity-50 price, whose exact value is 12,014.775.

```python
#!/usr/bin/env python3
"""quote_calc.py - R84 example. Made-up rates only. UNTESTED in R84: run it and
compare with the hand-worked table before relying on it."""
import math

STEEL_LB_PER_IN3 = 0.2836  # carbon steel, approx.

def plate_weight_lb(w_in, l_in, t_in):
    return w_in * l_in * t_in * STEEL_LB_PER_IN3

def job_cost(qty, r):
    part_lb = plate_weight_lb(r["w"], r["l"], r["t"])
    return {
        "material": qty * part_lb / r["yield"] * r["steel_per_lb"],
        "setup": r["setup_h"] * r["setup_rate"],
        "run": qty * (r["cut_h"] * r["cut_rate"] + r["weld_h"] * r["weld_rate"]),
        "consumables": qty * r["consumables"],
        "outside": max(qty * r["paint_each"], r["paint_min"]),
        "packing": math.ceil(qty / r["per_crate"]) * r["crate"],
    }

def price(cost, margin=None, markup=None, minimum=0.0, rush=0.0):
    if (margin is None) == (markup is None):
        raise ValueError("give margin OR markup, not both")
    p = cost / (1 - margin) if margin is not None else cost * (1 + markup)
    return max(p, minimum) * (1 + rush)

RATES = {"w": 24, "l": 36, "t": 0.5, "yield": 0.80, "steel_per_lb": 0.60,
         "setup_h": 1.5, "setup_rate": 95.0, "cut_h": 0.25, "cut_rate": 120.0,
         "weld_h": 0.5, "weld_rate": 85.0, "consumables": 6.0,
         "paint_each": 15.0, "paint_min": 150.0, "per_crate": 10, "crate": 40.0}

if __name__ == "__main__":
    for q in (1, 5, 50):
        c = job_cost(q, RATES)
        total = sum(c.values())
        p = price(total, margin=0.20, minimum=250.0)
        print(q, {k: round(v, 2) for k, v in c.items()},
              "cost", round(total, 2), "price", round(p, 2), "each", round(p / q, 2))
    assert abs(price(100, markup=0.25) - price(100, margin=0.20)) < 1e-9
    print("rush q5:", round(price(sum(job_cost(5, RATES).values()), margin=0.20, rush=0.25), 2))
```

**What an AI tool may draft, and what a person must check.** Any assistant (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models) can draft the calculator and line items. A person must check the margin/markup formula, that yield is applied to material and not labour, the rounding, and that no real company rate went into a hosted tool. Hosted tools send the prompt to the vendor; a model on your own PC does not. On a company PC, IT policy decides which tools may receive job-cost data. Vendor data-retention terms: not found.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Run the calculator | `py quote_calc.py` (Python from python.org or winget) | `python3 quote_calc.py` (Fedora, Ubuntu, Debian, Arch ship Python 3; on Bazzite/immutable use a toolbox/distrobox container) | You install Python; admin rights not needed for a per-user install | Python may be blocked or require IT approval; fall back to the same formulas in a spreadsheet |
| Margin/markup formula | Same on both | Same on both | Same on both | Same on both |
| Hosted AI drafting | Same on both (browser or IDE plug-in) | Same on both | Your choice | Company data rules apply; check which tools IT permits |

### 4.2 Question 2: The quote and the order

**What a quote must say.** The quote should name everything the price depends on, so that a later change is visibly a change:

- **Scope.** Drawing number and **revision**, quantity, and what is excluded.
- **Tolerances.** State where they differ from the drawing's general tolerance.
- **Finish.**
- **Material grade and melt origin.** If the customer needs US-melted steel, say so and price it. The 85% US-melt threshold now carries tariff value for customers who import derivatives (4.3).
- **Delivery term.** Use an Incoterms 2020 rule with a named place for any cross-border sale, or a domestic FOB-origin or FOB-destination term.
- **Lead time** from order and drawing approval.
- **Expiry.**
- **Price-adjustment clause** for steel, with its index and trigger.
- **Payment terms.**
- **Your terms of sale,** and the statement that acceptance is limited to them.

*No trade-body standard list of required quote content was found: not found.* The list above is a drafting checklist, not a cited rule.

**Whose terms win.** UCC 2-207 [opened]:

- An acknowledgment or purchase order that adds terms still "operates as an acceptance… unless acceptance is expressly made conditional on assent to the additional or different terms".\[9\]
- Between merchants, the added terms become part of the contract unless "(a) the offer expressly limits acceptance to the terms of the offer; (b) they materially alter it; or (c) notification of objection to them has already been given or is given within a reasonable time after notice of them is received."\[9\]
- If the papers never match but both sides perform, the contract is "those terms on which the writings of the parties agree, together with any supplementary terms incorporated under any other provisions of this Act."\[9\]

**Practical consequence:**

- If your quote is the offer, it should expressly limit acceptance to its own terms.
- When the customer's purchase order arrives with different terms, object in writing promptly.
- Conflicting ("different", not "additional") terms are treated differently by different US courts. **Contested** in the case law per secondary sources; not resolved here.\[25\]\[26\]

**Expiry and what an expired quote obliges.** Under UCC 2-205, a merchant's signed written offer that promises to stay open cannot be revoked for the stated time, up to three months\[11\] [snippet only, Cornell Wex]. Once the stated time has passed, that firm-offer protection ends. Whether a late acceptance still forms a contract depends on conduct, and on whether you object or perform. *A primary text on lapse after expiry was not opened: not found.*

**Changes after the order.** UCC 2-209 lets a goods contract be modified without new consideration, if done in good faith\[27\] [snippet only, secondary]. Use a written change order that restates revision, price and date.

**Customer-supplied material, first articles, follow-up that wins work, and red-flag customer terms:** not covered this run. No primary source was found. See section 9.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Quote template and terms | Same on both (document or ERP form) | Same on both | Your own template | Use terms your lawyer approved; legal review is outside IT's remit |
| Epicor Kinetic quote entry | Browser client (Smart Client removed in 2026.1) | Browser client, same as Windows [secondary]; Edge Agent helper on Linux: not found | Not applicable unless licensed | Kinetic is licensed per company; IT controls access |
| AI-drafted terms comparison | Same on both | Same on both | Any tool | Do not paste a customer's confidential terms into a tool IT has not approved |

### 4.3 Question 3: Rules that follow the product

**Tariffs on steel and steel goods, 28 December 2026.** These rates come from the text of Proclamation 11032 [opened]. Anything after August 2026 is unverified: see "Not found".

| Product | Rate | Basis | In force |
|---|---|---|---|
| Steel mill products (ch. 72), and Annex I-A derivatives incl. 7308.90.95, 7314.19.01, 7325.99.50, 7326.19.00, 7326.90.86.88 | **50%** of full customs value | Annex I-A, Proc. 11021 as amended | Full value since 6 Apr 2026; 50% rate since 4 Jun 2025\[3\] [secondary] |
| Other derivatives (Annex I-B) | 25% of full value\[3\] | Proc. 11021 | 6 Apr 2026 |
| Fixed industrial machinery, power equipment, ag equipment, residential HVAC | 15% temporary\[2\] | Proc. 11021/11032 | to 31 Dec 2027\[1\] [secondary for the end date] |
| Mobile industrial equipment and machinery (Annex I-C) | 25% temporary; 15% combined floor for listed partners; USMCA goods 25% on non-US content\[2\] | Proc. 11032 cl. (2) | 8 Jun 2026 – 31 Dec 2027 |
| Derivatives whose steel is ≥ 85% US-melted and poured | 10% (Annex I-C goods)\[2\] | Proc. 11032 cl. (2)(c), (4) | 8 Jun 2026 |

**Who pays.**

- The importer of record pays the duty to CBP when the goods enter. *The text of 19 CFR 141.1 was not opened: not found.*
- Under Incoterms 2020 DDP the seller takes on import duties. Under DAP and FCA the buyer does [snippet only].
- A US shop selling US-made parts to a US customer pays no Section 232 duty on that sale. It pays tariff-inflated prices for any imported steel it buys. Its import-competing rivals' quotes rise by the duty.
- What the shop must avoid is passing on a "tariff surcharge" for steel that was not imported. Price clauses should point to an index, not to the word "tariff".

**IEEPA tariffs.** In Learning Resources v. Trump, 607 U.S. 229 (2026), decided 20 February 2026, "the U.S. Supreme Court held 6-3 that IEEPA does not authorize the President to impose tariffs" (Cornell LII Wex, opened by the enricher). Reports of a Section 122 surcharge (24 February to 24 July 2026), and of Section 301 "forced labor" tariffs from 24 July 2026, come only from a secondary newsletter.\[28\] **Not found in a primary source.** Do not quote them.

**Country-of-origin marking.** Imported articles must be marked to the "ultimate purchaser". If your shop *substantially transforms* an imported part (for example cuts, bends and welds it into a new article), you can be the ultimate purchaser, and the marking duty ends with you (19 CFR 134.1(d)(1)) [opened]. Unmarked imports carry an additional 10% duty (19 CFR 134.2) [opened].\[15\]

**Made in USA.** An unqualified claim needs "all or virtually all" US content: final assembly and all significant processing in the US, and all or virtually all components made and sourced there (FTC Rule, 16 CFR 323)\[29\] [opened, summary]. A weldment built from imported plate cannot carry an unqualified "Made in USA". A qualified claim (for example "Made in USA from imported steel") is the safe form. *The penalty amount per violation was not confirmed from a primary page: not found.*

**USMCA certification.** There is no prescribed form. A certification must carry the nine minimum data elements, and a blanket period may not exceed 12 months [snippet only; the CBP FAQ page needs script and refused].\[20\]\[30\] The certifier must be able to back up the claim. Records are kept for five years [secondary].\[31\]

**Export control in plain steps.** Steps 1 and 2 are supported by ITA/BIS [opened]. The 5-year retention in step 3 is from 15 CFR 762.6, which was not opened.

1. **Classify.** Search the Commerce Control List. A product not listed but under BIS jurisdiction is EAR99. If it is unclear, request a BIS classification through SNAP-R.\[6\]
2. **Screen** the buyer, consignee and end user against the denied-party lists.\[6\] Use the Consolidated Screening List, which is a browser tool and works the same on Windows and Linux. Ask about end use, and stop if it points to weapons or a sanctioned destination.
3. **Record** the classification, the screening result with its date, and the shipping documents. Keep them 5 years.
4. **ITAR.** If the customer's drawing is ITAR-marked:
   - only US persons may see it;
   - it may sit only on systems that meet 22 CFR 120.54(a)(5): end-to-end encryption, FIPS 140-2 or successor modules, no third-party key, no § 126.1 countries [secondary].\[32\]

**ITAR and AI tools.** This holds for every hosted assistant (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor): the service decrypts a prompt in order to answer it. Uploading ITAR technical data therefore does not meet the encryption carve-out, and could be a release to foreign persons with access [secondary inference; no DDTC guidance found].\[7\] A model run on your own PC keeps the data local, but the PC itself must still be under US-person-only access. Vendor-specific ITAR or government offerings were not researched: not found. **Rule for the skill: no ITAR or CUI drawing goes into any hosted AI tool.**

**Sales tax across state lines.** Tax follows the delivery state unless an exemption certificate is on file [opened]:\[8\]

- **Resale or component-part purchases:** the MTC uniform form works in the states listed on it.
- **Manufacturing machinery and similar exemptions:** need the state's own certificate [opened].\[8\]
- **Illinois** requires a valid registration or resale number at the time of purchase, not good faith [opened].\[8\]
- **Out-of-state sellers:** owe registration where their sales pass that state's economic-nexus threshold, which differs by state [opened].\[8\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Consolidated Screening List / SNAP-R | Browser, same on both | Browser, same on both | Do not run company screening from a personal PC | Use company account; keep the record in the ERP or compliance folder |
| ITAR drawing storage | Same rule on both: US persons only, compliant encryption | Same rule on both | **Never** on a personal PC or personal cloud | Only on systems IT has set up for ITAR; assume ordinary OneDrive/Google Drive does not qualify unless IT has confirmed it |
| Sales-tax certificates | Same on both (ERP or document store) | Same on both | Not applicable | Store in the ERP against the customer; Kinetic can hold tax-exempt status and certificate data [not verified this run] |

### 4.4 Question 4: Getting it there

**LTL against full truck.** LTL is priced by NMFC freight class, weight and lane. NMFTA Docket 2025-1 took effect on 19 July 2025. In Old Dominion's words, "About 2,000 commodity listings moved from commodity-based to density-based classes, and a new 13-tier density scale added classes 50 and 55." The scale runs from class 400 (under 1 lb/ft³) to class 50 (50 lb/ft³ or more) [snippet only, carrier page]. A crate of 1/2-in plate is usually far above 50 lb/ft³, so it rates class 50. Screens and open weldments can rate much higher, because their crate cube is mostly air.

- **Measure each handling unit**, including the skid.
- **Docket 2026-3** (mixed-commodity rule 640) is scheduled for 23 January 2027, if approved\[19\] [snippet only].
- **Full truckload** is priced per load or per mile, not by class.
- *A primary source for the crossover weight between LTL and full truckload: not found.*

**Packing heavy plate and screens.**

- Plate: on skids with runners, banded, with edge protectors under the banding.
- Screens: crated flat, or on a frame so the media cannot sag. Protect hooked edges.

*Carrier or NMFC packaging-rule text was not opened: not found.*

**Who owns damage under each delivery term.** Incoterms 2020 [snippet only]:

- **EXW and FCA:** risk passes at your premises or the named place (under FCA, when the goods are loaded onto the buyer's collecting vehicle at your premises).\[33\]
- **CPT and CIP:** risk passes when the goods are handed to the first carrier, even though you pay the freight.\[5\]
- **DAP:** risk passes at destination, before unloading. **DPU:** after unloading. **DDP:** at destination, with duties paid by the seller.\[5\]\[34\]

Domestic FOB terms under UCC 2-319 and 2-509 were not opened: not found.

**Claims and time limits.** Under the Carmack Amendment the carrier is liable for actual loss. Under 49 U.S.C. 14706(e)(1), "A carrier may not provide by rule, contract, or otherwise, a period of less than 9 months for filing a claim against it under this section and a period of less than 2 years for bringing a civil action". The 2 years are "computed from the date the carrier gives a person written notice that the carrier has disallowed any part of the claim" (uscode.house.gov, current through Pub. L. 119-124, opened by the enricher). FMCSA's 49 CFR Part 370 requires the carrier to acknowledge a claim within 30 days and to pay, decline or offer within 120 days [snippet only]. Note any visible damage on the delivery receipt before signing. Whoever bears the risk under the delivery term is the one who files.

**Bill of lading.** It is the receipt and the contract of carriage. Its NMFC item and class, weight, piece count and any released-value limit decide what you can recover. *Uniform Straight Bill of Lading text: not opened, not found.*

**Tie-down duties when the shop loads its own truck.** Under 49 CFR 393.106(d) (govinfo 10-1-25 edition, opened by the enricher):

- the aggregate working load limit of the tiedowns "must be at least one-half times the weight of the article or group of articles";
- under (d)(1)–(2), a tiedown attached to the cargo, or attached to the vehicle and passing over the cargo to the same side, counts at "One-half the working load limit";
- under (d)(3), a tiedown passing over the cargo from one side of the vehicle to the other counts at its full WLL.

Separate minimum-count rules by article length apply (393.110).\[35\] Metal coils have their own section (393.120) [snippet only]. Example: a 10,000 lb weldment needs at least 5,000 lb of aggregate WLL.\[35\]

**Shipping to Canada and Mexico.**

- Use an Incoterms rule with a named place.
- Put the nine-element USMCA certification on the invoice if the goods qualify.
- Mexico requires a customs broker (*not opened, not found*).
- Canadian and Mexican duties or surtaxes on US steel goods as of 28 December 2026: **not found**.

**What Epicor Kinetic can hold.** Kinetic as a browser application is the same on Windows and Linux [secondary].\[36\] It plausibly holds the following, but **none of it was verified against Epicor documentation this run, and Epicor's help pages need sign-in (EpicWeb)**:

- ship-via and freight terms;
- part weight and dimensions;
- NMFC class on the part or ship-via;
- tax-exempt certificate data on the customer;
- country of origin and HTS on the part;
- export license or ECCN fields.

**What an AI tool may draft but a person must check.** Any assistant can draft a bill of lading, a packing list, a claim letter or a tie-down count. A person must check:

- the class against measured density;
- the tie-down arithmetic against 393.106 and 393.110;
- the Incoterm and named place;
- the claim date against the 9-month floor;
- that no ITAR drawing is attached.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Carrier rating/BOL portals | Browser, same on both | Browser, same on both | Personal use only | Use company carrier accounts |
| NMFTA ClassIT | Browser subscription, same on both [snippet only] | Same on both | Paid licence; personal licence terms not found | Company subscription |
| Tie-down arithmetic | Same on both | Same on both | Same on both | Same on both |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| quote_calc.py (this report) | Price build-up | R84 draft, untested | 28 Dec 2026 | `py quote_calc.py` | `python3 quote_calc.py` | Apache-2.0 (repository); free for work | This report |
| Python 3 | Runs the calculator | Not checked this run: not found | — | `winget install Python.Python.3` or python.org (per-user install needs no admin) | Preinstalled on Fedora, Ubuntu, Debian, Arch; on Bazzite use `toolbox enter` then `python3` | PSF licence; free for work | not opened |
| Epicor Kinetic | ERP: quotes, jobs, shipping | Monthly releases since May 2026 [secondary]; exact current version not found | 2025.2: 15 Oct 2025; 2026.1: May 2026 [secondary]\[21\]\[37\] | Browser | Browser | Commercial; per company licence | Epicor blog [snippet only] |
| Consolidated Screening List | Denied-party screening | Web service; version n/a | — | Browser | Browser | US government; free | trade.gov [not opened this run] |
| SNAP-R | BIS classification/licence requests | Web service | — | Browser (account) | Browser (account) | Free; needs registration | trade.gov PDF [opened] |
| NMFTA ClassIT / ClassIT+ | Freight class lookup | Not found | — | Browser | Browser | Paid subscription | snippet only |

## 6. Changing in the next 12 months (to 28 December 2027)

- **Section 232 Annex I-C 25% and the 15% reduced rates end at 11:59 p.m. EST on 31 December 2027.** Proclamation 11021 rates return on 1 January 2028\[2\] [opened]. This is three days past the 12-month window. **Flag it now:** quotes for mobile industrial equipment delivered across that date need a tariff clause.
- **BIS proposal (6 August 2026) to add 14 derivative categories**, including parts of welding machines, parts of heat-exchange units, self-propelled cranes and tanker trailers\[4\]\[12\] [snippet only]. Whether it was finalised: **not found**.
- **NMFC Docket 2026-3** (mixed-commodity rule 640), scheduled 23 January 2027 if approved\[19\] [snippet only].
- **Epicor Kinetic.** Monthly releases continue. The final on-premises feature release is reported as 2028.1 (January 2028), with Active Support to 31 December 2029 [secondary].\[38\]\[39\] On-premises customers should plan their path.
- **USMCA joint review** (agreement date 1 July 2026). Its outcome: **not found**.
- **IEEPA refund processing** after Learning Resources: status not found.

## 7. Common mistakes (including AI assistants' mistakes)

1. **Margin and markup swapped.** "Add 20% to cost" gives a 16.7% margin, not 20%. Assistants often present "margin" and "markup" as synonyms. They are linked by m = k/(1+k).
2. **Yield applied to the wrong thing.** Yield applies to material only. Spreading drop over labour hides material cost. Pricing part weight instead of steel consumed under-prices every nest.
3. **Quoting a stale tariff rate.**
   - Assistants trained before 2026 say "25% on steel" (the 2018 rate) or "50% on the steel content".
   - On 28 December 2026 it is 50% of *full value* for Annex I-A goods. 25% applies only to Annex I-B,\[3\] and to Annex I-C until 31 December 2027.
   - "Base rate reset to 25%" (one tracker) misreads Proclamation 11032.\[4\]
   - Always state the date, the annex and the origin.
4. **"The exporter pays the tariff."** The importer of record pays US duty. Under DDP the seller has agreed to bear it. A US shop selling domestically owes no Section 232 duty.
5. **"Steel parts never need an export licence."** EAR99 usually means no licence. Embargoed destinations, listed parties and prohibited end uses still require one, and screening is required on every sale\[6\] [opened].
6. **"Our cloud is ITAR-compliant", or pasting a controlled drawing into a chatbot.** No service is compliant by brand. 120.54(a)(5) turns on end-to-end encryption with no third-party key [secondary].\[13\]\[32\]
7. **"Manufacturers don't charge sales tax."** A sale is taxable at the delivery state unless a valid certificate is on file. A manufacturing exemption needs the state's own form. Illinois uses a registration-number test, not good faith [opened].\[8\]
8. **"An expired quote binds us."** A firm offer holds only for its stated time, at most three months\[11\] [snippet only]. After expiry it no longer binds, but performing on a late purchase order can create a contract on mixed terms under 2-207(3)\[9\] [opened].
9. **"Made in USA" on a weldment of imported plate.** It fails "all or virtually all"\[40\] [opened]. Use a qualified claim.
10. **Freight class from the old 11-band table.** Dense freight can now reach class 55 or 50\[41\] [snippet only].

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Federal Register, eCFR, FTC, trade.gov, FMCSA pages | US government work, public domain (17 U.S.C. 105) | Yes, exactly | Yes | n/a | Agency, document, URL, date |
| MTC Uniform Resale Certificate | Not stated on form: not found | Short phrase only | Yes | n/a | Multistate Tax Commission, rev. 14 Oct 2022 |
| Cornell LII, UCC 2-207 | UCC text © ALI/ULC; LII terms of use | Short phrase only | Yes | n/a | LII / Legal Information Institute, URL |
| Justia (SCOTUS opinion) | Opinion text public domain; site © Justia | Opinion text yes | Yes | n/a | Learning Resources v. Trump (2026) |
| ICC Incoterms® 2020 | © ICC; trademark | Short phrase only | Yes | n/a | "Incoterms® 2020, ICC" |
| ODFL, Epicor (vendor), FMA, journal and author pages | © owners | Short phrase only | Yes | n/a | Name, full citation or URL, date |
| Secondary law-firm/vendor pages (ITAR, tariff trackers) | © owners | Short phrase only | Yes, labelled secondary | n/a | Name + URL, "secondary" |
| quote_calc.py | Apache-2.0 (this repo) | Yes | Yes | Yes | R84 |

## 9. Not found, contested, not covered

**Snippet-only claims.** The receiving session must open these and copy the quote, or else drop them:

- SCOTUS Learning Resources v. Trump, 20 Feb 2026: the enricher has since opened the Cornell LII Wex summary ("held 6-3 that IEEPA does not authorize the President to impose tariffs"). The opinion text itself is still to be opened.
- 49 CFR 370.5/370.9. The 49 U.S.C. 14706(e)(1) floors were opened by the enricher at uscode.house.gov.
- 49 CFR 393.106(d) text: the FMCSA page body did not render. The enricher has since opened the govinfo 10-1-25 edition ("must be at least one-half times the weight of the article or group of articles").
- NMFC 13-band scale (NMFTA Docket 2025-1) and Docket 2026-3: the ODFL page body did not render.
- Incoterms 2020 risk points: the ICC page redirected.
- UCC 2-205 (Cornell Wex) and 2-209.
- 22 CFR 120.54(a)(5): secondary only.
- USMCA nine elements: the CBP FAQ needs script.
- Epicor 2025.2 / 2026.1 dates: the blog body was truncated.
- BIS proposed derivatives notice of 6 Aug 2026: federalregister.gov refused (bot block).

**Pages that refused** (and what I hoped to find):

- federalregister.gov 2026-15961: the 14 proposed derivatives and the comment deadline.
- trade.cbp.gov/USMCA FAQs: the nine data elements, quoted exactly.
- iccwbo.org Incoterms 2020 page: the rule table.
- Springer (Masmoudi et al. 2007, weld cost estimation): the error figures (via subagent).
- Scribd (Knoblach 1998): excluded.
- Epicor EpicWeb help: needs sign-in; wanted the fields for NMFC, HTS, ECCN and tax certificates.

**Contested.**

- Steel "base rate reset to 25%" (tariffos tracker) against the text of Proclamation 11032, which applies 25% only to Annex I-C.\[2\]\[4\] I side with the primary text.
- How 2-207 treats *different* (not additional) terms: courts split, per secondary sources.\[25\]

**Not found.**

- A measured split of small-job cost between setup and run.
- How common short expiry periods and steel-price clauses are.
- Any study of the effect of feeding quoted-against-actual data back into estimates.
- Machine-hour against labour-hour overhead comparisons for fabrication.
- Typical minimum and rush charges.
- 19 CFR 141.1 text.
- The FTC penalty amount.
- CUI rules (NIST SP 800-171 / DFARS 252.204-7012).
- Canadian and Mexican measures on US steel goods.
- USMCA joint review outcome.
- The current Python version.
- Each AI vendor's data and ITAR terms.

**Not covered** (no time to reach primary sources):

- customer-supplied material;
- first-article inspection terms;
- follow-up practices that win work, with evidence;
- clause-by-clause review of customer terms a small shop should not sign (unlimited indemnity, consequential damages, pay-when-paid, unilateral change rights, flowed-down ITAR/DFARS clauses are the usual candidates, but this list is unsourced);
- bill-of-lading form text;
- Mexican broker requirements;
- LTL/truckload crossover economics.

## Sources

1. [Section 232 Steel, Aluminium & Copper Tariffs (2026)](https://www.batongls.com/news/section-232-steel-aluminium-copper-derivatives.html)
2. <https://public-inspection.federalregister.gov/2026-11314.pdf>
3. [Section 232 Tariffs in 2026: Rates and Scope](https://airliftusa.com/tariff-updates/section-232)
4. [Section 232 steel tariffs (25%)](https://tariffos.com/en/measures/section-232-steel)
5. [Incoterms® rules - ICC - International Chamber of Commerce](https://iccwbo.org/business-solutions/incoterms-rules/incoterms-2020/)
6. <https://www.trade.gov/print/pdf/node/111>
7. [ITAR compliant AI: which tools can hold technical data](https://jazz.security/dlp-explained/dlp-basics/itar-compliant-ai-tools/)
8. <https://www.mtc.gov/wp-content/uploads/2023/01/Unif-Resale-Cert-revised-10-14-22.pdf>
9. [§ 2-207. Additional Terms in Acceptance or Confirmation.](https://www.law.cornell.edu/ucc/2/2-207)
10. <https://cdn.fmamfg.org/uploads/24FMA-773_2023FROB_Sample_VFW.pdf>
11. [option](https://www.law.cornell.edu/wex/option)
12. [Federal Register :: Request for Public Comments on the Proposed Implementation of Duties on Additional Aluminum, Steel, and Copper Derivative Articles Under Section 232](https://www.federalregister.gov/documents/2026/08/06/2026-15961/request-for-public-comments-on-the-proposed-implementation-of-duties-on-additional-aluminum-steel)
13. [What is ITAR? Technical data, exports and EAR99](https://jazz.security/dlp-explained/dlp-basics/what-is-itar/)
14. [Made in USA Rule](https://www.ftc.gov/made-in-usa-rule)
15. <https://www.ecfr.gov/current/title-19/chapter-I/part-134>
16. <https://www.jknoblach.de/download/Knoblach_SheMet97.pdf>
17. Cost Estimation for Sheet Metal Production (copy of a paper on a document-sharing site, read but not linked)
18. <https://iser.sisengr.org/index.php/iser/article/view/11>
19. [NMFC Class Changes: Timeline & Helpful Info for Shippers](https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes.html)
20. [FAQs](https://trade.cbp.gov/USMCA/s/faqs)
21. [Release 2025.2 of Kinetic: Purpose-Built for the Future of Manufacturing](https://www.epicor.com/en-us/blog/industries/release-2025-2-of-kinetic/)
22. [ICC Digital Library](https://library.iccwbo.org/content/tfb/BOOKS/BK_0049/BK_0049_03_Introduction.htm)
23. ["A Case Study for Financial Feasibility of Automated Costing Support in" by Benito A. Gonzalez](https://scholarworks.utrgv.edu/leg_etd/540/)
24. [Cost estimation for sheet metal parts using multiple regress](https://ideas.repec.org/a/eee/proeco/v111y2008i2p484-492.html)
25. [UCC Article 2 — Sale of Goods (US)](https://docs.chaindoc.io/handbook/us/foundation/ucc-article-2)
26. [UCC 2-207](https://virtuallawtutor.com/ucc-2-207/)
27. [Dialogue About the Doctrine of Consideration](https://scholarship.law.cornell.edu/cgi/viewcontent.cgi?article=3464&context=clr)
28. [Trump Abusing State Leverage - Lou Hoffman](https://louhoffman.substack.com/p/trump-abusing-state-leverage)
29. [Made in USA FTC Rule: What 16 CFR 323 Requires — CASRAI](https://casrai.org/guides/made-in-usa-ftc)
30. [USMCA Certificate of Origin: No Set Form, 9 Required Data Elements](https://htslookup.com/guides/usmca-certificate-of-origin/)
31. [USMCA Rules of Origin: A Manufacturer Guide (2026)](https://industrialsoftlanding.com/usmca-rules-of-origin/)
32. [ITAR Data Security & Technology Control Plan Guide](https://precisionam.com/articles/defense/best-practices-itar-data-security/)
33. [FCA & FOB Incoterms® 2020 explained: Key differences](https://academy.iccwbo.org/incoterms/article/incoterms-2020-fca-or-fob/)
34. [Incoterms 2020 explained: all 11 rules (FOB, EXW, CIF, DDP)](https://www.ovrsea.com/insights/en/guides/incoterms-2020-who-pays-what)
35. [Cargo Securement Rules: The Arithmetic Behind the Tiedowns](https://haulbrief.com/compliance/cargo-securement/)
36. [Epicor’s Migration to Kinetic UI: What You Need to Know Before the 2026 Deadline](https://www.mayantechs.com/post/epicors-migration-to-kinetic-ui)
37. [Epicor 2026.1 Ends Classic Screen Support: What Clients Need to Know Before Upgrading - 2WTech](https://2wtech.com/epicor-2026-1-ends-classic-screen-support-what-clients-need-to-know-before-upgrading/)
38. [Epicor Consultant Job Description Template 2026 - KORE1](https://www.kore1.com/epicor-consultant-job-description-template/)
39. [Epicor 10 to Kinetic Upgrade: What It Involves](https://www.tcpamericas.com/en/blog/epicor-10-to-kinetic-upgrade)
40. [FTC 'Made in USA' Warning Letters: A 2026 Compliance Guide for Small Manufacturers](https://beancount.io/blog/2026/07/10/ftc-made-in-usa-warning-letters-compliance-guide)
41. [Freight Class Chart (NMFC) 2026 — Look Up Class by Commodity](https://www.shipcanada.ca/freight-class-chart.php)
