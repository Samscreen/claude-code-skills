# Verification: R39 spring steel wire, ASTM A227, A228 and A313 304, 0.030 to 0.500 in (2026-12-09)

Research for a small North American maker of replacement screen media and wear parts, called
"the fabricator" in the text. It ran 2026-12-09 in the owner's session, not from a claude.ai
prompt, and is filed here because the owner allowed the general research to be public
(`docs/decisions.md`, 2026-12-04). It builds on R33 to R38 and names where it found them wrong.
The receiving session swept it for document-sharing links, unofficial copies of standards and
company detail, and removed one link to a copy of a handbook.

| Claim | Status | Checked against (2026-12-09) |
|---|---|---|
| Everything | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Spring steel wire for hooks, springs and screens, 0.030 to 0.500 in (R39, 2026-12-09)

This report covers the spring-wire specifications a screen-media fabricator buys and bends from
0.030 to 0.500 in (0.76 to 12.7 mm): ASTM A227/A227M Class I and II (hard-drawn), A228/A228M
(music wire) and A313/A313M Types 302 and 304 (stainless spring wire), with A229 (oil-tempered)
and A510 high-carbon screen wire for comparison only. It adds to R33-FW (`2026-12-04-R33-forming-and-welding.md` §1), R38-SW
(`2026-12-05-R38-screen-wire-specs.md` §1) and R36-WSH (`2026-12-04-R36-wire-screen-hooks.md`)
and does not repeat them; section 14 lists where they are wrong or out of date.

**Source marking.** Keys in brackets resolve in [Sources](#sources); all were read 2026-12-09.
`[S]` marks a secondary source (distributor, spring maker quoting a standard, handbook, forum).
`[P]` marks a standard's own free preview pages as a licensed reseller (iTeh Standards) shows
them; they are the standard's text, but only its first pages. "(inference)" marks a conclusion
drawn here. **Needs the standard** marks a figure only in the paid text. ASTM's store pages say AI
use on ASTM standards is prohibited, so this report uses only abstracts, free previews and makers'
sheets, and quotes no more than short phrases.

---

## 1. Current editions and what each covers

| Spec, current edition | Title and scope | Diameter range | Source |
|---|---|---|---|
| ASTM A227/A227M-24 (updated 2024-04-18) | "Steel Wire, Cold-Drawn for Mechanical Springs": two classes for springs "not subject to high stress or requiring high fatigue properties" | 0.020 to 0.625 in (0.50 to 16.00 mm) | [A227s][A227p] |
| ASTM A228/A228M-18(2024)e1 (updated 2024-08-19) | "Steel Wire, Music Spring Quality": two types, for "high stresses or requiring good fatigue properties" | 0.004 to 0.283 in (0.10 to 7.2 mm); larger by agreement | [A228s][A228p] |
| ASTM A313/A313M-18(2025) | "Stainless Steel Spring Wire": austenitic, austenitic-ferritic and age-hardenable types, 302 and 304 among them | Table 5 starts "up to 0.009 in"; Gibbs lists 302 to 0.625 in [S] | [A313s][A313p][Gib302] |
| ASTM A229/A229M-24 (comparison) | Quenched (oil) and tempered, two classes, round and shaped; quality below A1000 and A230 | R38-SW gives tensile to 0.625 in | [A229s]; R38-SW §1.3 |
| ASTM A510/A510M-25 (comparison) | General requirements for carbon wire, 0.035 to 0.999 in; no tensile unless ordered | as stated | R38-SW §1.1 |
| ASTM A764-07(2026) | Metallic-coated hard-drawn spring wire, "coated at size and drawn to size": Type A aluminum, Type B zinc, Type C zinc-5% aluminum-mischmetal | Not found | [A764s] |

**A228 Types.** Type 1 is drawn from as-rolled or air-patented rod; Type 2 from patented rod or
wire, with air patenting "not allowed". Type 2 may replace Type 1, not the reverse [A228p]. A
purchase order that says only "A228" leaves the type to the mill (inference).

## 2. Chemistry

Weight percent; single values are maxima.

| Element | A227 | A228 | A229 (comparison) | A313 Type 302 | A313 Type 304 | SAE 1065 screen wire (comparison) |
|---|---|---|---|---|---|---|
| C | 0.45-0.85 | 0.70-1.00 | 0.55-0.85 | 0.12 | 0.08 | 0.60-0.70 |
| Mn | 0.30-1.30 | 0.20-0.70 | 0.30-1.20 | 2.00 | 2.00 | 0.60-0.90 |
| P | 0.040 | 0.025 | not found | 0.045 | 0.045 | |
| S | 0.050 | 0.030 | not found | 0.030 | 0.030 | |
| Si | 0.15-0.35 | 0.10-0.30 | 0.15-0.35 | 1.00 | 1.00 | |
| Cr | | | | 17.0-19.0 | 18.0-20.0 | |
| Ni | | | | 8.0-10.0 | 8.0-10.5 | |
| Source | [A227p] | [A228p] | R36-WSH, R38-SW | [A313p] | [A313p] | R38-SW §1.2 |

- A227 also limits carbon spread within a lot to 0.13 and manganese spread to 0.30 [A227p].
- Gibbs' 302 sheet prints "carbon 15% maximum"; the A313 table it cites says 0.12 [Gib302][S]
  [A313p]. Order to the standard, not the distributor's prose.
- 302 is the usual spring grade; 304 is "typically softer than T-302. Easier to form", and "Some
  302 will meet chemistry of 304 but not vice versa" [GibSS][S].

## 3. Minimum tensile strength by diameter

Ranges are minimum to maximum, ksi. The MPa column converts the A227 Class I minimum (1 ksi =
6.895 MPa). Intermediate sizes are interpolated in A227 [A227p].

| Diameter, in (mm) | A227 Class I | A227 Class II | A228 music | A313 302/304 | A229 Class I (comparison) | A227 I min, MPa |
|---|---|---|---|---|---|---|
| 0.029-0.031 (0.74-0.79) | 271-311 (0.029) | not found | 330-365 (0.030) | 285-315 | not found | 1,869 |
| 0.062-0.063 (1.57-1.60) | 237-272 | 273-308 [WCJ][S] | 293-324 (0.063) | 258-285 | 247-277 | 1,634 |
| 0.120-0.125 (3.05-3.18) | 210-241 (0.120) | 242-273 (0.120) [WCJ][S] | 261-288 (0.125) | 222-253 | 220-250 | 1,448 |
| 0.192 (4.88) | 192-221 | not found | 241-267 | 194-225 | 195-220 | 1,324 |
| 0.250 (6.35) | 182-210 | 211-239 [A227p] | 230-255 | 175-205 | 185-210 | 1,255 |
| 0.283 (7.19) | interpolate | interpolate | 223-248 [A228p] | 161-192 | interpolate | |
| 0.312 (7.92) | 174-200 | 201-227 | not covered | 155-186 | not found | 1,200 |
| 0.375 (9.53) | 167-193 | 194-220 | not covered | 145-175 | 180-205 | 1,151 |
| 0.438 (11.13) | 165-190 | 191-216 | not covered | 140-170 | not found | 1,138 |
| 0.500 (12.70) | 156-180 | 181-205 | not covered | 135-165 | 170-195 | 1,076 |
| Source, unless marked | [GibA227][S] | see note | [GibA228][S] | [Gib302][S], rows "over...to" | R38-SW §1.3 [S] | |

- **A227 Class II.** The preview gives 0.020 in at 324-364, 0.250 in at 211-239 and 0.625 in at
  171-194 ksi [A227p]. The 0.312 to 0.500 in rows come from a search engine's reading of older
  editions' previews and agree with the 2024 endpoints; treat them as unverified until checked
  against the standard. In every row found, the Class II minimum is the Class I maximum plus
  1 ksi (inference from the table).
- **A228 above 0.283 in:** tensile is "negotiated between purchaser and supplier" [A228p].
- **A313 Table 5** in the preview matches Gibbs row for row from 0.009 to 0.058 in [A313p]
  [Gib302]. Gibbs adds that straightened-and-cut 302 "may be reduced by 10%" from the table
  [Gib302][S].
- **Spring makers' summary** (E and G in Msi; maximum service temperature): A227 and A228,
  E 30, G 11.5, 250 °F; A313 302/304, E 28, G 10, 550 °F [Wermke][S]. Music wire is "not
  recommended for temperatures below 0 F or above 250 F" [GibA228][S].

## 4. Diameter tolerances

| Spec | Band, in | Tolerance, in | Source |
|---|---|---|---|
| A227 (and A229) | 0.020-0.028 / over 0.028-0.075 / over 0.075-0.375 / over 0.375-0.625 | ±0.0008 / ±0.0010 / ±0.0020 / ±0.0030 | [GibA227][S] |
| A228 | 0.004-0.010 / over 0.010-0.028 / over 0.028-0.063 / over 0.063-0.080 / over 0.080-0.250 | ±0.0002 / ±0.0003 / ±0.0004 / ±0.0005 / ±0.0010 | [GibA228][S] |
| A228 over 0.250 to 0.283 | | **Needs the standard** | |
| A313 302/304 | example: 0.040 in ±0.0008 | general requirements in A555; **Needs the standard** for the table | [GibSS][S]; R38-SW §1.1 |

Out-of-round limits were not found in any free source for these four specs.

## 5. Required tests

| Test | A227 | A228 | A313 302/304 |
|---|---|---|---|
| Tension | Yes; one specimen per 10 coils or part thereof, each heat tested, per A370 [A227p] | Yes [A228s] | Yes, Table 5 [A313p] |
| Wrap (mandrel = multiple of wire diameter d) | Class I: 1d (on itself) to 0.162 in, 2d over 0.162 to 0.312 in. Class II: 2d and 4d. Not applicable over 0.312 in; an alternative is agreed [WCJ][S]; preview text via search; **Needs the standard** | At least four close wraps; under 0.028 in: 1d; 0.028 to 0.256 in: 2d; over 0.256 to 0.283 in: 3d; no splits or fractures [A228p] | 0.162 in and under: on itself; over 0.162 in: mandrel 2d [A313p] |
| Torsion | Not found | Sizes 0.028 in and up, per A938; minimum twists in 100d: 25 (0.028-0.079 in), 20 (over 0.079-0.138 in), 15 (over 0.138-0.283 in) [A228p] | Not required in the preview |
| Coil (uniformity) | Not found | Not found | Wound on a Table 13 arbor, stretched to four times its wound length, uniform pitch, no splits [A313p] |
| Cast | | | A loop dropped on the floor must lie flat [A313p] |
| Reverse bend | | | Only if ordered: 180° bends, each 90° counts as one; minimum count in Table 5 (7 or 8 in the rows shown) [A313p] |
| Surface and seams | Seams at most 3.5% of d or 0.010 in, whichever is less [WCJ][S] | Free from "detrimental pipe and undue segregation"; surface clause **Needs the standard** [A228p] | Finishes "bright, copper, lead, oxide" [A313p] |
| Decarburization | Not found | Measured per E1077; limit **Needs the standard** [A228p] | Not applicable (austenitic) |

For comparison, A229 requires tension, wrap and surface tests, a surface "free of rust,
excessive scale die marks, pits, and scratches", and details decarburization; its limit **needs the
standard** [A229s]. ASTM A938-18(2024) is the torsion method; its significance section rates the
test as sensitive to small material differences [A938][S].

## 6. Bend radius for hooks

### 6.1 What the wrap test proves

No ASTM spec here gives a design bend radius. The wrap mandrel is the tightest bend the mill must
pass once, unloaded. Inside radius = mandrel / 2; outer-fiber strain is about d / (D + d), with D
the mandrel diameter (inference, simple bending geometry).

| Mandrel | Inside radius | Outer-fiber strain | Where it applies |
|---|---|---|---|
| 1d (on itself) | 0.5d | 50% | A227 Class I to 0.162 in; A228 under 0.028 in; A313 to 0.162 in |
| 2d | 1d | 33% | A227 Class I 0.162-0.312 in, Class II to 0.162 in; A228 0.028-0.256 in; A313 over 0.162 in |
| 3d | 1.5d | 25% | A228 over 0.256 in |
| 4d | 2d | 20% | A227 Class II 0.162-0.312 in |
| none | | | A227 over 0.312 in: no wrap test, so no proven bend at all |

### 6.2 Shop and design guidance

| Rule | Inside radius | Source |
|---|---|---|
| Bending pin for spring-temper steel | 1d (pin 2d) | Master Spring, via R33-FW §1.2 [S] |
| Bending pin for low-carbon wire | 0.75d (pin 1.5d) | same |
| Extension-spring hook | at least 2d | Engineers Edge citing a 1977 design manual, via R33-FW [S] |
| Machinery's Handbook | "largest practical bend radii"; avoid tool marks | [MH][S] |

Recommended minimum inside radius for formed hooks (inference from 6.1 and 6.2):

| d, in (mm) | 1d (static, spring temper) | 2d (fatigue-loaded hook) |
|---|---|---|
| 0.030 (0.76) | 0.030 in (0.76 mm) | 0.060 in (1.52 mm) |
| 0.062 (1.57) | 0.062 in (1.57 mm) | 0.125 in (3.18 mm) |
| 0.125 (3.18) | 0.125 in (3.18 mm) | 0.250 in (6.35 mm) |
| 0.250 (6.35) | 0.250 in (6.35 mm) | 0.500 in (12.7 mm) |
| 0.375 (9.53) | 0.375 in (9.53 mm) | 0.750 in (19.1 mm) |
| 0.500 (12.7) | 0.500 in (12.7 mm), trial bends first | 1.000 in (25.4 mm) |

Above 0.312 in, A227 carries no wrap requirement, so a first-article bend on each new heat, read
under magnification on the tension side, is the only proof (inference).

### 6.3 Springback by grade

No published springback table was found. A forum answer reports cold-drawn stainless "will have
more spring back" than steel spring wire, fixed by more overbend [ET-SS][S]. A rough estimate for
a fully plastic round wire: springback fraction of the bend angle ≈ 3.4 × (σy / E) × (ρ / d),
with ρ the centerline radius (inference, elementary bending theory; yield taken as 0.8 to 1.0 of
minimum tensile, an assumption).

| Grade at 0.250 in | Min tensile, ksi | E, Msi | Springback at 1d inside radius (ρ = 1.5d) | At 2d (ρ = 2.5d) |
|---|---|---|---|---|
| A227 Class I | 182 | 30 | about 2.5-3.1% of angle (4.5-5.6° on 180°) | about 4.1-5.2% (7-9°) |
| A313 302/304 | 175 | 28 | about 2.5-3.2% (4.6-5.7°) | about 4.3-5.3% (8-10°) |
| A228 | 230 | 30 | about 3.1-3.9% (5.6-7.0°) | about 5.2-6.5% (9-12°) |

These rank grades; they are not setup values (work hardening raises the real figure). Music wire
and the larger fatigue radius need more overbend, and stainless more than carbon wire of equal
strength, as its E is lower (inference). Set overbend by trial on each lot.

## 7. Stress relief after forming

R33-FW §1.3 has the full table. Summary, with one addition:

| Material | Temperature and time | Source |
|---|---|---|
| Music wire | 450-500 °F (232-260 °C), 30 min; "above 450 F will reduce the strength" | R33-FW [S] |
| Hard-drawn (A227) | 550 °F (288 °C), 20 min | R33-FW, MW Components [S] |
| Oil-tempered (A229) | 500-600 °F (260-316 °C), 30 min | same |
| 302 stainless | 600-650 °F (316-343 °C), 30 min; coil diameter grows | same |
| 300-series stainless | 700 °F (371 °C), 1 h, slow cool | [GibSS][S] |

Points for hooks:

- **Do not torch-heat a hook to bend it.** Stress-relief temperatures sit at 450 to 700 °F; any
  heat well above them, and a forming heat in the cherry-red range, takes away the cold-drawn
  strength the order paid for (inference from the stress-relief limits above).
- **Stress relief changes the shape.** 302 coils grow in diameter [MWC][S], so measure hook angles
  after the oven, not before.
- **Order of operations:** form, stress relieve, then any plating and its bake (section 8).

## 8. Corrosion, coatings and hydrogen embrittlement

### 8.1 Finishes

| Finish | What it is | Use | Source |
|---|---|---|---|
| Plain, bright or oiled | Drawing finish; rusts in wet service | Dry service, or painted after forming | [LeeMW][S]; R38-SW §1.6 |
| Phosphate coated | Drawing and rust-preventive coat on music wire | Shop stock, short-term protection | [GibA228][S] |
| Pre-coated zinc music wire (Gibbs "Preco Z") | Zinc on A228 wire, 0.010-0.142 in; Gibbs offers it in place of parts "normally requiring a post-plating operation" | Small springs needing zinc without plating | [GibPZ][S] |
| ASTM A764 Type B | Zinc coated at size and drawn to size, hard-drawn spring wire; tension, wrap and coating-weight tests | Galvanized spring wire to a named spec | [A764s] |
| Electroplated zinc after forming | ASTM B633, up to 1 mil (25 µm), classes Fe/Zn 5 to 25 | Interior or mild exposure | [AGA] |
| Mechanical zinc | ASTM B695, 0.2 to 4.3 mils (5 to 110 µm); "most commonly used on high-strength fasteners" | Small parts where hydrogen is a concern | [AGA] |
| Hot-dip galvanizing after forming | Acid pickle, flux, molten zinc at about 830 °F (443 °C) | Not for spring-temper parts (below) | [AGA][A143s] |
| Stainless, passivated | Nitric acid, about 30 min, removes free iron | A313 parts | [GibSS][S] |

### 8.2 Hydrogen embrittlement

- **Where the hydrogen comes from.** Acid pickling and electroplating both put hydrogen into the
  steel [AGA][B1031s]. ASTM B1031-26 says the damage "can usually be mitigated" by baking after
  plating, but baking will not always eliminate the risk, and requirements belong in the product or
  process specification [B1031s]. B850-98(2022) sets bake classes by tensile band; the hours
  **need the standard** [B850][S].
- **Spring wire is in the high-risk band.** ISO 4042:2018 breaks its plating rules at 360 HV and
  390 HV; the 1989 edition warned of increased risk for "spring accessories" above 390 HV [ISO4042]
  (search snippets of the previews). About 390 HV corresponds to roughly 1,250 MPa (181 ksi)
  (inference, approximate hardness conversion). Every A228 size, A227 Class I up to about
  0.250 in, and A227 Class II up to about 0.500 in exceed that by their minimum tensile alone
  (inference from section 3).
- **Hot-dip galvanizing a formed hook** adds pickling hydrogen and holds the part at about 830 °F
  [AGA], above every stress-relief temperature in section 7. Expect lost tensile as well as
  embrittlement risk (inference). ASTM A143 is the practice for safeguarding galvanized steel
  against embrittlement and gives a bend test to detect it [A143s].
- **What to do instead** (inference from the sources above): buy pre-coated wire (A764 Type B or
  zinc-coated music wire) and form it; use mechanical zinc; or electroplate and bake promptly, with
  the bake and the maximum delay written on the purchase order to the plater per B850 or B1031.
  Forum practice puts the bake near 375 °F and stresses getting parts into the oven quickly
  [FIN][S]. Prove the process with a sustained-load or bend test on sample parts [B1031s].

## 9. Fatigue: why nicks and tool marks break wire

- **Measured effect.** In a Japan Society of Spring Engineers study, tool marks about 3% or more of
  wire diameter on unpeened compression springs cut fatigue strength by about 50%; shot peening
  reduced the loss to 10 to 30%. Marks on the inner side mattered more than on the outer, and marks
  on the inside of an extension-spring hook weakened it "markedly" when narrow and deep [JSSE].
- **Handbook guidance.** Sharp bends, notches, tool marks, nicks and cuts raise stress; seams,
  slivers and inclusions cause early failure [MH][S].
- **Why.** Bending and torsion stress peak at the surface [A938][S], so a nick notches the
  highest-stressed fiber of wire with little ductility left (inference; R33-FW §1.2).
- **For a formed hook:** the inside of the bend is where the hook study found its worst marks
  [JSSE]. Use smooth, hardened, polished pins and dies; no serrated grips on the working length;
  inspect the bend at magnification. A seam within the A227 limit (3.5% of d) is already deep enough
  to matter by the 3% finding above (inference).

## 10. Welding

R36-WSH §2 and R33-FW §3.1 cover this in full. The short version, with sources there:

- **Why not across a stressed section.** Hard-drawn and music wire take their strength from cold
  work on a 0.45 to 1.00% carbon steel. An arc weld leaves untempered martensite that cracks, or,
  with preheat and slow cooling, a zone softened far below the drawn strength. Either way the
  heated length is no longer spring temper (R36-WSH, thyssenkrupp and others).
- **Stainless 302/304** welds readily (304 is "easy to... weld" [HavAlloy2]), but the weld and
  heat-affected zone anneal back toward the soft condition, about 80 to 120 ksi annealed against
  135 to 315 ksi drawn [GibSS][S][Gib302][S] (inference that the joint loses the cold-drawn
  strength).
- **What is done instead:** form the hook from the wire itself; clamp or crimp mechanically;
  weld only to an unstressed tail away from the working section; or resistance-weld with a
  controlled post-heat pulse that tempers the joint (R36-WSH [K6]).
- **Mill welds:** A510 lets the purchaser order "freedom from welds made prior to or during wire
  drawing", and ISO 4782 requires delivery units without welded spots (R38-SW §1.1). Say so on the
  order for piano-wire lengths.

## 11. Type 304 against carbon wire in wet abrasive service

| Property | A313 302/304 | A227 / A229 / high-carbon | Source |
|---|---|---|---|
| Tensile at 0.250 in, ksi | 175-205 | A227 I 182-210; A229 I 185-210 | section 3 |
| Tensile at 0.500 in, ksi | 135-165 | A227 I 156-180; A229 I 170-195 | section 3 |
| Modulus E, Msi | 28 | 30 | [Wermke][S] |
| Corrosion | Resists rust; 304 can turn brittle and crack under prolonged high chloride | "particularly susceptible to rust" | [HavAlloy2] |
| Abrasion and impact | Not rated for abrasion | High-carbon spring wire "very durable" and for "high-impact screening"; oil-tempered more abrasion-resistant, less impact-resistant than plain high-carbon | [HavAlloy2]; [STG] |
| Forming and welding | Easy | High-carbon spring steel "fairly difficult to form and weld" | [HavAlloy2] |

**Where 304's strength goes.**

1. It falls faster with diameter than carbon wire: 0.500 in 302/304 is 135 ksi minimum against
   156 for A227 Class I and 170 for A229 Class I.
2. Straightened-and-cut stock may be 10% below the table [Gib302][S].
3. Annealed or weaving-grade stainless (A478) is a different product, about 500 to 700 MPa
   (73 to 102 ksi) as Haver lists 1.4301 (R38-SW §1.3).
4. Welding and heat anneal it (section 10).

**Wet abrasive service.** No free head-to-head wear test of 304 against carbon screen wire was
found. Slurry studies show corrosion-resistant materials generally have lower
corrosion-abrasion synergy, and carbon steel loses much more material as chloride rises
[SLURRY][S]. The screen makers' position is that carbon spring wire wins on abrasion and impact,
and stainless wins where corrosion or sticky material dominates [HavAlloy2][STG]. So 304 earns its
place in wet, corrosive, low-impact duty. Choose 316 where chlorides are high [HavAlloy2]
(inference for the summary).

## 12. Typical applications

| Use | Usual wire | Why | Source |
|---|---|---|---|
| Compression, extension and torsion springs, low stress | A227 Class I | Cheapest spring wire | [A227s] |
| High-cycle springs, small diameters | A228 | Best fatigue of the carbon grades | [A228s][GibA228][S] |
| Corrosive or wet springs and hooks | A313 302/304; 316 for chlorides | Corrosion | [GibSS][S][HavAlloy2] |
| Piano, harp and self-cleaning screen wires | A229, A227, A228 to 0.283 in, high-carbon to A510, proprietary grades | Strength and abrasion | R38-SW §1, R36-WSH §1 |

## 13. Buying: callouts, certificates and mill test reports

**Callout elements**, each because a source leaves it open otherwise:

1. Spec with edition: "ASTM A227/A227M-24". A510 lists the "ASTM designation and date of issue"
   in its ordering information (R38-SW §1.1).
2. Class (A227, A229) or type (A228 Type 1 or 2; A313 Type 302 or 304). A228 Type 2 may replace
   Type 1, not the reverse [A228p].
3. Diameter in decimal inches, not gauge (R38-SW §1.1), with the spec tolerance or a tighter one.
4. Form: coils or straightened and cut, with length. Straightening can lower tensile, by up to
   10% on 302 [Gib302][S].
5. Finish: phosphate, oiled, A764 Type B zinc, bright or nickel-coated stainless [GibSS][S].
6. Extras: "free of welds"; seam and decarburization limits per the spec; for A227 over 0.312 in,
   the agreed alternative to the wrap test [WCJ][S].
7. Certificate: mill test report with heat number, chemistry, actual tensile per lot, and wrap
   (and torsion for A228) results.

**Templates** (inference from the above):

- `WIRE, SPRING, ASTM A227/A227M-24 CLASS II, 0.250 IN ±0.002, COILS, OILED; MTR REQUIRED (HEAT,
  CHEM, TENSILE, WRAP)`
- `WIRE, MUSIC, ASTM A228/A228M-18(2024)e1 TYPE 2, 0.125 IN ±0.001, PHOSPHATE; MTR REQUIRED
  (HEAT, CHEM, TENSILE, WRAP, TORSION)`
- `WIRE, STAINLESS SPRING, ASTM A313/A313M-18(2025) TYPE 302, 0.250 IN, COILS; MTR REQUIRED`

**Why the certificate matters.** Gibbs states its sheets are "typical values" supplied "primarily
by third-party melting mills" and "not intended for engineering or design" [GibA227][S]. A227
tests one specimen per 10 coils and every heat [A227p], so the mill report for the actual heat is
the only lot-specific evidence. For North American melt, R34-SNB §6.2 and R38-SW §1.7 give the
origin clause and mills.

## 14. Corrections to earlier runs

| Run and place | Said | Correct now | Source |
|---|---|---|---|
| R33-FW one-page summary item 1 and §1.1 | "Music wire (A228) stops at 0.250 in"; "The table ends at 0.250 in" | A228-18 Table 1 runs to 0.283 in (7.2 mm), 223-248 ksi at 0.283 in; larger by agreement. Gibbs' 2014 sheet ends at 0.250 in | [A228p] |
| R33-FW §1.1 | A228 Mn 0.20-0.60% | 0.20-0.70%, plus Si 0.10-0.30% and P 0.025 max | [A228p] |
| R33-FW §1.2 | Wrap mandrel sizes "could not be read" | A228: 1d, 2d, 3d by size; A313: on itself to 0.162 in, 2d above | [A228p][A313p] |
| R33-FW §1.1 | Stainless "Size ranges for these were not found" | 302/304 tensile by diameter to 0.625 in, from A313 Table 5 via Gibbs | [Gib302][S][A313p] |
| R33-FW §1.1 | A227 chemistry C and Mn only | Also P 0.040, S 0.050, Si 0.15-0.35 | [A227p] |

No error was found in R38-SW §1.3 or R36-WSH on these grades.

---

## Issues and resolutions

| Issue the fabricator will meet | Cause | Fix | Source |
|---|---|---|---|
| Hook cracks on the outside of the bend | Inside radius below the grade's wrap-test proof; seam or die mark on the tension side | Inside radius at least 1d (2d for fatigue); polished pins; first-article bend per heat | [A228p][A313p][WCJ][S]; R33-FW |
| 0.375 or 0.500 in "music wire" cannot be bought to A228 | A228 stops at 0.283 in | Order A227 Class II or A229 by class and diameter | [A228p][A227p] |
| Hook angle drifts between coils | Springback varies with lot tensile, which spans about 30 ksi in one size | Trial-set overbend per lot; ask for actual tensile on the cert | section 3, 6.3 |
| Hook breaks in service at a nick | Tool mark about 3% of d halves fatigue strength | Remove serrated grips; reject marked parts; consider peening | [JSSE] |
| Plated hooks snap days later | Hydrogen from pickling or electroplating in wire above about 390 HV | Pre-coated wire, mechanical zinc, or plate and bake promptly per B850 or B1031 | [B1031s][ISO4042][AGA][GibPZ][S] |
| Galvanized hooks are weak | Hot-dip at about 830 °F exceeds every stress-relief temperature | Form from A764 Type B wire instead | [AGA][A764s] |
| Welded repair breaks next to the weld | Martensite or a soft zone in cold-drawn wire | Mechanical joint, or weld on an unstressed tail | R36-WSH |
| Stainless wires sag or stretch | 304 tensile is lower, falls faster with size, lower E; straightened stock up to 10% low | Go up a size, or use 302; order coil stock and straighten in-house | [Gib302][S][Wermke][S] |
| 304 cracks in salty or brackish water | Chloride attack | 316 | [HavAlloy2] |
| Carbon wire rusts fast on wet decks | No corrosion resistance | Zinc pre-coat, or stainless where impact is low | [LeeMW][S][HavAlloy2] |
| Cert does not match the order | Distributor sheets are "typical values" from third-party mills | Require a mill cert with heat, edition, class or type and test results | [GibA227][S] |

## Gaps

| Gap | How to settle it |
|---|---|
| A227 wrap mandrels and the over-0.312 in alternative test in the 2024 text | Buy A227/A227M-24 (about 4 pages) |
| A227 Class II at 0.030, 0.192 in and other sizes; all A229 rows below 0.062 in | Buy A227 and A229, or ask the mill for its table |
| A228 diameter tolerance over 0.250 in; surface and decarburization limits | Buy A228/A228M-18(2024)e1 |
| A313 Table 5 below 0.058 in is confirmed; above it rests on Gibbs; Table 13 coil arbors; tolerances in A555 | Buy A313 and A555 |
| A229 decarburization limit in the current edition | Buy A229/A229M-24 |
| A764 sizes and tensile | Buy A764, or ask a coated-wire mill |
| Bake hours for zinc-plated spring wire | Buy B850 or B1031; write the bake into the plater's PO; sustained-load test |
| Springback per grade and size | Shop test: bend 10 pieces per lot on the production pin, measure the free angle |
| Fatigue life of hooks with a 1d against a 2d radius | Shop test or a spring maker's fatigue rig |
| Wear of 304 against carbon wire in the fabricator's own slurry | Trial panel side by side on one deck; weigh or caliper wires at set hours |
| SMI *Handbook of Spring Design* bend and stress-relief tables | Buy the handbook from the Spring Manufacturers Institute |

## Sources

All read 2026-12-09.

- [A227s] ASTM, *A227/A227M-24, Steel Wire, Cold-Drawn for Mechanical Springs*, store page: https://store.astm.org/a0227_a0227m-24.html
- [A227p] [P] iTeh Standards, A227/A227M-24 preview: https://standards.iteh.ai/catalog/standards/astm/719f5d33-b425-4226-8d25-c0462305c780/astm-a227-a227m-24
- [A228s] ASTM, *A228/A228M-18(2024)e1, Steel Wire, Music Spring Quality*: https://store.astm.org/a0228_a0228m-18r24e01.html
- [A228p] [P] iTeh Standards, A228/A228M-18 preview: https://standards.iteh.ai/catalog/standards/astm/db33f3a4-42e6-4334-9ecd-b91276284232/astm-a228-a228m-18
- [A229s] ASTM, *A229/A229M-24*: https://store.astm.org/a0229_a0229m-24.html
- [A313s] ASTM, *A313/A313M-18(2025), Stainless Steel Spring Wire*: https://store.astm.org/a0313_a0313m-18r25.html
- [A313p] [P] iTeh Standards, A313/A313M-18 preview: https://standards.iteh.ai/catalog/standards/astm/ff5c3f6c-4e62-4ef5-811e-1dff88c3f8e0/astm-a313-a313m-18
- [A764s] ASTM, *A764-07(2026)*: https://store.astm.org/a0764-07r26.html
- [A143s] ASTM, *A143/A143M-07(2020)*: https://store.astm.org/a0143_a0143m-07r20.html
- [A938] [S] ANSI Webstore listing, *ASTM A938-18(2024)*, torsion testing of wire: https://webstore.ansi.org/standards/astm/astma938182024; ASTM page https://store.astm.org/standards/a938
- [B1031s] ASTM, *B1031-26*, pre- and post-coating heat treatments, from its store page as summarized by search: https://store.astm.org/b1031-26e01.html
- [B850] [S] ANSI Webstore listing, *ASTM B850-98(2022)*: https://webstore.ansi.org/standards/astm/astmb850982022
- [ISO4042] [S] ISO 4042:2018 preview pages, via search snippets: https://webstore.ansi.org/preview-pages/ISO/preview_ISO+4042-2018.pdf
- [GibA227] [S] Gibbs Interwire, *Hard Drawn MB Spring Wire Class I* data sheet: https://www.gibbswire.com/wp-content/uploads/2023/03/Gibbs-Datasheet-Wire-11-Hard-Drawn-MB.pdf
- [GibA228] [S] Gibbs, *Phosphate Coated Music Wire*, No. 1004 01/14: https://www.gibbswire.com/assets/PMW%20-phos%20coated%20music%20wire.pdf
- [Gib302] [S] Gibbs Interwire, *Type 302 Stainless Steel Wire* data sheet: https://www.gibbswire.com/wp-content/uploads/2025/08/Gibbs-Datasheet-Wire-3-Type-302-Stainless.pdf
- [GibSS] [S] Gibbs, *A Layman's General Guide To Stainless Wire*: https://www.gibbswire.com/pdf/guide-to-stainless-wire.pdf
- [GibPZ] [S] Gibbs, *Preco Z music wire*, product page and data sheet, via search: https://www.gibbswire.com/preco-z-music-wire
- [WCJ] [S] WCJ Wire, *ASTM A227 Hard Drawn Spring Wire*: https://wcjwire.com/astm-a227-hard-drawn-spring-wire/
- [Wermke] [S] Wermke Spring, *Spring Wire Properties Tables*: https://www.wermkespring.com/spring-wire-properties-table/
- [LeeMW] [S] Lee Spring, *Music wire versus stainless steel*: https://www.leespring.com/music-wire-versus-stainless-steel
- [MWC] [S] MW Components, *Stress Relieving vs Heat Treating Springs*: https://www.mwcomponents.com/stress-relieving-heat-treating-springs
- [ET-SS] [S] Eng-Tips forum, forming stainless spring wire (via search): https://www.eng-tips.com/threads/forming-fine-spring-wire.315987/post-7576250
- [FIN] [S] finishing.com Q&A on baking zinc-plated spring steel: https://finishing.com/45/40.shtml
- [JSSE] *Tool marks affecting the fatigue strength of wire springs*, Transactions of Japan Society of Spring Engineers, 1985 no. 30, pp. 117-149 (abstract): https://www.jstage.jst.go.jp/article/trbane1952/1985/30/1985_30_117/_article/-char/en
- [MH] [S] *Machinery's Handbook*, 31st ed., spring failure table (via search; the book itself, no free copy linked)
- [AGA] American Galvanizers Association, *Zinc Coatings: A Comparative Analysis of Process and Performance Characteristics*: https://galvanizeit.org/uploads/publications/Zinc_Coatings.pdf
- [HavAlloy2] Haver & Boecker (W.S. Tyler), *Leveraging Woven Wire Alloy Selection To Optimize Your Screen Sections*, 2024, updated 2026-06-08: https://blog-oh.haverboecker.com/woven-wire/screen-section-alloy
- [STG] Screen Technology Group, *The Materials of Choice for Weaving*: https://www.wovenwire.com/reference/wire-weaving-materials.htm
- [SLURRY] [S] Search summary of University of Southampton (Wear, 2009) and Strathclyde (2016) slurry erosion-corrosion papers: https://eprints.soton.ac.uk/149541/ and https://strathprints.strath.ac.uk/56923/
- Earlier runs: `research/runs/2026-12-04-R33-forming-and-welding.md`, `2026-12-05-R38-screen-wire-specs.md`, `2026-12-04-R36-wire-screen-hooks.md`.
