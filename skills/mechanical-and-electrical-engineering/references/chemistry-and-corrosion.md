# Chemistry and corrosion

Read this for the chemistry an engineer needs (moles, ppm, pH, reaction heat, what must never meet)
and for corrosion: rates, pits, mixed metals, chloride cracking, insulated pipe, concrete, zinc,
coatings, cathodic protection and treated water.

It builds on `engineering-calculations` (units), school algebra with logarithms, and
`thermodynamics-and-fluids` for heat balances. `engineering-materials` picks the alloy,
`fatigue-and-fracture` takes cracks that cycle, and `polymers-and-rubber` plastics. In
`manufacturing`, `fasteners-and-finishes` holds galvanizing, `shop-safety-program` the law.

## Rules

### The basics

- **A mole counts particles.** Moles = grams ÷ molar mass. Equations balance in moles, never in
  grams. The reactant that would make the least product runs out first.
- **Concentration:** in dilute water, 1 ppm = 1 mg/L = 1 g/m³. In air, ppm is by volume: ppm = mg/m³
  × 24.45 ÷ molar mass at 25 °C and 1 atm (29 CFR 1910.1000).
- **pH** is minus the log of hydrogen-ion activity. One unit is ten times.
- **Corrosion is a pair of reactions:** metal loses electrons (oxidation) at the anode, and oxygen
  or acid takes them (reduction) at the cathode. Break the metal path or the wet path and it stops.
- **Rates:** 1 mil a year (mpy) = 0.0254 mm/y.

### Chemicals that hurt people

1. **Read data sheet sections 2 (hazards), 4 (first aid), 6 (spills), 7 (storage), 8 (protection)
   and 10 (what it reacts with) before the job.** It covers the product, not your mixture. Strong
   acids, cyanides, reactive metals and unknown drums need a trained person.
2. **Never mix or store together:**

   | Keep apart | What happens |
   |---|---|
   | Bleach and any acid, cleaners included | Chlorine gas (fact `chc-mix`); the US ceiling is 1 ppm (29 CFR 1910.1000) |
   | Bleach and ammonia or amines | Toxic, sometimes explosive chloramines |
   | Acid and cyanide or sulfide | Lethal hydrogen cyanide or hydrogen sulfide |
   | Oxidizers (nitric acid, peroxide) and oil, solvent, rags | Fire or explosion |
   | Zinc or aluminum and strong acid or caustic | Heat and explosive hydrogen |
   | Water poured into strong acid | Boils and spits: add acid to water, slowly |

   If it happens, get out, keep others out and call emergency services.
3. **Never put your head in a closed steel tank.** Rusting uses up the oxygen, in about a week in a
   wet 2 m cube. It's a permit space: trained entrants, air tested first (29 CFR 1910.146).
4. **pH doesn't tell you how much alkali you need.** It counts free acid only. Dissolved metal and
   buffers take most of it, so titrate a sample.
5. **A colder reactor isn't a safer one while you're feeding it.** A slow reaction lets feed build
   up, and that must be avoided (fact `chc-accum`). Size the danger as if all of it reacts with no
   cooling: temperature rise = moles per liter unreacted × heat per mole ÷ heat capacity per liter.
   Interlock the feed to stirring and temperature.
6. **Never scale up a reaction by recipe alone.** Heat made grows with volume, heat lost with
   surface, and by Arrhenius' equation the rate outruns the cooling. A process-safety engineer needs
   calorimeter data.

### How fast, and what shape

7. **Weight loss gives thinning. Leaks come from pits.** Report both, with wetted area and days.
8. **A pit depth from one date can't give a life.** Depth follows P = k·Tⁿ, a fit, and it slows down
   more than weight loss does (fact `chc-pit`). In 47 US soils, n ran from 0 to 0.92 (NBS Circular
   579, buried steel and iron only). So n = 1 is an early limit, and only if the pit began on day
   one. Pull coupons at three dates. A big wall also has a deeper worst pit than a coupon.
9. **In near-neutral water, oxygen's supply sets the rate, not the steel.** Plain, high-strength and
   wear steels rust alike when submerged. In an open tank the rate falls near boiling, as oxygen
   leaves; in a closed one it keeps climbing.
10. **A voltage gap says a pair can corrode, not how fast.** Under water, a big cathode on a small
    anode is the bad case: steel on stainless lost 0.31 mm/y at equal areas and 2.10 at ten to one,
    in the sea (fact `chc-area-ratio`). In rain only metal near the joint counts. Use the galvanic
    series for that water, not standard potentials, which ignore oxide films.
11. **Stainless fails by spots, not by thinning.** Rank grades by the pitting number, PREN = %Cr +
    3.3 × %Mo + 16 × %N, within one family only (fact `chc-pren`). Add 1.65 × %W for tungsten
    grades; some makers use 30 for nitrogen, so compare like with like. Crevices under gaskets or
    deposits start cooler than open faces, so design gaps out.
12. **Austenitic stainless with chloride and pull can crack with no warning.** It's commonest from
    50 to 150 °C of metal, but there's no safe floor: pool-hall air has cracked 304 at 26 to 32 °C
    (fact `chc-scc`). Never hang a load over people on 304 or 316 in pool air. The bulk water's
    chloride misleads: evaporation concentrates it. A corrosion engineer decides on pressure and
    overhead parts.
13. **Suspect insulated carbon steel from −12 to 175 °C** (fact `chc-cui`), and hotter lines that
    cycle or stand idle. It's worst where it passes through the dew point. Look at supports, cut
    jackets and low points. Never strip insulation or chip scale on a live line: scab can be all
    that holds.
14. **Three more to rule out:** hydrogen from acid, plating or sour gas cracks hard steel; bacteria
    pit steel in stagnant pipe and under deposits (IChemE, *Hazards 31*, paper 62); fast flow or
    grit strips the film at elbows. The first and last are shop practice.

### Zinc, concrete and soil

15. **Zinc's life is thickness over rate, and the category matters more than the coat.** For 85 µm,
    from the AGA's table of first-year rates (fact `chc-zinc`):

    | Category | Zinc, µm/y | Years to use it up |
    |---|---|---|
    | C3, urban or mild coast | 0.7 to 2.1 | 40 to 121 |
    | C4, industrial or near shore | 2.1 to 4.2 | 20 to 40 |
    | C5, severe | 4.2 to 8.4 | 10 to 20 |
    | CX, offshore | 8.4 to 25 | 3 to 10 |

    Don't choose the row by its name: the AGA puts Florida's coast in C3. First-year rates run high,
    so these lean short, in open air only.
16. **"No galvanizing above 60 °C" is half right.** Zinc can make steel the anode, but only with
    water contact, oxygen, bicarbonate or nitrate, and 60 to 82 °C, all together (fact
    `chc-reverse`). Soft water is the risk; dry air under 200 °C isn't.
17. **Zinc is safest from about pH 5.5 to 12.5.** One trade group allows 4, but still soft or acid
    water eats it, and so does copper runoff.
18. **Steel in sound concrete is passive until salt or carbonation gets in.** Where steel runs on
    into soil, the soil side is the anode: coat and isolate it. Soil is worst with low resistivity,
    salts or stray current.

### Stopping it

19. **In order: drain it, change the environment, choose the metal, coat it, protect with current.**
20. **A coating is only as good as what's under it.** Take off scale, oil, rust and the salts you
    can't see, round the edges, match the profile to the primer, and keep steel 3 °C over the dew
    point (common practice).
21. **Pickle weld tint; passivating isn't enough** (see `fasteners-and-finishes`). Pickling acid
    often holds hydrofluoric acid, which can kill through the skin: trained crew, calcium gluconate
    gel at hand. Any splash is an emergency even if it doesn't hurt yet (fact `chc-hf`): rinse, gel,
    ambulance.
22. **Cathodic protection: name the electrode, and take out the drop.** −0.85 V holds against
    copper/copper sulfate. In seawater against silver/silver chloride it's −0.80 V (fact `chc-cp`).
    A reading with current on includes voltage lost in the water or soil. Read the moment it's off,
    or work the loss out where anodes can't be disconnected; regulated pipelines follow their own
    rule. Too much harms too: coatings lift past −1.1 to −1.2 V against copper/copper sulfate,
    current off. Steel over 550 MPa yield can crack from hydrogen sooner, so in seawater its limit
    is usually −0.83 to −0.95 V against silver/silver chloride (fact `chc-overcp`). Nothing above
    the waterline is protected.
23. **Water treatment, in short:** boilers take out hardness and oxygen; cooling towers balance
    scale, corrosion and growth, *Legionella* included. Cycles = makeup ÷ blowdown. Going from 3 to
    6 saves a fifth of the makeup and doubles the chloride.

### Which rate method, and where it stops

| Method | Good for | Stops when |
|---|---|---|
| Weight loss | Mean thinning over weeks | Pits, cracks, short upsets |
| Corrosion current (Faraday's law) | Fast trends | Pits; wrong electron count |
| Ultrasonic thickness | Remaining wall | Pits smaller than the probe |

### Worked examples

Each is solved two ways, with made-up numbers.

- **1.0 L of 20% hydrochloric acid (density 1.10) reaches 5.0 L of 6% bleach (1.08)** in a 60 m³
  room. Acid 6.03 mol, hypochlorite 4.35 mol; the reaction takes two acids each, so acid limits:
  3.02 mol of chlorine, 73.8 L, **1,230 ppm**. By mass, 3,565 mg/m³ gives the same.
- **A 50 × 25 × 3 mm coupon loses 1.85 g in 60 days,** deepest pit 0.42 mm. Mean 0.485 mm/y (19
  mpy), or 41.8 µA/cm² by Faraday's law. For a 6 mm wall the mean says 12 years. The pit says 2.3
  years at n = 1 and 34 at n = 0.5. A pit that began at day 30 says 1.2. So the life isn't known:
  check the wall now with ultrasonics, and again within months.
- **1,000 L of rinse at pH 2 with 3 g/L of iron(II).** pH alone asks for 0.4 kg of caustic. The iron
  takes 4.3 kg more, so **4.7 kg**. Air turning it to iron(III) doesn't change that, since the
  oxidation uses up acid; iron that arrives as iron(III) needs 6.8. Stop on the pH meter, not the
  sum.

```python
F, YEAR = 96485.33, 365.25 * 86400  # C/mol, s
area = 2 * (5 * 2.5 + 5 * 0.3 + 2.5 * 0.3)  # cm2
rate = 1.85 / 7.87 / area * 10 / (60 / 365.25)  # mm/y, from weight
amps = 1.85 / 55.845 * 2 * F / (60 * 86400) / area  # A/cm2
faraday = amps * 55.845 / (2 * F * 7.87) * 10 * YEAR
assert abs(rate - faraday) < 1e-9 and abs(rate - 0.485) < 0.001
years = [(6 / 0.42) ** (1 / n) * 60 / 365.25 for n in (1, 0.5)]
assert 2.3 < years[0] < 2.4 and 33 < years[1] < 34
acid, iron = 1000 * 10**-2, 3000 / 55.845  # mol
caustic = (acid + 2 * iron) * 0.040
oxidized = (acid - iron + 3 * iron) * 0.040  # air uses one acid per iron
assert abs(caustic - 4.70) < 0.01 and abs(caustic - oxidized) < 1e-9
```

### Second checks

- What changed: water, flow, metal?

## Mistakes


- Test water left standing in stainless pipe.
- A −0.85 V reading taken as a pass with no electrode named.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Storage | Bleach beside acid, oxidizer beside oil | `BLOCKER` | Separate, with trays |
| Reaction | Scale-up with no heat data or feed interlock | `BLOCKER` | Rules 5 and 6 |
| Stainless | Wet, salty and stressed, hot or not, with no review | `BLOCKER` | Corrosion engineer |
| Rate | A life from mean loss where pits exist | `GAP` | Rule 8 |
| Protection | No electrode, or only current-on readings | `GAP` | Rule 22 |
| Units | ppm with no "by mass" or "volume" | `DRIFT` | State it |

## Why

### Give pits and mean rate separately

- **The advice:** report both, with dates, and no single life.
- **The reason:** the mean can say 12 years while one hole says 1.2.
- **What others do, and why:** divide wall by mean rate, since weighing is cheap.
- **What it costs:** a pit gauge.
- **When to choose differently:** acid that thins evenly.

### Doubt the category name

- **The advice:** pick the zinc or paint life from measured local rates.
- **The reason:** calling a C3 site C5 is out by about four times, and trapped wet is out the other
  way.
- **What others do, and why:** match the description, since it's handy.

- **What it costs:** a year of test plates.
- **When to choose differently:** cheap parts you can swap.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `chc-mix` | Bleach with acid | [NOAA CAMEO Chemicals](https://cameochemicals.noaa.gov/chemical/4503) | "on contact with acids, they produce highly toxic fumes of chlorine gas" | 2026-12-29 | 2028-12-29 |
| `chc-hf` | Hydrofluoric acid on skin | [University of Washington](https://www.ehs.washington.edu/system/files/resources/Focus_Sheet-HF.pdf) | "should receive immediate first aid and medical evaluation even if no pain is felt" | 2026-12-29 | 2028-12-29 |
| `chc-accum` | Unreacted feed is the hazard | [Steensma and Westerterp, 1988](https://ris.utwente.nl/ws/files/6435878/Steensma88thermally.pdf) | "strong accumulation of unreacted reactants must be avoided" | 2026-12-29 | 2028-12-29 |
| `chc-pit` | Pits slow more than weight loss | [Ricker, NIST, 2010](https://nvlpubs.nist.gov/nistpubs/jres/115/5/V115.N05.A05.pdf) | "the corrosion penetration rate tends to slow to a much greater extent with exposure time than the mass loss rate" | 2026-12-29 | 2028-12-29 |
| `chc-area-ratio` | Area ratio; table 5 has the rates | [Euro Inox, other metals](https://www.edelstahl-rostfrei.de/fileadmin/user_upload/ISER/downloads/Contact_with_Other_EN.pdf) | "It strongly influences the velocity of galvanic corrosion" | 2026-12-29 | 2028-12-29 |
| `chc-pren` | Limits of the pitting number | [IMOA duplex guide](https://www.imoa.info/download_files/stainless-steel/Duplex_Stainless_Steel_3rd_Edition.pdf) | "The PREN is useful for ranking grades within a single family of steels." | 2026-12-29 | 2028-12-29 |
| `chc-scc` | Stainless cracking at room warmth | [Euro Inox, swimming pools](https://www.edelstahl-rostfrei.de/fileadmin/user_upload/ISER/downloads/Safe_use_swimmingpools_EN.pdf) | "With temperatures in the range of 26−32 °C, the conditions are sufficient to initiate stress corrosion cracking" | 2026-12-29 | 2028-12-29 |
| `chc-cui` | Range under insulation; older articles stop at 149 °C | [Rockwool](https://rti.rockwool.com/siteassets/learnings/white-papers/CUI-testing-mineral-wool-with-corrosion-inhibitor) | "50–175°C (122–347°F) [2]. Thermal cycling from operations can accelerate oxidation and extend the CUI temperature range to processes operating as low as -12°C" | 2026-12-29 | 2028-12-29 |
| `chc-zinc` | A category's zinc rate | [American Galvanizers Association](https://galvanizeit.org/knowledgebase/article/hdg-corrosion-rates-for-iso-categories-c1-c5-x) | "C3 has a defined corrosion rate for zinc between 0.7 and 2.1 µm per year" | 2026-12-29 | 2027-12-29 |
| `chc-reverse` | When zinc and steel swap roles | [American Galvanizers Association](https://galvanizeit.org/knowledgebase/article/polarity-reversal) | "the water solution must also contain some bicarbonate or nitrate ions" | 2026-12-29 | 2027-12-29 |
| `chc-cp` | The seawater electrode's figure | [49 CFR 192, Appendix D](https://www.ecfr.gov/current/title-49/part-192/appendix-Appendix%20D%20to%20Part%20192) | "Silver-silver chloride half cell used in sea water: −0.80 volt." | 2026-12-29 | 2027-12-29 |
| `chc-overcp` | Too much protection on strong steel | [Norway's offshore regulator](https://www.havtil.no/contentassets/29e2662209804c23870d29941032717f/cathodic-protection-of-jack-up-rigs.pdf) | "a negative limit of potential in the range -0.83 V to -0.95 V" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules, NIST, NBS, NOAA, DOE | As cited, and tower savings | US government |
| AGA, IMOA, Euro Inox, IChemE, Rockwool, the rest | As cited | Short quotes |

Not read: ASTM, ISO, AMPP or API standards; the zinc table is the AGA's summary. Rules with no fact
are shop practice or my judgment. No licensed or academic expert has reviewed this.
