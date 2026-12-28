# Verification: R33 drawing standards (2026-12-04)

**Edited 2026-12-28:** lines that described one shop now give the general case. No finding changed.

Research for a small US fabricator's engineering team on drawing practice in ASME Y14, ISO, DIN and JIS: tolerancing, GD&T, revisions. It ran in a session on
2026-12-04, not from a claude.ai prompt, and is filed here because the owner allowed the general
research to be public (`docs/decisions.md`, 2026-12-04). "The owner" in the text is that
team's lead; the company's own answers are kept privately. The report spot-checked its
headline claims; the receiving session checked these at their sources:

| Claim | Status | Checked against (2026-12-04) |
|---|---|---|
| ISO 2768:2026 was published in November 2026, and ISO 2768-1:1989 is withdrawn | verified | [ISO 85741](https://www.iso.org/standard/85741.html), [ISO 7748](https://www.iso.org/standard/7748.html) |
| ASME Y14.35-2025 removes the blank initial revision | verified | ASME's preview of the standard, its foreword |
| The ASME Y14 editions | verified, 2026-12-26, with Y14.41 now 2026 | ASME's Y14 page |
| ISO 2768-2 gave way to ISO 22081:2021, which holds no values | verified, 2026-12-26 | Petr, CTU Prague; TU Dresden |
| Its tolerance blocks for a plate shop | its own suggestions, with no source, 2026-12-26: the module cites a shop's published figures | Brannon Steel, TMA |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---
# Technical drawing standards: ASME Y14 against ISO, DIN and JIS

Research for the CAD review, written 2026-12-04 (UTC). Scope: technical drawing practice only.
Welding symbols and procedures, structural steel, materials and product standards belong to the
other researcher; where a drawing-tolerance standard sits on that boundary (ISO 9013 for thermal
cuts, ISO 13920 for weldments) it is named and handed off, not covered.

**How to read the citations.** Every claim carries a source tag, such as [A9], listed in
*Sources* at the end with its URL. All sources were read on 2026-12-04. Tags beginning A, I, D and
J are the publishers' own pages (ASME, ISO, DIN/DIN Media, JSA/JISC) or official previews of the
standard. Tags beginning S are **secondary** (training sites, vendor blogs, a peer-reviewed paper,
third-party transcriptions of JIS text) and are marked [S…] wherever used. Standards are
paywalled, so where only a secondary source describes a standard's content, the text says so.
"Not found" means not found in this session, not proven absent.

---

## One-page summary

1. **Stay on ASME, and say so on every sheet, with the edition.** ISO 8015 makes the whole ISO
   GPS system apply as soon as a drawing uses any GPS symbol, "unless otherwise indicated", for
   example by naming a national or company standard [I16]. A drawing with GD&T symbols and no
   "per ASME Y14.5-2018" note can therefore be read under ISO rules abroad. The note is what
   keeps ASME in force.

2. **The one difference that changes parts: Rule #1 against independency.** ASME Y14.5 applies
   the envelope rule (Rule #1) by default, so a size tolerance also limits form; ISO 8015 applies
   the independency principle by default, so a size tolerance limits only size, and form is free
   unless a form tolerance, a general geometrical tolerance or the Ⓔ envelope modifier controls
   it [I16] [S3] [S5]. JIS B 0001:2019 follows ISO here: size is a two-point size and "does not
   control form" unless the envelope requirement is called up [S: J10]. A customer's ISO, DIN or
   JIS drawing redrawn in ASME without change silently tightens form; an ASME drawing read under
   ISO silently loosens it.

3. **General tolerances just changed internationally.** ISO 2768-2 (the "K" in "ISO 2768-mK")
   was withdrawn on 2021-02-04 and replaced by ISO 22081:2021, which gives the method but no
   values [I21] [I22]. **ISO 2768:2026 was published on 2026-11-09 and replaced ISO 2768-1:1989**
   [I19]. It keeps the old f, m, c and v values but now covers only linear and angular *sizes*:
   not distances, not radii or chamfers on broken edges, and it drops the old "don't reject if it
   still works" clause [I39] [I20]. Germany still lists DIN ISO 2768-1:1991-06 as current and
   has only a draft DIN EN ISO 2768 [D1] [S2]; Germany's own value tables are DIN 2769:2023-04,
   with different classes and values [D3]. JIS B 0405 and B 0419 still mirror the 1989 ISO
   parts [J2] [J3]. A customer note "ISO 2768-mK" now needs a question: which edition?

4. **ASME has no general-tolerance table; the title block is the general tolerance.** No current
   ASME standard of tabulated general tolerances was found (ASME B4.3 for metric products is
   reported withdrawn [S1]). Each company sets its own block, so the block should differ by
   process: one for machined parts, one for plasma-cut plate and sheet, one for weldments. The
   recommended values in this report are starting points, not standard values.

5. **Surface texture moved in ISO.** ISO 1302 was withdrawn 2021-12-20 and replaced by
   ISO 21920-1:2021; ISO 4287 and 4288 were replaced by ISO 21920-2 and -3 [I24]–[I27]. All three
   ISO 21920 parts are already marked "to be revised" (2025-10-07) [I25]–[I27]. ASME stays on
   Y14.36-2018 (R2024) for symbols and B46.1-2019 (R2026) for parameters [A17] [A18]. JIS stays on
   JIS B 0031:2003 (aligned to ISO 1302) with a 2022 amendment [J6] [J7].

6. **ASME changes in 2025–2026 that touch us:** Y14.35-2025 (revisions; issued 2026-04-27)
   requires a revision identifier from initial release and allows up to three characters [A16];
   Y14.41-2026 (model-based definition; issued 2026-06-30) replaced the 2019 edition [A21] [A22];
   Y14.49-2025 is new, a supplement to Y14.5 for filtered form and surface requirements [A11]
   [A12]. Y14.5 itself is still the 2018 edition, reaffirmed 2024 [A9].

7. **ISO changes in 2022–2026 that touch customer drawings:** ISO 128-2 and 128-3 (2022), ISO
   5459:2024 (datums), ISO 14405-1:2025 (linear sizes, new syntax), ISO 2768:2026, ISO 9013
   Amd 1:2024 (thermal cuts), ISO 13920:2023 (weldment general tolerances, handed off). ISO 1101
   is still the 2017 edition with no amendment, confirmed 2022 [I12]. ISO 16792 (model-based
   definition) has a fourth edition at draft stage [I32].

8. **Projection.** ASME uses third angle (Y14.3 shows both, with the projection symbol) [A8]
   [S8]; ISO 5456-2 defines both and makes neither the default [I7] [S8]; JIS B 0001:2019 makes
   third angle the rule and allows first angle where layout demands, always with the symbol
   [S: J10]. European customers commonly send first angle. Always check the symbol against the
   view layout.

### Side-by-side table: the current edition in each system

| Family | ASME (US) | ISO | DIN (Germany) | JIS (Japan) |
|---|---|---|---|---|
| Drawing practices, drawing types | Y14.100-2017 [A2]; Y14.24-2020 [A3] | ISO 128-1:2020 [I1]; ISO 29845:2011 [I11] | DIN EN ISO 128-1 (2022-02) [S1] | JIS Z 8310:2010; JIS B 0001:2019 [J1] |
| Sheet sizes, title block | Y14.1-2020 (inch and metric) [A4] | ISO 5457:1999 + Amd 1:2010; ISO 7200:2004 [I8] [I10] | DIN EN ISO 5457, DIN EN ISO 7200 (adoptions; editions not checked) | JIS Z 8311 (not checked) |
| Lines, lettering | Y14.2-2014 (R2020) [A6] | ISO 128-2:2022 [I3] | DIN EN ISO 128-2:2023-06 [D7] | JIS Z 8312 (cited by B 0001; not checked) [J1] |
| Views, projection | Y14.3-2012 (R2024) [A7] | ISO 128-3:2022; ISO 5456-2:1996 [I4] [I6] | DIN EN ISO 128-3:2024-06 [D7]; DIN ISO 5456-2:1998-04 [S1] | JIS B 0001:2019 §8; JIS Z 8315-2:1999 (IDT ISO 5456-2) [S1] |
| Dimensioning and tolerancing (GD&T) | Y14.5-2018 (R2024) [A9]; Y14.49-2025 [A11] | ISO 129-1:2018 + Amd 1:2020 [I5]; ISO 1101:2017 [I12]; ISO 5459:2024 [I14]; ISO 8015:2011 [I15]; ISO 14405-1:2025 [I17] | DIN EN ISO 129-1:2022-02 (replaced DIN 406-10/-11) [D5] [D6]; DIN EN ISO 1101, 5459, 8015 (adoptions) [S1] | JIS Z 8317-1:2008; JIS B 0021:1998 (from ISO/DIS 1101:1996) [S1]; JIS B 0022:1984 [J8]; JIS B 0024:2019 (MOD ISO 8015:2011) [J5]; JIS B 0420-1:2016 (MOD ISO 14405-1:2010) [J4] |
| General tolerances | None as a standard; company title block (see §6) | ISO 2768:2026 (sizes) [I19]; ISO 22081:2021 (method, no values) [I22] | DIN ISO 2768-1:1991-06 still current [D1]; DIN EN ISO 22081:2022-10; DIN 2769:2023-04 (values) [D3] | JIS B 0405:1991 (IDT ISO 2768-1:1989); JIS B 0419:1991 (IDT ISO 2768-2:1989) [J2] [J3] |
| Surface texture | Y14.36-2018 (R2024) symbols; B46.1-2019 (R2026) parameters [A17] [A18] | ISO 21920-1/-2/-3:2021 [I25]–[I27] | DIN EN ISO 21920 (adoption; edition not checked) | JIS B 0031:2003 + Amd 1:2022 (MOD ISO 1302:2002) [J6] [J7]; JIS B 0601:2013 [S1] |
| Edges | No ASME edge-symbol standard found | ISO 13715:2017 [I28] | DIN EN ISO 13715 (adoption; edition not checked) | JIS B 0051 (cited by JIS Z 8310; not checked) [S: J12] |
| Threads on drawings | Y14.6-2001 (R2025) [A13] | ISO 6410-1:1993 [I29] | DIN ISO 6410 (not checked) | not checked |
| Abbreviations | Y14.38-2019 [A20] | No ISO list; ISO 128-1 wants drawings language-independent [I2] | — | — |
| Parts lists, BOM | Y14.34-2013 (R2024) [A14] | ISO 7573:2008 [I30] | DIN EN ISO 7573 (not checked) | not checked |
| Revisions | Y14.35-2025 [A15] [A16] | ISO 7200 revision field; no dedicated ISO revision standard found [I10] [I2] | — | — |
| Model-based definition | Y14.41-2026 [A21] | ISO 16792:2021; ISO/DIS 16792 (4th ed.) [I31] [I32] | — | — |
| Sheet metal, flat patterns | No ASME standard found | ISO 129-1 "developed length" indication [I5] | DIN 6935:2011-10 (cold bending); DIN 6930-2:2011-10 (stamped-part general tolerances) [D9] [D10] | not checked |
| Thermal (plasma) cuts | No ASME standard found | ISO 9013:2017 + Amd 1:2024 (TC 44, handed off) [I33] [I34] | DIN EN ISO 9013:2025-04 [D8] | not checked |
| Default size/form relation | Rule #1 (envelope) [S3] [S5] | Independency (ISO 8015 §5.5) [I16] | Independency (DIN EN ISO 8015) [S12] | Independency in JIS B 0024; B 0001 two-point size [J5] [S: J10] |
| Default projection | Third angle [A8] [S8] | Neither; symbol required [I7] [S8] | As ISO | Third angle [S: J10] |
| Decimal marker in examples | Point; inch values have no leading zero [S4] | Comma in ISO texts ("± 0,2") [I16] | Comma | Point |

---

## 1. Drawing practices and drawing types

**ASME Y14.100-2017** sets "the essential requirements and reference documents applicable to the
preparation and revision of manual or computer generated engineering drawings and associated
lists", and is to be used "in close conjunction with ASME Y14.24, ASME Y14.34, ASME Y14.35M, and
ASME Y14.41" [A2]. It is on stabilized maintenance [A2]. **Y14.24-2020** "defines the types of
engineering drawings most frequently used" with "typical applications and minimum content
requirements" [A1]. **Y14.31-2014 (R2025)** covers undimensioned drawings, defining items "with
true geometry view(s) and predominantly without the use of dimensions" [A23]; it matters if
plasma profiles are ever released as a 1:1 DXF rather than a dimensioned drawing.

**ISO 128-1:2020** (confirmed 2026) gives general rules for technical drawings, 2D and 3D, and
the map of the ISO 128 series [I1]. Its fundamental requirements are worth reading as a
philosophy statement, because they differ from US habit [I2]:

- "For any feature of a technical drawing, there shall be only one interpretation."
- "values for the dimensions of an object shall not be determined or scaled directly from the
  technical drawing."
- "Language independent. It is preferable that technical drawings be language independent.
  Words should be used only within the title block or where it is impracticable to present
  information graphically."
- "Assembly technical drawings shall have an associated item list in accordance with ISO 7573."
- "The release procedures for a technical drawing and any changes on released technical drawings
  shall be clearly documented."

**ISO 29845:2011** defines document types for product documentation and fills the document-type
field of ISO 7200 [I11].

**DIN** has moved almost wholly to DIN EN ISO adoptions. Example: DIN 406-10 (dimensioning) is
withdrawn and replaced by DIN EN ISO 129-1, which DIN says "will replace the last two valid parts
of the DIN 406 series" so that German users "can apply the international rules in full" [D6]
(translated). The inspection-dimension symbol that was in DIN 406-10 now lives in DIN 30-10
[D11].

**JIS B 0001:2019** (confirmed 2024-06-20) covers mainly part and assembly drawings for
mechanical engineering, based on JIS Z 8310 [J1]. JSA lists no corresponding international
standard for it [J1].

**Where they differ on a drawing:** US drawings carry many worded notes (abbreviated per
Y14.38); ISO prefers symbols and wants words only in the title block or where unavoidable [I2].
Expect fewer notes and more symbols on European drawings.

## 2. Sheet sizes and title blocks

**ASME Y14.1-2020** "defines sheet sizes and formats for engineering drawings. Both metric and
decimal inch sheet sizes and formats are included", and stresses that "revision information and
dates" be located uniformly [A4]. The 2012 inch edition's contents list flat sizes A through F,
roll sizes G, H, J and K, title block, revision history block, revision status block, and
"additional data blocks" [A5]. A forum quotation of Y14.1 §10.1 says an "Angle of Projection
Block" uses the Y14.3 symbol, within or near the title block [S9]; the quoted text uses "will",
not "shall", so it reads as a convention rather than a mandate [S9].

**ISO 5457:1999 + Amd 1:2010** (confirmed 2026) sets the size and layout of drawing sheets [I8].
Amendment 1 says the title block for A0 to A3 sits "in the bottom right hand corner", "Only sheets
positioned horizontally are permitted for these formats", A4 may be horizontal or vertical, and
"The direction of reading of the drawings is the same as that of the title block" [I9].
**ISO 7200:2004** (confirmed 2025) defines the title-block data fields, "their contents and their
length (number of characters)" [I10].

**JIS B 0001:2019** puts the title block in the lower right corner and lists its content as
drawing number, title, company, responsible signatures, date, scale and **projection method**
[S: J10].

**Where they differ:** ASME uses letter sizes (A = 8.5 × 11 in, etc.); ISO and JIS use A-series
(A4 = 210 × 297 mm). Customers abroad will print B- and D-size sheets on A3/A1; set
SOLIDWORKS sheet scale so text stays legible when a D-size sheet is printed on A3.

## 3. Lines and lettering

**ASME Y14.2-2014 (R2020)** sets line and lettering practices, including requirements for CAD
and for reduction and reproduction [A6]. **ISO 128-2:2022** establishes line types, their
designations and configurations, and "general rules for the representation of leader and
reference lines", with annexes for mechanical, construction and shipbuilding drawings [I3]. It
replaced ISO 128-2:2020 within two years [I3] [I38]. Specific line widths in each standard were
not read in this session; not compared here.

## 4. Views and projection

**ASME Y14.3-2012 (R2024)** covers orthographic and pictorial views "on engineering drawing
graphic sheets and in models" and absorbed the old Y14.4 [A7]. Its contents show both
third-angle and first-angle arrangements (Figs. 5-2 to 5-5), the arrow method (Fig. 5-6) and the
projection symbol (Fig. 5-8) [A8]. US practice is third angle [S8].

**ISO 128-3:2022** covers views, sections and cuts "following the orthographic projection methods
specified in ISO 5456-2" [I4]. **ISO 5456-2:1996** (confirmed 2025) defines first-angle
projection, in which the view from above "is placed underneath" and the view from the left "is
placed on the right", and gives an identifying graphical symbol for each method [I7]. ISO makes
neither method the default [S8].

**JIS B 0001:2019 §8.1** (text as transcribed by a third party [S: J10]): projection "is by
third-angle"; first angle or the arrow method may be used when the layout cannot be drawn
correctly or a third-angle position would make the drawing harder to read; in either case the
projection symbol goes "in or near the title block" (§8.3, §8.4).

**What to check on every foreign drawing:** the symbol, then the view layout. The two must agree.
A first-angle drawing read as third angle produces a mirrored part. If they disagree, ask; do not
guess [S8].

## 5. Dimensioning and tolerancing (GD&T)

### 5.1 The standards

**ASME Y14.5-2018 (R2024)** "establishes symbols, rules, definitions, requirements, defaults, and
recommended practices for stating and interpreting GD&T", replaced the 2009 edition, added model
views, emphasized "profile for location tolerances applied to surfaces", and reworked feature of
size, datum references and degrees of freedom, composite position and profile [A9]. Issued
2019-02-11 [A10]. Its contents include §1.5 "Drawings Without Reference to a Standard", §4.1
"Fundamental Rules", §4.2 "Units of Measure", §5.8 "Limits of Size", Fig. 5-10 "Independency
and Flatness Application", Appendix C "Comparison of Symbols" and Appendix D "Former Practices"
[A10]. A secondary source reports a revision in progress [S1].

**ASME Y14.49-2025** (new; issued 2025-12-02) "provides syntax, definitions, requirements, and
recommended practices to supplement the design specification controls of ASME Y14.5" [A11]. Its
scope note: "This Standard is limited to form tolerances applied to a surface." Its foreword lists
"specification of the requirement ... to the filtered shape of the surface" and "an alternative to
the ASME Y14.36 method of specifying surface texture" [A12]. Not needed for our products; worth
knowing exists.

**ISO** splits the same ground across many standards [S3]:

- **ISO 8015:2011** (confirmed 2021): fundamentals. Key principles, quoted from the official
  preview [I16]:
  - *Invocation:* "Once a portion of the ISO GPS system is invoked in a mechanical engineering
    product documentation, the entire ISO GPS system is invoked, unless otherwise indicated on
    the documentation", where "otherwise indicated" includes a drawing prepared "in accordance
    with a regional, national or company standard". "'Tolerancing ISO 8015' can optionally be
    indicated ... but is not required to invoke the ISO GPS system."
  - *Definitive drawing:* "requirements not specified on the drawing cannot be enforced."
  - *Independency:* "By default, every GPS specification for a feature or relation between
    features shall be fulfilled independent of other specifications except when it is stated in
    a standard or by special indication (e.g. Ⓜ ... CZ ... or Ⓔ ...)".
  - *Decimal principle:* "Non-indicated decimals of nominal values and tolerance values are
    zeros." "± 0,2 is the same as ± 0,200 000 ..."
- **ISO 129-1:2018 + Amd 1:2020**: presentation of dimensions; introduces "property indicators,
  developed length, between, surface indicators, flag notes and textual instructions"; marked "to
  be revised" (2026-06-17) [I5].
- **ISO 14405-1:2025** (third edition, August 2025): linear sizes, default and special
  specification operators, Ⓔ envelope requirement (clause 9). Changes from 2016 include a new
  syntax with "indication areas", stacked size specifications, the "between" symbol required for a
  restricted portion, "SCS" required for a specific cross-section, and "rank-order" renamed
  "statistical" [I17] [I18].
- **ISO 1101:2017** (confirmed 2022; no amendment): "defines the symbol language for geometrical
  specification of workpieces and the rules for its interpretation" [I12]. The 2017 edition added
  filtering, associated-feature tools, constraints on zones, and replaced the "from-to" symbol
  with "between" [I13].
- **ISO 5459:2024** (third edition, October 2024): datums and datum systems [I14]. BSI says the
  2011 edition "dealt only with planes, cylinders and spheres", and the new one adds classes of
  surfaces and "a number of symbols and modifiers" [I40].

**DIN** uses the ISO set as DIN EN ISO adoptions [S1] [S12].

**JIS** lags ISO here. JIS B 0021:1998 corresponds to ISO/DIS 1101:1996 (a draft); JIS B
0022:1984 is modified from ISO 5459:1981 [S1] (the JSA page for B 0021 was under maintenance and
could not be read [J13]; B 0022's status as valid, confirmed 2024-06-20, is from JSA [J8]). JIS B
0024:2019 is MOD ISO 8015:2011 [J5]; JIS B 0420-1:2016 is MOD ISO 14405-1:2010 [J4].

### 5.2 Philosophy: ASME Y14.5 against ISO GPS

| Topic | ASME Y14.5-2018 | ISO GPS | Effect on a drawing |
|---|---|---|---|
| Size and form | Rule #1: a feature of size may not break a boundary of perfect form at MMC [S5] [S13] | Independency: size controls size only; default size is two-point local size [I16] [S5] | ISO needs Ⓔ, form tolerances or general geometrical tolerances to control form |
| Turning the default off | Ⓘ independency symbol after the size (2018); 2009 used a note [S6] [S16] | Ⓔ after the size turns the envelope on [I18] [S5] | Opposite symbols for opposite defaults |
| Invocation | Drawing must reference Y14.5; §1.5 covers drawings without reference [A10] | Any GPS symbol invokes the whole ISO GPS system [I16] | Always name ASME Y14.5 and its edition |
| Multiple tolerances to the same datums | Simultaneous requirement by default; SEP REQT to separate [S3] | Independent by default; CZ and SIM to combine [S3] | Patterns behave differently unless marked |
| Concentricity, symmetry | Removed in 2018; use position, runout or profile [S3] | Still in ISO 1101:2017 [S3] | Translate these when converting ISO drawings |
| Unequal profile zone | Ⓤ with the value outside the material [S3] | UZ with a signed offset [S3] | Different notation for the same intent |
| Locating a flat surface | Profile only [S3] | Profile or position [S3] | Position on a flat face is wrong in ASME |
| Composite tolerance frames | Yes | No; stacked frames with modifiers such as >< [S3] | Translate, do not copy |
| Names | Circularity; basic dimension | Roundness; theoretically exact dimension (TED) [S3] | Vocabulary only |
| Document structure | One main standard | Many standards, a hierarchy defined in ISO 8015 §5.2 [I16] | ISO customers may cite five standards where we cite one |

A peer-reviewed comparison concludes that most ASME specifications can be expressed in ISO GPS
using the tools added in ISO 1101:2017, but warns that "identical graphical symbol[s]" do not
always share a meaning, and that the tables in Y14.5-2018 show only whether a symbol exists in
ISO, not whether it means the same thing [S3].

### 5.3 Units and decimals

From the Y14.5-2009 text (as scanned for a university course [S4]); the 2018 edition keeps a
"Units of Measure" section with "Millimeter Dimensions" and "Decimal Inch Dimensions" figures
[A10], but its wording was not read:

- "Decimal dimensioning shall be used on drawings except where certain commercial commodities are
  identified by standardized nominal-size designations, such as pipe and lumber sizes." (So
  fractional dimensions on fabrication drawings depart from Y14.5.)
- Inch: "A zero is not used before the decimal point for values less than 1 in." "A dimension is
  expressed to the same number of decimal places as its tolerance. Zeros are added to the right of
  the decimal point where necessary."
- Millimeter: a zero precedes the decimal point below 1 mm; whole numbers show neither decimal
  point nor zero; no trailing zero after the last significant digit, except in bilateral and limit
  tolerances; "Neither commas nor spaces shall be used to separate digits into groups".

ISO: non-indicated decimals are zeros (decimal principle), and ISO texts use the decimal comma
[I16]. Expect "12,5" on European drawings. No current ISO standard for converting toleranced
dimensions between inch and millimeter was found: ISO 370:1975 was withdrawn in 2000 [I36].

## 6. General tolerances

### 6.1 ASME: the title-block tolerance

No current ASME standard of general-tolerance tables was found. A secondary source reports ASME
B4.3 (general tolerances for metric products) withdrawn [S1]. US practice is an "unless otherwise
specified" tolerance block in the title block, keyed to the number of decimal places, plus
general notes. Y14.5-2018's emphasis on profile [A9] also allows a general profile note (for
example, "UNLESS OTHERWISE SPECIFIED, ALL SURFACES PROFILE .030 RELATIVE TO A|B|C"); this use is
described by secondary sources, not read in the standard.

### 6.2 ISO: from ISO 2768 to ISO 22081 and ISO 2768:2026

- **ISO 2768-2:1989** (geometrical general tolerances, classes H, K, L) was withdrawn 2021-02-04;
  ISO names ISO 22081:2021 as its replacement [I21].
- **ISO 22081:2021** (confirmed 2026-06-19) "gives rules for definition and interpretation of
  general geometrical specifications and general size specifications defined according to ISO
  8015:2011, 5.12", applies only to integral features, and does not cover "dimensions other than
  linear or angular sizes" [I22]. It contains no tolerance values; the designer supplies them
  [D3] [S10]. Its Annex A shows indication "with reference to a table in the TPD" [I23].
- **ISO 2768:2026** (published 2026-11-09) replaced ISO 2768-1:1989 [I19]. Scope: "general size
  specifications for features with a nominal linear size from 0,5 mm up to and including 4 000 mm,
  and to features with any nominal angular size"; it "does not apply to ... linear and angular
  distances" [I19]. BSI's summary of changes: Clause 6 (the rejection clause) deleted; scope
  limited to sizes "aligning it with the BS EN ISO 14405 series"; "Tolerance limits for broken
  edges have been removed, including external radii and chamfer heights"; field of application
  "extended to parts independently of material and manufacturing method"; "continues to use the
  same values used previously" [I39]. The FDIS introduction is blunt: "The tolerance limits
  contained in this document have not been updated. Therefore, this document is no longer
  representative of the current state of the art in industry" [I20] (draft text; final wording
  not read).

**What that means for a drawing that says "ISO 2768-m":** hole-to-hole distances, step
dimensions and broken-edge sizes are no longer covered by the 2026 edition. Which edition
applies? ISO 8015 §6.2, as rendered in the JIS translation, says the standards defining defaults
are used in "the latest edition available when the drawing is prepared", and an earlier edition
must be stated if wanted [S: J11]. So a drawing dated before 2026-11-09 reads under the 1989
edition; one dated after, under 2026, unless it names an edition. Germany's DGQ makes the same
point for undated "ISO 2768-2" references moving to ISO 22081 [S10].

### 6.3 DIN

- **DIN ISO 2768-1:1991-06** is still "CURRENT" at DIN Media [D1]; the replacement **E DIN EN ISO
  2768:2025-09** is a draft [D13] [S2]. DIN Media sells ISO 2768:2026 in English [D2].
- **DIN EN ISO 22081:2022-10** replaced DIN ISO 2768-2 in Germany [S2] [S12].
- **DIN 2769:2023-04** supplies the values ISO 22081 leaves out. DIN's own introduction says DIN
  ISO 2768-1 and -2 "are not conformant with the ISO GPS system and lead to ambiguous
  specifications" under it, and that DIN 2769 offers "revised classes and values, which are also
  independent of technology and material" (translated) [D3]. A new draft, DIN 2769:2026-09,
  exists [D4].
- Process-specific DIN general tolerances that matter to us: **DIN 6930-2:2011-10**, stamped steel
  parts, four grades f, m, g, sg for linear and angular dimensions, coaxiality and symmetry [D10];
  **DIN EN ISO 9013:2025-04**, thermal cuts [D8].

### 6.4 JIS

- **JIS B 0405:1991** (confirmed 2025-06-20) is IDT ISO 2768-1:1989, four classes, for parts made
  by metal removal or sheet-metal forming [J2].
- **JIS B 0419:1991** (confirmed 2025-06-20) is IDT ISO 2768-2:1989, three classes, for features
  made by material removal [J3].
- Japanese notes look like "JIS B 0405-m" or "JIS B 0419-mK", with "-E" added when the envelope
  applies to all single features of size [S11].

### 6.5 Thermal cuts and weldments (named only; handed off)

- **ISO 9013:2017 + Amd 1:2024** covers geometrical specifications and quality tolerances for
  oxyfuel, plasma and laser cuts; plasma from 0.5 mm to 150 mm thick. It applies only "if
  reference to this document is made in drawings", and "Flatness defects are not addressed" [I33]
  [I34]. A metric customer's plasma-cut plate may call it; we can too, for metric work.
- **ISO 13920:2023** gives four general tolerance classes for weldments and states its
  specifications "are based on the independency principle of ISO 8015" [I35]. Welding researcher.

## 7. Datums

ASME datums sit inside Y14.5-2018 Section 7 (degrees of freedom, true geometric counterparts,
datum targets, customized datum reference frames) [A10]. ISO uses ISO 5459:2024, which "defines
the specification operator ... used to establish a datum or datum system" and leaves verification
to other documents [I14]. JIS still uses JIS B 0022:1984 [J8]. The datum feature symbol looks
alike in ASME and ISO; the defaults behind multiple frames to the same datums differ (§5.2).

## 8. Surface texture

| | ASME | ISO | JIS |
|---|---|---|---|
| Symbols on drawings | Y14.36-2018 (R2024): roughness, waviness, lay; "does not specify the means by which the surface texture is to be produced or measured" [A17] | ISO 21920-1:2021 (replaced ISO 1302:2002; "to be revised", ISO/CD 21920-1 under way) [I24] [I25] | JIS B 0031:2003 + Amd 1:2022, MOD ISO 1302:2002 [J6] [J7] |
| Parameters | B46.1-2019 (R2026); defines roughness, waviness, lay and their parameters [A18] | ISO 21920-2:2021 (replaced ISO 4287) [I26] | JIS B 0601:2013 (IDT ISO 4287:1997) [S1] |
| Assessment rules | B46.1 gives default cutoffs when none is on the drawing [A24] | ISO 21920-3:2021 (replaced ISO 4288) [I27] | JIS B 0633:2001 (IDT ISO 4288) [S1] |

The JIS amendment of 2022 only replaced a withdrawn cited filter standard; JSA's 2022 work plan
says it moved JIS B 0031 from IDT to MOD [J9]. A secondary source reports JSA's planned
revisions to align JIS B 0031 with ISO 21920-1 and JIS B 0633 with ISO 21920-3, and that ISO
21920 drops the "16 % rule" default in favor of the max rule [S7]; neither was confirmed from a
primary page. ASME's B46.1 summary sheet gives default cutoff lengths (0.8 mm cutoff, 4.0 mm
evaluation length for Ra 0.10 to 2.0 µm) "for cases where the roughness filter cutoff length is
not specified on the drawing" [A24].

Units: ASME drawings usually give Ra in microinches; ISO and JIS in micrometers. 1 µm = 39.37 µin
(arithmetic), so Ra 0.8, 1.6, 3.2 and 6.3 µm are about 32, 63, 125 and 250 µin.

## 9. Edges

**ISO 13715:2017** (confirmed 2024, ISO/TC 10/SC 6) "specifies rules for the indication and
dimensioning of undefined edges" with a graphical symbol; where a defined shape is needed (for
example 1 × 45°), ISO 129-1 applies [I28]. BSI describes the purpose: external edges "free from
burr or those with a burr of limited size, and internal edges with a passing" [I41]. With ISO
2768:2026 no longer giving broken-edge values [I39], ISO 13715 becomes the ISO route for edges.
No ASME edge symbol standard was found; US practice is a worded note.

## 10. Threads and holes

**ASME Y14.6-2001 (R2025)** covers "pictorial representation, specification, and dimensioning of
screw threads on drawings" and points to the B1 series for thread design [A13]. **ISO 6410-1:1993**
(confirmed 2024) covers detailed and conventional representation, designation, dimensioning and
direction of lead [I29]. Hole callouts (counterbore, countersink, depth symbols) are in Y14.5
symbology [A10]; ISO hole indications were not compared in this session.

## 11. Abbreviations

**ASME Y14.38-2019** lists abbreviations and acronyms for drawings and related documents [A20].
ISO has no equivalent list; it asks for language-independent drawings instead [I2]. When a drawing
goes abroad, abbreviations are the part most likely to be misread; symbols travel better.

## 12. Parts lists and BOMs

**ASME Y14.34-2013 (R2024)** sets minimum requirements for application, data, index, part and
wire lists [A14]. **ISO 7573:2008** (confirmed 2023) "provides minimum requirements for parts
lists ... for the production, procurement or maintenance of the parts" [I30]. ISO 128-1 requires
an item list for every assembly drawing [I2].

## 13. Revisions

**ASME Y14.35-2025** (ANSI approval 2025-06-10; issued 2026-04-27) replaced the 2014 edition
[A16]. Its foreword lists the significant changes [A16]:

- the term "product definition dataset" replaces "drawing" and "digital data file";
- "revision history" as the general concept, of which a revision history block is one example;
- the identifier may be "alpha, numeric, or a combination", "up to three characters long", with
  placeholders allowed so all three characters show from initial release;
- "Removed the option of leaving the revision identifier blank for initial releases";
- a PDM system's database revision scheme need not match the scheme on the product definition;
- requirements for revision history in an annotated model;
- after multiple transfers of design activity, only the latest activity identification need be
  displayed.

**ISO:** ISO 7200 provides title-block data fields, including document-management fields [I10];
ISO 128-1 requires change procedures to be "clearly documented" [I2]. No ISO standard
comparable to Y14.35 was found.

**What to do:** if our released drawings start at a blank revision or "-", Y14.35-2025 no longer
allows a blank initial revision [A16]. Decide the initial identifier (for example "A" or "01")
before the CAD templates are rebuilt.

## 14. Model-based definition

**ASME Y14.41-2026** (issued 2026-06-30; next edition scheduled 2030) replaced the 2019 edition
[A22] [A21]. Its contents include dataset identification, model requirements, annotated model
and drawing sheet requirements, and sections on dimensions, tolerances, datums, geometric
tolerances, weld joints and surface texture [S: contents list under A22]. The change summary
was not in the free preview (cover only) [A22]. **ISO 16792:2021** supports "3D model-only and 3D
model with 2D drawing"; an ISO/DIS fourth edition has been approved for FDIS [I31] [I32]. ASME
**Y14.47-2023** covers model organization [A1].

## 15. Sheet metal and flat patterns

No ASME Y14 standard dedicated to sheet metal or flat patterns was found. ISO 129-1:2018
introduces a "developed length" indication [I5]. Germany has **DIN 6935:2011-10** for cold bending
of flat steel used "in steel construction and general mechanical engineering" (translated), with a
supplement of calculated compensating values for bend allowance [D9], and DIN 6930-2 for general
tolerances of stamped parts [D10]. For our sheet and plate parts, practice is a company decision:
show the flat pattern as a reference view, state bend radius and direction, and give formed-part
tolerances in the sheet-metal title block.

---

## 16. What we should adopt

### 16.1 Standards to cite (ASME default)

| Topic | Adopt | Note |
|---|---|---|
| Drawing practice | ASME Y14.100-2017, Y14.24-2020 | Stabilized; safe to cite dated |
| Sheets, title blocks | ASME Y14.1-2020 | Include an angle-of-projection block |
| Lines | ASME Y14.2-2014 | SOLIDWORKS "ANSI" preset as base |
| Views | ASME Y14.3-2012, third angle | Show the third-angle symbol on every sheet |
| GD&T | ASME Y14.5-2018 | Always dated |
| Surface texture | ASME Y14.36-2018 with B46.1-2019 | µin Ra; add µm in parentheses for export drawings |
| Threads | ASME Y14.6-2001 | |
| Abbreviations | ASME Y14.38-2019 | Keep a short company list for export drawings |
| Parts lists | ASME Y14.34-2013 | |
| Revisions | ASME Y14.35-2025 | Decide initial revision identifier |
| MBD (if adopted) | ASME Y14.41-2026, Y14.47-2023 | Later phase |

SOLIDWORKS offers ANSI, ISO, DIN, JIS, BSI, GOST and GB as overall drafting standards, set in
Tools > Options > Document Properties > Drafting Standard, and saved in a template [S14]. The
preset is a software setting, not a statement of conformance; the drawing notes carry the
standard.

### 16.2 Notes on every drawing

Recommended standard notes (company practice, built from the sources above):

1. `DIMENSIONING AND TOLERANCING PER ASME Y14.5-2018.` Dated, because ISO 8015's invocation
   principle otherwise lets an ISO reader apply ISO rules to our GD&T symbols [I16].
2. `UNLESS OTHERWISE SPECIFIED: DIMENSIONS ARE IN INCHES.` For export drawings add a dual-unit
   note or a mm reference table, never mm on the dimensions themselves unless the drawing is
   metric.
3. Third-angle projection symbol in the angle-of-projection block, and the words `THIRD ANGLE
   PROJECTION` beside it for export drawings [S8].
4. The tolerance block for the process (see 16.3), with angles.
5. Surface texture: `SURFACE TEXTURE PER ASME Y14.36-2018; VALUES Ra IN MICROINCHES.` Plus a
   default for machined faces where appropriate, and `PLASMA-CUT EDGES: AS CUT` where cut edges are
   not machined.
6. Edges in words: for example `BREAK SHARP EDGES .010-.030` or `REMOVE ALL BURRS`. No ASME symbol
   exists; ISO 13715 is the ISO symbol if a customer asks [I28].
7. Where a feature must not be bound by Rule #1 (long thin plate, wire, screen panels that are
   straightened in assembly), use Ⓘ on the size and add the form control that matters [S6].
8. For flat or long parts, state flatness or straightness explicitly; do not rely on the size
   tolerance of the thickness to do it.
9. `REVISIONS PER ASME Y14.35-2025` is optional; the revision block must follow it regardless.
10. Material, finish, weld symbols (AWS A2.4) and inspection notes: other researcher's scope.

### 16.3 Title-block general tolerances

**These values are this report's suggestion, not values from any standard.** Set the final
numbers from measured capability of our own machines (plasma table, press brake, machine shop,
fit-up and welding), and review them with production. Separate blocks keep a coarse process from
inheriting tight machined tolerances.

| Template | Linear | Angles | Other defaults |
|---|---|---|---|
| Machined parts | X.XX ±.010; X.XXX ±.005 | ±0°30' | Machined faces Ra 125 µin max; holes per Y14.5 position where they mate |
| Plasma-cut plate and sheet (profiles, perforated plate blanks) | X.XX ±.030 to 1/2" thick; ±.060 over 1/2" | ±1° | Cut-edge bevel and dross per company spec; hole sizes for plasma-cut holes in thick plate checked against capability; for metric customers, ISO 9013 range classes can be named instead [I33] |
| Formed sheet metal | X.XX ±.030 on formed dims; flat-cut features as plasma template | Bends ±1° | Inside bend radius and flat pattern "for reference" |
| Weldments and structural fabrications | X.X ±.12; X.XX ±.06 | ±1° | Overall flatness or squareness by note; for metric customers, ISO 13920 classes (welding researcher) [I35] |

Write fabrication dimensions as decimals: Y14.5 calls for decimal dimensioning except standard
commodity sizes [S4]. If shop drawings must stay fractional, state that deviation on the drawing.

### 16.4 Reading and accepting a customer's ISO, DIN or JIS drawing

Check, in this order:

1. **Which system governs.** Look for "ISO 8015", "Tolerancing ISO 8015", "ISO 2768-…", "DIN ISO
   2768-1", "DIN 2769", "ISO 22081", "JIS B 0405-…", "JIS B 0419-…", "JIS B 0024". Any GPS symbol
   with no ASME note means ISO GPS applies [I16].
2. **Projection.** Symbol and layout agree? First angle is common in Europe; JIS is third angle by
   rule [I7] [S: J10] [S8].
3. **Units and decimals.** Millimeters; decimal comma ("12,5").
4. **Independency vs. envelope.** Under ISO (and JIS B 0001:2019) the size tolerance does not
   control form unless Ⓔ, a form tolerance or a general geometrical tolerance does [I16] [S: J10].
   Inspect to the drawing's own rule. If we redraw it in ASME:
   - to keep the customer's meaning, put Ⓘ on sizes that were not under Ⓔ and copy their form
     tolerances; or
   - accept that Rule #1 tightens form, and confirm the customer is content.
   If converting our ASME drawing to ISO for a customer, add Ⓔ where Rule #1 mattered.
5. **General tolerances: the edition.** "ISO 2768-mK": part 2 no longer exists internationally
   [I21]; "ISO 2768-m" on a drawing dated after 2026-11-09 no longer covers distances, radii or
   chamfers [I39]. "DIN 2769" values differ from ISO 2768 [D3]. Ask for a dated reference, or
   agree in writing which table applies.
6. **Symbols to translate.**
   - Concentricity or symmetry symbol: ASME 2018 has neither; use position (coaxial or
     symmetrical relationships) or runout/profile [S3].
   - UZ (ISO unequal profile zone): Ⓤ in ASME, with the outside value [S3].
   - CZ (combined zone): ASME's simultaneous requirement already combines frames to the same
     datums; check the intent [S3].
   - Position applied to a flat surface: ASME uses profile [S3].
   - Ⓔ: ASME default; drop it under Rule #1.
   - Roundness = circularity; TED = basic dimension.
   - Surface texture in µm, rule (16 % or max) per the edition of ISO 1302 / ISO 21920 or JIS B
     0031 the drawing uses [I25] [J6] [S7].
   - Edge symbol per ISO 13715: translate to a worded edge note [I28].
7. **Translating tolerance values.** Convert the *limits*, not the nominal and tolerance
   separately, using 1 in = 25.4 mm exactly; round the converted limits inward so the inch limits
   sit inside the metric limits. No current ISO conversion standard exists (ISO 370 withdrawn
   2000) [I36]; this rule is common practice, not sourced to a standard. Keep the customer's
   metric drawing as the governing document and mark any inch translation "REFERENCE".
8. **Thermal-cut and weldment tolerances.** ISO 9013 or ISO 13920 called on the drawing applies
   only if referenced [I33] [I35]; confirm our plasma capability against the class named.

---

## 17. Recent changes, 2023 to 2026

| Date | Change | What it means for us |
|---|---|---|
| 2023-04 | DIN 2769:2023-04, German general-tolerance values for ISO 22081 [D3] | German customers may cite DIN 2769 instead of ISO 2768 |
| 2023-06 | ISO 13920:2023 replaces 1996 [I35] | Welding researcher |
| 2023 | ASME Y14.47-2023 model organization [A1] | MBD phase only |
| 2024 (R) | Y14.5-2018 reaffirmed 2024; Y14.3, Y14.34, Y14.36 reaffirmed 2024 [A9] [A7] [A14] [A17] | No content change |
| 2024-09 | ISO 9013:2017/Amd 1:2024; DIN EN ISO 9013:2025-04 [I34] [D8] | Check the edition a metric customer cites |
| 2024-10 | ISO 5459:2024 datums, third edition [I14] | New datum modifiers on European drawings |
| 2025-08 | ISO 14405-1:2025, third edition [I17] | New size-specification syntax on European drawings |
| 2025 (R) | Y14.6-2001 reaffirmed 2025; Y14.31-2014 reaffirmed 2025 [A13] [A23] | No content change |
| 2025-10 | ISO 21920-1/-2/-3 marked "to be revised" [I25]–[I27] | Surface rules will change again |
| 2025-12-02 | ASME Y14.49-2025 issued [A11] [A12] | Optional supplement |
| 2026-04-27 | ASME Y14.35-2025 issued [A16] | Update revision practice and templates |
| 2026 (R) | B46.1-2019 reaffirmed 2026 [A18]; ISO 128-1, 5457, 22081, 29845 confirmed 2026 [I1] [I8] [I22] [I11] | No content change |
| 2026-06-30 | ASME Y14.41-2026 issued [A22] | MBD phase only |
| 2026-06-17 | ISO 129-1:2018 marked "to be revised" [I5] | — |
| 2026-09 | DIN 2769 draft 2026-09 [D4] | Watch |
| 2026-11-09 | ISO 2768:2026 replaces ISO 2768-1:1989 [I19] | Read every "ISO 2768" note by drawing date |
| In progress | ISO/DIS 16792 (4th ed.) [I32]; E DIN EN ISO 2768:2025-09 [D13]; ASME Y14.5 revision reported [S1] | Watch |

Corrections to the request's examples: ISO 1101:2017 has no amendment (confirmed 2022) [I12];
ISO 2768-2 was superseded by ISO 22081 in 2021, and ISO 2768-1 has now been superseded by ISO
2768:2026 [I21] [I19].

---

## Not found or not checked

- Line widths and lettering heights in Y14.2 and ISO 128-2: not read.
- Y14.5-2018 wording of Rule #1, §1.5 and the units section: only the table of contents was
  available [A10]; content described from secondary sources [S3] [S4] [S5].
- Y14.41-2026 change summary: preview was cover only [A22].
- ASME edge-condition symbol standard: none found.
- ASME or ISO standard dedicated to sheet-metal flat patterns: none found.
- JIS equivalents of Y14.38, Y14.34 and Y14.35: not checked.
- JIS B 0021:1998 JSA page: under maintenance during this session [J13]; its correspondence to
  ISO/DIS 1101:1996 is from a secondary table [S1].
- DIN EN ISO 5457, 7200, 7573, 13715, 21920 editions: adoptions assumed, editions not checked.

---

## Sources

All read 2026-12-04. Publisher pages and official previews first; secondary sources marked [S].

### ASME

- [A1] ASME Y14 standards hub: https://www.asme.org/codes-standards/y14-standards
- [A2] Y14.100: https://www.asme.org/codes-standards/find-codes-standards/y14-100-engineering-drawing-practices
- [A3] Y14.24: https://www.asme.org/codes-standards/find-codes-standards/y14-24-types-applications-engineering-drawings
- [A4] Y14.1: https://www.asme.org/codes-standards/find-codes-standards/drawing-sheet-size-and-format
- [A5] Y14.1-2012 contents (ASME PDF): https://www.asme.org/getmedia/02bb25fa-760c-43db-8438-9859a1a69c85/y14-1-table-of-contents.pdf
- [A6] Y14.2: https://www.asme.org/codes-standards/find-codes-standards/y14-2-line-conventions-lettering
- [A7] Y14.3: https://www.asme.org/codes-standards/find-codes-standards/y14-3-orthographic-pictorial-views
- [A8] Y14.3-2012 contents (ASME PDF): https://www.asme.org/getmedia/a3d30363-6c69-4129-afcf-21555326cb43/35141.pdf
- [A9] Y14.5: https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing
- [A10] Y14.5-2018 front matter and contents (ASME PDF): https://files.asme.org/Catalog/Codes/PrintBook/35976.pdf
- [A11] Y14.49: https://www.asme.org/codes-standards/find-codes-standards/y1449-y14-49-supplemental-dimensioning-and-tolerancing-specification
- [A12] Y14.49-2025 preview (ASME, via distributor): https://asme.stdlink.com/preview/2026/03/26/8e72dfe027c44e698e7490d1da1ce8b6.pdf
- [A13] Y14.6: https://www.asme.org/codes-standards/find-codes-standards/y14-6-screw-thread-representation
- [A14] Y14.34: https://www.asme.org/codes-standards/find-codes-standards/y14-34-associated-lists
- [A15] Y14.35: https://www.asme.org/codes-standards/find-codes-standards/y14-35-revision-engineering-drawings-associated-documents
- [A16] Y14.35-2025 preview with foreword (ASME, via distributor): https://www.asmedownload.com/goods-img/asme/3095517/preview.pdf
- [A17] Y14.36: https://www.asme.org/codes-standards/find-codes-standards/y14-36-surface-texture-symbols
- [A18] B46.1: https://www.asme.org/codes-standards/find-codes-standards/b46-1-surface-texture
- [A19] B46 committee page: https://cstools.asme.org/csconnect/CommitteePages.cfm?Committee=C30000000
- [A20] Y14.38: https://www.asme.org/codes-standards/find-codes-standards/y14-38-abbreviations-acronyms-use-drawings-related-documents
- [A21] Y14.41: https://www.asme.org/codes-standards/find-codes-standards/y14-41-digital-product-definition-data-practices
- [A22] Y14.41-2026 preview, cover only (ASME, via distributor): https://www.normadoc.com/media/file/ae/bb/e3c8b90bc99256e9e4291923811b.pdf ; contents list seen at https://www.madcad.com/library/ASME-Y14.41-2026/ [S]
- [A23] Y14.31: https://www.asme.org/codes-standards/find-codes-standards/y14-31-undimensioned-drawings
- [A24] B46.1-2019 summary sheet (ASME PDF): https://www.asme.org/getmedia/f22128e5-acad-429d-bc75-0ac4bdffdf44/b46-1.pdf

### ISO (and BSI as a national body)

- [I1] ISO 128-1:2020: https://www.iso.org/standard/65296.html
- [I2] ISO 128-1:2020 official preview: https://cdn.standards.iteh.ai/samples/65296/94d88cd9fbd74672bdc3c842779c1232/ISO-128-1-2020.pdf
- [I3] ISO 128-2:2022: https://www.iso.org/standard/83355.html
- [I4] ISO 128-3:2022: https://www.iso.org/standard/83356.html
- [I5] ISO 129-1:2018: https://www.iso.org/standard/64007.html
- [I6] ISO 5456-2:1996: https://www.iso.org/standard/11502.html
- [I7] ISO 5456-2:1996 official preview: https://cdn.standards.iteh.ai/samples/11502/cef8abb25a204691907a077adf420d24/ISO-5456-2-1996.pdf
- [I8] ISO 5457:1999: https://www.iso.org/standard/29017.html
- [I9] ISO 5457:1999/Amd 1:2010 official preview: https://cdn.standards.iteh.ai/samples/46218/8f3abee2bca6409c8a62ee1e5745901e/ISO-5457-1999-Amd-1-2010.pdf
- [I10] ISO 7200:2004: https://www.iso.org/standard/35446.html
- [I11] ISO 29845:2011: https://www.iso.org/standard/45705.html
- [I12] ISO 1101:2017: https://www.iso.org/standard/66777.html
- [I13] ISO 1101:2017 official preview: https://webstore.ansi.org/preview-pages/ISO/preview_ISO+1101-2017.pdf
- [I14] ISO 5459:2024: https://www.iso.org/standard/87855.html
- [I15] ISO 8015:2011: https://www.iso.org/standard/55979.html
- [I16] ISO 8015:2011 official preview: https://preview.sist.si/sist-preview/55979/fbc0c15d54514a4f815a1aaa6844b520/ISO-8015-2011.pdf
- [I17] ISO 14405-1:2025: https://www.iso.org/standard/14405-1
- [I18] ISO 14405-1:2025 official preview: https://webstore.ansi.org/preview-pages/ISO/preview_ISO+14405-1-2025.pdf
- [I19] ISO 2768:2026: https://www.iso.org/standard/85741.html
- [I20] ISO/FDIS 2768 draft text preview: https://standards.iteh.ai/catalog/standards/iso/0c8e062e-4aa9-48d5-a245-94ade8dfd018/iso-fdis-2768
- [I21] ISO 2768-2:1989 (withdrawn): https://www.iso.org/standard/7749.html
- [I22] ISO 22081:2021: https://www.iso.org/standard/72514.html
- [I23] ISO 22081:2021 official preview: https://webstore.ansi.org/preview-pages/ISO/preview_ISO+22081-2021.pdf
- [I24] ISO 1302:2002 (withdrawn): https://www.iso.org/standard/28089.html
- [I25] ISO 21920-1:2021: https://www.iso.org/standard/72196.html
- [I26] ISO 21920-2:2021: https://www.iso.org/standard/72226.html
- [I27] ISO 21920-3:2021: https://www.iso.org/standard/72228.html
- [I28] ISO 13715:2017: https://www.iso.org/standard/61328.html
- [I29] ISO 6410-1:1993: https://www.iso.org/standard/12750.html
- [I30] ISO 7573:2008: https://www.iso.org/standard/43883.html
- [I31] ISO 16792:2021: https://www.iso.org/fr/standard/73871.html
- [I32] ISO/DIS 16792: https://www.iso.org/standard/83352.html
- [I33] ISO 9013:2017: https://www.iso.org/standard/60321.html
- [I34] ISO 9013:2017/Amd 1:2024: https://www.iso.org/standard/87851.html
- [I35] ISO 13920:2023: https://www.iso.org/standard/86032.html
- [I36] ISO 370:1975 (withdrawn): https://www.iso.org/standard/4346.html
- [I37] ISO/TC 213 catalog: https://www.iso.org/committee/54924/x/catalogue/
- [I38] ISO/TC 10 catalog: https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/committee/04/59/45986/x/catalogue/
- [I39] BSI, BS EN ISO 2768:2026: https://knowledge.bsigroup.com/products/geometrical-product-specifications-gps-dimensional-tolerancing-tolerance-limits-for-general-specification-of-linear-and-angular-sizes
- [I40] BSI, BS EN ISO 5459:2024: https://knowledge.bsigroup.com/products/geometrical-product-specifications-gps-geometrical-tolerancing-datums-and-datum-systems-2
- [I41] BSI, BS EN ISO 13715:2019: https://knowledge.bsigroup.com/products/technical-product-documentation-edges-of-undefined-shape-indication-and-dimensioning

### DIN / DIN Media

- [D1] DIN ISO 2768-1:1991-06: https://www.dinmedia.de/en/standard/din-iso-2768-1/1718351
- [D2] ISO 2768:2026-11 at DIN Media: https://www.dinmedia.de/en/standard/iso-2768/408395688
- [D3] DIN 2769:2023-04: https://www.dinmedia.de/de/norm/din-2769/364625893
- [D4] DIN NA 152-03-02 AA publications: https://www.din.de/de/mitwirken/normenausschuesse/natg/nationale-gremien/72366/wdc-grem:din21:54748206!search-grem-details?masking=true
- [D5] DIN 406-10 (withdrawn): https://www.dinmedia.de/en/standard/din-406-10/1990706
- [D6] DIN EN ISO 129-1:2020-02 (replaced by 2022-02): https://www.dinmedia.de/de/norm/din-en-iso-129-1/314070706
- [D7] DIN ISO/TC 10/WG 19 publications: https://www.din.de/en/getting-involved/standards-committees/natg/international-committees/68242/wdc-grem:din21:134146451!search-grem-details?masking=true
- [D8] DIN EN ISO 9013:2025-04: https://www.dinmedia.de/en/standard/din-en-iso-9013/384716969
- [D9] DIN 6935:2011-10: https://www.dinmedia.de/de/norm/din-6935/144419944
- [D10] DIN 6930-2:2011-10: https://www.dinmedia.de/en/standard/din-6930-2/144419727
- [D11] DIN-Taschenbuch 2/1 preview (DIN 30-10 note): https://api.pageplace.de/preview/DT0400.9783410381556_A50066726/preview-9783410381556_A50066726.pdf
- [D12] ISO/FDIS 2768 at DIN Media: https://www.dinmedia.de/en/draft-standard/iso-fdis-2768/401855076
- [D13] DIN search, E DIN EN ISO 2768:2025-09: https://www.din.de/de/meta/suche/62730!search?query=Allgemeintoleranz

### JIS / JSA

- [J1] JIS B 0001:2019: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0001%3A2019
- [J2] JIS B 0405:1991: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0405%3A1991
- [J3] JIS B 0419:1991: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0419%3A1991
- [J4] JIS B 0420-1:2016: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0420-1%3A2016
- [J5] JIS B 0024:2019: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0024%3A2019
- [J6] JIS B 0031:2003: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0031%3A2003
- [J7] JIS B 0031:2003/Amd 1:2022: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0031%3A2003%2FAMENDMENT+1%3A2022
- [J8] JIS B 0022:1984: https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0022%3A1984
- [J9] JSA JIS revision plan, June 2022: https://webdesk.jsa.or.jp/pdf/jisnintei/kaiseian_202206.pdf
- [J10] [S] JIS B 0001:2019 text, third-party transcription: https://kikakurui.com/b0/B0001-2019-01.html
- [J11] [S] JIS B 0024:2019 text, third-party transcription: https://kikakurui.com/b0/B0024-2019-01.html
- [J12] [S] JIS Z 8310:2010 text, third-party transcription: https://kikakurui.com/z8/Z8310-2010-01.html
- [J13] JIS B 0021:1998 JSA page (under maintenance when read): https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0021%3A1998

### Secondary sources [S]

- [S1] Kezuriba, standards correspondence table (checked by its authors October 2026): https://kezuriba.net/en/standards/
- [S2] kanid.de, ISO 2768 and the 2026 revision (2026-11-19): https://kanid.de/blog/iso-2768-allgemeintoleranzen/
- [S3] Humienny, "Can ISO GPS and ASME Tolerancing Systems Define the Same Functional Requirements?", Applied Sciences 11(17), 8269 (2021), peer reviewed: https://www.mdpi.com/2076-3417/11/17/8269
- [S4] Portland State University ME481 handout, scan of ASME Y14.5-2009 dimensioning rules: http://web.cecs.pdx.edu/~far/ME481/Spring%202024/Dimensioing%20Rules%20From%20Standard.pdf
- [S5] Saola, Rule #1 and ISO 8015 independency: https://saolamfg.com/guides/rule-1-envelope-principle
- [S6] Saola, Y14.5-2018 changes: https://saolamfg.com/guides/asme-y14-5-2018-changes
- [S7] MONOSCOPE, JIS surface roughness (status checked 2026-10-01): https://monoscope-media.com/en/jis-surface-roughness-ra-rz-triangle-symbols/
- [S8] Precimach, first vs third angle projection (2026-09-29): https://precimach.com/first-angle-vs-third-angle-projection.html
- [S9] Eng-Tips forum, quotation of ASME Y14.1 §10.1: https://www.eng-tips.com/threads/request-for-recommended-approaches-for-determining-projection-type-in-engineering-drawings.518366/page-2
- [S10] DGQ, ISO 22081 article (2025-06-10): https://dgq.de/fachbeitraege/aktuelle-allgemeintoleranzen-iso-22081/
- [S11] newji, JIS general notes (2026-10-02): https://newji.ai/procurement-purchasing/writing-general-notes-on-drawings/
- [S12] Tuscheteam, DIN drawing standards (reviewed 2026-11-24): https://tuscheteam.de/technische-zeichnungen-din-normen/
- [S13] Tornincasa, *Technical Drawing for Product Design* (excerpt): https://www.cax.do/t/topic/1104
- [S14] SOLIDWORKS Help, Standards (vendor documentation, 2024 edition): https://help.solidworks.com/2024/english/SolidWorks/acadhelp/c_Standards_AcadHelp.htm
- [S16] GD&T Basics, independency symbol: https://app.gdandtbasics.com/symbol/independency
