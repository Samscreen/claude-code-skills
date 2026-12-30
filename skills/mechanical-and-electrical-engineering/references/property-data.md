# Property data

Read this for a number that describes a material: density, specific heat, conductivity, expansion,
emissivity, viscosity, vapor pressure or stiffness of a common metal, plastic, building material,
gas, liquid, oil or refrigerant, and for whether a number you found can be trusted.

`heat-transfer` and `thermodynamics-and-fluids` use these values, `engineering-materials` holds how
alloys get their strength, and `engineering-calculations` units and combining uncertainty. It builds
on `engineering-calculations` for units and on `probability-and-statistics` for typical against
minimum.

## Rules

1. **Name the exact thing first:** alloy, temper, product form, temperature, and for wood the
   moisture. "Copper" covers 391 W/m·K in electrical grade C11000 and 339 in the plumbing grade
   C12200 (facts `ppd-c110`, `ppd-c122`). A trace of phosphorus does that, and a table headed
   "copper" won't say.
2. **A typical value is a middle, not a floor.** Use it for weight, heat and stretch. Never use it
   for strength. An airliner part whose failure loses the structure needs a value that 99% of the
   metal beats, with 95% confidence (fact `ppd-basis`). Elsewhere, design to the specification's
   minimum. A mill certificate only shows the lot met it.
3. **Give a range, not a digit.** Handbook conductivity is good to about ±5% for a named pure metal,
   ±10% for a named alloy, ±20% for wood (fact `ppd-wood`), and worse for "steel" (fact
   `ppd-carbon`), cast iron, concrete and plastics (fact `ppd-poly`). The first two figures are this
   module's judgment, from the spreads below.
4. **Two tables that agree may be one table.** CoolProp and the NIST WebBook matched within 0.005%
   here for water and three refrigerants because they use the same equations. That checks your
   typing, not the physics.
5. **Ask whether an expansion coefficient is a slope or a mean, and from what temperature.** For
   structural steel the slope is 12.2 × 10⁻⁶/K at 20 °C and 14.4 at 300 °C (fact `ppd-steel`); the
   mean between them is 13.3. C11000 is listed at 9.4 × 10⁻⁶/°F to 212 °F and 9.8 to 572 °F.
6. **Reactions aside, only h and s differences count** (fact `ppd-ref`). Never subtract a
   value in one table or program from one in another. For R-134a the two common zeros lie 148 kJ/kg
   apart.
7. **Interpolate in the variable that makes the curve straight,** and don't extrapolate:

| Property | Straight when you plot | Error if you go linear |
|---|---|---|
| Vapor pressure | ln p against 1/T, in kelvin | Propane at 30 °C from 20 and 40: 2.2% high |
| Oil viscosity | log log(ν + 0.7) against log T | At 70 °C from 40 and 100: 64% high |
| Gas density | p/(RT), away from condensing | Never interpolate it |
| Gas viscosity, conductivity | T itself, over 50 K or so | Small |
| Metal conductivity, cp | T itself, inside one phase | Large near 735 °C in steel |

8. **Correct gases for pressure in the right place.** Away from condensing, viscosity μ, k and cp
   barely move up to about 10 bar. Density follows pressure, so kinematic viscosity ν and
   diffusivity fall with it. A table's ν for air at 1 atm is wrong by the pressure ratio in a
   compressed-air line.
9. **A fit is good only over its range.** NIST's cryogenic fits stop at 300 K (fact `ppd-fit`). A
   polynomial past its end gives nonsense without an error.

### Solids near 20 °C, typical

| Solid | ρ, kg/m³ | cp, J/kg·K | k, W/m·K | α, 10⁻⁶/K | E, GPa |
|---|---|---|---|---|---|
| Carbon steel, 0.1% C | 7,830 | 434–440 | 64 | 12.2 | 206–210 |
| Structural or 0.5% C | 7,830 | 440–465 | 53–54 | 12.2 | 205–210 |
| Stainless 304 | 8,000 | **471–500** | 14–15 | 15.4 | 200 |
| Aluminum 6061-T6 | 2,700 | 896–943 | 154–167 | 22.6 | 70 |
| Copper C11000 | 8,910 | 385–389 | 391 | 16.9 | 117 |
| Copper C12200 | 8,940 | 385 | 339 | 16.9 | 117 |
| Gray cast iron | 7,270 | **420–660** | **52–78** | — | — |
| Soda-lime glass | 2,500 | 750–880 | 0.94–1.1 | 8.3 | 72 |
| Concrete, stone mix | 2,240–2,400 | 900 | 1.3–2.9 | — | — |
| Softwood, 12% moisture, across grain | 540 | — | 0.13 | — | — |

Ranges run from Lienhard's textbook to the second source: NIST fits for 304, 6061 and copper, NIST
notes for steel, the copper association, a glass maker, and rotors measured in a 2021 paper for
iron. A dash means no free source was checked. α for steel, 304 and 6061 is the slope at 20 °C; for
copper a mean to 100 °C, for glass to 300 °C. As means to 100 °C, 304 is about 17 and 6061 23.6. In
structural steel k falls to 47 at 200 °C and 41 at 400 °C, while cp rises to 530 and 606. The wood
has specific gravity 0.48, dry mass over volume at 12% moisture; along the grain it conducts about
1.8 times as well.

**Plastics,** ρ, then k: acetal 1,420, 0.30–0.37; nylon 6/6 1,140, 0.25; polycarbonate 1,200, 0.19;
HDPE 960, 0.3–0.5; polypropylene 905, 0.2; PTFE 2,200, 0.25. cp runs from 1,050 (PTFE) to 2,260
(HDPE). Stiffness and expansion depend on grade, filler, moisture and time under load, so use the
maker's sheet.

**Emissivity:** polished aluminum 0.04–0.06, oxidized 0.20–0.33; polished copper 0.02, black oxide
0.76; polished steel 0.07–0.10, rolled 0.66, rusted 0.61–0.85; stainless polished 0.07–0.17, heated
0.5–0.7; concrete, water, oil paint 0.9; glass 0.84; aluminum paint 0.4.

**Resistivity:** annealed copper is 1.724 µΩ·cm at 20 °C and rises 0.393% per K (fact `ppd-iacs`).
"% IACS" is conductivity against that.

### Fluids

| At 20 °C, 1 atm | ρ, kg/m³ | cp, J/kg·K | k, W/m·K | μ, µPa·s |
|---|---|---|---|---|
| Water | 998.2 | 4,184 | 0.598 | 1,002 |
| Air, dry | 1.205 | 1,006 | 0.0259 | 18.2 |
| Nitrogen | 1.165 | 1,041 | 0.0255 | 17.6 |
| Oxygen | 1.331 | 919 | 0.0259 | 20.3 |

| Water boiling at | 20 °C | 60 °C | 100 °C | 140 °C | 180 °C |
|---|---|---|---|---|---|
| Pressure, kPa absolute | 2.34 | 19.9 | 101.4 | 361.5 | 1,003 |
| Heat of vaporization, kJ/kg | 2,454 | 2,358 | 2,256 | 2,144 | 2,014 |

Saturated liquid at 20 °C, kPa absolute and kg/m³: propane 836, 500; R-134a 572, 1,225; R-32 1,475,
981; R-410A 1,447, 1,083, at the start of boiling, since it's a blend. **Hydraulic oil,** ISO 46
with viscosity index 143: 46 cSt at 40 °C, 7.9 at 100 °C, 2,350 at −20 °C, 872 kg/m³ at 15 °C (fact
`ppd-oil`). ISO 46 fixes only the 40 °C value. A pressure cylinder of oxygen needs parts cleaned for
oxygen, and no table here covers that.

**Units:** 1 Btu/(h·ft·°F) = 1.7307 W/m·K, but 1 Btu·**in**/(h·ft²·°F) = 0.1442. Mixing them is a
factor of 12. 1 Btu/(lb·°F) = 4,187 J/kg·K; 1 lb/ft³ = 16.018 kg/m³; 10⁻⁶/°F × 1.8 = 10⁻⁶/K; 1 Mpsi
= 6.895 GPa.

### Where to look up more

| Source | Holds | Cost, license and limits, 2026-12-29 |
|---|---|---|
| NIST WebBook | Water, gases, refrigerants | Free to look up; copyrighted, so don't republish tables (fact `ppd-srd`) |
| CoolProp 8.2.0 | Fluids, in code | MIT license; SI units only |
| REFPROP 10.0 | Fluids and mixtures | $325; 10.1 and a higher price announced (fact `ppd-refprop`) |
| NIST cryogenic pages | Metals, plastics | Free; 4 to 300 K |
| NIST TN 1681 | Eurocode steel curves | Free; structural steel in fire |
| MMPDS-2026 | Aerospace minimums | Sold (fact `ppd-mmpds`); it replaced MIL-HDBK-5, free but frozen |
| Wood Handbook | Wood | Free, US government |

### Worked examples, with made-up numbers

**A steel pipe at 300 °C, installed at 20 °C.** Growth is 3.72 mm per meter from the curve. *Second
way,* adding up the slope, 12 + 0.008T, from 20 to 300: 3.72. Taking 12 × 10⁻⁶ "for steel" gives
3.36, 10% short, and taking the slope at 300 °C gives 4.03. A 40 m run hides 14 mm.

**Is 339 W/m·K right for copper tube?** 196 Btu/(h·ft·°F) × 1.7307 = 339. *Second way,* a metal's k
follows its electrical conductivity: 2.44 × 10⁻⁸ × 293 ÷ (1.724 × 10⁻⁸ ÷ 0.85) = 353, within 4%. A
textbook 398 would overstate the wall by 17%.

**Oil at 70 °C and at −20 °C,** checked against the maker's cold value:

```python
from math import exp, log, log10
def walther(T, a=(40, 46.0), b=(100, 7.9)):       # °C, cSt
    w = lambda v: log10(log10(v + 0.7))
    x = lambda t: log10(t + 273.15)
    f = (x(T) - x(a[0])) / (x(b[0]) - x(a[0]))
    return 10 ** 10 ** (w(a[1]) + f * (w(b[1]) - w(a[1]))) - 0.7
assert abs(walther(40) - 46) < 1e-6 and round(walther(70), 1) == 16.4  # linear says 27
assert abs(walther(-20) / 2350 - 1) < 0.01                            # maker's sheet
B = log(46 / 7.9) / (1 / 313.15 - 1 / 373.15)
assert round(46 * exp(B * (1 / 253.15 - 1 / 313.15))) == 617          # ln v on 1/T: 4x low
```

It worked for this oil. Below the pour point nothing here applies.

### Second checks

- Water: ρ about 1,000, cp about 4.2 kJ/kg·K, μ about 1 mPa·s. If your units fail that, stop.
- Gas density: p·M/(R·T) by hand.
- Metal: k ≈ 7.15 × 10⁻⁶ ÷ resistivity in Ω·m, near 20 °C, within about 10% for copper and iron; it
  read up to 16% high for 6061-T6 and 22% low for tungsten.
- E doesn't rise with strength. A "stiffer" high-strength steel is a mistake.

## Mistakes

- **Using 400 J/kg·K for 304's cp.** One respected textbook prints it; NIST's fit gives 471.
- **Reading a repeated number as confirmed.** Two well-known engineering books give glass E = 46
  GPa. A float-glass maker and the glass trade association give 72.
- **Quoting "k of 6061"** without the temper. One handbook's 180 fits the annealed metal; T6 is 154
  to 167.
- **Reading psig as absolute** in a vapor-pressure table.
- **Taking an AI tool's number with no source.** The usual slip is the right value for a near
  relative.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Strength | A typical or web value in a load calculation | `BLOCKER` | Specification minimum |
| Identity | "Steel", "copper", "46 oil" with no grade | `GAP` | Name grade, temper, temperature |
| Reference | h or s from two sources in one subtraction | `BLOCKER` | One source for both |
| Range | A fit used past its limits | `GAP` | Another source |
| Unit | k in Btu with no inch or foot shown | `GAP` | Write the full unit |
| Source | A value with no source or date | `DRIFT` | Cite it |

## Why

### Name a source beside every value

**The advice:** write the source, the temperature and the spread with the number. **The reason:**
the sources above differ by 15% to 50% on ordinary metals, and only the note shows it. **What others
do, and why:** they copy a value from memory, which is quick and usually near. **What it costs:** a
minute each. **When to choose differently:** when doubling the value wouldn't change the decision.

### Measure when it decides the design

**The advice:** when the answer turns on one property, test the lot you'll use. **The reason:** heat
treatment and trace elements move it more than tables show. **What others do, and why:** they add a
margin, since tests take weeks. **What it costs:** a sample and a lab's fee. **When to choose
differently:** when a margin is cheap.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ppd-c110` | C11000, 101% IACS | [Copper Development Association](https://alloys.copper.org/alloy/C11000) | "Thermal Conductivity Btu/ sq ft/ ft hr/ °F at 68°F 226" | 2026-12-29 | 2028-12-29 |
| `ppd-c122` | C12200, 85% IACS | [Copper Development Association](https://alloys.copper.org/alloy/C12200) | "Electrical Conductivity % IACS at 68°F 85 Thermal Conductivity Btu/ sq ft/ ft hr/ °F at 68°F 196" | 2026-12-29 | 2028-12-29 |
| `ppd-basis` | Aircraft strength basis | [14 CFR 25.613](https://www.ecfr.gov/current/title-14/section-25.613) | "99 percent probability with 95 percent confidence" | 2026-12-29 | 2027-12-29 |
| `ppd-wood` | Wood's spread | [Wood Handbook, 2021](https://research.fs.usda.gov/treesearch/62200) | "actual conductivities may vary by as much as 20%" | 2026-12-29 | 2028-12-29 |
| `ppd-carbon` | Carbon steel's spread | [Lienhard, v6.00](https://ahtt.mit.edu/) | "for carbon steels can vary greatly, owing to trace elements" | 2026-12-29 | 2028-12-29 |
| `ppd-poly` | Plastics' data | [Lienhard, v6.00](https://ahtt.mit.edu/) | "substantially less reliable than, say, those given in Table A.1 for metals" | 2026-12-29 | 2028-12-29 |
| `ppd-steel` | Slope of expansion | [NIST TN 1681](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1681.pdf) | "coefficient of thermal expansion may be obtained by differentiating" | 2026-12-29 | 2028-12-29 |
| `ppd-ref` | One state's h means nothing | [NIST REFPROP documentation](https://pages.nist.gov/REFPROP-docs/) | "The absolute values of enthalpy, entropy, and energy at a single state point are meaningless" | 2026-12-29 | 2028-12-29 |
| `ppd-fit` | The 304 fit's range | [NIST cryogenics](https://trc.nist.gov/cryogenics/materials/304Stainless/304Stainless_rev.htm) | "data range 4-300" | 2026-12-29 | 2028-12-29 |
| `ppd-iacs` | Copper's resistivity | [NBS Handbook 100](https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf) | "of standard copper to be 0.00393 at 20 °C" | 2026-12-29 | 2028-12-29 |
| `ppd-oil` | One ISO 46 oil, cold | [Shell Tellus S2 V 46 sheet](https://shell.com.qa/content/dam/shell/assets/en/qatar/documents/shell-tellus-s2-v-46.pdf) | "cSt ASTM D445 2350" | 2026-12-29 | 2027-12-29 |
| `ppd-srd` | NIST tables are copyrighted | [NIST, Standard Reference Data](https://www.nist.gov/srd/public-law) | "are copyrighted by the U.S. Secretary of Commerce" | 2026-12-29 | 2027-12-29 |
| `ppd-refprop` | REFPROP's next version | [NIST REFPROP](https://www.nist.gov/srd/refprop) | "There will be a price increase when v10.1 is released in December 2026" | 2026-12-29 | 2027-03-29 |
| `ppd-mmpds` | Current edition | [MMPDS](https://www.mmpds.org/) | "MMPDS-2026 is now available" | 2026-12-29 | 2027-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Lienhard, *A Heat Transfer Textbook*, v6.00 | Solids, plastics, emissivity | Authors' copyright, free; values cited |
| NIST TN 1681 and [TN 1907](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1907.pdf), cryogenic fits, WebBook; NBS Handbook 100 | Steel, 304, 6061, copper, fluids | Free; WebBook copyrighted |
| CoolProp 8.2.0 | Fluid values, computed here | MIT |
| [Pilkington](https://www.pilkington.com/-/media/pilkington/site-content/usa/window-manufacturers/technical-bulletins/ats-129---properties-of-soda-lime-silica-float-glass.pdf), [2021 rotor paper](https://mtl.uta.edu/files/2022/12/Jogineedi-SAE2021.pdf), glass association, Shell, copper association | Glass, cast iron, oil, copper | Read; values cited |

Not here: strength, fatigue, creep, friction, corrosion and food or oxygen approval. MMPDS and
REFPROP weren't bought. No licensed or academic expert in the field has reviewed this module.
