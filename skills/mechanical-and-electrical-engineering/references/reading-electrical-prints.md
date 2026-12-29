# Reading electrical prints

Read this for reading a machine's electrical print: ladder diagrams, wiring diagrams, one-lines,
tags and wire numbers, relay contacts, emergency-stop circuits, US and IEC styles, and what an AI
tool gets wrong when it reads one.

`reading-fluid-schematics` takes air, gas, coolant and hydraulics, `plc-and-machine-networks` the
controller and the network, `tracing-a-machine-fault` where to put the meter, and
`machine-upkeep` faults that come and go. `engineering-drawings` takes part drawings.

## Rules

### Before the first wire

1. **Check that it's this machine's print.** Match the model, serial number, revision and options.
   Look for pen marks in the cabinet's own copy: they're often the only record of a change.
2. **Read the legend and notes first** (fact `ep-legend`). IEC's symbol database alone holds more
   than 1,500 symbols (fact `ep-60617`), so nobody knows them all by sight.
3. **Know which drawing you're holding.** They answer different questions:

   | Drawing | Tells you | Doesn't tell you |
   |---|---|---|
   | Schematic, ladder or elementary | What makes what happen | Where anything is |
   | Wiring diagram | Which terminal each wire lands on | The order things happen (fact `ep-wiring`) |
   | One-line | How power is fed, one line for three phases | The control circuit (fact `ep-oneline`) |
   | Panel layout | Where a device sits | How it's wired |

### Finding your way

4. **Follow the tag.** A coil and all its contacts carry the same one, however many sheets apart
   (fact `ep-tag`). On many US prints the tag starts with a line number: 403CR is the relay drawn
   on line 403.
5. **Go from the coil to its contacts by the list beside it.** A coil marked `NO 206, 209` has
   normally open contacts on lines 206 and 209 (fact `ep-xref`). For what makes a contact move,
   go the other way, to its coil.
6. **Check a cross-reference at both ends.** "To 402" must be met by "from 517" on line 402. They
   go stale when a sheet is redrawn: one machine's print sent four of its safety wires to
   lines that held something else.
7. **On most prints a wire keeps its number until it passes through a device,** so the same number
   is meant to be the same point. Measure at both ends: two voltages on one number is a broken wire
   or a loose terminal. Some IEC prints number each conductor instead.

8. **IEC prints often have no line numbers.** References give sheet and column, as in 5.3 or 5/3. A
   tag puts its aspect first: `=` for function, `-` for the device, `+` for where it is (fact
   `ep-aspects`), so `+A1-K4` is device K4 in cabinet A1.

### What the symbols assume

9. **Contacts are drawn with the coil off,** unless the print says otherwise (fact `ep-rest`).
10. **Some limit switches are drawn held.** A guard switch may be a normally open contact that the
   closed door holds shut (fact `ep-held`). It looks closed on paper, and it isn't a normally
   closed contact.
11. **On an IEC control contact the two-digit number says what it is:** a last digit of 1 and 2 is
    normally closed, 3 and 4 normally open (fact `ep-terminals`). So 13-14 is normally open and
    21-22 normally closed. A changeover is 11-12-14, and A1 and A2 are the coil. **Single digits are
    the power poles,** 1-2, 3-4 and 5-6, all normally open. US NEMA numbers promise nothing.
12. **Two short parallel lines are a contact, not a capacitor,** on a US print.
13. **A jumper on the print can be right.** Makers draw one where an option would go. A jumper in
    the cabinet that isn't on the print is a finding: tell whoever is in charge of the machine.

### Power and safety circuits

14. **The main switch may not kill everything.** Some circuits are allowed to stay live with it off
    (fact `ep-excepted`), such as a cabinet light or outlet. Find them on the print, then test.
15. **Don't carry a wire color from one country to another.** From memory, blue can be a neutral on
    an IEC machine and a live DC control wire on a US one. Read the print's color table and test.
16. **An emergency stop may be two circuits.** With a safety relay, trace both channels through
    every button and rope, and back. The relay compares them (fact `ep-cross`). One channel dropping
    a master relay is an older design: report it, since one fault can defeat it.
17. **Then trace what the safety relay cuts.** It may stop the drives and leave the
    cabinet's power on. A stopped machine isn't a dead one.
18. **A relay that won't reset may be doing its job.** Where the contactors' normally closed
    contacts are wired back to it, it checks them first (facts `ep-edm` and `ep-feedback`), so a
    welded contactor shows up as "won't reset". Where they aren't wired, it resets with one welded.

### When an AI tool reads the print

Today's models describe a sheet well and trace its wires badly. On real circuit-board schematics
the best one found about a quarter of the connections (fact `ep-ai-nets`). No published test covers
machine ladder prints, so treat these as the working method:

19. **Take the words out of the PDF first.** When the text came from the drawing program, tags and
    wire numbers come out exact. On a scan it's a guess by text recognition: check 8 against B and
    0 against O on the picture. A print drawn as lines has no text at all.
20. **Look at the sheet in overlapping pieces at full size, one piece at a time** (facts
    `ep-ai-tiles` and `ep-ai-pack`). Don't answer from one picture of the whole sheet.
21. **Write a row for each connection before drawing a conclusion:** from, wire number, to, sheet
    and line, sure or not sure. Then check every cross-reference at both ends.
22. **Never report a wire nobody saw.** Say "I can't read this junction". A person checks each row
    on the print before anyone acts on it.

### Worked example: the row method

A made-up relay on line 510 stops two drives:

| From | Wire | To | Where | Sure? |
|---|---|---|---|---|
| Safety relay 510SR, terminal 24 | 517 | Drive 1, enable input 1 | Sheet 5 line 517, sheet 4 line 402 | Yes, both ends agree |
| Safety relay 510SR, terminal 24 | 517 | Drive 2, enable input 1 | Sheet 5 says 411, found on 414 | Print error, note it |
| Safety relay 510SR, terminal 34 | 518 | Drive 1, enable input 2 | Sheet 5 line 518, sheet 4 line 404 | Yes |
| Safety relay 510SR, terminal 34 | 518 | Drive 2, enable input 2 | Sheet 5 says 413, found on 416 | Print error, note it |
| Main contactor 506CR, coil | 506 | Start relay 502CR, terminal 14 | Sheet 5 line 506 | Yes, and no stop contact in it |

The answer to "what does the emergency stop do?" comes from the rows: it removes both enable signals
from both drives. The main contactor's own row shows no stop contact, so the cabinet stays live.
Without that last row the answer would be "not traced", not "no".

## Mistakes

- **Looking in the cabinet where the schematic draws it.** Use the layout or wiring drawing.
- **Taking "no revision cloud" as "never changed".** Clouds often mark only the newest revision
  (fact `ep-cloud`).
- **Trusting a dark pilot light.** The bulb may be out.
- **Assuming one side of the control supply is grounded.** The print marks that ground as optional
  (fact `ep-ground`). Look at the transformer.
- **An AI's confident netlist.** It can look tidy, pass a rule check and still join the wrong wires.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Right print | Serial number, revision or options that don't match | `BLOCKER` | Get the right one from the maker |
| Safety circuit | An answer about an emergency stop that traced one channel, or didn't say what stays live | `BLOCKER` | Rules 16 and 17 |
| Cross-references | "To" and "from" that disagree | `DRIFT` | Note it on the print, tell its owner |
| Undrawn jumper | In the cabinet and not on the print | `BLOCKER` | Stop, and ask before removing it |
| AI reading | Connections with no sheet and line, or none marked unsure | `GAP` | Rules 19 to 22 |

## Why

### Check cross-references at both ends

- **The advice:** confirm "to" against "from" before trusting either.
- **The reason:** a print is redrawn sheet by sheet, and the other sheet's numbers don't follow
  unless software links them.
- **What others do, and why:** drawing software keeps both ends in step, so its users skip this.
  Prints edited by hand, or as plain lines, have no such link.
- **What it costs:** a minute for each wire that leaves the sheet.
- **When to choose differently:** never on a safety circuit. Elsewhere, when nothing depends on it.

### One row for each connection

- **The advice:** list the connections before explaining the circuit.
- **The reason:** an explanation hides a guess. A row with a sheet and line can be checked in
  seconds. In one benchmark the best model redrew a circuit better when handed the true connections
  (fact `ep-ai-netlist`): it didn't test whether listing them first helps.
- **What others do, and why:** they ask for a summary, which reads well and can't be checked.
- **What it costs:** time, and a table nobody keeps.
- **When to choose differently:** "what is this symbol?" needs no table.

### Name what stays live

- **The advice:** end every answer about a stop circuit with what still has power.
- **The reason:** people read "emergency stop" as "off".
- **What others do, and why:** many machines do drop the main contactor. Neither way can be assumed.
- **What it costs:** a sentence.
- **When to choose differently:** never.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ep-legend` | Legend first | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "notes and legend section must be reviewed before reading a drawing." | 2026-12-29 | 2028-12-29 |
| `ep-60617` | IEC's symbol count | [IEC 60617:2026](https://webstore.iec.ch/en/publication/2723) | "contains more than 1500 graphical symbols for use in electrotechnical diagrams" | 2026-12-29 | 2027-12-29 |
| `ep-wiring` | A wiring diagram shows place, not sequence | [Square D 0140CT9201](https://download.schneider-electric.com/files?p_Doc_Ref=0140CT9201&p_enDocType=Catalog&p_File_Name=0140CT9201.pdf) | "limited in its ability to completely convey the controller's sequence of operation." | 2026-12-29 | 2028-12-29 |
| `ep-oneline` | One line for three phases | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "even if it is a 3-phase system, each load is commonly represented by only a simple circle" | 2026-12-29 | 2028-12-29 |
| `ep-tag` | A relay's contacts share its tag | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "The number/letter code for each relay is carried by all associated contacts." | 2026-12-29 | 2028-12-29 |
| `ep-xref` | Coil and contact point to each other | [AutoCAD Electrical 2011](https://download.autodesk.com/us/support/files/ACAD_Elec_2011_GetStart.pdf) | "The coil is annotated with the line reference number of the new child contact" | 2026-12-29 | 2028-12-29 |
| `ep-rest` | Drawn with the coil off | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "in the de-energized state unless otherwise noted on the diagram." | 2026-12-29 | 2028-12-29 |
| `ep-held` | A switch the closed door holds shut | [EC&M, 2006-11-01](https://www.ecmweb.com/maintenance-repair-operations/article/20889049/the-beauty-of-half-splitting) | "Each door has a normally open limit switch that is held closed when the doors are closed." | 2026-12-29 | 2028-12-29 |
| `ep-terminals` | IEC contact numbers | [Square D 0140CT9201](https://download.schneider-electric.com/files?p_Doc_Ref=0140CT9201&p_enDocType=Catalog&p_File_Name=0140CT9201.pdf) | "2-digit numeric, 1st designates sequence, 2nd designates function (1-2 for N.C., 3-4 for N.O.)" | 2026-12-29 | 2028-12-29 |
| `ep-aspects` | IEC tag prefixes | [myElectrical, an engineer's notes](https://myelectrical.com/notes/entryid/24/iec-reference-designations) | "The prefix is used to construct single level designations" | 2026-12-29 | 2028-12-29 |
| `ep-edm` | Contactor checking is optional wiring | [SICK ReLy EMSS1](https://www.sick.com/media/docs/7/97/097/operating_instructions_rely_emss1_en_im0076097.pdf) | "Permanent external device monitoring can be implemented using external wiring." | 2026-12-29 | 2027-12-29 |
| `ep-ground` | The control ground is optional | [Square D 0140CT9201](https://download.schneider-electric.com/files?p_Doc_Ref=0140CT9201&p_enDocType=Catalog&p_File_Name=0140CT9201.pdf) | "(If used)" | 2026-12-29 | 2028-12-29 |
| `ep-excepted` | Some circuits stay live | [UL on NFPA 79](https://www.ul.com/resources/machine-supply-circuit-and-disconnecting-means) | "Excepted circuits are not disconnected by the machine supply circuit disconnect" | 2026-12-29 | 2027-12-29 |
| `ep-cross` | One safety relay's channel check | [SICK ReLy EMSS1](https://www.sick.com/media/docs/7/97/097/operating_instructions_rely_emss1_en_im0076097.pdf) | "A cross-circuit is detected on the safety capable inputs." | 2026-12-29 | 2027-12-29 |
| `ep-feedback` | Contactors checked before reset | [SICK ReLy EMSS1](https://www.sick.com/media/docs/7/97/097/operating_instructions_rely_emss1_en_im0076097.pdf) | "just before energizing the internal relay." | 2026-12-29 | 2027-12-29 |
| `ep-cloud` | A cloud marks the newest change | [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf) | "The cloud method indicates changes from the most recent revision only" | 2026-12-29 | 2028-12-29 |
| `ep-ai-nets` | The best model on real board schematics | [OmniSch, 2026-06-05](https://arxiv.org/abs/2604.00270) | "even the best LMM reaches only 27.44% net detection F1 and 25.07% net-name accuracy" | 2026-12-29 | 2027-06-29 |
| `ep-ai-tiles` | Full size, overlapping pieces | [arXiv 2610.09313](https://arxiv.org/abs/2610.09313) | "never zoom out, and overlap views by one object" | 2026-12-29 | 2027-06-29 |
| `ep-ai-pack` | Eight pieces in one request | [arXiv 2610.09313](https://arxiv.org/abs/2610.09313) | "recall on the 14 full sheets falls from 0.77 to 0.47" | 2026-12-29 | 2027-06-29 |
| `ep-ai-netlist` | A true connection list helps | [SCHetch, 2026-12](https://arxiv.org/abs/2612.19037) | "improving from 89.8% to 93.3% and from 83.4% to 92.0%, respectively." | 2026-12-29 | 2027-06-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [DOE-HDBK-1016/1-93](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1016-93_VOL1.pdf), 1993, archived | US print conventions | US government work, quoted briefly |
| [Square D *Wiring Diagram Book*](https://download.schneider-electric.com/files?p_Doc_Ref=0140CT9201&p_enDocType=Catalog&p_File_Name=0140CT9201.pdf), 1993 | Drawing types and terminals | Copyrighted, short quotes |
| [SICK ReLy EMSS1 instructions](https://www.sick.com/media/docs/7/97/097/operating_instructions_rely_emss1_en_im0076097.pdf), 2024 | One safety relay's behavior | Copyrighted, short quotes |
| arXiv papers in the table | What AI models get wrong | Each paper's own, short quotes |

The text of NFPA 79, IEC 60204-1, IEC 60617 and IEC 81346 is sold and wasn't read. The two US symbol
sources are from 1993. Rules 1, 7, 12, 13, 17, 19 and 22, and the sheet-and-column
references, are this module's judgment.
