# Verification: R11b C#, PowerShell and Windows Server follow-up (2026-12-26)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-26. The claims that
reached `active-directory-security`, `windows-server-upgrades`, `powershell-security` or
`csharp-coding` were checked at their sources the same day, and each has a fact row in its module.
The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Clients offer NTLM signing since 2026-11-10; servers require it from May 2027 | verified | KB5135557 |
| NTLM off by default is tied to the next major release | verified as a target, subject to change | Windows IT Pro Blog |
| The LDAP ticket check is KB5130741 | contradicted: that article is about ReFS; it's KB5134907 | KB5126651; KB5134907 |
| The LDAP ticket check has enforcement off by default | contradicted: the setting's default is on. The sentence quoted is about ReFS | KB5134907; KB5126651 |
| Server 2025 requires LDAP signing only for new forests; upgrades keep their settings | verified, with one addition: with no policy set, an upgraded one requires it too | Microsoft Learn |
| Channel binding: *When supported* on new 2025 deployments, *Never* before | verified | Microsoft Learn |
| Strong certificate mapping is enforced, and its registry setting unsupported | verified | KB5014754 |
| dMSA needs Server 2025, and can't replace a gMSA; wait 14 to 28 days | verified | Microsoft Learn |
| The BadSuccessor fix still allows abuse by whoever controls both accounts | verified in Akamai's article; Microsoft's own page couldn't be read | Akamai |
| Defender for Identity rates nine AD CS mistakes | verified; ESC9, ESC10, ESC13, ESC14 and ESC16 aren't on its page | Microsoft Learn |
| Up to four versions at once to Server 2025; never a domain controller in place | verified | Microsoft Learn |
| Paid updates for Server 2016 cost money in Azure too | verified, though a general Microsoft page still says free | Lifecycle FAQ |
| Windows Server 2028 is the next version's name | verified; no date | Windows Server Insiders, 2026-11-17 |
| WinForms dark mode isn't experimental from .NET 10; WPF's `ThemeMode` still is | verified; not added, because no module covers Windows desktop apps yet | Microsoft Learn |
| C# 15 is .NET 11's default | verified | Microsoft Learn |
| PSResourceGet 1.2.0 is current | contradicted: 1.3.1, of 2026-11-10. Microsoft's release notes lag | PowerShell Gallery |
| WinForms high DPI, notifications and Windows' own configuration tool | not checked; the next prompt asks again | - |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R11b · FORM: research-result v1
Save as: R11b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

## 1. Summary

- **The biggest correction:** WinForms dark mode is not experimental. `Application.SetColorMode` stopped being experimental in .NET 10, and WFO5001 no longer applies.\[1\]\[2\] WPF's `ThemeMode` (Fluent) is the API that is still experimental, under WPF0001, and it still is in the .NET 11 API reference.\[3\]
- **New since R11: NTLM signing gets a dated enforcement step.** KB5135557 (10 November 2026, CVE-2026-118737) makes Windows clients offer NTLM signing by default. In **May 2027**, Windows Server 2016 to 2025 will require NTLM signing by default and reject clients that don't offer it. Audit first with NTLM/Operational events 4022 and 4023.\[4\]\[5\]
- **The next LTSC has a name but no date.** Microsoft announced "Windows Server 2028" with vNext preview build 29706 on 17 November 2026. Network NTLM off by default is tied to that release, and no general-availability date has been published.\[6\]\[7\]
- **IAKerb and LocalKDC were still not generally available** as of Microsoft's NTLM FAQ (last modified 19 October 2026), which says "in the coming months".\[7\] General availability in November or December 2026 was not found.
- **LDAP defaults are as we believed, with nuance.** Only new Windows Server 2025 forests and domains require LDAP signing, through the new "LDAP server signing requirements enforcement" policy. Upgrades keep their old settings. Channel binding defaults to "When supported" on new 2025 deployments and "Never" on 2022 and earlier.\[8\]\[9\] No version defaults to "Always".
- **A new LDAP hardening track started in October 2026.** The October 2026 updates check that Kerberos LDAP binds use a ticket for the LDAP SPN, with auditing on and enforcement off by default (KB5126651, which points to KB5130741). It broke some NetApp ONTAP and Azure NetApp Files setups that use LDAP session security "none".\[10\]
- **Strong certificate mapping has no rollback.** Full Enforcement became the default in February 2025, and since the 9 September 2025 updates the `StrongCertificateBindingEnforcement` registry value is unsupported.\[11\] Every certificate logon must be strongly mapped.\[12\]\[13\]\[14\]
- **dMSA needs Windows Server 2025, and BadSuccessor was fixed in August 2025 (CVE-2025-53779), but only partly.**\[15\]\[16\]\[17\] The fix requires a two-way link between the dMSA and the account it supersedes. Anyone who can write both objects can still abuse the feature, so OU CreateChild rights and object write rights remain Tier 0 issues.\[18\]\[19\]
- **Defender for Identity assesses nine ESC classes:** ESC1, ESC2, ESC3, ESC4 (owner and ACL), ESC6, ESC7, ESC8, ESC11 and ESC15. The CA-side checks (ESC6, 7, 8, 11 and 15) need a sensor on the AD CS server.\[20\]\[21\] It does not assess ESC5, ESC9, ESC10, ESC12, ESC13, ESC14 or ESC16.
- **Windows Server 2016 extended support ends on 12 January 2027, 18 days from today.** ESU runs up to three years (to 8 January 2030), is paid even in Azure, needs Software Assurance or a subscription, and is billed through Azure Arc from 13 January 2027.\[22\]\[23\]\[24\] Licences added late are back-billed.\[23\]\[25\]\[26\]
- **Windows Server 2016 can be upgraded in place directly to 2022 or 2025** using installation media. Microsoft says not to upgrade domain controllers in place: promote newly installed 2025 servers, move the FSMO roles, then demote the old DCs.\[26\]
- **PowerShell 7.6 is the current LTS** (GA 18 March 2026, on .NET 10) and ships PSResourceGet. Windows PowerShell 5.1 does not include it and needs it installed from the Gallery. PowerShell 7.4 left support on 10 November 2026.\[27\]\[28\]\[29\]
- **The newest stable PSResourceGet is contested.** The GitHub release list shows v1.3.0 and v1.3.1, while a 1.2.x servicing line (1.2.1 released 15 December, 1.2.2 reported on 18 December) shipped security hardening.\[30\]\[31\]\[32\] Check with `Find-PSResource Microsoft.PowerShell.PSResourceGet` before you pin a version.
- **C# 15 shipped with .NET 11 on 10 November 2026.** Union types and `closed` hierarchies are stable. Only the memory-safety (unsafe) changes remain in preview.\[33\]
- **The current Windows Server 2025 security baseline is v2602** (23 February 2026). The Security Compliance Toolkit page, updated 12 November 2026, still lists 2602 as the newest Windows Server 2025 package.\[34\]\[35\]

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | WinForms dark mode (`Application.SetColorMode`) is still experimental in .NET 10 and 11. | **Wrong** | It has not been experimental since .NET 10, and WFO5001 no longer applies. The API that is still experimental is WPF's `Application.ThemeMode` (WPF0001), including in the `windowsdesktop-11.0` API reference.\[1\]\[2\]\[3\] | https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net100 ; https://learn.microsoft.com/en-us/dotnet/desktop/winforms/compiler-messages/wfo5001 ; https://learn.microsoft.com/en-us/dotnet/api/system.windows.application.thememode?view=windowsdesktop-11.0 |
| C2 | Microsoft hasn't dated the release that turns network NTLM off by default. | **Correct but out of date** | Still no date. The target is now named: the next major release, announced as "Windows Server 2028" on 17 November 2026, with no GA date. Separately, NTLM *signing* has a dated enforcement month, May 2027 (KB5135557), which R11 doesn't have.\[4\]\[6\]\[7\]\[36\] | https://techcommunity.microsoft.com/blog/windows-itpro-blog/retiring-ntlm-frequently-asked-questions/4550522 ; https://techcommunity.microsoft.com/discussions/windowsserverinsiders/announcing-windows-server-vnext-preview-build-29706/4574165 ; https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/11/kb5135557-ntlm-signing-security-improvements |
| C3 | IAKerb and Local KDC haven't shipped in a generally available update. | **Confirmed as of 19 October 2026; later state not found** | The FAQ says both are in Insider preview builds and will be GA for Windows Server 2025 and Windows 11 "in the coming months". A June 2026 Canary preview had IAKerb on by default and LocalKDC off by default (secondary).\[7\]\[37\] Recheck before publishing. | FAQ above; https://4sysops.com/archives/reducing-ntlm-fallback-with-iakerb-and-localkdc-in-windows/ (secondary) |
| C4 | Windows Server 2025 DCs require LDAP signing by default in a new forest, and no version enforces channel binding by default. | **Confirmed, with precision added** | Signing is required on *new deployments* only. Upgrades keep their existing policy, and if no server signing policy exists, 2025 requires signing. Channel binding is "When supported" on new 2025 deployments (clients that support CBT must send a valid one; others are allowed) and "Never" on 2022 and earlier.\[8\]\[9\] No version defaults to "Always". | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing ; https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding |
| C5 | dMSA needs a Windows Server 2025 DC, and BadSuccessor was fixed in August 2025 (CVE-2025-53779). | **Confirmed, with a caveat** | The fix shipped on 12 August 2025 (KB5063878, build 26100.4946).\[38\] It requires a two-way link and does not protect the link attributes. Akamai and SpecterOps showed abuse still works where an attacker can write both objects.\[18\]\[19\]\[38\] | https://www.akamai.com/blog/security-research/badsuccessor-is-dead-analyzing-badsuccessor-patch (secondary); https://computingforgeeks.com/dmsa-windows-server/ (secondary) |
| C6 | Windows Server 2016 leaves extended support on 12 January 2027. | **Confirmed** | ESU Year 1 starts on that date, and ESU can run to 8 January 2030.\[24\]\[26\] | https://learn.microsoft.com/en-us/lifecycle/faq/extended-security-updates |
| C7 | Install-PSResource from PSResourceGet replaces Install-Module, and PowerShellGet 2.2.5 gets security fixes only. | **Partly confirmed** | PSResourceGet is the successor and ships in PowerShell 7.4 and later, including 7.6. It is *not* in 5.1.\[29\]\[39\] PowerShellGet 2.2.5's servicing status was **not re-verified this run**. | https://learn.microsoft.com/en-us/powershell/scripting/whats-new/cmdlet-versions?view=powershell-7.6 ; https://devblogs.microsoft.com/powershell/announcing-powershell-7-6/ |
| C8 | (Implied in R11) Strong certificate mapping can be relaxed with `StrongCertificateBindingEnforcement`. | **Out of date** | The value has been unsupported since the 9 September 2025 updates. Full Enforcement is the only mode.\[11\]\[40\] | https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16 |

## 3. Facts table

Key: **[O]** means I opened and read the page. **[S]** means I read only the search-engine excerpt; the quote is exact as shown there, but I did not open the page. **[A]** means a research subagent read the page this run (it reported Learn page dates as "not found").

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | LDAP signing default, 2025 | Required on new AD deployments | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing | "requires LDAP signing by default for new Active Directory deployments" [S]\[9\] | read 25 Dec 2026 |
| 2 | 2025 enforcement policy | Enabled by default on new deployments | same | "enabled by default on new deployments" [S]\[9\] | read 25 Dec 2026 |
| 3 | Upgrades keep old LDAP policy | Existing settings preserved | same | "the upgrade maintains your current settings to prevent disruption" [S]\[9\] | read 25 Dec 2026 |
| 4 | Channel binding default, 2025 new | When supported | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding | "Defaults to When supported" [O]\[8\] | 2 Oct 2026 |
| 5 | Channel binding default, 2022 and earlier | Never | same | "Set to Never. Domain controllers don't validate Channel Binding Tokens." [O]\[8\] | 2 Oct 2026 |
| 6 | Channel binding registry value | `LdapEnforceChannelBinding` 0/1/2 | same | "registry value: LdapEnforceChannelBinding" [O]\[8\] | 2 Oct 2026 |
| 7 | CBT per-client audit events | 3074/3075 need 2022 Aug-2023 or 2019 Oct-2023 update, diagnostic level 2 | same | "Events 3074 and 3075 require Windows Server 2022 (August 2023 update)" [O]\[8\] | 2 Oct 2026 |
| 8 | Oct 2026 LDAP SPN check | Kerberos LDAP binds must use an LDAP-SPN ticket; audit on, enforce off | https://support.microsoft.com/en-us/servicing/os/windows-10/2026/10/kb5126651-windows-10-1809-security-update | "binds use a Kerberos service ticket issued for the LDAP service principal name" [S]\[10\] | 13 Oct 2026 |
| 9 | Same, enforcement state | Off by default | same | "enforcement controls remain disabled by default" [S]\[10\] | 13 Oct 2026 |
| 10 | NTLM off-by-default target | Next major release | https://techcommunity.microsoft.com/blog/windows-itpro-blog/retiring-ntlm-frequently-asked-questions/4550522 | "Our current target for default disablement is the next major release" [S; the page body did not render when fetched]\[7\] | modified 19 Oct 2026 |
| 11 | IAKerb/LocalKDC GA | Not yet GA ("coming months") | same | "generally available for Windows Server 2025 and Windows 11 in the coming months" [S]\[7\] | modified 19 Oct 2026 |
| 12 | NTLM signing Phase 2 | May 2027, servers require signing | https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/11/kb5135557-ntlm-signing-security-improvements | "Phase 2 (May 2027): Windows servers begin requiring NTLM signing by default." [O]\[36\] | 10 Nov 2026 (updated 20 Nov)\[4\] |
| 13 | NTLM signing audit events | 4023 server, 4022 client (2019 and later, with enhanced auditing) | same | "Event ID: 4023 (server-side) and Event ID: 4022 (client-side)" [O]\[41\] | 10 Nov 2026\[4\] |
| 14 | Next LTSC name | Windows Server 2028, no GA date | https://techcommunity.microsoft.com/discussions/windowsserverinsiders/announcing-windows-server-vnext-preview-build-29706/4574165 | "we are excited to announce branding for our vNext release." [A]\[6\] | 17 Nov 2026 |
| 15 | dMSA platform | Windows Server 2025 only | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-set-up-dmsa | "Setting up a dMSA is currently only available on devices running Windows Server 2025." [S] | read 25 Dec 2026\[42\] |
| 16 | dMSA client policy | Kerberos GPO must be enabled on hosts | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview | "Enable Delegated Managed Service Account logons" [S] | read 25 Dec 2026\[43\] |
| 17 | dMSA migration needs RWDC | Writable DC required | same | "Migration requires access to a Read-Write Domain Controller (RWDC)" [S] | read 25 Dec 2026\[43\] |
| 18 | BadSuccessor fix build (secondary) | 26100.4946, KB5063878 | https://computingforgeeks.com/dmsa-windows-server/ | "26100.4946 from the August 2025 cumulative update KB5063878" [S]\[38\] | read 25 Dec 2026\[38\] |
| 19 | Post-patch behaviour (secondary) | One-way link rejected; mutual link still works | https://www.akamai.com/blog/security-research/badsuccessor-is-dead-analyzing-badsuccessor-patch | "A one-way link from dMSA to the target no longer works." [S]\[18\] | read 25 Dec 2026 |
| 20 | KB5014754 Feb 2025 | Full Enforcement by default | https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16 | "will move to Full Enforcement mode when the February 2025 Windows security update" [S]\[11\] | revised 10 Sep 2025\[14\] |
| 21 | KB5014754 Sep 2025 | Registry override removed | same | "registry key will be unsupported after installing updates for Windows released on September 9, 2025" [S]\[11\] | revised 10 Sep 2025\[13\] |
| 22 | MDI ESC11 | Assessed; needs AD CS sensor | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates | "Enforce encryption for RPC certificate enrollment interface (ESC11)" [O] | 2 Jul 2026 (updated 17 Nov 2026)\[44\] |
| 23 | MDI ESC8 | Assessed; needs AD CS sensor | same | "Edit insecure ADCS certificate enrollment IIS endpoints (ESC8)" [O] | same\[44\] |
| 24 | MDI ESC15 | Assessed (CVE-2024-49019) | same | "Prevent Certificate Enrollment with arbitrary Application Policies (ESC15)" [S] | same\[44\] |
| 25 | MDI sensor rule | CA checks need a sensor on AD CS | same | "available only to customers who have installed a sensor on an AD CS server" [O] | same\[44\] |
| 26 | 2016 to 2025 in place | Supported from media | https://learn.microsoft.com/windows-server/get-started/install-upgrade-migrate | "upgrade directly to Windows Server 2025 from Windows Server 2012 R2 and later" [A]\[26\] | page date not found |
| 27 | Version jump rule | Up to 4 versions (2025), 2 (2022 and earlier) | same | "nonclustered systems can upgrade up to four versions at a time" [A]\[26\] | page date not found |
| 28 | DC in-place upgrade | Don't | https://learn.microsoft.com/windows-server/get-started/upgrade-in-place | "Don't use in-place upgrade for servers that run Active Directory Domain Services (AD DS)." [A]\[26\] | page date not found |
| 29 | DC replacement | New DC preferred | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers | "use a clean OS install to promote new servers to DCs" [A]\[26\] | page date not found |
| 30 | adprep on in-place | Manual | same | "you must run adprep /forestprep and adprep /domainprep manually" [A]\[26\] | page date not found |
| 31 | 2016 ESU in Azure | Paid | https://learn.microsoft.com/en-us/lifecycle/faq/extended-security-updates | "For Windows Server 2016, ESUs are a paid offering in Azure" [A]\[26\] | page date not found\[45\] |
| 32 | ESU prerequisite | Software Assurance (or subscription/SPLA) | same | "Software Assurance is required as a pre-requisite to ESUs" [A]\[26\] | page date not found |
| 33 | ESU term | Up to 3 years | same | "up to three years after the product's End of Extended Support date" [A]\[26\] | page date not found |
| 34 | Arc ESU billing start | 13 Jan 2027 | https://learn.microsoft.com/azure/azure-arc/servers/cloud-native/licensing-cost-management | "billing begins January 13, 2027" [A]\[26\] | page date not found\[46\] |
| 35 | 2016 ESU list price (secondary, contested) | $10.50 Std / $60 DC per 2-core pack per month | https://pcserverandparts.com/news/windows-server-2016-end-of-support-2027-upgrade-guide/ | "$10.50 (Standard) or $60 (Datacenter) per two cores per month" [S]\[23\] | 2 Dec 2026\[23\] |
| 36 | PowerShell 7.6 | LTS on .NET 10 | https://devblogs.microsoft.com/powershell/announcing-powershell-7-6/ | "the next Long Term Support (LTS) release of PowerShell" [S] | GA 18 Mar 2026 (date from secondary)\[47\] |
| 37 | PSResourceGet in 5.1 | Not included (7.4+ only) | https://learn.microsoft.com/en-us/powershell/scripting/whats-new/cmdlet-versions?view=powershell-7.6 | "New versions available from the Gallery" [S] | read 25 Dec 2026\[29\] |
| 38 | PowerShell 7.4 end (secondary quoting Learn) | 10 Nov 2026 | https://powershellisfun.com/2026/03/20/powershell-v7-6-lts-release-and-why-it-matters/ | "PowerShell v7.4.14, is still supported until 10-Nov-2026" [S] | 20 Mar 2026\[27\] |
| 39 | PSResourceGet releases | v1.3.0, v1.3.1 listed | https://github.com/PowerShell/PSResourceGet/releases | "Release of Microsoft.PowerShell.PSResourceGet v1.3.1" [S] | read 25 Dec 2026\[31\] |
| 40 | PSResourceGet 1.2.1 | Security hardening release | https://github.com/PowerShell/PSResourceGet/releases/tag/v1.2.1 | "Sanitize remote package name before install operations" [S] | released 15 Dec (2026)\[30\] |
| 41 | C# 15 feature list | Unions, closed, etc.; memory safety preview | https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15 | "Memory safety (preview feature)" [S] | read 25 Dec 2026\[48\] |
| 42 | .NET 11 GA (secondary) | 10 Nov 2026 | https://www.arccloudstudio.com/blog/csharp-15-whats-new-in-dotnet-11/ | "Microsoft released C# 15 with .NET 11 on November 10, 2026." [S] | read 25 Dec 2026\[33\] |
| 43 | WinForms dark mode | Not experimental since .NET 10 | https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net100 | "API is no longer considered experimental" [S] | read 25 Dec 2026\[1\] |
| 44 | WFO5001 | No longer applies from .NET 10 | https://learn.microsoft.com/en-us/dotnet/desktop/winforms/compiler-messages/wfo5001 | "This compiler error no longer applies starting with .NET 10." [S] | read 25 Dec 2026\[2\] |
| 45 | WinForms .NET 11 visual styles | Opt-in; not final at RC1 | https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net110 | "Rendering behavior for Visual Styles and the associated new APIs isn't final yet" [S] | RC1 text (Sep 2026)\[49\] |
| 46 | WPF ThemeMode | Still experimental (WPF0001) in 11.0 | https://learn.microsoft.com/en-us/dotnet/api/system.windows.application.thememode?view=windowsdesktop-11.0 | "This property is experimental and may be removed in future versions." [S] | read 25 Dec 2026\[3\] |
| 47 | CsWin32 latest (secondary) | 0.3.382 | https://github.com/dotnet/Nerdbank.GitVersioning/pull/1664 | "Update dependency Microsoft.Windows.CsWin32 to 0.3.382" [S] | 19 Dec 2026\[50\] |
| 48 | WS2025 baseline | v2602 | https://techcommunity.microsoft.com/blog/microsoft-security-baselines/security-baseline-for-windows-server-2025-version-2602/4496468 | "February 2026 Revision (v2602) of the security baseline package" [S] | 23 Feb 2026\[34\] |
| 49 | SCT still lists 2602 | Newest WS2025 package | https://www.microsoft.com/en-us/download/details.aspx?id=55319 | "Windows Server 2025 Security Baseline - 2602.zip" [S] | published 12 Nov 2026\[35\] |
| 50 | CIS WS2025 benchmark (secondary, unverified with CIS) | v2.1.1 (stand-alone v2.0.0) | https://thebackroomtech.com/cis-benchmark-vs-microsoft-security-baseline-windows-server-2025/ | "v2.1.1 (Stand-alone v2.0.0)" [S] | late Nov 2026\[51\] |
| 51 | MS16-072, filtered GPOs | Domain Computers (or Authenticated Users) need Read | https://support.microsoft.com/en-us/help/3163622/ms16-072-security-update-for-group-policy-june-14,-2016 | "add the Domain Computers group with read permission" [A]\[52\] | updated 29 Oct 2026 |
| 52 | MS16-072, permission type | Read only, not Apply | https://techcommunity.microsoft.com/blog/askds/deploying-group-policy-security-update-ms16-072--kb3163622/400434 | "add just "Read" permissions and not "Apply Group Policy"" [A]\[53\] | 22 Jun 2016 |

## 4. Findings

### 4.1 LDAP signing and channel binding

**Defaults.**

| DC version and deployment | Server signing | Channel binding | CBT auditing |
|---|---|---|---|
| 2025, new forest or domain | Required, through "Domain controller: LDAP server signing requirements enforcement", which is enabled by default | When supported (1) | On by default |
| 2025, upgraded or added to an existing domain | Existing policy kept. If no server signing policy exists, 2025 requires signing | Existing setting kept (not found stated separately; the Learn text covers "new deployments") | On |
| 2016 to 2022 | Optional (DCs accept signed and unsigned binds) | Never (0) | Enabled by the 2023-03 updates on 2019 and 2022 |

- **Precedence on 2025.** The enforcement policy takes priority over the older "LDAP server signing requirements" policy. Not Configured behaves as Enabled. So `LDAPServerIntegrity` reading 1 does not prove signing is optional on a 2025 DC.\[54\]\[55\] Several secondary guides (computingforgeeks, forestall, insightrecon) describe the enforcement policy's registry value as `LDAPServerEnforceIntegrity`; I did not see that name on a Microsoft page this run.
- **Policies and registry values.**
  - Server signing: "Domain controller: LDAP server signing requirements" (`HKLM\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\LDAPServerIntegrity`; 2 means require). On 2025 there is also the enforcement policy.
  - Client signing: "Network security: LDAP client signing requirements".
  - Channel binding: "Domain controller: LDAP server channel binding token requirements" (`LdapEnforceChannelBinding`: 0 Never, 1 When supported, 2 Always).\[8\]
  - Channel binding applies only to SASL binds over TLS. It does not apply to simple binds or certificate binds.\[8\]

**Events that list clients that would break** (Directory Service log, source `Microsoft-Windows-ActiveDirectory_DomainService`):
- **Channel binding (Learn, opened).**
  - 3040: 24-hour summary of unprotected LDAPS binds while the policy is Never.\[8\]
  - 3041: reminder to enforce.\[8\]
  - 3039: a bind failed CBT validation.\[8\]
  - 3074: a bind *would* fail under enforcement.\[8\]
  - 3075: a CBT-capable client didn't send a CBT; the event logs IP and identity.\[8\]
  - 3039, 3074 and 3075 appear only when the policy is 1 or 2, and they need diagnostic level 2.\[8\]
- **Signing.** Microsoft Learn's "LDAP signing overview" says event 2889 "logs the IP address and identity of each client that attempted an unsigned" or clear-text bind. It is logged once "16 LDAP Interface Events" is set to diagnostic level 2 (Basic).

**Audit first, then enforce, and the way back.**
1. Set channel binding to When supported (1) and raise "16 LDAP Interface Events" diagnostics to 2 on every DC. Collect 2889, 3074 and 3075 for at least one business cycle.
2. Fix or reconfigure each named client: use LDAPS or signing/sealing SASL with Kerberos.
3. Enforce one setting at a time: signing to Require, then channel binding to Always.\[56\]
4. **Way back:** set channel binding back to 1 or 0. For signing, set "LDAP server signing requirements" to None, and on 2025 *also* set the enforcement policy to Disabled, or signing stays required (forestall, secondary).\[57\] Learn's "Configure LDAP signing by using Group Policy" says the LDAPServerIntegrity change "takes effect immediately without a restart", but that sentence sits in its AD LDS section. The enforcement policy's registry name (LDAPServerEnforceIntegrity) still doesn't appear on Learn.

**Enforcement changes shipped in 2025 and 2026.**
- None of the 2025 or 2026 updates change the signing or channel binding *defaults* on existing DCs.\[58\]
- The **October 13, 2026** updates (KB5126651 for 2019; KB5130741 for details) check that Kerberos LDAP binds use a service ticket for the LDAP SPN. Auditing is on and enforcement is off by default. Microsoft names Azure NetApp Files and NetApp ONTAP with LDAP client session security "none" as affected.\[10\] A future enforcement date was **not found**.
- Secondary sources (insightrecon) report that SpecterOps published an NTLM-relay-to-LDAP technique on 23 October 2026 that worked with signing enforced, and say the October 2026 cumulative update closes it.\[59\] I did not confirm this on an MSRC page, so treat it as unverified. Either way, keep DCs current.

### 4.2 NTLM's road to off

- **What has shipped.**
  - Enhanced NTLM auditing (Phase 1) is in Windows 11 24H2 and Windows Server 2025. The NTLM signing audit (events 4022 and 4023) also works on 2019 and later with enhanced auditing (KB5135557).\[4\]\[41\]\[60\]
  - IAKerb and LocalKDC are **not GA** as of the 19 October 2026 FAQ ("coming months"). A June 2026 Canary preview had IAKerb enabled and LocalKDC disabled by default, controlled by `DisableIAKerb` and `DisableLocalKDC` (REG_DWORD) (4sysops, secondary).\[7\]\[37\]
  - The roadmap (Microsoft blog "Advancing Windows security: Disabling NTLM by default"; message centre MC1227478, per secondary nhimg) puts IAKerb, LocalKDC and upgrading hard-coded NTLM calls to Negotiate/Kerberos in H2 2026, for Windows Server 2025 and Windows 11 24H2 and later.\[61\]\[62\] "Kerberos-first Negotiate" GA is **not found**.
- **Next LTSC.** Microsoft named the vNext release "Windows Server 2028" on 17 November 2026, as the next LTSC preview.\[6\] **No GA date** has been published. The preview build expires 15 October 2027, which is not a release date.\[6\] Existing versions (2019, 2022, 2025) keep NTLM working (FAQ).\[7\]
- **New and dated: NTLM signing (KB5135557, CVE-2026-118737).**
  - Phase 1, 10 November 2026: clients offer signing on all non-anonymous connections, and servers accept both signed and unsigned clients.\[4\]\[5\]
  - Phase 2, **May 2027**: servers require signing by default.\[4\]\[5\]
  - The KB applies to Windows Server 2016 through 2025 and to Windows 11 23H2 through 26H2.\[4\]\[63\]
  - Anonymous and guest connections are exempt (secondary).\[41\]\[63\]
  - A known issue was added on 20 November 2026: proxies, SSO products and packaging tools whose NTLM challenge lacks the required AV pairs can fail.\[5\]\[64\]
- **Audit before disabling.**
  - Read Microsoft-Windows-NTLM/Operational on every server: 4022/4023 for signing (check the SIGN flag in Negotiated Flags).\[4\]\[65\]\[66\] Secondary sources list the enhanced audit events 4020 to 4033.
  - KB5135557 includes a PowerShell script that lists unsigned clients.\[64\]
  - Use the "Network security: Restrict NTLM" audit policies before any block policy. These are named only in secondary sources this run.
- **The way back for NTLM signing.**
  - `ServerRequireNtlmSign=1` enforces early, with no reboot (secondary).\[67\]
  - Setting `ClientAllowUnsignedNtlm=1` on a client is a temporary workaround. It strips signing from *every* NTLM connection that machine makes, so treat it as a dated exception, not a fix.\[63\]

### 4.3 Service accounts and AD CS

**gMSA against dMSA.**

| | gMSA | dMSA |
|---|---|---|
| DC requirement | Windows Server 2012 or later DCs and schema; any supported forest qualifies (secondary)\[68\] | At least one writable Windows Server 2025 DC; creation only on 2025 (Learn)\[38\]\[42\] |
| Functional level | 2012 level is the cited requirement (secondary, techdows)\[69\] | **Not found** stated as a functional level requirement on Microsoft pages |
| Hosts | 2012 or later | Hosts need "Enable Delegated Managed Service Account logons" (Kerberos GPO); policy available on Windows 11 24H2 and Windows Server 2025\[15\] |
| Secret | DC computes the password from the KDS root key; authorised hosts retrieve it\[70\] | Randomised secret derived from the machine account, held by the DC; tied to the device identity\[16\]\[43\] |
| Purpose | New services\[68\] | Migrating an existing standard (user) service account without changing the application\[17\]\[68\] |

- **Migrating a standard account to a dMSA** (Learn overview; procedure details are secondary):
  1. Create a KDS root key if none exists.\[15\]
  2. Create the dMSA on a 2025 DC.
  3. Start the migration with `-SupersededAccount` pointing at the old account. This needs a writable DC.\[15\]\[43\]
  4. Let services pick up the dMSA. Learn's dMSA overview says to "Wait at least two ticket lifetimes (equivalent to 14 days)" and recommends four ticket lifetimes (28 days).
  5. Complete the migration, which disables the original account's password.\[43\]
- Unconstrained delegation stops working after migration (secondary citing Learn).\[38\]
- For rollback, Learn's "Setting up delegated Managed Service Accounts" says to "never delete the original service account" in case you need to revert after migration. The page also gives an undo step for a migration started on the wrong account.

**BadSuccessor.**
- Akamai published it on 21 May 2025. Microsoft fixed it on 12 August 2025 as CVE-2025-53779. MSRC, the CNA, scores it CVSS 3.1 7.2 (AV:N/AC:L/PR:H/UI:N/S:U/C:H/I:H/A:H). NVD and the CVE List (as shown by vulnerable.now) list the fix in build 10.0.26100.4946 (KB5063878). The hotpatch KB5064010, build 26100.4851, is also listed (secondary).
- The KDC now refuses a dMSA linked one way. A mutual link, as a real migration produces, still yields the target's keys. SpecterOps (October 2025) and others showed takeover where an attacker controls both objects.\[18\]\[19\]\[71\]
- What to do:
  1. Patch every 2025 DC.\[17\]\[72\]\[73\]
  2. Remove broad CreateChild rights on OUs and GenericWrite/GenericAll on accounts.\[19\]
  3. Audit writes to `msDS-ManagedAccountPrecededByLink`, `msDS-DelegatedMSAState` and `msDS-SupersededManagedAccountLink`.
  4. Treat dMSAs as Tier 0.\[71\]

**ESC1 to ESC16, defensive view.** The ESC names come from community research (SpecterOps "Certified Pre-Owned", 2021; later Certipy and others).\[20\]\[74\] Descriptions below are secondary, except where the MDI column cites Microsoft. A secondary source (SecureW2) notes the list now reaches ESC17.\[74\]

| ESC | Misconfiguration | How it's detected | Remediation | MDI assesses? |
|---|---|---|---|---|
| 1 | Template lets the requester supply the subject/SAN, has an authentication EKU, low-privilege enrolment, no manager approval | Template inventory (certtmpl.msc, certutil) | Turn off "Supply in the request" or require approval; restrict enrolment | Yes (preview per secondary)\[21\] |
| 2 | Template with Any Purpose EKU or no EKU | Template EKU review | Set specific EKUs; restrict enrolment | Yes\[75\] |
| 3 | Enrollment Agent (Certificate Request Agent) template open to broad groups | Template review | Remove the EKU or broad rights; enrolment agent restrictions on the CA | Yes\[76\] |
| 4 | Template owner or ACL gives unprivileged groups write/Full Control | ACL review | Privileged, monitored owner; remove write ACEs | Yes (owner and ACL, two assessments)\[75\]\[76\] |
| 5 | Weak ACLs on other PKI objects in AD (CA computer object, NTAuth, PKI containers) | AD ACL review | Tier 0 ACLs on PKI objects | No |
| 6 | CA flag `EDITF_ATTRIBUTESUBJECTALTNAME2` (user-specified SAN) | `certutil -getreg policy\EditFlags` | Remove the flag | Yes (sensor on CA)\[44\] |
| 7 | CA ACL gives unprivileged users Manage CA or Manage Certificates | CA security tab | Remove those rights from unprivileged groups | Yes (sensor on CA)\[44\] |
| 8 | HTTP enrolment (Web Enrollment/CES) accepts NTLM without HTTPS and EPA | IIS endpoint review | Require HTTPS with EPA, disable NTLM, or remove the role | Yes (sensor on CA)\[44\] |
| 9 | Template sets "no security extension" so no SID is embedded\[74\] | Template flag review | Clear the flag; rely on strong mapping | No |
| 10 | Weak certificate mapping on DCs/Schannel (largely closed by KB5014754 enforcement)\[40\] | DC registry and mapping review | Strong mapping (now mandatory) | No |
| 11 | RPC enrolment without `IF_ENFORCEENCRYPTICERTREQUEST` | CA InterfaceFlags | `certutil -setreg CA\InterfaceFlags +IF_ENFORCEENCRYPTICERTREQUEST`, restart certsvc (Learn) | Yes (sensor on CA)\[44\] |
| 12 | CA private key reachable by non-admins on the CA host (e.g. HSM configuration) | CA host hardening review | Treat the CA as Tier 0; lock down key storage | No |
| 13 | Issuance policy OID linked to an AD group (`msDS-OIDToGroupLink`) on an enrolable template | OID and template review | Remove the link or restrict enrolment | No |
| 14 | Weak or writable explicit mappings (`altSecurityIdentities`) | Attribute ACL and value review | Strong mapping types only; protect the attribute | No |
| 15 | Schema v1 template with "Supply in the request" on a CA without the CVE-2024-49019 fix | Template schema version; patch level | Patch the CA; disable supply-in-request; remove unprivileged enrolment | Yes (Learn, sensor on CA)\[20\]\[44\]\[76\] |
| 16 | CA disables the SID extension for all certificates (`DisableExtensionList` contains 1.3.6.1.4.1.311.25.2) | `certutil -getreg policy\DisableExtensionList` (hard2bit, secondary) | Remove the OID from the list | No\[21\] |

**Strong certificate mapping (KB5014754).**

| Date | Change |
|---|---|
| 10 May 2022 | Compatibility mode, with audit events\[13\]\[14\]\[77\] |
| 11 February 2025 | Full Enforcement becomes the default; you could still go back to Compatibility mode\[11\]\[14\]\[40\] |
| 9 September 2025 | `StrongCertificateBindingEnforcement` is unsupported. Full Enforcement is the only mode (Microsoft corrected the date from 10 to 9 September)\[11\]\[13\]\[40\] |

- Current state: weakly mapped certificates are denied, and there is **no way back** through the registry.\[11\]\[12\]\[40\]\[78\]
- To recover a failing logon, give it a strong mapping: certificates with the SID extension, or strong explicit mappings (X509IssuerSerialNumber, SKI or SHA1 public key).
- Event 39 means a valid certificate could not be strongly mapped; event 41 means the SID doesn't match (secondary).\[14\]

### 4.4 Leaving Windows Server 2016

**ESU.**
- Term: Year 1 runs 12 January 2027 to 11 January 2028; Year 2 to 9 January 2029; Year 3 to 8 January 2030. Covers Critical and Important updates.\[26\]
- Ways to buy:
  - **Azure Arc** (Microsoft's recommended route): enrol in the portal from 3 August 2026, billed monthly from 13 January 2027, no keys needed.\[22\]\[25\]\[26\]\[79\]
  - **Commercial licensing**: Year 1, 2 and 3 SKUs through EA, EAS, SCE, EES or CSP, activated with MAK keys; each year must be bought in order.\[26\]
  - **Azure VMs**: paid. "Free ESUs on Azure aren't available for Windows Server 2016."\[23\]\[26\]\[45\]
- Eligibility: active Software Assurance, subscription licences (including CSP), or SPLA. Arc pCore licensing has a 16-core minimum per server; vCore licensing has an 8-core minimum per VM, billed at the Standard rate.\[24\]\[46\] You can't move from volume licensing to Arc ESU for 2016.\[26\]
- Arc licences provisioned late are back-billed to 12 January 2027. The Visual Studio dev/test and free disaster-recovery benefits are not available for 2016 ESU.\[25\]\[26\] This conflicts with the general FAQ; the Arc page is the more specific one.\[26\]
- **Price: contested or unconfirmed.**
  - The Lifecycle FAQ gives a formula: "Year 1: 100% of full license price annually", with the same for Years 2 and 3.\[26\]\[46\]
  - The Azure Arc pricing page lists "Windows Server 2016 2 Core" rates, but they load by script and did not render for the subagent.\[80\]
  - Several secondary sources quoting that page give **$10.50 (Standard) and $60 (Datacenter) per 2-core pack per month**, about $1,008 a year for a 16-core Standard server.\[23\]\[24\]\[81\]\[82\] One gives hourly rates of $0.007132 and $0.041067 per core, which matches.\[25\]\[45\]
  - One secondary source (aliteq) claims 2016 ESU is free in Azure.\[83\] That is **contradicted** by Microsoft's FAQ.\[26\]\[45\]\[84\]
  - Confirm the price in the Azure pricing calculator before quoting it.
- **Microsoft Learn errors:** the Lifecycle FAQ text says 2016 extended support ends "January 12, 2026" while its own table says 2027.\[26\] The Windows Server "Extended Security Updates overview" page is out of date (free in Azure, 2012 only).\[26\] Don't cite either point.

**In-place upgrade paths.**
- From installation media: 2016 can go to 2019, 2022 or 2025. Windows Server 2025 allows a jump of up to four versions for nonclustered servers; 2022 and earlier allow two.\[26\]
- The Windows Update feature-update route to 2025 is offered only from 2019 and 2022.\[26\]
- Clusters use cluster OS rolling upgrade, one version at a time.\[26\]
- Each upgrade needs its own licence.\[26\]
- Azure VMs: 2016 can upgrade in place to 2025.\[26\]
- A Q&A answer says the RDS role is limited to two versions at a time.\[26\] This is unconfirmed in the docs.

**Domain controllers.**
- Microsoft says don't upgrade DCs in place. Promote freshly installed servers instead: an in-place upgrade doesn't deliver the AD performance and feature improvements in 2025, and you must run `adprep /forestprep` and `/domainprep` by hand. Promoting a new DC runs adprep automatically.\[26\]
- The route:
  1. Promote new 2025 DCs.\[26\]
  2. Move the FSMO roles (`Move-ADDirectoryServerOperationMasterRole`).\[26\]
  3. Demote and remove the 2016 DCs.\[26\]
  4. Raise the functional levels.\[26\]
- Learn says 2019 and later DCs require at least the 2008 forest functional level, and that "No new forest or domain functional levels have been added since Windows Server 2016."\[26\] Learn's own "What's new in Windows Server 2025" contradicts that: "The new functional level maps to the value of DomainLevel 10 and ForestLevel 10". Learn's "AD DS functional levels" page adds that only Windows Server 2025 DCs can run at that level. So the "no new functional levels" line is outdated.
- Learn's "Identifying your functional level upgrade" says: "Existing domains must be at the Windows Server 2016 domain and forest functional levels to promote a Windows Server 2025 domain controller." For 2025 DCs, follow that 2016 requirement rather than the 2008 minimum above.

### 4.5 Installing modules on 5.1 and 7.6

- **PowerShell 7.6:** LTS, GA 18 March 2026, built on .NET 10. It ships updated PSResourceGet, PSReadLine and Microsoft.PowerShell.ThreadJob.\[28\]\[47\] Secondary sources say it shipped with PSResourceGet 1.2.0 and is supported to 10 November 2028 (secondary, vmorecloud; the Microsoft lifecycle page was not opened).\[39\]\[85\] PowerShell 7.4 left support on 10 November 2026.\[27\] The latest 7.6.x patch number was **not found**.
- **PSResourceGet's current version: contested.**
  - The release notes on MicrosoftDocs (ms.date 20 May 2026) listed 1.2.0 as current and 1.3.0-preview1.\[86\]
  - The GitHub releases list (search excerpt) shows v1.3.0-preview1, v1.3.0-rc1, rc2, v1.3.0 and v1.3.1.\[31\]
  - The v1.2.1 release (published 15 December, notes say "Released on : Nov 10, 2026") hardened name sanitisation, XML validation and per-repository credential checks.\[30\] PowerShell.News (18 December 2026) reports 1.2.1 and 1.2.2.\[32\]
  - Release dates for 1.3.x were **not found**.
- **5.1:** PSResourceGet is not included (the cmdlet-versions table lists it for 7.4 and higher only).\[29\] Install it from the Gallery with the built-in PowerShellGet 1.0.0.1/2.x: `Install-Module Microsoft.PowerShell.PSResourceGet -Scope CurrentUser` (Icewolf blog, secondary).\[87\] The same blog reports that uninstalling under 5.1 failed in previews, so remove old copies by deleting the folder.\[87\]\[88\]
- **Not verified this run:**
  - PowerShellGet 2.2.5 servicing status and PowerShellGet 3.x status (3.x was the pre-rename beta of PSResourceGet).
  - Behavioural differences between Install-PSResource and Install-Module: default scope, `-TrustRepository` against `-Force`, NuGet version-range syntax for `-Version`, and `Save-PSResource` for offline hosts. `Save-PSResource` exists in the 7.4+ cmdlet table.\[29\]
  - PowerShell Gallery policy changes since 2025.
  - All of these are listed in section 9 for the next run.

### 4.6 WinForms and WPF on .NET 10 and 11

- **Dark mode.**
  - WinForms: stable since .NET 10, with `Application.SetColorMode(SystemColorMode.System|Dark|Classic)`. `ControlStyles.ApplyThemingImplicitly` lets custom-drawn controls that host Win32 common controls (such as scroll bars) opt in.\[1\] A secondary PR (SoundSwitch) reports that one related getter was still marked `[Experimental("WFO5001")]` in .NET 10.\[89\] That is unconfirmed; check the API page.
  - WPF Fluent: `Application.ThemeMode` and `Window.ThemeMode` are still `[Experimental("WPF0001")]` in the windowsdesktop-11.0 reference ("may be removed in future versions").\[3\] Setting `ThemeMode` in XAML doesn't trigger the diagnostic; code access does.\[90\]
- **What .NET 11 changed in WinForms** (Learn RC1 page; .NET 11 blog feed):
  - Opt-in modern rendering through `Application.SetDefaultVisualStylesMode` and `Control.VisualStylesMode` (`VisualStylesMode.Net11`).\[49\]
  - `Appearance.ToggleSwitch` for CheckBox.\[49\]
  - `ISupportSuspendPainting` and the `SuspendPainting()` disposable scope.\[49\]
  - Reacting to Windows visual and accessibility settings.\[91\]
  - A new `KioskModeManager` component.\[91\]
  - New analyzers that guide Designer use.\[91\]
  - At RC1 Microsoft said visual-styles rendering "isn't final yet".\[49\] Whether the GA page dropped that caveat is **not found**.
- **High DPI** (`ApplicationHighDpiMode`, PerMonitorV2): **not researched this run**.
- **CsWin32:** 0.3.382 (dependency bots, 19 to 21 December 2026, secondary). NuGet showed 0.3.371 dated 10 November 2026 in a cached excerpt. It is MIT-licensed\[50\]\[92\]\[93\] and still 0.x, a prerelease-style version line.
- **Toast notifications from an unpackaged app:** **not researched this run**.

### 4.7 .NET 11 as shipped

- .NET 11 was released on 10 November 2026 (secondary; Wikipedia gives stable 11.0.0 on 10 November 2026). It is STS, supported to November 2028 (secondary). .NET 9 reached end of support on 10 November 2026 (secondary).\[94\]\[95\]
- **C# 15 (Learn, final page):**
  - Collection expression arguments, union types, closed hierarchies, extension indexers, labeled break/continue, and non-virtual static interface members on older runtimes all **shipped**.\[48\]
  - Memory safety is a **preview feature**.\[48\]
  - C# 15 is the default language version for net11.0.\[33\]\[91\]
  - A `union` declaration is a struct (secondary).\[33\] Closed enums were "planned" (blog)\[96\] and are **not** in the shipped list.
- **Breaking-changes list and analyzer rules:** the Learn "Breaking changes in .NET 11" page exists (linked from the GA announcement)\[97\] but I did **not read** it this run. The CA rules added under `AnalysisLevel` latest-Recommended were **not found**.

### 4.8 Baselines and Group Policy

- **Windows Server 2025 security baseline: v2602**, 23 February 2026. It supersedes v2506.\[34\]
  - Changes reported: 12 new settings including NTLM auditing, printer RPC hardening and sudo disabled; "Prevent downloading of enclosures" removed (secondary, Petri and Prajwal Desai).\[98\]\[99\]
  - The Security Compliance Toolkit (published 12 November 2026) still lists "Windows Server 2025 Security Baseline - 2602.zip" alongside LGPO and PolicyAnalyzer.\[35\]
- **OSConfig:** a secondary source lists OSConfig as the delivery for a "Workgroup Member" profile.\[51\] Its current status on the microsoft/osconfig repository was **not researched**.
- **CIS Windows Server 2025 Benchmark:** v2.1.1 (stand-alone v2.0.0), per a secondary comparison dated late November 2026.\[51\] Not verified on cisecurity.org.
- **MS16-072 (KB3163622):**
  - User policy is now retrieved in the computer's security context. Every GPO must grant Read to Authenticated Users, or to Domain Computers when you use security filtering.\[52\]
  - Give Read only, not "Apply Group Policy", so filtering still works.\[100\]\[101\]
  - Audit: `Get-GPPermission -All -Name <GPO>` (cmdlet use not sourced this run) to find GPOs without either group.
  - The way back for a user policy that stopped applying is to add the Read ACE.\[102\]\[103\] Nothing on the client changes.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| Microsoft.PowerShell.PSResourceGet | Module and script install, save and publish | Contested: v1.3.1 (GitHub list) or 1.2.2 (servicing) | 1.2.1 on 15 Dec 2026; others not found | 7.4+: built in; 5.1: `Install-Module Microsoft.PowerShell.PSResourceGet -Scope CurrentUser` | MIT (LICENSE not opened this run) | https://github.com/PowerShell/PSResourceGet/releases |
| PowerShell 7.6 (LTS) | Shell and runtime | 7.6.x (patch not found) | GA 18 Mar 2026 | `winget install Microsoft.PowerShell` (not sourced this run) | MIT (not opened) | https://devblogs.microsoft.com/powershell/announcing-powershell-7-6/ |
| Microsoft.Windows.CsWin32 | P/Invoke source generator | 0.3.382 (secondary) | ~19 Dec 2026 | `dotnet add package Microsoft.Windows.CsWin32 --version 0.3.382` | MIT | https://www.nuget.org/packages/Microsoft.Windows.CsWin32 |
| Security Compliance Toolkit (baseline 2602, LGPO, PolicyAnalyzer) | Baseline import and compare | WS2025 baseline 2602 | 23 Feb 2026 (SCT page 12 Nov 2026) | Download zip; PolicyAnalyzer with `MSFT-WS2025-v2602.PolicyRules` | Microsoft download terms | https://www.microsoft.com/en-us/download/details.aspx?id=55319 |
| KB5135557 audit script | Lists unsigned NTLM clients from 4022/4023 | As published in KB | 10 Nov 2026 | Copy from KB; run on each server | Microsoft Terms of Use | KB5135557 URL above |
| Defender for Identity sensor (AD CS) | ESC posture assessments | Not found | — | Install sensor on AD CS servers | Commercial | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates |

## 6. Changing in the next 12 months

| Date | Change | Flag |
|---|---|---|
| 12 Jan 2027 | Windows Server 2016 extended support ends; ESU Year 1 and Arc billing begin (13 Jan)\[26\] | **Within 12 months (18 days)** |
| May 2027 | NTLM signing required by default on Windows servers (KB5135557 Phase 2)\[36\] | **Breaking; within 12 months** |
| "Coming months" | IAKerb and LocalKDC GA for Windows Server 2025 and Windows 11\[7\] | Date not found |
| Not dated | Enforcement controls for the October 2026 LDAP SPN check (KB5130741) | Watch |
| 15 Oct 2027 | Windows Server 2028 preview build expires (not a GA date)\[6\] | Just outside 12 months |
| Not dated | Network NTLM off by default in Windows Server 2028\[104\] | Planned |
| 10 Nov 2026 (passed) | PowerShell 7.4 and .NET 9 reached end of support | Already past |
| Unknown | Further WinForms visual-styles changes; WPF ThemeMode may change or be removed | Watch |

Releases due within 6 months that were found: none dated. PSResourceGet servicing and monthly .NET 11 and 10 patches continue.

## 7. Common mistakes, including those AI coding assistants make

1. **Saying WinForms dark mode is experimental or "targeting .NET 11"** (e.g. wshaddix/dotnet-skills `dotnet-winforms-basics`: "experimental in .NET 9 and targeting finalization in .NET 11"). Learn says it has been stable since .NET 10.\[1\]\[105\]
2. **Mixing up WinForms and WPF:** suppressing WFO5001 on .NET 10+, or forgetting WPF0001 for `ThemeMode` in code.
3. **Assuming a 2025 DC requires signing after an in-place upgrade or join.** Only new deployments do (Learn).\[9\]
4. **Reading `LDAPServerIntegrity=1` on a 2025 DC as "signing optional"** while the enforcement policy is Not Configured, which acts as Enabled.\[54\]
5. **Setting `LdapEnforceChannelBinding=2` before collecting 3074/3075** at diagnostic level 2 (Learn).\[8\]
6. **Using `ClientAllowUnsignedNtlm=1` as a permanent fix.** It removes relay protection machine-wide, and Phase 2 still rejects unsigned clients (KB5135557).\[63\]
7. **Recommending `StrongCertificateBindingEnforcement=1`.** It has been ignored since September 2025 (KB5014754).\[11\]\[13\]
8. **Treating BadSuccessor as fully fixed** and skipping the permission clean-up (Akamai).\[18\]
9. **Claiming 2016 ESU is free in Azure.** Microsoft says it is paid.\[26\]\[45\]
10. **Upgrading DCs in place** (Learn advises against).\[26\]
11. **Fixing MS16-072 with "Apply Group Policy"**, which breaks filtering. Use Read only (AskDS).\[53\]
12. **Calling `Install-PSResource` on stock 5.1** without installing PSResourceGet first.
13. **Saying C# 15 unions need `LangVersion preview`.** Only memory safety is in preview.\[33\]

## 8. Sources and licenses

Licences marked "not opened" are what each project normally uses. I did not open the LICENSE file this run, so verify before adapting code.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| learn.microsoft.com (MicrosoftDocs repos) | Usually CC BY 4.0 text, MIT samples (not opened) | Yes, brief | Yes | Samples under MIT; text under CC BY 4.0 | "Microsoft Learn, <title>, <URL>, CC BY 4.0"; note changes |
| support.microsoft.com KBs, techcommunity, devblogs, azure.microsoft.com, Download Center | Microsoft Terms of Use, all rights reserved | Short phrases only | Yes | No; rewrite scripts yourself; don't redistribute downloads | KB number or author/blog, URL, date |
| PowerShell/PSResourceGet, PowerShell/PowerShell, dotnet/winforms, dotnet/wpf, dotnet/core | MIT (not opened) | Yes | Yes | Yes, keep the copyright and MIT notice | "© Microsoft Corporation, MIT" plus URL |
| microsoft/CsWin32 | MIT (NuGet page) | Yes | Yes | Yes, keep the notice | Same |
| Secondary blogs (Akamai, 4sysops, computingforgeeks, nhimg, forestall, insightrecon, TrustedSec, Petri, pcserverandparts, Icewolf, arccloudstudio, thebackroomtech, hard2bit, SecureW2, wshaddix/dotnet-skills) | All rights reserved unless stated | Short phrases only, labelled "secondary" | Yes, with attribution | No | Site, title, URL, date |

## 9. Not found, contested, not covered

**Not found:**
- IAKerb, LocalKDC or Kerberos-first Negotiate GA after 19 October 2026.
- A Windows Server 2028 GA date.
- The enforcement date for the October 2026 LDAP SPN check.
- A dMSA functional-level requirement. Rollback guidance is now covered in 4.3: keep the original service account.
- A Microsoft-rendered 2016 ESU price.
- The latest 7.6.x patch, 1.3.x release dates, PowerShellGet 2.2.5 and 3.x status, and Gallery policy changes since 2025.
- The Install-PSResource against Install-Module comparison.
- WinForms high DPI guidance, and toast notifications from unpackaged apps.
- Whether the WinForms .NET 11 GA page dropped the "isn't final" caveat.
- The .NET 11 breaking-changes contents and new latest-Recommended CA rules.
- OSConfig status.
- The CIS version on cisecurity.org.

**Contested:**
- The current PSResourceGet stable version: v1.3.1 in the GitHub list against the 1.2.x servicing line.
- The 2016 ESU price: $10.50/$60 per 2-core pack per month in secondary sources, the Microsoft figures unrendered, and one secondary source wrongly saying it is free in Azure.
- The Lifecycle FAQ, which gives 2026 in its text and 2027 in its table.
- Learn's "no new functional levels since 2016" line. Learn's own "What's new in Windows Server 2025" contradicts it (DomainLevel 10 and ForestLevel 10), so treat that line as outdated.
- Dev/test and DR benefits for 2016 ESU: the Arc page says no, the FAQ says yes.
- The October 2026 LDAP relay fix, which is secondary only.

**Not covered:** questions 6 to 8 are only partly answered, as listed above. The behavioural comparison in Priority question 5 was not completed because the search budget ran out.

## Sources

1. [What's new in WinForms for .NET 10 - Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net100)
2. [Compiler Error WFO5001 - Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/compiler-messages/wfo5001)
3. [Application.ThemeMode Property (System.Windows)](https://learn.microsoft.com/en-us/dotnet/api/system.windows.application.thememode?view=windowsdesktop-11.0)
4. [NTLM signing security improvements in Windows | Microsoft Support](https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/11/kb5135557-ntlm-signing-security-improvements)
5. [November 2026 Windows Updates Break Some NTLM Proxy and SSO Logins: KB5135557 Workaround](https://windowsforum.com/news/november-2026-windows-updates-break-some-ntlm-proxy-and-sso-logins-kb5135557-workaround.454039/)
6. [Announcing Windows Server vNext Preview Build 29706 | Microsoft Community Hub](https://techcommunity.microsoft.com/discussions/windowsserverinsiders/announcing-windows-server-vnext-preview-build-29706/4574165)
7. [Retiring NTLM: Frequently asked questions - Windows IT Pro Blog](https://techcommunity.microsoft.com/blog/windows-itpro-blog/retiring-ntlm-frequently-asked-questions/4550522)
8. [LDAP Channel Binding in Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding)
9. [LDAP Signing Overview for Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing)
10. [October 13, 2026—KB5126651 (OS Build 17763.9376)](https://support.microsoft.com/en-us/servicing/os/windows-10/2026/10/kb5126651-windows-10-1809-security-update)
11. [KB5014754: Certificate-based authentication changes on Windows domain controllers](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16)
12. [Microsoft’s Strong Certificate Mapping Enforcement -- What It Means for Your PKI and How to Prepare](https://www.encryptionconsulting.com/strong-certificate-mapping/)
13. [StrongCertificateBindingEnforcement Explained: KB5014754 & Certificate Mapping Changes](https://www.qcecuring.com/blog/strong-certificate-binding-enforcement-explained)
14. [Strong certificate mapping (KB5014754) in practice](https://www.activedirectoryhardening.com/en/blog/strong-certificate-mapping)
15. [Delegated Managed Service Accounts in Windows Server 2025](https://4sysops.com/archives/delegated-managed-service-accounts-in-windows-server-2025/)
16. [Active Directory: Delegated Managed Service Accounts](https://thesleepyadmins.com/2024/11/16/active-directory-delegated-managed-service-accounts/)
17. [gMSA and dMSA Guide: Managed Service Account Security](https://nhimg.org/group-managed-service-accounts-gmsa-guide)
18. [BadSuccessor Is Dead, Long Live BadSuccessor(?)](https://www.akamai.com/blog/security-research/badsuccessor-is-dead-analyzing-badsuccessor-patch)
19. [BadSuccessor and dMSA Abuse Defence Guide](https://nhimg.org/badsuccessor-and-dmsa-abuse-defence-guide)
20. [How to Audit AD CS Certificate Templates](https://nhimg.org/how-to-audit-ad-cs-certificate-templates)
21. [AD CS audit: ESC classes, Certighost and detection](https://hard2bit.com/en/blog/ad-cs-audit-certificate-templates-esc1-strong-mapping-detection/)
22. [Windows Server 2016 end of support on 12 January 2027: your three options and what drives the cost](https://karl-odoherty.medium.com/windows-server-2016-esu-cost-and-options-9e1ed9a38e08)
23. [Windows Server 2016 End of Life: Jan 12, 2027, What Now - PCSP](https://pcserverandparts.com/news/windows-server-2016-end-of-support-2027-upgrade-guide/)
24. [Windows Server 2016 End of Life: Support Ends 12 Jan 2027](https://softwaremodernizationservices.com/legacy-technology-tracker/windows-server-2016/)
25. [Windows Server 2016 end of support: ESU cost per server · DailyBuilt](https://dailybuilt.co/blog/windows-server-2016-end-of-support-esu-cost/)
26. Microsoft Learn
27. [PowerShell is fun :)PowerShell v7.6 LTS Release and why it matters](https://powershellisfun.com/2026/03/20/powershell-v7-6-lts-release-and-why-it-matters/)
28. [PowerShell 7.6: What’s New for Sysadmins in 2026](https://www.refontelearning.com/blog/powershell-7-6-cross-platform-automation)
29. [Release history of modules and cmdlets - PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/cmdlet-versions?view=powershell-7.6)
30. [Release Release of Microsoft.PowerShell.PSResourceGet v1.2.1 · PowerShell/PSResourceGet · GitHub](https://github.com/PowerShell/PSResourceGet/releases/tag/v1.2.1)
31. [Releases · PowerShell/PSResourceGet · GitHub](https://github.com/PowerShell/PSResourceGet/releases)
32. [PSResourceGet 1.2.2 Ships, PowerShell Hunters Take On IIS2Bleed](https://www.powershell.news/p/psresourceget-122-ships-powershell)
33. [C# 15 Features and Examples in .NET 11](https://www.arccloudstudio.com/blog/csharp-15-whats-new-in-dotnet-11/)
34. [Security baseline for Windows Server 2025, version 2602](https://techcommunity.microsoft.com/blog/microsoft-security-baselines/security-baseline-for-windows-server-2025-version-2602/4496468)
35. [Download Microsoft Security Compliance Toolkit 1.0 from Official Microsoft Download Center](https://www.microsoft.com/en-us/download/details.aspx?id=55319)
36. [Windows NTLM Signing Required in May 2027](https://www.myabt.com/windows-ntlm-signing-enforcement)
37. [Reducing NTLM fallback with IAKerb and LocalKDC in Windows](https://4sysops.com/archives/reducing-ntlm-fallback-with-iakerb-and-localkdc-in-windows/)
38. [dMSA on Windows Server 2025: Migrate and Audit](https://computingforgeeks.com/dmsa-windows-server/)
39. [PowerShell 7.6 LTS: New Features, How to Install, and How to Upgrade](https://vmorecloud.com/powershell-76-new-features-install-and-upgrade/)
40. [Weak Certificate Mapping: Fix Auth After KB5014754](https://insightrecon.com/weak-certificate-mappings/)
41. [KB5135557 Strengthens Windows NTLM Signing in Phases: Server Enforcement Planned for May 2027](https://joho-todai.com/en/windows-ntlm-signing-enforcement-2027/)
42. [delegated managed service accounts set up dmsa](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-set-up-dmsa)
43. [Delegated Managed Service Accounts overview in Windows Server 2025](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview)
44. [Certificate security posture assessments - Microsoft Defender for Identity](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates)
45. [Windows Server 2016 End of Life: Options and Costs](https://virteva.com/blog/windows-server-2016-end-of-support/)
46. [Windows Server 2016 End of Support: ESU Costs and Paths](https://jimber.io/blog/windows-server-2016-end-of-support-checklist/)
47. [Announcing PowerShell 7.6 (LTS) GA Release - PowerShell Team](https://devblogs.microsoft.com/powershell/announcing-powershell-7-6/)
48. [What's new in C# 15](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15)
49. [What's new in WinForms for .NET 11 RC 1 - Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net110)
50. [Update dependency Microsoft.Windows.CsWin32 to 0.3.382 by renovate\[bot\] · Pull Request #1664 · dotnet/Nerdbank.GitVersioning · GitHub](https://github.com/dotnet/Nerdbank.GitVersioning/pull/1664)
51. [CIS Benchmark vs Microsoft Security Baselines: What’s Different and Which to Apply on Windows Server 2025](https://thebackroomtech.com/cis-benchmark-vs-microsoft-security-baseline-windows-server-2025/)
52. [MS16-072: Security update for Group Policy: June 14, 2016 - Microsoft Support](https://support.microsoft.com/en-us/help/3163622/ms16-072-security-update-for-group-policy-june-14,-2016)
53. [Deploying Group Policy Security Update MS16-072 \\ KB3163622](https://techcommunity.microsoft.com/blog/askds/deploying-group-policy-security-update-ms16-072--kb3163622/400434)
54. [NTLM Signing KB5135557: Event 4023 Audit Guide](https://computingforgeeks.com/ntlm-signing-kb5135557/)
55. [Active Directory Legacy Auth Deprecation 2026: Full Guide -](https://core365.cloud/active-directory-legacy-auth-deprecation-2026/)
56. [TrustedSec](https://trustedsec.com/blog/ldap-channel-binding-and-ldap-signing)
57. [LDAP Signing and Channel Binding: Step-by-Step Guide](https://forestall.io/resources/blog/ldap-signing-channel-binding-step-by-step-guide)
58. [LDAP Signing & Channel Binding](https://mint-secure.de/en/ldap-signing-and-channel-binding-microsofts-next-mandatory-ad-hardening-measure/)
59. [LDAP Signing Bypass: Patch Your DCs for the NTLM Relay](https://insightrecon.com/ldap-signing-bypass/)
60. [Windows Kerberos First: Phase-by-Phase Move Away From NTLM](https://windowsforum.com/news/windows-kerberos-first-phase-by-phase-move-away-from-ntlm.399787/)
61. [NTLM Deprecation Guide: Audit, Reduce and Turn Off NTLM](https://nhimg.org/ntlm-deprecation-guide)
62. [Windows NTLM Retirement: IAKerb vs LocalKDC Pilot Guide](https://windowsforum.com/news/windows-ntlm-retirement-iakerb-vs-localkdc-pilot-guide.439614/)
63. [NTLM Signing in Windows: From Broken FSSO Logons to Phase 2 Enforcement](https://www.tachyonsecurity.com/post/ntlm-signing-in-windows-from-broken-fsso-logons-to-phase-2-enforcement)
64. [NTLM Signing Known Issue After November Windows Updates](https://www.myabt.com/blog/ntlm-signing-november-update-known-issue-financial-institutions)
65. [NTLM signing enforcement in Windows](https://4sysops.com/archives/ntlm-signing-enforcement-in-windows/)
66. [KB5135557: NTLM signing negotiation and May 2027 enforcement](https://endpointnews.cc/news/windows-windows-ntlm-signing-kb5135557-2026-11-10)
67. [Mandatory NTLM Signing: Microsoft Sets May 2027 Deadline](https://visualitynq.com/resources/articles/mandatory-ntlm-signing-may-2027-kb5135557/)
68. [gMSA Account: Create, Install and Test on Server 2025](https://srvscripts.com/guides/gmsa-group-managed-service-accounts/)
69. [Using managed service accounts (MSA and gMSA) in Active Directory - Techdows](https://techdows.com/using-managed-service-accounts-msa-and-gmsa-in-active-directory.html)
70. [Service Accounts in Windows Server](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-service-accounts)
71. [msDS-SupersededManagedAccountLink, the Target-Side Write That Forges a dMSA Migration](https://www.trackr.live/2026/07/11/badsuccessor-patch-mutual-pairing-dmsa-key-theft/)
72. [BadSuccessor (dMSA Abuse) Detection: Sigma, Splunk & Sentinel Rules](https://forestall.io/resources/detection-rules/badsuccessor-dmsa-abuse)
73. [Badsuccessor Dmsa Migration Abuse - HackTricks](https://hacktricks.wiki/en/windows-hardening/active-directory-methodology/badsuccessor-dmsa-migration-abuse.html)
74. [What the ESC Escalation Catalog Means for Defenders in 2026](https://securew2.com/blog/ad-cs-esc-escalation-catalog)
75. [What's New in Microsoft Defender for Identity in December 2023 - The things that are better left unspoken](https://dirteam.com/sander/2024/01/05/whats-new-in-microsoft-defender-for-identity-in-december-2023/)
76. [AD CS Security Guide: ESC1, ESC8, ESC15 and Strong Mapping](https://nhimg.org/active-directory-certificate-services-guide)
77. [Certificate based authentication - KB5014754 - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/2197193/certificate-based-authentication-kb5014754)
78. [KB5014754: Certificate-based authentication changes on Windows domain controllers - Microsoft Support](https://support.microsoft.com/en-au/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16)
79. [Windows Server 2016 ESU price: \$5.21/core a month · WharfCloud](https://wharfcloud.co.uk/guides/windows-server-2016-extended-security-updates)
80. [Pricing](https://azure.microsoft.com/en-us/pricing/details/azure-arc/core-control-plane/)
81. [What does Windows Server 2016 ESU cost in 2027?](https://itbusinessdigest.com/windows-server-2016-esu-cost/)
82. [Windows Server 2016 Extended Security Updates (ESUs): What They Cost and How to Get Them](https://customnetworks.com/blog/windows-server-2016-esu)
83. [Windows Server 2016 End of Support (Jan 12, 2027): Upgrade, ESU or Move? What Each Path Costs](https://aliteq.com/windows-server-2016-end-of-support-cost)
84. [Windows Server 2016 End of Support (Jan 12, 2027): Upgrade, ESU or Move? What Each Path Costs](https://aliteq.com/windows-server-2016-end-of-support-cost-2026)
85. [What's New in PowerShell 7.6 - pr0mpt](https://www.pr0mpt.com/2026-03-16-whats-new-in-powershell-76/)
86. [PowerShell-Docs-PSGet/powershell-gallery/docs-conceptual/powershellget/psresourceget-release-notes.md at main · MicrosoftDocs/PowerShell-Docs-PSGet · GitHub](https://github.com/MicrosoftDocs/PowerShell-Docs-PSGet/blob/main/powershell-gallery/docs-conceptual/powershellget/psresourceget-release-notes.md)
87. [Microsoft.PowerShell.PSResourceGet 1.2.0 released - Icewolf Blog](https://blog.icewolf.ch/archive/2026/03/12/Microsoft-PowerShell-PSResourceGet-1-2-0-released/)
88. [Microsoft.PowerShell.PSResourceGet 1.2.0-rc2 released - Icewolf Blog](https://blog.icewolf.ch/archive/2026/02/06/Microsoft-PowerShell-PSResourceGet-1-2-0-rc2-released)
89. [feat(ui): follow Windows dark theme on WinForms settings (#2417, item 3) by Belphemur · Pull Request #2420 · Belphemur/SoundSwitch · GitHub](https://github.com/Belphemur/SoundSwitch/pull/2420)
90. [Controls with Custom Styles Fall Back to the Old Look Under the WPF Fluent Theme](https://s-iguchi09.github.io/articles/wpf-fluent-theme-custom-style-not-applied/)
91. [WinForms - Category](https://devblogs.microsoft.com/dotnet/category/winforms/feed/)
92. [NuGet Gallery](https://www.nuget.org/packages/Microsoft.Windows.CsWin32)
93. [Bump Microsoft.Windows.CsWin32 from 0.3.374 to 0.3.382 by dependabot\[bot\] · Pull Request #39 · huguesv/PlatformWindows · GitHub](https://github.com/huguesv/PlatformWindows/pull/39)
94. [.NET 11 What is New: C# 15 Unions, .NET MAUI and When to Upgrade](https://www.dantecervantes.com/en/blog/dotnet-11-whats-new-csharp-15-maui/)
95. [.NET](https://en.wikipedia.org/wiki/.NET)
96. [Explore new features available in C# 15 preview - .NET Blog](https://devblogs.microsoft.com/dotnet/explore-csharp-15/)
97. [.NET 11 - Release · Issue #497 · dotnet/announcements · GitHub](https://github.com/dotnet/announcements/issues/497)
98. [What's New in Security Baseline 2602 for Windows Server 2025](https://www.prajwaldesai.com/security-baseline-2602-for-windows-server-2025/)
99. [Windows Server 2025 Baseline Update Disables Sudo, Expands NTLM Auditing](https://petri.com/windows-server-2025-security-baseline-update/)
100. [KB3163622 Update That Breaks Group Policy Explained](https://www.positioniseverything.net/kb3163622-update-that-breaks-group-policy-explained/)
101. [Deploying Group Policy Security Update MS16-072 \\ KB3163622](https://thewindowsupdate.com/2019/04/04/deploying-group-policy-security-update-ms16-072-kb3163622/)
102. [Who broke my user GPOs?](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/who-broke-my-user-gpos/ba-p/258781)
103. [June 2016 Windows Update MS16-072 changes the behavior of group policies - 404 Tech Support](https://www.404techsupport.com/2016/06/16/june2016-windowsupdates-ms16072/)
104. [Microsoft to disable NTLM by default in Windows](https://4sysops.com/archives/microsoft-to-disable-ntlm-by-default-in-windows/)
105. [dotnet-skills/skills/dotnet-winforms-basics/SKILL.md at master · wshaddix/dotnet-skills · GitHub](https://github.com/wshaddix/dotnet-skills/blob/master/skills/dotnet-winforms-basics/SKILL.md)
