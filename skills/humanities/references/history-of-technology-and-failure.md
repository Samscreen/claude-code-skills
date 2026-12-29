# History of technology and failure

Read this for how machines, standards and factories came to be as they are, for what an accident
report really found (Challenger, Hyatt Regency, Therac-25, Tacoma Narrows, the 737 MAX), and for
using that history on a change you're about to make.

`ethics-and-responsibility` takes what to do about a danger you've found,
`mechanical-and-electrical-engineering` the calculation, and `machine-safety` in `manufacturing` the
guarding rules. History suggests questions. It doesn't approve a design: a structure, boiler, lift
or flight system needs a licensed engineer and the current code.

## Rules

**Ask five questions of any change.** Each comes from a report.

1. **What load, path or safeguard does this move, and who worked it out again?** At the Hyatt
   Regency hotel in 1981 a changed rod doubled the load on a connection.
2. **Was the original ever checked, or only assumed?** The Hyatt's original detail carried about 60%
   of what the city's code expected (fact `hot-hyatt`). At Quebec in 1907 the assumed dead weight
   was too low, and that alone was enough to condemn the bridge (fact `hot-quebec`).
3. **What is now protected by one sensor, one program or one person?** The 737 MAX's software could
   act on a single sensor (fact `hot-sensor`). The Therac-25 dropped the hardware interlocks that
   had covered the same software fault in the older machine (fact `hot-interlock`).
4. **Is it called safe because it's understood, or because it hasn't failed yet?** Before
   Challenger, NASA and its contractor accepted rising risk (fact `hot-escalating`), and Feynman
   answered them: a first shot that got off safely is no comfort for the next (fact `hot-feynman`).
5. **Who can stop it, and do they know what the doubter knows?** Challenger's deciders hadn't been
   told of the written advice against launching in the cold (fact `hot-unaware`).

**And three for telling the history.**

6. **Read the official report before you repeat the story.** The broken part is where a report
   starts. The rest is who approved it, who knew, and why the warning didn't stop work. Columbia's
   board gave the organization as much of the cause as the foam (fact `hot-culture`).
7. **Never name a single cause.** The Therac-25's investigators call the bug-only story misleading
   and dangerous (fact `hot-single`). After the 737 MAX, an inspector general found that the process
   had been followed, and that its gaps led to a serious misunderstanding of the software (fact
   `hot-process`). House staff found that the maker withheld crucial information too. So a followed
   process clears nobody by itself.
8. **Give the date a figure or a credit comes from.** Many famous "firsts" were corrected decades
   ago.

## A worked example

A cabinet shop's dust collector has a mechanical flap that shuts when a spark is detected, and a new
controller that can stop the fan. The flap sticks twice a month. Someone says to remove it: "the
controller has never missed."

- **1:** the flap stops a spark. The controller only stops air. **2:** nobody can find a test of the
  controller with a real spark. **3:** without the flap, one sensor and one program stand between a
  spark and the dust. **4:** "never missed" covers four months and no sparks. **5:** the owner
  signs, and hasn't heard any of this.
- **Decision:** the collector stays off until the flap is repaired and proven, since a safeguard
  that sticks isn't one. Then keep the flap, test the controller, and call a combustible-dust
  specialist. That's Therac-25, seen in time.

## Mistakes

- **"Eli Whitney invented interchangeable parts."** A science library calls it a myth (fact
  `hot-whitney`). The better American claim is John Hall's, at Harpers Ferry (fact `hot-hall`).
- **"A standard, once written, is in use."** At Baltimore's 1904 fire arriving crews' hoses didn't
  fit the hydrants (fact `hot-hose`). A century after the national standard that followed, 18 of the
  48 largest US cities had it.
- **"Ford paid five dollars a day so workers could buy the cars."** He was hiring about 53,000
  people a year to keep 14,000 (fact `hot-ford`).
- **"Deming created the Toyota system."** He taught statistics (fact `hot-deming`). Toyota traces
  its system to the loom of Sakichi Toyoda, whose son founded the car company, and its own way of
  making parts only as they're needed (fact `hot-toyota`).
- **"Tacoma Narrows shook at its natural frequency, like a wine glass."** The wind's vortices came
  at about 1 Hz and the bridge twisted at 0.2. Its own twisting made the forces that drove it (fact
  `hot-tacoma`). The name is flutter.
- **"Canada's iron rings are made from the fallen bridge."** The body that issues them says no (fact
  `hot-ring`).
- **"If you can't measure it, you can't manage it," said Deming.** He wrote the opposite (fact
  `hot-measure`). "Faster horses" isn't in Ford's writings either, as far as the quotation's
  researcher found.
- **"Human error caused it."** Most of these reports go further. Quebec's is the exception: it
  blames errors of judgment by two named engineers (fact `hot-judgment`). Even there, ask who gave
  two people the last word and nobody a check on them.
- **An AI tool's list of "lessons" with no report cited.** Ask for the report, the page and the
  sentence.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A safeguard removed or bypassed | No test of what replaces it | `BLOCKER` | Rules 1 and 3 |
| "It has never failed" | No count of the times it was put to the test | `GAP` | Rule 4 |
| A doubt raised | The decider hasn't heard it, or no date for an answer | `BLOCKER` | Rule 5 |
| An accident cited as a lesson | One cause, or no report | `DRIFT` | Rules 6 and 7 |

## Why

### The original, not only the change

- **The advice:** when something changes, check what it changed from.
- **The reason:** the Hyatt's changed rods get the blame, and the first design was already far too
  weak. Putting the original back, and calling it fixed, would have left it that way.
- **What it costs:** an old calculation to redo, often with nobody left who made it.
- **When to choose differently:** a like-for-like swap by the maker's part number needs the part
  checked, not the machine.

### Reports over retellings

- **The reason:** retellings keep the bug, the bolt or the villain, and drop the part you can use.
- **What to allow for:** reports are written with hindsight and sometimes under political pressure.
  One of the 737 MAX reports was written by a committee's majority staff, so read it beside the
  others. A handful of disasters isn't a sample either: nobody writes up the ignored warning that
  came to nothing.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `hot-judgment` | Two engineers' judgment | [Royal Commission, Quebec Bridge, 1908](https://archive.org/download/reportandplansa01schngoog/reportandplansa01schngoog_djvu.txt) | "The failure cannot be attributed directly to any cause other than errors in" | 2026-12-29 | 2029-12-29 |
| `hot-hyatt` | The original was too weak | [NBS Building Science Series 143, 1982](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf) | "60 percent of that expected under the" | 2026-12-29 | 2029-12-29 |
| `hot-quebec` | The dead weight alone | [Royal Commission, Quebec Bridge, 1908](https://archive.org/download/reportandplansa01schngoog/reportandplansa01schngoog_djvu.txt) | "to have required the condemnation of the bridge" | 2026-12-29 | 2029-12-29 |
| `hot-sensor` | One sensor | [House committee staff, 737 MAX, 2020](https://democrats-transportation.house.gov/imo/media/doc/final_boeing_737_max_report1.pdf) | "input from a single angle of attack (AOA)" | 2026-12-29 | 2029-12-29 |
| `hot-interlock` | Hardware had covered the fault | [Leveson, Turner, Therac-25, 1993](https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_5.html) | "but the machine included hardware interlocks that mitigated its consequences" | 2026-12-29 | 2029-12-29 |
| `hot-single` | Against one cause | [Leveson, Turner, Therac-25, 1993](https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_5.html) | "misleading and dangerous" | 2026-12-29 | 2029-12-29 |
| `hot-escalating` | Risk accepted step by step | [Rogers Commission, 1986, ch. 6](https://history.nasa.gov/rogersrep/v1ch6.htm) | "NASA and Thiokol accepted escalating risk" | 2026-12-29 | 2029-12-29 |
| `hot-feynman` | A success isn’t proof | [Rogers Commission, 1986, app. F](https://history.nasa.gov/rogersrep/v2appf.htm) | "the first shot got off safely is little comfort for the" | 2026-12-29 | 2029-12-29 |
| `hot-unaware` | Deciders weren’t told | [Rogers Commission, 1986, ch. 5](https://history.nasa.gov/rogersrep/v1ch5.htm) | "unaware of the initial written recommendation of" | 2026-12-29 | 2029-12-29 |
| `hot-culture` | The organization as a cause | [Columbia board, vol. 1, 2003](https://govinfo.library.unt.edu/caib/news/report/pdf/vol1/full/caib_report_volume1.pdf) | "had as much to do with this accident as" | 2026-12-29 | 2029-12-29 |
| `hot-process` | The process was followed | [DOT Inspector General, 737 MAX 8](https://www.oig.dot.gov/library-item/38302) | "led to a significant misunderstanding of the Maneuvering Characteristics Augmentation System" | 2026-12-29 | 2029-12-29 |
| `hot-whitney` | The Whitney myth | [Linda Hall Library](https://www.lindahall.org/about/news/scientist-of-the-day/eli-whitney/) | "a myth, unsubstantiated by any evidence whatsoever" | 2026-12-29 | 2029-12-29 |
| `hot-hall` | Hall at Harpers Ferry | [National Park Service](https://www.nps.gov/hafe/learn/historyculture/john-h-hall.htm) | "producing rifles with interchangeable parts" | 2026-12-29 | 2029-12-29 |
| `hot-hose` | Hoses that didn’t fit | [NISTIR 7158](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7158.pdf) | "hoses would not fit Baltimore" | 2026-12-29 | 2029-12-29 |
| `hot-ford` | Why the five-dollar day | [Ford, *My Life and Work*, 1922](https://www.gutenberg.org/cache/epub/7213/pg7213.txt) | "in order to keep a constant force of 14,000" | 2026-12-29 | 2029-12-29 |
| `hot-deming` | What Deming taught | [JUSE, Deming Prize](https://www.juse.or.jp/deming_en/award/) | "taught the basics of statistical quality control plainly and thoroughly" | 2026-12-29 | 2029-12-29 |
| `hot-toyota` | Toyota on its own system | [Toyota, Production System](https://global.toyota/en/company/vision-and-philosophy/production-system/) | "has roots tracing back to the automatic loom invented by Sakichi Toyoda" | 2026-12-29 | 2029-12-29 |
| `hot-tacoma` | Not plain resonance | [Ammann and others, 1941](https://resolver.caltech.edu/CaltechAUTHORS:20140512-105559175) | "very improbable that resonance with alternating vortices" | 2026-12-29 | 2029-12-29 |
| `hot-ring` | Not from the bridge | [Seven Wardens, Iron Ring FAQ](https://ironring.ca/faq-en/) | "the iron rings are not made from the failed Quebec Bridge" | 2026-12-29 | 2029-12-29 |
| `hot-measure` | What Deming wrote | [Deming Institute](https://deming.org/myth-if-you-cant-measure-it-you-cant-manage-it/) | "It is wrong to suppose that if you" | 2026-12-29 | 2029-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| US and Canadian official reports, in the table | What failed, and why it was allowed | Public domain |
| Leveson and Turner; Ammann and others | Therac-25; Tacoma Narrows | Copyrighted or open repository, short quotes |
| Ford at Project Gutenberg | His own reasons | Public domain in the US |
| Library, company and institute pages | Who did what first | Copyrighted, short quotes |

The bridge's two frequencies come from the 1941 report and Billah and Scanlan (1991), whose scan was
read too. The usual count of 114 dead at the Hyatt includes a later death and is from memory: the
report counts 113. The worked example is this module's own.
