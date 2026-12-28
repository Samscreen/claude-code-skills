# Staying up when internet, power or the cloud goes out

Read this for keeping a small manufacturer working through an outage: what stops and for how long, a
second internet line and what its failover really checks, UPS sizing and shutdown, generators,
testing the plan, a vendor's cloud being down, and a customer's security questionnaire.

Phones, 911 and alarm lines are `business-phones`'s. Ransomware and restores are
`backup-and-recovery`'s, and running a machine with its network out `shop-floor-network`'s. Firewall
rules and VPNs are `networking-security`'s, and insurance forms `payment-fraud-and-insurance`'s.

## Rules

1. **Start from what stops,** one sheet per outage. Buy nothing before the sheets are done.
2. **Never feed the building from a generator without a transfer switch** that a qualified
   electrician installed (fact `up-backfeed`), **and never run one indoors,** doors open or not
   (fact `up-co`).
3. **A UPS buys minutes for a clean shutdown,** not hours of work.
4. **Make failover test the internet, not the cable,** and prove it by breaking the street side.
5. **Get past two carriers to two routes.** Two companies can share one conduit (fact `up-route`).
6. **Test on a quiet day, on a calendar.** Untested, a second line or a UPS is a guess.
7. **Keep each sheet on paper,** with phone numbers that don't need your phones or email.

### One sheet for each outage

Do one each for the internet, the power, the phones, the main switch or server, and the cloud ERP:

- **What stops at once, and what stops later:** when printed travelers, labels or saved sign-ins run
  out. Ask the person at each bench, since the workaround is often already in a drawer.
- **People first, on the power sheet:** away from machines, a head count, nobody in the elevator.
- **The paper way of working,** who starts it, and who types it back in afterward, in what order.
- **Cost per hour:** wages of people who can't work, margin lost, and overtime to catch up. Set a
  year of that against a second line or a generator.

### A second internet line

- **Pick a different way in:** cellular or satellite beside a buried cable. For two wired lines, ask
  each carrier in writing for its route and entrance.
- **Read what the firewall tests before it calls a line dead.** SonicWall's default is no probing at
  all, so only a dead link counts (fact `up-probe`). Probe two public addresses past the carrier. An
  address on the modem still answers while the street is dead (fact `up-monitor`).
- **Know how long it takes.** A Meraki needs about five minutes when the link stays up but carries
  nothing, and before firmware 19.1.9 or 19.2.2 a carrier's redirect page passed as working (fact
  `up-meraki`).
- **List what breaks when the public address changes:** VPN tunnels, port forwards, a vendor's or
  bank's list of allowed addresses, sign-in rules by location, and the 911 location of desk phones.
  Add the second line's address to each one now.
- **Expect no way in on the backup.** Starlink's default shares one address among customers, so
  nothing reaches you from outside (fact `up-starlink`), and AT&T says its 5G service may too (fact
  `up-att`). If something must reach in, order a fixed public address.
- **Scan-to-email may stop.** Starlink blocks outbound ports 25 and 445 (fact `up-starlink`).
- **Run it through the same firewall.** A hotspot plugged into the network goes around every rule.
- **Keep backups, updates and cameras off it** if it's slow or metered.

### UPS

- **Put on one:** modem, the carrier's fiber box, firewall, switches, server, storage and one PC.
  Miss one box in that chain and the rest stay up with no internet.
- **Leave off:** laser printers (fact `up-laser`), heaters, compressors and other motors.
- **Size by watts as well as VA,** to 80% of its rating (fact `up-battery`), then read the maker's
  runtime chart at your load. Halving the load roughly triples the runtime (fact `up-eaton`).
- **Line-interactive suits most IT gear,** whose power supplies ride through 10 ms (fact
  `up-ridethrough`). On dirty power it keeps switching to battery and wears it out (same fact), so
  use a double-conversion ("on-line") unit there. PacifiCorp suggests one for gear beside arc
  welders, or a circuit of the welder's own from the main panel (fact `up-welder`).
- **It protects its own outlets only.** If lights dim when a welder strikes, call an electrician.
- **Date each battery.** Lead-acid lasts three to five years, and half that for each 8 °C hotter
  than 25 °C (fact `up-battery`). Eaton claims 8 to 10 years for lithium (fact `up-eaton`).
- **Connect the shutdown.** Without software or a network card, the server drops when the battery
  does. Shut down guests, then hosts, then storage, and start while the battery still holds twice
  the time a timed shutdown took. PowerChute Business Edition gave way to Serial Shutdown (fact
  `up-pcss`). Network Shutdown needs a subscription from version 5.0 to shut down virtual machines,
  and not for the host alone (fact `up-pcns`).

**On a machine tool,** a UPS carries the control, not the drives or the spindle (fact `up-cnc`). Ask
the maker first, and have an electrician wire it. The cabinet then holds live power after the main
disconnect is off, so add the UPS to the lockout steps. OSHA wants stored energy made safe (fact
`up-loto`).

### Generators

- **A portable one feeds cords, not the panel,** outdoors, and at least 20 feet from doors, windows
  and vents (fact `up-20ft`). Anything wired to the building is an electrician's job, with the
  permit and the utility's say.
- **Size it for the UPS too.** Eaton says twice the UPS rating at 20 kVA and below. A UPS that won't
  accept the generator's power stays on battery until it drops (fact `up-eaton`). Test the pair.
- **Run it monthly under load.** Cummins says 30 minutes at 30% of rating or more (fact
  `up-gentest`). A generator the building code requires has its own schedule: ask the fire marshal.

### When power comes back

Expect a second drop, so wait some minutes. Then bring up the network, storage, servers and PCs, in
that order. Turn each machine off, by its maker's steps, while the power is out. OSHA makes
mechanical power presses wait for a start button (fact `up-restart`); don't assume others do.

### When the vendor's cloud is down

1. **Find out whose fault it is.** Try it from a phone on cellular. If you can't reach Microsoft's
   admin center, use its public status page (fact `up-status`).
2. **Don't change your own firewall, DNS or sign-in rules** while the vendor is fixing theirs.
3. **Go to the paper sheet at the time it names,** not when patience runs out.
4. **Claim, but don't count on it.** Microsoft's credits are the only remedy, cover only the service
   that failed and never lost revenue. The claim is due by the end of the next month (fact
   `up-sla`).

A second internet line does nothing here. What helps is a daily export of open orders, due dates and
stock to a file you can print. Ask an ERP vendor in writing for its uptime promise, exclusions,
claim steps and recovery time.

### Testing

| What | How often | How |
|---|---|---|
| Failover | Quarterly | Unplug the firewall's cable; then, separately, the line from the street |
| UPS | Twice a year | Its self-test, then a timed shutdown on battery, after hours with a backup made |
| Generator | Monthly | Under load, with the UPS on it |
| Paper way of working | Yearly | One hour, one order, real people |

Watch the clock, and check a call, a card payment, the ERP and the VPN each time.

### A customer's security questionnaire

- **Answer for today, and say what's in scope.** "No, due by March, owned by IT" beats a hopeful
  yes.
- **Attach proof for each yes:** a screenshot, a report, a test record.
- **Someone who can bind the company signs,** and keeps a copy to answer the next one. A contract
  that names a standard, or a government customer, goes to a lawyer first.

## Mistakes

- **Testing by unplugging the firewall's cable alone.** That's the one failure every firewall sees.
- **A double-ended cord into a wall outlet.** It can kill a line worker.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Generator hookup | No transfer switch, or run indoors | `BLOCKER` | Stop using it; call an electrician |
| Server shutdown | No software, or never timed | `BLOCKER` | Set up and time it |
| Failover test | Link only, or never broken at the street | `GAP` | Probe outside addresses; test |
| Batteries | No date, or past four years | `GAP` | Replace; write the date |
| Paper sheets | None, or only on the server | `GAP` | Write and print |
| Allowed addresses | Second line's address missing | `GAP` | Add it |

## Why

### Test the street side

- **The reason:** most failures leave the cable to the firewall lit, so a link check sees nothing.
- **What it costs:** a false switch when the address you test is down, so test two.
- **What others do:** Netgate tests cable, modem and outside line apart (fact `up-monitor`).

### Shut down, don't ride through

- **The reason:** runtime is short, and a long outage outlasts any small battery.
- **What it costs:** a program on each server, tested by pulling the plug.
- **When to choose differently:** a generator that's tested with the UPS.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `up-backfeed` | Backfeed travels far and kills | [OSHA 3286](https://www.osha.gov/sites/default/files/publications/OSHA3286.pdf) | Checked by hand, 2026-12-26: “unless a qualified electrician has properly installed the generator with a transfer switch” | 2026-12-26 | 2027-12-26 |
| `up-co` | Carbon monoxide builds up even with doors open | [OSHA 3286](https://www.osha.gov/sites/default/files/publications/OSHA3286.pdf) | Checked by hand, 2026-12-26: “Never use a generator indoors or in enclosed spaces” | 2026-12-26 | 2027-12-26 |
| `up-20ft` | Distance from openings | [NFPA tips](https://www.nfpa.org/-/media/project/storefront/catalog/files/safety-tip-sheets/generatorsafetytips.pdf) | Checked by hand, 2026-12-26: “at least 20 feet” | 2026-12-26 | 2027-12-26 |
| `up-route` | Two carriers, one path | [CISA, ten keys](https://www.cisa.gov/sites/default/files/publications/07202017_10_Keys_to_Public_Safety_Network_Resiliency_010418_FINAL508C.pdf) | Checked by hand, 2026-12-26: “only using one physical path (running in the same conduit)” | 2026-12-26 | 2027-12-26 |
| `up-probe` | SonicWall probes nothing until told to | [SonicWall](https://www.sonicwall.com/support/knowledge-base/how-to-configure-failover-when-there-are-two-or-more-wan-interfaces/kA1VN0000000GeH0AU) | "Succeeds Always (no probing)" and "Physical disconnection would rarely be a cause when the internet is lost" | 2026-12-26 | 2027-06-26 |
| `up-monitor` | A modem's address misleads; test three ways | [Netgate](https://docs.netgate.com/pfsense/en/latest/multiwan/test.html) | "unknowingly using a monitor IP address" and "phone line from the modem" | 2026-12-26 | 2027-06-26 |
| `up-meraki` | Slow on a soft failure; redirects fixed in 19.1.9 and 19.2.2 | [Meraki](https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Firewall_and_Traffic_Shaping/Connection_Monitoring_for_WAN_Failover) | "approximately five minutes for failover to occur" and "will mark 302 redirects as a success" | 2026-12-26 | 2027-06-26 |
| `up-starlink` | No inbound by default; ports 25 and 445 blocked out | [Starlink](https://starlink.com/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4) | Checked by hand, 2026-12-26: “does not allow inbound traffic” | 2026-12-26 | 2027-03-26 |
| `up-att` | Internet Air for Business may share addresses | [AT&T](https://www.att.com/device-support/article/147817/at&t/air-for-business-5g-gateway/) | "may use CGNAT, which can limit direct inbound connections" | 2026-12-26 | 2027-06-26 |
| `up-laser` | No laser printers | [APC](https://www.se.com/us/en/faqs/FA158812/) | Checked by hand, 2026-12-26: “does not recommend protecting laser printers with a UPS” | 2026-12-26 | 2027-12-26 |
| `up-eaton` | Load and runtime, generator size, lithium life; a maker's rules of thumb | [Eaton handbook](https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/backup-power-ups/eaton-ups-fundamentals-handbook-en-us-2025.pdf) | Checked by hand, 2026-12-26: “if you reduce the load by half, you triple the runtime” and “for 20 kVA and below, they should be two times larger” and “8-10 years” | 2026-12-26 | 2027-12-26 |
| `up-ridethrough` | 10 ms or more; distorted power wears a line-interactive battery | [Schneider paper 79](https://download.schneider-electric.com/files?p_Doc_Ref=SPD_JSII-5YQSBR_EN) | Checked by hand, 2026-12-26: “may go to battery once or twice a day” | 2026-12-26 | 2027-12-26 |
| `up-welder` | A utility's advice on arc welders | [PacifiCorp](https://www.pacificpower.net/content/dam/pcorp/documents/en/pp-rmp/power-quality-standards/1C_6_1_PF.pdf) | Checked by hand, 2026-12-26: “serving the susceptible equipment with an on-line UPS” | 2026-12-26 | 2027-12-26 |
| `up-battery` | Lead-acid life, heat and load | [APC](https://www.se.com/us/en/faqs/FA158934/) | Checked by hand, 2026-12-26: “every 8°C (15°F) increase in temperature will cut the battery’s life in half” and “not to exceed 80%” | 2026-12-26 | 2027-12-26 |
| `up-pcss` | Replaces Business Edition; 1.6.1, 2026-11-26 | [Schneider](https://www.se.com/us/en/download/document/SPD-PCSS_WIN_EN/) | Checked by hand, 2026-12-26: “has replaced PowerChute Business Edition” | 2026-12-26 | 2027-03-26 |
| `up-pcns` | What needs paying for | [Schneider FAQ](https://download.se.com/files?p_Doc_Ref=SPD_PCNS_FAQ_EN) | Checked by hand, 2026-12-26: “A subscription is required for v5.0 and above for virtual and HCI environments” | 2026-12-26 | 2027-06-26 |
| `up-cnc` | One router maker's control UPS | [Thermwood](https://www.thermwood.com/twood_site/pages/tech_services/retro_pdfs/SuperControl/UPS.pdf) | Checked by hand, 2026-12-26: “only the control has reserve power” | 2026-12-26 | 2027-12-26 |
| `up-loto` | Lockout covers stored energy | [1910.147](https://www.law.cornell.edu/cfr/text/29/1910.147) | "all potentially hazardous stored or residual energy shall be relieved" | 2026-12-26 | 2027-12-26 |
| `up-restart` | Mechanical power presses only | [1910.217](https://www.law.cornell.edu/cfr/text/29/1910.217) | "require operation of the motor start button to restart the motor" | 2026-12-26 | 2027-12-26 |
| `up-gentest` | Monthly, loaded | [Cummins T-030](https://powersuite.cummins.com/sites/powersuite/files/2024-04/t030.pdf) | Checked by hand, 2026-12-26: “at least 30 minutes under not less than 30% rated load” | 2026-12-26 | 2027-12-26 |
| `up-status` | [status.cloud.microsoft](https://status.cloud.microsoft) works without signing in | [Microsoft](https://learn.microsoft.com/en-us/microsoft-365/enterprise/view-service-health) | "unable to sign in to the admin center" | 2026-12-26 | 2027-06-26 |
| `up-sla` | Microsoft's terms of 2026-12-01 | [Online Services SLA](https://www.microsoft.com/licensing/docs/view/Service-Level-Agreements-SLA-for-Online-Services) | Checked by hand, 2026-12-26: “Service Credits are your sole and exclusive remedy” and “including but not limited to lost revenue” | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| OSHA and CISA | Safety, routes | US government work |
| NFPA's tip sheet | Generator distance | © NFPA; one phrase |
| APC and Schneider, Eaton, Cummins, Thermwood | UPS and generators | All rights reserved; short quotes |
| PacifiCorp | Welders | All rights reserved; short quote |
| SonicWall, Meraki, Netgate, Starlink, AT&T | Failover, addresses | All rights reserved; short quotes |
| Microsoft | Status, credits | © Microsoft; short quotes |
