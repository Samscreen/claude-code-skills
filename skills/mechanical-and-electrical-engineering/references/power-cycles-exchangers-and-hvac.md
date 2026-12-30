# Power cycles, exchangers and HVAC

Read this for heating, cooling and ventilating a shop, and the machines that do it: a cold shop, a
hot control cabinet, a chiller that trips, sweating steel or air lines, an open door, heat
exchangers, boilers, engine and refrigeration cycles, and which refrigerant rules apply now.

It builds on `heat-transfer`, which holds conduction, convection and radiation, and
`thermodynamics-and-fluids` for gas laws and humid air. `fluid-mechanics` takes the ducts, fans and
pumps, `systems-and-energy` the best possible efficiency and savings claims, and `property-data`
where to get properties.

## Rules

### The basics

A room holds its temperature when heat in equals heat out. Heat leaves through walls and roof
(area, U value and temperature difference) and with every cubic foot of air that leaves, because
cold air replaces it. A cycle turns heat into work, or uses work to lift heat, and always rejects
some.

### What to measure first

| Trouble | Measure | Why |
|---|---|---|
| Cold shop | Inside at head height and roof, outside, exhaust fan flow, burner input | Splits wall loss from air loss |
| Fuel-burning heaters | Carbon monoxide, and draft with every fan on | Safety, before comfort |
| Hot cabinet | Air at the top inside, room air, drive load | Heat to shed and room to shed it |
| Chiller | Water flow, in and out temperatures, air entering the condenser, both refrigerant pressures | Real load against real capacity |
| Sweating | Air temperature, humidity, surface temperature | Dew point decides |
| Exchanger | Both flows, all four temperatures | UA now against the data sheet |

### Rules of work

1. **Test for carbon monoxide first when exhaust fans run beside gravity-vented heaters.** A house
   guide puts the backdraft risk at 3 pascals (fact `pch-draft`), and a shop fan pulls that easily.
   **Alarm, headache or dizziness: everyone out to fresh air, then call 911** and say you suspect
   carbon monoxide (fact `pch-co`). Shut the fuel only if its valve is outside and on your way.
   Nobody goes back until the fire department or gas utility clears it. The federal limit is 50
   parts per million over 8 hours; any steady reading means spillage to fix. Never run an unvented
   heater in a closed shop.
2. **Every cubic foot exhausted must come in, and you pay to heat it:** 1.08 Btu/h per cfm per °F
   at sea level. Bring it in on purpose, tempered, and interlocked with the exhaust.
3. **Never cut the fume or booth exhaust to save heat.** Without local hoods, welding in under
   10,000 cubic feet a welder, under a 16 ft ceiling or in a confined space needs at least 2,000
   cfm a welder (fact `pch-weld`). A spray booth's replacement air must equal its exhaust (fact
   `pch-booth`). Coated metal and stainless have stricter rules, and exposure limits still apply
   (`shop-safety-program`). Capture at the source moves far less air.
4. **Insulation can't fix an air loss.** Work out both first.
5. **Pick the heater by what must be warm.** Unit heaters warm air, which leaves by the door.
   Radiant tubes warm people, floor and steel, so they suit high, drafty bays. Keep both clear of
   anything that burns, paint and solvent above all.
6. **For condensation, compare the surface with the dew point.** Warm the surface, dry the air or
   move less of it across. Open propane adds 7.6 lb of water per 100,000 Btu.
7. **Give a chiller cool air and clean fins** before you size a bigger one.
8. **Judge an exchanger by UA over time,** not by outlet temperature, which moves with load and
   season.
9. **Leave boilers and gas to licensed people,** and ask if a state inspection is due. No water in
   the glass: shut it off at once (fact `pch-boiler-low`), add no water while it's hot, and call.
   Never plug or tie down a safety valve or low-water cutoff. A condensing boiler starts to save
   with return water near 130 °F, and cooler saves more.
10. **Buy efficiency at your conditions.** SEER2, HSPF2 and AFUE are seasonal cooling, heating and
    furnace ratings. A heat pump's output and COP both fall as it gets colder outside.

### US rules as they stood on December 30, 2026

- **Refrigerant in new systems.** Since 2025 a new residential or light commercial system can't use
  one with a warming potential of 700 or more, such as R-410A. One whose parts were all made or
  imported before January 1, 2025 may still be installed (fact `pch-new`). EPA's question page
  still gives an older answer; the rule governs. For variable refrigerant flow that allowance ends
  January 1, 2027, a year later with an old permit.
- **The new ones burn.** R-32 and R-454B, the usual replacements, are mildly flammable. Never put
  one in an R-410A unit or any machine built for another refrigerant (fact `pch-burn`). Keep flames
  and sparks away from an open circuit, and use only a technician trained on them.
- **Process chillers** at 700 or more, R-410A, R-407C and R-134a among them, whose fluid leaves
  above −22 °F: since January 1, 2026 none may be made, imported or field-built (fact
  `pch-process`), with narrow exceptions for chip making and old permits. Sales of older stock end
  January 1, 2029.
- **Repairs.** A failed R-410A part may be replaced with a like one (fact `pch-repair`). Changing
  the indoor coil and condensing unit together, or adding capacity, counts as new.
- **Leaks.** Since 2026, a machine holding 15 pounds or more of an HFC refrigerant is under the
  leak rule (fact `pch-leak`). **The owner works out the leak rate at every top-up.** Past the
  yearly limit it's repaired within 30 days, or 120 if a process must shut down, then tested twice.
  The limit is 10% for comfort cooling and anything not named here, 20% for commercial
  refrigeration, and 30% only for complex customized process machines, so treat a catalog chiller
  as 10%. Residential and light commercial air conditioning is exempt. R-22 systems follow an older
  rule, from 50 pounds.
- **Who may open it.** Section 608 Type II or Universal for split systems and most shop chillers
  (fact `pch-card`). Type I covers small factory-sealed units, a 609 card vehicle air conditioning.
- **New equipment.** Household indoor gas furnaces: 80% AFUE now. The rule still prints 95% for
  units made from December 18, 2028 (fact `pch-furnace`), but in June 2026 the Supreme Court
  vacated the ruling that upheld it (fact `pch-court`). It went back to the appeals court, and DOE
  is weighing a delay, so check before you plan on it. Commercial gas furnaces: 81%. Household
  split heat pumps: 14.3 SEER2 and 7.5 HSPF2.
- **Ventilation and energy codes.** ASHRAE 62.1 covers ventilation for acceptable indoor air, 90.1
  building energy. Ask the building department which edition binds you.

### Methods and where they stop

| Method | Use it for | Stops when |
|---|---|---|
| UA plus 1.08 × cfm | Peak heat load | Sun, machines and stored heat matter |
| Log mean difference | UA from four known temperatures | Outlets unknown; multi-pass needs a correction factor |
| Effectiveness-NTU | New outlet after a change | Properties shift, or boiling and freezing |
| Otto, Diesel, Brayton, Rankine, ideal | Which way a change goes | You need a real number: an ideal 12:1 gas turbine's 51% is 36% with real machines |
| Dew point formula | Will it sweat | Salt, frost or trapped damp |

### Jobs

**A cold shop in winter.** Walls and roof lose 2,200 Btu/h per °F; exhaust is 4,000 cfm, so 4,320
more. Heaters give 240,000. The most they hold is 240,000 / 6,520 = 37 °F over outside: 47 °F on a
10 °F day. Holding 62 takes 339,000, two-thirds for air. Fix the draft risk first, then add about
225,000 of heated makeup air, or cut the airflow with hoods at the arc.

**A cabinet that overheats.** If it was fine last year, look first for a dead fan, clogged filter
or heat sink, failed cooler or added load. A painted steel cabinet 0.8 wide × 1.8 high × 0.5 m deep
against a wall sheds about 5.5 W per m² per °C, or 3.7 if stainless (fact `pch-skin`). Effective
area is 1.4 × W × (H + D) + 1.8 × H × D = 4.2 m², so 23 W/°C. A 10 hp drive at 96% loses about 310
W (use the maker's watts lost if you have it), plus 90 for supplies. 400 / 23 = 17 °C of rise, so
52 °C in a 35 °C shop, over a 45 °C limit. It needs 40, so add an air-to-air exchanger of 17 to 25
W/°C: the top runs hotter than the average. If the room nears 45, only an air conditioner works.
Don't prop the door: it lets in metal dust and defeats the guard. A qualified electrician locks
out, waits the time on the drive's label, and measures zero before touching anything.

**A chiller that trips on a cutting machine.** 12 gpm warmed 6 °F is 500 × 12 × 6 = 36,000 Btu/h, 3
tons, for plain water. If it's rated 4, measure the air entering the condenser before buying tons.
Hot exhaust circling back can add 20 °F, which in an R-410A model cut cooling 13% and COP by a
third. Clear the space, clean the fins, duct hot air out. Don't raise the pressure cutout. And 60
°F water sweats on optics in 78 °F air at 60% humidity, whose dew point is 63.

**Condensation on steel or in air lines.** Air at 65 °F and 40% has a 40 °F dew point, so plate
from a 25 °F yard sweats. Keep it wrapped indoors until it's warmer. A refrigerated air dryer holds
about 38 °F at line pressure, so a pipe outdoors at 20 °F still freezes. That takes another type,
such as a desiccant.

**A doorway that never warms.** A 10 × 10 ft door between 65 and 20 °F passes about 6,400 cfm on
stack effect alone, 313,000 Btu/h while it's open, and wind adds more. No heater keeps up. Shorten
the opening first: a fast door, strips or a vestibule. Then radiant heat on the people.

**An exchanger that lost duty.** Oil at 30 gpm goes 145 to 120 °F against 15 gpm of water at 80.
Duty is 157,000 Btu/h, effectiveness 0.385, UA 3,930. If the data sheet says 5,000, fouling adds
27% resistance: clean it. Doubling the water gets only about 117 °F.

```python
from math import log10
def dew_f(t_f, rh):                      # Magnus formula, air over water
    t = (t_f - 32)/1.8
    x = 7.5*t/(237.3 + t) + log10(rh)
    return 237.3*x/(7.5 - x)*1.8 + 32
def holds(out_f, btuh, ua, cfm): return out_f + btuh/(ua + 1.08*cfm)
assert abs(dew_f(65, 0.40) - 40) < 0.5 and abs(dew_f(78, 0.60) - 63) < 0.5
assert abs(holds(10, 240e3, 2200, 4000) - 47) < 0.5
assert abs(4000*60*0.075*0.24 - 1.08*4000) < 1e-6
```

### When it fails in the field

| Symptom | Likely causes | Test that tells them apart |
|---|---|---|
| Heaters run all day, shop cold | Exhaust with no makeup; heat at the roof; undersized | Fans off an hour, no welding or painting; roof minus head temperature |
| Doors whistle, headaches | Negative pressure, spillage | **Everyone out and 911 first.** Once cleared: CO meter and smoke at the draft hood |
| Cabinet hotter than last year | Dead fan, clogged filter or heat sink, added load, hotter room | Air at the filter against air at the top; then the load list |
| Chiller trips on hot afternoons | Hot air recirculating, dirty fins, dead fan | Air at the condenser against the room |

## Mistakes

- Adding heaters to a shop whose exhaust has no makeup air. It gets warmer and stays unsafe.
- Using the water figure, 500, for glycol, which carries less.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Exhaust with gravity vents | No CO or draft test, no makeup | `BLOCKER` | Test now; interlock |
| Welding or spray air | Below the rule's cfm | `BLOCKER` | Restore it |
| 15 lb or more of refrigerant | No leak-rate log | `GAP` | Log each top-up |
| Rule quoted | Dated before May 2026 | `DRIFT` | Reread the CFR |

## Why

**Air before insulation (rules 2 to 4).** In the cold-shop job air is two-thirds of the load.
Insulating first is right for a tight shop with little exhaust.

**Read the rule itself.** The install rules changed in May 2026, so older summaries, dealers and AI
answers get them wrong. A December rule, in force January 8, 2027, only frees road and container
transport units from the leak rule.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pch-draft` | Backdraft risk in a house | [PHRC, Penn State](https://www.phrc.psu.edu/assets/docs/Publications/BB0412.pdf) | "should be kept below 3 Pa to avoid dangerous" | 2026-12-30 | 2028-12-30 |
| `pch-co` | Carbon monoxide first aid | [MedlinePlus, NIH](https://medlineplus.gov/ency/article/002804.htm) | "immediately move them to fresh air. Seek immediate medical attention." | 2026-12-30 | 2027-12-30 |
| `pch-boiler-low` | No water in the glass | [Minnesota Labor and Industry](https://www.dli.mn.gov/sites/default/files/pdf/boiler-safety.pdf) | "If water is not visible in the water glass, shut the boiler" | 2026-12-30 | 2028-12-30 |
| `pch-weld` | General ventilation per welder | [29 CFR 1910.252](https://www.ecfr.gov/current/title-29/section-1910.252) | "minimum rate of 2,000 cubic feet (57 m 3 ) per minute per welder" | 2026-12-29 | 2027-12-29 |
| `pch-booth` | Booth replacement air | [29 CFR 1910.94](https://www.ecfr.gov/current/title-29/section-1910.94) | "in quantities equal to the volume of air exhausted through the spray booth" | 2026-12-29 | 2027-12-29 |
| `pch-new` | Older-stock systems may go in | [40 CFR 84.54](https://www.ecfr.gov/current/title-40/section-84.54) | "may continue to be installed where all specified components of that system are manufactured or imported prior to January 1, 2025" | 2026-12-29 | 2027-12-29 |
| `pch-process` | Process chiller date | [40 CFR 84.54](https://www.ecfr.gov/current/title-40/section-84.54) | "Effective January 1, 2026, chillers for industrial process refrigeration" | 2026-12-29 | 2027-12-29 |
| `pch-burn` | No flammable refrigerant in old machines | [40 CFR 82, subpart G, appendix W](https://www.ecfr.gov/current/title-40/part-82/subpart-G) | "none of these substitutes may be used as a conversion or “retrofit” refrigerant for existing equipment designed for other refrigerants" | 2026-12-30 | 2027-12-30 |
| `pch-repair` | R-410A repairs allowed | [EPA](https://www.epa.gov/hfcs/frequent-questions-phasedown-hydrofluorocarbons) | "A homeowner can replace a faulty component" | 2026-12-29 | 2027-12-29 |
| `pch-leak` | Leak rule size | [40 CFR 84.106](https://www.ecfr.gov/current/title-40/section-84.106) | "with a full charge of 15 or more pounds of refrigerant" | 2026-12-29 | 2027-12-29 |
| `pch-card` | Technician type | [40 CFR 82.161](https://www.ecfr.gov/current/title-40/section-82.161) | "must be certified as Type II technicians" | 2026-12-29 | 2027-12-29 |
| `pch-furnace` | 95% furnace date, as printed | [10 CFR 430.32](https://www.ecfr.gov/current/title-10/section-430.32) | "manufactured on and after December 18, 2028" | 2026-12-30 | 2027-03-30 |
| `pch-court` | Furnace ruling vacated, No. 25-879 | [Supreme Court orders, June 8, 2026](https://www.supremecourt.gov/orders/courtorders/060826zor_21p3.pdf) | "The judgment is vacated, and the case is remanded to the United States Court of Appeals for the District of Columbia Circuit" | 2026-12-30 | 2027-03-30 |
| `pch-skin` | Heat through cabinet steel | [AutomationDirect](https://cdn.automationdirect.com/static/specs/enclheatingselection.pdf) | "painted steel = 0.511 W/(ft2K) 5.5 W/(m2K) stainless steel = 0.344 W/(ft2K) 3.7 W/(m2K)" | 2026-12-30 | 2028-12-30 |

## Sources

| Source | Used for | License |
|---|---|---|
| Federal rules, EPA, NIH, Supreme Court | Rules, first aid | US government works |
| Minnesota; Penn State; AutomationDirect, nVent (cabinet area) | Boilers, draft, cabinets | Copyright; quoted briefly |

Not read: ASHRAE 62.1 and 90.1, gas and boiler codes, state rules, and the appeals court's
September 2026 furnace order. Adding no water to a hot boiler is standard practice, not sourced
here. No licensed or academic expert in the field has reviewed it.
