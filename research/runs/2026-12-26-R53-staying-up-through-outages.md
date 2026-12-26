# Verification: R53 staying up when the internet, the power or the phones go (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The report below is unedited.

Checked 2026-12-26 for the modules `staying-up` and `business-phones`. Of 43 claims, 27 were
verified, 9 were contradicted in whole or part, and 7 couldn't be verified and aren't used. 5 more
rows are gaps in the report that a source filled. A source marked in a module as checked by hand is
a PDF, or a page that refuses scripts and was read through a fetch tool.

| Claim | Result | Source opened |
|---|---|---|
| F1: 911 dials with no prefix | verified | 47 CFR 9.16, Cornell |
| F2, F3: notification is owed only where no hardware or software improvement is needed; no delay to the call; sent where someone sees it | verified | 47 CFR 9.16, Cornell |
| F4, F7, C8: the rules bind systems made, sold, leased or installed after 2020-02-16 | verified | 47 CFR 9.15, Cornell; FCC fact sheet |
| F5: automatic location from fixed phones by 2021-01-06 | verified | 47 CFR 9.16, Cornell |
| F6: movable and off-site phones by 2022-01-06, with fallbacks | verified | 47 CFR 9.16, Cornell |
| F8: dispatchable location is the street address and what else finds the caller | verified | FCC FAQ (it adds that the address alone may do for many small businesses) |
| 4.4: not confirmed whether an upgrade brings an old system in | contradicted by the FCC's fact sheet and FCC 19-76 ¶ 74: a core upgrade generally does; more lines or a minor update doesn't | FCC fact sheet, 2025; FCC 19-76 |
| 4.4: the manager is presumed responsible | verified | 47 CFR 9.17, Cornell |
| Belief tested by C8: notification must go on site | contradicted by the rule: to a person or organization regardless of location (the report corrects this too) | 47 CFR 9.16, Cornell |
| Missing from the report: 911 calls from older TDM systems with third-party location records reaching a national call center | found while checking | FCC DA 26-1043, 2026-09-28 |
| F9 to F11: FCC 26-19's adoption, first effective date, and end of copper-retirement filings | verified | FCC 26-19; 91 FR 20913 |
| F12: customers have no federal right to notice | contradicted in part by 47 CFR 63.71: true of retiring copper wire, but ending a voice service needs written notice to each customer, and freezing it needs a notice too | FCC 26-19 ¶ 14; 47 CFR 63.71 as amended 2026, Cornell |
| F13, F14: delayed sections effective 2026-10-15 | verified | FCC technology transitions page, dated 2026-10-14 |
| 4.5: 31-day automatic grant | verified | 47 CFR 63.71(f), Cornell |
| 4.4: number porting not found | found while checking | FCC porting guide; 47 CFR 52.35 |
| 4.4: fax not found | found while checking | Verizon VoIP service guide; Microsoft Learn, analog devices |
| 4.5: burglar alarm replacement not sourced | found while checking | AT&T support page; Verizon VoIP service guide |
| F26, F29: SBA keeps calls up on Direct Routing, physical desktops and Teams Phones | verified | Microsoft Learn, SBA page |
| F27: 911 still works through the SBA, without location | contradicted by the same page: the call fails unless the voice routing policy has a pattern for the emergency numbers | Microsoft Learn, SBA page |
| F28: about 30 minutes under continuous access evaluation | verified | Microsoft Learn, SBA page |
| F30: test Teams with 933 | contradicted in part by the same page: 933 is for Calling Plan, Operator Connect and Teams Phone Mobile, not Direct Routing | Microsoft Learn, dynamic emergency calling |
| 4.5: a dialer on one copper line needs a second path | verified | NFPA's free TIA 25-1 to NFPA 72, 2025 edition |
| 4.5: one path checked every 60 minutes, two every 6 hours | verified for the 2013 edition; the 2025 text is behind a paywall | North Carolina State Construction Office extract |
| 4.5: NFPA 72 accepts UL 864 listed communicators | unverifiable: only sellers' pages say it; not used | none free and authoritative |
| 4.5: unanswered elevator calls move on in 45 seconds | verified through a state's page; ASME's text is behind a paywall | Wisconsin DSPS |
| C4: two carriers can share a conduit (report: not found) | verified | CISA, Ten Keys |
| F24, C3: monitoring the modem's address is a common mistake | verified | Netgate, testing page |
| F25: a different monitor address for each gateway | verified | Netgate, gateway page |
| 4.2 and mistake 2: pulling the Ethernet cable is the wrong test | contradicted in part by Netgate, which tests the cable, the modem's power and the outside line separately | Netgate, testing page |
| F15, F16, C2: Starlink's public IPv4 is a business option and isn't static | verified | Starlink help page |
| C1, 4.2: no carrier says whether addresses are shared | contradicted by AT&T, whose 5G gateway page says it may use CGNAT | AT&T support page |
| Missing from the report: Starlink blocks outbound ports 25 and 445 | found while checking | Starlink help page |
| F19: T-Mobile static IP is an upgrade | verified | T-Mobile business page |
| F17, F18, F20 to F23: carrier prices, data limits and plan names | unverifiable: mostly resellers and excerpts, and they change; not used | not opened for prices |
| F32, F33, C5: line-interactive suits IT gear; 10 ms ride-through | verified | Schneider White Paper 79 |
| C5: double-conversion near welders | verified (a utility's advice) | PacifiCorp 1C.6.1 |
| F36: lead-acid lasts 3 to 5 years | verified | APC FA158934; Eaton handbook 2025 |
| F36: battery life halves per 10 °C | contradicted by APC: per 8 °C (15 °F) | APC FA158934 |
| C6: lithium lasts 12 to 15 years | unverifiable: the one maker's page opened says 8 to 10 | Eaton handbook 2025 |
| F40: PowerChute Serial Shutdown 1.6.1, 2026-11-26 | verified | Schneider download page |
| 5: PowerChute Network Shutdown listed with no cost | contradicted by Schneider: from 5.0, virtual and hyperconverged hosts need a subscription | Schneider FAQ, February 2026 |
| 5: PowerChute Network Shutdown 5.2's date; F39: Eaton IPM 3.0.0 | unverifiable: conflicting dates and excerpts; not used | none settled it |
| 4.6: run a generator monthly under load | verified (a maker's advice: 30 minutes at 30%) | Cummins T-030 |
| F37, F38: Uptime's outage causes and costs | unverifiable: blocked; data centers only; not used | none |
| 4.3: IEEE 519 as the harmonics limit | unverifiable: paywalled; not used | none |
| 4.7: Microsoft credits of 25, 50 and 100% | verified for Exchange Online | Microsoft Online Services SLA, 2026-12-01 |
| 4.7: credit covers the affected service only, claimed within one month after the billing month | verified | Microsoft Partner Center; the SLA |
| 4.8, F41, F42: CISA goals 2.0, CIS Controls 8.1 | unverifiable: not checked; not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R53 · FORM: research-result v1
Save as: R53-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R53: Staying up when the internet, the power or the phones go

The most important finding: a small manufacturer's outage plan fails at the seams rather than at the main parts. Failover that watches the wrong address, a Starlink "public" IP that is not static, a Teams phone system that loses 911 location in survivable mode, and alarm panels still sitting on copper that the FCC fully deregulated in 2026. Fix those four seams before buying more equipment.

Modules this run informs (proposed names): `outage-continuity` (new), `phones-911` (new), `power-ups` (new), `security-questionnaire` (new, thin this run).

Verification legend used in the Date column: "page opened" means the quote was copied from the opened page; "excerpt only" means the page could not be rendered (JavaScript, bot block or truncation) and the wording comes from the search tool's excerpt of that page — the receiving session must re-open these before relying on them (rule 8).

## 1. Summary

- The FCC's Network and Services Modernization Order (FCC 26-19), adopted 26 March 2026, removed the FCC filing step for copper retirements and gave carriers blanket authority to grandfather legacy copper voice; most of it took effect 20 May 2026 and the delayed network-change and discontinuance sections took effect 14 days after Federal Register publication on 1 October 2026 (that is, 15 October 2026).\[1\]\[2\]\[3\]\[4\]
- Kari's Law and RAY BAUM'S Act duties apply only to multi-line phone systems manufactured, sold, leased or installed after 16 February 2020; they are forward-looking, not retroactive.\[5\]\[6\]\[7\]
- On-site notification of a 911 call is required only "if the system is able to be configured to provide the notification without an improvement to the hardware or software of the system" (47 CFR 9.16(b)(2)).\[7\]
- Dispatchable location deadlines were 6 January 2021 for fixed on-premises phones and 6 January 2022 for non-fixed and off-premises devices.\[7\]
- Test emergency calling on Microsoft Teams with 933, which Microsoft's documentation lets you exclude from security-desk alerts; never "test" by dialing 911.\[8\]
- Teams Phone keeps working during an internet outage only with Direct Routing plus a Survivable Branch Appliance (SBA) embedded in a certified session border controller, and in SBA mode the caller's location is not sent with a 911 call.\[8\]
- Starlink's business plans include a public IPv4 address, but Starlink says truly static IPs are not available; plan for a public but changing address (page excerpt only — Starlink's help pages need JavaScript).\[9\]
- Failover must probe a host beyond the modem: Netgate names monitoring the cable or DSL modem's own address as one of the most common mistakes, because the modem still answers when the line behind it is dead.\[10\]\[11\]
- Line-interactive UPSs are adequate for switches, PCs and most servers; Schneider's White Paper 79 calls the claim that mission-critical gear needs zero transfer time a myth, because IT power supplies must ride through at least 10 ms.\[12\]
- Near welders and plasma cutters the problem is repetitive sags and flicker on shared circuits; a double-conversion UPS isolates its own load but does nothing for the building, so circuit separation is an electrician's job.\[13\]
- VRLA (lead-acid) UPS batteries last about 3 to 5 years at 25 °C and roughly half as long for each 10 °C hotter; lithium life claims range from 8 to 15 years and are contested.\[14\]\[15\]\[16\]
- Uptime Institute's 2026 Annual Outage Analysis (May 2026) again finds power the leading cause of impactful data-center outages, with UPS systems, transfer switches and generators the dominant failure points.\[17\]\[18\]
- Microsoft 365's SLA pays service credits only, and only for the affected service: Microsoft's Partner Center guidance says a SharePoint-only outage earns credit "only for SharePoint and not the customer's entire plan", and requests are due within one month after the end of the billing month; it never pays business losses, and the 25%/50%/100% tiers come from secondary sources only this run.
- Cellular backup is cheap: T-Mobile's business page offers static IP only "as an upgrade on select business grade routers", and AT&T Internet Air for Business lists no data caps; no carrier page read this run states whether the default address is shared (CGNAT).\[19\]\[20\]
- For a security baseline, start with CISA's Cross-Sector Cybersecurity Performance Goals 2.0 (released 11 December 2025, per CISA's alert) or CIS Controls v8.1 Implementation Group 1 (56 safeguards, per CIS's own IG1 page), and describe progress in NIST CSF 2.0 terms.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | Failover drops sessions and inbound connections because the public address changes, and cellular and Starlink's cheaper plans share addresses. | Partly confirmed; one part unsourced | Starlink's Business and Global Business plans can carry a public (non-shared) IPv4 by DHCP, which is not static.\[9\] No carrier page read this run says whether default cellular business addresses are shared (CGNAT): not found. Session loss on address change is standard NAT behaviour, not sourced this run. | Starlink Help Center (excerpt only); T-Mobile business internet page (page opened) |
| C2 | Starlink sells a public IPv4 only on business plans, and it isn't guaranteed to stay the same. | Confirmed, with an update | Starlink names "Business and Global Business" plans; it states truly static IPs are not available and that relocation or software updates may change the address.\[9\] Secondary sources report Starlink renamed Local Priority to "Business" and Global Priority to "Global Business" on 1 December 2026.\[21\] | Starlink Help Center (excerpt only); starsurf.com (secondary) |
| C3 | Port-up checks miss upstream outages; you must test an internet address. | Confirmed, with a refinement | Correct, but the probe target must also be unique per WAN and reachable only through that WAN; pinging the modem is a named common mistake. Secondary sources warn that using the same anycast address (for example 8.8.8.8) on both WANs can keep a dead WAN marked "up".\[22\]\[23\] | Netgate pfSense docs (excerpt of opened page); bigiron.cc (secondary) |
| C4 | A second line from another company often runs on the same poles or conduit. | Not found | No primary or secondary source was captured this run. Treat as unverified; ask each carrier for a route map and entrance location in writing. | — |
| C5 | Line-interactive is enough for desktops and network gear; double-conversion suits servers near welders. | Mostly confirmed, with a correction | Line-interactive is fine for IT loads including small servers: Schneider calls the zero-transfer-time requirement a myth. Double-conversion is the better choice where input voltage varies often (as near welders), because it goes to battery less often; but it protects only its own outlets, not the building.\[12\]\[24\] | Schneider Electric White Paper 79 (page opened; welder-related passage excerpt only) |
| C6 | Lead-acid lasts 3 to 5 years, less in heat; lithium about ten. | Lead-acid confirmed; lithium contested | VRLA: 3 to 5 years service life at 25 °C, roughly halving per 10 °C above. Lithium: vendors claim from "up to 8 years" to 12 to 15 years.\[14\]\[25\] | AEC UPS blog (excerpt only); see Contested |
| C7 | A battery behind servers is useless in a cloud company unless the router, switches and carrier box also have one. | Confirmed by design logic; not sourced | No source captured. Add the ONT/modem, firewall, PoE switch feeding phones and Wi-Fi, and any Teams SBA/SBC to the protected list. | — |
| C8 | Since 2020–2021 US multi-line systems must dial 911 without a prefix, notify on site and send a usable location; older systems are exempt until substantially upgraded. | Corrected | Duties apply to systems "manufactured, imported, offered for first sale or lease, first sold or leased, or installed after February 16, 2020"; notification may go on site or off site, and only where possible without hardware or software improvement; location dates are 6 Jan 2021 (fixed) and 6 Jan 2022 (non-fixed, off-premises).\[5\]\[7\] The "substantially upgraded" trigger was not confirmed in the rule text read this run. | 47 CFR 9.15–9.16 (page opened); FCC MLTS page (page opened) |
| C9 | Copper lines are being retired; alarm panels and elevators are what's left on them. | Confirmed and updated | FCC 26-19 (adopted 26 Mar 2026) eliminated network-change filing requirements and allowed blanket grandfathering; effective 20 May 2026, delayed sections effective 15 Oct 2026.\[2\]\[3\]\[4\]\[26\] Fire alarm and elevator phones remain the usual stragglers (secondary sources).\[27\] | Federal Register 2026-07622 and 2026-20192 (pages opened) |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Direct 911 dialing duty for installers, managers, operators | No prefix, including "9" | https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-9/subpart-F | "A person engaged in the business of installing, managing, or operating multi-line telephone systems may not install, manage, or operate for use in the United States such a system, unless such system is configured such that a user may directly initiate a call to 911 from any station equipped with dialing facilities, without dialing any additional digit, code, prefix, or post-fix, including any trunk-access code such as the digit 9, regardless of whether the user is required to dial such a digit, code, prefix, or post-fix for other calls."\[7\] | eCFR current as of 21 Oct 2026; read 26 Dec 2026 (page opened) |
| F2 | Notification duty and its limit | Only if configurable without hardware/software improvement | same | "configure the system to provide MLTS notification to a central location at the facility where the system is installed or to another person or organization regardless of location, if the system is able to be configured to provide the notification without an improvement to the hardware or software of the system."\[7\] | same (page opened) |
| F3 | Notification content rules | Contemporaneous, no delay, where seen/heard | same | "(iii) MLTS notification must be sent to a location where someone is likely to see or hear it."\[7\] | same (page opened) |
| F4 | Applicability date | After 16 Feb 2020 | same | "(c) Any multi-line telephone system that is manufactured, imported, offered for first sale or lease, first sold or leased, or installed after February 16, 2020."\[7\] | same (page opened) |
| F5 | Dispatchable location, fixed phones | 6 Jan 2021 | same | "An on-premises fixed telephone associated with a multi-line telephone system shall provide automated dispatchable location no later than January 6, 2021;"\[7\] | same (page opened) |
| F6 | Dispatchable location, non-fixed and off-premises | 6 Jan 2022 | same | "No later than January 6, 2022, an on-premises non-fixed device associated with a multi-line telephone system shall provide to the appropriate PSAP automated dispatchable location, when technically feasible;"\[7\] | same (page opened) |
| F7 | Kari's Law is forward-looking | Not retroactive | https://www.fcc.gov/mlts-911-requirements | "In addition, Kari's Law and the federal rules are forward-looking and apply only with respect to MLTS that are manufactured, imported, offered for first sale or lease, first sold or leased, or installed after February 16, 2020."\[5\] | page dated 23 Jan 2020; read 26 Dec 2026 (page opened) |
| F8 | Dispatchable location definition | Street address plus room/floor | same | "Dispatchable location includes the street address of the caller and additional information, such as room number and floor number, necessary to identify the caller's location for first responders."\[5\] | same (page opened) |
| F9 | FCC 26-19 adopted/released | Adopted 26 Mar 2026, released 27 Mar 2026 | https://www.federalregister.gov/documents/2026/04/20/2026-07622/reducing-barriers-to-network-improvements-and-service-changes | "This is a summary of the Commission's Report and Order in WC Docket Nos. 25-208, 25-209; FCC 26-19, adopted on March 26, 2026, and released on March 27, 2026."\[3\] | published 20 Apr 2026 (page opened) |
| F10 | FCC 26-19 effective date | 20 May 2026, some sections delayed | same | "This rule is effective May 20, 2026, except for instructions 2 (§ 51.329), 3 (§ 51.333), 6 (§ 63.60), 7 (§ 63.62), 8 (§ 63.63), 10 (§ 63.71), and 12 (§ 63.602), which are delayed indefinitely."\[3\] | same (page opened) |
| F11 | FCC 26-19 eliminates copper-retirement filings | Filing requirements removed | same | "We adopt our proposal in the Network and Services Modernization Notice ... by eliminating all filing requirements in the Commission's network change disclosure rules and the Commission's process of issuing public notices for short-term network changes and copper retirements and the associated objection process for interconnected service providers." (ellipsis marks omitted citation)\[3\]\[26\] | same (page opened) |
| F12 | End users get no federal notice right under 251(c)(5) | Carrier practice only | same | "Neither Section 251(c)(5) nor our implementing rules impose end-user notice obligations."\[3\] | same (page opened) |
| F13 | Delayed sections effective | 14 days after 1 Oct 2026 publication = 15 Oct 2026 | https://public-inspection.federalregister.gov/2026-20192.pdf | "This document is scheduled to be published in the Federal Register on 2026-10-01"\[2\] | read 26 Dec 2026 (page opened); 15 Oct date computed |
| F14 | OMB approvals for delayed sections | 21 and 25 Sep 2026 | same | "On September 21, 2026, OMB approved the information collection requirements related to the discontinuance rules contained in the Report and Order."\[2\] | same (page opened) |
| F15 | Starlink public IPv4 plans | Business and Global Business | https://starlink.com/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4 | "Public IPv4 addresses are available to the Business and Global Business service plans."\[9\] | excerpt only (page needs JavaScript); read 26 Dec 2026 |
| F16 | Starlink public IPv4 not static | Reserved but changeable | same | "Although truly static IPs are not available"\[9\] | excerpt only |
| F17 | Starlink Business US prices (secondary) | $55 (50 GB), $155 (500 GB), $280 (1 TB), $530 (2 TB) per month; hardware from $349 | https://dishycentral.com/starlink-business-plans | "Local Priority costs $55 (50 GB), $155 (500 GB), $280 (1 TB) or $530 (2 TB)"\[28\] | excerpt only; secondary |
| F18 | Starlink plan rename (secondary) | Local Priority → Business on 1 Dec 2026 | https://www.starsurf.com/starlink-business-plan/ | "On December 1, 2026 Starlink renamed Local Priority to Business"\[21\] | excerpt only; secondary |
| F19 | T-Mobile 5G Business Internet static IP | Add-on, no price shown | https://www.t-mobile.com/business/business-internet | "Static IP is available as an upgrade on select business grade routers."\[19\] | read 26 Dec 2026 by subagent (page opened) |
| F20 | T-Mobile 5G Business Internet terms | $35/mo with eligible voice plan; month-to-month | same | "month-to-month with no annual contract and no early termination fees"\[19\] | same (page opened) |
| F21 | AT&T Internet Air for Business price | $65 Standard / $105 Premium list; $35/$60 bundled | https://www.business.att.com/products/wireless-internet | "No speed caps, data caps, or overage charges"\[20\] | page meta 12 Jul 2026; read 26 Dec 2026 by subagent (page opened) |
| F22 | Verizon LTE backup prices | $10/mo for 500 MB then $15/GB; $20/mo for 1 GB | verizon.com/business/en-gb/products/networks/connectivity/backup-internet-failover-solutions | "After 500 MB data allowance, then $15 per 1 GB of data"\[29\] | excerpt only (opened page showed no prices) |
| F23 | Verizon LTE Business Internet allowance | 300 GB/line/month | verizon.com/business/products/internet/ | "The data allowance for LTE Business Internet is 300 GB/line/month"\[30\] | excerpt only |
| F24 | pfSense: modem as monitor IP is a common mistake | Failover never triggers | https://docs.netgate.com/pfsense/en/latest/multiwan/test.html | "One of the most common is unknowingly using a monitor IP address assigned to the DSL or cable modem."\[10\] | page opened, body truncated in fetch; wording from excerpt |
| F25 | pfSense: unique monitor IP per gateway | Required | https://docs.netgate.com/pfsense/en/latest/routing/gateway-configure.html | "Each gateway must have a unique Monitor IP address."\[22\] | excerpt only |
| F26 | Teams SBA continues calls in internet outage | Calls continue | https://learn.microsoft.com/microsoftteams/direct-routing-survivable-branch-appliance | "During an internet outage, the Teams client automatically switches to the SBA, and ongoing calls continue with no interruptions."\[8\] | read 26 Dec 2026 via Microsoft Learn tool |
| F27 | SBA does not share 911 location | Known limitation | same | "Sharing location information during an emergency call (E911). Users can still make emergency call but location information won't be shared."\[8\] | same |
| F28 | SBA with Continuous Access Evaluation | About 30 minutes | same | "If the tenant is using Continuous Access Evaluation (CAE) tokens, the SBA will be operational only for about 30 minutes"\[8\] | same |
| F29 | SBA client support | Desktop on physical machines and Teams Phones; no VMs or web | same | "SBA mode activates only on desktop clients on a physical machine. VMs and web clients aren't supported at the moment."\[8\] | same |
| F30 | Teams 933 test number | Can skip security desk | https://learn.microsoft.com/microsoftteams/configure-dynamic-emergency-calling | "including not alerting the security desk for test calls to 933"\[8\] | same |
| F31 | Teams Phone Standard price (secondary) | $10/user/month annual; Calling Plan bundle $17 | https://guides.callatta.com/comparisons/microsoft-teams-phone-pricing | "Microsoft Teams Phone Standard costs $10 per user per month"\[31\] | excerpt only; secondary |
| F32 | Line-interactive and online dominate 750–5000 VA | Two topologies | https://download.schneider-electric.com/files?p_Doc_Ref=SPD_JSII-5YQSBR_EN | "nearly all UPSs sold for use in today's IT applications are either line-interactive or double-conversion on-line"\[12\] | WP79 Rev 1, undated; read 26 Dec 2026 (page opened) |
| F33 | Zero transfer time is a myth for IT loads | ≥10 ms ride-through required | same | "MYTH: Zero UPS transfer time is required by mission-critical equipment"\[12\] | same (page opened) |
| F34 | Utility power is never disturbance-free | Mitigate at point of use | https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/power-smart/business/programs/power-quality-reference-guide.pdf | "It is not technically feasible for a utility to deliver power"\[13\] | © 2007 CEATI; read 26 Dec 2026 (page opened) |
| F35 | Welders cause flicker | Rapidly changing loads | same | "Flicker is caused by rapidly changing loads such as arc furnaces, electrical welders"\[13\] | excerpt only (later page of same PDF) |
| F36 | VRLA life and heat | 3–5 years; halves per 10 °C over 25 °C | https://www.aecups.com/us/blog/ups-battery-life/ | "VRLA service life halves for every 18 °F (10 °C) above 77 °F (25 °C)"\[14\] | excerpt only |
| F37 | Uptime 2026: power leads impactful outages | 5th consecutive year | https://uptimeinstitute.com/about-ui/press-releases/uptime-announces-annual-outage-analysis-report-2026 | "Power remains the leading cause of impactful outages, but the risks are evolving."\[18\] | May 2026; excerpt only (site blocked fetch) |
| F38 | Uptime 2026: outage cost | 57% over $100,000; 1 in 5 over $1 million | https://intelligence.uptimeinstitute.com/resource/annual-outage-analysis-2026 | "57% of the respondents to Uptime's 2025 annual survey say"\[32\] | excerpt only |
| F39 | Eaton IPM current release | Brightlayer Distributed IT – Lite / IPM 3.0.0, release note dated 30 Jun 2026 | https://www.eaton.com/za/en-gb/catalog/backup-power-ups-surge-it-power-distribution/eaton-intelligent-power-manager-.html | "IPM release note Version 3.0.0 (TXT 31 KB , 30/06/2026)"\[33\] | excerpt only (opened page did not render resource list) |
| F40 | PowerChute Serial Shutdown current release | 1.6.1, 26 Nov 2026 | https://www.se.com/us/en/download/document/SPD-PCSS_WIN_EN/ | "Release date 26 Nov 2026"\[34\] | excerpt only |
| F41 | CISA CPG 2.0 release | 11 Dec 2025 | https://content.govdelivery.com/accounts/USDHSCISA/bulletins/3ff7850 | "Today, CISA released updated Cross-Sector Cybersecurity Performance Goals (CPG 2.0)" | bulletin 11 Dec 2025 (CISA alert release date 11 Dec 2025); excerpt only |
| F42 | CIS Controls v8.1 IG1 size | 56 safeguards of 153 | https://www.cisecurity.org/controls/implementation-groups/ig1 | "consists of a foundational set of 56 cyber defense Safeguards" | CIS v8.1 guide dated June 2024; excerpt only (page needs JavaScript) |

## 4. Findings

### 4.1 What stops, and for how long (Priority 1)

No published method specific to small manufacturers was found; the following is a practice method, not a sourced fact.

**Method (one sheet per outage type).** Build a table with one row per outage — internet, utility power, phones, one core switch, the cloud ERP itself — and these columns: what stops immediately; what stops after N hours (for example when cached data, label stock or printed travelers run out); who is idle; workaround; how long the workaround holds; cost per hour; recovery steps.

**Cost per hour** = (people idled × loaded labour rate) + (lost throughput × contribution margin per unit) + (late-delivery penalties or expediting) + (overtime to catch up). Use the plant's own numbers; Uptime Institute's survey figures (57% of data-center operators' latest major outage over $100,000) describe data centers, not a 50-person shop, and should not be used as a proxy.\[32\]

**What deserves money**, in this order for the reader described:
1. Internet: a cloud ERP and Microsoft 365 company stops quoting, shipping and invoicing without it. A second line plus correct failover monitoring is usually the cheapest large risk reduction.
2. Power for the network chain (ONT/modem, firewall, core and PoE switches) so that internet, Wi-Fi and phones survive short sags and outages; servers second.
3. Phones and 911: legally required behaviour (Section 4.4) and the one outage that can hurt people.
4. One switch: a cold spare of the core switch and a saved config costs little.
5. The cloud ERP itself: you cannot fix it, only work around it (Section 4.7).

**Paper fallback and re-entry.** Pre-print, each Monday, the week's schedule, open work orders, travelers and the customer contact list. During the outage, record on numbered paper forms (job, operation, quantity good/scrap, operator, start/stop time). Afterward, one person enters them in sequence-number order, a second person checks totals against the paper count per job, and the forms are filed with the entry date. Not sourced this run: no published error rates for paper re-entry were found.

### 4.2 A second internet line (Priority 2)

**Prices captured this run (US, December 2026):**

| Option | Price | Data | Term | Public/static IP | Status |
|---|---|---|---|---|---|
| Starlink Business (formerly Local Priority) | $55/mo for 50 GB priority data up to $530/mo for 2 TB; hardware from $349\[28\]\[35\] | After priority data, unlimited at up to about 1 Mbps down (secondary)\[36\] | Month-to-month (secondary)\[37\] | Public IPv4 by DHCP, not static\[9\]\[38\] | Secondary for price; Starlink excerpt for IP |
| T-Mobile 5G Business Internet | $35/mo with eligible voice plan after credits; $35 device connection charge\[19\] | "unlimited data with no hard cap"; may slow above 1.2 TB/mo in congestion\[19\] | Month-to-month, 5-year price guarantee\[19\] | Static IP as router upgrade, price not shown\[19\] | Page opened (subagent) |
| T-Mobile Small Business Internet Backup | $20/mo with AutoPay, 130 GB (Nov 2024 newsroom; may be outdated)\[39\] | 130 GB then 600 kbps\[39\] | not found | not found | Possibly outdated |
| AT&T Internet Air for Business | $65 Standard, $105 Premium list; $35/$60 bundled; promo credits 36 months\[20\] | No data caps; Premium 250 GB priority\[20\] | No term stated; 30-day money-back\[20\] | Not on plan page; static via paid APN per AT&T install document\[40\] | Page opened (subagent) |
| Verizon Backup and Flexible Use Internet | $10/mo (500 MB, then $15/GB); $20/mo (1 GB, then $10/GB); $30/mo (3 GB)\[29\] | As listed | No annual contract\[29\] | not found | Excerpt only |
| Verizon LTE Business Internet | $69/10 Mbps, $99/25 Mbps, $199/50 Mbps\[41\] | 300 GB/line/month\[30\] | No annual contract\[42\]\[43\] | not found | Excerpt only |
| Cable, fiber, fixed wireless | not found this run | — | — | — | Not covered |

**What fails over by itself and what breaks.** Outbound web, Microsoft 365 and cloud ERP sessions re-establish on the new line after a short drop because the firewall's public address changes (standard NAT behaviour; no source captured). Things that break:
- Site-to-site VPNs to customers or the ERP vendor that are pinned to the primary line's static address.
- Allow-lists at customers, suppliers, banks or the ERP that list only the primary address: add the backup's address if it is public and stable; if it is CGNAT or changes (Starlink), those allow-lists cannot work.
- Inbound services (remote access, camera NVR, on-site server published to the internet): need a public address on the backup or a cloud relay; Starlink's address can change on relocation or software update.\[9\]
- Teams calls in progress drop and must be redialed when the public path changes; Microsoft's SBA continuity applies only to Direct Routing PSTN calls on the local network (Section 4.4).\[8\]
- Shared addresses: whether T-Mobile, Verizon or AT&T backup addresses are shared by default is not stated on the carrier pages read: not found.

**Choosing lines that don't fail together.** Prefer different physical media (fiber or cable plus cellular or Starlink), different building entrances, and a backup that does not depend on the same pole line. The belief that two wired carriers often share poles or conduit was not sourced this run (C4); ask each carrier in writing for the route to the nearest central office or hub. A satellite or cellular backup removes most shared-path risk but adds power and antenna-placement dependencies.

**Testing with a real pulled cable.** Netgate's documented test starts by confirming both gateways show Online, then creating a failure. The decisive point is which cable you pull: pull the coax or fiber on the street side of the modem, not the Ethernet between modem and firewall, because a monitor that pings the modem will still succeed.\[10\] Then: confirm the firewall marks the gateway down; check the outbound address from a LAN PC changes; place a Teams call and an ERP transaction; confirm alerts reach IT; restore and confirm fail-back. Record time to fail over and fail back.

### 4.3 Power (Priority 3)

**What needs a battery.** In priority order: the ONT or cable modem and any carrier box, firewall, core switch, PoE switches feeding phones and access points, Teams SBA/SBC if used, servers and storage, then a few office PCs. Desktop PCs at the shop's office can usually be left to fail and save work. (Practice guidance; not sourced.)

**Sizing from measured watts.** Measure each device with a plug-in meter or the UPS's own load readout, sum the watts, add about 25% growth margin, and choose a UPS whose watt rating (not VA) exceeds the total; then read the runtime from the maker's runtime table at that load. The 25% margin is practice, not sourced. Runtime only needs to cover the clean shutdown plus a margin, unless a generator is present.

**Topology.** Schneider's White Paper 79 says that between 750 VA and 5000 VA nearly all IT UPSs are line-interactive or double-conversion, and it rebuts the claim that IT equipment needs zero transfer time because switch-mode supplies must ride through at least 10 ms under IEC 62040-3.\[12\] Line-interactive is therefore adequate for network equipment and most small servers. Choose double-conversion where the input voltage swings often (near welders, on a generator), because it goes to battery less often (that passage was seen in the document's excerpt, not in the portion of the page that rendered).\[24\]

**Battery life.** VRLA: 3 to 5 years at 25 °C, halving per 10 °C hotter (AEC, excerpt only).\[14\] Lithium: contested (see Section 9). Replace VRLA on a schedule (for example year 3 in a warm shop office) rather than waiting for a failed self-test.

**Clean shutdown of Windows servers and virtual hosts.** Two named tools:
- Eaton Intelligent Power Manager (IPM), now branded Brightlayer Distributed IT – Lite / IPM, version 3.0.0 (release note dated 30 June 2026, excerpt only); the previous IPM 2 line's last release note seen is 2.8.4 (January 2026).\[33\]\[44\] Eaton describes configuring IPM "to gracefully shutdown all your IT equipment in the required order" (Eaton product page, page opened).\[33\] Free Manage Edition for up to 10 power devices (Eaton Malaysia page, excerpt only).\[45\]
- Schneider PowerChute: PowerChute Serial Shutdown 1.6.1 (26 Nov 2026) for USB/serial-connected UPSs on Windows Server 2022/2025 and Hyper-V, which replaced PowerChute Business Edition (se.com excerpt only); PowerChute Network Shutdown 5.2 for network-card-connected UPSs and Hyper-V/VMware hosts (release-note date contested, Section 9).\[34\]\[46\]

**Testing and replacing batteries.** Run the UPS self-test monthly, a supervised runtime test (pull the UPS input plug, not the building breaker) twice a year, and a full shutdown-sequence test yearly with the shutdown software in test mode. Practice guidance; no primary source captured this run.

**Does a generator pay?** Not found as a sourced calculation. Uptime Institute's 2026 analysis names UPS systems, transfer switches and generators as the dominant failure points in impactful power outages, which argues that a generator without monthly loaded runs and transfer-switch testing adds risk.\[18\] For a shop with welders and plasma tables, a generator sized for the office and network only (not the shop) is the usual compromise; welders on a small generator also distort its voltage.

**Welders and plasma cutters on the same service.**
- Sags and flicker: welders and other rapidly changing loads cause flicker and repetitive sags (CEATI/BC Hydro guide, excerpt for the welder passage).\[13\] A line-interactive UPS will switch to battery repeatedly and wear its battery; a double-conversion UPS rides through without switching, but only for its own outlets.
- Harmonics: inverter welders and plasma power supplies are non-linear loads; a UPS does not reduce harmonics on the building wiring. IEEE 519-2014 is the US harmonic-limits standard (named via Yokogawa white paper excerpt; not quoted).\[47\]
- Grounding: shared neutrals and poor bonding show up as noise and equipment faults; the CEATI guide notes power-quality problems "can also quite frequently be indicative of safety issues" in wiring, grounding and bonding (page opened).\[13\]
- Call an electrician when: lights dim visibly when welders strike; UPS logs show frequent transfers; IT and welding share a panel or neutral; or you plan a generator or a new welder. Ask for a power-quality recording (sags, flicker, THD) at the office panel over a full production week, and for dedicated IT circuits fed from a panel not shared with welding.

### 4.4 Phones (Priority 4)

**Options and outage behaviour.**

| System | Internet down | Power down | 911 location |
|---|---|---|---|
| Teams Phone with Calling Plan or Operator Connect | No PSTN calls from desk clients; mobile app on cellular still works | Works only if network chain and phones are on UPS | Dynamic emergency calling via network sites; unmatched calls screened by a national center\[8\] |
| Teams Phone with Direct Routing + SBA | PSTN calls continue via local SBC (desktop on physical PCs and Teams Phones only)\[8\] | Same as above, plus SBC on UPS | Not sent in SBA mode (F27) |
| Hosted VoIP (third-party) | Calls fail over to forwarding rules or mobile apps (vendor-dependent; not sourced) | Same | Vendor-dependent |
| On-site IP PBX with local SIP/copper trunks | Internal calls and local-trunk calls continue | Works on UPS | Must be programmed per 47 CFR 9.16 |

**Loud shop floor.** Use paging through an overhead amplifier and horns zoned for the shop, rugged or DECT handsets, and visual strobes on ringers. Not sourced this run.

**Keeping numbers, fax.** Number porting and fax replacement were not researched: not found.

**Prices.** Teams Phone Standard $10/user/month annual and Teams Phone with Calling Plan $17 (secondary sources, multiple, October–November 2026);\[48\]\[49\] Microsoft's own pricing page was not opened.

**911 duties, in the FCC's words.** See F1–F8. Key points:
- Direct dialing (F1) applies to installers, managers and operators; manufacturers must pre-configure it.\[5\]\[7\]
- Notification (F2–F3) to a central location on site or to a person or organization anywhere, if configurable without improving hardware or software.\[7\]
- Dispatchable location (F5–F6): fixed phones by 6 January 2021, non-fixed and off-premises by 6 January 2022, with fallbacks to user-updated or alternative location where automatic location is not technically feasible.\[7\]
- Who is exempt: systems manufactured, sold, leased and installed on or before 16 February 2020 (F4, F7).\[7\] Whether a later major upgrade brings an old system in scope was not confirmed in the text read; the FCC's April 2020 guide (DA 20-431) discusses upgrades and should be opened before advising.
- Enforcement: under 47 CFR 9.17 the manager of the system is presumed responsible for noncompliance with 9.16(b) (customsmobile.com reproduction of the rule, excerpt only; verify on eCFR).\[6\]

**Testing safely.** On Teams, configure the emergency calling policy so that calls to 933 do not alert the security desk, and test location delivery with 933 (F30).\[8\] For other systems, call the local PSAP's non-emergency number to arrange a test window; never place unannounced live 911 test calls. Test that the notification reaches someone who will actually see it (for example the front office and the shop lead's phone).

### 4.5 The end of copper lines (Priority 5)

**FCC's current rules and dates.** FCC 26-19 (Network and Services Modernization Order), adopted 26 March 2026 and released 27 March 2026, eliminated network-change and copper-retirement filing requirements, consolidated Section 214 technology-transition discontinuances into one rule, applied a 31-day automatic grant period to all discontinuance applications, and found conflicting state requirements subject to preemption (Federal Register table of contents and summary, page opened).\[3\]\[50\] It took effect 20 May 2026, with the delayed sections effective 14 days after 1 October 2026 publication (15 October 2026).\[2\]\[3\] Incumbent carriers must still give direct notice of copper retirements to 911 service providers and interconnecting carriers (F11 context), but federal rules give end users no notice right (F12).\[3\] It followed the Wireline Competition Bureau's March 2025 waivers and the July 2025 proposal (FCC 25-37).\[51\]\[52\]

**Finding every line still in use.** Pull the last three carrier invoices and list every billed telephone number; walk the building and trace each copper pair from the demarc to its device (fire panel, burglar panel, elevator phone, fax, postage meter, gate entry, credit-card terminal, modem on a machine tool); call each number and see what answers; ask the alarm company which numbers the panel dials. Practice guidance; not sourced.

**Replacements an inspector accepts.**
- Fire alarm: NFPA 72 (2025 edition current) accepts listed (UL 864) cellular or IP communicators as performance-based paths; a single path must be supervised at least every 60 minutes, two paths every 6 hours; a digital alarm communicator on one copper line needs a second, different path (secondary sources: Telnyx, firealarm.com; NFPA text not quoted).\[53\]\[54\]\[55\] The local authority having jurisdiction decides which edition applies.
- Burglar alarm: cellular or IP communicator per the monitoring company and any insurer requirement (not sourced).
- Elevator: ASME A17.1 requires a monitored emergency phone that rolls unanswered calls to another location within 45 seconds (Telnyx, secondary);\[53\] cellular "POTS-in-a-box" gateways listed for elevator use are the common replacement. Confirm with the state elevator inspector.

### 4.6 Testing the plan (Standard 6)

Test the internet failover quarterly by pulling the street-side cable (4.2), UPS runtime twice a year, generator monthly under load if present, and 911/933 after any phone change. Keep a one-page sheet at the front office with: where the modem, firewall and UPS are; which cable to unplug and which never to unplug; the carrier support numbers and account numbers; how to tell the backup is active; who to call; and the paper-fallback forms location. Published findings on how often untested failover fails: not found. Uptime Institute's 2026 report says 92% of respondents name human error as at least a minor contributor to their latest impactful outage (excerpt only).\[17\]

### 4.7 When the cloud service is what's down (Standard 7)

Microsoft's Online Services SLA commonly pays 25% of the month's fee for the affected service below 99.9% monthly uptime, 50% below 99% and 100% below 95% (secondary sources, multiple, such as licenseq.com and trustedtechteam.com; the SLA document itself was not opened); Microsoft's own Partner Center guidance confirms the credit covers only the affected service ("only for SharePoint and not the customer's entire plan" in its SharePoint example) and that requests for non-Azure services "must be submitted within one month from the end of the billing month in which the incident occurred." For a 50-user company, that is tens of dollars against a lost day.\[56\] Cloud ERP SLAs: not found. Keep today's schedule, drawings and customer contacts readable offline by syncing a read-only "outage" folder to two PCs and printing the schedule daily (practice guidance).

### 4.8 A starting security framework (Standard 8)

| Framework | Current version | Released | Fit for 20–200 people |
|---|---|---|---|
| CISA Cross-Sector Cybersecurity Performance Goals | 2.0 | 11 Dec 2025 (CISA alert: "Today, CISA released updated Cross-Sector Cybersecurity Performance Goals (CPG 2.0)") | Short, voluntary, cost-rated goals aligned to NIST CSF 2.0 functions; best first checklist |
| CIS Critical Security Controls | v8.1, IG1 = 56 safeguards | June 2024 (CIS v8.1 guide); CIS's IG1 page: "a foundational set of 56 cyber defense Safeguards" | Most concrete; good for evidence-based questionnaire answers |
| NIST Cybersecurity Framework | 2.0 | 26 Feb 2024 (NIST CSWP 29, csrc.nist.gov) | Outcome language customers use; a map, not a to-do list |

Start with CPG 2.0 or CIS IG1 for actions, and report progress in CSF 2.0 function names (Govern, Identify, Protect, Detect, Respond, Recover).\[57\]\[58\]

### 4.9 Answering a customer's security questionnaire (Standard 9)

Not covered in depth this run. Principle: answer "not yet — planned by [date], owner [name]" rather than "yes" for partial controls, keep one master answer set with links to evidence (policy, screenshot, report), and re-date it every six months. Costs of a wrong answer (contract breach, insurance or False Claims exposure for defense suppliers) were not researched: not found.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| Eaton IPM (Brightlayer Distributed IT – Lite / IPM) | Monitor UPSs; ordered graceful shutdown of Windows, Hyper-V, VMware | 3.0.0 | Release note dated 30 Jun 2026 (excerpt)\[33\] | Download from Eaton product page; virtual appliance or Windows installer (command not found) | Proprietary; free Manage Edition up to 10 power devices (excerpt)\[45\] | Eaton IPM product page |
| Eaton IPM 2 (prior line) | Same | 2.8.4 | Jan 2026\[44\] | — | Proprietary | Eaton IPM release notes txt (excerpt) |
| PowerChute Serial Shutdown (Windows x64) | Shutdown for USB/serial-connected APC UPS; Windows Server 2022/2025, Hyper-V | 1.6.1 | 26 Nov 2026 | Windows installer from se.com (command not found) | Proprietary, free download | se.com SPD-PCSS_WIN_EN (excerpt) |
| PowerChute Network Shutdown | Network-card-based shutdown of hosts, Hyper-V, VMware, HCI | 5.2 | Contested (12 May 2025 vs 2026)\[59\]\[60\] | Installer or virtual appliance from se.com | Proprietary | se.com release notes page (excerpt) |
| pfSense dpinger | Gateway latency/loss monitor behind pfSense failover | not found | not found | Example in project README: `dpinger -f -B <source> -r 10s <target>` (excerpt only)\[61\] | not found | github.com/pfsense/dpinger (excerpt only) |
| Microsoft Teams SBA | Survivable PSTN calling during internet outage (Direct Routing) | Vendor-embedded; version not found | not found | Delivered in certified SBC firmware (AudioCodes, Ribbon, Oracle, TE-Systems)\[8\] | Microsoft-distributed code via SBC vendors | Microsoft Learn SBA page |

## 6. Changing in the next 12 months

- FCC 26-19 is fully in force since 15 October 2026; expect carriers to accelerate grandfathering and copper retirement notices during 2027. Under FCC 26-19 carriers can grandfather legacy copper voice through customer notice without an FCC filing (rcntechnologies.com, secondary excerpt).\[1\]\[4\]
- Starlink renamed its business plans on 1 December 2026 (Local Priority → Business, Global Priority → Global Business) and shortened Business international use from 60 to 30 days (secondary);\[21\] contracts and documentation that name "Local Priority" should be updated.
- Florida moves from NFPA 72-2019 to NFPA 72-2022 with the 9th Edition Florida Fire Prevention Code, scheduled for 31 December 2026 (tssusa.net, secondary);\[55\] other states adopt NFPA 72-2025 on their own schedules.
- Eaton IPM 1.x is marked end of life on Eaton's site (excerpt);\[62\] IPM 2 appears superseded by 3.0.0 — check Eaton's support statement for IPM 2 before 2027.
- Microsoft Teams SBA: Microsoft notes known issues may change; recheck the CAE 30-minute limit and E911 limitation at each review.
- Windows Server 2016 and Hyper-V Server 2016 reach end of support on 12 January 2027 under the Fixed Lifecycle Policy (Microsoft Learn, "Ending Support in 2027"); flag any on-site server or virtual host still running them, as this falls within 12 months.

## 7. Common mistakes

1. Monitoring the modem's address for failover (Netgate names it as one of the most common mistakes); also using the same anycast address (8.8.8.8) as the monitor on both WANs (bigiron.cc, secondary).\[10\]\[23\]
2. Testing failover by unplugging the Ethernet between modem and firewall instead of the street-side cable — this tests the port, not the provider.\[10\]
3. Assuming a Starlink business "public IP" is static; Starlink says truly static IPs are not available, and relocation or software updates may change it.\[9\]
4. AI assistants commonly state that Teams Phone keeps working offline; it does only with Direct Routing plus an SBA, on physical desktop clients and Teams Phones, and without 911 location.\[8\]
5. Testing 911 by dialing 911. Use 933 on Teams with security-desk alerting suppressed for that number, or arrange a test window with the PSAP.\[8\]
6. Stating that Kari's Law applies to every multi-line system since 2020; it applies to systems first sold, leased or installed after 16 February 2020, and notification is required only where configurable without hardware or software improvement.\[5\]\[7\]
7. Sizing a UPS on VA or nameplate power rather than measured watts, and buying runtime for the servers while leaving the ONT, firewall and PoE switch unprotected.
8. Assuming network switches need a double-conversion UPS because of transfer time; Schneider WP79 shows IT power supplies ride through at least 10 ms.\[12\]
9. Expecting a UPS to fix welder harmonics or grounding problems on the building wiring; it protects only its own outlets.
10. Treating the Microsoft 365 SLA as compensation; credits apply only to the affected service, "not the customer's entire plan" (Microsoft Partner Center guidance), and are capped at one month's fee for that service (secondary).
11. Assuming a single copper line still satisfies a fire inspector; NFPA 72 requires a second, different path for a single-line dialer (secondary).\[53\]\[63\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| eCFR 47 CFR Part 9 Subpart F | US government work, public domain | Yes, full sentences | Yes | n/a | "47 CFR 9.16, eCFR, current as of 21 Oct 2026" |
| FCC MLTS page (fcc.gov) | US government work, public domain | Yes | Yes | n/a | "FCC, Multi-line Telephone Systems" |
| Federal Register 2026-07622 and 2026-20192 | US government work, public domain | Yes | Yes | n/a | "FCC 26-19, 91 FR 20913" |
| Starlink Help Center | Proprietary (SpaceX) | Under 15 words, one quote | Yes | No | "Starlink Help Center, What IP address does Starlink provide?" |
| T-Mobile, AT&T, Verizon business pages | Proprietary | Under 15 words, one quote each | Yes | No | Carrier name, page title, date read |
| Netgate pfSense documentation | not found (treat as all rights reserved) | Under 15 words | Yes | No | "Netgate, pfSense Documentation" |
| dpinger (GitHub) | not found this run | Under 15 words | Yes | Not until license checked | — |
| Microsoft Learn (Teams docs) | Believed CC BY 4.0 for docs content via MicrosoftDocs repositories; not verified this run | Under 15 words until verified | Yes | Code samples typically MIT; verify | "Microsoft Learn, [article title]" |
| Schneider Electric White Paper 79 | © Schneider Electric | Under 15 words | Yes | No | "Schneider Electric, White Paper 79 Rev 1" |
| CEATI/BC Hydro Power Quality Reference Guide | "© 2007 CEA Technologies Inc. (CEATI) All rights reserved."\[13\] | Under 15 words | Yes | No | "CEATI, Power Quality Reference Guide (via BC Hydro)" |
| Eaton product pages and release notes | Proprietary | Under 15 words | Yes | No | "Eaton, Intelligent Power Manager" |
| se.com (APC PowerChute) | Proprietary | Under 15 words | Yes | No | "Schneider Electric, PowerChute" |
| Uptime Institute 2026 outage analysis | © 2026 Uptime Institute, all rights reserved | Under 15 words | Yes | No | "Uptime Institute, Annual Outage Analysis 2026" |
| AEC UPS blog | Proprietary | Under 15 words | Yes | No | "AEC, How long do UPS batteries last?" |
| CISA (CPG 2.0 bulletin) | US government work, public domain | Yes | Yes | n/a | "CISA, CPG 2.0" |
| CIS Controls v8.1 | Believed CC BY-NC-ND 4.0; not verified this run | Short quotes only | Yes | No derivatives under ND | "Center for Internet Security, CIS Controls v8.1" |
| Secondary blogs (dishycentral, starsurf, callatta, telnyx, firealarm.com, tssusa, bigiron, softwsp) | Proprietary | Under 15 words | Yes, labelled secondary | No | Site name and date read |
| NFPA 72, ASME A17.1, IEEE 519, IEC 62040-3 | Standards; not quoted | No | Describe via others only | No | Name the standard only |

## 9. Not found, contested, not covered

**Not found**
- Whether default cellular business internet addresses from T-Mobile, Verizon and AT&T are CGNAT (shared): not stated on pages read.
- A source for two wired carriers sharing poles or conduit (C4).
- Prices for business cable, fiber and fixed wireless in a given market.
- Published rates of untested failover failure; error rates for paper re-entry.
- A sourced generator payback method for small manufacturers.
- Number porting, fax replacement and hosted-VoIP outage behaviour.
- Cloud ERP SLA terms.
- Whether a "substantial upgrade" brings a pre-2020 phone system under Kari's Law (open DA 20-431).
- Windows Server end-of-support for on-site servers: Windows Server 2016 and Hyper-V Server 2016 end support on 12 January 2027 (Microsoft Learn, "Ending Support in 2027"); other versions were not checked this run.
- NIST CSF 2.0 release date: resolved by enrichment — published 26 February 2024 as NIST CSWP 29 (csrc.nist.gov, Document History "02/26/24: CSWP 29 (Final)").
- Install commands for Eaton IPM and PowerChute.

**Contested**
- Lithium UPS battery life: 8–10 years (several UPS vendors and integrators, excerpts), 12–15 years for AEC's LUMINA LiFePO4 (AEC blog, excerpt), "up to 8 years" for AEC's IST8 (AEC blog, excerpt).\[14\]\[16\]\[25\] Use the specific UPS maker's datasheet.
- PowerChute Network Shutdown 5.2 release date: se.com release notes dated 12 May 2025 (excerpt) versus an itbusinesstoday.com article dated 5 May 2026 describing it as newly released (secondary).\[59\]\[60\]
- Starlink Global Business 50 GB price: $250 (October 2026) versus $300 (from 1 December 2026), per secondary trackers.\[64\]

**Not covered (depth over breadth)**
- Status pages versus user experience (Standard 7), offline drawing access tools.
- Questionnaire forms (SIG, CAIQ, CMMC-related), and costs of wrong answers (Standard 9).
- Energy Star UPS efficiency criteria and IEEE/NEMA free pages on power quality.

## Sources

1. [FCC Adopts Network and Services Modernization Order Streamlining POTS Replacement Rules](https://rcntechnologies.com/fcc-network-services-modernization-order-pots-replacement-rules/)
2. <https://public-inspection.federalregister.gov/2026-20192.pdf>
3. [Reducing Barriers to Network Improvements and Service Changes](https://www.federalregister.gov/documents/2026/04/20/2026-07622/reducing-barriers-to-network-improvements-and-service-changes)
4. [FCC Votes to Streamline Copper Retirement Rules: What This Means for Your Organization](https://rcntechnologies.com/fcc-votes-eliminate-copper-retirement-protections/)
5. <https://www.fcc.gov/mlts-911-requirements>
6. [47 CFR 9.16 - General obligations—direct 911 dialing, notification, and dispatchable location.](https://www.customsmobile.com/regulations/expand/title47_chapterI_part9_subpartF_section9.16)
7. [47 CFR Part 9 Subpart F -- Multi-Line Telephone Systems](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-9/subpart-F)
8. Microsoft Learn
9. [What IP address does Starlink provide? - Starlink Help Center](https://starlink.com/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4)
10. [Verifying Functionality](https://docs.netgate.com/pfsense/en/latest/multiwan/test.html)
11. [pfSense Multi-WAN and Dual WAN: Failover vs Load Balancing](https://pfsenselab.com/posts/pfsense-multi-wan-failover-load-balancing/)
12. <https://download.schneider-electric.com/files?p_Doc_Ref=SPD_JSII-5YQSBR_EN>
13. [POWER QUALITY Energy Effi ciency Reference VOLTAGE SAG CURRENT SWELL](https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/power-smart/business/programs/power-quality-reference-guide.pdf)
14. [How long do UPS batteries last? VRLA and lithium](https://www.aecups.com/us/blog/ups-battery-life/)
15. [When to Replace UPS Batteries - GreenlightUPS](https://greenlightups.com/blog/ups-battery-replacement-guide/)
16. [UPS Battery Maintenance: A Practical Checklist for Facility Managers](https://www.verhi.com/ups-battery-maintenance-checklist/)
17. [© COPYRIGHT 2026 UPTIME INSTITUTE. ALL RIGHTS RESERVED](https://uptimeinstitute.com/uptime_assets/77b8c7102ab6f9c3bda4127d0a7d2ea67f62ba6b40d1778987a8358e08b79673-annual-data-center-outages-analysis-2026.pdf)
18. [Uptime Announces Annual Outage Analysis Report 2026 - Uptime Institute](https://uptimeinstitute.com/about-ui/press-releases/uptime-announces-annual-outage-analysis-report-2026)
19. [5G Business Internet | T-Mobile for Business](https://www.t-mobile.com/business/business-internet?cmpid=TFB_SM_U_DYNSGNLELV_41456DNK6864070981926&_branch_match_id=1639082448484802369)
20. [Business Fixed Wireless Internet | AT&T Internet Air for Business](https://www.business.att.com/products/wireless-internet.html?wtExtndSource=T107112024&LNS=EM_NT_WBB_VTSRBAIAO_0724&LinkID=banner)
21. [Starlink Business Plan (Dec 2026): New Names & Prices](https://www.starsurf.com/starlink-business-plan/)
22. [Gateway Settings](https://docs.netgate.com/pfsense/en/latest/routing/gateway-configure.html)
23. [Dual-WAN Failover on pfSense, OPNsense, and Linux - Big Iron](https://www.bigiron.cc/guides/dual-wan-failover-on-pfsense-opnsense-and-linux)
24. [Technical Comparison of On-line vs. Line-interactive UPS designs Revision 1](http://media.zones.com/images/pdf/White_paper_APC_Technical_Comparison.pdf)
25. [UPS batteries: VRLA vs lithium and how to choose](https://www.aecups.com/en/blog/ups-batteries-vrla-vs-lithium/)
26. [Federal Register, Volume 91 Issue 75 (Monday, April 20, 2026)](https://downloads.regulations.gov/FCC-2026-1487-0001/content.html)
27. [Your Fire Alarm Phone Line Is Going Away: POTS Line Replacement for Treasure Coast Buildings](https://www.grouponesafetyandsecurity.com/pots-line-replacement-fire-alarm/)
28. [Starlink Business Plans 2026: Prices, Priority Data & SLA](https://dishycentral.com/starlink-business-plans)
29. [Backup and Flexible Use Internet Solutions](https://verizon.com/business/en-gb/products/networks/connectivity/backup-internet-failover-solutions)
30. [Business Internet Services: Plans for Small Business & Enterprise](https://www.verizon.com/business/products/internet/)
31. [Microsoft Teams Phone Pricing Explained (2026)](https://guides.callatta.com/comparisons/microsoft-teams-phone-pricing)
32. [Annual outage analysis 2026](https://intelligence.uptimeinstitute.com/resource/annual-outage-analysis-2026)
33. [Intelligent Power Manager Software (IPM)](https://www.eaton.com/za/en-gb/catalog/backup-power-ups-surge-it-power-distribution/eaton-intelligent-power-manager-.html)
34. [PowerChute Serial Shutdown Windows for Back-UPS, Smart-UPS, and Easy UPS Online (x64)](https://www.se.com/us/en/download/document/SPD-PCSS_WIN_EN/)
35. [Starlink for Business: 2026 Plans, Prices & Rental Options](https://www.starsurf.com/starlink-for-business/)
36. [Starlink business plans & pricing (2026): what it costs to run and install.](https://www.signalreliant.com/guides/starlink-business-cost)
37. [Starlink Business Internet Service Review 2026](https://www.compareinternet.com/business-internet/reviews/starlink/)
38. [Starlink Business: Plans & Cost (2026) - Budget Seniors](https://www.budgetseniors.com/starlink/starlink-business-plans/)
39. [T-Mobile Enhances Home and Small Business Internet Backup Plans with More Data to Help ISP Customers Stay Connected During Outages - T-Mobile Newsroom](https://www.t-mobile.com/news/network/t-mobile-enhances-home-and-small-business-internet-backup-plans-with-more-data)
40. [AT&T Internet Air® for Business Professional Installation Services Attachment](https://www.business.att.com/content/dam/businesscenter/pdf/legal/att-business-aia-b-pro-install.pdf)
41. [LTE Business Internet Plans and Services](https://www.verizon.com/business/en-nl/products/networks/connectivity/lte-business-internet/)
42. [4G Lte 5G](https://www.verizon.com/business/answers/4g-lte-5g/)
43. [LTE Business Internet Plans and Services | 4G LTE Network](https://www.verizon.com/business/products/internet/lte/)
44. [Eaton Intelligent Power Manager Editions 2.8.4 - Release note (January 2026)](https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/power-management-software-connectivity/eaton-intelligent-power-manager/ipm-version-2/eaton-ipm-release-notes-version-2.txt)
45. [Intelligent Power Manager (IPM)](https://www.eaton.com/my/en-us/catalog/backup-power-ups-surge-it-power-distribution/eaton-intelligent-power-manager.html)
46. [PowerChute Network Shutdown v5.2 - Release Notes](https://www.se.com/us/en/download/document/SPD_PMAR-9HBKLB_EN/)
47. [Power Quality and Energy Efficiency for Power Measurements Precision Making |](https://cdn.tmi.yokogawa.com/2/8837/files/WP-T-20201112-01%20Power%20Quality%20and%20Energy%20Efficiency%20for%20Power%20Measurements%20White%20Paper.pdf)
48. [Microsoft Teams Phone for Small Business: Licensing FAQ](https://www.netsysgroup.com/blog/microsoft-teams-phone-small-business-faq)
49. [Microsoft Teams Phone Resource Accounts and Pricing](https://intuityuc.com/feeds/blog/microsoft-teams-phone-resource-account)
50. [FCC Copper Retirement Compliance Guide](https://dataremote.com/blog/fcc-2025-copper-retirement-what-businesses-must-do)
51. [FCC Clearing the Way for Faster Network Upgrades](https://docs.fcc.gov/public/attachments/DOC-413200A1.txt)
52. [FCC Loosens Copper Retirement Rules](https://broadbandbreakfast.com/fcc-loosens-copper-retirement-rules/)
53. [PSTN Replacement: Options for POTS and PRI Lines](https://telnyx.com/sip-trunks/replace-pstn)
54. [Why a POTS Fire Alarm Communicator Replacement Is Required](https://firealarm.com/pots-fire-alarm-communicator-replacement/)
55. [POTS Line Replacement for Fire Alarms After the Copper Sunset](https://tssusa.net/blog/what-is-a-pots-line/)
56. [Microsoft 365 SLA Credits: How To Claim Them After An Outage](https://reverbico.com/blog/microsoft-365-sla-credits-how-to-claim/)
57. [CIS Controls v8.1: 18 Controls, IGs and What Changed](https://enactia.com/cis-controls-v8/)
58. [CISA CPGs Compliance Guide](https://breachcraft.io/compliance/cisa-cpgs/)
59. [PowerChute Network Shutdown v5.2 - Release Notes](https://www.se.com/ie/en/download/document/SPD_PMAR-9HBKLB_EN/)
60. [Schneider Electric Unveils PowerChute v5.2 Software](https://itbusinesstoday.com/iot/schneider-electric-unveils-powerchute-v5-2-software/)
61. [GitHub - pfsense/dpinger · GitHub](https://github.com/pfsense/dpinger)
62. [Eaton Intelligent Power Manager (IPM)](https://www.eaton.com/jp/ja-jp/catalog/backup-power-ups-surge-it-power-distribution/eaton-intelligent-power-manager-.resources.html)
63. [Fire Alarm POTS Replacement: What NFPA 72 Actually Requires (2026)](https://www.quickvoipquotes.com/guides/fire-alarm-pots-replacement)
64. [Starlink Plans 2026: Prices, Data Limits, Which to Get](https://trendytechtribe.com/tech/starlink-plans)
