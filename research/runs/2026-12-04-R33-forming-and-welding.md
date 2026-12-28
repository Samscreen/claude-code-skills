# Verification: R33 forming and welding (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US fabricator's engineering team on bending and welding A227, A228, 304, 316 wire and A36 and AR plate. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| AR450F exists up to 0.500 in, with a 400 °F heating limit; the maker's "transverse" means the bend line parallel to rolling | verified | CMC's TruWEAR AR450F product page, on cmc.com |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Forming and welding: carbon, AR and stainless plate, spring and stainless wire

Research note for the CAD and shop-standards review. Read-only research, written 2026-12-04.
Every source was read on 2026-12-04 unless the entry says otherwise. "Secondary" marks a
source that is not the mill, the standards body or the consumable maker. "Not found" means
the search did not turn up a source, not that the fact does not exist.

## Assumptions about the request

- **"a227, a227"** is read as **ASTM A227** (hard-drawn mechanical spring wire) and **ASTM
  A228** (music wire, which the trade also calls piano wire). A229 (oil-tempered) and
  A401 (chrome-silicon) are covered in passing.
- **"304/306"** is read as **304/304L and 316/316L**. No common 306 grade exists. For wire,
  the spring-temper specification is ASTM A313. Annealed or "general" stainless wire is a
  different product with much easier forming, so the drawing must say which one is meant.
- **AR200, AR235, AR400F and AR450F are trade names, not ASTM grades.** AR500 is covered for
  welding only.
- **"0.02 to 0.5 in wire"** extends past the size range of music wire. See finding 1.

## One-page summary

1. **Music wire (A228) stops at 0.250 in.** The A228 tensile table, as Gibbs Interwire
   reprints it, runs from 0.004 to 0.250 in. Gibbs stocks it to 0.283 in. A227 hard-drawn
   wire runs from 0.020 to 0.625 in. Anything from 0.25 to 0.5 in is A227, A229, A401 or
   another grade. It is not music wire, whatever the floor calls it.
2. **No mill or ASTM page found states a minimum bend radius for spring wire.** The specs
   use a wrap test, not a bend radius. Spring makers bend spring-temper wire around a pin
   twice the wire diameter (inside radius 1d). An extension-spring design rule, from a
   secondary source, asks for an inside hook radius of at least 2d. Put the radius on the
   drawing and prove it with trial bends on the actual wire lot.
3. **Stress relief after forming is low-temperature and grade-specific.** Spring makers
   publish roughly 450 to 550 °F for music and hard-drawn wire, 600 to 650 °F for 302
   stainless, and 700 °F for 316. These sources are secondary and disagree by up to 100 °F.
   One forum post citing the SMI handbook warns that music wire loses strength above 450 °F.
4. **AR plate bends at 3 to 6 times its thickness, not at A36's 1.5t.** An AR plate bend also
   depends on direction. Bending with the bend line across the rolling direction allows a
   tighter radius. **Two mills use opposite words for the same direction.** To SSAB,
   "transverse" means the bend line runs across the rolling direction. To CMC, "transverse"
   means it runs parallel to it. A drawing must therefore say "bend line perpendicular
   (parallel) to rolling direction", never "transverse" or "longitudinal".
5. **SSAB makes AR200, AR235 and AR400F, but no AR450F.** SSAB's commercial AR range is
   AR200, AR235 and AR400F; its Hardox line covers 400, 450 and 500. **AR450F does exist**,
   from CMC (TruWEAR AR450F, up to 0.500 in). Nucor sells Invincia in 400, 450 and 500
   Brinell, 3/16 to 6 in, but publishes no bend or weld data on the page read. AR plate from
   2 to 5 in is a Hardox- or Invincia-class plate, not SSAB AR400F, which stops at 2.00 in.
6. **Grind thermal-cut edges before you bend or weld AR plate.** SSAB says to remove the
   hardened heat-affected zone left by thermal cutting before forming or welding AR200 and
   AR235. For AR400F it says to grind off burrs, cut-edge HAZ and hole edges near the bend
   axis. Before welding Hardox, it says to grind off the oxide or nitride layer, up to
   0.2 mm (0.008 in) thick.
7. **Quenched-and-tempered AR plate cannot be hot formed, heat straightened or stress
   relieved without losing hardness.** Hardox 500 loses its delivered properties above
   250 °C (482 °F). CMC puts its limit at 400 °F for AR400F, AR450F and AR500F. SSAB says
   Hardox 400, 450 and 500 should not be post-weld heat treated. AR200 and AR235 differ: they
   are carbon-manganese plates, and SSAB suggests a 1,100 °F post-weld heat treatment for
   them.
8. **The thicker plate, or the higher-preheat steel, sets the preheat.** SSAB and AWS D1.1
   (as secondary sources report it) say the same. With AR plate, the AR plate usually
   governs. One exception: A36 over 2-1/2 in needs 225 °F, which beats AR400F up to 1-1/4 in
   (60 to 210 °F). Hardox preheat is lower than most people expect. Hardox 400 needs none up
   to 0.79 in, and Hardox 450 needs none up to 0.98 in.
9. **AR welding allows at most 5 ml of hydrogen per 100 g of weld metal.** SSAB requires
   that limit for all Hardox and AR400F with carbon-steel fillers. H8 flux-cored wire does
   not meet it. Hobart's own E71T-8 test reports measured 5.4 to 7.7 ml/100 g. Solid GMAW
   wire, H4 stick electrodes kept in an oven, or austenitic filler do meet it.
10. **AR plate takes undermatching filler.** SSAB recommends unalloyed or low-alloyed filler
    with a yield strength of at most 500 MPa (72 ksi): ER70S-x, E70xx, E7xT-x. For
    austenitic filler it prefers 307 first and 309 second, which allows welding at room
    temperature without preheat. Stainless to carbon steel takes 309L. 316 to carbon steel
    takes 309LMo (ASSDA).
11. **AR plate is not a prequalified base metal under AWS D1.1.** This is inferred from
    forum and secondary sources; the code text was not read. A36 is prequalified. AR plate
    work under D1.1 therefore needs a WPS qualified by test. A non-structural wear liner may
    sit outside D1.1 altogether, and AWS D14.0:2024 (machinery and equipment) may be the
    better-fitting code. The customer's specification decides.
12. **Do not weld spring or music wire where its spring properties matter.** It is 0.45 to
    1.00 % carbon and gets its strength from cold drawing. Weld heat runs far past every
    stress-relief temperature above, so the heat-affected zone loses its cold-drawn strength
    and can harden into brittle martensite. No source gives a procedure that restores the
    temper short of re-hardening the part.

### Table A: forming by material

R is the minimum inside (punch) radius and W is the minimum die opening, both as multiples
of thickness t. "Perp." means bend line perpendicular to rolling direction (SSAB's
"transverse", the easy direction). "Par." means bend line parallel to rolling direction (the
harder one).

| Material (source) | Thickness | R perp. | R par. | W | Hot work / heating limit |
|---|---|---|---|---|---|
| A36 (AISI RP98-1) | up to 2 in | 1.5t | 1.5 times that, so 2.25t | 8t up to 1/2 in, about 10t thicker (Cincinnati, secondary) | AISC M2.1 heat-curving limit 1,200 °F (secondary) |
| A36 (AISI RP98-1) | over 2 in | 2.0t | 3.0t | same | same |
| AR200 (SSAB) | 0.188–0.250 in | 3t | 4.5t | 10t / 12t | SSAB suggests 1,100 °F post-weld heat treatment |
| AR200 (SSAB) | >0.250–0.500 in | 4t | 6t | 11t / 15t | |
| AR200 (SSAB) | >0.500–1.25 in | 8t | 10t | 20t / 22t | |
| AR235 (SSAB) | same bands, to 1.00 in | 3t / 4t / 8t | 4.5t / 6t / 10t | as AR200 | as AR200 |
| AR400F (SSAB) | 0.1875–0.75 in | 4.0t | 5.0t | 14t | not stated |
| AR400F (SSAB) | >0.75–2.00 in | 5.0t | 6.0t | 16t | |
| AR400F (CMC TruWEAR) | ≤0.315 in / >0.315–0.500 in | 2.5t / 3t | 3t / 3.5t | not stated | 400 °F max |
| Hardox 400 (SSAB) | <0.315 / 0.315–0.787 / 0.787–1.969 in | 2.5 / 3.0 / 4.0 | 3.0 / 4.0 / 5.0 | 12 / 14 / 16 | not given for 400; Hardox 500: 250 °C (482 °F) |
| AR450F (CMC TruWEAR) | ≤0.315 / >0.315–0.500 in | 3t / 3.5t | 3.5t / 4t | not stated | 400 °F max |
| Hardox 450 (SSAB) | <0.315 / 0.315–0.787 / ≥0.787 in | 3.0 / 3.5 / 4.5 | 3.5 / 4.5 / 5.0 | 12 / 14 / 16 | as above |
| Hardox 500 (reference only) | <0.315 / to 0.591 / to 0.787 / ≥0.787 in | 3.5 / 4.0 / 4.5 / 5.5 | 4.5 / 4.5 / 5.0 / 6.0 | 12 / 14 / 14 / 16 | 250 °C (482 °F) |

CMC's columns have been turned into perp./par. terms here. CMC writes "transverse = bend
line parallel to rolling direction", so CMC's larger "transverse" value sits in the par.
column. SSAB's minimum cold-forming temperature for AR200 and AR235 is 68 °F (20 °C).

| Wire (source) | Sizes | Published bend radius | Stress relief after forming | Service limit |
|---|---|---|---|---|
| A228 music (Gibbs; MW Components; Master Spring) | spec table 0.004–0.250 in; Gibbs stocks 0.005–0.283 in | none in specs (wrap test); shop pin 2d, so inside R = 1d; hook R ≥ 2d (secondary) | 500 °F / 30 min (MW Components); 375–450 °F (forum citing SMI) | 250 °F (Lee Spring, Gibbs) |
| A227 hard drawn (Gibbs; MW Components) | 0.020–0.625 in (Gibbs Class I table) | as above | 550 °F / 20 min | 250 °F |
| A229 oil tempered (MW Components; Lee Spring) | not found | as above | 500–600 °F / 30 min | 250 °F |
| A401 Cr-Si (MW Components; Lee Spring) | not found | as above | 800 °F / 30 min | 475 °F |
| 302/304 spring temper, A313 (MW Components; Gibbs) | not found | as above | 600–650 °F / 30 min (MW); "700 degrees, 1 hour" (Gibbs, no unit given) | 550 °F |
| 316 spring temper, A313 (MW Components; Lee Spring) | not found | as above | 700 °F / 1 h | 550 °F |

### Table B: welding by pairing and thickness

"Pre" is the minimum preheat and interpass temperature. The rule for any dissimilar pair:
work out each plate's preheat at its own thickness, then use the higher figure (SSAB;
D1.1 5.7.2 as reported by a secondary source).

| Pairing | 3/16–3/4 in | >3/4–1-1/4 in | >1-1/4–2 in | >2–2-1/2 in | >2-1/2–5 in | Filler (process) | Code status |
|---|---|---|---|---|---|---|---|
| A36–A36 (D1.1 Cat. B, low-H) | 32 °F (70 °F if steel <32 °F) | 50 °F | 50 °F to 1-1/2; 150 °F over | 150 °F | 225 °F | ER70S-6, E71T-1C/M, E71T-8, E7018 | prequalified (Clause 5) |
| A36–A36 (Cat. A, E6010-type) | 32 °F | 150 °F | 150 °F to 1-1/2; 225 °F over | 225 °F | 300 °F | E6010/E6011 | prequalified |
| AR200 or AR235 to itself or A36 (SSAB) | 300 °F to 1/2; 400 °F over | 400 °F (AR235 max 1.00 in; AR200 max 1.25 in) | n/a | n/a | n/a | SSAB lists E9018/E10018, ER90S-X, E9XT-X | not prequalified (inferred) |
| AR400F to itself or A36 (SSAB AR400F) | 60 °F | 210 °F | 300 °F | n/a (to 2.00 in) | n/a | E7015/16/18, ER70S-X, E7XTX-X; H ≤ 5 ml/100 g | not prequalified (inferred) |
| Hardox 400 to itself or A36 | none | none to 0.79; 167 °F over | 167 °F to 1.77; 212 °F to 1.97; 347 °F over | 347 °F | 347 °F to 3.15; 392 °F to 3.94; outside range above | ≤500 MPa filler; H ≤ 5; or 307/309 | not prequalified (inferred) |
| Hardox 450 / AR450 | none | none to 0.98; 257 °F over | 257 °F to 1.57; 302 °F over | 302 °F | 302 °F (to 6.3 in) | as above | not prequalified (inferred) |
| Hardox 500 / AR500 | none to 0.51 in; 347 °F over | 347 °F to 1.18; 392 °F over | 392 °F | 392 °F | 392 °F to 4.06 in; outside range above | as above | not prequalified (inferred) |
| 304–304, 316–316 | not given | | | | | ER308L(Si) / ER316L(Si); E308L / E316L | D1.6 (not read) |
| 304 or 316 to A36 | A36's figure governs | | | | | 309L (304); 309LMo (316) (ASSDA) | |
| A227 or A228 wire to anything | do not weld if spring temper matters | | | | | none found | none |

Maximum interpass for Hardox 400, 450 and 500 is 225 °C (437 °F). SSAB's Hardox figures
assume heat input of at least 1.7 kJ/mm (43.2 kJ/in). At 1.0 to 1.69 kJ/mm, add 25 °C
(77 °F). Below 1.0 kJ/mm, use SSAB WeldCalc. In high humidity, or below 5 °C (41 °F), add
25 °C (77 °F). With 307 or 309 filler, SSAB allows welding at 5 to 20 °C (41 to 68 °F)
without preheat on all Hardox except 600 and Extreme.

---

## 1. Wire forming, 0.020 to 0.500 in

### 1.1 What the specifications cover

- **ASTM A228, music spring quality.** The active designation is A228/A228M-18 (reapproved
  2024). It covers "two types of round, cold-drawn steel music spring quality wire ...
  intended especially for the manufacture of springs subject to high stresses or requiring
  good fatigue properties". The specimens "shall also undergo tension test, wrap test, and
  torsion tests". — ASTM catalog, https://store.astm.org/a0228_a0228m-18.html. That page
  also says that using AI on ASTM standards is prohibited. This note therefore uses the
  catalog abstracts and wire makers' data sheets, not the standards' text.
- **Size and strength of A228**, as Gibbs reprints the spec table:
  - Chemistry: C 0.70–1.00 %, Mn 0.20–0.60 %.
  - Tensile strength: 350–387 ksi at 0.020 in; 261–288 ksi at 0.125 in; 230–255 ksi at
    0.250 in. The table ends at 0.250 in. Gibbs stocks 0.005 to 0.283 in.
  - Service: "not recommended for temperatures below 0 F or above 250 F".
  - Source: Gibbs, *Phosphate Coated Music Wire* data sheet, No. 1004 01/14,
    https://www.gibbswire.com/assets/PMW%20-phos%20coated%20music%20wire.pdf.
- **ASTM A227, hard-drawn, Class I** (Gibbs data sheet):
  - Chemistry: C 0.45–0.85 %, Mn 0.30–1.30 %.
  - Tensile strength: 283–323 ksi at 0.020 in; 182–210 ksi at 0.250 in; 156–180 ksi at
    0.500 in; 147–170 ksi at 0.625 in. Gibbs stocks 0.008 to 0.375 in.
  - Source: https://www.gibbswire.com/wp-content/uploads/2023/03/Gibbs-Datasheet-Wire-11-Hard-Drawn-MB.pdf
    (2023-03).
  - Class II runs higher. Lee Spring lists Class I at 147–283 and Class II at 171–324, in
    units its page prints as "psi × 10^6"; the values are ksi.
    https://www.leespring.com/spring-materials.
- **A229, oil tempered**, Class I 165–293 ksi; **A401, chrome-silicon**, 224–300 ksi,
  rated to 475 °F; **302/304 to A313**, 130–325 ksi; **316 to A313**, 125–245 ksi; both
  stainless grades rated to 550 °F. Source: Lee Spring, same page. Size ranges for these
  were not found.
- **Stainless spring wire is ASTM A313.** The scope covers "austenitic and age-hardenable
  stainless steel round spring wire", with Types 302, 304, 305 and 316 among the
  cold-drawn types. Source: standards.iteh.ai catalog entry for A313/A313M-13 and the ASTM
  store pages, https://store.astm.org/a0313_a0313m-18.html. Secondary for the type list.
- **Grades compared** (Gibbs, *Guide to Stainless Wire*,
  https://www.gibbswire.com/pdf/guide-to-stainless-wire.pdf): 304 is "typically softer
  than T-302. Easier to form". 316 has "lesser strength than 302 and 304". 300-series
  spring grades gain strength only by cold work.
- **European counterpart:** EN 10270-1:2024 covers patented cold-drawn unalloyed spring wire.
  Its grades are SL, SM and SH for static duty and DM and DH for dynamic duty, with
  wrapping, coiling, torsion and bend tests. Source: iteh catalog entry,
  https://standards.iteh.ai/catalog/standards/cen/bb953ab0-de83-4cae-be61-564db52cb8f8/en-10270-1-2024
  (secondary for the content). Its test values were not found.

### 1.2 Minimum bend radius

- **No ASTM-published minimum bend radius was found.** A228's wrap test has the wire wound
  on a mandrel, which proves basic ductility but is not a design radius. The mandrel sizes
  could not be read without the standard itself.
- **Spring-maker practice** (Master Spring, *Custom Wire Form Technical Design Resources*,
  https://masterspring.com/?p=6296, page undated): "For low carbon (low tensile steel), we
  will use a bending pin with a diameter that equals 1.5X the wire diameter. ... For harder
  spring tempered steel, we will use a bending pin with a diameter that equals 2X the wire
  diameter." That gives an inside radius of 0.75d and 1d. The same page dimensions bends to
  the inside edge.
- **Extension-spring hooks:** "the inside radius should be at least twice the wire
  diameter". Source: Engineers Edge, citing a 1977 Bell Helicopter design manual,
  https://ns1.engineersedge.com/calculators/extension_spring_hook_design_16217.htm.
  Secondary.
- **Why hard-drawn and music wire crack on tight bends.** This part is engineering
  background, not from a cited source.
  - The outer-fiber strain is about d / (2R + d). At R = 1d that is 33 %; at R = 2d, 20 %.
  - A 0.7–1.0 % carbon wire, cold drawn to 230–390 ksi, has used most of its ductility in
    drawing.
  - Seams, die marks and tooling nicks on the tension side start cracks.
  - The search found no mill or SMI source that states this mechanism outright.
- **Springback.** No published springback figure for spring wire was found. McMaster notes
  that its piano wire "will spring back after bending" (https://mcmaster.com/piano-wire).
  Springback grows with tensile strength over modulus, and music wire has the highest
  tensile strength of the grades here. Set the overbend by trial on each wire lot.

### 1.3 Stress relief after forming

| Material | Temperature | Time | Source |
|---|---|---|---|
| Music wire | 500 °F | 30 min | MW Components, https://www.mwcomponents.com/stress-relieving-heat-treating-springs (secondary) |
| Music wire | 375–450 °F; "heating above 450 F will reduce the strength, both static and fatigue" | — | Eng-Tips forum post citing the SMI *Handbook of Spring Design*, https://eng-tips.com/threads/music-wire-heat-treatment-a228.209476 (secondary; SMI handbook not read) |
| Music wire (A228) | 450 °F (232 °C) | 30 min | Fastener World HCP 35 E 104, from a search snippet only; the PDF returned 404 |
| Hard drawn | 550 °F | 20 min | MW Components |
| Oil tempered | 500–600 °F | 30 min | MW Components |
| Cr-Si, Cr-V | 800 °F | 30 min | MW Components |
| 302 stainless | 600–650 °F | 30 min (the outside diameter grows) | MW Components |
| 316 stainless | 700 °F | 1 h | MW Components |
| 300-series stainless | "700 degrees for one hour" (no unit given; read as °F) | 1 h | Gibbs, *Guide to Stainless Wire* |
| Alleima 12R10 (an austenitic spring wire, not 302/316) | 200 °C (390 °F) batch, 0.5–3 h; or about 250 °C (480 °F) continuous, 3–20 min | — | Alleima data sheet, from a search snippet, https://www.alleima.com/cz/technical-center/material-datasheets/wire/alleima-12r10--12r10-hv-medical-wire/ |

The SMI's own table was not found online. The spring makers' figures differ by up to
100 °F, so pick one, write it on the drawing or traveler, and check it against the wire
maker's sheet for the actual lot.

### 1.4 What to put on a drawing for a formed hook or bend

These are recommendations from the material above, not a published standard.

- Wire specification, type or class, diameter and tolerance. For example: "ASTM A228 music
  wire, 0.125 in". Write "ASTM A313 Type 316, spring temper" or say annealed; never just
  "stainless".
- The inside bend radius as a minimum, dimensioned to the inside edge as Master Spring
  does. Use 1d minimum on spring temper, and 2d where the hook carries load in fatigue.
- Hook angle and opening in the free state, after springback, with a tolerance.
- Stress relief, if required, with temperature, time and cooling: "stress relieve 500 °F,
  30 min, air cool". Note whether plating or coating comes before or after it.
- "No nicks, die marks or cracks on the tension side of bends; inspect at N×
  magnification". Set N in-house.
- For 0.25 to 0.5 in wire, name the grade (A227, A229 or A401). Do not write "music wire".

---

## 2. Plate forming

### 2.1 Where AR200, AR235, AR400F and AR450F come from

- **SSAB AR200.** Nominal 200 HBW, typical 185–241. Chemistry max C 0.40, Mn 1.50.
  Typical CET 0.50, CEV 0.60. Mill plate 0.500–1.250 in; temper-leveled plate
  0.100–0.500 in. "Not intended for structural applications." Yield strength is not given:
  the plate is "produced to a specified chemical composition only".
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/200
- **SSAB AR235.** Nominal 235 HBW, typical 200–280. C 0.40 max, V 0.060 max. Typical CET
  0.52, CEV 0.65. Mill plate 0.500–0.750 in; temper-leveled 0.188–0.500 in. Not structural.
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235
- **CMC TruWEAR AR235F.** 235 HBW nominal, 70 ksi yield, 100 ksi tensile, to 0.500 in.
  From search snippets of https://www.cmc.com/en-us/what-we-do/america/performance-steel/truwear-ar235f-plate.
- **Chapel Steel** (distributor) sells AR200, AR235 and "AR Medium" as one product: "180
  min/235 nominal" HBW, about 70 ksi yield and 90 ksi tensile, "NOT INTENDED FOR STRUCTURAL
  USE". It names no mill. https://chapelsteel.com/ar200-ar235.html (secondary).
- **SSAB AR400F.** 360–444 HBW. Typical yield 150 ksi, elongation 23 %. Typical CVN
  25 ft-lb at −40 °F (on 3/4 in plate). Thickness 0.188–2.00 in. Typical CEV 0.43, 0.48 or
  0.58 as thickness grows. Max C 0.18, Cr 1.00, Mo 0.50, B 0.005.
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f
- **CMC TruWEAR AR400F.** 370–430 HBW, 175 ksi yield, CEV 0.58, to 0.500 in.
  https://www.cmc.com/en-us/what-we-do/america/performance-steel/truwear-ar400f-plate
- **AR450F: yes, it exists.** CMC TruWEAR AR450F is 425–475 HBW, 181 ksi yield, CEV 0.58,
  to 0.500 in. https://www.cmc.com/en-us/what-we-do/america/performance-steel/truwear-ar450-plate.
  SSAB's commercial AR page lists only AR200, AR235 and AR400F.
  https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels.
  Chapel Steel lists AR450F at 430–480 BHN with no other data (https://chapelsteel.com/ar450.html).
- **Nucor Invincia.** "Offered in 400, 450 and 500 Brinell", 3/16 to 6 in thick. No bend,
  weld or chemistry data on the page; Nucor's document hub may hold a data sheet.
  https://nucor.com/invincia
- **AR500:** CMC TruWEAR AR500F is 470–535 HBW, 220 ksi yield, CEV 0.61, to 0.500 in.
  https://cmc.com/en-US/What-We-Do/America/Impact-Metals-Spec-Sheets/TruWEAR-Spec-Sheets/TruWEAR-AR500F-Plate.
  Hardox 500: plate 4–103 mm, 470–530 HBW to 32 mm, typical yield 1400 MPa (203 ksi),
  typical CEV 0.51–0.86 as thickness grows.
  https://www.ssab.com/en/brands-and-products/hardox/product-program/500
- **Not found:** Cleveland-Cliffs or Algoma AR data sheets.

### 2.2 Bend radius, die opening and edge preparation

- **A36.** AISI RP98-1, *Fabrication Guidelines for Cold Bending* (Brockenbrough, 1998,
  republished 2022),
  https://www.buildusingsteel.org/wp-content/uploads/2022/05/AISI-RP98-1-Fabrication-Guidelines-for-Cold-Bending-republished-May-2022.pdf.
  - Suggested minimum inside radii for A36: 1.5t up to 3/4 in, 1.5t over 3/4 to 1 in, 1.5t
    over 1 to 2 in, 2.0t over 2 in.
  - "Values are for bend lines perpendicular to direction of final rolling. If bend lines
    are parallel to final rolling direction, multiply values by 1.5."
  - The values allow for edge or surface imperfections "present in typical fabrication".
  - The report proposes them as the basis for ASTM A6/A6M Appendix X4, which AISC cites
    for cold-bending radii (https://aisc.org/steel-solutions-center/engineering-faqs/2.6.-other-general-information).
    The current text of A6 X4 was not read.
- **ASTM A36** (catalog): A36/A36M-19 is the active designation shown. For weldability it
  points to A6/A6M Appendix X3. https://store.astm.org/a0036_a0036m-19.html
- **Die opening for mild steel.** The Cincinnati press brake booklet: "The recommended vee
  die opening for mild steel up to 1/2" (.500") thick is eight times the metal thickness",
  rising toward 10 times on thicker plate. The air-bent inside radius is about
  0.156 × V. The booklet is hosted secondary at
  https://forum.langmuirsystems.com/uploads/short-url/8SJD4jOEjlm40FjMEVGNEuVkwA8.pdf; the
  figures come from a search summary. Bystronic gives about 16 % of V for mild steel
  (https://www.bystronic.com/usa/en-us/news/190502-rules-press-brake-tool-selection, from a
  search summary).
- **AR plate.** The SSAB AR200, AR235 and AR400F tables and the CMC figures are in Table A.
- **Hardox.** SSAB, *Bending Hardox*, 105-En V3 2023,
  https://www.ssab.com/-/media/314fa452afc143c3b898a959599a050e.ashx. In brief:
  - Turn the plate so the rolling direction crosses the bend line where possible.
  - "Thermal cut and sheared edges should be deburred and rounded with a grinder."
  - Grind scratches transverse to the bend line, and do not bend over the plate stamp.
  - Tooling should be harder than the plate. The die edge radius should be at least half
    the plate thickness.
  - Avoid rebending.
  - Reduce punch speed over 20 mm (0.787 in), because strain heating can crack the bend.
  - The final inside radius can come out smaller than the punch radius.
- **Edge preparation**, SSAB in its own words:
  - AR200 and AR235: "Hardened heat-affected zones [from thermal cutting] should be removed
    before forming or welding."
  - AR400F: "grind off shear burrs, heat-affected zones from thermal cut edges, and sharp
    corners or gas-cut/punched hole edges on or near the bend axis".
  - For welding Hardox, the thermal-cut oxide or nitride layer, "approximately up to 0.2 mm
    (0.0079") thick", is "usually" removed by grinding (*Welding of Hardox*, cited in §3).
  - Answer to the owner's "grind or not": **grind, for AR plate in the bend zone.** The
    search found no source that gives a minimum grinding depth for plasma-cut edges.

### 2.3 Springback and tonnage

- **Springback, Hardox** (SSAB *Bending Hardox*). For t < 10 mm (0.394 in), springback in
  degrees ≈ tensile strength in MPa ÷ 100, with a die opening of about 10–12t. With SSAB's
  typical tensile strengths, that gives about 12.5° for Hardox 400 (1250 MPa), 14° for
  Hardox 450 (1400 MPa) and 16.5° for Hardox 500 (1650 MPa). Springback grows with yield
  strength, punch radius and die opening. SSAB's BendCalc app predicts it.
- **Tonnage, Hardox** (SSAB):

  P (metric tons) = b·t²·Rm ÷ [(W − Rd − Rp)·9,800]

  b is bend length, t thickness, W die width, Rd die-entry radius and Rp punch radius, all
  in mm; Rm is tensile strength in MPa. SSAB verified it for 90° bends, with peak load at a
  120° opening angle.
- **Tonnage, mild steel air bending** (The Fabricator, from search summaries;
  https://www.thefabricator.com/thefabricator/article/bending/the-4-pillars-of-press-brake-tonnage-limits,
  secondary):

  tons per foot = 575 × t² ÷ V × (material tensile strength ÷ 60 ksi)

  t and V are in inches. Bottoming takes 3–5 times this, and coining 10 times or more.

### 2.4 Hot forming and heating limits

- **Hardox 500:** "The properties of the delivery condition cannot be retained after
  exposure to temperatures in excess of 250ºC" (482 °F). The Hardox 400 product page timed
  out, so its own statement was not read.
- **CMC AR400F, AR450F and AR500F:** heating "must not exceed 400° F without risk of
  lowering the strength and hardness of the material". This covers post-weld stress relief
  and service as well.
- **SSAB, *Welding of Hardox*:** Hardox other than HiTuf and HiTemp should not be stress
  relieved by post-weld heat treatment, "since this may impair the mechanical properties".
- **What this means:** hot forming quenched-and-tempered AR400F, AR450F or AR500 means
  re-hardening, and no mill offers a procedure for that. **Not found:** a hot-forming
  window for AR200 or AR235. SSAB's 1,100 °F post-weld heat treatment shows they tolerate
  heat that would ruin quenched-and-tempered AR plate.
- **A36, heat curving and straightening:** AISC 360 M2.1 limits heated areas to 1,200 °F,
  and to 1,100 °F for A514 and A852 (AISC Steel Solutions Center,
  https://aisc.org/steel-solutions-center/engineering-faqs/2.3.-use-of-heat-in-fabrication;
  the specification text was not read).

### 2.5 SOLIDWORKS sheet metal

- The K-factor is t ÷ T, the neutral-sheet depth over thickness, and
  BA = π(R + KT)·A ÷ 180. Gauge tables and K-factor bend tables are supported. Source:
  SOLIDWORKS help, https://help.solidworks.com/2019/English/SolidWorks/sldworks/c_K_Factor.htm.
- One reseller's rule of thumb (Solid Solutions, 2023,
  https://solidsolutions.co.uk/blog/2023/08/SOLIDWORKS-for-fabrication-what-is-a-k-factor,
  secondary): K = 0.25 when R < T; 0.33 when T ≤ R ≤ 2T; 0.5 when R > 2T. On that rule, every
  AR plate in Table A (R ≥ 2.5t) lands near 0.5, and A36 at 1.5t near 0.33. Better: bend
  test coupons on your own brake and tooling, and build a bend table by material and
  thickness.
- **Model the radius as an air-bend result.** With A36, the inside radius follows the die
  opening (about 16 % of V). With AR plate, it follows the punch radius, and can end
  slightly tighter than the punch.

### 2.6 What to put on a plate drawing

- Material by grade **and** hardness range: for example, "AR400F, 360–444 HBW (SSAB
  AR400F, CMC TruWEAR AR400F or equal)". "AR400" alone does not identify a product.
- Inside bend radius as a minimum, taken from the mill table for the thickness, **and** the
  bend-line direction: "bend line perpendicular to rolling direction". Nesting has to
  respect that note. Grain direction on a plasma nest is a nesting constraint.
- "Grind thermal-cut edges and holes within [X] of bend line, before forming". Set X
  in-house; no source gives a figure.
- "Do not heat above 400 °F" on any quenched-and-tempered AR part: no flame straightening,
  no stress relief.
- Flat-pattern basis: the K-factor or bend table used, so a vendor can reproduce the blank.

### 2.7 ISO, EN and JIS, in brief

- **EN 10025-2.** Table 12 gives minimum inside bend radii for "cold flanging". The "C"
  suffix (for example S355J2C) orders the plate suitable for cold forming. It matters near
  the Table 12 limits, mainly under 30 mm. Earlier UK practice was an inside radius of at
  least 2t. Source: SteelConstruction.info Guidance Note 5.04, *Plate bending*,
  https://steelconstruction.info/images/a/a5/GN-5-04.pdf. The Table 12 values themselves
  were not found.
- **JIS G 3101 (SS400).** The bend test follows JIS Z 2248, with test pieces to JIS Z 2204.
  The current edition is JIS G 3101:2024
  (https://webdesk.jsa.or.jp/preview/pre_jis_g_03101_000_000_2024_e_ed10_ch.pdf). The bend
  angle and radius values were not found.
- **EN 10270-1:2024** for patented spring wire: see §1.1.

---

## 3. Welding

Main sources:

- SSAB, *Welding of Hardox*, 103-en V5 2024, https://www.ssab.com/-/media/41dab0f44e084de1ad187e617bf38f79.ashx
- SSAB online preheat table, https://www.ssab.com/en/support/how-to-process/how-to-weld/preheating-and-interpass-temperature/recommended-interpass-preheating-temperature
- SSAB AR200, AR235 and AR400F pages (§2.1)
- Lincoln Electric, *Gas Metal Arc Welding Product and Procedure Selection*, https://ch-delivery.lincolnelectric.com/api/public/content/3966f03d7d874608a20d73baf0795626
- Lincoln Electric, *Storing and Redrying Electrodes*, https://ch-delivery.lincolnelectric.com/api/public/content/c9885a12d37149b985327956ca3c9e97

### 3.1 Weldability by material

- **A36.** A prequalified base metal under AWS D1.1. Source: clause5.io, citing D1.1:2025,
  https://clause5.io/welding/questions/preheat-for-a36/ (secondary); UFC 3-320-01A (2000),
  https://buildingcriteria1.tpub.com/ufc_3_320_01a/ufc_3_320_01a0022.htm (secondary).
- **AR200 and AR235.** High carbon (0.40 max) and CEV about 0.60–0.65 give them the highest
  preheat in this set, even though they are the softest. SSAB lists E90- and E100-class
  consumables, 300 to 400 °F preheat, slow cooling and an optional 1,100 °F post-weld heat
  treatment.
  - **Flag:** SSAB's consumable list assumes matching strength. For a liner fillet-welded
    to A36, it is reasonable to ask SSAB whether E70 filler is acceptable. SSAB states
    nothing on this.
- **AR400F, Hardox and AR450 or AR500.** Low-carbon boron steels, quenched and tempered.
  Their CEV (0.37–0.58 up to about 1.25 in) is lower than AR200's.
  - SSAB: "all Hardox® grades resist hydrogen cracking better than other wear-resistant
    steels."
  - **Heat-affected-zone softening** is the cost. "Excessive heat input increases the width
    of the heat affected zone (HAZ), which in turn impairs the mechanical properties as well
    as the wear resistance of the HAZ."
  - Low heat input gives a narrower soft zone, more HAZ wear resistance and less
    distortion. SSAB warns that heat input giving t8/5 under 3 s hurts toughness.
  - SSAB's maximum heat-input table is an image and was not read. An older SSAB US brochure
    (2001, superseded) charted it against combined thickness.
- **A227 and A228 wire.** Carbon is 0.45–0.85 % (A227) and 0.70–1.00 % (A228), and the
  strength comes from cold drawing. Welding heat runs far past every stress-relief
  temperature in §1.3.
  - Strain-hardened metal heated by welding "tend[s] to recrystallize and soften in the
    heat-affected zone". Source: The Fabricator, *Metallurgy Matters*,
    https://www.thefabricator.com/thewelder/article/metalsmaterials/metallurgy-matters-welding-s-effect-on-strengthened-st,
    secondary, from a search summary.
  - At this carbon level, fast cooling can also form brittle martensite. That is general
    metallurgy; the search found no source specific to music wire.
  - A forum thread reports welded spring wire breaking at the joint
    (https://cr4.globalspec.com/thread/62304/Hard-Spring-Steel-Wire-Joint-Welding,
    secondary).
  - **Not found:** any mill or SMI procedure for welding spring-temper wire. Treat the weld
    zone as having lost its spring properties.
- **304 and 316.** Good weldability; use the low-carbon L fillers. Lincoln's filler table
  gives ER308, ER308LSi or ER309(LSi) for 304, and ER316, ER316L(Si) or ER308Mo(L) for 316
  and 316L.

### 3.2 Preheat and interpass

Table B carries the numbers. The rules behind them:

- **SSAB, Hardox.** Use the single plate thickness. Where two plates of the same grade
  differ, the thicker one governs. Where grades differ, the plate needing the highest
  preheat governs.
  - The same figures apply to tack welds and root passes. Tacks should be at least 50 mm
    (2 in) long; shorter tacks are allowed on plate up to 8 mm.
  - Measure preheat over 75 mm (3 in) on each side of the joint. Wait 2 min per 25 mm
    (1 in) of thickness before measuring.
  - For plate over 25 mm in a double-V joint, shift the root pass about 5 mm (0.2 in) off
    the plate centerline.
- **The old SSAB rule used combined thickness.** The 2001 SSAB US brochure, *Welding
  HARDOX and WELDOX*, used combined thickness t1 + t2 + t3, with interpass at 300–350 °F.
  It is hosted by Sandvik at
  https://www.mining.sandvik/siteassets/general-documents/download-center/ground-engaging-tools/product-welding-procedures/pwp0030-r0----hardox-welding-guidelines.pdf.
  The 2024 brochure replaces it with single plate thickness. Do not mix the two.
- **AWS D1.1 for A36** (Table 5.11 in D1.1:2025 per clause5.io; AWS's own *Welding Digest*,
  June 2025, cites Table 5.8,
  https://www.aws.org/magazines-and-media/welding-digest/wd-june-2025-preheat-and-interpass/).
  - Use the thickness of the thickest part at the point of welding.
  - Where the base metal is below 32 °F, preheat to at least 70 °F.
  - For mixed joints, the higher base-metal minimum governs (Clause 5.7.2, per clause5.io).
  - Two values sources were found: clause5.io for 2025, and UFC 3-320-01A of 2000 on an
    earlier edition. Both match Table B.
- **D1.1 alternatives** (AWS *Welding Digest*, same issue): Annex B, which uses HAZ-hardness
  control (fillet welds only) or hydrogen control; and AWS D14.8M, which uses the CE, CET,
  CEN or Pcm method. CE uses combined thickness; CET does not.

### 3.3 Hydrogen control

- **SSAB, Hardox and AR400F:** at most 5 ml H₂ per 100 g of weld metal with unalloyed or
  low-alloyed consumables. "Solid wire used in MAG/GMA and TIG/GTA welding can produce these
  low hydrogen contents". For other consumables, get the figure from the maker.
  - Austenitic consumables have no hydrogen limit.
  - AR400F: "maximum weld deposit hydrogen potential of 5 ml/100g".
- **Flux-cored wire:**
  - Hobart E71T-1C/M wires are classified H8 (FabCO 711M: "E71T-1C H8, E71T-1M H8";
    https://www.hobartbrothers.com/uploads/pdf/datasheets/FabCO_711M.pdf).
  - Hobart's AWS D1.8 report for its E71T-8J H8 self-shielded wire, Fabshield XLR-8,
    measured 5.4 ml/100 g as received and 7.7 ml/100 g after 7 days' exposure
    (https://www.hobartbrothers.com/uploads/pdf/product-approvals/AWSD1.8-Hobart_Fabshield_XLR-8_3LotsDDesignator_All.pdf).
  - **H8 FCAW does not meet SSAB's 5 ml limit.** On AR plate, use H4 FCAW or metal-cored
    wire, solid GMAW, or austenitic filler.
- **Lincoln, stick electrodes:**
  - Opened cans of low-hydrogen electrodes go in a cabinet at 250–300 °F (120–150 °C).
  - "Standard EXX18 electrodes should be supplied to welders twice per shift. Moisture
    resistant types may be exposed for up to 9 hours."
  - Redry E7018 and E7028 at 650–750 °F (340–400 °C) for one hour. Redry E8018 to E11018 at
    700–800 °F, at most three times.
  - Electrodes that touched water: pre-dry at 180–220 °F for 1–2 h first.
  - Moisture pickup "may result in hydrogen induced cracking, particularly in steels with a
    yield strength of 80,000 psi (550 MPa) and higher". Every AR400-class plate is over
    that.

### 3.4 Filler by process and pairing

| Pairing | GMAW | FCAW | SMAW | GTAW | Source |
|---|---|---|---|---|---|
| A36–A36 | ER70S-6 (or ER70S-3) | E71T-1C/M; E71T-8 (self-shielded) | E7018; E6010/6011 (Cat. A preheat) | ER70S-x | Lincoln GMAW guide; Hobart |
| AR400F, AR450 or AR500 (Hardox) to itself or A36, carbon-steel filler | ER70S-x or ER80S-x (A5.28 ER70X-X / ER80X-X); metal-cored E7XC-X / E8XC-X H5 | E7XT-X / E8XT-X **H5 or better** | E70X / E80X H5 (E7018 H4R in practice) | ER70X / ER80X | SSAB *Welding of Hardox* Table 5; AR400F page |
| Same, austenitic filler (restrained joints, no preheat possible, thick plate) | **ER307** recommended; ER309 suitable | E307T-X; E309T-X | E307-X; E309-X | ER307; ER309 | SSAB Table 6 |
| AR200 or AR235, by SSAB's list | ER90S-X (V < 0.05 %) | E9XT-X | E9018 / E10018 | — | SSAB AR200 and AR235 pages |
| 304–304 | ER308LSi | not researched | E308L | ER308L | Lincoln filler table |
| 316–316 | ER316LSi | not researched | E316L | ER316L | Lincoln filler table |
| 304–A36 | ER309LSi | not researched | E309L | ER309L | ASSDA FAQ 9; AWS *Welding Journal* Sep 2023 (secondary) |
| 316–A36 | ER309LMo | not researched | E309LMo | ER309LMo | ASSDA FAQ 9 |

- **Undermatching.** SSAB recommends "unalloyed and low-alloyed consumables with a maximum
  yield strength of 500 MPa (72 ksi) ... for Hardox® steel". Higher-strength filler (to
  900 MPa) is allowed only for Hardox 400 and 450 in 0.7–6.0 mm. For fillet welds, the 2001
  brochure says "it is always advisable to select undermatching filler materials".
  - Hobart: "choose filler metals that match the lower strength of the base material and
    have lower hydrogen". Source: *Three Common Challenges of Welding Abrasion-Resistant
    Plate*, updated 2025-11-24,
    https://www.hobartbrothers.com/resources/technical-articles/three-common-challenges-of-welding-abrasion-resistant-plate-and-their-solutions/.
  - With A36 as the other member, the A36 side sets the joint's required strength. That
    makes ER70S-6, E7018 and E71T-1 a match to A36, and an undermatch to the AR plate.
- **Austenitic filler on AR plate.** SSAB prefers 307 first and 309 second: "The AWS 307
  type can withstand hot cracking better than AWS 309."
  - 312 is not in SSAB's table. Lincoln names "Austenitic Types 309 and 312" for dissimilar
    joints, in its ferritic-stainless section.
  - The search found no mill source that recommends 312 on AR plate. Use 307 or 309 unless
    SSAB or the filler maker says otherwise.
- **Stainless to carbon steel.** "Carbon steel must not be welded directly to austenitic
  stainless steels", because the diluted weld forms martensite (ASSDA FAQ 9,
  https://www.assda.asn.au/publications/technical-faqs/faq-9-welding-dissimilar-metals).
  Penetration into the carbon steel is deeper, so the carbon side contributes more dilution.
  Check the joint with the WRC-1992 or Schaeffler diagram.
- **Wear-facing the weld cap.** Where the joint itself wears, SSAB allows a hardfacing cap
  over a 307 or 309 buffer layer.

### 3.5 Shielding gas

| Process and material | Gas | Source |
|---|---|---|
| GMAW, carbon steel, short-circuit | 100 % CO₂ or 75–90 % Ar + 10–25 % CO₂ | Lincoln selection guide |
| GMAW, carbon steel, spray | 82–98 % Ar + 2–18 % CO₂; or 95–98 % Ar + 2–5 % O₂ | Lincoln |
| GMAW, carbon steel, pulsed | 90 % Ar + 7.5 % CO₂ + 2.5 % O₂; 90 % Ar + 10 % CO₂ ("axial spray or GMAW-P") | Lincoln |
| GMAW, Hardox, manual short-arc | 18–25 % CO₂ in Ar | SSAB Table 7 |
| GMAW or FCAW, Hardox, spray | 15–20 % CO₂ in Ar | SSAB Table 7 |
| GMAW, Hardox, robotic spray | 8–18 % CO₂ in Ar | SSAB Table 7 |
| FCAW, E71T-1C / E71T-1M | 100 % CO₂ / 75 % Ar + 25 % CO₂ | Hobart FabCO 711M, D1.8 records |
| FCAW, E71T-8 | none (self-shielded) | Hobart |
| GMAW, austenitic (308L, 309L, 316L Si), short-circuit or STT | 90 % He + 7.5 % Ar + 2.5 % CO₂ ("the most popular ... for stainless"); 98–99 % Ar + 1–2 % O₂; 55 % He + 42.5 % Ar + 2.5 % CO₂ | Lincoln |
| GMAW, austenitic, spray or pulsed | 98 % Ar + 2 % CO₂; 98–99 % Ar + 1–2 % O₂; 55/42.5/2.5 He/Ar/CO₂ | Lincoln |
| GTAW, all | 100 % Ar | SSAB Table 7 |

Lincoln limits the 90/7.5/2.5 tri-mix in pulsed spray to stainless "greater than .062"
(1.6 mm) thick". GMAW runs on DC electrode positive (Lincoln). SSAB's rule of thumb for gas
flow: liters per minute equal to the nozzle's inside diameter in mm.

### 3.6 Distortion and post-weld treatment

- **Distortion** (SSAB, *Welding of Hardox*):
  - Use the lowest practical heat input and the smallest weld cross-section.
  - Use symmetric welds and balanced sequences. Preset or clamp the parts.
  - Keep the root gap even and at most 3 mm (1/8 in). Space tacks closely.
  - Weld back-step or skip, and from rigid areas toward free ends.
  - Start and stop at least 50–100 mm (2–4 in) from corners.
- **Post-weld treatment:**
  - Hardox: none (see §2.4). AR400F to AR500F: never above 400 °F (CMC).
  - AR200 and AR235: slow cool; 1,100 °F post-weld heat treatment is "suggested to
    minimize cold cracking" (SSAB).
  - A36: no source read states a requirement. D1.1's stress-relief clause applies only where
    the contract calls for it; that clause was not read.

### 3.7 Code status: qualified WPS or shop practice

- AWS D1.1/D1.1M:2025-AMD1 is the current edition. It covers welding of load-bearing
  structural steel (https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/).
  In 2025 its prequalified base-metal table became Table 5.6 (ANSI blog summary,
  secondary).
- **A36 is prequalified.** A36-to-A36 work with prequalified joints, ER70S-6, E7018 or
  E71T-1, and the Table B preheats can run on a prequalified WPS under D1.1.
- **AR plate is not on the prequalified list.** This is inferred, not confirmed in the code
  text. Forum readings of D1.1 say a WPS with an unlisted base metal "shall be qualified" by
  test, and that the qualification covers only the base-metal combination tested
  (https://app.aws.org/forum/topic_show.pl?tid=5147 and others; secondary). A
  D1.1-governed AR-to-A36 joint therefore needs a PQR for each AR grade, paired with A36.
- **When D1.1 applies at all.** D1.1 applies where a contract invokes it or the weld carries
  structural load. A wear liner stitched to an A36 frame may be outside its scope. AWS
  D14.0:2024, *Machinery and Equipment Welding Specification*, reportedly combines and
  replaces D14.1, D14.3, D14.4 and D14.5. It may fit crusher and screen-machine parts
  better. Source: AWS *Welding Digest*, July 2024, from a search summary,
  https://www.aws.org/magazines-and-media/welding-digest/wd-jul-24-up-close-with-the-aws-d14-committee.
  Its text was not read.
- **Recommendation:** put the code on the drawing, either "Weld per AWS D1.1" or "Weld per
  shop procedure SP-xx". Write a shop procedure for each AR pairing from the mill figures
  above, and qualify it by test where a customer requires it.

### 3.8 What to put on drawings and in shop procedures

- **Drawing:** weld symbols with size, length and pitch; the code or shop procedure; the
  filler class where it is not obvious ("309L" on stainless-to-carbon, "ER70S-6 / E7018 H4R"
  on AR-to-A36).
  - Mark "grind cut edges at weld joints" on AR plate.
  - Mark "do not heat AR above 400 °F" on quenched-and-tempered AR parts.
  - Avoid weld stops at corners on liner stitch welds.
- **Shop procedure, one per pairing:**
  - Base metals, with grade and producer, and the thickness range.
  - Process, filler, diameter and hydrogen class.
  - Gas and flow rate.
  - Preheat and maximum interpass by thickness, as in Table B: how to measure, where, and
    after what wait.
  - Heat-input range in kJ/in.
  - Tack length.
  - Electrode storage and exposure rules.
  - Sequence and distortion controls.
  - Post-weld treatment (none on quenched-and-tempered AR).
  - Inspection.

---

## 4. What a researcher needs from the shop to make this specific

**Welding**

1. Welding machines: make, model, processes (CV/CC), pulse and STT-type waveforms, and
   amperage and duty cycle. Engine drives or portables for field repair?
2. Wire feeders and guns. Push-pull for stainless or soft wire?
3. Wires in use: class, diameter, brand and **hydrogen designation** (H4 or H8). Stick
   electrodes: class, size, H4R or not. Stainless fillers: 307, 309L, 309LMo, 308L, 316L,
   312.
4. Gases on hand, and whether the supplier can provide tri-mix or 90/10. Bulk or cylinder.
5. Polarity practice for each process, especially self-shielded FCAW, which runs DCEN.
6. Rod ovens: number, setpoints, and portable caddies. Wire storage practice.
7. Preheat equipment: torches, induction, resistance mats. Temperature measurement: crayons
   or contact thermometers.
8. Positioners, turntables, manipulators, fixtures, robots.
9. Existing WPSs and PQRs, prequalified or by test, under which code. Welder qualification
   records (WPQ) by process and position.
10. Customer and code requirements by product line: D1.1, D14.x, mining-company specs,
    and any requirement for a CWI or third-party inspector.
11. Inspection: visual only, or MT, PT or UT? Hardness checks on the HAZ of AR plate?
12. Which AR producers are actually bought: SSAB, CMC, Nucor or distributor generic. Do mill
    certificates come with every heat? Does anyone record the rolling direction on the
    plate?
13. Thickest AR-to-A36 joint built, and the most restrained joint, such as crusher liners
    and backing plates.

**Forming**

14. Press brake: make, model, tonnage, bed length, CNC, crowning.
15. Tooling: punch radii on hand, die openings, die-edge radii, roller dies, and the
    hardness of tooling relative to AR400 and up.
16. Largest thickness and AR grade bent today, and any crack history.
17. Plate rolls: make, capacity by thickness and width, pre-bend capability.
18. Plasma: make, model, gases (O₂, air or N₂). Bevel head? Is there a grinding step at
    bend lines and weld joints today?
19. Wire-forming machines: CNC wire benders, hook-forming presses, the diameter range per
    machine, and bend-pin sizes.
20. Wire suppliers and the specifications they certify to: A228, A227 Class I or II, A229,
    A313 302/304/316 spring temper or annealed. Does any wire arrive pre-coated?
21. Ovens for spring stress relief: size, controller, records.
22. Whether any spring or music wire is ever welded today, such as hook strips or wire
    ends, and for what purpose.

**CAD**

23. The SOLIDWORKS version and whether sheet-metal gauge or bend tables exist. The K-factor
    and bend-deduction values in use, and where they came from.

---

## 5. Gaps and things to verify

- ASTM A6 Appendix X4 (the current A36 cold-bending table) and the ASTM wrap-test mandrel
  sizes were not read; ASTM prohibits AI use of its standards. Check them in licensed
  copies.
- The AWS D1.1 text was not read. A36 preheat values come from two secondary sources that
  agree. AR plate's prequalified status is inferred.
- The SMI handbook's stress-relief table was not found. The figures in §1.3 come from
  spring makers and a forum post.
- Not found: Hardox 400's own heating-limit statement (the page timed out); SSAB's
  maximum-heat-input chart (an image); EN 10025-2 Table 12 values; JIS G 3101 bend-test
  values; Nucor Invincia, Cleveland-Cliffs and Algoma data sheets.
- SSAB's AR200 and AR235 figures for preheat and consumables (E90/E100) look conservative
  for liner fillet welds to A36. Ask SSAB technical support.
- AR plate from 2 to 5 in falls outside SSAB AR400F (2 in max) and CMC TruWEAR (0.5 in
  max). Confirm which producer's data governs before writing a procedure for those
  thicknesses.
