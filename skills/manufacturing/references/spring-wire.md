# Spring wire

Read this for buying, testing and forming spring wire from 0.030 to 0.500 in (0.76 to 12.7 mm):
the ASTM grade, what its mill tests prove, hook radii, springback, stress relief, coatings and
hydrogen, tool marks, stainless against carbon wire, and the callout and certificate.

It covers hard-drawn wire to ASTM A227 Class I and II, music wire to A228, and stainless spring
wire to A313 Types 302 and 304, with oil-tempered A229 and high-carbon A510 for comparison. The
`screen-media` module takes cloth callouts and hooks against the deck, `wire-welding` takes
welding wire, `tool-steel-tooling` the steel for pins and dies, and `plate-and-sheet-forming`
hooks bent in plate or sheet.

## Rules

1. **Order the grade the duty needs, by specification, edition and class or type.** A227 is for
   springs and forms "not subject to high stress" (fact `spring-a227-scope`); Class II starts
   where Class I's tensile band ends. A228 music wire is for high stress or fatigue (fact
   `spring-a228-scope`), and its Type 2 may replace Type 1, not the reverse. A313 covers
   stainless (fact `spring-a313-scope`), with 302 Class 1 and 304 in one tensile table. A229 has
   two classes (fact `screen-a229-classes`); A510 wire has no tensile unless ordered (fact
   `screen-a510-precedence`). Music wire's table stops at 0.283 in (7.2 mm), larger sizes by
   agreement, so 0.312 to 0.500 in is A227 Class II or A229.
2. **Read tensile as a band for each diameter, falling as wire grows.** Each size has a minimum and
   a maximum, interpolated between rows. From 0.030 to 0.500 in, A227 Class I loses about two fifths
   of its strength; music wire runs about a quarter above Class I at the same size; 302 and 304 fall
   faster than carbon wire and end well below Class I at 0.500 in. Take metric values from the
   metric table, not by converting.
3. **Know what each mill test proves; none proves a hook.** Tension checks the table: A227 tests
   one coil in ten and every heat. Wrap winds close turns round a mandrel of a set multiple of
   the diameter, with no split allowed: ductility and surface for coiling, once, unloaded.
   Torsion, on music wire 0.028 in (0.70 mm) and up (fact `spring-a228-tests`), counts twists to
   failure over 100 diameters and is sensitive to small material differences (fact
   `spring-a938-torsion`), so it finds seams, decarburization and uneven drawing. A313's coil
   test stretches a wound sample for even pitch (fact `spring-a313-tests`); its cast test drops
   a loop to lie flat.
4. **Give a formed hook an inside radius of at least 1d when static and 2d when it cycles.**
   The wrap mandrel is the tightest bend the mill proves on straight wire. Outer-fiber strain is
   about d / (2R + d) at inside radius R: 50 % wound on itself, 33 % at 1d, 20 % at 2d. A hook
   adds load, vibration and tool marks, so take the larger radius (pin diameter 2R):

   | d, in (mm) | 1d static, in (mm) | 2d fatigue, in (mm) |
   |---|---|---|
   | 0.030 (0.76) | 0.030 (0.76) | 0.060 (1.52) |
   | 0.125 (3.18) | 0.125 (3.18) | 0.250 (6.35) |
   | 0.250 (6.35) | 0.250 (6.35) | 0.500 (12.7) |
   | 0.500 (12.7) | 0.500 (12.7) | 1.000 (25.4) |

5. **Prove the bend on every heat the standard leaves unproved.** A227 sets wire over 0.312 in
   (8.0 mm) apart from its wrap mandrels, and A228 leaves wrap and torsion over 0.283 in to
   agreement. Write the agreed test on the order, or bend a first article from each new heat on
   the production pin, read the outside of the bend at 10x, and file it with the certificate.
6. **Set overbend by trial on each lot.** Springback grows with yield strength over modulus and
   with radius over diameter: music wire most, stainless more than carbon wire of equal
   strength for its lower modulus, and a 2d radius more than 1d. One size's tensile band moves
   a hook angle from lot to lot, so bend a few pieces per new lot, set the stop, and record lot,
   tensile and overbend.
7. **Stress relieve after forming, well below the temper; never heat wire to bend it.** Spring
   makers relieve hard-drawn wire near 550 °F (288 °C) for 20 min, music wire near 500 °F
   (260 °C) for 30 min, and 302 at 600 to 650 °F (316 to 343 °C) for 30 min. Carbon coils
   tighten and stainless coils open, so measure angles after the oven. A torch at forming heat
   removes the cold-drawn strength; `screen-media` has the one exception, a maker's controlled
   anneal. Form, relieve, then coat.
8. **Never hot-dip galvanize formed spring wire.** The process pickles in acid, then holds the
   part at 830 °F (443 °C) (fact `spring-aga-bath-temp`), above every stress-relief temperature,
   and can speed embrittlement that forming set up (fact `spring-a143-galv-embrittle`). Instead,
   form wire coated at size and drawn to size (fact `spring-a764-coated`) or zinc-coated music
   wire; use mechanical zinc (fact `spring-aga-mech-zinc`); or electroplate and bake (fact
   `spring-b1031-bake`), with bake and longest delay on the plater's order, proved on parts
   under sustained load (fact `spring-b1031-validate`). For plated fasteners the
   risk climbs above 39 HRC (fact `fin-he-39hrc`), roughly 1,220 MPa (177 ksi): music wire and
   the finer hard-drawn sizes are above it, and a formed hook holds tensile stress.
9. **Keep tool marks off the working surface, above all inside the bend.** Marks about 3 % of
   the diameter deep halved the fatigue strength of unpeened springs (fact
   `spring-jsse-tool-marks`), and marks inside a hook were worst (fact `spring-jsse-hook-marks`).
   Bend over hardened, polished pins; keep serrated jaws off the working length; reject nicks.
10. **Choose 304 where corrosion governs and impact is low, carbon wire where abrasion and impact
    govern.** Carbon spring wire rusts readily (fact `spring-haver-carbon-rust`); 304 cracks under
    long chloride exposure (fact `spring-haver-304-chloride`), and 316, which pits less in brine,
    can crack the same way under tension: ask a corrosion engineer before a loaded part depends on
    either. Stainless loses strength faster with size, has a lower modulus and anneals where welded,
    so wet stainless wire goes up a size or to 302. No published test ranks 304 against carbon wire
    in wet abrasive slurry: run the paired trial the `screen-media` module gives.
11. **Write a callout that leaves nothing to the mill, and order the certificate.** A227 and
    A228 list certificates and test reports among options the buyer must name. Give
    specification and edition, class or type, decimal diameter and tolerance, coils or cut
    lengths, finish, "free of welds" where a mill weld would land in a part, and, over 0.312 in,
    the agreed bend test:

    ```text
    WIRE, SPRING, ASTM A227/A227M-24 CLASS II, 0.375 IN DIA, COILS, OILED.
    FREE OF WELDS. BEND TEST AS AGREED, OVER 0.312 IN. MILL TEST REPORT
    REQUIRED: HEAT NO., CHEMISTRY, ACTUAL TENSILE PER LOT, WRAP OR BEND RESULT.
    ```

    Music wire's report adds torsion; A313 names "Type 302 Class 1" or "Type 304".

## Mistakes

- **Ordering "music wire" at 0.375 or 0.500 in.** A228 stops at 0.283 in; above it the mill
  sets the properties. Order A227 Class II or A229.
- **Reading the wrap mandrel as a design radius.** It proves one unloaded bend; a vibrating hook
  bent there cracks outside. Assistants quote the mandrel as the minimum radius.
- **Trusting a distributor's data sheet.** It gives typical values, not the heat's.
- **Galvanizing or torch-heating hooks.** Heat takes the strength; the pickle adds hydrogen.
- **Calling 304 "stainless, stronger".** At large sizes it's weaker than hard-drawn wire.
- **One overbend for every coil.** Springback moves with each lot's tensile.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Callout | Grade, edition, class or type, diameter, finish | `GAP` per missing item | Rule 11 |
| Size against grade | A228 over 0.283 in with no agreed properties | `BLOCKER` | A227 Class II or A229 |
| Certificate | No mill report, heat number or actual tensile | `GAP` | Rule 11 |
| Hook radius | Under 1d, or under 2d on a cycling hook | `BLOCKER` | Rule 4 |
| Heavy hard-drawn wire | Over 0.312 in, no agreed test or first-article bend | `GAP` | Rule 5 |
| Finish | Hot-dip galvanized after forming | `BLOCKER` | Rule 8 |
| Plating order | Electroplate with no bake or delay stated | `GAP` | Rule 8 |
| Tooling | Serrated grips or rough pins on the working length | `DRIFT` | Rule 9 |
| Overbend | One setting for every lot | `DRIFT` | Rule 6 |

## Why

### The hook radius, not the wrap mandrel

- **The advice:** 1d inside radius for static hooks, 2d for hooks that cycle.
- **The reason:** the wrap test bends clean, straight wire once; it says nothing of a hook
  loaded millions of times with a pin mark inside the bend. Cutting the strain from a third to
  a fifth leaves room for both.
- **What others do, and why:** spring makers bend production forms at the wire's diameter and
  open extension-spring hooks to about twice it for life.
- **What it costs:** larger pins, longer hooks, more springback.
- **When to choose differently:** a design proved on a fatigue rig with the real hook.

### A first-article bend per heat

- **The advice:** bend a sample from each heat where the standard sets no bend test.
- **The reason:** heavy hard-drawn wire may arrive with only a tensile result, and ductility
  varies by heat; a crack found at the first piece costs a coil, not a machine.
- **What others do, and why:** buyers write an agreed bend test into the order.
- **What it costs:** a piece of wire, ten minutes and a magnifier.
- **When to choose differently:** the mill reports an agreed bend test on that heat.

### Coated wire instead of galvanizing

- **The advice:** buy zinc on the wire, or use a finish that adds little hydrogen or heat.
- **The reason:** the bath sits above the stress-relief range, so the hook comes out weaker,
  and the pickle puts hydrogen into the hardest wire in the shop.
- **What others do, and why:** spring makers sell pre-coated music wire to avoid plating.
- **What it costs:** a thinner coat than hot-dip, bare cut ends, fewer sizes.
- **When to choose differently:** parts proved by test after the actual galvanizing process.

## Facts

Each named above by its ID. Checked 2026-12-09.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `spring-a227-scope` | ASTM A227/A227M-24: two classes, low-stress springs and forms | [ASTM](https://store.astm.org/a0227_a0227m-24.html) | "not subject to high stress or requiring high fatigue properties" | 2026-12-09 | 2027-12-09 |
| `spring-a228-scope` | ASTM A228/A228M-18(2024)e1 music wire, two types | [ASTM](https://store.astm.org/a0228_a0228m-18r24e01.html) | "springs subject to high stresses or requiring good fatigue properties" | 2026-12-09 | 2027-12-09 |
| `spring-a228-tests` | A228 requires tension, wrap and torsion tests | [ASTM](https://store.astm.org/a0228_a0228m-18r24e01.html) | "tension test, wrap test, and torsion tests" | 2026-12-09 | 2027-12-09 |
| `spring-a313-scope` | ASTM A313/A313M-18(2025) stainless spring wire | [ASTM](https://store.astm.org/a0313_a0313m-18r25.html) | "austenitic, austenitic-ferritic, and age-hardenable stainless steel round spring wire" | 2026-12-09 | 2027-12-09 |
| `spring-a313-tests` | A313 names wrap, coil and bend tests | [ASTM](https://store.astm.org/a0313_a0313m-18r25.html) | "wrap test, uniformity (coil test), and bend test" | 2026-12-09 | 2027-12-09 |
| `spring-a938-torsion` | ASTM A938-18(2024) torsion test | [ASTM](https://store.astm.org/a0938-18r24.html) | "sensitive to minor variations in materials" | 2026-12-09 | 2027-12-09 |
| `spring-a764-coated` | ASTM A764-07(2026): coated at size and drawn to size | [ASTM](https://store.astm.org/a0764-07r26.html) | "metallic coated, hard-drawn, carbon steel spring wire" | 2026-12-09 | 2027-12-09 |
| `spring-a143-galv-embrittle` | ASTM A143/A143M-07(2020): galvanizing can speed embrittlement | [ASTM](https://store.astm.org/a0143_a0143m-07r20.html) | "susceptibility to embrittlement in certain steels that can be accelerated by galvanizing" | 2026-12-09 | 2027-12-09 |
| `spring-b1031-bake` | ASTM B1031-26: baking usually mitigates plating hydrogen | [ASTM](https://store.astm.org/b1031-26e01.html) | "can usually be mitigated or prevented by baking after electroplating" | 2026-12-09 | 2027-12-09 |
| `spring-b1031-validate` | B1031: a bake must be proved by test | [ASTM](https://store.astm.org/b1031-26e01.html) | "it cannot be assumed that baking will always effectively eliminate the risk" | 2026-12-09 | 2027-12-09 |
| `spring-iso4042-current` | ISO 4042:2022 (Amd 1:2026) is current; 2018 superseded | [Lituo](https://www.tjlituo.com/hydrogen-embrittlement-in-fasteners/), [ANSI](https://blog.ansi.org/ansi/iso-4042-2022-fasteners-electroplated-coating/) | Checked by hand, 2026-12-26: “ISO 4042:2022, including Amendment 1:2026” and “revises the 2018 edition” | 2026-12-26 | 2027-12-26 |
| `spring-aga-bath-temp` | Hot-dip zinc bath at 830 °F (443 °C), after acid pickling | [AGA](https://galvanizeit.org/uploads/publications/Zinc_Coatings.pdf) | "molten (830 F) zinc bath" | 2026-12-09 | 2027-12-09 |
| `spring-aga-mech-zinc` | Mechanical zinc (ASTM B695) is mostly used on high-strength fasteners | [AGA](https://galvanizeit.org/uploads/publications/Zinc_Coatings.pdf) | "most commonly used on high-strength fasteners" | 2026-12-09 | 2027-12-09 |
| `spring-jsse-tool-marks` | Marks about 3 % of d deep halve unpeened springs' fatigue strength | [J-STAGE](https://www.jstage.jst.go.jp/article/trbane1952/1985/30/1985_30_117/_article/-char/en) | "the fatigue strength will be weakened by about 50%" | 2026-12-09 | 2027-12-09 |
| `spring-jsse-hook-marks` | Marks inside an extension-spring hook | [J-STAGE](https://www.jstage.jst.go.jp/article/trbane1952/1985/30/1985_30_117/_article/-char/en) | "will weaken the fatigue strength remarkably" | 2026-12-09 | 2027-12-09 |
| `spring-haver-304-chloride` | A screen maker: 304 under prolonged high chloride | [Haver & Boecker](https://blog-oh.haverboecker.com/woven-wire/screen-section-alloy) | "can become brittle, crack, and lose structural integrity" | 2026-12-09 | 2027-12-09 |
| `spring-haver-carbon-rust` | The same maker: its high-carbon spring wire | [Haver & Boecker](https://blog-oh.haverboecker.com/woven-wire/screen-section-alloy) | "It is particularly susceptible to rust." | 2026-12-09 | 2027-12-09 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| [ASTM](https://www.astm.org/) store pages: A227, A228, A313, A229, A510, A764, A143, A938, B1031 | Scopes, editions, tests; size limits from the standards' previews in our own words | Copyright ASTM; short quotes, no tables |
| Lituo, ANSI blog | ISO 4042 edition, bake threshold | Copyright each; short quotes |
| [American Galvanizers Association](https://galvanizeit.org/uploads/publications/Zinc_Coatings.pdf) | Galvanizing, mechanical zinc | Copyright AGA; short quotes |
| [Japan Society of Spring Engineers](https://www.jstage.jst.go.jp/article/trbane1952/1985/30/1985_30_117/_article/-char/en), 1985 | Tool marks and fatigue | Copyright JSSE; short quotes |
| [Haver & Boecker](https://blog-oh.haverboecker.com/woven-wire/screen-section-alloy) | Stainless against carbon wire | Copyright the maker; short quotes |
| [MW Components](https://www.mwcomponents.com/stress-relieving-heat-treating-springs) | Stress-relief temperatures, coil change | Copyright the maker; our own words |
