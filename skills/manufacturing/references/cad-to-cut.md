# From CAD to the cutting table

Read this for getting a part from CAD to a plasma, oxyfuel, laser or waterjet table: the flat
pattern, the DXF and its layers, file name and revision, nesting, ProNest and its settings, the
check before release, the first part, and what goes back to the business system.

The `plate-cutting-and-machining` module chooses the process, hole limits and cut direction;
`cutting-process-settings` covers cut charts, piercing and marking; `plate-and-sheet-forming` and
`sheet-metal-forming` find the K-factor; `engineering-drawings` holds the drawing itself;
`solidworks-automation` writes export macros.

## Rules

1. **Cut from one released file per part and revision,** named by a fixed pattern: part number,
   revision, material, thickness. SOLIDWORKS puts "Flat pattern" in front of the name (fact
   `c2c-sw-prefix`), so rename the file. Move superseded files out of every folder the nesting
   software searches.
2. **Flatten with the shop's own K-factor** for that material, thickness and die (fact
   `form-sw-kfactor`). The error is π × thickness × the error in K × angle ÷ 180: on 1/4 in plate
   at 90 degrees, K of 0.44 where the shop gets 0.33 makes the flat 0.043 in long at each bend.
   Print the flat's overall size on the traveler; every later check uses it.
3. **Export the flat pattern itself, at 1:1.** A drawing view carries the sheet's scale. Look for
   the bend lines in the file: SOLIDWORKS drops them, with the box checked, when the default
   drawing template hides them (fact `c2c-bend-lines-missing`).
4. **Prove units by measuring, not by the header.** DXF coordinates have no unit (fact
   `c2c-dxf-unitless`); `$INSUNITS` is a hint, 1 for inches and 4 for millimeters (fact
   `c2c-insunits`), and the importer may use its own setting. Compare the imported size with the
   traveler. The ratio names the fault: 25.4 too large is millimeters read as inches; 0.039 is
   inches read as millimeters; 2.54 or 0.1 means centimeters, which Fusion can write (fact
   `c2c-fusion-cm`). Fix it at the export, never by scaling at the machine.
5. **Use named layers for cut, etch and bend, and leave layer 0 unmapped,** so stray
   geometry gets noticed instead of cut. Dimensions, notes and borders stay out. Try once whether
   the marking method needs live text or strokes.
6. **On the cut layer, allow lines, arcs and circles in closed loops, once each.** A gap leaves no
   inside for the lead and kerf. A duplicate is cut twice. A spline becomes many short moves that
   slow the torch: convert it to arcs in CAD, within a stated tolerance. Map a slit to ProNest's
   "Cut as open profile", which drops kerf, leads and the warning (fact `c2c-open-profile`);
   never use it to silence a gap.
7. **State which face is up.** A mirrored flat has the right size and holes, so only text, bend
   directions or the drawing shows it. ProNest 2027 can import SOLIDWORKS sheet metal fixed face
   up (fact `c2c-fixed-face`). In the nest, lock mirroring for handed, bent, textured or coated
   parts and for plasma, where it can put the beveled side of the cut on the part. Lock rotation
   where grain or finish matters.
8. **Match material and thickness to the cut chart's names exactly,** since the software finds
   kerf, feed, leads and spacing by them. Take quantity from the job, and say whether it's per
   assembly or total, and whether spares are in it.
9. **Set spacing from the lead and the plate, not the kerf alone.** One published floor is twice
   the kerf plus the strip that limits distortion, with leads shorter than the margin less the
   kerf (fact `c2c-margin`). Thick plate cut by flame needs more, and so does the plate's edge,
   for a plate out of square or loaded crooked.
10. **Apply kerf in one place.** If the nesting software offsets the path, the control's kerf is
    zero (fact `c2c-kerf-once`). Applied twice, outsides grow by a kerf and holes shrink by one.
11. **Prove common line, chain and bridge cutting on a test nest first.** They save pierces and
    plate, but one kerf then sets two parts' edges, and a part that shifts spoils its neighbor.
12. **Give a remnant a number, size and heat number before it leaves the table** (fact
    `c2c-remnant-id`). Without the heat, nobody can prove its grade.
13. **In ProNest, know which file holds a setting.** The machine is a CFG with a post processor
    (CFF or DLL) and spreadsheets for process parameters and leads (fact `c2c-machine-files`).
    One named person edits the spreadsheets, on a dated copy, with a test cut. Post processor
    changes go to Hypertherm or the machine's supplier. Back them all up after each change.
14. **Watch the version.** Reopening an old job updates its library parts to the newest revision
    (fact `c2c-library-latest`): wrong when a customer reorders the old one. ProNest 2027 is
    current; activation support no longer covers 2021 (fact `c2c-support`), so a dead PC can take
    that license with it.
15. **Post to the business system what was cut, not what was nested.** ProNest can deduct plate as
    soon as the nest is output (fact `c2c-output-deducts`). After the cut, send back good
    quantity, scrap with a reason, plate and heat number, remnant, and time. An automatic link
    needs ProNest's Data Sync module (fact `c2c-data-sync`).

### Check before release

In order, by a second person where there is one:

1. Part, revision, quantity, material and thickness on the nest match the job, line by line.
2. The imported part's overall size matches the traveler, and one hole matches the drawing.
3. The checker below finds nothing, and the layers show cut, etch and bend as meant.
4. Text reads correctly from the face that is up, and bend directions agree with the drawing.
5. The simulation shows inside cuts first, leads in scrap, and no lead or travel over a cut part.
6. The nest's plate, its size and heat number are the plate on the table.

This checker, run on ezdxf 1.4.5 (fact `c2c-ezdxf`), finds wrong units, size or layers, open ends
and duplicates. It can't see a wrong revision, thickness or K, a mirrored part, or partial overlap.

```python
# check_dxf.py PART.dxf 1 24 36.5   (1 = inches, 4 = millimeters; then the flat's two sizes)
import sys
from collections import Counter

from ezdxf import bbox, edgeminer, edgesmith, recover

LAYERS, GAP = {"CUT", "ETCH", "BEND"}, 0.005  # GAP in drawing units: 0.1 for millimeters


def key(e):
    if e.dxftype() == "LINE":
        return "LINE", *sorted([e.dxf.start.round(3).xyz, e.dxf.end.round(3).xyz])
    turn = (e.dxf.start_angle % 360, e.dxf.end_angle % 360) if e.dxftype() == "ARC" else ()
    return e.dxftype(), *(round(n, 3) for n in (*e.dxf.center, e.dxf.radius, *turn))


def check(path, unit, *size):
    doc, _ = recover.readfile(path)
    found, cut = [] if doc.units == unit else [f"$INSUNITS is {doc.units}"], []
    for e in doc.modelspace():
        kind, layer = e.dxftype(), e.dxf.layer.upper()
        if layer == "CUT" and kind in ("LWPOLYLINE", "POLYLINE"):
            cut += e.virtual_entities()  # its lines and arcs
        elif layer == "CUT" and kind in ("LINE", "ARC", "CIRCLE"):
            cut.append(e)
        elif layer == "CUT" or layer not in LAYERS:
            found.append(f"{kind} on layer {layer}")
    found += [f"{n} copies: {k}" for k, n in Counter(map(key, cut)).items() if n > 1]
    if edges := list(edgesmith.edges_from_entities_2d(cut, gap_tol=GAP)):
        loose = edgeminer.Deposit(edges, gap_tol=GAP).find_leafs()
        found += [f"open: {e.start} to {e.end}" for e in loose]
    got = sorted(bbox.extents(cut).size.vec2) if cut else [0, 0]
    if any(abs(a - b) > 4 * GAP for a, b in zip(got, sorted(size), strict=True)):
        found.append(f"size is {got}")
    return found


if __name__ == "__main__":
    sys.exit("\n".join(check(sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:5]))) or 0)
```

### First part

Cut one of each new part or revision, then stop. Measure both overall sizes, the diagonals, a hole
and its distance from an edge; read the marking; check thickness and grade. Form a bent part before
cutting the rest, because only the folded size proves the K-factor. Sizes all off by one amount
mean kerf; off in proportion, units or scale. Record who passed it.

## Mistakes

- **Mapping layer 0 to cut** so that every file imports. Borders and bend lines get cut too.
- **Raising the closing tolerance until warnings stop.** It joins what shouldn't meet.
- **Nesting on a gauge number.** It means a different thickness in steel, stainless and
  galvanized. Use the decimal.
- **Editing a DXF at the machine.** The next order cuts the old file. Fix the source.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Revision | Two revisions of a part in searched folders | `BLOCKER` | One released file; move the old ones out |
| Units | No size check at import | `BLOCKER` | Print the flat size; compare |
| Thickness | Material or thickness typed at the nest | `GAP` | Pick from the chart's names |
| Layers | Layer 0 mapped to cut, or no written layer map | `GAP` | Named layers, one map |
| First part | A full nest cut before anything was measured | `GAP` | Cut one, measure, record |
| Settings | Machine files with no backup or no owner | `GAP` | One owner, dated copies |
| Remnants | Plate in the rack with no heat number | `GAP` | Mark it, or keep it off certified work |
| Posting | Material issued at output | `DRIFT` | Post after the cut |

## Why

### Measure the part, don't trust the header

- **The advice:** compare one known size after import, on every new file.
- **The reason:** the format stores bare numbers, so each program guesses or uses a setting.
- **What others do, and why:** some online cutting services guess the unit from the part's size.
  A shop knows the size.
- **What it costs:** a flat size on the traveler and a look at each import.
- **When to choose differently:** don't skip it, but a script may do it.

### Post after the cut

- **The advice:** issue material and complete quantities when the table finishes.
- **The reason:** nests get stopped, recut and moved to other plate.
- **What others do, and why:** posting at output needs no step at the table.
- **What it costs:** an operator's entry, or a paid link.
- **When to choose differently:** at one nest a shift, a daily correction is enough.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `c2c-sw-prefix` | SOLIDWORKS adds words to an exported flat pattern's file name | [SOLIDWORKS 2027](https://help.solidworks.com/2027/english/SolidWorks/sldworks/c_exporting_to_dxf_or_dwg_files.htm) | Checked by hand, 2026-12-26: “The words Flat pattern are prepended to the file name.” | 2026-12-26 | 2027-12-20 |
| `c2c-bend-lines-missing` | Bend lines hidden in the default drawing template are left out of the export | [GoEngineer](https://www.goengineer.com/en-us/blog/missing-solidworks-bend-lines-in-flat-pattern-dxf) | "they will not be included in the exported DXF or DWG files" | 2026-12-26 | 2027-12-20 |
| `c2c-dxf-unitless` | DXF coordinates carry no unit | [ezdxf](https://ezdxf.readthedocs.io/en/stable/concepts/units.html) | "Any length or coordinate value in DXF is unitless in the first place" | 2026-12-26 | 2027-12-20 |
| `c2c-insunits` | `$INSUNITS`: 0 unitless, 1 inches, 4 millimeters | [Autodesk](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DXF/files/GUID-A85E8E67-27CD-4C59-BE61-4DC9FADBE74A.htm) | "Default drawing units for AutoCAD DesignCenter blocks" | 2026-12-26 | 2027-12-20 |
| `c2c-fusion-cm` | Fusion can export a DXF in centimeters | [Autodesk](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Exported-DXF-from-Fusion-360-is-the-wrong-size-in-another-program.html) | Checked by hand, 2026-12-26: “Fusion converts DXF files to centimeters when exporting despite defined unit settings.” | 2026-12-26 | 2027-06-26 |
| `c2c-open-profile` | "Cut as open profile" gives no kerf, leads or warning | [Hypertherm 2021](https://www.hypertherm.com/Download?fileId=HYP239382&zip=False) | Checked by hand, 2026-12-26: “Does not display open profile warnings” | 2026-12-26 | 2027-12-20 |
| `c2c-fixed-face` | ProNest 2027 can import SOLIDWORKS sheet metal fixed face up | [Hypertherm 2027](https://www.hypertherm.com/Download?fileId=HYP319500&zip=False) | Checked by hand, 2026-12-26: “import the parts into ProNest with the fixed face up” | 2026-12-26 | 2027-12-20 |
| `c2c-margin` | Margin at least twice the kerf plus the strip that limits distortion | [Autodesk](https://help.autodesk.com/cloudhelp/ENU/Fabrication-UsersGuide/files/GUID-CE86DE56-0431-48C2-811F-3BD40A3EAFD6.htm) | "should be at least 2 x kerf" | 2026-12-26 | 2027-12-20 |
| `c2c-kerf-once` | Kerf applied by the software is entered as zero at the control | [Autodesk](https://help.autodesk.com/cloudhelp/ENU/Fabrication-UsersGuide/files/GUID-CE86DE56-0431-48C2-811F-3BD40A3EAFD6.htm) | "In this case you should enter Kerf=0 at the Controller." | 2026-12-26 | 2027-12-20 |
| `c2c-remnant-id` | AS/NZS 5131 (Australia): move the identity to part material going back to stock | [ASI TN017](https://www.steel.org.au/Membership/media/Australian-Steel-Institute/Tech%20Notes/TN017-Traceability-V1-0.pdf) | Checked by hand, 2026-12-26: “Material identification shall be transferred when part material is returned to stock” | 2026-12-26 | 2027-12-20 |
| `c2c-machine-files` | A ProNest machine is a CFG, a CFF or DLL post processor, and XLS spreadsheets | [Hypertherm help](https://kb.hyperthermcam.com/help/prodmgr/Content/Main/Production%20Manager/productionmgr_Machines.htm) | "Uses XLS settings spreadsheets (Process Parameters, Leads, and so on)" | 2026-12-26 | 2027-06-26 |
| `c2c-library-latest` | From 2025, opening a job updates its library parts | [Hypertherm 2025](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP289134) | Checked by hand, 2026-12-26: “the library part will update to the latest revision” | 2026-12-26 | 2027-06-26 |
| `c2c-support` | Activation support covers ProNest 2027, 2025 and 2023, not 2021 | [Hypertherm](https://www.hypertherm.com/resources/software/license-activation-support/) | "for its current software products and two previous versions of the software" | 2026-12-26 | 2027-06-26 |
| `c2c-output-deducts` | Plate may count as cut when its nest is output | [Hypertherm help](https://kb.hyperthermcam.com/help/prodmgr/Content/Main/Inventory/Plate%20Inventory/inventory_plate_Properties.htm) | "this may occur when a nest that uses an inventory plate is output" | 2026-12-26 | 2027-06-26 |
| `c2c-data-sync` | ERP, MRP and MES links need Data Sync | [Hypertherm, 2023](https://www.hypertherm.com/Download?fileId=HYP162303&zip=False) | Checked by hand, 2026-12-26: “Data Sync is required for all ProNest integrations” | 2026-12-26 | 2027-06-26 |
| `c2c-ezdxf` | ezdxf 1.4.5, released 2026-10-16, needs Python 3.10 or later | [PyPI](https://pypi.org/pypi/ezdxf/json) | "1.4.5" | 2026-12-26 | 2027-03-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Hypertherm](https://www.hypertherm.com/) ProNest notes, help and bulletins | ProNest's behavior, versions and files | Copyright; short quotes |
| [SOLIDWORKS](https://help.solidworks.com/) help, [GoEngineer](https://www.goengineer.com/) | Flat pattern export | Copyright each; short quotes |
| [Autodesk](https://help.autodesk.com/) | DXF header, Fusion export, margins, kerf | Copyright; short quotes |
| [Australian Steel Institute](https://www.steel.org.au/) TN017 | Identity of remnants | Copyright; short quote |
| [ezdxf](https://ezdxf.readthedocs.io/) | Units, the checker | MIT; the code here is our own |
