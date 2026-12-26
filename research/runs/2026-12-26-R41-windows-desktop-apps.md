# Verification: R41 Windows desktop apps (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`windows-app-shipping` or `windows-desktop-apps` were checked at their sources the same day, and
each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Signing certificates last at most 460 days since 2026-03-01, from 39 months | verified | CA/Browser Forum ballot CSC-31, and section 6.3.2 of the requirements 3.12.0 |
| Keys must be in hardware since June 2023 | verified | Microsoft's code-signing options page, and the CA/B requirements |
| EV no longer skips SmartScreen, since 2024 | verified | Microsoft's SmartScreen reputation page. The report dates it 2026-05-06; it was updated 2026-08-17 |
| Velopack's docs still promise instant EV reputation | verified, and Velopack is contradicted by Microsoft | docs.velopack.io/packaging/signing |
| Artifact Signing countries: two pages disagree | verified, settled | Quickstart lists the US, Canada, EU, UK and eight more; the options page and MSIX guide list four. The FAQ points to the quickstart. Individuals: US and Canada everywhere |
| Artifact Signing costs $9.99 a month, 5,000 signatures | verified | Learn's change-SKU page. Azure's price page shows no figure to a script |
| Its certificates last 72 hours; the role; OIDC; no Arm runners | verified | Learn's certificate page, the action's README and OIDC guide |
| OV certificate price | verified, sources disagree | $150 to $300 on the options page, $300 to $500 in the MSIX guide. The module gives $150 to $500 |
| Always timestamp | verified | Learn, Authenticode time stamping |
| Smart App Control blocks unknown unsigned code, with no exception for one program | verified | Learn overview; support FAQ read by hand, since it refuses scripts |
| PyInstaller 6.22.3, and its license exception | verified | PyPI and its license page |
| Nuitka is Apache-2.0 | contradicted | Its repository: AGPL-3.0-or-later with a runtime exception |
| Nuitka's current version is 4.4.3 | contradicted | PyPI: 4.4.4, 2026-12-17 |
| Nuitka supports Python 3.4 to 3.15 | contradicted | PyPI classifiers: 3.10 to 3.15. Not used |
| cx_Freeze 8.8.0; Briefcase 0.4.8, MSI by default | verified | PyPI; Briefcase's Windows page |
| CVE-2026-33430, Briefcase's all-users MSI, fixed in 0.3.26 | verified | The CVE record |
| Self-contained builds don't pick up runtime patches; single file bundles managed DLLs only | verified, and tested | Learn; SDK 11.0.101 |
| No trimming or AOT for Windows Forms and WPF | verified, and tested | Learn; errors NETSDK1175 and NETSDK1168 |
| Inno Setup 7.1.1, free to use, businesses asked to buy | verified | jrsoftware.org |
| NSIS 3.13 | verified by hand | nsis.sourceforge.io, which refuses scripts |
| WiX 7.0.1; fee over $10,000 a year; terms to accept | verified | FireGiant's fee page; tags; NuGet |
| Velopack 1.2.161 stable, 1.3.39 prerelease | verified | NuGet |
| `ms-appinstaller:` off since December 2023; the 2017 schema ignores settings | verified | Microsoft's distribution feature status page |
| Windows Forms dark mode final in .NET 10 | verified, and compiled | Learn |
| WPF `ThemeMode` in .NET 11 | verified: still experimental | API page for 11.0; error WPF0001 on SDK 11.0.101 |
| High DPI settings for Windows Forms, manifest and Qt 6 | verified | Learn; doc.qt.io |
| MSIX's private AppData, deleted at uninstall | verified | Learn |
| `Run` key limits, long paths, crash dumps, restart, shutdown times | verified | Learn, one page each |
| Unpackaged notifications need a registration | verified | Learn: `Register()` does it for .NET; it fails silently when elevated |
| Avalonia 12.2.2, PySide6 6.12.1, Qt 6.12 to 2031-09-30 | verified | NuGet, PyPI, doc.qt.io |
| Avalonia's end-of-support date | couldn't be checked | None found; the module says so |
| NSIS's license | couldn't be checked | Its license page refuses scripts. Not used |
| The report's remaining claims | not used | Mostly older versions and secondary pages |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R41 · FORM: research-result v1
Save as: R41-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R41: Building, signing and shipping Windows desktop apps (Python and C#)

The short answer for a small team: sign every release through Microsoft's cloud service, now called Artifact Signing (formerly Trusted Signing), at US$9.99 a month if your country qualifies, or with an OV certificate if it doesn't. Timestamp every signature. Expect SmartScreen warnings on every new app whether you use OV or EV, because neither certificate type skips reputation building any more.\[1\] Publish through the Microsoft Store if you want no warnings at all.

How this run was done: all pages were read on 25 December 2026 (US Eastern). Where a page was opened in full, it carries one short verbatim quote. Where a fact came only from a search-result extract or from a page whose body didn't load, the row says "page not opened; paraphrase" and gives no quote, as the brief requires. Questions 6–9 are only partly covered; see section 9.

## 1. Summary

- **Certificate lifetime.** Publicly trusted code signing certificates issued on or after 1 March 2026 may last at most 460 days (CA/B Forum Code Signing Baseline Requirements, now version 3.12.0, dated 15 December 2026).\[2\] "About 15 months" is right; the binding figure is 460 days.\[2\]\[3\]
- **Key storage.** Private keys must sit on a hardware security module or hardware token, and have had to since June 2023. Cloud HSM services count.\[4\]
- **Microsoft's service.** Trusted Signing is now **Artifact Signing**. It costs US$9.99 a month (Basic: 5,000 signatures) or US$99.99 a month (Premium: 100,000 signatures). Certificates last 72 hours, and Microsoft renews them daily.\[5\]\[6\]
- **Who can use Artifact Signing.** Individuals must be in the US or Canada. The list of eligible countries for organizations is **contested** between two Microsoft pages (see section 9). Identity validation takes "1 to 30 business days" according to the quickstart.\[7\]
- **EV certificates.** EV no longer bypasses SmartScreen, and Microsoft says paying the EV premium for that reason is "no longer justified".\[1\]\[8\]
- **How SmartScreen judges a file.** It uses two signals: publisher (certificate) reputation and file-hash reputation. A new signed file can still warn. Unsigned files start from zero on every release.\[1\] Consumers have no way to submit a file for reputation review.\[8\]
- **Smart App Control (Windows 11).** It blocks unsigned files unless they have positive reputation, and it checks every executable, not just downloads. From 2026, Windows updates let users turn it back on without a clean install; that comes from secondary sources only.\[8\]\[9\]
- **Timestamping.** Use RFC 3161 (`/tr` with `/td SHA256`). A timestamped signature stays valid after the certificate expires. Without a timestamp, the signature becomes invalid at expiry and Windows treats the file as unsigned.\[5\]
- **Python 3.15 support.** PyInstaller has supported it since 6.21.0; the current version is 6.22.3 (12 September 2026). Nuitka declared official support in 4.4 (28 November 2026; PyPI 4.4.3, 12 December 2026). cx_Freeze 8.8.0 (13 December 2026) supports 3.11–3.15. Briefcase added it in 0.4.5; the current version is 0.4.8 (9 December 2026).\[10\]\[11\]\[12\]\[13\]\[14\]\[15\]\[16\]\[17\]
- **Antivirus false positives.** PyInstaller's docs suggest rebuilding the bootloader to avoid false positives.\[18\] Nuitka's docs say free builds may be flagged and that avoidance help is a commercial-plan feature.\[19\]\[20\] No primary source says one-file draws more false positives than one-folder.
- **WiX.** WiX v7 (7.0.1, 26 October 2026) charges a maintenance fee to users of its binary releases who earn at least US$10,000 a year from revenue-generating use. Every build must accept the EULA (`-acceptEula wix7`), or unattended CI builds fail.\[21\]\[22\]\[23\]
- **Inno Setup and NSIS.** Inno Setup 7.1.1 (28 October 2026) is the recommended version; commercial users are asked to buy a licence.\[24\] NSIS 3.13 (27 September 2026) is under the zlib/libpng licence.\[25\]\[26\]
- **App Installer.** The `ms-appinstaller:` web protocol has been off by default since December 2023. Visual Studio still writes the 2017/2 `.appinstaller` schema, which silently ignores `ShowPrompt` and `UpdateBlocksActivation`.\[1\]
- **WinForms dark mode.** `Application.SetColorMode` stopped being experimental in .NET 10 (confirmed).\[27\] A primary source for WPF `ThemeMode` status in .NET 11 was **not found**.
- **Windows App SDK.** The current stable version is 2.7.2 (8 December 2026). The 2.0 line's servicing ends 29 April 2027, so **flag: within 12 months**. 1.8 is out of servicing.\[28\]

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | Keys on certified hardware or cloud; lifetime cut to about 15 months in 2026 | **Confirmed, made precise** | The cap is **460 days** for certificates issued on or after **1 March 2026**; before that it was 39 months. Hardware key storage has been required since **June 2023**. Artifact Signing certificates last only **72 hours**.\[2\]\[4\]\[5\] | cabforum.org requirements v3.12.0; learn.microsoft.com code-signing-options; concept-certificate-management |
| C2 | EV no longer gives instant SmartScreen reputation | **Confirmed** | Microsoft says the change came in 2024; OV and EV now build reputation the same way.\[1\] | smartscreen-reputation; distribution-feature-status\[1\] |
| C3 | "Trusted Signing" is the cheapest route for a small US company, with eligibility limits | **Out of date (name) and incomplete** | It is now **Artifact Signing**: US$9.99 a month Basic, or US$119.88 a year. It is the cheapest *paid* route outside the Store. **Store-distributed MSIX is signed free by Microsoft**, and **SignPath Foundation** offers free signing to qualifying open-source projects. Eligibility limits are confirmed.\[4\]\[29\] | code-signing-options; smartscreen-reputation |
| C4 | PyInstaller one-file draws more AV false positives than one-folder | **Not supported by a primary source; contested in secondary sources** | PyInstaller's own docs blame false positives on the widely shared pre-compiled bootloader, not on one-file mode. Several secondary guides advise one-folder, but one secondary test found the same detection rate for both.\[18\]\[19\]\[30\] | pyinstaller.org bootloader-building (snippet only); secondary: callables.app, synvan.com\[18\]\[30\] |
| C5a | WinForms dark mode stopped being experimental in .NET 10 | **Confirmed** | `Application.SetColorMode(SystemColorMode)` is no longer experimental, and the WFO5001 compiler error no longer guards it. | learn.microsoft.com winforms whats-new net100\[27\] |
| C5b | WPF ThemeMode is still experimental in .NET 11 | **Not confirmed (not found)** | For .NET 9, Microsoft says *setting ThemeMode in code* is experimental and raises WPF0001; setting it in XAML isn't blocked. A secondary source says that was still true in .NET 10. No .NET 11 WPF primary source was found. | learn.microsoft.com wpf whats-new net90 (snippet); secondary: dev.to\[31\]\[32\] |
| C6 | An app without package identity can show notifications only after registering itself | **Not verified this run** | Not covered. See section 9. | — |

Also corrected: AI-assistant skill files in circulation (for example wshaddix/dotnet-skills) still say WinForms dark mode is "targeting finalization in .NET 11". That is wrong; it was finalized in .NET 10.\[27\]\[33\]

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Max code signing certificate validity | 460 days, for certificates issued on or after 2026-03-01 (previously 39 months)\[2\] | https://cabforum.org/working-groups/code-signing/requirements/ | "the validity period MUST NOT exceed 460 days" | Doc v3.12.0, 2026-12-15 |
| F2 | Current CSBR version | 3.12.0 | same | paraphrased, same source | 2026-12-15\[2\] |
| F3 | Key storage rule | HSM or hardware token since June 2023\[4\] | https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options | "requires private keys for OV certificates to be stored on a hardware security module" | Page updated 2026-11-10 |
| F4 | Indicative cost of OV / EV per Microsoft | OV US$150–300 a year; EV US$400+ a year\[4\] | same | paraphrased, same source | 2026-11-10 |
| F5 | Free open-source signing | SignPath Foundation, for qualifying OSS projects\[4\] | same | paraphrased, same source | 2026-11-10 |
| F6 | Store MSIX signing | Free; Microsoft re-signs\[4\] | same | paraphrased, same source | 2026-11-10 |
| F7 | Artifact Signing individual eligibility | US and Canada only\[7\] | https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart | "Individual developers must be located in the United States or Canada." | Page updated 2026-11-20 |
| F8 | Artifact Signing organization eligibility (quickstart) | US, Canada, EU, UK, Australia, New Zealand, Japan, South Korea, Singapore, Switzerland, Norway, Israel\[7\] | same | paraphrased, same source | 2026-11-20 |
| F9 | Identity validation time | 1–30 business days, longer if more documents are needed\[7\] | same | paraphrased, same source | 2026-11-20 |
| F10 | Individual validation precondition | Azure billing account of type Individual; name and address must match a government ID\[7\] | same | paraphrased, same source | 2026-11-20 |
| F11 | Artifact Signing price | From US$9.99 a month\[8\] | https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation | paraphrased (see F13 for this page's quote) | 2026-05-06 |
| F12 | Artifact Signing tiers | Basic US$9.99 a month per account, 5,000 signatures, 1 of each certificate profile type; Premium US$99.99 a month per account, 100,000 signatures, 10 of each type; overage US$0.005 per signature | https://learn.microsoft.com/en-us/azure/artifact-signing/how-to-change-sku | "$0.005 per signature" (supplied by the enrichment step; not opened by the lead researcher) | Page updated 2026-08-03 |
| F13 | EV and SmartScreen | EV no longer bypasses SmartScreen\[8\] | https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation | "EV certificates no longer bypass SmartScreen." | 2026-05-06 |
| F14 | Reputation timeline | No exact threshold; "several weeks and hundreds of clean installs"\[8\] | same | paraphrased, same source | 2026-05-06 |
| F15 | Smart App Control and unsigned files | Blocks unsigned files without positive reputation; checks all executables\[8\] | same | paraphrased, same source | 2026-05-06 |
| F16 | Manual reputation submission | None for consumer endpoints; enterprise admins can submit via the Microsoft Security Intelligence portal\[8\] | same | paraphrased, same source | 2026-05-06 |
| F17 | When EV behavior changed | 2024; no certificate type grants immediate bypass\[1\] | https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/distribution-feature-status | "no certificate type (OV or EV) grants an immediate bypass" | Last reviewed August 2026\[1\] |
| F18 | ms-appinstaller protocol | Disabled by default since App Installer 1.21.3421.0 (2023-12-12) | same | paraphrased, same source | 2026-08\[1\] |
| F19 | .appinstaller schema | Visual Studio emits 2017/2, which ignores ShowPrompt, UpdateBlocksActivation and HoursBetweenUpdateChecks; use the 2021 schema | same | paraphrased, same source | 2026-08\[1\] |
| F20 | Timestamp effect | Timestamped signatures stay valid after expiry; untimestamped ones become invalid\[5\] | https://learn.microsoft.com/windows/win32/seccrypto/time-stamping-authenticode-signatures | "Without a time stamp, the signature becomes invalid when the signing certificate expires" | Page date not shown; read 2026-12-25 |
| F21 | Artifact Signing certificate life | 72 hours, renewed daily; TSA at http://timestamp.acs.microsoft.com \[5\] | https://learn.microsoft.com/azure/artifact-signing/concept-certificate-management | "renewed daily and are valid for only 72 hours" | Page date not shown; read 2026-12-25 |
| F22 | Artifact Signing CAs and CCADB | Scheduled for removal from CCADB; stay on the Windows Platform Trust List\[5\] | same | paraphrased, same source | read 2026-12-25 |
| F23 | PyInstaller current version | 6.22.3, 2026-09-12\[12\] | https://pyinstaller.org/en/stable/CHANGES.html | "6.22.3 (2026-09-12)" | 2026-09-12\[11\] |
| F24 | PyInstaller Python 3.15 | Supported since 6.21.0 (2026-06-13)\[11\] | same | paraphrased, same source | 2026-06-13\[11\] |
| F25 | Nuitka current version | 4.4.3 on PyPI, 2026-12-12; supports Python 3.4–3.15\[16\] | https://pypi.org/project/Nuitka/ | — (page not opened; paraphrase) | 2026-12-12 |
| F26 | Nuitka 3.15 official support | Declared in 4.4 (2026-11-28)\[15\] | https://nuitka.net/posts/nuitka-release-44.html | — (page not opened; paraphrase) | 2026-11-28 |
| F27 | cx_Freeze current version | 8.8.0, 2026-12-13; Python >=3.11, <3.16; dropped 3.10\[13\]\[34\] | https://pypi.org/project/cx-Freeze/ | — (page not opened; paraphrase) | 2026-12-13 |
| F28 | Briefcase current version | 0.4.8, 2026-12-09; 3.15 added in 0.4.5 (2026-09-08); 3.16 added in 0.4.8\[17\] | https://briefcase.beeware.org/en/latest/about/releases/ | — (page not opened; paraphrase) | 2026-12-09\[10\] |
| F29 | Briefcase advisory | CVE-2026-33430 (CVSS 7.3): all-users MSI install folder inherited parent permissions; affected 0.3.0 to before 0.3.26\[17\] | https://cve.bz/cve/CVE-2026-33430 (secondary aggregator of GHSA-r3r2-35v9-v238) | — (page not opened; paraphrase; secondary) | Published 2026-03-26\[35\] |
| F30 | Inno Setup current version | 7.1.1, 2026-10-28; 6.7.4 still offered | https://jrsoftware.org/inno-setup/downloads | "Inno Setup 7 is the recommended version." | 2026-10-28\[24\] |
| F31 | Inno Setup next release | 7.2.0-preview-1 (2026-11-23) adds optional zstd compression | same | paraphrased, same source | 2026-11-23\[24\] |
| F32 | NSIS current version | 3.13, 2026-09-27\[25\] | https://nsis.sourceforge.io/Main_Page | "NSIS 3.13" | 2026-09-27 |
| F33 | NSIS licence | zlib/libpng (compression modules under separate licences)\[26\] | https://nsis.sourceforge.io/Docs/AppendixI.html | — (page not opened; paraphrase) | read 2026-12-25 |
| F34 | WiX current version | 7.0.1, 2026-10-26; 7.0.0 released 2026-04-07 | https://github.com/wixtoolset/wix/releases/tag/v7.0.1 | — (page not opened; paraphrase) | 2026-10-26\[36\]\[37\] |
| F35 | WiX fee | Under OSMF EULA v1.1 (OSMFEULA.txt in the wixtoolset/wix repo, added in wixtoolset/issues #9230, 2026-02-03), the fee applies only to users of the software in revenue-generating activities with annual gross revenue of at least US$10,000; EULA must be accepted from v7 | OSMFEULA.txt, github.com/wixtoolset/wix | — (page opened but body not loaded; paraphrase from search extract) | 2026-02-03 |
| F36 | Velopack current stable | 1.2.161 (NuGet, 2026-09-29); MIT; 1.3.39-g8d2844f prerelease (2026-10-17) | https://www.nuget.org/packages/velopack | — (page not opened; paraphrase) | 2026-09-29\[38\] |
| F37 | winget installer requirement | Must support non-interactive modes; scanned by several antivirus engines\[5\] | https://learn.microsoft.com/windows/package-manager/package/repository | "The installer supports non-interactive modes." | read 2026-12-25 |
| F38 | winget URL policy | InstallerUrl must be the publisher's own release location; download sites not allowed\[5\] | https://learn.microsoft.com/windows/package-manager/package/windows-package-manager-policies | "The InstallerUrl must be the ISV's release location for the Product." | 2021-05-22 |
| F39 | WinForms dark mode | SetColorMode no longer experimental in .NET 10 | https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net100 | "is no longer considered experimental." | 2026-02-10\[27\] |
| F40 | .NET 10 release | November 2025 | same | paraphrased, same source | 2026-02-10\[27\] |
| F41 | Windows App SDK stable | 2.7.2, 2026-12-08 | https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-channels | "2.7.2 Released: 12/08/2026" | 2026-12-07\[28\] |
| F42 | Windows App SDK lifecycle | 2.0 (2026-04-29) servicing ends 2027-04-29; 1.8 servicing ended 2026-09-24; 1.7 ended 2026-03-18 | same | paraphrased, same source | 2026-12-07\[28\] |
| F43 | Windows App SDK OS support | Backward compatible to Windows 10 1809, but supported only on in-support Windows releases | same | paraphrased, same source | 2026-12-07\[28\] |
| F44 | Smart App Control re-enable | 2026 updates (KB5079391 optional, 2026-03-26; KB5083769, 2026-04-14) allow toggling without a clean install\[9\]\[39\] | Secondary: https://www.how2shout.com/how-to/turn-off-smart-app-control-windows-11.html | — (page not opened; secondary) | read 2026-12-25 |

## 4. Findings

### Q1. Code signing today

**CA/Browser Forum rules.** The Code Signing Baseline Requirements are at version 3.12.0 (15 December 2026).\[2\] Ballot CSC-31 set a 460-day maximum validity for certificates issued on or after 1 March 2026; before that the maximum was 39 months.\[2\]\[40\] GlobalSign and DigiCert responded by selling only one-year certificates (secondary: businesswire.com GlobalSign release, 13 January 2026; signmycode.com).\[41\]\[42\] Since June 2023, subscriber private keys must be generated and kept on a hardware crypto module: a USB token, your own HSM, or a CA's cloud HSM (Microsoft code-signing-options, F3).\[4\] Timestamp Authorities have had to keep their root and subordinate keys in offline hardware since 15 April 2025, and since 15 September 2026 every subscriber certificate must carry exactly one reserved policy OID (CSBR revision table, seen in the search extract of the CA/B page).\[2\]

**Microsoft's cloud service.**
- *Name:* Artifact Signing (formerly Trusted Signing).
- *Price:* from US$9.99 a month (Microsoft). Tier detail, from Microsoft Learn's "Change an Artifact Signing account SKU (pricing tier)" page (updated 2026-08-03): Basic US$9.99 a month per account for 5,000 signatures, Premium US$99.99 a month per account for 100,000, overage US$0.005 per signature. A paid Azure subscription is required.
- *Who:* individuals in the US or Canada only. For organizations, the quickstart lists 12 markets while the Windows app pages list four (**contested**, section 9).\[4\]\[7\]
- *Identity checks:* the quickstart says 1–30 business days, while the code-signing-options page says to "plan for a few business days" (**contested**). Validation can be done only in the Azure portal, and the requester needs the Artifact Signing Identity Verifier role.\[4\]\[7\]
- *How it works:* certificates are valid for 72 hours and renewed daily, so **every signature must be timestamped** (use `http://timestamp.acs.microsoft.com`). It does not issue EV certificates; a secondary source notes that EV is still needed to open a Windows Hardware Developer Program account for drivers.\[5\]\[43\]
- *Changing:* Artifact Signing CAs are scheduled for removal from CCADB but stay on the Windows Platform Trust List (F22).\[5\]

**Alternatives.**
- Microsoft Store (MSIX): free, because Microsoft re-signs the package. MSI or EXE submissions to the Store must be signed by you with a certificate chaining to a Trusted Root Program CA.\[4\]
- OV certificate from a CA: Microsoft indicates US$150–300 a year.\[4\] Expect one-year terms plus a token or cloud HSM fee.
- EV certificate: US$400+ a year. No longer recommended for SmartScreen.\[4\]
- SignPath Foundation: free for qualifying open-source projects (Microsoft code-signing-options; check SignPath's eligibility page, which was not opened this run).\[4\]
- Self-signed: for development or for enterprises that deploy their own trusted root only.\[4\]

**Timestamping and expiry.** Use RFC 3161: `signtool sign /fd SHA256 /tr <TSA URL> /td SHA256`. Microsoft describes the legacy `/t` option as weaker.\[5\] A timestamped signature stays verifiable after the certificate expires (unless the certificate or the TSA certificate is revoked). An untimestamped signature becomes invalid at expiry, and Windows then treats the binary as unsigned (F20).\[5\] One exception: Artifact Signing "Public Trust Test" profiles carry the lifetime-signing EKU, so test-signed files stop validating when the certificate expires, timestamp or not (subagent, concept-resources-roles page).\[5\]

**Recommendation.** Use Artifact Signing if you are eligible. Otherwise buy an OV certificate held in a CA cloud HSM, which works from CI. Always timestamp, and keep one signing identity across releases.

### Q2. SmartScreen and antivirus

**How reputation is earned.** SmartScreen weighs publisher reputation (the signing certificate) and file-hash reputation. Even a signed new binary may warn until one of them builds up. Unsigned files start at zero on every release, and reputation transfers between versions only when both were signed with the same publisher identity.\[1\] There is no threshold, and Microsoft gives "several weeks and hundreds of clean installs from a wide audience" only as a guide. Consumers have no way to submit files; enterprise admins may submit through the Microsoft Security Intelligence portal (F14, F16).\[8\]

**Does EV still matter?** Not for SmartScreen; the change came in 2024.\[1\] EV may still matter for procurement or driver programs.\[1\]\[8\]

**Smart App Control.** On Windows 11 it "may supersede" SmartScreen. It blocks unsigned files unless they have positive reputation and checks all executables, not just downloads (F15).\[8\] Microsoft Q&A answers (secondary, AI-generated) say that when the cloud can't classify an app, SAC accepts a valid signature.\[44\] Availability, from secondary sources only: SAC arrived with Windows 11 22H2 on clean installs. 2026 updates (KB5079391, KB5083769) for 24H2 and 25H2 let users turn it on or off from Windows Security without reinstalling. It won't run if optional diagnostic data is off.\[9\]\[45\]\[46\] Microsoft's own SAC FAQ was not opened this run.

**Reporting a false positive.** If Defender flags your file as malware or PUA, submit it at the Microsoft Security Intelligence portal (microsoft.com/wdsi/filesubmission, linked from the SmartScreen page).\[8\]\[47\] winget's validation labels also route Defender hits to false-positive analysis (subagent).\[5\] Never tell users to turn off SmartScreen, Defender or Smart App Control; Microsoft Q&A guidance says the same.\[47\]

**What the packagers' own docs say.** PyInstaller lists "avoid anti-virus false positives" from widely used pre-compiled bootloaders as a reason to build the bootloader yourself (bootloader-building page; snippet only).\[18\]\[19\] The Nuitka user manual says Windows binaries built with default settings may be flagged by some AV vendors, and that support for avoiding this is offered only in Nuitka Commercial, with "no guarantees" (snippet only).\[20\]\[48\] Neither primary source ranks one-file against one-folder.

**Practical advice.** Sign every executable and installer. Don't modify files after signing.\[8\] Add a version resource. Skip UPX.\[30\]\[49\] Rebuild the PyInstaller bootloader in CI. Report false positives to each vendor.\[18\]\[30\]\[50\]\[51\]

### Q3. Turning Python into a Windows program

| | PyInstaller | Nuitka | Briefcase | cx_Freeze |
|---|---|---|---|---|
| Current version | 6.22.3 (2026-09-12)\[12\] | 4.4.3 (2026-12-12)\[16\] | 0.4.8 (2026-12-09)\[17\] | 8.8.0 (2026-12-13)\[10\]\[11\]\[13\] |
| Python 3.15 | Yes, since 6.21.0\[11\] | Official since 4.4; 3.16 experimental\[52\] | Yes, since 0.4.5; 3.16 added in 0.4.8\[17\] | Yes, 3.11–3.15 including free-threaded\[14\] |
| Output | one-folder (default) or one-file | standalone folder or one-file (compiles to C) | MSI installer, with per-user or all-user options since 0.4.5\[17\] | folder; MSI via bdist_msi\[53\]\[54\] |
| Next release | "The Next Release" changelog dated 2026-12-21 (unreleased)\[55\] | 4.5 draft (ctypes direct calls)\[56\] | not found | not found |
| Known advisories | none found this run | none found this run | CVE-2026-33430, fixed 0.3.26\[17\] | none found this run\[57\] |

**Start-up time.** PyInstaller one-file unpacks to a temporary folder on every launch, so it starts slower than one-folder (secondary: pydevtools.com).\[54\] No primary benchmark was found.

**Data files.** In a one-file build the files resolve under the temporary folder, not beside the exe. Not verified from primary docs this run.

**Licences.** PyInstaller is GPL-2.0 with a bootloader exception that allows commercial, closed-source apps; Nuitka is Apache-2.0; Briefcase is BSD-3-Clause; cx_Freeze uses a PSF-style licence. All four of these are **not verified this run**. Nuitka sells a commercial plan (price not found).

**Reproducible builds.** Not verified for the freezers. Inno Setup 6.6.1 added the `notimestamp` flag to help reproducible builds (secondary: Inno Setup announcement on Google Groups).\[58\]

**Recommendation.** For most tools, use PyInstaller one-folder wrapped in an installer, or Briefcase if you want an MSI. Use Nuitka when you need speed or source obscuring. Note that cx_Freeze dropped Python 3.10.\[34\]

### Q4. Installers and updates

| | MSIX + App Installer | WiX | Inno Setup | NSIS | Velopack |
|---|---|---|---|---|---|
| Current version | App Installer: not found | 7.0.1 (2026-10-26) | 7.1.1 (2026-10-28) | 3.13 (2026-09-27)\[25\] | 1.2.161 (2026-09-29)\[24\]\[36\]\[38\] |
| Licence / fee | OS component | MS-RL source; OSMF fee if revenue ≥ US$10,000 | Inno Setup Licence; commercial use asked to buy a licence (price not read) | zlib/libpng | MIT, free\[24\]\[36\]\[59\] |
| Per-user, no admin | Yes (MSIX is per-user by design; not verified this run) | Supported via per-user MSI scope (not verified) | Supported; "non administrative installations" (vendor feature list, secondary extract) | Supported (not verified) | Per-user by design (not verified)\[60\] |
| Auto-update | App Installer `.appinstaller`; use the 2021 schema | No (needs your own updater) | No | No | Yes, delta updates\[1\]\[61\] |
| Signing | Package must be signed | Sign MSI and payload | SignTool integration (not verified) | Sign the output | `vpk` signing options, including Azure Trusted Signing (secondary)\[62\] |

**MSIX caveats.** One-click `ms-appinstaller:` links are off by default (since 2023-12-12), so link to the `.appinstaller` file instead. Several MSIX features are Windows 11-only. Windows 10 mainstream support ended 14 October 2025 (F18, F19; distribution-feature-status).\[1\]

**WiX.** The v7 EULA must be accepted with `wix build -acceptEula wix7` or `wix eula accept wix7`, or CI fails with WIX7015 (secondary: GitHub issue Linuxfabrik #1096).\[22\]\[23\] FireGiant's "What's new" page says WiX v7 continues the annual release cadence first introduced with WiX v4 in 2023.

**winget submission.** The manifest must meet the schema. The installer must run non-interactively (`/S` for NSIS, `/q` for MSI, `/SILENT` or `/VERYSILENT` for Inno, which the client sets automatically). You need a SHA-256 hash from `winget hash`. The InstallerUrl must be the publisher's own release location. The package must install and uninstall for both admins and non-admins, and every submission is scanned by several antivirus engines plus a URL reputation test.\[5\] The policies require no code signing, but Defender hits block a submission.

**Recommendation.** For a small team: Inno Setup or Velopack for apps that update themselves; MSIX through the Store for zero SmartScreen friction; WiX only if you need MSI and accept the OSMF terms.

### Q5. How a .NET desktop app looks right

- **WinForms dark mode.** It is final in .NET 10. Known gaps: Win32 common controls you compose yourself, such as scroll bars, stay light unless you opt in with `ControlStyles.ApplyThemingImplicitly` before `CreateParams` is read (net100 page).\[27\] The .NET 11 WinForms notes (page titled "RC 1", snippet only) list dark-mode fixes to LinkLabel contrast, TabControl, HelpProvider, ToolTip, ProgressBar and ToolStripMenuItem icons, plus a new `Application.SystemVisualSettings` API.\[63\] So .NET 10 still has these rough edges.
- **High DPI.** Not verified this run. See section 9.
- **WPF Fluent theme.** It shipped in .NET 9 for Windows 10, Windows 11 and Windows Server 2019. You enable it either with `ThemeMode` (Light, Dark, System, None) or by merging `Fluent.xaml`. Code access to `ThemeMode` raised WPF0001 in .NET 9; a secondary source says it still did in .NET 10, where Fluent styles were "in progress".\[64\]\[65\]\[66\] Status in .NET 11: not found.
- **WinUI 3 / Windows App SDK.** 2.7.2 stable (8 December 2026). The 2.0 line is serviced until 29 April 2027, and stable major releases come "no more than every six months". The SDK documents unpackaged and packaged-with-external-location deployment, plus app instancing. It is supported only on Windows versions still in support.\[28\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| PyInstaller | Freeze Python | 6.22.3 | 2026-09-12\[12\] | `pip install pyinstaller` | GPL-2.0 + bootloader exception (not verified) | pyinstaller.org CHANGES\[11\] |
| Nuitka | Compile Python | 4.4.3 | 2026-12-12\[16\] | `python -m pip install nuitka` | Apache-2.0 (not verified); paid commercial plan | pypi.org/project/Nuitka |
| cx_Freeze | Freeze Python | 8.8.0 | 2026-12-13\[13\] | `pip install --upgrade cx_Freeze`\[67\] | PSF-style (not verified) | pypi.org/project/cx-Freeze |
| Briefcase | Python app to MSI | 0.4.8 | 2026-12-09\[17\] | `pip install briefcase` | BSD-3 (not verified) | briefcase.beeware.org\[10\] |
| Inno Setup | EXE installer | 7.1.1 | 2026-10-28 | `winget install --id JRSoftware.InnoSetup.7 -e -s winget -i` | Inno Setup Licence; commercial licence requested | jrsoftware.org downloads\[24\] |
| NSIS | EXE installer | 3.13 | 2026-09-27\[25\] | Download from nsis.sourceforge.io | zlib/libpng | nsis.sourceforge.io |
| WiX Toolset | MSI / bundles | 7.0.1 | 2026-10-26 | `wix build -acceptEula wix7 …` (install command not verified) | MS-RL + OSMF EULA fee | GitHub release; docs.firegiant.com\[22\]\[36\] |
| Velopack | Installer + updater | 1.2.161 | 2026-09-29 | `dotnet add package Velopack --version 1.2.161` | MIT, free | nuget.org\[38\] |
| Windows App SDK | WinUI 3 runtime | 2.7.2 | 2026-12-08 | NuGet / installer from Learn downloads | not verified | learn.microsoft.com release-channels\[28\]\[68\] |
| Artifact Signing client tools | SignTool dlib | not found | not found | `winget install -e --id Microsoft.Azure.ArtifactSigningClientTools` (secondary)\[69\] | Microsoft service; US$9.99+ a month | discuss.4d.com (secondary) |
| SignTool | Authenticode signing | not found | not found | Windows SDK\[5\] | Microsoft SDK licence | learn.microsoft.com |

## 6. Changing in the next 12 months

- **Windows App SDK 2.0 line:** end of servicing 2027-04-29. **Flag.** 1.8 is already out of servicing (2026-09-24).\[28\]
- **.NET 9:** support ended 2026-11-10 (secondary: platform.uno). .NET 10 (LTS, November 2025) is supported until November 2028, according to Microsoft Learn's "Releases and support for .NET" (updated 2026-11-13). The .NET support policy table at dotnet.microsoft.com gives 14 November 2028 (search extract only).
- **Artifact Signing:** CAs scheduled for removal from CCADB (date not found); they stay trusted on Windows.\[5\]
- **WiX:** annual major-release cadence (v7 shipped 2026-04-07).\[37\]\[70\] A v8 around April 2027 is an *inference*, not announced.
- **Inno Setup 7.2:** in preview (2026-11-23), adding zstd compression and IDE tools.\[24\]
- **Nuitka 4.5:** in draft. **Python 3.16:** in alpha (3.16.0a2, 2026-11-10, secondary). Briefcase already targets it.\[17\]\[56\]\[71\]
- **CA/B Forum:** no further cut to code signing validity was announced in the sources read. The TLS-certificate lifetime cuts (200 days, then 100, then 47 by 2029) do **not** apply to code signing.\[72\]\[73\]

## 7. Common mistakes (including AI assistants)

1. **Claiming EV gives instant SmartScreen trust.** It hasn't since 2024 (smartscreen-reputation).\[1\]\[8\]
2. **Saying WinForms dark mode is experimental or "finalizing in .NET 11".** It became final in .NET 10 (net100). Third-party agent skills still repeat the old claim.\[27\]\[33\]
3. **Using `ms-appinstaller:` links.** They have been off by default since 2023 (distribution-feature-status).\[1\]
4. **Trusting Visual Studio's `.appinstaller`.** The 2017/2 schema silently ignores `ShowPrompt` and `UpdateBlocksActivation`.\[1\]
5. **Signing without a timestamp, or with the legacy `/t`.** Signatures then die at certificate expiry, and Artifact Signing certificates expire in 72 hours.\[5\]
6. **Modifying files after signing.** This can break the signature (smartscreen-reputation).\[8\]
7. **Changing the signing identity between releases.** That resets publisher reputation.\[1\]\[8\]
8. **Telling users to disable SmartScreen, Defender or Smart App Control.** Never do this; fix the signing and report false positives instead.\[47\]
9. **Running WiX v7 in CI without `-acceptEula wix7`.** The build fails.\[23\]
10. **Calling it "Trusted Signing" and assuming worldwide availability.** It is now Artifact Signing, with country limits.\[4\]\[7\]
11. **Asserting that PyInstaller one-file always causes AV hits.** No primary source says so; the shared bootloader is the documented cause.\[18\]\[19\]
12. **Letting an AI agent create, export or commit release certificates.** Microsoft explicitly warns against this (code-signing-options).\[4\]

## 8. Sources and licenses

Licence status was **not verified** for most sources this run. Brief quotation with attribution (under 15 words, with URL) is used throughout as fair use; adapt code only where the licence is known.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (windows/apps, azure, dotnet, win32, package-manager) | Not verified this run (check the MicrosoftDocs repo LICENSE) | Brief, attributed | Yes | Only after checking the repo's code licence | "Microsoft Learn", title, URL, date |
| CA/Browser Forum CSBR | Not verified | Brief | Yes | n/a | "CA/Browser Forum CSBR v3.12.0" |
| PyInstaller docs | Not verified | Brief | Yes | Not verified | "PyInstaller documentation" |
| Nuitka docs / site | Not verified | Brief | Yes | Not verified | "Nuitka" |
| cx_Freeze, Briefcase docs / PyPI | Not verified | Brief | Yes | Not verified | project name + URL |
| jrsoftware.org (Inno Setup) | Not verified | Brief | Yes | No | "jrsoftware.org" |
| nsis.sourceforge.io | Not verified (software is zlib) | Brief | Yes | Not verified | "NSIS" |
| FireGiant / WiX docs | Not verified | Paraphrase only (body not loaded) | Yes | No | "FireGiant WiX docs" |
| NuGet (Velopack) | Velopack is MIT | n/a | Yes | Velopack code: MIT, keep notice | "Velopack (MIT)"\[38\] |
| Secondary sites (licenseseat, gdgsoft, how2shout, platform.uno, cve.bz, callables, synvan, businesswire, 4d forum, dev.to) | Proprietary / unknown | No | Yes, labelled secondary | No | site name + URL |

## 9. Not found, contested, not covered

**Contested**
- *Artifact Signing organization countries.* The quickstart (updated 2026-11-20) lists 12 markets, including Australia, New Zealand, Japan, South Korea, Singapore, Switzerland, Norway and Israel. The code-signing-options page (2026-11-10) and the MSIX signing guide list only the USA, Canada, the EU and the UK.\[4\]\[7\]\[74\] Treat the quickstart as newer, but confirm in the portal.
- *Identity validation time.* The quickstart says "1 to 30 business days"; code-signing-options says "a few business days".\[4\]\[7\]
- *Organization age.* A Microsoft Q&A answer (secondary, AI-generated) cites the MSIX signing overview as requiring three or more years of verifiable tax history, while the quickstart states no minimum.\[75\] The MSIX overview was not opened.
- *One-file versus one-folder false positives.* Secondary guides disagree, and no primary source ranks them.\[18\]\[30\]\[76\]

**Not found**
- WPF `ThemeMode` status in .NET 11; .NET 11 GA date.
- App Installer current version; Nuitka commercial price; Inno Setup commercial price.
- Microsoft's Smart App Control FAQ (secondary sources only).
- Licences of the documentation sites.

**Not covered** (no budget left after Priority questions)
- Q5: high-DPI settings for WinForms (`ApplicationHighDpiMode`, PerMonitorV2) and WPF.
- Q6: self-contained against framework-dependent, single file, trimming and Native AOT support for WinForms and WPF in .NET 10 and 11.
- Q7: notifications, start-with-Windows and single instance from unpackaged apps. Belief item 6 is unverified.
- Q8: Microsoft guidance on Program Files, ProgramData and AppData for settings, logs, databases and caches.
- Q9: GitHub Actions OIDC signing per vendor. Partial only: Azure login with `id-token: write` plus `azure/artifact-signing-action@v2` (secondary: lauden.dev); Microsoft Learn's Notation tutorial shows the `Azure/login` OIDC pattern.\[77\]\[78\] SignPath, DigiCert, SSL.com and other vendors' own OIDC examples were not read.

## Sources

1. [Current status of Windows app distribution features - Windows apps](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/distribution-feature-status)
2. [Latest Code Signing Baseline Requirements](https://cabforum.org/working-groups/code-signing/requirements/)
3. [Code Signing Certificate Validity Cut to 15 Months](https://sslinsights.com/code-signing-certificate-validity-reduced-460-days/)
4. [Code signing options for Windows app developers - Windows apps](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options)
5. Microsoft Learn
6. [Azure Trusted Signing: pricing, setup and SignTool](https://licenseseat.com/azure-trusted-signing)
7. [Quickstart: Set up Artifact Signing](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart)
8. [SmartScreen reputation for Windows app developers - Windows apps](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)
9. [How to Turn Off Smart App Control in Windows 11 (and Turn It Back On) - H2S Media](https://www.how2shout.com/how-to/turn-off-smart-app-control-windows-11.html)
10. [briefcase PyPI package Security Report](https://www.ox.security/ox-radar/pypi/briefcase/)
11. [Changelog for PyInstaller — PyInstaller 6.22.3 documentation](https://pyinstaller.org/en/stable/CHANGES.html)
12. [pyinstaller changelog and release notes](https://packagetrack.dev/pypi/pyinstaller)
13. [cx-Freeze · PyPI](https://pypi.org/project/cx-Freeze/)
14. [cx\_Freeze 8.8.0 documentation](https://cx-freeze.readthedocs.io/en/stable/)
15. [Nuitka Release 4.4 — Nuitka the Python Compiler](https://nuitka.net/posts/nuitka-release-44.html)
16. [Nuitka · PyPI](https://pypi.org/project/Nuitka/)
17. [Release history - Briefcase](https://briefcase.beeware.org/en/latest/about/releases/)
18. [PyInstaller exe flagged as a virus? Fix the false positive](https://callables.app/blog/pyinstaller-exe-flagged-as-virus)
19. [Building the Bootloader — PyInstaller 6.22.3 documentation](https://pyinstaller.org/en/stable/bootloader-building.html)
20. [Nuitka User Manual — Nuitka the Python Compiler](https://nuitka.net/doc/user-manual.html)
21. [Release WiX Toolset v7.0.1 · wixtoolset/wix · GitHub](https://github.com/wixtoolset/wix/releases/tag/v7.0.1)
22. [Open Source Maintenance Fee](https://docs.firegiant.com/wix/osmf/)
23. [WiX 7: decide between Open Source Maintenance Fee (OSMF) acceptance and staying on WiX 5/6 · Issue #1096 · Linuxfabrik/monitoring-plugins · GitHub](https://github.com/Linuxfabrik/monitoring-plugins/issues/1096)
24. [Inno Setup Downloads](https://jrsoftware.org/inno-setup/downloads)
25. [NSIS Wiki](https://nsis.sourceforge.io/Main_Page)
26. [License](https://nsis.sourceforge.io/Docs/AppendixI.html)
27. [What's new in WinForms for .NET 10 - Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net100?wt.mc_id=DT-MVP-9659)
28. [Windows App SDK release channels - Windows apps](https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-channels)
29. [Code signing certificate cost for Windows and macOS (2026)](https://dawloom.com/blog/code-signing-certificate-cost/)
30. [Python ➝ Exe with Minimal False Positives](https://synvan.com/posts/python-to-exe/)
31. [What's new in WPF for .NET 9 - WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/whats-new/net90)
32. [Controls with Custom Styles Fall Back to the Old Look Under the WPF Fluent Theme - DEV Community](https://dev.to/s-iguchi09/controls-with-custom-styles-fall-back-to-the-old-look-under-the-wpf-fluent-theme-46ah)
33. [dotnet-skills/skills/dotnet-winforms-basics/SKILL.md at master · wshaddix/dotnet-skills · GitHub](https://github.com/wshaddix/dotnet-skills/blob/master/skills/dotnet-winforms-basics/SKILL.md)
34. [cx\_Freeze/CHANGELOG.md at main · marcelotduarte/cx\_Freeze · GitHub](https://github.com/marcelotduarte/cx_Freeze/blob/main/CHANGELOG.md)
35. [CVE-2026-33430 · beeware briefcase · 7.3 high · cve.bz](https://cve.bz/cve/CVE-2026-33430)
36. [Release 7.0.1 · wixshift/WiX · GitHub](https://github.com/wixshift/WiX/releases/tag/7.0.1)
37. [WiX](https://en.wikipedia.org/wiki/WiX)
38. [NuGet Gallery](https://www.nuget.org/packages/velopack)
39. [Smart App Control in Windows 11: Now Reversible After the April 2026 Update - Admin365.Blog](https://admin365.blog/2026/10/11/smart-app-control-in-windows-11-now-reversible-after-the-april-2026-update/)
40. [Understanding the CA/Browser Forum Code Signing Requirements](https://www.encryptionconsulting.com/understanding-the-ca-browser-forum-code-signing-requirements/)
41. [Code Signing Certificate Validity Changes: Effective February, 2026](https://signmycode.com/blog/code-signing-certificate-validity-changes-a-new-era-of-trust-and-automation/)
42. [www.businesswire.com](https://www.businesswire.com/news/home/20260113276054/en)
43. [Azure Artifact Signing Price and Who Can Use It](https://klarseal.com/compare/azure-artifact-signing-vs-ev-code-signing/)
44. [Trusted Signing: validly signed installer blocked by Smart App Control (Error 4551) - new publisher - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/6086348/trusted-signing-validly-signed-installer-blocked-b)
45. [Do I Have to Disable Smart App Control in Windows 11? \<\< Windows Tips :: Gadget Hacks](https://windows.gadgethacks.com/how-to/do-i-have-to-disable-smart-app-control-in-windows-11/)
46. [Windows 11 Smart App Control: Turn It Off Without Reinstalling](https://www.cloudspress.com/microsoft-removes-windows-11-smart-app-controls-reinstall-restriction-but-the-toggle-may-not-be-available-to-everyone/)
47. [Microsoft Defender SmartScreen warning for my unsigned game installer](https://learn.microsoft.com/en-ca/answers/questions/6066402/microsoft-defender-smartscreen-warning-for-my-unsi)
48. [Solutions to the Common Issues — Nuitka the Python Compiler](https://nuitka.net/user-documentation/common-issue-solutions.html)
49. [From PyInstaller to Nuitka: Convert Python to EXE Without False Positives - prodSens.live](https://prodsens.live/2025/12/02/from-pyinstaller-to-nuitka-convert-python-to-exe-without-false-positives/)
50. [pyi-doctor · PyPI](https://pypi.org/project/pyi-doctor/2.2.0/)
51. [How to Fix Antivirus False Positives with PyInstaller Executables](https://www.pythonguis.com/faq/problems-with-antivirus-software-and-pyinstaller/)
52. [Current Release — Nuitka the Python Compiler](https://nuitka.net/changelog/Changelog.html)
53. [Briefcase 0.3.15](https://briefcase.beeware.org/en/v0.3.15/)
54. [PyInstaller](https://pydevtools.com/handbook/reference/pyinstaller/)
55. [Changelog for PyInstaller — PyInstaller 6.22.3 documentation](https://pyinstaller.org/en/latest/CHANGES.html)
56. [Upcoming Release 4.5 — Nuitka the Python Compiler](https://nuitka.net/changelog/Changelog-next.html)
57. [CVE-2026-33430: Briefcase: Windows MSI Installer Privilege Escalation via Insecure…](https://cvefocus.com/cve/CVE-2026-33430)
58. [ANN: Inno Setup 6.6.0 released](https://groups.google.com/g/innosetup/c/XLS5iqCc8Dw/m/Bi1PCv-DAgAJ)
59. [Velopack: how to set up installers and auto updates](https://licenseseat.com/velopack)
60. [Inno Setup Download Free - 6.6.1 - TechSpot](https://www.techspot.com/downloads/493-inno-setup.html)
61. [Velopack: Builds installers and delta updates for Windows, macOS, and Linux desktop apps from a single release workflow. (2026) — Zaira Labs](https://zairalabs.ai/guide/tools/velopack/)
62. [velopack package - github.com/rigsmith/rigsmith/core/ecosystem/velopack - Go Packages](https://pkg.go.dev/github.com/rigsmith/rigsmith/core/ecosystem/velopack)
63. [What's new in WinForms for .NET 11 RC 1 - Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net110)
64. [docs-desktop/dotnet-desktop-guide/wpf/whats-new/net90.md at main · dotnet/docs-desktop · GitHub](https://github.com/dotnet/docs-desktop/blob/main/dotnet-desktop-guide/wpf/whats-new/net90.md)
65. [Dark Mode for WinForms/WPF Apps](https://comcomponent.com/en/blog/windows-app-dark-mode-contrast-theme-guide/)
66. [Github](https://github.com/dotnet/docs-desktop/diffs/3?base_sha=69f9056bd4526acde363f47a7ccb75d25b5941fc&name=627ee63bcf4075bec9c5241e008191e9d640a68a&pull_number=1921&qualified_name=627ee63bcf4075bec9c5241e008191e9d640a68a&sha1=69f9056bd4526acde363f47a7ccb75d25b5941fc&sha2=627ee63bcf4075bec9c5241e008191e9d640a68a&short_path=ea74ada&unchanged=expanded&w=false)
67. [cx\_Freeze](https://marcelotduarte.github.io/cx_Freeze/)
68. [Latest Windows App SDK downloads - Windows apps](https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/downloads)
69. [Windows Application Signing with MS Azure Artifact Signing \$9.99/month - English Community - 4D Forum](https://discuss.4d.com/t/windows-application-signing-with-ms-azure-artifact-signing-9-99-month/38154)
70. [What's new](https://docs.firegiant.com/wix/whatsnew/)
71. [Python (programming language)](<https://en.wikipedia.org/wiki/Python_(programming_language)>)
72. [SSL/TLS Certificate - Lifespan reduction for TLS certificates](https://kb.wisc.edu/sslservercerts/156631)
73. [ssl certificate lifespans shrink](https://infoq.com/news/2025/05/ssl-certificate-lifespans-shrink)
74. [Sign your MSIX package - end-to-end guide - MSIX](https://learn.microsoft.com/en-us/windows/msix/package/sign-msix-package-guide)
75. [Artifact Signing Public Trust eligibility for a newly formed US LLC - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/6075935/artifact-signing-public-trust-eligibility-for-a-ne)
76. [Pyinstaller EXE detected as Virus? (Solutions and Alternatives) - CodersLegacy](https://coderslegacy.com/pyinstaller-exe-detected-as-virus-solutions/)
77. [Verify Container Images in GitHub Workflows with Notation and Artifact Signing - Azure Container Registry](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-tutorial-github-verify-notation-artifact-signing)
78. [Azure Artifact Signing in GitHub Actions: Every Error Between "Approved" and a Signed Release — Tyler Laudenslager](https://lauden.dev/article/azure-artifact-signing-github-actions)
