# Cutting process settings

Read this for setting up a plasma or oxyfuel cut by thickness: cut charts, gas and amperage,
pierce limits, kerf, True Hole, quality and bevel claims, consumable life, oxyfuel tips and
fuel gas, and preheat and postheat for thick AR plate.

It covers A36, AR235 to AR500 and Hardox: plasma from 0.125 to 1.25 in (3 to 32 mm), oxyfuel
from 1.25 to 5 in (32 to 127 mm). Hypertherm's XPR300 and MAXPRO200 and Victor's tip charts are
worked examples. The `plate-cutting-and-machining` module takes process choice in general, the
hard cut edge and grinding it, small parts that soften, hole-size rules, ISO 9013 and drilling;
the `welding-procedures` module takes the weld.

## Rules

1. **Choose plasma or oxyfuel by production pierce, not severance.** The XPR300 pierces to
   1-3/4 in, or 2 in with argon assist (fact `cutset-xpr300-limits`); the MAXPRO200 to 1-1/4 in,
   then needs an edge start (fact `cutset-mp200-limits`). Severance is slow and
   rough. By the charts, the XPR300 stays faster than oxyfuel to about 2-1/2 in and the
   MAXPRO200 to about 1-1/2 in (inference from facts `cutset-xpr300-speeds`,
   `cutset-mp200-limits` and `cutset-victor-101`).
2. **Read a cut chart as one row.** A row fixes material, plasma and shield gas, amperage and
   thickness, then gives speed, cut and pierce height, pierce delay, kerf compensation and arc
   voltage. Choose category 1, the process core thickness, over thicker or thinner rows (fact
   `cutset-xpr-chart`). Kerf compensation assumes new parts: raise it as parts wear.
3. **Cut steel with oxygen plasma and air shield.** Air plasma is slower and nitrides the edge,
   which causes weld porosity (fact `cutset-air-porosity`); oxygen leaves a weld-ready edge on
   carbon steel (fact `cutset-o2-weld-ready`). On AR and Hardox, grind the joint face or bend edge
   whatever the gas (fact `cut-weld-oxide`).
4. **Start AR and Hardox on the mild-steel row and trim by test coupon.** Hardox cuts like mild
   steel on plasma (fact `cutset-hardox-o2-plasma`); no maker publishes AR speeds or True Hole
   results. But thick Hardox cut with oxygen plasma may need the oxyfuel preheat or postheat,
   and that table starts at 1 in (25 mm) on Hardox 500, 20 mm on 550 and 12 mm on 600 (fact
   `cutset-hardox-preheat`). SSAB doesn't define "thick": apply the table's
   thresholds, or ask.
5. **Pierce and finish on the plate.** Lead in about the plate's thickness, hold the torch above
   cut height until it clears the pierce puddle, and pierce square before tilting for a bevel
   (fact `cutset-xpr-chart`). Never fire in air; end lead-outs and drop-outs in scrap, since an
   arc that snaps off costs electrode life (fact `cutset-ramp-down`). Alternate marking with
   cutting rather than marking a whole nest first.
6. **Use True Hole only inside its amperage rows.** It needs an XPR, mild steel, a hole 2 to 1
   times the thickness (fact `cut-true-hole`) and no water at the plate. Its 1-1/4 and 1-1/2 in
   rows are 460 A, so a 300 A machine stops at 1 in (fact `cutset-true-hole-rows`). The
   MAXPRO200 has no True Hole; follow `plate-cutting-and-machining`'s hole rules.
7. **Hold a quality claim to its words.** Hypertherm's XPR300 page claims ISO 9013 range 2 on
   thin mild steel, range 3 extended; the MAXPRO200 none. Measure a test part
   before promising a range, and name the standard on the drawing (fact `cut-iso9013-current`).
8. **Bevel within the torch's tilt:** 0 to 52 degrees on the XPR (fact `cutset-xpr-chart`), and
   on the MAXPRO200 45 or 66.5 degrees by consumable set (fact `cutset-mp200-bevel`).
9. **Set oxyfuel from the tip maker's chart for that torch, tip and fuel.** Tip numbers differ
   between makers; pressures are read at the regulator (facts `cutset-victor-101`,
   `cutset-victor-gpn`). On thick plate the cutting oxygen sets the speed, not the preheat (fact
   `cutset-oxy-thick`), so keep oxygen pure (fact `cutset-oxygen-purity`) and the tip clean.
10. **Pick the fuel by pierces, not speed.** Acetylene pierces about three times faster than
    propane, but they cut thick plate at about the same speed (fact `cutset-fuel-gas`). Propane
    or natural gas suits long cuts with few pierces; acetylene pays on many pierces and bevels.
    Never draw an acetylene cylinder past its supplier's rate (fact `cutset-acetylene-draw`), nor
    use acetylene above 15 psig (103 kPa), whatever a chart says (fact `cutset-acetylene-15`).
    Couple cylinders only with an approved flash arrester between each and the coupler block (fact
    `cutset-acetylene-arrester`).
11. **Preheat thick AR for oxyfuel by the mill on the test report.** Use that brand's table,
    heat through, and stay under its maximum (fact `cutset-hardox-preheat`). Generic "AR500" has
    no table: ask the mill. Start postheat within 60 minutes of starting that part's cut (fact
    `cut-postheat-start`), within SSAB's limits (fact `cutset-postheat`).
12. **Read the oxyfuel edge** (fact `cutset-oxy-thick`; Harris's machine cutting guide):

    | Edge | Cause | Fix |
    |---|---|---|
    | Rounded or beaded top | Too much preheat, tip high, too slow | Less preheat, lower tip, faster |
    | Drag lines raked back, slag below | Too fast, too little oxygen | Slower, check pressure |
    | Gouges or pressure marks | Too much oxygen, tip too big | Less pressure, smaller tip |
    | Beveled face | Tip high, torch out of square | Set height, square the torch |
    | Pierce over 10 s | High preheat too low | Raise high preheat |

## Mistakes

- **Quoting severance as capacity.** Plan on the pierce row.
- **Taking speeds from memory.** Assistants recall a generic one.
- **No preheat for oxygen plasma on thick Hardox.** SSAB's 2025 brochure changed this; older
  advice said plasma never needs it.
- **Promising True Hole to 1-1/2 in on a 300 A machine.** Those rows need 460 A.
- **More preheat for speed.** It rounds the top edge, adds slag and cuts no faster.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Pierce limit | Production pierced past the pierce rating | `GAP` | Edge start, argon assist or oxyfuel |
| Chart row | Settings with no gas, amperage or category | `DRIFT` | Record the row, category 1 first |
| Kerf | Outside sizes drifting small and holes large, as the nozzle wears (fact `cutset-kerf-wear`) | `DRIFT` | Change the worn parts, or raise kerf compensation |
| Gas for welded parts | Air plasma edges welded as cut | `GAP` | Oxygen plasma on carbon steel; grind AR |
| O2 plasma on thick Hardox | No preheat check at the table's thresholds | `GAP` | Apply the mill's table |
| True Hole | Used on plate over 1 in at 300 A, or on untested AR | `GAP` | Drill, or test a coupon |
| Oxyfuel settings | Tip or pressures with no chart named | `DRIFT` | Cite the tip maker's chart |
| Postheat timing | Thick AR postheated after the nest ends | `GAP` | Start within 60 minutes of the cut's start |

## Why

### Production pierce, not severance

- **The advice:** plan plasma to the pierce rating; edge start or switch process past it.
- **The reason:** past it the arc throws molten metal at the torch, and the cut is slow and rough.

### Oxygen plasma for welded edges

- **The advice:** cut steel with oxygen plasma and air shield.
- **The reason:** air or nitrogen plasma leaves a nitride layer that blows weld porosity.
- **What others do:** air-only shops weld with denitriding wire, as Hypertherm suggests.
- **When to choose differently:** parts never welded, on an air-only machine.

### The mill's preheat, for oxyfuel and oxygen plasma

- **The advice:** preheat thick AR by the mill's table; postheat promptly.
- **The reason:** hydrogen and edge stress crack the edge days after cutting.
- **What others do:** shops without a furnace cut slower, SSAB's fallback.
- **When to choose differently:** below the threshold, or by laser or waterjet.

### Fuel by pierces

- **The advice:** propane or natural gas for long thick cuts, acetylene for many pierces.
- **The reason:** cutting oxygen sets thick-plate speed; flame heat shortens the pierce.
- **When to choose differently:** many small parts.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cutset-xpr300-limits` | XPR300, mild steel: pierce 45 mm (1-3/4 in), 50 mm (2 in) with argon; sever 80 mm (3-1/8 in) | [Hypertherm](https://www.hypertherm.com/hypertherm/xpr/xpr300/) | "Mild steel (argon-assist) 50 2 Mild steel (standard O2) 45 1–3/4" and "Severance capacity Mild steel 80 3–1/8" | 2026-12-26 | 2027-06-26 |
| `cutset-xpr-chart` | XPR charts: category 1 is the process core thickness; kerf set for new parts; pierce at 90 degrees; tilt 0 to 52 degrees | [Hypertherm 809830](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP184133) | "estimated with new consumable parts" | 2026-12-09 | 2027-06-09 |
| `cutset-xpr300-speeds` | XPR300 300 A O2/air: 1 in at 75 ipm, 1-1/4 in at 55 ipm, 2 in at 21 ipm with argon, 3 in at 7 ipm | [Hypertherm 809830](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP184133) | Checked by hand, 2026-12-26: the 1 in row reads “1201 30 90 26 75 156” | 2026-12-26 | 2027-06-26 |
| `cutset-mp200-limits` | MAXPRO200: pierce 32 mm (1-1/4 in), sever 75 mm (3 in); 200 A O2/air cuts 1-1/4 in at 32 ipm (air/air 25 ipm), 2 in at 10 ipm | [Hypertherm](https://www.hypertherm.com/hypertherm/longlife/maxpro200/) | "severed at approximately 125 mm/min (5 ipm) with reduced cut quality" | 2026-12-09 | 2027-06-09 |
| `cutset-mp200-bevel` | MAXPRO200: 45 degrees on 200 A parts (data sheet rev 5); 66.5 degrees with extreme-bevel parts | [Hypertherm](https://www.hypertherm.com/hypertherm/longlife/maxpro200/) | "66.5° maximum torch tilt angle" | 2026-12-09 | 2027-06-09 |
| `cutset-true-hole-rows` | True Hole runs to 38 mm (1-1/2 in), but only 460 A covers 32 and 38 mm; 300 A ends at 25 mm (1 in) | [Hypertherm 897200](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP179051) | "For use with mild steel, up to 38mm" | 2026-12-09 | 2027-06-09 |
| `cutset-kerf-wear` | A worn nozzle widens the kerf, so the part comes out small | [Hypertherm](https://www.hypertherm.com/resources/system-support/maintenance-and-use/cut-quality/cut-angularity/) | "Kerf too wide (part too small) This problem can be caused by a worn nozzle" | 2026-12-28 | 2027-12-28 |
| `cutset-ramp-down` | Ramp-down errors cut consumable life about 50 % on most systems, under 10 % on XPR300 | [Hypertherm](https://www.hypertherm.com/resources/more-resources/articles/more-profitable-with-xpr300/) | "the rate in the XPR300 is less than 10 percent" | 2026-12-09 | 2027-06-09 |
| `cutset-air-porosity` | Air plasma nitrides the edge, which can cause weld porosity | [Hypertherm](https://www.hypertherm.com/resources/more-resources/articles/guide-to-plasma-gas-selection/) | "this can cause porosity in welds" | 2026-12-09 | 2027-06-09 |
| `cutset-o2-weld-ready` | Oxygen plasma is preferred for weld-ready carbon steel | [Hypertherm](https://www.hypertherm.com/resources/more-resources/blogs/weld-ready-meaning/) | "oxygen plasma is the preferred choice when weld-ready edges are required" | 2026-12-09 | 2027-06-09 |
| `cutset-hardox-o2-plasma` | Hardox plasma cuts like mild steel, but thick plate on O2 plasma may need Table 6 preheat or postheat | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | "either preheating or postheating may be required" | 2026-12-09 | 2027-12-09 |
| `cutset-hardox-preheat` | Oxyfuel preheat from 45 mm (1.772 in) on Hardox 400, 40 mm (1.575 in) on 450, 25 mm (0.984 in) on 500, from 100 °C (212 °F); maximum 225 °C (437 °F). 550 from 20 mm at 150 °C, maximum 200 °C; 600 from 12 mm at 170 °C, maximum 180 °C | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | Checked by hand, 2026-12-26: Hardox 500, “25-49.9 (0.984-1.965)” at “100 (212)” | 2026-12-26 | 2027-12-26 |
| `cutset-postheat` | Furnace postheat at or under the preheat table's maximum, at least 5 min per mm (2 h per in) once at heat; by torch, the edge under 700 °C (1,292 °F), best 300 to 500 °C (572 to 932 °F) | [SSAB 106](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf) | "at least 5 minutes for every mm of plate thickness" | 2026-12-09 | 2027-12-09 |
| `cutset-victor-101` | Victor 101 acetylene: 1-1/2 in, size 2, 13-17 ipm; 2 in, size 3, 12-15 ipm; 5 in, size 5, 7-9 ipm | [ESAB](https://esab.com/us/nam_en/products-solutions/product/gas-equipment/wear-parts/type-101-acetylene-cutting-tips/) | "12-15 in./min" | 2026-12-09 | 2027-12-09 |
| `cutset-victor-gpn` | Victor GPN propane or natural gas: 2 in, size 3, 10-14 ipm; 5 in, size 5, 6-9 ipm | [ESAB](https://esab.com/us/nam_en/products-solutions/product/gas-equipment/wear-parts/type-gpn-series-1-cutting-tips-propane-natural-gas/) | "10-14 in./min" | 2026-12-09 | 2027-12-09 |
| `cutset-oxy-thick` | Cutting oxygen sets thick-plate speed; correct high preheat pierces 1/2 to 6 in in 10 s or less | [ESAB](https://esab.com/us/nam_en/esab-university/blogs/oxy-fuel-torch-preheat-and-its-proper-adjustment/) | "limited by the capability of the cutting Oxygen stream, not the preheat" | 2026-12-09 | 2027-12-09 |
| `cutset-oxygen-purity` | Cutting oxygen at least 99.5 % pure; 1 % less cuts speed about 25 % | [TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/oxyfuel-cutting-process-and-fuel-gases-049) | "reduce the cutting speed by 25%" | 2026-12-09 | 2027-12-09 |
| `cutset-fuel-gas` | Acetylene pierces in about a third of propane's time; they cut at about the same speed | [TWI](https://www.twi-global.com/technical-knowledge/job-knowledge/oxyfuel-cutting-process-and-fuel-gases-049) | "cutting speeds are about the same as for acetylene" | 2026-12-09 | 2027-12-09 |
| `cutset-acetylene-draw` | ESAB: draw acetylene at no more than 1/7 of a cylinder per hour; Air Products: 1/10 intermittent, 1/15 continuous | [ESAB](https://esab.com/us/nam_en/esab-university/blogs/understanding-the-17th-rule-for-acetylene-key-insights-and-uses/) | "should not exceed 1/7th of the cylinder's total capacity per hour" | 2026-12-09 | 2027-12-09 |
| `cutset-acetylene-15` | Acetylene is never used above 15 psig (103 kPa) | [OSHA 1910.253](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.253) | Checked by hand, 2026-12-26: “at a pressure in excess of 15 psig (103 kPa gauge pressure)” | 2026-12-26 | 2027-12-26 |
| `cutset-acetylene-arrester` | Coupled acetylene cylinders need a flash arrester each; outdoors, up to three may share one | [OSHA 1910.253](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.253) | Checked by hand, 2026-12-26: “approved flash arresters shall be installed between each cylinder and the coupler block” | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Hypertherm's product pages, cut charts, True Hole data sheet, articles | Plasma limits, charts, gas, True Hole, quality, bevel, consumables | Copyright Hypertherm; own words, short quotes |
| SSAB's *Cutting Hardox wear plate* (106, 2025) | Plasma on Hardox, preheat, postheat | Copyright SSAB; own words, short quotes |
| ESAB's Victor tip pages and ESAB University articles | Tips, speeds, preheat, acetylene draw | Copyright ESAB; own words, short quotes |
| [Air Products Safetygram 13](https://www.airproducts.com/-/media/files/en/900/900-13-097-us-acetylene-safetygram-13.pdf) | Acetylene draw | Copyright Air Products; own words |
| [Harris machine cutting guide](https://ch-delivery.lincolnelectric.com/api/public/content/148be29b4a2c4c2c8a1da012b6e2cd8f) | Reading the oxyfuel edge | Copyright Harris Products Group; own words |
| TWI Job Knowledge 49 | Oxygen purity, fuel gases | Copyright TWI; own words, short quotes |
