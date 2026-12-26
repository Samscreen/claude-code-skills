# Structural and wear plate

Read this for choosing and specifying steel plate: A36, A572 Grade 50, A514, AR grades and
branded wear plate, what a purchase order must state, how thickness changes the guarantees, the
EN and ISO equivalents, and where the steel was melted.

It covers plate as bought: grade, guarantees, tolerances, certificate and origin. The
`plate-cutting-and-machining` module takes cutting and machining, `plate-and-sheet-forming`
bending and rolling, `welding-procedures` welding, `wear-surfacing` overlays and hardfacing,
and `screen-media` screen panels.

## Rules

1. **Choose by what the part does.** A part that carries load is structural plate, bought on
   guaranteed yield and tensile strength. A surface that wears is abrasion-resistant (AR) plate,
   bought on guaranteed Brinell hardness. Where a part does both, make the structure from
   structural plate and bolt or weld an AR liner to it. Don't hot-dip galvanize the AR (fact
   `fin-ar-soft`).
2. **Strength and hardness are separate guarantees.** A514 guarantees yield (fact
   `plate-a514-yield`) but is not wear plate: a mill's A514-class grade has no minimum hardness
   (fact `plate-algoma100-hardness`). AR plate guarantees hardness; its tensile strength is
   typical only (fact `plate-ar400f-tensile`).
3. **"AR400" is a trade designation, not a specification.** No ASTM, ASME, EN or ISO standard
   defines AR grades; producers cite ASTM A6 (fact `plate-a6-current`) for tolerances. China's
   NM grades (fact `plate-gbt24186`) are the one national exception. A purchase order states:
   - the Brinell window with both limits, the test method, depth below the surface and frequency;
   - core hardness, where the part relies on it;
   - maximum chemistry and a carbon equivalent (CEV) cap, reported per heat;
   - Charpy energy, temperature and orientation, where impact or cold service matters;
   - the tolerance standard and class for thickness and flatness;
   - an EN 10204 type 3.1 certificate or a heat-specific mill test report with measured values;
   - marking traceable to heat and plate, the approved producers, and melt origin when required.
4. **Compare windows, not names.** Sellers' "AR400" and "AR500" windows differ. A 362 HBW plate
   meets fact `plate-ar400f-hardness` but not fact `plate-hardox400-hardness`. Accept a
   substitute only when its whole window, and its test depth, lies inside the ordered one.
5. **A brand is a guaranteed property set.** Hardox adds a located window, a core-hardness
   guarantee (fact `plate-hardox-core`) and a thickness guarantee (fact
   `plate-hardox-thickness-tol`), but its 400, 450 and 500 give toughness only on agreement
   (fact `plate-hardox400-impact`); a Tuf grade guarantees it (fact `plate-hardox500tuf-impact`).
   Check each guarantee the drawing relies on before substituting.
6. **Read the guarantee for the actual thickness.** A514's yield steps down over 2-1/2 in
   (65 mm). EN yield falls band by band (fact `plate-s355-thickness`), so S355 matches A572
   Grade 50 only in thinner plate. Thick AR plate may soften at the core (fact
   `plate-algotuf-core`): order core hardness for thick liners and machined pockets.
7. **Order toughness; never assume it.** A36, A572 and A514 carry no Charpy test unless a
   supplementary requirement orders one. EN grades carry it in the name (JR, J0, J2, K2; Q, QL).
   Most AR plate gives typical values only.
8. **Crosswalk on the same test basis.** ASTM states yield point or 0.2 % offset yield and
   elongation on 2 in or 8 in; EN states upper yield ReH and elongation on 5.65√S0. Tolerances
   follow ASTM A6 or EN 10029's classes. Name one specification, its edition and one unit system.
9. **Melt origin comes from the certificate, not the address.** When a purchase order requires a
   melt origin, require the country of melt and pour, and of rolling, for each heat on the
   certificate. A rolling mill may roll imported slab. Rules such as fact `plate-baba-melt`
   count from the melt, and some producers state it (fact `plate-invincia-origin`).
10. **Never substitute AR for structural plate, or structural for AR, without engineering.**
    Write the specification and grade, such as "ASTM A514 Grade S", never a trade name.

## Mistakes

- **Treating AR400 as stronger A36.** Its strength and toughness are typical only, so a load
  path built of it has no design basis.
- **Buying A514 as wear plate.** Its hardness is about AR235's, and only thin plate has a
  hardness requirement.
- **Ordering "AR400" with nothing else.** Any window, depth, chemistry or certificate then
  passes. AI assistants often write "AR400 per ASTM": no such ASTM specification exists.
- **Calling Hardox "the same as AR400".** Both are quenched boron steel, but the guarantees
  differ; where a drawing names the brand, only it or an approved equal passes.
- **Reading a portable hardness test on mill scale against the certificate.** Producers test
  below the decarburized skin; a surface reading runs low.
- **Matching EN and ASTM grades by the number in the name.** S355 and A572 Grade 50 part ways as
  plate thickens, and elongation can't be compared across gauge lengths.
- **Taking a US address as melt origin.** Only the certificate's melt line shows it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Grade against duty | A load-bearing part in AR plate, or a wear face in A36 or A514 | `BLOCKER` | Structural plate for the load path; an AR liner for the wear |
| AR order content | "AR400" or "AR500" with no window, test depth, CEV cap or certificate | `GAP` | Add each item of rule 3 |
| Substitution | An "equivalent" accepted without comparing windows and guarantees | `GAP` | Compare by rules 4 and 5; get engineering's approval in writing |
| Thickness band | A property taken from the thinnest band for thick plate | `DRIFT` | Read the value for the actual thickness |
| Toughness | Impact or cold service with no Charpy ordered | `GAP` | Order energy, temperature and orientation |
| Certificate | Typical values, combined element columns, or no plate ID | `GAP` | Require a heat-specific certificate with measured values |
| Origin | A melt-origin requirement checked against the supplier's address | `BLOCKER` | Require country of melt and pour per heat |

## Why

### Strength and hardness are separate guarantees

- **The advice:** buy structure on yield and tensile, wear surfaces on Brinell hardness.
- **The reason:** each family guarantees one property and leaves the other typical. A514's
  hardness sits near AR235's; AR strength is printed as typical, and one producer says its AR235
  is not for structural use (fact `plate-ar235-not-structural`).
- **What others do, and why:** equipment builders make frames of A572 Grade 50 and bolt AR
  liners to them, so a liner is replaced without touching the structure.
- **What it costs:** two grades in stock, and the joints between them.
- **When to choose differently:** engineering may let a wear grade with guaranteed toughness
  carry modest load on its guaranteed values.

### A trade name is not a specification

- **The advice:** write the property set on the order, not "AR400".
- **The reason:** each mill sets its own window, test depth and chemistry, and an unstated item
  can't be rejected.
- **What others do, and why:** some buyers name a brand or an approved list, which fixes the
  guarantees at the cost of competition.
- **What it costs:** a longer order, and fewer suppliers that can meet every line.
- **When to choose differently:** a part with no life requirement may need only a window.

### Read the guarantee for the thickness

- **The advice:** take each value from the band the plate falls in.
- **The reason:** thick plate cools slower in the quench and needs more alloy to harden at the
  core, and EN and A514 yields step down with thickness.
- **What others do, and why:** some brands guarantee core hardness over their whole range;
  others warn of softening.
- **What it costs:** a core-hardness requirement narrows the producers and raises the price.
- **When to choose differently:** a liner replaced before it wears deep needs no core guarantee.

### Origin is proven by the melt line

- **The advice:** when a purchase order requires a melt origin, ask for country of melt and pour
  per heat on the certificate.
- **The reason:** a certificate from a rolling-only mill names that mill, not the melt shop, and
  rules such as fact `plate-baba-melt` count from the melt.
- **What others do, and why:** public-works buyers check the melt line on the mill test report,
  not a supplier's letter.
- **What it costs:** stock without a melt line can't be used.
- **When to choose differently:** with no origin requirement, heat number and chemistry suffice.

### No substitution without engineering

- **The advice:** route any swap between structural and AR plate, or between brands, through
  engineering, in writing.
- **The reason:** a swap changes which property is guaranteed: a harder plate may be untested
  for strength, or crack where the design expects ductility.
- **What others do, and why:** an approved-equal list records each comparison once.
- **What it costs:** a delay when the ordered grade is short.
- **When to choose differently:** a substitute inside every ordered limit, on a list engineering
  approved, needs no new review.

## Facts

Editions and producers' guarantees, each named elsewhere in this module by its ID. Checked
2026-12-07.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `plate-a514-current` | ASTM A514/A514M-22 is current, to 6 in (150 mm) | [ASTM](https://store.astm.org/a0514_a0514m-22.html) | "quenched and tempered alloy steel plates of structural quality" | 2026-12-07 | 2027-12-07 |
| `plate-a514-yield` | A514 yield is 100 ksi (690 MPa) minimum to 2-1/2 in, 90 ksi (620 MPa) over 2-1/2 to 6 in | [SSAB A514](https://www.ssab.com/en-us/brands-and-products/commercial-steel/structural-steel/astm-a514) | "Plates > 2-1/2\" and ≤ 6\" in thickness have a minimum Yield Strength requirement of 90 ksi" | 2026-12-07 | 2027-12-07 |
| `plate-a6-current` | ASTM A6/A6M-26a is current (updated 2026-04-27) | [ASTM](https://store.astm.org/a0006_a0006m-26a.html) | "This general requirements specification covers a group of common requirements" | 2026-12-07 | 2027-06-07 |
| `plate-gbt24186` | GB/T 24186-2022, China's NM wear-plate standard, in force 2023-05-01 | [SAMR](https://std.samr.gov.cn/gb/search/gbDetailed?id=EB58F4DA9202B2A2E05397BE0A0A7D33) | "GB/T 24186-2022" | 2026-12-07 | 2027-12-07 |
| `plate-ar235-not-structural` | SSAB AR235 is made to chemistry only, not for structure | [SSAB AR235](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/235) | "AR235 is not intended for structural applications." | 2026-12-07 | 2027-12-07 |
| `plate-ar400f-hardness` | SSAB AR400F: 360–444 HBW, 0.020–0.118 in (0.5–3.0 mm) below the surface | [SSAB AR400F](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f) | "on a milled or ground surface" | 2026-12-07 | 2027-12-07 |
| `plate-ar400f-tensile` | SSAB AR400F's tensile strength is typical, not guaranteed | [SSAB AR400F](https://www.ssab.com/en-us/brands-and-products/commercial-steel/abrasion-resistant-steels/400f) | "Typical tensile strength (ksi), not guaranteed" | 2026-12-07 | 2027-12-07 |
| `plate-hardox400-hardness` | Hardox 400: 370–430 HBW, 0.5–3 mm (0.020–0.118 in) below the surface | [SSAB Hardox 400](https://www.ssab.com/en/brands-and-products/hardox/product-program/400) | "on a milled surface 0.5 – 3 mm below surface" | 2026-12-07 | 2027-12-07 |
| `plate-hardox-core` | Hardox core hardness is guaranteed at 90 % of the minimum | [SSAB Hardox 400](https://www.ssab.com/en/brands-and-products/hardox/product-program/400) | "Minimum core hardness is 90 % of the guaranteed minimum hardness." | 2026-12-07 | 2027-12-07 |
| `plate-hardox400-impact` | Hardox 400 impact toughness is typical; tested by agreement | [SSAB Hardox 400](https://www.ssab.com/en/brands-and-products/hardox/product-program/400) | "Impact toughness measured upon agreement." | 2026-12-07 | 2027-12-07 |
| `plate-hardox500tuf-impact` | Hardox 500 Tuf guarantees 27 J (20 ft-lb) transverse: at −40 °C (−40 °F) to 8 mm, at −20 °C (−4 °F) for 8.1–38.1 mm | [SSAB Hardox 500 Tuf](https://www.ssab.com/en/brands-and-products/hardox/product-program/500-tuf) | "Transverse test, guaranteed impact energy" | 2026-12-07 | 2027-12-07 |
| `plate-hardox-thickness-tol` | Hardox thickness is closer than EN 10029 Class A to 80 mm; minus −0.5 mm (−0.020 in) at 8–15 mm | [Hardox Guarantees v5 (PDF)](https://www.ssab.com/-/media/files/en/hardox/155--en--hardox-guarantees--v5--2026.pdf) | "closer than those specified in EN 10029 (Class A), except for thicknesses exceeding 80 mm" | 2026-12-07 | 2027-12-07 |
| `plate-algotuf-core` | AlgoTuf 400F is 360–440 HBW under 2.25 in (57 mm); thicker plate may soften at the core | [Algoma (PDF)](https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf) | "there may be some softening in the core, below the 360 HBW minimum value" | 2026-12-07 | 2027-12-07 |
| `plate-algoma100-hardness` | Algoma 100 (A514 Grade S) is typically 240–300 HBW, no minimum | [Algoma (PDF)](https://www.algoma.com/wp-content/uploads/2025/09/Heat-Treated-Steel-Plate-6-1.pdf) | "although there is no minimum hardness specified for this grade" | 2026-12-07 | 2027-12-07 |
| `plate-s355-thickness` | S355 (EN 10025-2) yield: 355 MPa (51.5 ksi) to 16 mm, 315 MPa (45.7 ksi) at 80–100 mm | [SSAB Multisteel SN](https://www.ssab.com/en/brands-and-products/ssab-multisteel/product-offer/ssab-multisteel-sn) | "S355K2+N, S355J2+N, S355J0+N and S355JR+N according to EN 10025-2" | 2026-12-07 | 2027-12-07 |
| `plate-invincia-origin` | Nucor states its Invincia AR plate is US melted | [Nucor](https://nucor.com/invincia) | "Invincia steel plate is melted and manufactured in the USA" | 2026-12-07 | 2027-12-07 |
| `plate-baba-melt` | Build America, Buy America counts steel's origin from the melt | [2 CFR 184.3](https://www.law.cornell.edu/cfr/text/2/184.3) | "from the initial melting stage through the application of coatings" | 2026-12-07 | 2027-12-07 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [ASTM International](https://store.astm.org/) standard pages | Editions and scopes | Copyright ASTM; titles and short quotes only |
| [SSAB](https://www.ssab.com/) data sheets and Hardox Guarantees | Producers' windows, test depths and guarantees | Copyright SSAB; stated in our own words with short quotes |
| [Algoma](https://www.algoma.com/) and [Nucor](https://nucor.com/) product pages | Core softening, A514-class hardness, melt origin | Copyright of each producer; own words, short quotes |
| [SAMR](https://std.samr.gov.cn/) standard record | GB/T 24186 edition and dates | Chinese government record; facts only |
| [2 CFR 184.3](https://www.law.cornell.edu/cfr/text/2/184.3) | Melt-based origin rule | US federal regulation, public domain |
