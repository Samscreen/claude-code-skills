# Shipping a Windows desktop program

Read this for turning a Python or C# desktop program into one people can install: freezing it,
signing, installers, updates, and the warnings people see when they download it.

The Linux half is `linux-app-shipping`. How it behaves once it runs is `windows-desktop-apps`, PyPI
is `python-packaging`, .NET versions and trimming are `csharp-coding`, and version
numbers `git-workflows`' `releases-and-versions`.

## Rules

1. **Install for one user unless the program needs the whole machine.** Under `%LocalAppData%`
   nobody meets an administrator prompt (fact `ship-peruser`). A service, a driver or a shared PC
   needs Program Files and an administrator.
2. **Ship a folder inside an installer.** One file unpacks itself at every start.
3. **Sign with a key nobody can copy.** Keys have had to live in hardware since June 2023 (fact
   `ship-options`), so a `.pfx` in a CI secret is an old recipe.
4. **Timestamp every signature.** Without one, it dies with the certificate (fact
   `ship-timestamp`), and that's 460 days at most (fact `ship-460`).
5. **Sign from the inside out:** the program's own files, then the installer built from them. A
   file changed after signing is unsigned again, and Defender scans it at each launch
   (fact `wpc-mp-scan`).
6. **Promise no warning-free first release.** No certificate skips SmartScreen now, EV included.
   Keep one publisher identity, which carries reputation from version to version (fact
   `ship-reputation`).
7. **Sign from CI with no stored password,** in a job of its own behind a protected environment.
8. **Decide how it updates before the first release.** A copy with no updater never changes.
9. **Test the downloaded installer on a clean PC,** as a standard user, over the last version.

### Freezing Python

| Tool | Now | Choose it for | Watch for |
|---|---|---|---|
| PyInstaller | 6.22.3 | The default: it finds most packages itself | Its stock launcher draws antivirus alarms |
| Nuitka | 4.4.4 | Compiled code, some speed | Long builds; AGPL with an exception for your program |
| cx_Freeze | 8.8.0 | An MSI from the same tool | Python 3.11 or later |
| Briefcase | 0.4.8 | An MSI by default, and other platforms | CVE-2026-33430: rebuild anything made before 0.3.26 |

Versions are PyPI's on 2026-12-26 (facts `ship-pyinstaller`, `ship-nuitka`, `ship-briefcase-cve`).
PyInstaller can't build for another system: run it on Windows, with the Python and bitness you'll
ship.

Find bundled files from `__file__`, and keep nothing there:

```python
import os
from pathlib import Path

BUNDLED = Path(__file__).resolve().parent / "assets"  # build with --add-data "src/assets:assets"
STATE = Path(os.environ["LOCALAPPDATA"]) / "ExampleCo" / "ExampleApp"
```

Tried on Linux on 2026-12-26, `__file__` pointed into `_internal` in the folder build and into a new
temporary folder on each run of the one-file build, where a saved file was gone the next time. An
empty PySide6 window took 0.17 s to start as a folder and 1.3 s as one file, and killing the
one-file program left 171 MB behind.

A windowed program has no console: `sys.stdout` is `None` (fact `ship-pyi-onefile`), so log to a
file.

### Publishing .NET

| Setting | What you get |
|---|---|
| `--no-self-contained` | Small; runs on the newest runtime patch installed, which must be there first |
| `--self-contained` | Nothing to install first; every runtime fix is yours to ship (fact `ship-scd`) |
| `PublishSingleFile` | One `.exe`, but WPF's native DLLs stay beside it |
| plus `IncludeNativeLibrariesForSelfExtract` | One file, unpacked under `%TEMP%\.net` at start |

An empty Windows Forms app on SDK 11.0.101 came to 1 MB, 125 MB self-contained, and 53 MB as one
compressed file. WPF left six DLLs beside its single file until the last setting. `PublishTrimmed`
and `PublishAot` stop with an error for both (fact `cs-trim-ui`). In one file `Assembly.Location` is
empty: use `AppContext.BaseDirectory` (fact `ship-singlefile`).

### Signing

| Way | Cost | For |
|---|---|---|
| Artifact Signing (was Trusted Signing) | $9.99 a month for 5,000 signatures | Organizations in the listed countries; individuals in the US and Canada |
| OV certificate on a token or cloud HSM | $150 to $500 a year, by Microsoft's own two figures | Everywhere else |
| Microsoft Store, as MSIX | Microsoft signs it | Programs that fit the Store |
| SignPath Foundation | Free | Open source that qualifies |

Facts: `ship-as-countries`, `ship-as-price`, `ship-options`. For organizations, two Microsoft pages
list four regions and the service's quickstart twelve; its FAQ points to the quickstart. The
identity check takes 1 to 30 business days.

From GitHub Actions, sign in with OpenID Connect, as an identity whose only role is `Artifact
Signing Certificate Profile Signer`:

```yaml
jobs:
  sign:
    runs-on: windows-latest # not an Arm runner
    environment: release # a person approves, and the federated credential names it
    permissions:
      id-token: write
      contents: read
    steps:
      # Download the unsigned build into dist first.
      - uses: azure/login@dd104cccd42cbd608de2c6d3d0c5822097a29b4e # v3.1.1
        with:
          client-id: ${{ vars.AZURE_CLIENT_ID }}
          tenant-id: ${{ vars.AZURE_TENANT_ID }}
          subscription-id: ${{ vars.AZURE_SUBSCRIPTION_ID }}
      - uses: azure/artifact-signing-action@c7ab2a863ab5f9a846ddb8265964877ef296ee82 # v2.0.0
        with:
          endpoint: https://eus.codesigning.azure.net/ # your region's, or it's a 403
          signing-account-name: example-account
          certificate-profile-name: example-profile
          files-folder: ${{ github.workspace }}\dist
          files-folder-filter: exe,dll
          files-folder-recurse: true
          file-digest: SHA256
          timestamp-rfc3161: http://timestamp.acs.microsoft.com
          timestamp-digest: SHA256
```

Its certificates last 72 hours (fact `ship-as-72h`), so never leave out the timestamp, or trust one
by thumbprint. `signtool verify /pa /tw /v setup.exe` checks the result, timestamp included.

### Installing and updating

| Tool | Now | Choose it for |
|---|---|---|
| Inno Setup | 7.1.1 | The default for one `setup.exe`; the maker asks businesses to buy a license |
| NSIS | 3.13 | An existing script |
| WiX | 7.0.1 | An MSI for a managed fleet. Over $10,000 revenue owes its fee |
| MSIX | with Windows | Clean removal, package identity, updates from an `.appinstaller` file |
| Velopack | 1.2.161 | Its own updater, per user, for .NET, Python and others |

Versions are each maker's on 2026-12-26 (facts `ship-inno` and `ship-wix-fee`).

- **Inno Setup:** `PrivilegesRequired=lowest` with `DefaultDirName={autopf}\ExampleApp` installs for
  one user. Its default is `admin`. Sign through `SignTool`, because signing the finished file
  leaves its uninstaller unsigned, and Defender can block that (fact `ship-inno-sign`).
- **Every installer** needs a silent mode, for IT and winget, and closes the running program first.
  Uninstalling leaves people's documents.
- **`.appinstaller`:** link to the file, since `ms-appinstaller:` links have been off since December
  2023, and use the 2021 schema: Visual Studio's 2017 one ignores `ShowPrompt` silently (fact
  `ship-appinstaller`).
- **An updater you write** checks the new file's signature and publisher before running it.

### When a warning appears

- **SmartScreen, "unrecognized app":** normal for a new publisher. It fades over weeks and hundreds
  of installs, and there's no form to ask for review (fact `ship-reputation`).
- **Smart App Control:** blocks unknown unsigned code (fact `ship-sac`), with no way to let one
  program through. Sign every `.exe` and `.dll`.
- **Antivirus calls it malware:** rebuild PyInstaller's launcher from source (fact `ship-pyi-av`),
  sign, then report the file to Microsoft as a developer. Never tell people to turn antivirus off.

## Mistakes

- **Buying an EV certificate for instant reputation.** That ended in 2024, though Velopack's signing
  page still promised it on 2026-12-26.
- **Saving settings beside the program.** Lost on every run of a one-file build, and refused under
  Program Files.
- **Running a one-file build as administrator,** against PyInstaller's own warning (fact
  `ship-pyi-onefile`).
- **Shipping self-contained and forgetting it.** Each runtime security fix needs a release of yours.
- **Signing the installer alone.** Smart App Control checks the program inside too.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A signing key can be copied | A `.pfx` in a repository, a CI secret or a share | `BLOCKER` | Revoke it; use a service or token |
| Signed without a timestamp | `signtool verify /pa /tw` warns, or no `/tr` | `BLOCKER` | Timestamp and sign again |
| State kept beside the program | Writes under `sys._MEIPASS`, `__file__` or the install folder | `BLOCKER` | The user's `AppData\Local` |
| Unsigned release | No signature on the `.exe`, `.dll` files or uninstaller | `GAP` | Sign inside out |
| CI signs with a stored password | `AZURE_CLIENT_SECRET`, no `id-token` permission | `DRIFT` | OpenID Connect and one role |
| Old runtime inside | Self-contained, older than the last runtime patch | `DRIFT` | Rebuild |
| No way to update | No updater, `.appinstaller` or fleet deployment | `GAP` | Choose one |
| Never tried on a clean PC | Nobody can say when | `UNVERIFIABLE-HERE` | Rule 9 |

## Why

### A signed installer over a loose `.exe`

- **The reason:** an unsigned download is a stranger every time: each build starts with no history.
- **What others do:** Microsoft recommends Artifact Signing outside its Store, and asks for per-user
  and silent installs (fact `ship-peruser`).
- **What it costs:** about $120 a year, an identity check, and a signing job to look after.
- **When to choose differently:** a tool for colleagues on managed PCs can go out by the fleet's own
  deployment, signed with a certificate those PCs already trust.

### A folder over one file

- **The reason:** it starts several times faster and leaves nothing behind. The person sees one
  installer either way.
- **When to choose differently:** a small portable tool, passed around by hand.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ship-460` | 460 days at most, since 2026-03-01 | [CA/Browser Forum CSC-31](https://cabforum.org/2025/11/17/ballot-csc-31-maximum-validity-reduction/) | "from 39 months to 460 days, effective March 1st, 2026" | 2026-12-26 | 2027-06-26 |
| `ship-options` | Keys in hardware; OV's price, though the MSIX guide says $300 to $500 | [Signing options](https://learn.microsoft.com/windows/apps/package-and-deploy/code-signing-options) | "hardware security module (HSM) or hardware token" and "$150–300/year" and "SignPath Foundation" | 2026-12-26 | 2027-06-26 |
| `ship-timestamp` | Without a timestamp, it expires | [Learn](https://learn.microsoft.com/windows/win32/seccrypto/time-stamping-authenticode-signatures) | "Windows will treat the binary as unsigned" | 2026-12-26 | 2027-12-26 |
| `ship-reputation` | EV skips nothing; it builds with installs and follows the publisher | [SmartScreen](https://learn.microsoft.com/windows/apps/package-and-deploy/smartscreen-reputation) | "EV certificates no longer bypass SmartScreen." and "several weeks and hundreds of clean installs" and "signed using the same publisher identity" and "no need (or mechanism) to manually submit" | 2026-12-26 | 2027-06-26 |
| `ship-sac` | It blocks unknown, unsigned code | [Smart App Control](https://learn.microsoft.com/windows/apps/develop/smart-app-control/overview) | "unknown, unsigned code are blocked by default" | 2026-12-26 | 2027-06-26 |
| `ship-as-countries` | Who can use Artifact Signing | [Quickstart](https://learn.microsoft.com/azure/artifact-signing/quickstart) | "Japan, South Korea, Singapore, Switzerland, Norway, and Israel" and "Individual developers must be located in the United States or Canada" and "from 1 to 30 business days" | 2026-12-26 | 2027-03-26 |
| `ship-as-price` | Basic: $9.99, 5,000 signatures | [Learn](https://learn.microsoft.com/azure/artifact-signing/how-to-change-sku) | "$9.99 per account" and "$0.005 per signature" | 2026-12-26 | 2027-03-26 |
| `ship-as-72h` | Certificates last 72 hours | [Learn](https://learn.microsoft.com/azure/artifact-signing/concept-certificate-management) | "valid for only 72 hours" | 2026-12-26 | 2027-06-26 |
| `ship-peruser` | Per user, and silent | [Windows app best practices](https://learn.microsoft.com/windows/apps/get-started/best-practices) | "Support a per-user install." and "Support silent installation." | 2026-12-26 | 2027-12-26 |
| `ship-pyinstaller` | 6.22.3; GPL, with an exception for your program | [License](https://pyinstaller.org/en/stable/license.html) and [PyPI](https://pypi.org/pypi/pyinstaller/json) | "shipped with whatever license you want" | 2026-12-26 | 2027-03-26 |
| `ship-pyi-onefile` | One file: slower, not for administrators; windowed: no output | [Operating mode](https://pyinstaller.org/en/stable/operating-mode.html) | "a little slower to start up" and "no target for standard output or input" and "Do not give administrator privileges to a one-file executable" | 2026-12-26 | 2027-12-26 |
| `ship-pyi-av` | Building the launcher avoids false alarms | [Bootloader](https://pyinstaller.org/en/stable/bootloader-building.html) | "avoid anti-virus false positives" | 2026-12-26 | 2027-12-26 |
| `ship-nuitka` | AGPL 3 or later, with a runtime exception | [Exception](https://raw.githubusercontent.com/Nuitka/Nuitka/main/LICENSE-RUNTIME.txt) | "allow the creation of closed-source Python applications" | 2026-12-26 | 2027-03-26 |
| `ship-briefcase-cve` | All-users MSI folders others could write to | [CVE record](https://cveawg.mitre.org/api/cve/CVE-2026-33430) | "prior to version 0.3.26" | 2026-12-26 | 2027-12-26 |
| `ship-scd` | Self-contained apps don't pick up runtime patches | [Learn](https://learn.microsoft.com/dotnet/core/deploying/) | "doesn't roll forward to the latest available .NET security patch" | 2026-12-26 | 2027-12-26 |
| `ship-singlefile` | Managed DLLs only | [Learn](https://learn.microsoft.com/dotnet/core/deploying/single-file/overview) | "Only managed DLLs are bundled" and "AppContext.BaseDirectory" | 2026-12-26 | 2027-12-26 |
| `ship-inno` | 7.1.1, 2026-10-28 | [Downloads](https://jrsoftware.org/inno-setup/downloads) | "Inno Setup 7 is the recommended version." | 2026-12-26 | 2027-03-26 |
| `ship-inno-sign` | Why to use `SignTool` | [Help](https://jrsoftware.org/inno-setup/documentation/topic_setup_signtool.htm) | "these copies are not signed by default" | 2026-12-26 | 2027-12-26 |
| `ship-wix-fee` | Who owes WiX 7's fee | [Maintenance fee](https://docs.firegiant.com/wix/osmf/) | "at least US$10,000 in annual gross revenue" | 2026-12-26 | 2027-06-26 |
| `ship-appinstaller` | The web link is off; the 2017 schema drops settings | [Feature status](https://learn.microsoft.com/windows/apps/package-and-deploy/distribution-feature-status) | "disabled by default" and "silently ignored at runtime" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn; its [Smart App Control FAQ](https://support.microsoft.com/en-us/windows/smart-app-control-frequently-asked-questions-285ea03d-fa88-4d56-882e-6698afdb7003) and [submission page](https://www.microsoft.com/en-us/wdsi/filesubmission) | Signing, SmartScreen, .NET, MSIX | CC BY 4.0 for Learn, terms of use for the rest: short quotes |
| [CA/Browser Forum](https://cabforum.org/working-groups/code-signing/requirements/) | Certificate rules | Not stated: a short quote |
| Each freezer's and installer's own pages | Those tools | Each project's own: facts, short quotes |
| [Artifact Signing action](https://github.com/Azure/artifact-signing-action) | The workflow | MIT |
