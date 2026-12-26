# Verification: R44 email, payment fraud and the shop network (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`email-authentication`, `payment-fraud-and-insurance` or `shop-floor-network`
were checked at their sources the same day, and each has a fact row in its module. The report below is unedited.

## Email

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| RFC 9989, 9990 and 9991 replaced RFC 7489 in May 2026, and 9989 also replaced RFC 9091 | Verified | The three RFCs and their metadata at rfc-editor.org |
| `pct` is gone and `t=y` asks for the next lower policy | Verified | RFC 9989, section 4.7 and appendix A.6 |
| `np` and `psd` are new core tags, and a DNS tree walk replaces the Public Suffix List | Verified | RFC 9989, sections 4.7 and 4.10 |
| Use `t=y` in place of `pct` for a trial step | Imprecise: a receiver on the old standard ignores `t` and applies the full policy | RFC 9989, section 4.7, on unknown tags; the effect is our reading |
| Read reports for 2 to 4 weeks at each step | Contradicted: the standard says at least a month at none, then as long at quarantine | RFC 9989, section 7.4 |
| Reject is safe once SPF or DKIM lines up | Imprecise: a domain at reject must sign with DKIM and not rely on SPF alone | RFC 9989, section 7.4 |
| Microsoft's DMARC page still cites RFC 7489 and shows `pct` | Verified | Microsoft Learn, set up DMARC |
| SPF allows 10 lookup terms, nested ones counted, and gives permerror past that | Verified | RFC 7208, section 4.6.4 |
| SPF allows 2 lookups that find nothing | Verified as a recommended default a receiver may change | RFC 7208, section 4.6.4 |
| Google wants SPF or DKIM from everyone, plus reverse DNS, TLS and spam under 0.3% | Verified | Google's sender guidelines |
| Google's bulk line is near 5,000 a day to personal Gmail, subdomains included, and is permanent | Verified | Google's sender guidelines FAQ |
| Google refuses more failing mail since November 2025 | Verified, not used in the module | Google's sender guidelines FAQ |
| Yahoo wants SPF or DKIM from everyone and gives no bulk number | Verified | Yahoo's best practices and FAQ |
| Outlook.com refuses failing bulk mail with 550 5.7.515 | Imprecise: the error page says rejected, the postmaster page says junk first and rejection later, and the announcement says both | Microsoft Support, the Outlook.com postmaster policies, the April 2025 blog post |
| Outlook.com honors a small sender's own reject policy (550 5.7.509) | Not verified, not used | No Microsoft page opened for it |
| A small company's senders are untouched by Outlook.com's rule | Not verified: forum users report small senders refused, and Microsoft hasn't confirmed it | Microsoft Q&A posts |
| Reject belongs on parked domains and an unused `*.onmicrosoft.com` | Verified | Microsoft Learn, set up DMARC |
| A domain that never sends publishes `v=spf1 -all` | Verified | Microsoft Learn, set up SPF |
| Failing mail from a domain at reject leaves Microsoft 365 by the high-risk pool, with no override | Verified, not used in the module | Microsoft Learn, set up DMARC |
| Put bulk senders on a subdomain | Verified | Microsoft Learn, set up DMARC |
| Microsoft 365 signs for your domain without setup | Contradicted: it signs only `*.onmicrosoft.com` until you set DKIM up | Microsoft Learn, set up DKIM |
| Relay scanners through a connector or an authenticated relay (the report hadn't checked it) | Verified: a connector needs a certificate or an unshared fixed address | Microsoft Learn, devices and applications |
| SMTP passwords end soon (missing from the report) | Imprecise: off by default from January 2027. One notice lets administrators turn them back on, the other allows only exemptions to 2027-03-31 | Exchange Team posts of 2026-12-16 and 2026-12-22 |
| Direct Send can be blocked (missing from the report) | Verified: generally available 2026-11-16, opt-in for existing tenants, checks only the envelope sender | Exchange Team post of 2026-11-16 |
| High Volume Email reaches your own people only (missing from the report) | Verified; the September 2028 date for passwords is from a May 2025 post and isn't on the current page | Microsoft Learn; Exchange Team post |
| Azure Communication Services Email is a way to send outside (missing from the report) | Contradicted by its own retirement notice: it ends 2028-09-30, though the device page still suggests it | Microsoft Learn, both pages |
| parsedmarc 11.3.0, 2026-11-11, Apache-2.0 | Verified | PyPI's JSON |
| parsedmarc reads the new report format | Not verified, not used | - |
| Forwarding breaks SPF and leaves DKIM whole | Verified, unless the forwarder changes the message | Microsoft Learn, email authentication; RFC 9989 |
| ARC rescues forwarded mail | Contradicted as something to rely on: it's experimental and not widely used | RFC 8617; RFC 9989, section 7.4 |

Not used from my part of the report: Google's DKIM key length, its November 2025 enforcement and 5.7.26 code, the
reporting vendors in Microsoft's catalog, free hosted report services, 550 5.7.509, and the high-risk pool.

## Payment fraud and insurance

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| IC3's 2025 report: email payment fraud (BEC) $3,046,598,558 from 24,768 complaints, ransomware $32,320,105, with IC3's caveat that the second is artificially low (C6, facts 20, 21) | Verified | [IC3 2025 report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf) |
| The Financial Fraud Kill Chain in 2025: 3,900 incidents, $679,013,183 frozen of $1,163,919,846, 58% (fact 22) | Verified. 3,574 were domestic (61% frozen) and 326 international. The figures cover cases taken up, not all losses | [IC3 2025 report, p. 17](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf); [IC3 domestic sheet](https://www.ic3.gov/Outreach/Brochures/IC3-FFKC_Domestic.pdf) |
| International help needs $50,000, a SWIFT recall and a report within 72 hours (fact 26) | Not verified. IC3's sheet speaks of "established thresholds" and gives no figure. FinCEN's 72 hours is when it is "most likely" to succeed, not a cutoff, and the SWIFT reference is optional | [IC3 international sheet](https://www.ic3.gov/Outreach/Brochures/IC3-FFKC_International.pdf); [FinCEN fact sheet, 2026-04-15](https://www.fincen.gov/system/files/2026-04/RRPFactSheet.pdf) |
| "Speed is the only factor the victim controls" (summary) | Imprecise. A complete complaint and signed indemnity papers are also the victim's to give | [IC3 PSA, 2024-09-11](https://www.ic3.gov/PSA/2024/PSA240911); [IC3 domestic sheet](https://www.ic3.gov/Outreach/Brochures/IC3-FFKC_Domestic.pdf) |
| IC3 advises secondary channels or two-factor authentication to verify account changes (C7, fact 24) | Verified. The newer IC3 sheet also says never to change payment details without verifying with the intended recipient | [IC3 PSA](https://www.ic3.gov/PSA/2024/PSA240911); [IC3 domestic sheet](https://www.ic3.gov/Outreach/Brochures/IC3-FFKC_Domestic.pdf) |
| The FBI's own web page on the first step after a transfer (fact 25) | Not verified: fbi.gov refused the page. IC3, also the FBI, says the same | [IC3 PSA](https://www.ic3.gov/PSA/2024/PSA240911) |
| UCC 4A-202: an order your own tricked employee sends is generally authorized (fact 29) | Verified for wires and ACH credits. The report left out 4A-202(c): refusing a reasonable security procedure in writing can bind you to unauthorized orders too | [UCC 4A-202](https://www.law.cornell.edu/ucc/4A/4A-202) |
| UCC 4A-505: one year to object, for unauthorized orders (fact 28) | Verified, incomplete. 4A-204 adds a 90-day limit on interest | [UCC 4A-505](https://www.law.cornell.edu/ucc/4A/4A-505); [4A-204](https://www.law.cornell.edu/ucc/4A/4A-204) |
| A recall after a wire is accepted (report: "ask the bank to recall") | Imprecise. It works only if the banks agree or a system rule allows it, and the sender bears the bank's costs unless agreed otherwise | [UCC 4A-211](https://www.law.cornell.edu/ucc/4A/4A-211) |
| A bank may pay by account number when the name doesn't match (not in the report) | Verified. The Fourth Circuit held in 2025 that only actual knowledge makes the receiving bank liable; the Supreme Court declined the case on 2025-10-06 | [UCC 4A-207](https://www.law.cornell.edu/ucc/4A/4A-207); [Studco v. 1st Advantage](https://www.ca4.uscourts.gov/opinions/231148.P.pdf); [docket 25-80](https://www.supremecourt.gov/docket/docketfiles/html/public/25-80.html) |
| Nacha's fraud monitoring phases: 2026-03-20 and 2026-06-19 (fact 27) | Verified. The report says "banks and originators"; Phase 2 reaches every business that sends ACH entries, whatever its volume, with a yearly review | [Nacha, Phase 2](https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-2) |
| Whether "False Pretenses" was defined in 2024 or 2026 (listed as contested) | Verified as earlier: Nacha's page for the 2024-10-01 rules already defines it | [Nacha, October 2024](https://www.nacha.org/rules/risk-management-topics-october-1-2024) |
| Recovering an ACH credit depends on the receiving bank's goodwill (finding 4.2) | Verified, incomplete. Your bank may request a return for any reason, and the other must answer within 10 banking days, though it may refuse | [Nacha, October 2024](https://www.nacha.org/rules/risk-management-topics-october-1-2024) |
| ACH reversal limits (not in the report) | Verified: 5 banking days from settlement, for listed errors only | [Nacha, reversals](https://www.nacha.org/rules/reversals-and-enforcement) |
| A business has two banking days to return an unauthorized debit, code R29 (fact 30) | Verified for the two days, from Nacha's guide; the rulebook itself is sold and wasn't read | [Nacha originator guide](https://www.nacha.org/sites/default/files/2024-10/RMAG_Originator_Essentials.pdf) |
| Checks: stop payment and time limits (not in the report) | Verified | [UCC 4-403](https://www.law.cornell.edu/ucc/4/4-403); [UCC 4-406](https://www.law.cornell.edu/ucc/4/4-406) |
| Corvus asks for payment changes to be checked by a separate means (fact 31) | Verified: version 3.2, question 19 | [Corvus application](https://info.corvusinsurance.com/hubfs/Corvus%20Smart%20Cyber%20Application.pdf) |
| The Hartford asks for the same through a secondary method (fact 32) | Verified, on the insurer's other file host, as the address cited didn't answer. The form is for revenue of $10 million or more, and requires telling the insurer of changes before the policy starts | [Hartford application](https://hig-res.cloudinary.com/image/upload/cyberchoice_cyber_new_business_application.pdf) |
| Travelers v. International Control Services: rescinded, "null and void, from its inception" (fact 33) | Verified from the trade press. The court papers weren't read: the docket site refused | [Insurance Journal, 2022-08-30](https://www.insurancejournal.com/news/national/2022/08/30/682564.htm) |
| That policy capped three kinds of fraud at $100,000 each, with a $1 million aggregate (C8, fact 34) | Not verified, and not used. A different, sample Travelers form was read for its definitions | [Travelers CYB-16002 sample](https://foragents.travelers.com/lscontent/iw-documents/business/technology/tech-cyberrisk-cov-details-CYB-16002.pdf) |
| Cover for tricked payments is "usually" or "commonly" capped (C8, finding 4.3) | Imprecise. Three policyholder lawyers write "often $250,000 in total coverage or less", and that many cyber policies exclude it. No survey was found | [Insurance Journal, 2026-06-22](https://www.insurancejournal.com/magazines/mag-features/2026/06/22/874411.htm) |
| Whether a tricked payment is "social engineering" or "funds transfer fraud" depends on wording (finding 4.3) | Verified: Travelers' and Hiscox's forms both define the second so that an employee's own payment falls outside it | [Travelers sample](https://foragents.travelers.com/lscontent/iw-documents/business/technology/tech-cyberrisk-cov-details-CYB-16002.pdf); [Hiscox form](https://www.hiscox.com/documents/brokers/cyber/CyberClear_Admitted_Cyber_Coverage_Part.pdf) |
| Many policies require prompt notice and the insurer's own firms (finding 4.2) | Verified for two forms only: notice as soon as practicable with sworn proof in 120 days (Travelers), and breach costs paid only to listed firms (Hiscox) | The same two forms |
| New York's notice: a civil penalty of up to $5,000 plus the stated value of the claim (finding 4.3) | Verified. It applies to a knowing lie with intent to defraud; voiding a policy is a separate, material-misstatement test | [11 NYCRR 86.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-86.4); [New York regulator on section 3105](https://www.dfs.ny.gov/insurance/ogco2004/rg040813.htm) |
| Call the insurer at minutes 30 to 45 (finding 4.2) | Imprecise: the minute marks are the report's own. The module keeps the order, bank, IC3, insurer, without them | No source gives minutes |

Not used from this part of the report: the total complaint counts (fact 19), the manufacturing share of ransomware complaints (fact 23), real-estate fraud and AI-enabled losses, the average loss per complaint, and the certificate tools and dates under finding 4.5, which belong to other modules.

## Shop network and phones

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Fact 36, 4.4: Enterprise LTSC 2021 ends 2027-01-12 | Verified | Microsoft Lifecycle page for the product |
| 4.4: it has "no extended phase" | Imprecise: true of free support, but paid Extended Security Updates run to 2030-01-08 at $61 a device in year one, doubling yearly | Microsoft Lifecycle page; Windows IT Pro Blog |
| Fact 37: IoT Enterprise LTSC 2021 ends 2032-01-13 | Verified; it can't have the paid updates | Microsoft Lifecycle page; Learn page on enabling the updates |
| Fact 38: Enterprise LTSC 2021 has a five-year life, not ten | Verified | Start and end dates on the Lifecycle page |
| Fact 39: LTSC 2019 ends 2029-01-09, both kinds | Verified | Both Microsoft Lifecycle pages |
| 4.4: check which edition a controller runs, as the IoT one gets 2032 | Imprecise: before version 1903 IoT reads as Enterprise, so the test means something only for LTSC 2021 | Microsoft Learn, Windows IoT Enterprise FAQ |
| 4.4: Windows 7 and XP embedded are long out of support, dates not checked | Verified: Embedded Standard 7 ended 2020-10-13 (paid 2023-10-10); XP Embedded ended 2016-01-12 | Microsoft Lifecycle pages |
| 4.4: the "version facts for the controllers you will meet" | Imprecise: they leave out LTSB 2016, which ended 2026-10-13, with paid updates to 2029-10-09, through the maker for IoT | Microsoft Lifecycle page; Learn page on enabling the updates |
| Fact 40: SP 800-82 Rev. 3 is final and Rev. 4 a draft | Verified; the draft's comment period has closed | NIST pages for both; not used in the module |
| C10, fact 41: treat obsolete products as untrusted, never as a security control | Verified | NCSC, secure connectivity principle 1 |
| C10, fact 42: necessary traffic only, hardened parts in front, just-in-time access | Verified; the text is under the Open Government Licence v3.0 | NCSC, secure connectivity principle 2 and terms page |
| C10: separation is a stopgap with a replacement date | Verified | NCSC, secure connectivity principle 1 |
| 4.4: CISA's five primary mitigations | Verified in the FBI's copy; cisa.gov refused the page | ic3.gov, 6 May 2025 |
| C11, fact 43: direct 911 dialing and an alert, for systems after 2020-02-16 | Imprecise: the rule says a central place at the facility "or to another person or organization regardless of location", and only where the system can without an upgrade | 47 CFR 9.15 and 9.16; fcc.gov refused the page |
| C11, fact 44: location by 2021-01-06 for fixed phones, 2022-01-06 for others | Verified | 47 CFR 9.16(b)(3) |
| 4.4, section 9: makers' backup procedures and antivirus statements not found | Imprecise: Siemens publishes antivirus and allowlist advice, and Beckhoff backup advice; most procedures are in each control's own manual | Siemens and Beckhoff security guidelines |
| 4.4, step 3: SMBv1 only between one controller and the transfer server, where a controller has nothing else | Verified as sound, with one addition: Windows 7 speaks SMB 2.1, so only XP, older or non-Windows controls can need SMBv1 | Microsoft MS-SMB2, appendix A |
| 4.4, steps 2 to 6: the plan of separate network, transfer server, brokered vendor access and yearly restore test | Verified against NCSC principles 1 to 3 and NIST SP 1334 for the network and USB parts; the imaging steps are practice, not a quoted rule | NCSC; NIST SP 1334; Beckhoff guideline |

Not used from this part of the report: the NIST reference and its draft status, the finer points of
CISA's remote access advice, and the wording of the FCC's own page.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R44 · FORM: research-result v1
Save as: R44-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R44: What small-company IT still lacks — email authentication, payment fraud, cyber insurance, and the shop network

The most important finding is that, for a manufacturer of 20 to 200 people, the costliest gap is a missing procedure rather than a missing tool. Business email compromise (BEC) produced $3,046,598,558 in reported US losses in the FBI's 2025 IC3 report. The controls that stop it cost almost nothing: DMARC at reject, a written call-back rule and honest insurance answers. Two hard deadlines also land within weeks: Windows 10 Enterprise LTSC 2021 loses support on 12 January 2027, and public TLS certificates drop to 100 days on 15 March 2027.

Modules named by this run: **email-payments-insurance-lists** (new) and **shop-floor-network** (new).

How evidence is marked throughout:
- "opened" means the page itself was read this run.
- "[excerpt]" means the fact was seen only in a search-result excerpt, or reported by the research subagent from a page it opened. Re-check it against the page before the skill relies on it.
- Secondary sources are labelled "secondary".

## 1. Summary

TL;DR (first three bullets):

- **DMARC's standard changed in May 2026.** RFC 9989 (core), RFC 9990 (aggregate reports) and RFC 9991 (failure reports) obsolete RFC 7489. `pct=` is gone, `t=y` (testing) is new, and `np=` and `psd=` are now core tags. Existing `v=DMARC1` records stay valid. Microsoft Learn's DMARC pages still cite RFC 7489 and show `pct=`, so treat them as out of date.
- **Payment fraud is the money risk; ransomware is the outage risk.** In IC3's 2025 figures, BEC cost $3.05 billion over 24,768 complaints and ransomware $32.3 million. IC3 itself says the ransomware figure is artificially low because it leaves out downtime and recovery costs. Never compare the two raw numbers without that caveat.
- **Two deadlines fall within 90 days.** Mainstream support for Windows 10 Enterprise LTSC 2021 (non-IoT) ends 12 January 2027, with no extended phase. The IoT Enterprise LTSC 2021 edition is supported until 13 January 2032. On 15 March 2027 the maximum life of a public TLS certificate falls from 200 to 100 days, and the period a CA may reuse a domain validation falls to 100 days.

Further points a professional must know today:

- **Google:** since 1 February 2024, every sender to personal Gmail needs SPF **or** DKIM, valid forward and reverse DNS, TLS, RFC 5322 formatting and a spam rate under 0.3%. Above 5,000 messages a day, Google also requires SPF **and** DKIM, DMARC (p=none is enough), From-alignment and one-click unsubscribe.
- **Yahoo** publishes no numeric bulk threshold. All senders need SPF or DKIM; bulk senders need both SPF and DKIM plus DMARC [excerpt].
- **Microsoft's** Outlook.com rules apply only to domains that send more than 5,000 messages a day to consumer addresses. Whether non-compliant mail is rejected (550 5.7.515) or junked is **contested** between Microsoft's own pages.
- **SPF's limit** is 10 DNS-querying terms (include, a, mx, ptr, exists and redirect, counted through nested includes), not 10 includes. RFC 7208 also recommends a limit of 2 void lookups. Going over either returns permerror [secondary].
- **Microsoft 365:** publish `v=DMARC1; p=reject` on every parked domain. Do the same on the tenant's `*.onmicrosoft.com` domain if it doesn't send mail. Microsoft documents both.
- **Nacha's** new fraud-monitoring rules name BEC explicitly under "False Pretenses". Phase 1 took effect 20 March 2026; Phase 2 on 19 June 2026, in practice 22 June 2026. Banks and originators must now run risk-based monitoring.
- **UCC 4A-202:** a payment order your own employee sends after being tricked is generally *authorized*, so the bank is usually not liable. Recovery depends on speed: ask the bank to recall the payment and file at ic3.gov at once.
- **IC3 Recovery Asset Team:** in 2025 it froze $679,013,183 of $1,163,919,846 in attempted theft across 3,900 Financial Fraud Kill Chain incidents, a 58% success rate. Speed is the only factor the victim controls.
- **Insurer forms:** real applications (Corvus v3.2, The Hartford CyberChoice) ask about out-of-band checks on payment changes, how far MFA reaches, offline or immutable backups and EDR. A wrong "yes" can void the policy from inception, as in *Travelers v. International Control Services* (2022).
- **911:** Kari's Law and RAY BAUM'S Act apply to multi-line phone systems made, sold, leased or installed **after 16 February 2020**. The 911 alert goes to a central location "on-site or off-site", not necessarily on site.
- **Old controllers:** the NCSC-led Five Eyes "Secure connectivity principles for OT" (15 January 2026) say obsolete products must be treated as untrusted and never used as security controls. They should be isolated behind up-to-date boundary devices, with access opened only when needed [excerpt].
- **NIST SP 800-82 Rev. 3** (September 2023) is still the final version. Comments on the initial public draft of Rev. 4 closed on 30 November 2026, so expect a final version within the planning horizon (no date announced).

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | Google and Yahoo have required SPF, DKIM and DMARC of bulk senders since February 2024 | Confirmed, incomplete | Google: from 1 Feb 2024, senders of more than 5,000 messages a day to personal Gmail need SPF and DKIM, DMARC (p=none allowed), From-alignment with SPF or DKIM, one-click unsubscribe, a spam rate under 0.30%, PTR and TLS. Google's FAQ says "close to 5,000 or more" and that bulk status is permanent [excerpt]. Yahoo sets no number [excerpt]. | Google sender guidelines (opened); Google FAQ [excerpt]; Yahoo Sender Hub [excerpt] |
| C2 | Microsoft has rejected mail that fails them at its consumer addresses since May 2025 | Partly wrong / contested | Applies only to domains sending more than 5,000 messages a day to Outlook.com, Hotmail, Live (and MSN). Microsoft's Tech Community post (2 April 2025, updated 29 April 2025) says failing mail is rejected from 5 May 2025 with 550 5.7.515 [secondary quote]. Microsoft's Outlook.com postmaster policies page reportedly still says junk folder [secondary]. Below the threshold, a domain's own `p=reject` is honoured at any volume (550 5.7.509) [secondary]. | dmarcian (secondary); emailmarketing.net (secondary) |
| C3 | A small company below the bulk threshold still needs SPF or DKIM | Confirmed | Google and Yahoo require SPF or DKIM from all senders. Google also requires PTR, TLS, RFC 5322 formatting and a spam rate under 0.3% from all senders. | Google sender guidelines (opened); Yahoo best practices [excerpt] |
| C4 | SPF allows ten DNS lookups, and a record that goes over it fails | Confirmed, imprecise | The limit is 10 DNS-querying *terms* (include, a, mx, ptr, exists, redirect), counted through nested includes; ip4, ip6 and all don't count. Going over returns **permerror**, not "fail". A second limit, 2 void lookups (a SHOULD), also gives permerror. DMARC treats permerror as SPF not passing. | RFC 7208 §4.6.4 as quoted by secondary sources; RFC not opened this run |
| C5 | DMARC has been revised by a newer RFC that replaces the pct tag | Confirmed, needs specifics | RFC 9989 (published 19–20 May 2026, Proposed Standard) obsoletes RFC 7489 and RFC 9091. Reporting moved to RFC 9990 and RFC 9991. `pct` is removed; `t=y` asks receivers to apply the next-lower policy (testing). `np` (policy for non-existent subdomains) and `psd` are added. A DNS tree walk replaces the Public Suffix List. Receivers still on RFC 7489 keep honouring `pct`. | rfc-editor.org [excerpt]; Suped, SMTPedia, dmarcengine (secondary) |
| C6 | BEC costs US companies more than ransomware does in the FBI's reports | Confirmed as reported, misleading without caveat | IC3 2025: BEC $3,046,598,558; ransomware $32,320,105. IC3 states its ransomware losses leave out lost business, time, wages, files, equipment and remediation, and that some victims report no loss, "creating an artificially low" figure. | IC3 2025 Annual Report (opened) |
| C7 | A call to a number already on file, before changing any payment detail, is the control every source names | Mostly confirmed, wording differs | FBI field-office guidance: verify via "the contact on file", not the number in the email [excerpt]. IC3's 2024 PSA: use "secondary channels and/or two-factor authentication". Corvus asks about verification "via a separate means of communication" and defines it as calling a known, trusted number. The Hartford asks for a secondary method of communication [excerpt]. "Every source" is too strong; the shared core is "a number on file, never one from the request". | IC3 PSA 2024 [subagent opened]; Corvus (opened); FBI Sacramento [excerpt] |
| C8 | US cyber policies usually cap or exclude money sent willingly after a fake message, unless social engineering cover is added | Partly confirmed; "usually" not found | One real policy schedule (Travelers CyberRisk Tech, filed in the ICS case) shows a $1,000,000 aggregate, with Computer Fraud, Funds Transfer Fraud and Social Engineering Fraud each capped at $100,000 [secondary]. No market-wide survey found this run. | legalcyberacademy.com (secondary) |
| C9 | Public TLS certificates last at most 200 days since March 2026, 100 from March 2027 and 47 from March 2029 | Confirmed; add domain-validation reuse | The dates are 15 March 2026, 2027 and 2029 (Ballot SC-081v3, adopted April 2025). On the same dates, the period a CA may reuse a domain validation falls to 200, 100 and 10 days. Reuse of organization-identity checks falls to 398 days from 15 March 2026. | CA/B Forum ballots list [excerpt]; Sectigo (secondary) |
| C10 | An unpatchable machine controller belongs on its own network with only the traffic it needs, and its maker's remote access should be off until someone asks | Confirmed, with two additions | NCSC-led guidance: segment the device; put up-to-date, hardened boundary components in front of it; allow only operationally necessary traffic; log every interaction; open access only when needed (just-in-time). Two additions: treat segmentation as a short-term measure with a replacement timeline, and never use an obsolete device as a security control, such as an old jump host [excerpt]. | NCSC OT secure connectivity principles 1–2 [excerpt] |
| C11 | US phone systems must let a caller dial 911 without a prefix, notify someone on site, and send a location a responder can use | Partly wrong | (a) Applies only to multi-line systems manufactured, imported, first sold or leased, or installed after 16 Feb 2020. (b) The alert goes to "a central location on-site or off-site" where someone is likely to see or hear it. (c) Dispatchable location: on-premises fixed phones by 6 Jan 2021. On-premises non-fixed and off-premises devices by 6 Jan 2022: automatic where technically feasible, otherwise a manually updated or alternative location. | FCC MLTS page (opened); 47 CFR 9.16 via Federal Register [excerpt] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Google all-sender authentication floor | SPF or DKIM | https://support.google.com/mail/answer/81126?hl=en | "All senders: SPF or DKIM" | read 26 Dec 2026 (opened) |
| 2 | Google bulk threshold and start date | more than 5,000/day to personal Gmail; from 1 Feb 2024\[1\] | https://support.google.com/mail/answer/81126?hl=en | paraphrased — "Requirements for sending 5,000 or more messages per day" | read 26 Dec 2026 (opened) |
| 3 | Google bulk DMARC policy | p=none acceptable; From must align with SPF or DKIM domain\[1\] | https://support.google.com/mail/answer/81126?hl=en | paraphrased — "Email authentication requirements & guidelines" | read 26 Dec 2026 (opened) |
| 4 | Google spam-rate ceiling | below 0.3% (Postmaster Tools)\[1\] | https://support.google.com/mail/answer/81126?hl=en | paraphrased — "Requirements for all senders" | read 26 Dec 2026 (opened) |
| 5 | Google DKIM key length | 1024-bit minimum, 2048 recommended\[1\] | https://support.google.com/mail/answer/81126?hl=en | paraphrased — "DKIM" | read 26 Dec 2026 (opened) |
| 6 | Google enforcement ramp | stronger enforcement from November 2025, incl. temporary and permanent rejections\[2\]\[3\] | https://support.google.com/mail/answer/14229414?hl=en | paraphrased — "Sender guidelines enforcement" [excerpt] | read 26 Dec 2026 |
| 7 | Yahoo all-sender floor | SPF or DKIM, spam under 0.3%, valid forward/reverse DNS, RFC 5321/5322\[4\] | https://senders.yahooinc.com/best-practices/ | "Implement SPF or DKIM at a minimum" [excerpt] | read 26 Dec 2026 |
| 8 | Yahoo bulk definition | no number published\[5\] | https://senders.yahooinc.com/faqs/ | "sending a significant volume of mail" [excerpt] | read 26 Dec 2026 |
| 9 | Microsoft Outlook.com high-volume rule | more than 5,000/day; SPF pass, DKIM pass, DMARC at least p=none aligned\[6\]\[7\]\[8\] | https://dmarcian.com/microsoft-enforces-spf-dkim-dmarc/ (secondary, quoting Microsoft Tech Community 2 Apr 2025, upd. 29 Apr 2025) | "we have made a decision to reject messages" (secondary) [excerpt] | 2 May 2025 |
| 10 | Microsoft postmaster page wording | junk folder (contradicts #9)\[9\] | https://emailmarketing.net/learn/providers/microsoft-sender-requirements (secondary) | paraphrased — "High-volume sender requirements" [excerpt] | retrieved by that site 11 Sep 2026 |
| 11 | SPF lookup limit | 10 DNS-querying terms; permerror\[10\] | https://mythicintel.com/blog/spf-ten-lookup-limit (secondary quoting RFC 7208 §4.6.4) | "MUST limit the total number of those terms to 10" (secondary) [excerpt] | read 26 Dec 2026 |
| 12 | SPF void-lookup limit | 2 (SHOULD); permerror\[10\] | same as #11 | paraphrased — "The Second Limit Nobody Counts" [excerpt] | read 26 Dec 2026 |
| 13 | Current DMARC standard | RFC 9989, Proposed Standard, May 2026; obsoletes 7489 and 9091\[11\] | https://www.rfc-editor.org/info/rfc9989/ | "Obsoletes: 7489, 9091" [excerpt] | May 2026 |
| 14 | DMARC reporting RFCs | RFC 9990 aggregate; RFC 9991 failure\[12\]\[13\] | https://www.suped.com/blog/dmarcbis-is-now-published-as-rfc-9989-9990-9991 (secondary) | "the active additions are np, psd, and t" (secondary) [excerpt] | 1 Jun 2026, upd. 10 Aug 2026 |
| 15 | pct removed in RFC 9989 | removed; t=y replaces partial rollout\[14\]\[15\] | https://dmarcengine.com/blog/dmarcbis-rfc-9989-what-changes (secondary) | "RFC 9989 removes the tag entirely" (secondary) [excerpt] | read 26 Dec 2026 |
| 16 | Microsoft 365 parked and MOERA domains | publish v=DMARC1; p=reject on parked domains and unused *.onmicrosoft.com\[16\] | https://learn.microsoft.com/defender-office-365/email-authentication-dmarc-configure | "This directive includes the *.onmicrosoft.com domain" | read 26 Dec 2026 (opened via Microsoft Learn search) |
| 17 | Microsoft rollout order | p=none, then quarantine, then reject; start on low-volume subdomain; bulk services on a subdomain\[16\] | same as #16 | paraphrased — "Set up DMARC for active custom domains in Microsoft 365" | read 26 Dec 2026 |
| 18 | Microsoft outbound behaviour | mail failing DMARC at destination with p=reject/quarantine goes via high-risk delivery pool; no override\[16\] | same as #16 | paraphrased — "Syntax for DMARC TXT records" tip | read 26 Dec 2026 |
| 19 | IC3 2025 totals | 1,008,597 complaints; $20.877 billion; average $20,699\[17\]\[18\] | https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf | paraphrased — "IC3 Complaints in 2025" (p. 6) | report released 6 Apr 2026 [secondary date]; opened |
| 20 | BEC 2025 | 24,768 complaints; $3,046,598,558 (2024: $2,770,151,146; 2023: $2,946,830,270)\[18\]\[19\]\[20\] | same as #19 | paraphrased — "Three Year Complaint Loss Comparison" (p. 26) | opened |
| 21 | Ransomware 2025 | 3,611 complaints; $32,320,105; figure understated\[18\] | same as #19 | "creating an artificially low overall ransomware loss rate" | opened |
| 22 | FFKC 2025 | 3,900 incidents; $1,163,919,846 attempted; $679,013,183 frozen; 58%\[18\]\[21\] | same as #19 | paraphrased — "IC3 Recovery Asset Team – Financial Fraud Kill Chain in 2025" (p. 17) | opened |
| 23 | Non-critical manufacturing share of non-critical-sector ransomware complaints | 5%\[18\] | same as #19 | paraphrased — "Non-Critical Sector Ransomware Reporting" (p. 16) | opened |
| 24 | IC3 verification advice | secondary channels or 2FA to verify account-change requests\[22\] | https://www.ic3.gov/PSA/2024/PSA240911 | "Use secondary channels and/or two-factor authentication to verify requests" [subagent opened] | 11 Sep 2024 |
| 25 | FBI first step after a fraudulent transfer | ask your bank to contact the receiving bank\[23\] | https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/business-email-compromise | "request that they contact the financial institution where any transfer was sent" [subagent opened] | modified 8 Apr 2026 |
| 26 | International FFKC criteria | wire of $50,000 or more, international, SWIFT recall started, within 72 hours\[24\] | https://www.abais.com/blogs/detail/blog/2022/02/04/financial-fraud-kill-chain-may-prevent-wire-transfer-fraud (secondary) | paraphrased — criteria list [subagent excerpt, not opened] | 4 Feb 2022 |
| 27 | Nacha False Pretenses and monitoring | Phase 1 20 Mar 2026; Phase 2 19 Jun 2026 (practical 22 Jun 2026); BEC covered\[25\] | https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-2 | "This definition covers common fraud scenarios such as Business Email Compromise" [subagent opened] | effective 19 Jun 2026 |
| 28 | UCC 4A one-year objection rule | customer must object within one year of notification\[26\] | https://www.law.cornell.edu/ucc/4A/4A-505 | "within one year after the notification was received by the customer" [subagent opened] | no page date (state enactments control) |
| 29 | UCC 4A security procedure | order binding if procedure commercially reasonable and bank complied in good faith\[27\] | https://www.law.cornell.edu/ucc/4A/4A-202 | "the security procedure is a commercially reasonable method" [subagent opened] | no page date |
| 30 | R29 corporate unauthorized debit return | 2 banking days; does not apply to credits you sent\[28\] | https://epcor.org/nycu-stories/january-april/ach-disputed-entries-consumer-vs-non-consumer.html (secondary) | paraphrased [subagent excerpt] | undated |
| 31 | Corvus application payment question | verify funds-transfer or payment-change requests via separate channel\[29\] | https://info.corvusinsurance.com/hubfs/Corvus%20Smart%20Cyber%20Application.pdf | "via a separate means of communication" | v3.2, Sep 2024 (opened) |
| 32 | Hartford application payment question | dual authentication via secondary method before changing vendor details\[30\] | https://assets.thehartford.com/image/upload/cyberchoice_cyber_new_business_application.pdf | paraphrased — "Funds Transfer Controls" [excerpt] | read 26 Dec 2026 |
| 33 | Travelers v. ICS | policy rescinded, null and void from inception, after MFA misstatement\[31\] | https://www.insurancejournal.com/news/national/2022/08/30/682564.htm | "null and void, from its inception" [excerpt] | 30 Aug 2022 |
| 34 | ICS policy sublimits | $100,000 each for social engineering, funds transfer and computer fraud; $1M aggregate\[32\] | https://www.legalcyberacademy.com/insights/cyber-insurance-coverage-disputes (secondary) | paraphrased [excerpt] | read 26 Dec 2026 |
| 35 | TLS validity schedule | 200 d (15 Mar 2026), 100 d (15 Mar 2027), 47 d (15 Mar 2029); DCV reuse 200/100/10 d\[33\]\[34\] | https://www.sectigo.com/blog/200-day-certificate-expiration-begins (secondary; ballot title on cabforum.org/ballots/) | paraphrased — schedule table [excerpt] | read 26 Dec 2026 |
| 36 | Windows 10 Enterprise LTSC 2021 end | 12 Jan 2027; 5-year lifecycle\[16\] | https://learn.microsoft.com/windows/release-health/status-windows-10-21h2 | "will have mainstream support until January 12, 2027" | status as of 2 May 2025; read 26 Dec 2026 |
| 37 | Windows 10 IoT Enterprise LTSC 2021 end | 13 Jan 2032 (build 19044, start 16 Nov 2021)\[16\] | https://learn.microsoft.com/windows/iot/iot-enterprise/whats-new/windows-10-iot-enterprise-ltsc-2021 | "will continue to offer a 10-year support lifecycle" | read 26 Dec 2026 |
| 38 | Windows 10 Enterprise LTSC 2021 lifecycle length | 5 years, not a replacement for 2019\[16\] | https://learn.microsoft.com/windows/whats-new/ltsc/whats-new-windows-10-2021 | "Windows 10 Enterprise LTSC 2021 has a 5 year lifecycle." | read 26 Dec 2026 |
| 39 | Windows 10 (IoT) Enterprise LTSC 2019 end | 9 Jan 2029 (2019/1809 LTSC; available 13 Nov 2018; latest build 17763.9625, 10 Dec 2026) | Microsoft Learn "Windows 10 release information" table (search result, not fetched); also learn.microsoft.com/lifecycle/products/windows-10-enterprise-ltsc-2019 | paraphrased [excerpt] | read 26 Dec 2026 |
| 40 | NIST SP 800-82 status | Rev. 3 final Sep 2023; Rev. 4 IPD comments due 30 Nov 2026\[35\] | https://csrc.nist.gov/pubs/sp/800/82/r3/final | "Public comments are due by November 30, 2026." | planning note 21 Sep 2026 (opened) |
| 41 | NCSC obsolete-product rule | treat as untrusted; do not use to implement security controls\[36\] | https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-1 | "Obsolete products should be treated as untrusted" [excerpt] | published 15 Jan 2026 |
| 42 | NCSC compensating controls | segmentation, hardened boundary, access restriction, logging, just-in-time access\[37\] | https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-2 | "Where possible, use just-in-time access" [excerpt] | 15 Jan 2026 |
| 43 | Kari's Law scope and notification | systems after 16 Feb 2020; central location on- or off-site\[38\] | https://www.fcc.gov/mlts-911-requirements | "notify a central location on-site or off-site" | page 23 Jan 2020 (opened) |
| 44 | RAY BAUM'S dispatchable location deadlines | fixed 6 Jan 2021; non-fixed and off-premises 6 Jan 2022\[39\] | https://www.federalregister.gov/documents/2019/12/05/2019-20137/implementing-karis-law-and-ray-baums-act-inquiry-concerning-911-access-routing-and-location-in | paraphrased — 47 CFR 9.16(b)(3) [excerpt] | 5 Dec 2019 |
| 45 | parsedmarc current release | 11.3.0, 11 Nov 2026, Apache-2.0, parses RFC 9990 reports\[13\]\[40\]\[41\] | https://pypi.org/project/parsedmarc/ | paraphrased — "Release history" [excerpt] | 11 Nov 2026 |

## 4. Findings

### 4.1 Email that arrives and can't be faked

**The standards now.** SPF is RFC 7208. DKIM is RFC 6376 (not re-opened this run). DMARC is RFC 9989, with RFC 9990 and RFC 9991 for reporting, published in May 2026 on the Standards Track. Existing `v=DMARC1` records keep working. For a small company the practical changes are [secondary/excerpt]:
- Drop `pct=`. Receivers on RFC 9989 ignore it; those still on RFC 7489 keep sampling.
- Use `t=y` if you want a softer step.
- Once you are at reject, add `np=reject` so subdomains that don't exist are covered too.
- Expect reports in the RFC 9990 schema; parsedmarc 11.x reads both the old and new schemas.

**Provider rules, side by side.**

| | Google (personal Gmail) | Yahoo/AOL | Microsoft (Outlook.com, Hotmail, Live, MSN) |
|---|---|---|---|
| All senders | SPF or DKIM, PTR, TLS, RFC 5322, spam under 0.3%\[1\] | SPF or DKIM, PTR, RFC 5321/5322, spam under 0.3% [excerpt]\[4\] | No published hard floor; own `p=reject` honoured at any volume [secondary]\[42\]\[43\] |
| Bulk threshold | more than 5,000/day\[1\] (FAQ: "close to 5,000 or more"; permanent)\[2\]\[44\] | not specified\[45\] | more than 5,000/day per From domain\[46\]\[47\] |
| Bulk authentication | SPF and DKIM, DMARC p=none minimum, aligned\[1\] | SPF and DKIM, DMARC p=none minimum, passing\[48\] | SPF pass, DKIM pass, DMARC p=none minimum, aligned\[8\]\[49\] |
| Failure result | spam folder or 5.7.26 rejection;\[1\] stronger enforcement since Nov 2025 | spam or rejection [excerpt]\[45\] | 550 5.7.515 rejection vs junk folder — **contested**\[9\]\[46\] |

A manufacturer of 20 to 200 people is almost never a bulk sender from its main domain. Its marketing tool can still push it over Google's line, because Google adds the primary domain and its subdomains together [excerpt]. Meet the bulk rules anyway: it costs the same.

**Moving to reject without losing invoices (Microsoft-aligned sequence).**

1. List every system that sends as your domain: Microsoft 365 mailboxes, the ERP or accounting system (invoices, statements, remittances), scan-to-email copiers, CNC or quality systems that email alerts, the website form, payroll and HR, and marketing and e-signature tools. DMARC aggregate reports will reveal the ones nobody listed.
2. Turn on DKIM for the custom domain in Microsoft 365, and for every third-party sender that supports custom DKIM. DKIM alignment survives forwarding; SPF does not.
3. Put marketing and other bulk platforms on a subdomain (e.g., `news.example.com`), as Microsoft recommends. Their reputation and SPF lookups then don't touch the main domain.
4. Keep SPF comfortably under 10 DNS-querying terms. Replace includes for fixed-IP devices, such as on-site scanners relaying through a connector, with `ip4:`. Remove includes for retired vendors, which cause void lookups.
5. Publish `p=none` with `rua=` on a low-volume subdomain first, then on the main domain. Read the reports for 2–4 weeks at each step.
6. Move to `p=quarantine`, then `p=reject`.\[16\] Under RFC 9989, use `t=y` instead of `pct=` for a trial step. Microsoft's out-of-date docs still show `pct`; don't rely on it.
7. Add `sp=reject` and `np=reject` once you understand all your subdomains.
8. For scanners and line-of-business apps that can't do DKIM or modern authentication, relay them through a Microsoft 365 connector or an authenticated SMTP relay, so their mail leaves through aligned infrastructure. (Microsoft's SMTP relay options were not re-checked this run.)

**Domains that never send.** For each parked domain:
- publish `v=DMARC1; p=reject;`
- publish an SPF record of `v=spf1 -all` (Microsoft's SPF page describes this record; not opened this run)
- publish no DKIM CNAMEs.
Microsoft says the same DMARC record belongs on `*.onmicrosoft.com` if you don't send from it.

**Reading reports cheaply.** parsedmarc 11.3.0 (Apache-2.0) reads aggregate, failure and TLS-RPT reports from a mailbox over IMAP, Microsoft Graph or the Gmail API. It outputs JSON or CSV, or sends the results to Elasticsearch or OpenSearch [excerpt]. Microsoft Learn also points to DMARC reporting vendors in its MISA catalog.\[16\] Several vendors offer free hosted tiers; none were evaluated this run.

### 4.2 Payment fraud

**How it works.** IC3 defines BEC as the compromise of email and other channels, including phone and virtual meetings, to make unauthorized transfers. It targets businesses that work with suppliers or pay by wire [subagent excerpt of report p. 59]. The reader will meet four patterns:
- **(a) Changed bank details:** a real or look-alike supplier mailbox announces new remittance details.
- **(b) Fake invoices:** a plausible invoice for a real supplier or a made-up one.
- **(c) Payroll diversion:** an "employee" asks HR to change their direct-deposit details.
- **(d) Hijacked supplier mailbox (vendor email compromise):** the attacker sits in the supplier's real mailbox and replies inside genuine threads, so SPF, DKIM and DMARC all pass.

DMARC stops only exact-domain spoofing. It does nothing against (d) or against look-alike domains. Separate IC3 loss figures for payroll diversion and vendor compromise: **not found** this run.

**Loss figures and who gathered them.** The FBI's IC3 figures for 2025 come from complaints that US victims filed and losses they reported themselves:
- BEC: $3,046,598,558 from 24,768 complaints, about $123,005 per complaint (our calculation).
- Real-estate fraud, counted separately: $275,110,419.
- AI-enabled BEC: businesses reported over $30 million in losses [secondary].

These are reported losses, not a survey sample, and they undercount.

**The written rule for a small accounts team (recommended text).**

> No change to any payee's bank details, and no first payment to a new payee, is made on the strength of an email, PDF, text, voicemail or call received. The person processing the change phones the payee using a number already held in the vendor master file or on a signed contract — never a number in the request — speaks to a known contact, and records the date, time, number and person on the change form. A second person approves the change in the accounting system before any payment runs. Any request marked urgent or confidential, or from an executive asking to bypass this rule, is treated as suspect and reported to IT. Payroll direct-deposit changes follow the same rule, verified in person or by a call to the employee's number on file.

This matches the controls insurers ask about (Corvus Q19; The Hartford's "Funds Transfer Controls") and the FBI's and IC3's advice.

**What the bank can do, and how fast.**
- **Wires:** under UCC 4A-202, a wire sent by a tricked employee is usually an *authorized* payment. The loss is yours unless the funds are frozen. The one-year objection window in 4A-505 covers unauthorized orders, so it doesn't help in classic BEC.
- **ACH:** code R29 lets a business return an *unauthorized debit* within two banking days. A BEC payment is a *credit you sent*, so recovery depends on whether the receiving bank is willing to return it [secondary].
- **Nacha 2026 rules:** sending and receiving banks must now run risk-based monitoring for False Pretenses payments. Receiving banks may return suspicious credits or contact the sending bank.
- **FBI/IC3:** the Recovery Asset Team can ask the first bank that received the money, and the next one it moved to, to freeze funds. International help reportedly requires at least $50,000, a SWIFT recall and a report within 72 hours [secondary; no FBI page found stating it].

**The first hour after money has gone.**

1. **Minutes 0–15:** call the bank's fraud line, using the number on the bank's card or portal (keep it on the incident card). Ask for a recall or SWIFT recall and for the bank to contact the receiving bank. Get a reference number.
2. **Minutes 15–30:** file at ic3.gov with full transaction details: amount, date, sending and receiving banks, account numbers, and SWIFT, IMAD or OMAD references if available. This puts the case in line for a Financial Fraud Kill Chain freeze.
3. **Minutes 30–45:** call the cyber insurer's or broker's hotline. Many policies require prompt notice and use of the insurer's approved panel firms; don't hire recovery or forensics firms outside that panel without the insurer's consent.
4. **Minutes 45–60:** preserve evidence and contain the account.
   - Don't delete the emails.
   - In Microsoft 365, reset the affected user's password, sign them out of all sessions, and check for inbox and forwarding rules.
   - Phone the supplier on the known number to warn them their mailbox may be compromised.

### 4.3 Cyber insurance

**What real US forms ask a company this size.** The Corvus Smart Cyber application (v3.2, September 2024) asks about:
- revenue and the number of personal records held
- email filtering and a secure email gateway
- backups: how often, offline or air-gapped and immutable copies, MFA on backups, backup servers kept off the domain
- MFA on all remote access, privileged accounts, email (webmail, the Outlook app, personal devices) and critical apps
- admin accounts separate from everyday accounts, unique local admin passwords, no local admin rights for users
- EDR, MDR or XDR
- a business continuity or disaster recovery plan tested in the last 12 months
- IDS or IPS, an annual penetration test and annual training
- out-of-band checks on payment requests, and PCI compliance
- incidents, and outages over 6 hours, in the past three years.

The Hartford CyberChoice form asks similar MFA, backup and funds-transfer questions. It also asks whether customers' funds-transfer instructions are confirmed by a different method [excerpt].

**What voids or shrinks a claim.**
- **Rescission:** a material misstatement can void the policy from inception. Insurance Journal reports that on 26 August 2022 Travelers and ICS, a Decatur, Illinois electronics manufacturer, filed a joint stipulation in the Central District of Illinois. ICS's president had signed the March application and MFA attestation. The stipulation asked the court to declare the policy "null and void, from its inception", with no coverage for past, present or future claims. The allegation that ICS used MFA only on its firewall comes from Travelers' July 2022 complaint, as reported by Carrier Management [excerpt].
- **Sublimits:** losses from funds-transfer fraud and social engineering are commonly capped. The ICS policy capped each at $100,000 against a $1,000,000 aggregate [secondary].
- **Wording:** whether a tricked payment counts as "social engineering" or "funds transfer fraud" depends on the policy wording. Read the definitions, not the headings.

**What a false answer costs beyond the claim.** The state notices on the Corvus form say that knowingly giving false information can be a crime. New York adds a civil penalty of up to $5,000, plus the stated value of the claim, for each violation.

**On paper before renewal.**
- last year's signed application and this year's blank form
- an MFA registration report for every user and admin (Entra ID export), with screenshots of the conditional-access policies
- the EDR console's device count, set against the asset list
- a backup report showing an immutable or offline copy and a dated restore test
- the written payment-change rule, with a completed sample from the call-back log
- training completion records
- the incident response card, with the insurer's hotline
- a list of unsupported systems, including shop controllers, with the controls that make up for them. Many forms ask about end-of-life software.

### 4.4 Machine controllers on the network

**Version facts for the controllers you will meet.**
- Windows 10 Enterprise LTSC 2021: support ends **12 January 2027**, in 17 days, with no extended phase.
- Windows 10 IoT Enterprise LTSC 2021: supported until 13 January 2032.
- Windows 10 (IoT) Enterprise LTSC 2019: extended support ends 9 January 2029, per Microsoft Learn's Windows 10 release information table [excerpt].
- Windows 7 and XP-based embedded controllers are long out of support (end dates not re-checked this run).

Check which edition a controller actually runs. An OEM controller sold with IoT licensing gets the 2032 date; a reinstalled Enterprise image does not.

**Guidance (NIST, CISA, NCSC), sized for two IT people.**
- **NIST:** SP 800-82 Rev. 3 is the US reference; Rev. 4 is in draft.
- **NCSC-led Five Eyes principles (15 January 2026)** [excerpt]:
  - obsolete devices are unsuitable for direct connections beyond the OT network
  - isolate them, with up-to-date, hardened components between them and everything else
  - allow only the traffic operations actually need, and log every interaction
  - open connections only when needed (just-in-time)
  - treat all this as a stop-gap, with a plan to replace the device.
- **CISA:** its "Primary Mitigations to Reduce Cyber Threats to Operational Technology" (6 May 2025) lists five mitigations:
  - remove OT connections to the public internet
  - change default passwords immediately
  - secure remote access to OT networks: a private IP connection, a VPN with phishing-resistant MFA, least privilege, and dormant accounts disabled
  - segment IT and OT networks with a DMZ between them
  - practise and keep the ability to run OT systems manually.

**A two-person plan.**

1. **Inventory.** List every controller: make, model, OS edition and build, IP address, what it talks to, who supports it, how remote access works, and what stops if it fails.
2. **Segment.** Give each machine group its own shop VLAN behind a firewall, blocking everything by default. Allow only:
   - the program-transfer path
   - any licence or MES traffic the vendor documents.
   Give the VLAN no internet access and no route from office Wi-Fi.
3. **Move programs without USB sticks or SMBv1.** Use a hardened, patched transfer server in a shop DMZ. CAM workstations push programs to it, and controllers pull from it using whatever they support: FTP or SFTP, the vendor's DNC software, or RS-232 DNC through a serial server. If a controller only speaks SMBv1, allow that protocol only through a single firewall rule between that controller and the transfer server. Vendor-specific procedures: **not found** this run.
4. **Malware checks the maker allows.** Ask the OEM, in writing, which antivirus or application-allowlisting product and version it supports. Where it supports none, scan files on the transfer server before they reach the shop, and monitor the network instead of installing software on the controller.
5. **Vendor remote access.** No always-on modems or TeamViewer. Use a brokered gateway in the DMZ with MFA. A named employee opens each session for a stated job; sessions are time-limited, logged and closed afterwards.
6. **Backups.** During a planned stop, image each controller's disk with the OEM's approved tool or offline imaging boot media. Export its parameters, tool tables and part programs, and store two copies off the machine. At least once a year, test a restore onto a spare drive or spare controller. Vendor procedures: **not found**.

### 4.5 The lists that keep a small company out of trouble

| List | Fields | Fewest tools | Who checks, how often |
|---|---|---|---|
| Hardware and end-of-support | device, owner, location, OS edition/build, EoS date, warranty | Intune/Entra device list for PCs; one spreadsheet or SharePoint list for shop controllers, network gear, printers | IT lead monthly; ops manager signs off quarterly |
| Software and licences | product, version, EoS, licence count, renewal date | same SharePoint list; Microsoft 365 admin center for subscriptions | IT quarterly; finance at renewal |
| Accounts | users, admins, service accounts, vendor accounts, MFA state | Entra ID + on-prem AD exports | IT monthly; leaver checklist each departure |
| Domains and DNS | registrar, expiry, auto-renew, registrar MFA, DNS host, SPF/DKIM/DMARC state | registrar portal + list | IT quarterly; finance owns payment card |
| Certificates | host, issuer, expiry, renewal method (ACME or manual) | ACME clients with automatic renewal plus certificate-transparency monitoring | IT monthly until all are automated |
| Vendors and contacts | supplier, verified phone number for payment changes, IT support contacts, OEM machine support | accounting system vendor master + list | accounts payable at each change; annual review |

**Certificates as lifetimes shrink.**
- **From 15 March 2027:** maximum validity is 100 days, and a CA may reuse a domain validation for 100 days.
- **From 15 March 2029:** 47 days and 10 days.
- **Manual renewals:** any certificate renewed by hand (firewall portal, VPN, copier web page, on-prem Exchange hybrid) will need renewing about four times a year from March 2027, and about eight times a year from 2029.

What to do:
- Use ACME: certbot on Linux, and win-acme or Posh-ACME on Windows (versions not checked this run).
- For internal devices, prefer DNS-01 validation through your DNS provider's API.
- Set an alert at 30 days remaining.

### 4.6–4.9 Standard questions

Only the 911 belief was in scope; it is corrected in C11. The rest of questions 6–9 is listed under "Not covered".

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| parsedmarc | Parse DMARC aggregate/failure (RFC 7489 and RFC 9990/9991) and TLS-RPT reports\[13\] | 11.3.0 | 11 Nov 2026 | `pip install parsedmarc` | Apache-2.0 | https://pypi.org/project/parsedmarc/ [excerpt] |
| Microsoft 365 admin center / Defender portal | DKIM enablement, MOERA DMARC record, parked domains | SaaS | n/a | admin.microsoft.com | Microsoft terms | Microsoft Learn DMARC page |
| Google Postmaster Tools | Spam rate, authentication for Gmail | SaaS | n/a | gmail.com/postmaster | Google terms | Google sender guidelines |
| certbot | ACME client (Linux) | not found this run | not found | per vendor docs | not verified | not found |
| win-acme | ACME client (Windows/IIS) | not found this run | not found | per vendor docs | not verified | not found |

## 6. Changing in the next 12 months

- **12 Jan 2027:** Windows 10 Enterprise LTSC 2021 reaches end of support, 17 days from now. The IoT edition is unaffected (2032).
- **15 Mar 2027:** maximum TLS certificate validity drops to 100 days, and so does domain-validation reuse.
- **NIST SP 800-82 Rev. 4:** the draft's comment period closed 30 Nov 2026; no date announced for the final version.
- **Mailbox providers and RFC 9989:** no dates announced for receivers to stop honouring `pct` or adopt the tree walk [secondary, June 2026].
- **Microsoft:** SNDS and the Outlook.com postmaster site reportedly move to a new site in mid-2026 [secondary, unverified].
- **Nacha:** Phase 2 fraud-monitoring duties have applied since 22 June 2026. Expect banks to change how they onboard business customers and review payments during 2027.

## 7. Common mistakes (including AI assistants')

**DMARC and email authentication**
- Citing RFC 7489 as the current DMARC standard, or recommending `pct=` for a gradual rollout. RFC 9989 removed it (C5).
- Saying DMARC requires both SPF and DKIM to pass. Google's text requires From-alignment with SPF *or* DKIM.
- Saying Microsoft rejects all failing mail. The 5.7.515 rule covers only domains sending over 5,000 a day to consumer addresses, and junk vs reject is contested (C2).
- Counting SPF "includes" instead of DNS-querying terms, and forgetting the void-lookup limit (C4).\[50\]
- Claiming DMARC stops BEC. It does nothing against a compromised real supplier mailbox or a look-alike domain.

**Wire fraud and insurance**
- Comparing BEC and ransomware losses without IC3's under-reporting caveat (C6).\[18\]
- Applying "72 hours / $50,000" to every wire recall. It is the reported criterion for international FFKC help; no domestic threshold is published.
- Suggesting an ACH R29 return to recover a BEC payment. R29 covers unauthorized debits, not credits you sent.

**Machine networks**
- Recommending antivirus software on OEM controllers without the maker's written approval. NCSC-endorsed practice is to protect them at the network level instead.
- Quoting 2032 for any Windows 10 LTSC 2021. Only the IoT edition has that date.

**Phones and certificates**
- Saying Kari's Law applies to every phone system, or that the 911 alert must go to someone on site (C11).
- Saying certificates are already limited to 47 days, or that only certificate life, and not domain-validation reuse, is shrinking (C9).

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| FBI IC3 report, PSA; fbi.gov | US federal government work; not stated on page — generally not copyrightable in the US (17 USC 105) | Yes, brief | Yes | n/a | "FBI Internet Crime Complaint Center, 2025 IC3 Annual Report" |
| FCC MLTS page; Federal Register | US federal government work (license not stated on page) | Yes | Yes | n/a | "Federal Communications Commission" |
| NIST CSRC SP 800-82 | US government work; NIST pages generally not subject to copyright (license not stated on fetched page) | Yes | Yes | n/a | "NIST SP 800-82 Rev. 3" |
| CISA "Primary Mitigations to Reduce Cyber Threats to OT" | US federal government work (license not stated in material reviewed) | Yes, brief | Yes | n/a | "CISA, Primary Mitigations to Reduce Cyber Threats to Operational Technology, 2025" |
| NCSC (UK) OT principles | Not stated on pages seen; UK Crown copyright — Open Government Licence not verified this run | Brief only | Yes | No | "NCSC, Secure connectivity principles for OT, 2026" |
| RFCs (rfc-editor.org) | IETF Trust Legal Provisions: text excerpts with attribution; code components Revised BSD (not re-verified this run) | Yes | Yes | Code components under BSD terms | "RFC 9989, IETF" |
| Google Gmail Help | Not stated; Google terms of service | Brief only | Yes | No | "Google, Email sender guidelines" |
| Yahoo Sender Hub | Not stated | Brief only | Yes | No | "Yahoo Sender Hub" |
| Microsoft Learn | Not stated on content returned; repo license not checked this run | Brief only | Yes | Not without checking repo license | "Microsoft Learn" |
| Corvus application PDF | Not stated; copyrighted form | Brief only | Yes | No | "Corvus Smart Cyber Insurance Application v3.2" |
| The Hartford application PDF | Not stated | Brief only | Yes | No | "The Hartford CyberChoice application" |
| Nacha rules page | Not stated; Nacha rules are copyrighted | Brief only | Yes | No | "Nacha" |
| Cornell LII (UCC text) | Not stated on pages | Brief only | Yes | No | "UCC §4A-202/4A-505 via Cornell LII" |
| Insurance Journal, Carrier Management, Sectigo, dmarcian, Suped, SMTPedia, dmarcengine, mythicintel, legalcyberacademy, emailmarketing.net, ABA Insurance Services, EPCOR (all secondary) | Not stated; copyrighted | Brief only | Yes | No | Name the publisher and mark "secondary" |
| parsedmarc | Apache-2.0 | Yes | Yes | Yes, keep NOTICE/licence | "parsedmarc, domainaware, Apache-2.0" |

## 9. Not found, contested, not covered

**Not found**
- An FBI, IC3 or FinCEN page stating the 72-hour / $50,000 FFKC criteria, or any domestic FFKC threshold.
- IC3 loss breakdowns for payroll diversion and vendor email compromise.
- A market-wide survey of social-engineering sublimits (the "usually" in C8).
- Current versions and release dates for certbot, win-acme, Posh-ACME, acme.sh and checkdmarc.
- OEM procedures for imaging and restoring specific CNC or cutting-table controllers, and OEM-approved antivirus lists.
- The primary texts of RFC 7208 and RFC 9989, opened this run. The facts that depend on them rest on excerpts and secondary quotations.
- The licences for Microsoft Learn content and NCSC pages, and a re-check of the IETF Trust terms.

**Contested**
- Microsoft Outlook.com enforcement: reject with 550 5.7.515 (Tech Community update of 29 April 2025, via dmarcian) vs. junk folder (Outlook.com postmaster policies page, via emailmarketing.net).\[7\]\[9\]
- Google's bulk threshold wording: "more than 5,000" (guidelines) vs. "close to 5,000 or more" (FAQ).
- Whether "False Pretenses" is new in 2026 or has been defined since October 2024 (Nacha page vs. a secondary source).

**Not covered** (Standard questions, beyond the 911 correction)
- Q6: a second internet line, how failover behaves, and Starlink's business terms.
- Q7: Teams Phone and hosted PBX design, paging, and the end of copper lines for alarms and elevators (911 duties are corrected in C11).
- Q8: UPS sizing, battery life, clean shutdown, and power quality near welders and plasma cutters.
- Q9: CIS Controls IG1 vs NIST CSF 2.0 vs CISA's performance goals, and answering customer security questionnaires.
- Studies (rule 6): the Priority questions needed no peer-reviewed studies, so none were assessed this run.

## Sources

1. [Email sender guidelines - Gmail Help](https://support.google.com/mail/answer/81126?hl=en)
2. [Email sender guidelines FAQ - Gmail Help](https://support.google.com/mail/answer/14229414?hl=en)
3. [Email sender guidelines FAQ - Gmail Help](https://support.google.com/mail/answer/14229414?hl=en-uk)
4. [Sender Best Practices](https://senders.yahooinc.com/best-practices/)
5. [FAQs](https://senders.yahooinc.com/faqs/)
6. [Microsoft Outlook.com DMARC Requirements for Senders](https://dmarc.ai/academy/microsoft-outlook-sender-requirements-why-spf-dkim-and-dmarc-matter/)
7. [Microsoft Enforces SPF, DKIM, DMARC for High-Volume Senders - dmarcian](https://dmarcian.com/microsoft-enforces-spf-dkim-dmarc/)
8. [What Are Outlook's Bulk Sender Requirements for Cold Email?](https://bestcoldoutreachtools.com/blog/outlook-bulk-sender-requirements-cold-email)
9. [Microsoft Outlook.com Sender Requirements · emailmarketing.net](https://emailmarketing.net/learn/providers/microsoft-sender-requirements)
10. [Inside The SPF 10-Lookup Limit · Mythic Intel](https://mythicintel.com/blog/spf-ten-lookup-limit)
11. [RFC 9989: Domain-Based Message Authentication, Reporting, and Conformance (DMARC)](https://www.rfc-editor.org/rfc/rfc9989.pdf)
12. [DMARCbis is now published as RFC 9989, 9990, 9991 - Suped](https://www.suped.com/blog/dmarcbis-is-now-published-as-rfc-9989-9990-9991)
13. [parsedmarc 10.2.0 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/parsedmarc)
14. [DMARCbis (RFC 9989): What Changes for Your DMARC Record](https://dmarcengine.com/blog/dmarcbis-rfc-9989-what-changes)
15. [RFC 9989 (DMARCbis): What Changed From RFC 7489 and What to Update](https://smtpedia.com/rfc-9989/)
16. Microsoft Learn
17. [FBI IC3 2025 Report: The Costliest Cybercrimes - Brandefense](https://brandefense.io/security-news/fbi-ic3-2025-costliest-cybercrimes/)
18. <https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf>
19. [1](https://www.ic3.gov/AnnualReport/Reports/2024_IC3Report.pdf)
20. [Business Email Compromise Statistics](https://stackcyber.com/posts/BEC-stats)
21. [Business Scam Incident Response: The First 72 Hours (2026)](https://scamdrill.com/blog/business-scam-incident-response-guide)
22. [Internet Crime Complaint Center (IC3) | Business Email Compromise: The \$55 Billion Scam](https://www.ic3.gov/PSA/2024/PSA240911)
23. [Business Email Compromise | Federal Bureau of Investigation](https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/business-email-compromise)
24. [Financial Fraud Kill Chain may be used to recover fraudulent international wire transfers](https://www.abais.com/blogs/detail/blog/2022/02/04/financial-fraud-kill-chain-may-prevent-wire-transfer-fraud)
25. [RISK MANAGEMENT TOPICS – (Fraud Monitoring Phase 2) | Nacha](https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-2)
26. [§ 4A-505. PRECLUSION OF OBJECTION TO DEBIT OF CUSTOMER's ACCOUNT.](https://law.cornell.edu/ucc/4A/4A-505)
27. [§ 4A-202. AUTHORIZED AND VERIFIED PAYMENT ORDERS.](https://law.cornell.edu/ucc/4A/4A-202)
28. [EPCOR News You Can Use Newsletter](https://epcor.org/nycu-stories/january-april/ach-disputed-entries-consumer-vs-non-consumer.html)
29. <https://info.corvusinsurance.com/hubfs/Corvus%20Smart%20Cyber%20Application.pdf>
30. [Security and Investigation Industry](https://assets.thehartford.com/image/upload/cyberchoice_cyber_new_business_application.pdf)
31. [Travelers, Policyholder Agree to Void Current Cyber Policy](https://www.insurancejournal.com/news/national/2022/08/30/682564.htm)
32. [Cyber Insurance Coverage Disputes: Where Claims Actually Get Denied](https://www.legalcyberacademy.com/insights/cyber-insurance-coverage-disputes)
33. [200-day certificates are starting to expire. Is your organization ready?](https://www.sectigo.com/blog/200-day-certificate-expiration-begins)
34. [SC-081v3: TLS certificate lifetimes drop to 47 days by 2029](https://ssl.sh/ballots/sc-081)
35. [SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security | CSRC](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
36. [Operational Technology](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-1)
37. [Operational Technology](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-2)
38. <https://www.fcc.gov/mlts-911-requirements>
39. [Federal Register :: Implementing Kari's Law and RAY BAUM'S Act; Inquiry Concerning 911 Access, Routing, and Location in Enterprise Communications Systems; Amending the Definition of Interconnected VoIP Service](https://www.federalregister.gov/documents/2019/12/05/2019-20137/implementing-karis-law-and-ray-baums-act-inquiry-concerning-911-access-routing-and-location-in)
40. [parsedmarc · PyPI](https://pypi.org/project/parsedmarc/)
41. [parsedmarc: A Python package and CLI for parsing aggregate, failure, and SMTP TLS DMARC reports · Pythie](https://pythie.dev/packages/parsedmarc)
42. [Microsoft Sender Requirements: The Complete 2026 Reference](https://www.mailercloud.com/blog/microsoft-sender-requirements)
43. [Microsoft Bulk Sender Requirements 2026 (Outlook/365)](https://www.mailstrike.ai/resources/microsoft-bulk-sender-requirements)
44. [Google's email sender guidelines: what senders see and what to do](https://bird.com/blog/google-email-sender-guidelines-what-senders-see)
45. [Why Is Yahoo Blocking My Emails? Causes and the Full Fix](https://www.palisade.email/email-deliverability/why-is-yahoo-blocking-my-emails)
46. [Outlook.com Sender Requirements (2025): What You Need](https://www.emaillookout.com/learn/providers/microsoft/sender-requirements)
47. [Microsoft's 2026 Outlook Deliverability Crackdown: Why Emails Bounce with 550 5.7.15](https://emailcalculator.com/blog/outlook-microsoft-deliverability-crackdown-2026)
48. [Yahoo Bulk Sender Requirements (No 5,000 Threshold)](https://www.allegrow.co/knowledge-base/yahoo-bulk-sender-requirements)
49. [Outlook Bulk Sender Rules: What Microsoft Requires (2026)](https://alienmail.io/blog/outlook-microsoft-365-bulk-sender-rules)
50. [SPF permerror with fewer than 10 lookups: the void lookup limit nobody checks - DEV Community](https://dev.to/mogley1011/spf-permerror-with-fewer-than-10-lookups-the-void-lookup-limit-nobody-checks-7fn)
