# Legacy languages

Read this for reading, fixing or judging code in VB6, VBScript, classic ASP, .NET Framework,
Web Forms, batch files, Python 2, old PHP, Perl, AngularJS, old jQuery, COBOL, RPG on IBM i,
Visual FoxPro or ColdFusion: what still has support, and the traps that change a result.

Moving off one of them, in steps, is `architecture`'s `legacy-modernization`. VBA in Office is
`vba-coding`, Windows PowerShell 5.1 is `powershell-scripts`, current PHP, Python, Java and C#
have modules of their own. Delphi, Fortran and classic ASP's support weren't verified: ask the
maker.

## Rules

1. **Name the dialect, the version and the compiler options before reading a line.** The same
   source gives different results under another option (fact `ll-cobol-trunc`).
2. **Say "supported" and "runs" apart.** VB6's runtime still runs on Windows; its IDE lost
   support in 2008 (fact `ll-vb6`). Check the date at the maker's page, never from memory.
3. **Change the least that fixes the fault.** Keep the file's encoding, line endings, column
   layout and style: columns carry meaning in fixed-format COBOL and RPG.
4. **Pin today's behavior with a test before changing it,** wrong results included. The oracle is
   the running program, not the comments.
5. **Check each trap below for the language in hand,** when reading as when translating.
6. **Write nothing new in a language with an end date.** Put the new part beside it, in a
   supported language, behind a file, a table or an API.
7. **Keep what builds it:** the compiler, its license, third-party controls and one machine image
   that has built the shipped version. Source without them can't be fixed.
8. **Out of support means unpatched.** Take it off the internet, limit who reaches it, and write
   down who accepted the risk and until when.

### What still has support

| Language or platform | Status | Fact |
|---|---|---|
| VB6 | IDE unsupported since 2008. Runtime works on supported Windows, 32-bit only | `ll-vb6` |
| VBScript | Being removed: off by default from the 2027 Windows 11 update and Windows Server 2028, then gone | `ll-vbscript` |
| Classic ASP | An optional IIS feature, off by default. Pages in VBScript need VBScript | `ll-asp`, `ll-vbscript` |
| .NET Framework | 4.8 and 4.8.1 have no end date; 4.6.2 ends 2027-01-12; 3.5 SP1 ends 2029-01-09 | `ll-netfx` |
| WMIC in batch files | Gone from Windows 11 24H2 and 25H2; WMI itself stays | `ll-wmic` |
| Python 2 | Ended 2020-01-01, at 2.7.18 | `ll-py2` |
| PHP 7.4, PHP 5.6 | Ended 2022-11-28; ended 2018-12-31 | `ll-php-eol` |
| Perl 5 | Alive: the two newest stable series get fixes | `ll-perl` |
| AngularJS | Ended January 2022 | `ll-angularjs` |
| jQuery | 4.x supported; 3.x gets critical fixes only; 1.x and 2.x nothing | `ll-jquery` |
| COBOL | Alive: IBM Enterprise COBOL 6.5 | `ll-cobol-trunc` |
| RPG on IBM i | Alive. 7.6 and 7.5 are current; 7.4 is on paid extension from 2026-10-01 | `ll-ibmi` |
| Visual FoxPro 9 | Ended 2015-01-13 | `ll-vfp` |
| ColdFusion | 2023 and 2025 have support; 2021 ended 2026-11-10 | `ll-coldfusion` |

### Traps that change a result

| Language | Trap | What to do |
|---|---|---|
| VB6, VBA | `Round`, `CInt` and `CLng` send an exact half to the even digit: `Round(2.5)` is 2 (facts `ll-vb-round`, `ll-vb-cint`). C#'s `Math.Round` does too, but its casts cut the fraction off (facts `cs-round`, `cs-cast`) | Name the mode, and test halves |
| VB6, VBA | `Currency` keeps four decimals of every value stored in it (fact `ll-vb-currency`); C#'s `decimal` keeps more | Round to four places wherever the old code stored one |
| VB6, VBA | `Format` rounds, and its page doesn't say where a half goes | Test it: it needn't match `Round` |
| VB6, VBA | `Integer` is 16 bits and overflows past 32,767 | Port it to a 16-bit type, or prove the range |
| VB6, VBA, VBScript | `Empty` is 0 beside a number and `""` beside a string; `Null` isn't `Empty` (fact `ll-vb-empty`) | Keep the three states apart |
| VB6, VBA, VBScript | After `On Error Resume Next`, a failed line is skipped and the rest runs on (fact `ll-vb-resume`) | Find what the skipped line left unset |
| Python 2 | `1/2` is 0; in Python 3 it's 0.5 (fact `ll-py3`) | `//` where the floor was meant |
| Python 2 | `str` holds bytes, and mixing it with `unicode` fails on the first accent | Decode at the edge |
| PHP before 8 | `0 == "foo"` is true; since PHP 8 it's false (fact `ll-php-compare`) | Compare with `===`, and test each side |
| COBOL | `TRUNC(STD)`, the default, cuts a `BINARY` field to its `PICTURE` digits (fact `ll-cobol-trunc`) | Record the option, and copy the cut |
| COBOL | A result cuts extra decimals unless `ROUNDED` is there (fact `ll-cobol-round`) | Truncate, don't round, in the port |
| COBOL | `REDEFINES` lays two descriptions over the same bytes (fact `ll-cobol-redefines`) | Find the field that says which one applies |
| COBOL files | EBCDIC text and packed decimals: a text transfer ruins the numbers | Transfer in binary, convert per field |
| Batch | `if errorlevel 1` means 1 **or more** (fact `ll-batch-errorlevel`) | Test from the highest down |
| Batch | `%VAR%` inside a `( )` block is read before the block runs | `!VAR!` with `setlocal enabledelayedexpansion` |

A packed decimal (`COMP-3`) holds two digits a byte, with the sign in the last half byte (fact
`ll-cobol-packed`). The `PICTURE` clause, not the data, says where the decimal point goes:

```python
from decimal import Decimal


def unpack_comp3(raw: bytes, scale: int) -> Decimal:
    """Decode one COMP-3 field; `scale` is the number of digits after the V."""
    digits, sign = raw.hex()[:-1], raw.hex()[-1]
    if not digits.isdecimal() or sign not in "cdf":
        raise ValueError(f"not a packed decimal: {raw.hex()}")
    value = Decimal(int(digits)).scaleb(-scale)
    return -value if sign == "d" else value


assert unpack_comp3(b"\x01\x23\x4d", 2) == Decimal("-12.34")
name = b"\xc1\xc4\xc1".decode("cp037")  # EBCDIC, US and Canada: "ADA"
```

EBCDIC has many code pages: ask which one the file uses.

## Mistakes

- **"`Round` is `Round`".** Halves differ between VB, SQL, Excel and COBOL. An invoice a cent
  off can also be `Currency`, a cast, or rounding each line where the other rounds the total.
- **Porting `On Error Resume Next` as an empty `catch`,** or dropping it. Either one changes which
  lines run.
- **Installing VBScript back as the plan.** It buys time until the removal, and an empty
  deprecation log doesn't rule a script out (fact `ll-vbscript`).
- **Inventing syntax.** Assistants know less of RPG, Natural or FoxPro than of Python. Compile
  every line, and ask for the manual page.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Unsupported and reachable | A runtime past its date behind a public address | `BLOCKER` | Isolate now, plan the move (rule 8) |
| Support status not recorded | No version, end date or owner in the docs | `GAP` | A row per runtime, with its source and date checked |
| VBScript in use | `.vbs`, `cscript`, `wscript`, `<%` with VBScript, `vbscript.dll` in scheduled tasks and installers | `DRIFT` | PowerShell or a service, before the 2027 Windows release (fact `ll-vbscript`) |
| WMIC in a script | `wmic` in `.bat`, `.cmd` or a program's process calls | `BLOCKER` on Windows 11 24H2 and later | `Get-CimInstance` (fact `ll-wmic`) |
| .NET Framework at 4.6.2 or older | `TargetFrameworkVersion`, `supportedRuntime` | `DRIFT` | Install 4.8 or later, retarget and test |
| Can't be rebuilt | No compiler, license, control or build steps kept | `BLOCKER` | Rebuild the shipped version once, and keep the image (rule 7) |
| Compiler options unknown | COBOL with no recorded `TRUNC` | `GAP` | Record them from the build job |

## Why

### Dialect and options first

- **The reason:** options change arithmetic, with no error. `TRUNC(STD)` cuts digits where another
  setting keeps them (fact `ll-cobol-trunc`).
- **When to choose differently:** never for a number, a date or a file layout.

### Supported and running are two facts

- **The reason:** old code keeps running long after fixes stop. Microsoft keeps the VB6 runtime
  compatible, fixing only "serious regressions and critical security issues" (fact `ll-vb6`), so
  "it still works" says nothing about the next flaw.
- **When to choose differently:** a machine with no network, or a tool with one user and an export
  that works, can wait. Write the reason down.

### The least change, and today's behavior pinned

- **The reason:** other programs and people depend on results nobody wrote down, wrong ones
  included.
- **What it costs:** ugly code stays ugly, and known bugs stay until somebody decides on them.
- **When to choose differently:** the code is being retired and only one path matters.

### Nothing new in an ended language

- **The reason:** each addition raises the price of the move and shrinks the group who can read it.
- **What it costs:** two languages and an interface.
- **When to choose differently:** COBOL, RPG and Perl have support. Old isn't ended.

## Facts

Dates, defaults and behavior, each named elsewhere in this module by its ID. Checked 2026-12-24.
Lifecycle pages print an end as the next morning in UTC; the dates here are the Pacific day.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ll-vb6` | VB6 IDE unsupported since 2008; runtime 32-bit, limited fixes | [Support statement](https://learn.microsoft.com/previous-versions/visualstudio/visual-basic-6/visual-basic-6-support-policy) | "no longer supported as of April 8, 2008" and "serious regressions and critical security issues for existing applications" | 2026-12-24 | 2027-06-24 |
| `ll-vbscript` | Off by default from 2027 and Server 2028, then removed | [FAQ](https://techcommunity.microsoft.com/blog/windows-itpro-blog/vbscript-deprecation-frequently-asked-questions/4581478) | "planned for release in 2027, and Windows Server 2028" and "completely removed from the next major release after Windows Server 2028" and "rule out a VBScript dependency" | 2026-12-24 | 2027-03-24 |
| `ll-asp` | IIS leaves classic ASP uninstalled | [IIS](https://learn.microsoft.com/iis/application-frameworks/running-classic-asp-applications-on-iis-7-and-iis-8/classic-asp-not-installed-by-default-on-iis) | "the classic version of ASP is not installed by default" | 2026-12-24 | 2027-12-24 |
| `ll-netfx` | .NET Framework 4.6.2 ends 2027-01-12 and 3.5 SP1 2029-01-09; later ones show no end | [Lifecycle](https://learn.microsoft.com/lifecycle/products/microsoft-net-framework) | "1/13/2027" and "1/10/2029" | 2026-12-24 | 2027-01-24 |
| `ll-wmic` | WMIC left Windows 11 24H2 and 25H2 in August 2026 | [WMIC](https://learn.microsoft.com/windows/win32/wmisdk/wmic) | "no longer include the Windows Management Instrumentation Command-line (WMIC) utility" | 2026-12-24 | 2027-06-24 |
| `ll-py2` | Python 2.7 ended 2020-01-01 | [PEP 373](https://peps.python.org/pep-0373/) | "Support officially stopped January 1 2020" | 2026-12-24 | 2027-12-24 |
| `ll-py3` | Python 3's `/` returns a float | [What's new in 3.0](https://docs.python.org/3/whatsnew/3.0.html) | "An expression like 1/2 returns a float." | 2026-12-24 | 2027-12-24 |
| `ll-php-eol` | PHP 7.4 ended 2022-11-28 and 5.6 ended 2018-12-31 | [Unsupported branches](https://www.php.net/eol.php) | "28 Nov 2022" and "31 Dec 2018" | 2026-12-24 | 2027-12-24 |
| `ll-php-compare` | PHP 8 changed number to string comparison | [Migrating to 8.0](https://www.php.net/manual/en/migration80.incompatible.php) | "0 == \"foo\" true false" | 2026-12-24 | 2027-12-24 |
| `ll-perl` | Perl fixes its two newest stable series | [perlpolicy](https://perldoc.perl.org/perlpolicy) | "in the two most recent stable 5.x release series" | 2026-12-24 | 2027-06-24 |
| `ll-angularjs` | AngularJS support ended January 2022 | [AngularJS](https://angularjs.org/) | "officially ended as of January 2022" | 2026-12-24 | 2027-12-24 |
| `ll-jquery` | Only the newest jQuery has full support | [Support](https://jquery.com/support/) | "We support only the latest version of jQuery." and "jQuery 3.x will only receive critical security patches" | 2026-12-24 | 2027-06-24 |
| `ll-ibmi` | IBM i 7.4 went to a paid extension that ends 2029-09-30 | [IBM](https://www.ibm.com/support/pages/release-life-cycle) | "will start on October 1, 2026 and will end on September 30, 2029" | 2026-12-24 | 2027-06-24 |
| `ll-vfp` | Visual FoxPro 9.0 ended 2015-01-13 | [Lifecycle](https://learn.microsoft.com/lifecycle/products/microsoft-visual-foxpro-90) | "1/14/2015" | 2026-12-24 | 2027-12-24 |
| `ll-coldfusion` | ColdFusion 2021 ended 2026-11-10; 2023 core support is to 2028-05-16 | [Adobe](https://helpx.adobe.com/support/programs/eol-matrix.html) | "11/11/2020 11/10/2025 11/10/2026" and "05/17/2023 05/16/2028 05/16/2029" | 2026-12-24 | 2027-06-24 |
| `ll-vb-round` | VBA's `Round` is banker's rounding | [Round](https://learn.microsoft.com/office/vba/language/reference/user-interface-help/round-function) | "commonly referred to as bankers rounding" | 2026-12-24 | 2027-12-24 |
| `ll-vb-cint` | `CInt` and `CLng` round halves to even | [Conversion](https://learn.microsoft.com/office/vba/language/concepts/getting-started/type-conversion-functions) | "always round it to the nearest even number" | 2026-12-24 | 2027-12-24 |
| `ll-vb-currency` | `Currency` has four decimals | [Currency](https://learn.microsoft.com/office/vba/language/reference/user-interface-help/currency-data-type) | "4 digits to the right" | 2026-12-24 | 2027-12-24 |
| `ll-vb-empty` | `Empty` is 0 or `""` by context | [Variant](https://learn.microsoft.com/office/vba/language/reference/user-interface-help/variant-data-type) | "A Variant containing Empty is 0 if it is used in a numeric context" and "Don't confuse Empty with Null." | 2026-12-24 | 2027-12-24 |
| `ll-vb-resume` | `Resume Next` goes on to the next statement | [On Error](https://learn.microsoft.com/office/vba/language/reference/user-interface-help/on-error-statement) | "execution to continue with the statement immediately following" | 2026-12-24 | 2027-12-24 |
| `ll-cobol-trunc` | `TRUNC(STD)` is the default and cuts to `PICTURE` digits | [TRUNC, 6.5](https://www.ibm.com/docs/en/cobol-zos/6.5.0?topic=options-trunc) | "Default is: TRUNC(STD)" and "is truncated to the number of digits in the PICTURE clause" | 2026-12-24 | 2027-12-24 |
| `ll-cobol-round` | No `ROUNDED`, no rounding | [ROUNDED, 6.5](https://www.ibm.com/docs/en/cobol-zos/6.5.0?topic=operations-rounded-phrase) | "truncation occurs unless ROUNDED is specified" | 2026-12-24 | 2027-12-24 |
| `ll-cobol-redefines` | `REDEFINES` shares storage | [REDEFINES, 6.5](https://www.ibm.com/docs/en/cobol-zos/6.5.0?topic=entry-redefines-clause) | "to describe the same computer storage area" | 2026-12-24 | 2027-12-24 |
| `ll-cobol-packed` | How `COMP-3` stores digits and sign | [Numeric data, 6.5](https://www.ibm.com/docs/en/cobol-zos/6.5.0?topic=data-examples-numeric-internal-representation) | "PACKED-DECIMAL PIC S9999 COMP-3 + 1234 01 23 4C - 1234 01 23 4D" | 2026-12-24 | 2027-12-24 |
| `ll-batch-errorlevel` | `if errorlevel` means equal or greater | [if](https://learn.microsoft.com/windows-server/administration/windows-commands/if) | "returned an exit code equal to or greater than number" | 2026-12-24 | 2027-12-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn and Tech Community, linked in Facts | Support dates, VB and batch behavior | CC BY 4.0; Microsoft terms: short quotes |
| IBM Documentation and support pages | COBOL behavior, IBM i dates | IBM terms: short quotes, our own words |
| Python, PHP, Perl, AngularJS and jQuery sites | Support status, changed behavior | PSF; CC BY 3.0 or later; Artistic or GPL; CC BY 4.0; MIT: short quotes |
| Adobe | ColdFusion dates | Adobe terms: dates only |
| This repository's practice | Rules 3, 4, 6 and 7 | Our own words |
