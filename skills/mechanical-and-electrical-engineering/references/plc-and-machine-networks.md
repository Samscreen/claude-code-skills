# PLCs and machine networks

Read this for matching a wire on a print to an input, output or bit; reading ladder logic; sinking
and sourcing; a saved PLC program; safe torque off and emergency stops in a control system; and
EtherCAT or another machine network that drops a device.

`reading-electrical-prints` takes the print itself and `tracing-a-machine-fault` the meter. The
office side of a machine's network is `shop-floor-network` in `operations`.

## Rules

### From the wire to the bit

1. **Match card, slot and point on the print to the address in the program.** Then follow the
   signal. For an input: voltage at the terminal, the point's light, the bit. For an output, the
   other way: the bit, the light, the terminal. The fault lies right before the first one that's
   wrong.
2. **A ladder contact tests a bit. It isn't a picture of the switch** (fact `pn-contact`).

   | In the program | True when the bit is |
   |---|---|
   | Normally open contact | 1 |
   | Normally closed contact, drawn with a slash | 0 |

3. **So a healthy stop button often looks "wrong".** It's wired normally closed, so its input is on
   while nobody presses it, and the program tests it with a normally open contact. A broken wire
   then reads as a stop. Don't "correct" it.
4. **An output light may show the command, not the voltage.** A card's lights can sit on its logic
   side (fact `pn-light`, for inputs). Measure at the terminal with the load connected: a
   solid-state output can leak enough to fool a meter when nothing is.
5. **The classic PLC reads inputs, solves the program, then writes outputs, over and over** (fact
   `pn-scan`). A pulse shorter than one pass can be missed. Some controllers update inputs on a
   clock of their own, from memory Rockwell's Logix family among them, so an input can change
   partway through a pass.

### Sinking and sourcing

6. **They apply to DC only** (fact `pn-dc`). Sinking gives a path to the supply's negative side,
   sourcing to its positive.
7. **A sensor and its input must be one of each** (fact `pn-pair`). A PNP sensor sources, so it
   needs a sinking input. An NPN sensor sinks, so it needs a sourcing one.
8. **Go by the wiring figure, not the word.** Makers don't all mean the same thing by "sourcing
   input".

### Reading a saved program

9. **Compare the saved file with what's in the machine before trusting it.** It shows the logic
   someone meant. It doesn't show wiring, what is forced now, kept values, or settings held in a
   drive or a safety controller.
10. **A program read out of the controller can come back with no names or comments** (fact
    `pn-names`). Get the original project from whoever built the machine, and back it up.
11. **Look for forced values first.** A forced point ignores the program (fact `pn-force`), so live
    logic that makes no sense may only be forced. List every one. **Removing one can start motion:**
    an authorized person does it, with motion power isolated and everyone clear.
12. **Name the language.** The standard's current edition has ladder, function block and structured
    text, and sequential function chart to arrange them in steps (fact `pn-languages`). Older
    machines may use others.
13. **Never change a machine's program to find a fault,** or upload, download or go online because
    an AI tool said so. Reading a copy is safe. A download can stop or start the machine.

### Safe stops

14. **Safe torque off isn't "off".** The drive's main circuits stay live (fact `pn-sto`). It's never
    a lockout. After lockout the drive is still charged: wait the time on its label, then have its
    DC bus tested before anyone touches it or its motor (facts `tf-wait` and `tf-capacitor`).
15. **It doesn't brake.** The motor coasts (fact `pn-coast`), and a vertical axis can fall unless
    something holds it.
16. **It usually has two inputs, and losing only one is a fault,** on the drive read here (fact
    `pn-sto-two`). Measure both at the drive. One missing means its wire or contact. Both good means
    the drive's own circuit.
17. **An emergency stop shouldn't run through an ordinary PLC** (fact `pn-estop`). It's hardwired,
    or goes to a controller rated for safety.
18. **Stop categories aren't safety categories** (fact `pn-categories`). Stop category 0 means power
    removed at once. A safety category says how well the circuit survives its own faults.

### When a network device drops out

19. **For `WcState`, zero is good.** Beckhoff's flag is 0 when the data is valid and 1 when it isn't
    (fact `pn-wc-zero`). The raw working counter is the reverse: 0 there means nobody answered.
20. **A bad one doesn't name the culprit** (fact `pn-wc-who`). Check each device's state: 8 is
    normal running. In Safe-Op, inputs are read and outputs aren't written (facts `pn-op` and
    `pn-safeop`).
21. **While it's bad, inputs freeze at their last value** (fact `pn-freeze`). A live-looking number
    can be old, so look at `WcState` before believing any input.
22. **Read the topology for where errors begin.** Red circles mark damaged frames, by port (fact
    `pn-crc`). Go to the first device in the chain that shows them, then to the cable on the port
    that shows them.

### Worked example: which device dropped?

A made-up line: coupler, input card A, drive B, drive C, in that order. The first alarm names C, C
no longer answers, and B shows damaged frames on the port that leads to it.

- Not proven: that C is bad. A good device with no link or no supply looks the same.
- Look first at the cable between B and C, its two plugs, and C's supply.
- Swap that cable for a known good one, with the machine stopped, locked out and its drives proven
  dead, and count clean hours. If the errors stay, C's sending side is as likely as B's receiving
  side: bypass or swap C, then B.

## Mistakes

- **Replacing the device in the first alarm.** The cable or device before it may have dropped it.
- **Editing the program because a contact "looks backward".** Rules 2 and 3.
- **Treating an output light as proof of power.** Rule 4.
- **Working on a motor with only safe torque off active.** Rule 14.
- **Reading `WcState` 0 as a fault.** Rule 19.
- **An AI tool that explains a program from a listing with no names** and guesses what `M12.3` does.
  Ask for the project, or mark each guess.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Emergency stop | Only an ordinary PLC bit between the button and the stop | `BLOCKER` | Hardwired or safety-rated, by the maker or a machine-safety engineer |
| Safe torque off | Used as a lockout, or with nothing holding a vertical axis | `BLOCKER` | Lock out power, wait, test the DC bus, block the axis |
| Forces | Any left on, or none recorded | `BLOCKER` | List them, and clear them by rule 11 |
| Saved program | No copy, or one never compared with the machine | `GAP` | Rules 9 and 10 |
| Network alarm | A part ordered from the first alarm alone | `DRIFT` | Rules 20 to 22 |

## Why

### The wire before the program

- **The advice:** check the wire before the program.
- **The reason:** the program has usually run for years. Wires, plugs and switches move and wear.
- **What others do, and why:** they open the laptop first, since the screen shows every point at
  once. That's quicker when the fault could be anywhere, as long as someone then checks the
  terminal.
- **What it costs:** opening the cabinet, which takes a qualified person.
- **When to choose differently:** right after a program change, start with the change.

### Compare before trusting a saved file

- **The advice:** confirm that the file is what the machine runs.
- **The reason:** a late change made at the machine never reaches the copy on the server.
- **What others do, and why:** a shop with version control on its PLC programs can go by the server.
- **What it costs:** a connection to the controller, which some makers lock.
- **When to choose differently:** to learn what the machine was meant to do, the file alone will do.

### Doubt inputs while the network is bad

- **The advice:** check the data is valid before using a value.
- **The reason:** a frozen reading looks healthy, so people chase the wrong thing.
- **What others do, and why:** well-written programs stop the machine on invalid data by themselves.
- **What it costs:** one more value to look at.
- **When to choose differently:** never while tracing a network fault.

## Facts

Most come from one maker's manual and describe that maker's product. Check yours.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pn-contact` | A contact tests an address | [AutomationDirect PLC Handbook, 2026](https://cdn.automationdirect.com/static/catalog/images/product-pdf/plc_handbook_2026.pdf) | "not whether the associated field device has normally open or normally closed physical contacts." | 2026-12-29 | 2028-12-29 |
| `pn-light` | Input lights may be on either side | [DL205 manual, ch. 2](https://cdn.automationdirect.com/static/manuals/d2user_04_17/ch2.pdf) | "either the logic side or the field device side of the input circuit." | 2026-12-29 | 2028-12-29 |
| `pn-scan` | The scan starts with the inputs | [AutomationDirect PLC Handbook, 2026](https://cdn.automationdirect.com/static/catalog/images/product-pdf/plc_handbook_2026.pdf) | "Detects the discrete on/off state" | 2026-12-29 | 2028-12-29 |
| `pn-dc` | DC only | [DL205 manual, ch. 2](https://cdn.automationdirect.com/static/manuals/d2user_04_17/ch2.pdf) | "sinking and sourcing terminology only applies to DC input and output circuits" | 2026-12-29 | 2028-12-29 |
| `pn-pair` | One of each | [DL205 manual, ch. 2](https://cdn.automationdirect.com/static/manuals/d2user_04_17/ch2.pdf) | "one must be wired as sourcing and the other as sinking." | 2026-12-29 | 2028-12-29 |
| `pn-names` | Blocks opened from a STEP 7 CPU | [Siemens STEP 7, 2017-04](https://cache.industry.siemens.com/dl/files/825/109751825/att_933142/v1/STEP_7_-_Programming_with_STEP_7.pdf) | "without symbols and comments." | 2026-12-29 | 2028-12-29 |
| `pn-force` | A force beats the program | [Siemens STEP 7, 2017-04](https://cache.industry.siemens.com/dl/files/825/109751825/att_933142/v1/STEP_7_-_Programming_with_STEP_7.pdf) | "fixed value that cannot be overwritten by the user program." | 2026-12-29 | 2028-12-29 |
| `pn-languages` | IEC 61131-3:2025's languages | [IEC's page](https://webstore.iec.ch/en/publication/68533) | "An additional set of graphical and equivalent textual elements named sequential function chart (SFC) is defined" | 2026-12-29 | 2028-12-29 |
| `pn-sto` | Safe torque off leaves voltage | [ABB ACS380 manual](https://library.e.abb.com/public/2a86caefc9a646d6ba6be02a51401d7c/EN_ACS380_HW_H.pdf) | "does not remove the voltage from the main and auxiliary circuits." | 2026-12-29 | 2027-12-29 |
| `pn-coast` | It doesn't brake | [Schneider Lexium 32s](https://product-help.se.com/docs/Machine%20Expert/V1.1/en/Lx32sDr/Lx32sDr/Engineering/Engineering-23.htm) | "coasts down without braking" | 2026-12-29 | 2027-12-29 |
| `pn-sto-two` | Losing one of two signals | [ABB ACS380 manual](https://library.e.abb.com/public/2a86caefc9a646d6ba6be02a51401d7c/EN_ACS380_HW_H.pdf) | "The loss of only one STO signal always generates a fault" | 2026-12-29 | 2027-12-29 |
| `pn-estop` | Emergency stop outside the PLC | [CLICK manual, ch. 3](https://cdn.automationdirect.com/static/manuals/c0userm/ch3.pdf) | "provide an emergency stop device that is wired outside the PLC and easily accessed by the machine operator." | 2026-12-29 | 2028-12-29 |
| `pn-categories` | Two kinds of category | [SICK, Guide for Safe Machinery, 2014](https://www.sick.com/media/docs/6/06/606/special_information_safety_guide_for_the_americas_en_im0032606.pdf) | "are not to be mistaken for the categories defined in ISO 13849-1." | 2026-12-29 | 2028-12-29 |
| `pn-wc-zero` | 0 is valid | [Beckhoff, EtherCAT diagnosis](https://infosys.beckhoff.com/content/1033/tcsystemmanager/1089009035.html) | "A value of 0 indicates a valid working counter and a value of 1 an invalid working counter." | 2026-12-29 | 2027-12-29 |
| `pn-wc-who` | It doesn't name the device | [Beckhoff, EtherCAT diagnosis](https://infosys.beckhoff.com/content/1033/tcsystemmanager/1089009035.html) | "one cannot determine the device that causes the problem with the help of this variable." | 2026-12-29 | 2027-12-29 |
| `pn-freeze` | Inputs hold their last value | [Beckhoff, WcState](https://infosys.beckhoff.com/content/1033/b110_ethercat_optioninterface/1984417163.html) | "Inputs freezes and show the last valid value." | 2026-12-29 | 2027-12-29 |
| `pn-op` | State 8 is normal | [Beckhoff, slave state](https://infosys.beckhoff.com/content/1033/ethercatsystem/1037004555.html) | "The Slave must be in OP (=8) when operating normally." | 2026-12-29 | 2027-12-29 |
| `pn-safeop` | Safe-Op | [Beckhoff, state machine](https://infosys.beckhoff.com/content/1033/tc3_io_intro/1446518411.html) | "Inputs are read, outputs are not yet written." | 2026-12-29 | 2027-12-29 |
| `pn-crc` | Red circles are frame errors | [Beckhoff, topology](https://infosys.beckhoff.com/content/1033/tc3_io_intro/1277974411.html) | "errors that have become apparent through the cyclic redundancy check." | 2026-12-29 | 2027-12-29 |

## Sources

Each maker's manual is copyrighted and quoted briefly, for how its own product behaves:
AutomationDirect, Siemens, ABB, Schneider, SICK and Beckhoff.

| Source | Used for | License |
|---|---|---|
| The manuals linked in the table | PLC, drive and network behavior | Copyrighted, short quotes |
| [IEC 61131-3:2025](https://webstore.iec.ch/en/publication/68533), its page only | The current languages | Copyrighted, one quote |

Rockwell's and the EtherCAT Technology Group's pages refused automated reading, so neither is cited.
Rules 1, 8, 9, 13 and 22, and the example, are this module's judgment.
