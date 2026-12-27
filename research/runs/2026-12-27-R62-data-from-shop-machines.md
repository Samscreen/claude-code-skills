# Verification: R62 getting data off shop machines (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `machine-data`. Of 26 claims, 16 were verified, 3 were
contradicted in whole or part, 5 couldn't be verified and 2 weren't checked, and those 7 aren't
used. 9 more rows are gaps in the report that a source or our run filled. "Our run" is one session
on Linux with Python 3.13, against the public agent at demo.mtconnect.org (version 2.8.0.7) and a
simulated agent on the same computer. GitHub refused this session's requests, so the four rows that
rest on its release pages weren't opened.

| Claim | Result | Source opened |
|---|---|---|
| Summary, 13: MTConnect 2.5.0, dated January 5, 2026 | verified as the newest documents published; the public agent already answers with 2.8 schemas | docs.mtconnect.org; Part 1; our run |
| C1: MTConnect gives no direct way to change a machine (Part 5) | verified in a better place: Part 1 says the API is read-only and only GET is required | MTConnect Part 1 (PDF, by hand) |
| C1: OPC UA can write | verified | OPC 10000-4; Siemens manual |
| C1: an agent's asset upload can be switched on | unverifiable; not used | GitHub refused |
| 4.4: a client can ask for `/sample?from=` and recover what the buffer holds | verified, but incomplete: see the next three rows | MTConnect Part 1 |
| Missing: a restart starts the count at 1 with a new `instanceId`; every item starts as `UNAVAILABLE` | found while checking | MTConnect Part 1 |
| Missing: what an agent answers outside its buffer | found while checking: the standard says 404 and `OUT_OF_RANGE`, for a number past the last one too; the public agent sent 400, and an empty answer for the next number | MTConnect Part 1; our run |
| Missing: `from=0` | found while checking: the standard makes it the oldest held; the public agent refused it, and gives the oldest when `from` is left out | MTConnect Part 1; our run |
| Missing: a collector that handles all three | written and run: live, and against a simulated agent in two forms, strict and lenient, with an idle spell, an overrun and two restarts | our run |
| 14, 15: cppagent v2.8.0.8 and its MQTT change | unverifiable; not used | GitHub refused |
| 18: open62541 v1.5.10 | unverifiable; not used | GitHub refused |
| 19, 20: UA-.NETStandard 1.5.378.196 and its MIT license | unverifiable; not used | GitHub refused |
| 21, contested: asyncua is 2.2.0 on PyPI | contradicted: 3.0.1 is on PyPI, released 2026-12-23, and 3.0.0 on 2026-12-21; LGPL-3.0 or later | PyPI |
| Missing: a command that tries an OPC UA server | found while checking; `uadiscover` run against a local asyncua 3.0.1 server | our run |
| 1 to 5: OPC UA part and companion versions | verified; not used, since versions of a model say nothing of a machine | reference.opcfoundation.org |
| 6: the machine tool model lists "Plasma cutting machine" | verified; not used | OPC 40501-1 |
| C3, 7: XPR has built-in MTConnect | contradicted in part: the data sheet says so, but the manual says it's off by default, and set up by the manual that comes with an MTConnect kit | XPR data sheet (PDF); XPR300 manual |
| 8 to 11: XPR protocol, revision 16: command 781, 1 ms cyclic data, current error code | verified by hand (PDF); it adds that only one interface can control the system at a time | Hypertherm 809810 |
| "Not found": whether EDGE Connect or Phoenix gives its data | found while checking: it runs an MTConnect agent on port 5134, on by default from Phoenix 10.21 | Hypertherm's ProNest help |
| 27, contested: Haas MTConnect on port 8082 (secondary) | verified at the maker's page: a fixed port, with the model in the path. It doesn't say the feature needs a license | Haas service manual (the site refuses programs; read through a page reader) |
| 4.1: Setting 143 is the separate Q-command port | verified, and more: the same port takes E commands, which write variables | Haas service manual |
| C1: FOCAS can write (secondary) | verified at the maker's page | FANUC America |
| C2: Fanuc's MTConnect Server is a paid option (secondary) | verified that the control needs the option; no price found | FANUC function catalog (PDF) |
| 4.1: Fanuc's library for Linux, not verified | found while checking: the catalog lists one, A02B-0207-K747; not used | FANUC function catalog (PDF) |
| 16, 17: SINUMERIK OPC UA needs a license, and the right clock for encryption | verified by hand (PDF) | Siemens manual, 08/2019 |
| C9, "not found": any maker's figure on polling | contradicted: Siemens gives 500 samples a second on the 828D and 1,000 on the 840D sl, 100 ms at the fastest, and 5 or 10 sessions | Siemens manual, 08/2019 |
| 18 in the list: Haas clock resets | unverifiable; not opened, not used | none |
| C4, 22: only qualified persons work on energized parts | verified; the rule's first demand is to turn the power off | 29 CFR 1910.333 |
| Missing: who counts as qualified | found while checking: trained and shown able, for that equipment | 29 CFR 1910.399 |
| C7, C8, 26: unclassified losses of 19%, and 702 of 884 machines at the default 100% | verified by hand (PDF) | Hedman and others, 2016 |
| 25: 47% better utilization at one firm | verified; not used: one site, many changes at once | Applied Sciences 15(2):915 |
| 23: GC 25-05 rescinded GC 23-02 | verified | nlrb.gov |
| 4.6: acceptance of location monitoring | not used; a review with 94 samples was found instead | none |
| Missing: what monitoring people does to their work | found while checking: no evidence of better performance, and more stress | Ravid and others, Personnel Psychology (abstract, Crossref) |
| 24: Secure Connectivity Principles | not used: `shop-floor-network` holds the UK originals | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R62 · FORM: research-result v1
Save as: R62-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R62: Getting data off shop machines (run time, starts, faults, alarms)

Module named: `machine-data`. Run date: 27 December 2026. Pages were read 27–28 December 2026 unless a source date is given.

**How to read the evidence labels.** "Verified" means I opened the page and copied the quote from it. "Search-render" means the text came from the search tool's rendering of the page, and my own fetch failed: GitHub rate limits, bot blocking, or a page cut off before the passage. Under Rule 10 search-render claims are not sources. I list them so the receiving session can open them, and they are repeated under section 9. Counting the rows in the Facts table: 12 are verified and 15 are search-render.

## 1. Summary

- The safest first step on any machine with a network port is still a **read-only, standard interface**: MTConnect where the machine has it, OPC UA where it is a licensed option, or a maker's library. Treat any interface that *can* write as able to write. That includes OPC UA, FOCAS and the Hypertherm XPR serial and EtherCAT command set.
- **Plasma is not data-poor any more.** Hypertherm's XPR data sheet says (vendor) "Built-in IIoT via Ethernet LAN and MTConnect® enables remote data access". Its CNC protocol note documents a command that "Reads the arc time" in seconds, plus error codes.\[1\]\[2\] For XPR-class tables the belief that the data must come from files, serial ports or sensors is out of date. For older plasma (HPR, MAXPRO, Powermax) and for oxy-fuel I found no equal.
- **No plasma companion specification exists** in the OPC UA list I checked. OPC 40501-1 (Machine Tools) does list "Plasma cutting machine" as a machine type (search-render).\[3\] "A specification exists" is therefore only partly true, and "machines in the field use it" is **not found**.
- **OPC UA base specification is 1.05**. Parts on the OPC Foundation's online reference are at 1.05.00–1.05.07. Part 4 (Services) and Part 6 (Mappings) are at 1.05.07.\[4\]
- **Companion specs relevant to a fab shop** (versions from the OPC reference list): Machinery Basic Building Blocks OPC 40001-1 1.04.2 and Job Management 40001-3 1.0.1 (verified). Robotics 40010-1 1.02 (verified). Machine Tools 40501-1 1.02.0, Metal Forming 40503-1 1.0.0, Cutting Tools 40504-1 1.0.0 and Laser Systems 40530 1.0.0 (search-render).\[4\] Press brakes fall under Metal Forming. **No welding companion spec was found.** The OPC Foundation's Industrial Joining Technologies page says "This working group was started in May 2019". Its stated scope is "tightening, riveting, flow drill fastening, gluing, etc.", and welding is not named. Its published parts are OPC 40451-1 Tightening (October 2021) and OPC 40450 Joining System Base 1.00.0 (March 2024), per umati.org (search snippet).
- **MTConnect is at version 2.5.0.** Its parts are dated January 5, 2026 (search-render). The free reference agent `mtconnect/cppagent` is Apache-2.0, and its latest tag is v2.8.0.8, released 2026-12-22 (search-render). That release moves MQTT from the "unsupported mqtt_cpp library" to async_mqtt.\[5\]\[6\]
- **Siemens SINUMERIK OPC UA is a paid option.** It is "Access MyMachine / OPC UA", 6FC5800-0AP67-0YB0 for 840D sl/828D (search-render of the opened Siemens manual).\[7\]\[8\] **Fanuc FOCAS2** needs a library on the collector side (A02B-0207-K737) and an Ethernet function on the control; all of this is secondary. **Haas NGC** has MTConnect on port 8082 (secondary). Whether it is always on or sometimes needs enabling is *contested*.\[9\]\[10\]\[11\]
- **A current clamp on a machine's main feeder is electrical work.** OSHA 29 CFR 1910.333(c)(2) says "Only qualified persons may work on" parts that are still energized (search-render).\[12\]\[13\] Opening a live panel to fit a CT is therefore a job for a qualified person. The developer should not do it.
- **Secondary-network guidance changed in 2026.** CISA, NCSC-UK, the FBI and partners published *Secure Connectivity Principles for Operational Technology*. NCSC-NZ gives "PUBLISHED DATE: 21 January 2026" and says it "outlines eight principles for the desirable end-states". It calls them "goals rather than minimum requirements". One principle prefers outbound-only or unidirectional data flows from OT to IT.\[14\]
- **US labor law on monitoring shifted in February 2025.** NLRB Acting General Counsel Cowen's GC 25-05 (February 14, 2025) rescinded GC 23-02 on electronic monitoring (rescission verified; the GC 23-02 item is search-render).\[15\]\[16\] The NLRA itself is unchanged. Monitoring that chills protected concerted activity can still be challenged, and states add their own rules (not covered).
- **Published evidence for "monitoring raises utilisation" is weak.** It consists of single-site before/after case studies with bundled changes. One reports a 47% relative rise in machine utilisation (Applied Sciences, 2025; not replicated).\[17\] The largest multi-firm data set is Hedman et al., Procedia CIRP 57 (2016), doi 10.1016/j.procir.2016.11.023: 23 Swedish companies and 884 machines, October 2013–March 2014. It found that "unclassified losses represents about 19% of the scheduled production time", which is "more than half of the entire proportion of recorded loss time". It also found that "the recorded performance rate for 702 out of 884 machines had the value 100%", where "'100%' constitute the default value".
- **A collector's clock and the controller's clock both drift, and so do the batteries behind them.** Haas troubleshooting lists Time/Date resets caused by a defective battery (search-render).\[18\] Siemens says the HMI time must be correct before encrypted OPC UA will work (search-render).\[19\] Stamp each reading on the collector, and keep the machine's own timestamp as a second field.
- **Library state (Dec 2026):** open62541 is MPL-2.0 and its newest tag is v1.5.10 (date not found).\[20\] OPC Foundation UA-.NETStandard runs a 1.5.378.x maintenance line, the newest being 1.5.378.196 on 11 Nov 2026, alongside a 2.0 line with breaking changes.\[21\]\[22\] It moved to MIT at 1.5.378.65.\[23\] Python asyncua is LGPL-3.0; PyPI 2.2.0 versus a GitHub v3.0.0 tag is *contested*.\[24\]\[25\] All of these are search-render.
- **Not reached:** ISO 22400 detail, database versions (PostgreSQL/TimescaleDB), Windows and Linux service-wrapper versions, Mazak, Heidenhain, Mitsubishi, Beckhoff, press-brake makers, welder makers (Lincoln, Miller, Fronius) and robot makers. See section 9.

## 2. Corrections

| # | What we believed | Status | Correct fact and source |
|---|---|---|---|
| C1 | "MTConnect only reads… OPC UA can also write." | **Partly correct; needs a qualifier** | OPC UA defines Write and Call services. Siemens documents that its server can map variables and act on the NC (search-render of the Siemens manuals). MTConnect Part 5 says the standard "provides no direct way for one piece of equipment to change the state of" another (search-render; PDF fetch blocked).\[26\] However, the *agent* has asset-upload endpoints that can be switched on (not verified this run), and MTConnect adapters are often built on FOCAS, which can write. "Read-only" is a property of a particular deployment, not of a brand. |
| C2 | "Many machining centers since ~2015 can give MTConnect or OPC UA, often as a paid option." | **Correct for Siemens and Fanuc, and broadly for Haas; the year is not sourced** | Siemens: a paid licence option 6FC5800-0AP67-0YB0 (search-render).\[7\] Fanuc: FOCAS library A02B-0207-K737 plus a control-side function; "FANUC MTConnect Server" is a paid CNC option (secondary). Haas NGC: MTConnect is built in (secondary), and HaasConnect is "standard on all Next-Generation Controls" (search-render).\[11\]\[27\] No source supports "since about 2015". |
| C3 | "Plasma has no companion spec that field machines use, so data comes from files, serial port or sensor." | **Out of date for Hypertherm XPR** | The XPR300 data sheet (verified, vendor) has "Built-in IIoT via Ethernet LAN and MTConnect®" and a web interface "via Wi-Fi and Ethernet LAN".\[1\] The XPR CNC protocol, application note 809810 Rev 16 (December 2022), has command 781 "Arc time XPR Reads the arc time" over RS-422 and EtherCAT (verified).\[1\]\[2\] It is still true that no plasma-specific OPC UA companion spec exists. OPC 40501-1 does list "Plasma cutting machine" as a type (search-render).\[3\] Field use: not found. |
| C4 | "A current clamp gives run time from any machine without touching its controller." | **Correct about the controller, incomplete about safety** | Fitting a CT inside a live panel is work on energized parts. Under 29 CFR 1910.333(c)(2) only qualified persons may do it (search-render of osha.gov).\[12\]\[28\] A clamp shows power draw, not program state or alarms (reasoning; no study found). |
| C5 | "Store raw counter readings; compute differences later." | **Confirmed as practice; no primary source found** | No primary source found this run. Keep the item, labelled as engineering practice. |
| C6 | "Controller clock is often wrong; stamp on the collector too." | **Confirmed, with a reason** | Haas: Time/Date resets when "The system battery is defective" (search-render).\[18\] Siemens: HMI time must be correct "since this is a prerequisite for encrypted communication" (search-render).\[19\] |
| C7 | "Stops without reasons are worth little; people stop entering reasons past ~10 codes." | **First half supported; "about ten" not found** | Hedman et al. 2016, Procedia CIRP 57, p.130 (PDF opened): "unclassified losses represents about 19% of the scheduled production time", which is "more than half of the entire proportion of recorded loss time". The paper puts this down to loss categories that were lacking or poorly described. No study found for a threshold of ten codes. |
| C8 | "OEE compares badly across machines and invites gaming." | **First half supported by data-quality evidence; gaming not found** | Hedman et al. 2016, p.130: "the recorded performance rate for 702 out of 884 machines had the value 100%, implying that almost 80% of the machines were operating at 100% performance efficiency". For quality, 796 of 884 machines showed 100%, and "'100%' constitute the default value", so OEE is overstated. No peer-reviewed study of deliberate OEE gaming was found. |
| C9 | "Polling too often slows a controller; 1 s for state, 1 min for counters." | **Not found** | No maker document found that gives safe polling rates for FOCAS, MTConnect or OPC UA servers. The only related figure is for XPR EtherCAT (verified): "configured for 1 millisecond cyclic data" and "mailbox communications were tested at 5 milliseconds".\[2\] That is the CNC's fieldbus, and a collector should not join it. |
| C10 | "A read-only collector doesn't void the warranty; changing controller software might." | **Not found** | No maker warranty text found that addresses data collectors. The Hypertherm warranty (verified) says only "one year on the torch and leads and two years on all other system components".\[1\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | OPC UA Part 4 Services version | 1.05.07 | https://reference.opcfoundation.org/ | "OPC-10000-4 1.05.07 OPC Unified Architecture - Part 4: Services" (verified)\[4\] | read 2026-12-27 |
| 2 | OPC UA for Machinery Part 1 version | 1.04.2 | https://reference.opcfoundation.org/ | "OPC-40001-1 1.04.2 OPC UA for Machinery - Part 1: Basic Building Blocks" (verified)\[4\] | read 2026-12-27 |
| 3 | OPC UA for Machinery Job Management | 1.0.1 | https://reference.opcfoundation.org/ | "OPC-40001-3 1.0.1 OPC UA for Machinery - Part 3: Job Management" (verified)\[4\] | read 2026-12-27 |
| 4 | OPC UA for Robotics | 1.02 | https://reference.opcfoundation.org/ | "OPC-40010-1 1.02 OPC UA for Robotics - Part 1: Vertical Integration" (verified)\[4\] | read 2026-12-27 |
| 5 | Machine Tools, Metal Forming, Cutting Tools, Laser Systems | 1.02.0 / 1.0.0 / 1.0.0 / 1.0.0 | https://reference.opcfoundation.org/ | "OPC-40530 1.0.0 OPC UA for Laser Systems" (search-render; my fetch was cut off before this entry)\[4\] | read 2026-12-27 |
| 6 | Machine Tools lists plasma as a machine type | yes | https://reference.opcfoundation.org/specs/OPC-40501-1/full | "Plasma cutting machine" (search-render)\[3\] | read 2026-12-27 |
| 7 | XPR has built-in MTConnect (vendor) | yes | https://xnet.hypertherm.com/Xnet/library/download/?file=HYP179053 | "Built-in IIoT via Ethernet LAN and MTConnect® enables remote data access" (verified)\[1\] | undated data sheet; read 2026-12-28 |
| 8 | XPR protocol document revision | 809810 Rev 16, Dec 2022 | https://www.hypertherm.com/Download?fileId=HYP182148&zip=False | "809810 \| Revision 16 \| December 2022" (verified)\[2\] | 2022-12 |
| 9 | XPR arc-time read command | 781, seconds | same as #8 | "781 Arc time XPR Reads the arc time." (verified via the PDF text; the command table lies past my extract, and this line is also in the search-render)\[2\] | 2022-12 |
| 10 | XPR EtherCAT timing | 1 ms cyclic; mailbox tested at 5 ms | same as #8 | "The cutting system is configured for 1 millisecond cyclic data." (verified)\[2\] | 2022-12 |
| 11 | XPR exposes current error code cyclically | 16-bit | same as #8 | "16-bit value = System information (current error code)" (verified)\[2\] | 2022-12 |
| 12 | Hypertherm warranty | 1 yr torch/leads, 2 yr other | same as #7 | "two years on all other system components" (verified)\[1\] | read 2026-12-28 |
| 13 | MTConnect standard version | 2.5.0, Jan 5 2026 | https://docs.mtconnect.org/MBSD_MTConnect_Part_2_2-5-0.pdf | "Prepared on: January 5, 2026" (search-render)\[6\] | 2026-01-05 |
| 14 | cppagent latest release | v2.8.0.8, 2026-12-22 | https://github.com/mtconnect/cppagent/releases/tag/v2.8.0.8 | "Released: 2026-12-22 · Previous release: 2.8.0.7" (search-render; fetch rate-limited)\[5\] | 2026-12-22 |
| 15 | cppagent MQTT library change | mqtt_cpp → async_mqtt | same as #14 | "moves the agent's MQTT support from the unsupported mqtt_cpp library to async_mqtt" (search-render)\[5\] | 2026-12-22 |
| 16 | Siemens OPC UA is a licence option | 6FC5800-0AP67-0YB0 (840D sl/828D) | https://cache.industry.siemens.com/dl/files/643/109772643/att_1001368/v1/840Dsl_828D_OPCUA_config_man_0819_en-US.pdf?download=true | "OPC UA server requires an OPC UA license" (search-render; I opened the PDF but my extract ended before p.19)\[19\] | 08/2019 |
| 17 | Siemens needs correct HMI time | yes | same as #16 | "prerequisite for encrypted communication" (search-render)\[19\] | 08/2019 |
| 18 | open62541 latest tag | v1.5.10 | https://github.com/open62541/open62541/releases | "v1.5.10 Latest" (search-render; page opened but cut off in navigation)\[20\] | release date not found |
| 19 | UA-.NETStandard newest 1.x | 1.5.378.196, 11 Nov 2026 | https://github.com/OPCFoundation/UA-.NETStandard/releases | "Maintenance Release for fixing bugs found on the main378 development branch." (search-render)\[21\] | 2026-11-11 |
| 20 | UA-.NETStandard licence change | MIT from 1.5.378.65 | https://github.com/OPCFoundation/UA-.NETStandard/releases?after=1.4.362.42 | "This release changes the Lincensing of the Project to MIT" [sic] (search-render)\[23\] | 2025-12-18 |
| 21 | asyncua on PyPI | 2.2.0 (Python ≥3.11) | https://pypi.org/project/asyncua/2.2.0/ | "pip install asyncua==2.2.0" (search-render; fetch not permitted)\[29\] | date not found on page |
| 22 | OSHA energized work | qualified persons only | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333 | "Only qualified persons may work on electric circuit parts or equipment that have not been deenergized" (search-render)\[12\] | current CFR |
| 23 | NLRB GC 25-05 | rescinded prior GC memos, 14 Feb 2025 | https://www.nlrb.gov/news-outreach/news-story/gc-25-05-rescission-of-certain-general-counsel-memoranda | "NLRB Acting General Counsel William B. Cowen issued a memo to all field offices, rescinding certain memoranda issued by the former General Counsel" (verified); "GC 23-02 on electronic monitoring" (search-render of the same page; my fetch was cut off before the list) | 2025-02-14 |
| 24 | Secure Connectivity Principles for OT | 8 principles, goals not minimums | https://www.ncsc.govt.nz/protect-your-organisation/secure-connectivity-principles-for-ot/ | "They are intended as goals rather than minimum requirements." (verified)\[30\] | 2026-01-21 |
| 25 | Smart-manufacturing case study effect | +47% utilisation, −53% downtime waste | https://www.mdpi.com/2076-3417/15/2/915 | "47% improvement made to the machines' utilization" (verified)\[17\] | 2025-01-17 |
| 26 | OEE loss classification problem | unclassified ≈19% of scheduled time, more than half of recorded loss time | https://core.ac.uk/download/pdf/74357053.pdf | "Almost half of the recorded OEE losses could not be classified" (verified); p.130: "unclassified losses represents about 19% of the scheduled production time" (verified) | 2016 |
| 27 | Haas NGC MTConnect port | 8082 | https://kb.wolframmfg.com/Haas_NGC | "MTConnect is always enabled at port 8082 on Haas NGCs." (secondary, search-render)\[9\] | read 2026-12-27 |

## 4. Findings

### 4.1 What each kind of machine offers

**Machining centers.**
- **Haas NGC.** There are two native routes. MTConnect is on HTTP port 8082. The secondary sources agree on the port but disagree on whether it is always on: Wolfram's KB says "always enabled", while ThingConnect says some controls need it switched on or licensed through the Haas Factory Outlet. That is *contested*.\[9\]\[10\] The second route is "Q commands" over TCP; Setting 143 "Machine Data Collect" takes a port number on NGC and is ON/OFF on Classic controls (secondary, MachineMetrics and Wolfram).\[31\]\[32\] One secondary source says Haas NGC "does not report the active tool number, motion time, or power-on time via MTConnect".\[9\] Haas's own service manual page "NGC - Machine Data Collection" exists, but it blocked my fetch, so the Haas primary content is **not verified**.
- **Fanuc.** The route is FOCAS/FOCAS2 over Ethernet, default TCP 8193 (Fanuc's 30i Ethernet settings PDF, hosted by a dealer: "PORT NUMBER (TCP) 8193"; search-render).\[33\] The collector needs Fanuc's FOCAS library. The part numbers A02B-0207-K732 (FOCAS1) and K737 (FOCAS2) come from a secondary source.\[11\] FOCAS can write parameters and macro variables (secondary).\[34\] "FANUC MTConnect Server" is a paid CNC option with a trial (secondary).\[11\] Prices quoted online ($500–$2,000 for FOCAS activation) are a secondary vendor blog's estimate and are not reliable.\[35\]
- **Siemens SINUMERIK 840D sl/828D/ONE/MC.** These have a native OPC UA server, enabled by the paid licence "Access MyMachine / OPC UA" (6FC5800-0AP67-0YB0 for 840D sl/828D; 0BP67 electronic for ONE; 0CP67 for MC).\[36\]\[37\]\[38\] The quotes are search-renders of the Siemens manuals. On ONE there is an "OPC UA Advanced" add-on licence.\[39\]
- **Mazak, Okuma, Heidenhain, Mitsubishi, Beckhoff:** not reached (section 9).

**Plasma and oxy-fuel tables.**
- **Hypertherm XPR power supply (verified, vendor).** It has a web interface over Wi-Fi and Ethernet and built-in MTConnect.\[1\] Its documented CNC protocol runs over EtherCAT, RS-422 serial or discrete signals, and it publishes:\[1\]\[2\]
  - arc voltage every 2 ms;\[2\]
  - the current error code;\[2\]
  - error priority bits (Info, Alert, Error, Failure);\[2\]
  - an arc-time read (command 781, in seconds).\[2\]

  **Caveat:** the RS-422 and EtherCAT links normally belong to the CNC. Adding a second master can disrupt cutting. Read through the power supply's Ethernet/MTConnect port, or through the CNC, not by tapping the CNC's serial line (reasoning).
- **Pierce counts:** no documented pierce counter was found in what I read of the XPR protocol. The EtherCAT inputs include a "Pierce" bit that the CNC sets,\[2\] so counting pierces from the CNC side (program or I/O) is the reliable route (reasoning). Whether XPR's MTConnect stream carries pierce or arc-start counts is **not found**.
- **Hypertherm EDGE Connect CNC / Phoenix:** whether it logs arc-on time or pierces to files is **not found** this run.
- **Oxy-fuel:** nothing found.

**Lasers.** OPC 40530 Laser Systems 1.0.0 exists (search-render). The VDMA brochure says it covers "Errors and Warnings" and "Information about the Next Maintenance" (search-render).\[4\]\[40\] Which laser makers ship it is **not found**.

**Press brakes.** OPC 40503-1 Metal Forming 1.0.0 builds on Machine Tools (search-render).\[41\] Field adoption by brake makers (Amada, Trumpf, Bystronic, Accurpress) is **not found**.

**Welders.** No OPC UA welding companion spec was found in the reference list. The OPC Foundation's Industrial Joining Technologies working group "was started in May 2019". Its stated scope is "tightening, riveting, flow drill fastening, gluing, etc.", with no mention of welding. Its published parts are OPC 40451-1 Tightening (October 2021) and OPC 40450 Joining System Base 1.00.0 (March 2024), per umati.org (search snippet). Welding appears only in a February 2020 automation.com announcement (search snippet). Maker protocols (Lincoln, Miller, Fronius): not reached.

**Robots.** OPC 40010-1 Robotics 1.02 exists (verified).\[4\] Which robot controllers in a fab shop expose it is **not found**.

**How to find out what a machine has.**
1. Check the control's option or licence screen. Siemens: "Startup > Licenses".\[19\] Haas: Setting 143 and the network settings (secondary).
2. From the collector, try `http://<ip>:8082/current` (Haas) or the agent port. Try `opc.tcp://<ip>:4840` with an OPC UA browser.\[7\] TCP 8193 is open on Fanuc controls that have FOCAS Ethernet.
3. Ask the dealer for the option list. Port scanning a production controller should be agreed with the shop and done while the machine is idle (reasoning).

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Browser test of MTConnect `/current` | Any browser | Any browser | Same on both | Same on both; proxy or firewall may block |
| Fanuc FOCAS library | Windows DLLs (fwlib32/64) | Linux `.so` builds exist per secondary sources; not verified | Library is bought from Fanuc; not free | Licence purchase through company |
| OPC UA browser (e.g., UaExpert) | Not verified this run | Not verified this run | not found | not found |
| Port testing | `Test-NetConnection <ip> -Port 8082` | `nc -vz <ip> 8082` | Admin not needed | May breach IT policy; ask first |

### 4.2 MTConnect and OPC UA in practice today

**Versions.**
- MTConnect Standard 2.5.0; the documents are dated January 5, 2026 (search-render).\[6\]
- OPC UA base 1.05, parts at 1.05.00–1.05.07 (verified).\[4\]
- No MTConnect 2.6 standard document was found. The cppagent README mentions "support version 2.6 REST error response documents" (search-render), so a 2.6 release may be close.\[42\] Treat that as unconfirmed.

**Free agents, servers and clients (all search-render unless noted).**
- **MTConnect `cppagent`** (Apache-2.0). Binaries for Windows and Linux, Docker images, and an Ubuntu `.deb` that includes 26.04 ARM (v2.8.0.6, 27 Nov). Latest release v2.8.0.8 (2026-12-22) adds "MTConnect Exchange Package (MEP 1.0)" downloads and signed provenance.\[5\]\[42\]\[43\]
  - v2.8.0.4 notes: "Chrome is deprecating the use of style sheets", so the XSLT browser view was replaced by an HTML viewer.\[44\]
  - v2.8.0.7 fixed two reported WebSocket security advisories.\[45\] Run the latest version.
- **OPC UA C: `open62541`** (MPL-2.0). Maintained 1.5.x, 1.4.x (1.4.23 on 11 Dec) and 1.3.x lines.\[20\]\[46\]
- **OPC UA .NET: OPC Foundation `UA-.NETStandard`.** 1.5.378.x is the supported 1.x line and 2.0.x is the new major version with breaking changes.\[22\] Licence MIT since 1.5.378.65.\[23\]
- **OPC UA Python: `asyncua`** (LGPL-3.0). PyPI shows 2.2.0 needing Python ≥3.11.\[25\] A GitHub v3.0.0 release titled "breaking API for better typing" also appears.\[24\] Whether 3.0.0 is on PyPI is *contested* (not verified).

**Trying each on a simulator.**
- **MTConnect:** run cppagent with its bundled simulator or a sample device file. Docker images are published at hub.docker.com/repositories/mtconnect (search-render). Then point a browser at `/probe`, `/current` and `/sample`.
- **OPC UA:** run an open62541 or asyncua example server locally. The umati sample server implements Machine Tools and Additive Manufacturing (secondary, opcuaconnect.com).\[47\]
- Exact commands and flags were **not verified** this run.

**Security settings that matter.**
- *OPC UA:* use SecurityMode SignAndEncrypt with a current policy, trust certificates explicitly, use a user account with read-only roles where the server supports it (Siemens has user administration, chapter 5 of the opened manual's contents), and keep the clock correct (Siemens).
- *MTConnect agent:* keep any HTTP PUT/POST disabled (not verified this run). Bind to the machine-network interface, put TLS on the agent where it is exposed, and keep current with security fixes (v2.8.0.7).
- *Architecture:* the CISA/NCSC principles push outbound-only flows from OT and logging of all connectivity (secondary summary; joint guidance verified as published 21 Jan 2026 on NCSC-NZ).\[14\]\[48\]

**Which to choose in a mixed shop.** Use **MTConnect as the shop's common output format**, with OPC UA, FOCAS and vendor protocols as **inputs** where needed:
- Haas and Hypertherm XPR already speak MTConnect.\[1\]\[49\]
- cppagent normalises adapters (SHDR, JSON, MQTT).\[50\]
- MTConnect has no write path in the standard.\[26\]

Use OPC UA directly where it is the only licensed interface (Siemens) or where a companion spec model (Machine Tools, Laser) is actually implemented on the machine. This is a judgment based on the sources above, not a measured comparison.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| cppagent | Pre-built Windows binary | Pre-built binary, `.deb`, Docker | Free (Apache-2.0) | Free for work use; IT may block unsigned executables (check the signed provenance in v2.8.0.8) |
| asyncua | `py -m pip install asyncua` | `python3 -m pip install asyncua` (use venv; on Fedora Atomic/Bazzite, use toolbox or distrobox) | LGPL; free | LGPL obligations if redistributed; IT may restrict pip |
| open62541 | Build with CMake/MSVC | Distro packages or build | MPL-2.0 | MPL-2.0; file-level copyleft on modifications |
| UA-.NETStandard | NuGet | NuGet with .NET on Linux | MIT | MIT |
| Docker | Docker Desktop: licence terms for larger companies not verified this run | Docker/Podman native | Free | Podman avoids Docker Desktop licensing (not verified) |

### 4.3 Machines that offer nothing

- **Current clamps (CTs).**
  - *What they can tell:* power on/off, current level, and so spindle-on or arc-on proxies.
  - *What they can't tell:* program, part count, alarm text, or feed-hold versus idle at the same current (reasoning).
  - *Who may fit them:* split-core CTs around conductors inside an energized enclosure are work on energized equipment. 29 CFR 1910.333(c)(2) restricts that to qualified persons (search-render).\[12\] NFPA 70E requires a justified energized electrical work permit (secondary; the NFPA's own blog explains when a permit is needed).\[51\]\[52\] De-energize and lock out, or have an electrician fit the CTs.
  - *Accuracy and cost:* not found from a primary source. One secondary vendor blog's "±3%" and "$25–40 per point" figures are unverified and not adopted.\[53\]
- **Stack-light sensors and relay taps.** These read red, amber and green states, or a dry contact from a spare relay. They give state but not reasons. Wiring into a control cabinet is again qualified-person work, and it may affect the machine's CE/UL listing or warranty (warranty: not found).
- **Pulse counters.** Wire to a part-eject or press-stroke signal through an isolated input. No sourced accuracy figures were found.
- **Cameras.** They raise privacy and labor issues (4.6). No sourced accuracy figures were found.
- **Controller log files or screen.** Reading Phoenix, EDGE Connect or other controller logs and screen-scraping were **not found** this run. Treat log formats as undocumented and version-dependent, and test against each software version.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Reading a CT or pulse via an I/O module (Modbus TCP) | Any Modbus client | Any Modbus client | Same on both | Same; installing the sensor is an electrical-safety and policy matter, not a PC one |
| Who installs the sensor | Qualified person (OSHA) | Same | Same | Same; company electrical-safety program applies |

### 4.4 Storing and trusting it

These recommendations are engineering practice; no primary source was found for this design.

**Data model:**
1. `machine_event` holds state changes: machine, state, collector_ts, machine_ts, source.
2. `counter_reading` holds raw cumulative values (arc seconds from XPR command 781, part counts). Never store only differences. Derive deltas in queries, and treat a negative delta as a reset or rollover, not as a loss.
3. `alarm` holds code, text, severity, raised/cleared times and the controller's own timestamp. XPR priority levels Info, Alert, Error and Failure map naturally to severity.\[2\]
4. `job` holds ERP job number, operation, start and end. Link machine time to jobs by time-interval overlap, with an operator scan or program name as the key.

**Clocks:** store both timestamps (C6). **Gaps:** MTConnect agents keep a sequence-numbered buffer, so a client that reconnects can request `/sample?from=<seq>` and recover data still in the buffer (general MTConnect behaviour; sequence/buffer wording only search-rendered from the Haas page).\[54\] **Retention, database choice, ISO 22400 KPI definitions:** not covered.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Database for 20 machines | not covered | not covered | not covered | Company data rules apply; IT may require an approved DB |

### 4.5 Collecting safely

- **Read-only connections.** Prefer interfaces without write paths (MTConnect). Use OPC UA users with read-only roles. Never join a CNC's own fieldbus (XPR EtherCAT runs 1 ms cycles).\[2\]
- **One collector between networks.** Use one collector between the machine network and the office, with outbound-only flows. This matches the CISA/NCSC principle of limiting exposure and using one-way flows where possible (secondary summary of the 2026 guidance).\[14\]\[48\]
- **Polling rates.** Not found (C9).
- **Incidents of collectors disturbing machines.** Not found.
- **Warranty and service agreements.** Not found (C10).
- **Running as a service.** Windows (built-in service manager or a wrapper) and Linux (systemd `Restart=on-failure`) were not verified this run.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Auto-restarting service | Windows service: needs admin | systemd unit: needs root/sudo | Admin available | IT must approve; may need a signed binary |
| Dual-homed collector | Two NICs | Two NICs | Fine | Often forbidden by IT policy; follow CISA/NCSC guidance |

### 4.6 What to do with it

**Numbers that helped (published).**
- **Sufian, Abdullah & Miller (2025), Applied Sciences 15(2):915.** One precision-machining firm, measured over three years (2020–2022). Utilisation rose 47% relative and downtime waste fell 53%.\[17\] Bundled with a wider smart-factory roadmap; not replicated.
- **Val, Jiménez & Lambán (2026), JMMP 10(5):159.** One injection-moulding machine at an SME. OEE was 73.5% at baseline and peaked at 89.94% in January 2026, then 84.1% in March 2026. The monthly figures come from a search snippet, and the change is bundled with maintenance and training.\[55\]\[56\]
- **Hedman, Subramaniyan & Almström (2016), Procedia CIRP 57.** 23 firms and 884 machines, cross-sectional. Mean OEE was 65% and the median 70%. Unclassified losses were about 19% of scheduled time.\[57\]

**What this means:** the strongest evidence is about **classifying stops well**, not about headline OEE. Start with run time against standing time, plus the top stop reasons.

**Trust or resentment.** The best-matched study is "Location-based monitoring in production environments: does transparency help to increase the acceptance of monitoring?", Production & Manufacturing Research, doi 10.1080/21693277.2022.2160387, published 3 January 2023 (search snippet). It reports "the correlation between privacy concern and acceptance of monitoring was not significant (r = −0.12, p = 0.18)". It did find a significant indirect effect through perceived risk. The study is about worker location, not machine state.

**US privacy and labor.** GC 23-02 was rescinded (Feb 14, 2025).\[15\] The NLRA still protects concerted activity. State law was not covered.

**Fault patterns.** Use the XPR error code with arc time to study consumable life, and compare like with like. Hedman's default-value finding warns against trusting performance figures you did not measure (reasoning).

**AI tools.** For all assistants (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models), the risk found in this run is the same. They state stale versions and option names, so verify against release pages. No vendor-specific differences relevant to machine data were sourced (not found).

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Analysis of fault patterns | Same on both | Same on both | Personal data rules light | Employee data: company policy and state law apply |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| MTConnect cppagent | MTConnect agent | v2.8.0.8 | 2026-12-22 (search-render) | Download Windows binary from Releases | `.deb` / binary / Docker `mtconnect` images | Apache-2.0; free | https://github.com/mtconnect/cppagent/releases/tag/v2.8.0.8 |
| open62541 | OPC UA C SDK | v1.5.10 | not found | Build with CMake | Build or distro package | MPL-2.0; free | https://github.com/open62541/open62541/releases |
| UA-.NETStandard | OPC UA .NET SDK | 1.5.378.196 (1.x); 2.0.x line | 2026-11-11 (search-render) | NuGet | NuGet | MIT since 1.5.378.65; free | https://github.com/OPCFoundation/UA-.NETStandard/releases |
| asyncua | OPC UA Python | 2.2.0 (PyPI); v3.0.0 tag contested | not found | `py -m pip install asyncua` | `python3 -m pip install asyncua` | LGPL-3.0; free | https://pypi.org/project/asyncua/2.2.0/ |
| Fanuc FOCAS2 library | Fanuc CNC access | not found | not found | Vendor DLL | Linux build: not verified | Proprietary, paid | secondary only |
| Siemens Access MyMachine/OPC UA | SINUMERIK OPC UA server | server V3.0 SP1 (manual 08/2019); later V4.2 SP2 (07/2025, search-render)\[19\]\[58\] | see version | On control | On control | Proprietary licence option | Siemens manual URL in Facts #16 |

## 6. Changing in the next 12 months

- **cppagent:** MQTT moved to async_mqtt in v2.8.0.8. Static builds that need MQTT "must also include mtconnect/mqtt/register_mqtt.hpp" (search-render). Chrome's style-sheet deprecation already forced the HTML viewer (v2.8.0.4).\[5\]\[44\]
- **UA-.NETStandard 2.0:** breaking changes; the 1.5.378 line takes fixes only (secondary, hysenlabs).\[22\] An end-of-support date for 1.5.378 was **not found**.
- **asyncua 3.0:** breaking API (search-render).\[24\]
- **MTConnect 2.6:** possible. The agent already supports 2.6 error documents.\[42\] Release date not found.
- **End-of-support dates** for every product above: **not found**. Nothing could be flagged as reaching end of support within 12 months.

## 7. Common mistakes (including AI assistants')

1. "MTConnect can't write, so any MTConnect setup is safe." The adapter underneath may use FOCAS, which can write (secondary),\[34\] and agent upload endpoints can be enabled (not verified).
2. "OPC UA is free on the controller." On SINUMERIK it is a paid licence (search-render of the Siemens manual).\[7\]\[8\]
3. "Fanuc speaks MTConnect natively." It needs a paid MTConnect Server option or a FOCAS adapter (secondary).\[11\]\[53\]
4. "Plasma tables have no network data." XPR has MTConnect and an arc-time command (verified, vendor).\[1\]\[2\]
5. "Set Haas Setting 143 to 8082 for MTConnect." Secondary sources say Haas advises against this, because 143 is the separate Q-command port (secondary).\[10\]
6. Treating OEE from default values as measured. Hedman et al. (2016, p.130) found that 702 of 884 machines (almost 80%) recorded 100% performance, and "'100%' constitute the default value".
7. Trusting the controller clock (C6).
8. Assuming log-file formats are stable. Not documented (not found).
9. Assuming Modbus is involved on CNCs. Nothing sourced this run; Modbus is relevant mainly for add-on I/O modules (reasoning).

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| OPC Foundation online reference | OPC Foundation copyright; licence text not checked | Brief | Yes | No code there | "OPC Foundation, OPC UA Online Reference" |
| Hypertherm XPR protocol 809810 and data sheet | "All rights reserved" (verified)\[19\] | Brief | Yes | No | "Hypertherm, Inc." |
| Siemens Access MyMachine/OPC UA manual | "All rights reserved" (verified) | Brief | Yes | No | "Siemens AG" |
| MTConnect standard PDFs | not verified this run | Brief | Yes | — | "MTConnect Institute" |
| mtconnect/cppagent | Apache-2.0 (search-render) | Yes | Yes | Yes, with NOTICE and licence | Apache-2.0 notice |
| open62541 | MPL-2.0 (page metadata) | Yes | Yes | Yes; modified MPL files stay MPL | MPL-2.0 notice |
| UA-.NETStandard | MIT since 1.5.378.65 (search-render) | Yes | Yes | Yes | MIT notice |
| asyncua | LGPL-3.0 (search-render) | Yes | Yes | Not into Apache-2.0 code without LGPL terms | LGPL notice |
| OSHA 1910.333, NLRB | US federal government work; public domain under 17 U.S.C. §105 (general rule, not verified on page) | Yes | Yes | — | Cite agency |
| NCSC-NZ page / joint OT guidance | not found | Brief | Yes | — | "NCSC-NZ, CISA, NCSC-UK et al." |
| Sufian et al. 2025 (MDPI) | CC BY (dc.rights says 3.0) | Yes | Yes | — | Authors, journal, DOI |
| Hedman et al. 2016 | CC BY-NC-ND 4.0 | Brief | Yes, no derivatives of text | — | Authors, Procedia CIRP, DOI |
| MachineMetrics, Wolfram KB, ThingConnect, opcuaconnect, industrialmonitordirect, mdcplus (secondary) | Proprietary | Brief | Yes | No | Label "secondary" |

## 9. Not found, contested, not covered

**Not found (or only search-render; open these before relying on them):**
- Facts #5, 6, 13–22 and 27 (search-render).
- MTConnect Part 5's read-only wording (PDF blocked).
- Haas primary service-manual page (bot-blocked).
- Pierce count in XPR MTConnect data.
- Phoenix/EDGE log formats.
- Oxy-fuel data.
- Welding companion spec.
- Safe polling rates.
- Collector incident reports.
- Warranty text on collectors.
- A threshold of ten reason codes.
- OEE gaming studies.
- CT accuracy and cost from a primary source.
- End-of-support dates for all tools.
- open62541 v1.5.10 release date.
- Field adoption of the Laser, Metal Forming and Robotics companion specs.

**Contested:**
- Haas NGC MTConnect: "always enabled" (Wolfram KB) against "some controls need MTConnect switched on or licensed" (ThingConnect).\[9\]\[10\]
- asyncua latest: PyPI 2.2.0 against GitHub v3.0.0.

**Not covered:** ISO 22400; databases and retention; Windows and Linux service wrappers; Mazak, Okuma, Heidenhain, Mitsubishi and Beckhoff; press-brake, welder and robot makers' interfaces; US state monitoring laws; camera systems; the Modbus and MQTT specifications.

## Sources

1. <https://xnet.hypertherm.com/Xnet/library/download/?file=HYP179053>
2. [CNC Communication Protocol for the XPR Cutting System](https://www.hypertherm.com/Download?fileId=HYP182148&zip=False)
3. [OPC UA for Machine Tools - Part 1: Machine Monitoring and Job Management (Full)](https://reference.opcfoundation.org/specs/OPC-40501-1/full)
4. [OPC UA Online Reference](https://reference.opcfoundation.org/)
5. [Release Version v2.8.0.8 · mtconnect/cppagent · GitHub](https://github.com/mtconnect/cppagent/releases/tag/v2.8.0.8)
6. [MTConnect® Standard Part 2.0](https://docs.mtconnect.org/MBSD_MTConnect_Part_2_2-5-0.pdf)
7. [SINUMERIK 840D sl: OPC UA, MTConnect and data connection guide](https://opcuaconnect.com/en/cnc/sinumerik-840d-sl/)
8. [Sinumerik 840D sl OPC UA Remote Control Setup Guide](https://industrialmonitordirect.com/blogs/knowledgebase/configuring-opc-ua-remote-control-on-sinumerik-840d-sl)
9. [Haas NGC - Knowledge Base](https://kb.wolframmfg.com/Haas_NGC)
10. [Haas Machine Monitoring over MTConnect](https://thingconnect.io/integrations/machine-brands/haas)
11. [FANUC Series 30i / 31i / 32i / 35i (A, B, B Plus): OPC UA, MTConnect and data connection guide](https://opcuaconnect.com/en/cnc/fanuc-30i/)
12. [1910.333 - Selection and use of work practices.](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333)
13. [eCFR :: 29 CFR 1910.333 -- Selection and use of work practices.](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-S/subject-group-ECFRbd7903c591a5eff/section-1910.333)
14. [NCSC-led global guidance sets out principles for designing secure connectivity into OT networks - Industrial Cyber](https://industrialcyber.co/industrial-cyber-attacks/ncsc-led-global-guidance-sets-out-principles-for-designing-secure-connectivity-into-ot-networks/)
15. [GC 25-05 Rescission of Certain General Counsel Memoranda](https://www.nlrb.gov/news-outreach/news-story/gc-25-05-rescission-of-certain-general-counsel-memoranda)
16. [NLRB Acting General Counsel rescinds dozens of predecessor’s directives, signals new agency priorities - DLA Piper GENIE](https://knowledge.dlapiper.com/dlapiperknowledge/globalemploymentlatestdevelopments/2025/NLRB-Acting-General-Counsel-rescinds-dozens-of-predecessors-directives-signals-new-agency-priorities)
17. [Smart Manufacturing Application in Precision Manufacturing](https://www.mdpi.com/2076-3417/15/2/915)
18. [Maincon / Software - NGC - Troubleshooting Guide](https://aemuat.haascnc.com/content/haascnc/en/service/troubleshooting-and-how-to/troubleshooting/next-generation-control---maincon---software-update-troubleshoot.html)
19. [SINUMERIK Access MyMachine / OPC UA](https://cache.industry.siemens.com/dl/files/643/109772643/att_1001368/v1/840Dsl_828D_OPCUA_config_man_0819_en-US.pdf?download=true)
20. [Releases · open62541/open62541 · GitHub](https://github.com/open62541/open62541/releases)
21. [Releases · OPCFoundation/UA-.NETStandard · GitHub](https://github.com/OPCFoundation/UA-.NETStandard/releases)
22. [UA-.NETStandard: two branches, two release trains](https://hysenlabs.com/projects/opcfoundation-ua-netstandard)
23. [Releases · OPCFoundation/UA-.NETStandard · GitHub](https://github.com/OPCFoundation/UA-.NETStandard/releases?after=1.4.362.42)
24. [Release v3.0.0 · FreeOpcUa/opcua-asyncio · GitHub](https://github.com/FreeOpcUa/opcua-asyncio/releases/tag/v3.0.0)
25. [asyncua: Pure Python OPC-UA client and server library · Pythie](https://pythie.dev/packages/asyncua)
26. [MTConnect® Standard Part 5.0](https://agent.mtconnect.org/MBSD_MTConnect_Part_5_2-5-0.pdf)
27. [About MyHaas](https://haascnc.com/myhaas/MyHaas_Introduction.html)
28. [OSHA letter of interpretation: 1910.333 for lockout/tagout procedure](https://www.ishn.com/articles/112267-osha-letter-of-interpretation-1910333-for-lockouttagout-procedure)
29. [asyncua · PyPI](https://pypi.org/project/asyncua/2.2.0/)
30. [Secure connectivity principles for operational technology (OT)](https://www.ncsc.govt.nz/protect-your-organisation/secure-connectivity-principles-for-ot/)
31. [Haas Connectivity Guide](https://docs.machinemetrics.com/docs/machine-connectivity/haas-connectivity-guide/)
32. [Haas Next Generation Control](https://docs.machinemetrics.com/docs/machine-connectivity/haas/next-gen-control/)
33. [FANUC 30i-31i-32i Ethernet Settings](https://www.cnc1.com/hubfs/fanuc-library/Fanuc_30i_Ethernet_Settings.pdf)
34. [CNC Data Collection: FOCAS, MTConnect, NC Protocol Reference](https://industrialmonitordirect.com/blogs/knowledgebase/cnc-data-collection-deep-dive-focas-mtconnect-and-nc-protocols)
35. [How to Start Monitoring a FANUC CNC Machine for Free - MDCplus](https://mdcplus.fi/blog/how-to-start-monitoring-fanuc-cnc-for-free/)
36. [SINUMERIK SINUMERIK 840Dsl/828D SINUMERIK Access MyMachine / OPC UA](https://cache.industry.siemens.com/dl/files/871/109777871/att_1014111/v1/840Dsl_828D_OPCUA_config_man_1219_en-US.pdf)
37. [SINUMERIK SINUMERIK MC SINUMERIK Access MyMachine / OPC UA Configuration Manual](https://cache.industry.siemens.com/dl/files/567/109929567/att_1262488/v1/MC_OPCUA_config_man_0124_en-US.pdf?download=true)
38. [SINUMERIK SINUMERIK ONE SINUMERIK Access MyMachine / OPC UA](https://cache.industry.siemens.com/dl/files/816/109783816/att_1038701/v1/ONE_OPCUA_config_man_1020_en-US.pdf)
39. [Configuration Manual SINUMERIK Access MyMachine / OPC UA](https://cache.industry.siemens.com/dl/files/360/109801360/att_1078314/v1/ONE_OPCUA_config_man_0721_en-US.pdf)
40. [connecting the world of machinery EN](https://umati.org/wp-content/uploads/umati_info-brochure_04-2024_web.pdf)
41. [connecting the world of machinery EN](https://vdw.de/wp-content/uploads/2023/11/062343_umati_info-brochure_web.pdf)
42. [GitHub - mtconnect/cppagent: C++ Agent toolkit - Pre-built binaries, visit: https://github.com/mtconnect/cppagent/releases Docker images available at https://hub.docker.com/repositories/mtconnect · GitHub](https://github.com/mtconnect/cppagent)
43. [Release Version v2.8.0.6 · mtconnect/cppagent · GitHub](https://github.com/mtconnect/cppagent/releases/tag/v2.8.0.6)
44. [Releases · mtconnect/cppagent · GitHub](https://github.com/mtconnect/cppagent/releases)
45. [Release Version v2.8.0.7 · mtconnect/cppagent · GitHub](https://github.com/mtconnect/cppagent/releases/tag/v2.8.0.7)
46. [Release v1.4.23 · open62541/open62541 · GitHub](https://github.com/open62541/open62541/releases/tag/v1.4.23)
47. [OPC UA companion specifications](https://opcuaconnect.com/en/models/)
48. [CISA, Partners Release Guidance to Reduce OT Cyber Risks](https://www.meritalk.com/articles/cisa-partners-release-guidance-to-reduce-ot-cyber-risks/)
49. [CNC Machine Monitoring: Complete Guide for All Brands (2026) - MDCplus](https://mdcplus.fi/blog/cnc-machine-monitoring-complete-guide/)
50. [GitHub - yongchaowu/cppagent: C++ Agent toolkit - Pre-built binaries, visit: https://github.com/mtconnect/cppagent/releases · GitHub](https://github.com/yongchaowu/cppagent)
51. [When Is an Energized Work Permit Required?](https://www.nfpa.org/news-blogs-and-articles/blogs/2024/09/30/when-is-an-energized-work-permit-required)
52. [NFPA 70E Energized Electrical Work Permit Guide — Complete 2024 Reference](https://arcdocs.app/nfpa-70e-energized-work-permit-guide)
53. [DIY OEE with ESP32: Collecting Machine Data via MTConnect or Discrete I/O](https://industrialmonitordirect.com/blogs/knowledgebase/diy-oee-monitoring-with-esp32-protocol-based-vs-io-collection-methods)
54. [NGC - Machine Data Collection - Haas Service Manual](https://haascnc.com/service/online-manuals/next-gen-control-electrical---service-manual/ngc---machine-data-collection.html)
55. [Overall Equipment Effectiveness as a Strategic KPI in Intelligent Manufacturing: A Case Study in Plastic Injection Moulding](https://www.mdpi.com/2504-4494/10/5/159)
56. [Overall Equipment Effectiveness as a Strategic KPI in Intelligent Manufacturing: A Case Study in Plastic Injection Moulding](https://doi.org/10.3390/jmmp10050159)
57. <https://core.ac.uk/download/pdf/74357053.pdf>
58. [SINUMERIK SINUMERIK MC SINUMERIK Access MyMachine / OPC UA Configuration Manual](https://cache.industry.siemens.com/dl/files/355/109994355/att_1340762/v1/MC_OPCUA_config_man_0725_en-US.pdf?download=true)
