# Business phones, 911 and the lines still on copper

Read this for an office or shop phone system and 911: Kari's Law and the location rules, remote and
Teams phones, phones when power or internet is out, a copper line being withdrawn, and what still
sits on one: fire alarm, elevator, burglar alarm, fax.

Internet failover, UPS and generators are `staying-up`'s. The phones' own network is
`networking-security`'s, machine controllers' `shop-floor-network`'s, and Microsoft 365 accounts
`microsoft-365-admin`'s. This isn't legal advice: state law can add 911 duties.

## Rules

1. **911 works from every phone with no prefix,** alerts someone at once, and carries a location a
   responder can use.
2. **Never dial 911 to test unannounced.** Book it with the 911 center on its non-emergency number
   (fact `bp-test`), and say at once that it's a test.
3. **After any change, prove 911 again:** new phones, a new number, a moved desk, a new network or
   internet line, a new carrier.
4. **Find every line and what's on it before canceling or porting one.**
5. **Never move a fire alarm line on your own.** The alarm company does it, and the local authority
   (fire marshal or building department) agrees first.
6. **Plan 911 for no power and no internet:** a charged cell phone that has signal at the bench,
   with the street address posted beside it.

### Who owes what

Kari's Law is the prefix and the alert; RAY BAUM's Act is the location. The rules cover systems
made, imported, sold or installed after 2020-02-16, hosted and Teams ones included (facts
`sfn-911-who`, `bp-core`):

| You are | You must |
|---|---|
| The seller or maker | Ship it set to dial 911 without a prefix, and able to send a location |
| The installer | Set that up, the alert, and the ability to send a location |
| The manager or operator, usually the company using it | Keep all three working; presumed at fault if they don't (fact `sfn-911-who`) |

- **An older system isn't safe for good.** The FCC says a core software or hardware upgrade
  generally brings it in (fact `bp-core`). More extensions or a small security update don't (fact
  `bp-minor`). Label old phones that need a prefix, as the FCC urges (fact `bp-label`), and replace
  them.
- **The alert** gives the fact of the call, a callback number and the location. It goes where
  someone is likely to see or hear it, on site or off, without delaying the call (fact `bp-alert`).
  It's owed where the system can do it without an improvement to its core.

### The location

| Phone | Since | What it sends |
|---|---|---|
| Fixed desk phone | 2021-01-06 | An automatic location (fact `sfn-911`) |
| Cordless, Wi-Fi or softphone on site | 2022-01-06 | Automatic where feasible; else one the user enters, or other location data (fact `bp-move`) |
| Home or travel | 2022-01-06 | The same, or the best location at reasonable cost (fact `bp-move`) |

- **"Dispatchable" means a checked street address plus what finds the caller:** floor, room, shop
  bay. For many small businesses the address alone may do (fact `bp-small`); a second building needs
  its own. Have people who work at home change theirs when they move or travel.
- **Older digital (TDM) systems with locations held by a third party:** the FCC warned on 2026-09-28
  that some 911 calls went to a national call center as states changed 911 networks. Ask your phone
  company whether yours is ready (fact `bp-psali`).

### Teams phones

- **Location by subnet works only from a trusted public address.** When internet fails over, the
  address changes and the location can go. Add the backup line's address, or map by switch port and
  access point, which don't depend on it (fact `bp-trusted`).
- **933 reads your location back** with Calling Plan, Operator Connect or Teams Phone Mobile. On
  Direct Routing, ask the emergency routing provider for its test (fact `bp-trusted`).
- **The web client has no dynamic location,** so stop outside calls from it (fact `bp-trusted`).
- **Changes can take four hours** (fact `bp-trusted`). Test after that.
- **A Survivable Branch Appliance (SBA) keeps calls up when internet is out,** on Direct Routing
  only. **911 fails through it unless the ordinary voice routing policy has a pattern for the
  emergency numbers,** and then no location goes with the call (fact `bp-sba`). It runs about 30
  minutes under continuous access evaluation, and not for a client that hasn't reached it in 24
  hours (fact `bp-sba`). Test it with the internet pulled.

### Phones with no power or internet

- **Internet phones stop with either.** The provider must warn you 911 can too (fact `bp-voip`). Put
  the modem, firewall, voice gateway and the switch powering the phones on a UPS.
- **Forward the main number in the provider's cloud** to cell phones, set now, usable from outside.
- **Don't count on copper either.** The FCC rejects the claim that it always works in an outage
  (fact `bp-retire`).

### When copper goes away

- **Two events, two rules.** Retiring the wire carries no federal duty to tell you, though carriers
  usually do (fact `bp-retire`). Ending the voice service does: written notice to each customer
  (fact `bp-end`). Freezing it for current customers needs a notice too, with a rough end date.
- **The clock is short.** Comments to the FCC close 15 days after its public notice, and approval
  can be automatic on the 31st day (fact `bp-end`). Open the carrier's mail, and update its contact.
- **Find the lines:** list each number on three invoices, trace each pair from where it enters, and
  call it. Look for fire and burglar panels, elevators, fax, gates, card terminals, meters, machine
  modems and door phones. Tag each pair. Never unplug one to see what stops.
- **Port, don't cancel.** Start the new service first (fact `bp-port`); canceling can lose the
  number. Anything beyond a simple move takes four business days or more (fact `bp-port-time`).

### What replaces each line

- **Fire alarm.** A dialer on one copper line needs a second path of another kind in NFPA 72's 2025
  edition; a second phone line counts only where nothing else can be had and the authority agrees
  (fact `bp-fire-two`). A single cellular or internet path is checked at least hourly, unless the
  authority bars it, and two paths every six hours; network gear it shares needs 24 hours of backup
  power, or 8 if the authority accepts it (fact `bp-fire-check`, 2013 edition). Your state adopts
  its own edition, so ask. Minnesota advises against internet phone service (fact `bp-fire-voip`).
- **While it's down,** call the fire department and the insurer. Past four hours in 24, the Life
  Safety Code wants the authority told and a fire watch or the building emptied; local fire code can
  want the call at once (fact `bp-fire-out`). OSHA wants runners or phones as a backup alarm (fact
  `bp-fire-osha`).
- **Elevator.** Wisconsin's reading of the elevator code: cellular and internet are allowed; an
  unanswered call moves on within 45 seconds; four hours of backup power; a daily line check (fact
  `bp-lift`). Ask your state's elevator inspector, and let the elevator company do the work.
- **Burglar alarm.** Tell the alarm company before the switch and test with it after (fact
  `bp-burglar`). Ask the insurer what it requires. One carrier bars alarm lines on its internet
  voice service, and won't promise fax either (fact `bp-carrier`).
- **Fax.** Test real pages both ways, or use an online fax service. Card terminals go on the
  network.

## Mistakes

- **"We're too small."** No size is exempt. The system's date and its core upgrades decide.
- **Alerting a mailbox nobody watches,** or a front desk that goes home at four.
- **Moving phones to a new VLAN** and leaving the old location in place.
- **Porting every number in one batch,** with the fire panel's among them.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Prefix | 911 needs a 9 on any phone | `BLOCKER` | Fix the dial plan; label until then |
| Location | Old address, or one for two buildings | `BLOCKER` | Correct it; test |
| Fire panel | On a line due to end, or moved without approval | `BLOCKER` | Alarm company and authority |
| Survivable mode | No emergency pattern | `BLOCKER` | Add it; test |
| Alert | Goes nowhere anyone looks | `GAP` | Two people and a phone |
| Line list | Unknown numbers on the bill | `GAP` | Trace and tag |
| Test record | None since the last change | `GAP` | Book a test; file date and result |

## Why

### Prove it after each change

- **The reason:** location rests on addresses, ports and a carrier's record, and a change to any of
  them breaks it with no sign.
- **What it costs:** two booked calls per building.

### Ask before touching an alarm line

- **The reason:** the panel can look healthy while its signals reach nobody.
- **When to choose differently:** never for a fire alarm the code requires.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `bp-core` | Core upgrades bring a system in; Teams counts | [FCC fact sheet](https://www.fcc.gov/sites/default/files/FCC-911-Requirements-for-Multi-Line-Telephone-Systems.pdf) | Checked by hand, 2026-12-26: “generally would be sufficient to bring an MLTS within the scope” and “such as Microsoft Teams” | 2026-12-26 | 2027-12-26 |
| `bp-minor` | What isn't an improvement | [FCC 19-76, ¶ 74](https://docs.fcc.gov/public/attachments/FCC-19-76A1.txt) | "do not include the provision of additional extensions or lines" | 2026-12-26 | 2027-12-26 |
| `bp-label` | Labels on old systems | [FCC FAQ](https://www.fcc.gov/sites/default/files/mlts_faqs.pdf) | Checked by hand, 2026-12-26: “strongly encourage enterprises to include labels or warnings” | 2026-12-26 | 2027-12-26 |
| `bp-alert` | The alert | [9.16](https://www.law.cornell.edu/cfr/text/47/9.16); [9.3](https://www.law.cornell.edu/cfr/text/47/9.3) | "must not delay the call to 911" and "someone is likely to see or hear it" and "A valid callback number" | 2026-12-26 | 2027-12-26 |
| `bp-move` | Phones that move | [9.16](https://www.law.cornell.edu/cfr/text/47/9.16) | "No later than January 6, 2022" and "based on end user manual update" and "at reasonable cost" | 2026-12-26 | 2027-12-26 |
| `bp-small` | A checked address may be enough | [FCC FAQ](https://www.fcc.gov/sites/default/files/mlts_faqs.pdf) | Checked by hand, 2026-12-26: “a validated street address alone may constitute dispatchable location” | 2026-12-26 | 2027-12-26 |
| `bp-psali` | Third-party location records | [DA 26-1043](https://docs.fcc.gov/public/attachments/DA-26-1043A1.txt) | "being delivered to a national call center" | 2026-12-26 | 2027-06-26 |
| `bp-trusted` | Trusted addresses, who has 933, no web client | [Microsoft](https://learn.microsoft.com/en-us/microsoftteams/configure-dynamic-emergency-calling) | "only if the user's external IP address matches" and "up to four hours" and "Calling Plan, Operator Connect, and Teams Phone Mobile users in the United States or Canada" and "isn't supported on the Teams web client" | 2026-12-26 | 2027-06-26 |
| `bp-sba` | 911 through an SBA, and its limits | [Microsoft](https://learn.microsoft.com/en-us/microsoftteams/direct-routing-survivable-branch-appliance) | "emergency calls will fail via SBA" and "location information won't be shared" and "only for about 30 minutes" and "in the last 24 hours" | 2026-12-26 | 2027-06-26 |
| `bp-voip` | The provider's warning | [9.11](https://www.law.cornell.edu/cfr/text/47/9.11) | "broadband connection failure, loss of electrical power" | 2026-12-26 | 2027-12-26 |
| `bp-test` | Booked test calls | [911.gov](https://www.911.gov/calling-911/frequently-asked-questions) | Checked by hand, 2026-12-26: “contacting your local 911 call center via its non-emergency phone number” | 2026-12-26 | 2027-12-26 |
| `bp-retire` | No federal notice for retired wire; copper fails too | [FCC 26-19](https://docs.fcc.gov/public/attachments/FCC-26-19A1.txt) | "nor our implementing rules impose end-user notice obligations" and "as a matter of practice" and "Utility poles that carry copper can and do go down" | 2026-12-26 | 2027-06-26 |
| `bp-end` | Notice, comments, approval, freezing | [63.71](https://www.law.cornell.edu/cfr/text/47/63.71) | "Notice shall be in writing to each affected customer" and "automatically granted on the 31st day" and "no later than 15 days after the Commission releases public notice" and "An approximate date" | 2026-12-26 | 2027-06-26 |
| `bp-port` | Order of a port | [FCC guide](https://www.fcc.gov/consumers/guides/porting-keeping-your-phone-number-when-you-change-providers) | Checked by hand, 2026-12-26: “Do not terminate your service with your existing company before initiating new service” | 2026-12-26 | 2027-12-26 |
| `bp-port-time` | Beyond a simple port | [52.35](https://www.law.cornell.edu/cfr/text/47/52.35) | "within four business days" | 2026-12-26 | 2027-12-26 |
| `bp-fire-two` | NFPA 72, 2025, from 2024-05-08 | [NFPA amendment 25-1](https://docinfofiles.nfpa.org/files/AboutTheCodes/72/TIA_72_25_1.pdf) | Checked by hand, 2026-12-26: “The AHJ approves the arrangement” | 2026-12-26 | 2027-12-26 |
| `bp-fire-check` | North Carolina's extract of the 2013 edition | [NC](https://www.doa.nc.gov/sco-scc-2023-plain-old-telephone-service-pots-copper-telephone-line-replacement-service-requirements/open) | Checked by hand, 2026-12-26: “supervised within not more than 6 hours” and “equipment shall have a secondary power capacity of 24 hours” | 2026-12-26 | 2027-12-26 |
| `bp-fire-voip` | Alarm signals are data, not voice | [Minnesota](https://dps.mn.gov/divisions/sfm/fire-code/fire-code-information-topic/fire-alarm-transmission-signals) | "is not recommended for transmitting fire alarm signals" | 2026-12-26 | 2027-12-26 |
| `bp-fire-out` | An alarm out of service; written for health care | [Minnesota](https://www.health.mn.gov/facilities/regulation/engineering/docs/lscsystems.pdf) | Checked by hand, 2026-12-26: “out of service for any length of time” and “more than 4 hours in a 24-hour period” | 2026-12-26 | 2027-12-26 |
| `bp-fire-osha` | Another way to raise the alarm | [1910.165](https://www.law.cornell.edu/cfr/text/29/1910.165) | "such as employee runners or telephones" | 2026-12-26 | 2027-12-26 |
| `bp-lift` | Elevator phones | [Wisconsin](https://dsps.wi.gov/a-z-programs-list/elevators/references/two-way-voice-communication/) | "authorized personnel within 45 seconds" and "for at least 4 hours" and "automatically and at least daily" | 2026-12-26 | 2027-12-26 |
| `bp-burglar` | Before and after the switch | [AT&T](https://www.att.com/support/article/u-verse-voice/KM1010603/) | "notify the alarm company of your switch to Phone before installation" | 2026-12-26 | 2027-12-26 |
| `bp-carrier` | One carrier's terms | [Verizon](https://www.verizon.com/business/service_guide/reg/cp_voipserviceoptimization_plus_voice_over_ip.pdf) | Checked by hand, 2026-12-26: “does not include fax transmission success” and “should not be used with VoIP Service” | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| 47 CFR, the FCC, 911.gov and OSHA | 911, notices, porting, alarms | US government work |
| Microsoft Learn | Teams | © Microsoft; short quotes |
| NFPA's free amendment | Dialers | © NFPA; one phrase |
| Minnesota, North Carolina and Wisconsin | Fire alarms and elevators there | State pages; short quotes |
| AT&T and Verizon | Alarm and fax lines | All rights reserved; short quotes |
