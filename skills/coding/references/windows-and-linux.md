# Windows and Linux, home and work

Read this for a program, script or set of instructions that has to work on both Windows 11 and
Linux, or on both a person's own PC and a company's: file names and paths, per-user folders, line
endings, secrets, stopping a program, scheduled runs, Windows editions, administrator rights,
licenses, and testing on each.

One system's depth is `windows-desktop-apps`, `windows-app-shipping`, `linux-app-shipping`,
`powershell-scripts`, `bash-coding`, and `operations`' `windows-admin` and `linux`. Console and file
encodings are `python-coding`'s, a program's settings `configuration`'s, and a license's terms
`software-licenses`'.

## Rules

1. **Find out which system and whose PC before giving steps.** Read it from the project or the
   request. Where it isn't there and the answer differs, give both, each labeled; don't pick one
   silently.
2. **Say what differs, or say that nothing does.** "Works on both" is a claim: name where each was
   run, and mark the one that wasn't.
3. **Build paths with the language's path library, and take per-user folders from the system,**
   never from a string with slashes or a home folder's name in it.
4. **Use only names both systems accept,** and never two that differ only by case (facts
   `wl-names`, `wl-case`).
5. **Close a file before replacing or deleting it.** Windows refuses while it's open; Linux
   doesn't, so the fault shows on one system only (fact `wl-remove`).
6. **Commit a `.gitattributes`,** so line endings don't depend on who cloned (fact `wl-eol`).
7. **Keep secrets in each system's own store,** and decide what happens where there isn't one.
8. **Assume no administrator rights and no say over updates on a work PC,** and Windows Home on a
   personal one.
9. **Run the tests on both systems in CI.** What CI can't reach, such as a screen, a driver or a
   company's policy, a person tries on a real PC.

### What differs between the systems

| Subject | Windows 11 | Linux | Do |
|---|---|---|---|
| File names | Case ignored; `<>:"/\|?*`, `NUL`, `CON`, `COM1` and a trailing dot or space refused | Case counts; only `/` and the zero byte refused | Check names when they're made |
| Path length | 260 characters unless the PC and the program both allow more (fact `wl-maxpath`) | Far longer | Keep folders shallow |
| Settings | `%LOCALAPPDATA%\app`; `%APPDATA%` for the few that must roam | `$XDG_CONFIG_HOME/app`, else `~/.config/app`; state and caches have their own (fact `wl-xdg`) | One function, both cases tested |
| Rename over a file | Python's `os.rename` fails | It replaces the file | `os.replace`, which does on both (fact `wl-rename`) |
| Ask a program to stop | No polite signal to another program: `os.kill` ends it at once (fact `wl-kill`) | SIGTERM, which it can catch | Its own way to stop, such as a message or a file, then the kill |
| Secrets | Credential Manager, or DPAPI, tied to the user and usually the PC (fact `wl-dpapi`) | The Secret Service: GNOME Keyring or KWallet, unlocked at sign-in | `keyring` in Python covers each (fact `wl-keyring`) |
| Scheduled runs | Task Scheduler; a missed run is skipped unless `StartWhenAvailable` is on (fact `wl-task`) | A systemd timer; the same unless `Persistent=true` (fact `wl-timer`) | Turn it on for work that must catch up |
| Shell | Windows PowerShell 5.1 comes with it, PowerShell 7 doesn't | `sh`, usually Bash | Give the command for each, tagged with its shell |
| Executable files | By extension | By permission bit | Set the bit with `git update-index --chmod=+x` |

WSL is Linux with a Windows disk attached: keep a project on the side whose tools you use, since
Microsoft advises against working across the two (fact `wl-wsl`).

### What differs between home and work

| Subject | A personal PC | A company's PC |
|---|---|---|
| Rights | Usually an administrator | Often a standard user: install per user, or through IT |
| Edition | Often Windows Home: no Hyper-V, no Windows Sandbox (facts `wl-hyperv`, `wl-sandbox`) | Pro or Enterprise, set by policy |
| What may run | Smart App Control may block an unsigned program, with no exception for one app | Smart App Control is off where the company manages the PC, and its own policy decides (fact `wl-sac`) |
| Updates | The person's choice | IT's rings and windows; a fix that needs a newer version may wait |
| Network | Open | A proxy, an inspected certificate, blocked hosts: use the system's certificate store |
| Licenses | "Free for personal use" applies | It doesn't. Docker Desktop, for one, needs a paid plan from 250 employees or $10 million in revenue (fact `wl-docker`) |
| Data | The person's | The company's: nothing goes to a personal account, an AI tool or a cloud service it hasn't approved |
| Support | The person fixes it | Someone else has to: leave logs, a version and instructions |

A Linux PC divides the same way. An image-based system, such as Bazzite or Fedora's Atomic
desktops, also keeps its system files read-only, so a program goes in the home folder, a Flatpak or
a container.

### One function for folders, one for names

```python
"""Per-user folders and file names that work on Windows and Linux."""

import os
import sys
from collections.abc import Iterable, Mapping
from pathlib import Path

DEVICES = {"CON", "PRN", "AUX", "NUL"} | {f"{p}{n}" for p in ("COM", "LPT") for n in "123456789¹²³"}
REFUSED = set('<>:"/\\|?*') | {chr(code) for code in range(32)}


def settings_dir(app: str, env: Mapping[str, str] = os.environ, system: str = sys.platform) -> Path:
    """Where this user's settings for ``app`` go."""
    if system == "win32":
        return Path(env["LOCALAPPDATA"]) / app
    base = env.get("XDG_CONFIG_HOME", "")
    return (Path(base) if base.startswith("/") else Path(env["HOME"], ".config")) / app


def name_problem(name: str) -> str | None:
    """Why ``name`` fails on Windows or Linux, or None when both take it."""
    if REFUSED & set(name):
        return "has a character Windows refuses"
    if not name or name.endswith((" ", ".")):
        return "is empty, or ends with a space or a dot"
    if name.split(".")[0].rstrip().upper() in DEVICES:
        return "is a device name on Windows"
    return None


def clashes(names: Iterable[str]) -> list[tuple[str, str]]:
    """Each name that Windows takes for one that came before it."""
    seen: dict[str, str] = {}
    found = []
    for name in names:
        first = seen.setdefault(name.casefold(), name)
        if first != name:
            found.append((first, name))
    return found


assert settings_dir("app", {"HOME": "/h", "XDG_CONFIG_HOME": "rel"}, "linux") == Path("/h/.config/app")
assert name_problem("nul.tar.gz") and name_problem("a:b") and not name_problem(".env")
assert clashes(["Readme.md", "a", "README.md"]) == [("Readme.md", "README.md")]
```

A `.gitattributes` for a repository both systems clone:

```gitattributes
* text=auto
*.sh text eol=lf
*.cmd text eol=crlf
*.bat text eol=crlf
```

## Mistakes

- **Answering for one system without saying so.** A person on the other follows steps that don't
  exist there.
- **Trying a Windows program under WSL,** or in a Linux container, and calling Windows tested.
- **Two files that differ only by case in one folder.** Git on Windows checks out one of them, and
  the other shows as changed.
- **A colon in a file name,** from a time such as `12:30`. Linux writes it; Windows refuses it.
- **A script with CRLF endings run on Linux,** which fails on a program named `bash\r`.
- **Plain text as the quiet fallback for a missing secret store.** A Linux server or a container has
  none. Say so and stop, or take the secret from the environment.
- **A setup that needs an administrator for a program one person uses.** It fails at work.
- **"Turn off" a protection in instructions:** antivirus, Smart App Control or certificate checks.
  At work it's refused, and at home it leaves the PC open. Sign the program, or name the exact
  setting.
- **What AI assistants get wrong:** `/tmp`, `~/.config`, `chmod` and `sudo` for Windows; `&&` in
  Windows PowerShell 5.1, which has none; and a personal-use tool recommended at work.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A claim to run on a system no test ran on | The README's systems against CI's `runs-on` | `GAP` | Add the system to CI, or say it's untested |
| A name one system refuses | `name_problem` and `clashes` over `git ls-files` | `BLOCKER` where the other system is supported | Rename it |
| Paths built from text | `"/"` or `"\\"` joined to a variable; `/tmp`, `/home`, `C:\Users` in code | `DRIFT` | The path library and the system's folders |
| No line-ending rule | No `.gitattributes`, with scripts in the repository | `GAP` | The one above |
| Secrets in a plain file | A token saved in the settings folder | `BLOCKER` | The system's store |
| Instructions for one system | Steps with no label, where both are supported | `GAP` | Both, each labeled |
| A personal-use tool at work | Each tool's license against who uses it | `BLOCKER` | A paid plan, or another tool |

## Why

### Say which system, and whose PC

- **The advice:** find out, or answer for each.
- **The reason:** the same request has different right answers. Windows Sandbox is a fine way to try
  a file on a work PC with Pro, and doesn't exist on Home.
- **What others do:** many document Linux first, with a note on WSL, which is fair for a server.
- **What it costs:** longer instructions, and a second CI job.
- **When to choose differently:** a program for one system. Say which, in the first lines of its
  README, and drop the other's cases.

### One program, or two

- **The advice:** one code base, with the differences in a few small functions that take the system
  as an argument, so both cases are tested on either.
- **The reason:** checks for the system spread through the code are each tested on one side only.
- **What others do:** a script for each system, which suits a few lines and drifts past that.
- **What it costs:** a language both systems have, which for Windows means shipping it.
- **When to choose differently:** work that is one system's by nature.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wl-names` | Windows refuses device names, with any extension, and names ending in a space or a dot | [Naming files](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file) | "NUL.txt and NUL.tar.gz are both equivalent to NUL" and "Do not end a file or directory name with a space or a period" | 2026-12-27 | 2027-12-27 |
| `wl-case` | Windows treats names that differ by case as one, by default | [Naming files](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file) | "Do not assume case sensitivity" | 2026-12-27 | 2027-12-27 |
| `wl-maxpath` | A Windows path is limited to 260 characters unless a setting lifts it | [Path length](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation) | "which is defined as 260 characters" | 2026-12-27 | 2027-12-27 |
| `wl-remove` | Python: deleting an open file fails on Windows and works on Unix | [os](https://docs.python.org/3/library/os.html) | "attempting to remove a file that is in use causes an exception to be raised" | 2026-12-27 | 2027-12-27 |
| `wl-rename` | `os.rename` over an existing file fails on Windows; `os.replace` works on both | [os](https://docs.python.org/3/library/os.html) | "If you want cross-platform overwriting of the destination, use" | 2026-12-27 | 2027-12-27 |
| `wl-kill` | On Windows, `os.kill` ends the program at once for any signal but two console ones | [os](https://docs.python.org/3/library/os.html) | "will cause the process to be unconditionally killed by the TerminateProcess API" | 2026-12-27 | 2027-12-27 |
| `wl-xdg` | Settings default to `~/.config`, state to `~/.local/state`; a relative path in the variable is ignored | [XDG Base Directory](https://specifications.freedesktop.org/basedir/latest/) | "it should consider the path invalid and ignore it" | 2026-12-27 | 2027-12-27 |
| `wl-eol` | With `text` set and nothing else, Git checks out CRLF on Windows and LF elsewhere | [gitattributes](https://git-scm.com/docs/gitattributes) | "on Windows and" and "on all other platforms" | 2026-12-27 | 2027-12-27 |
| `wl-dpapi` | DPAPI: only the same user can decrypt, usually on the same computer | [CryptProtectData](https://learn.microsoft.com/en-us/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata) | "the encryption and decryption usually must be done on the same computer" | 2026-12-27 | 2027-12-27 |
| `wl-keyring` | `keyring` uses Windows Credential Locker, the Secret Service or KWallet | [keyring](https://keyring.readthedocs.io/en/latest/) | "Windows Credential Locker" and "Using Keyring on headless Linux systems" | 2026-12-27 | 2027-06-27 |
| `wl-task` | Task Scheduler skips a missed run unless told to start it late | [StartWhenAvailable](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-startwhenavailable) | "The default is False" | 2026-12-27 | 2027-12-27 |
| `wl-timer` | A systemd timer catches up on a missed run only with `Persistent=` | [systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) | "catch up on missed runs of the service when the system was powered down" | 2026-12-27 | 2027-12-27 |
| `wl-wsl` | Microsoft advises against working on one system's files from the other | [WSL file systems](https://learn.microsoft.com/en-us/windows/wsl/filesystems) | "We recommend against working across operating systems with your files" | 2026-12-27 | 2027-12-27 |
| `wl-hyperv` | Windows Home can't have the Hyper-V role | [Install Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v) | "be installed on Windows 10 Home or Windows 11 Home" | 2026-12-27 | 2027-12-27 |
| `wl-sandbox` | Windows Home has no Windows Sandbox | [Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/) | "Windows Sandbox is currently not supported on Windows Home edition" | 2026-12-27 | 2027-06-27 |
| `wl-sac` | Smart App Control is off on a PC a company manages, and has no exception for one app | [Smart App Control](https://support.microsoft.com/en-us/windows/smart-app-control-frequently-asked-questions-285ea03d-fa88-4d56-882e-6698afdb7003) | "Your device is enterprise-managed or developer-mode has been configured" and "There is currently no way to bypass Smart App Control protection for individual apps" | 2026-12-27 | 2027-06-27 |
| `wl-docker` | Docker Desktop is free for personal use, and for a business under 250 people and $10 million | [Docker Desktop license](https://docs.docker.com/subscription/desktop-license/) | "fewer than 250 employees AND less than $10 million in annual revenue" | 2026-12-27 | 2027-06-27 |

## Sources

Every source, with its license and how this module uses it.

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/windows/) and [Microsoft Support](https://support.microsoft.com/) | File names, paths, DPAPI, tasks, editions, WSL, Smart App Control | All rights reserved, or CC BY 4.0 where a page says so: short quotes |
| [Python's documentation](https://docs.python.org/3/) | Files and signals | PSF License: short quotes |
| [freedesktop.org](https://specifications.freedesktop.org/) and [systemd](https://www.freedesktop.org/software/systemd/man/latest/) | Per-user folders and timers | Each document's own: short quotes |
| [Git's documentation](https://git-scm.com/docs/gitattributes) | Line endings | GPL-2.0: short quotes |
| [keyring](https://keyring.readthedocs.io/en/latest/) | Secret stores | MIT: short quotes |
| [Docker's documentation](https://docs.docker.com/subscription/desktop-license/) | License terms | Apache-2.0: a short quote |
