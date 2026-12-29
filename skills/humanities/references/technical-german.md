# German for machines and manuals

Read this for German on a machine: a manual, a warning label, a parts list, an electrical or
hydraulic print, a DIN drawing, a CE document, or checking an AI translation of any of them.

`german` takes the language in general, `reading-electrical-prints` and `reading-fluid-schematics`
in `mechanical-and-electrical-engineering` the symbols, and `engineering-drawings` in
`manufacturing` tolerances. Use a translation to understand a machine, not to replace the maker's
instructions.

## Rules

1. **Read in seven passes.** (1) The signal word, and the key at the front of the manual. (2) The
   verb: second, or last after *wenn, bevor, nachdem, dass*. A prefix splits off only when the verb
   is second or first: *Schalten Sie die Anlage ein*, but *bevor Sie die Anlage einschalten*. (3)
   Every order: *ist … zu*, *muss*, *darf nicht*, and infinitives in lists. (4) Long nouns, split
   from the right. (5) Noun phrases turned back into actions. (6) Numbers and units, read back
   against the original. (7) The trap words below.
2. **Have a qualified German reader confirm any step where a mistake could hurt someone:** lockout,
   pressure, lifting, electrical work, guarding. Better, get the maker's own English version.
3. ***Darf nicht* is must not. *Muss nicht* is doesn't have to** (fact `teg-darf`). Swapping them
   reverses a safety instruction.
4. ***Ist … zu* plus an infinitive is an order in a manual.** *Der Schalter ist zu sichern*: secure
   the switch. "Should be secured" is a wrong translation. With *leicht*, *schwer* or *nur mit* it
   says what's possible: *ist leicht zu öffnen*, easy to open. *Ist nicht zu öffnen* can mean either
   "must not" or "can't", so ask.
5. **VORSICHT means CAUTION only where the manual's key grades its signal words.** On a sign, or in
   an older manual, it's ungraded and can mark something lethal: *Vorsicht, Hochspannung!
   Lebensgefahr!* With no key, treat it as deadly. ACHTUNG has no fixed level either.
6. **The last part of a compound is the thing,** and gives the gender. *Druckbegrenzungsventil*:
   *Druck* (pressure) + *Begrenzung* (limiting) + *Ventil* (valve), a relief valve.
7. **The comma is the decimal point.** 0,05 mm is five hundredths, and 1.000 is a thousand. Rewrite
   both, then check each number against the original.
8. **Know which letters mean what.** *DIN* alone is a German standard, *DIN EN* the German edition
   of a European one, *DIN EN ISO* one identical to an international one (fact `teg-din`).
9. **One device can have two tags.** Newer German prints letter by function: *QA* a contactor or
   breaker, *KF* a relay, *BP* a pressure switch, *QM* a directional valve, *MM* a cylinder or motor
   (fact `teg-codes`). The same contactor may be *K1* on an old print and *QA1* on a new one.
10. **EU machine law changes on January 20, 2027** (fact `teg-date`), with no overlap (fact
    `teg-overlap`). Instructions may then be digital (fact `teg-digital`), with paper free if the
    buyer asks at purchase (fact `teg-paper`), and each country sets the language (fact
    `teg-language`). Where an amateur may use the machine, the essential safety information still
    comes on paper. A plant outside the EU gets what its contract and its own law require.

| German | English | If ignored |
|---|---|---|
| GEFAHR | DANGER | will cause death or serious injury |
| WARNUNG | WARNING | may cause death or serious injury (fact `teg-warnung`) |
| VORSICHT | CAUTION, in a graded manual only | may cause minor injury |
| HINWEIS | NOTICE | property damage |
| ACHTUNG | none fixed | often property damage. Check the key |

## A worked example (invented text)

> WARNUNG. Vor Beginn der Wartungsarbeiten ist der Hauptschalter auszuschalten und gegen
> Wiedereinschalten zu sichern. Erst nach erfolgter Druckentlastung dürfen die Verschraubungen
> gelöst werden. Der Systemdruck darf 160 bar nicht überschreiten. Anzugsdrehmoment: 22,5 Nm.

- **WARNUNG:** death or serious injury is possible.
- ***ist … auszuschalten und … zu sichern*:** two orders. Switch off the main switch, and lock it
  against being switched on again.
- ***Erst nach erfolgter Druckentlastung dürfen … gelöst werden*:** the fittings may be loosened
  only once the pressure has been released. *Erst nach* is the "only once", and *dürfen* the
  permission.
- ***darf 160 bar nicht überschreiten*:** must not exceed 160 bar, about 2,320 psi.
- ***22,5 Nm*** is 22.5 N·m, about 16.6 lbf·ft. Read as 225, it breaks the screw.

A translation saying "should be switched off" or "need not exceed" has failed. Ask the tool to list
every order and every number beside the German, and check that list.

## Words

- **Welding and cutting:** *die Schweißnaht* weld; *die Kehlnaht* fillet weld; *die Stumpfnaht* butt
  weld; *der Schweißzusatz* filler metal; *das Schutzgas* shielding gas; *die Einbrandkerbe*
  undercut; *der Brenner* torch; *die Schnittfuge* kerf; *der Grat* burr; *das Blech* sheet metal;
  *der Zuschnitt* blank.
- **Bending and machining:** *die Abkantpresse* press brake; *der Biegeradius* bend radius; *die
  Rückfederung* springback; *das Fräsen* milling; *das Drehen* turning; *der Vorschub* feed; *die
  Drehzahl* speed in rpm; *der Gewindebohrer* tap; *der Senker* countersink; *das Spannfutter*
  chuck.
- **Fluid power:** *der Druck* pressure; *das Rückschlagventil* check valve; *das Wegeventil*
  directional valve; *der Druckspeicher* accumulator; *der Schlauch* hose; *der Hub* stroke; *die
  Druckluft* compressed air; *die Drossel* throttle; *das Magnetventil* solenoid valve.
- **Electrical:** *die Spannung* voltage; *der Strom* current; *das Schütz* contactor; *der
  Schutzleiter* protective earth; *der Endschalter* limit switch; *die Klemme* terminal; *der
  Drehstrom* three-phase current; *der Frequenzumrichter* drive; *der Schaltplan* circuit diagram;
  *SPS* PLC; *NOT-HALT* emergency stop.
- **Drawings and parts:** *die Passung* fit; *das Spiel* clearance; *die Presspassung* press fit;
  *das Nennmaß* nominal size; *die Rauheit* roughness; *die Fase* chamfer; *die Welle* shaft; *die
  Dichtung* seal; *die Stückliste* parts list; *der Maßstab* scale; *der Schnitt* section; *die
  Streckgrenze* yield strength; *die Zugfestigkeit* tensile strength.

| Trap word | The trap |
|---|---|
| *Betreiber*, *Bediener* | The company that runs the machine and owes the legal duties; the person at the controls |
| *Mutter* | A nut. Plural *Muttern* for nuts, *Mütter* for mothers |
| *Nut* | A groove or keyway, never a nut |
| *Lager* | A bearing, and also a warehouse |
| *Spannung* | Voltage, and in mechanics stress, in N/mm² |
| *Leistung* | Power in kW, and in a contract a service |
| *Druck* | Pressure, compression, or printing |
| *das Schütz*, *der Schutz* | A contactor; protection |
| *Sicherung* | A fuse, a locking device on a bolt, or a data backup |
| *Erde*, *Masse* | Protective earth; chassis common. *Masse* is also mass, and Swiss for *Maße*, dimensions |
| *Bohrung* | The hole or bore. The drilling is *Bohren* |
| *vergüten* | On steel, harden and then temper. One dictionary says "anneal" |
| *Schraube* | A screw or a bolt |

## Mistakes

- **"Vorsicht only means a minor injury."** In a graded manual, yes. On a cabinet door, no: see rule
  5.
- **Citing January 14, 2027 for the machinery regulation.** The first printing said so. Two official
  bodies give January 20 after its correction.
- **"Paper manuals are abolished," or "an EU machine must come with an English manual."** Neither is
  true: see rule 10.
- **Taking the dictionary's first match.** For one term, compare a parallel text. EU law and many
  makers' manuals are free in both languages.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A translated safety step | "Should" for *ist … zu*, or "need not" for *darf nicht* | `BLOCKER` | Rules 3 and 4 |
| A translated number | A comma or point carried over | `BLOCKER` | Rule 7 |
| A translated manual in use | No qualified reader named | `GAP` | Rule 2 |
| Signal words | VORSICHT or ACHTUNG given a level with no key read | `GAP` | Rule 5 |

## Why

### Orders and numbers, listed beside the German

- **The advice:** pull out every order and number, and check them one by one.
- **The reason:** a fluent translation hides its worst errors. The sentence reads well with "should"
  in it, and with 225 for 22,5.
- **What it costs:** a few minutes a page.
- **When to choose differently:** for a brochure or an email, read it once and move on.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `teg-darf` | Must not | [Grimm Grammar, modal verbs](https://coerll.utexas.edu/gg/gr/vm_01.html) | "it is a prohibition" | 2026-12-29 | 2029-12-29 |
| `teg-din` | DIN EN ISO | [DIN, the ABC of standardization](https://www.din.de/resource/blob/64110/4fc022c18dc8d69b50632fb7980a8f76/1x1-data.pdf) | "Deutsche Ausgabe einer Europäischen Norm, die mit einer Internationalen Norm identisch ist" | 2026-12-29 | 2028-12-29 |
| `teg-codes` | Two-letter tags | [PAL (IHK Stuttgart), exam guide, 2015](https://www.ihk.de/blueprint/servlet/resource/blob/2994434/914ad60d158257e8a2797fba2530f546/referenzkennzeichnungen-in-pal-pruefungen-11-2015-data.pdf) | "Referenzkennzeichnung, Haupt- und Unterklassen nach DIN EN 81346-2" | 2026-12-29 | 2027-12-29 |
| `teg-date` | January 20, 2027 | [EU-OSHA on Regulation 2023/1230](https://osha.europa.eu/en/legislation/directive/regulation-20231230eu-machinery) | "The Regulation applies from 20 January 2027." | 2026-12-29 | 2027-01-20 |
| `teg-overlap` | No transition | [DGUV Test](https://dguv.de/dguv-test/prod-testing-certi/conform-prod/machinery/eu-maschinenverordnung/index.jsp) | "There is no transitional phase during which either of the two legal texts can be applied." | 2026-12-29 | 2027-01-20 |
| `teg-digital` | Digital instructions | [Regulation (EU) 2023/1230](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1230) | "The instructions may be provided in a digital format." | 2026-12-29 | 2027-12-29 |
| `teg-paper` | Paper on request | [Regulation (EU) 2023/1230](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1230) | "the manufacturer shall provide the instructions for use in paper format free of charge within one month" | 2026-12-29 | 2027-12-29 |
| `teg-language` | The country sets the language | [Regulation (EU) 2023/1230](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1230) | "in a language which can be easily understood by users, as determined by the Member State concerned" | 2026-12-29 | 2027-12-29 |
| `teg-warnung` | WARNUNG: may | [One maker’s key, in German and English](https://infosys.beckhoff.com/content/1033/c9900-u330/10843598091.html) | "Disregarding the safety notice may lead to death or serious injuries." | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Regulation (EU) 2023/1230; EU-OSHA | EU machine law | EU reuse terms |
| [Ding dictionary](https://ftp.tu-chemnitz.de/pub/Local/urz/ding/de-en/de-en.txt.gz) 1.9, TU Chemnitz | Checking terms, one by one | GPL 2 or later; no entries copied |
| DIN, DGUV Test, PAL and one maker’s safety key | Standards, tags and signal words | Copyrighted, short quotes |
| Grimm Grammar, University of Texas | *dürfen* | CC BY 4.0 |

*Abkantpresse*, *Drehen*, *NOT-HALT* as against *NOT-AUS*, *K1*, and *vergüten* as harden and temper
are from memory. The signal-word table follows one maker's key; ANSI's and ISO's label standards are
sold and weren't read. A further EU change, making the declaration of conformity digital, was signed
on 2026-12-16 and not yet published when checked. For CE duties, ask a lawyer or a conformity body.
