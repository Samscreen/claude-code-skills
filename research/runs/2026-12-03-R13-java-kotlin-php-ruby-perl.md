# Verification: R13 (2026-12-03)

Checked by the receiving session on 2026-12-03. R13 changes no shipped file: it is the research
for the planned `java-coding`, `kotlin-coding`, `php-coding` and `ruby-coding`, and the Perl,
PHP 5-7 and Java 8 parts of `legacy-languages`, whose facts are checked again when each is
built. Its primary claims were spot-checked now. Quotes it marks as coming through a summarizing
tool are checked character for character before a module uses them. Its time-sensitive finding:
PHP 8.2 reaches end of life on 31 December 2026.

| Claim | Status | Checked against |
|---|---|---|
| PHP 8.6 was released on 19 November 2026; PHP 8.2's security support ends on 31 December 2026 | verified | [PHP supported versions](https://www.php.net/supported-versions.php) |
| Perl 5.44.0 is current, released on 15 July 2026 | verified | [MetaCPAN API](https://fastapi.metacpan.org/v1/release/perl) |
| Kotlin 2.5.0 is the newest release | verified | [Maven Central metadata](https://repo1.maven.org/maven2/org/jetbrains/kotlin/kotlin-stdlib/maven-metadata.xml) |
| PHPUnit 13 is current (13.4.8 on 19 November 2026) | verified | [Packagist](https://repo.packagist.org/p2/phpunit/phpunit.json) |
| Maven's current release line is 3.10 (3.10.2) | verified | [Maven release history](https://maven.apache.org/docs/history.html) |
| OpenRewrite's Java migration recipes are under the Moderne Source Available License | verified | [rewrite-migrate-java `LICENSE`](https://raw.githubusercontent.com/openrewrite/rewrite-migrate-java/main/LICENSE) |
| Everything else | not yet checked | checked when each module is built (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R13 · FORM: research-result v1
Save as: R13-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R13: Java, Kotlin, PHP, Ruby and Perl

Run on 2026-12-03 (the prompt says 10 November 2026; current state is reported as of 3 December
2026). Priority order used, as the owner asked: PHP and Ruby first, then Java and Kotlin, then Perl
and the legacy versions.

**How the facts were read.** Every page was read on 2026-12-03. Where a source has its own date, the
Date column gives it; otherwise the date is the read date. Package versions and release dates come
from the registries' own APIs: Packagist (`repo.packagist.org/p2/<pkg>.json`), RubyGems
(`rubygems.org/api/v1/versions/<gem>.json`), Maven Central (`maven-metadata.xml` plus the POM's
`Last-Modified` header) and Gradle (`services.gradle.org/versions`). For registry rows the "Exact
quote" column gives the registry value, since there is no prose to quote. A POM's `Last-Modified`
date is the upload date, which can differ by a few days from a project's announced date. Where both
exist, both are given.

**Tooling limits in this run.** The GitHub API was not reachable from this session, so GitHub
release pages were read through a web fetch, or not at all. Some quotes came through a summarising
fetch tool. They are given as that tool returned them, inside quotation marks, and the receiving
session should spot-check them against the page.

## 1. Summary

- **PHP 8.2 reaches end of life on 31 Dec 2026**, 28 days from this run. PHP 8.4 leaves active
  support on the same day. Supported now: 8.2 (security only, until 31 Dec 2026), 8.3 (security,
  2027), 8.4, 8.5 and **8.6, released 19 Nov 2026**, not 9.0.
- PHP 8.6 adds partial function application (`f(?, 'x')`), `clamp()`, readonly property defaults,
  `\Time\Duration`, a polling API and a `SortDirection` enum. It also changes session defaults:
  strict mode and HttpOnly on, SameSite `Lax`.
- **PER Coding Style is at 3.1.** It "extends, expands and replaces PSR-12" and covers property
  hooks, asymmetric visibility, the pipe operator and `clone()`. PHP-CS-Fixer ships a `@PER-CS3x0`
  rule set but no 3.1 set yet.
- **The PHP test stack moved on:** PHPUnit 13 (13.4.8; PHPUnit 14 is due 5 Feb 2027), Pest 5
  (needs PHP 8.4 and PHPUnit 13.4), Psalm 7, PHPStan 2.3, Rector 2.9, Composer 2.11. Among the
  frameworks, Laravel 13 came out on 17 Mar 2026 (Laravel 12 security fixes end 24 Feb 2027), and
  Symfony 8.2 on 28 Nov 2026, with 7.4 as the LTS (security fixes to Nov 2029).
- **Composer now blocks insecure dependencies by default**, through its `policy.*` configuration:
  security advisories since 2.9, malware since 2.10, a new-release cooldown since 2.11. The
  `audit.block-insecure` key is deprecated in favour of `policy.advisories.block`.
- **Ruby:** 4.0 (25 Dec 2025) and 3.4 are in normal maintenance; 3.3 is in "legacy maintenance"
  until an expected EOL of 31 Mar 2027; 3.2 reached EOL on 1 Apr 2026. Ruby 4.1.0-preview1 came
  out on 12 Oct 2026. No 4.1 release date is published.
- **Frozen string literals are still not the default in Ruby 4.0.** Matz deferred it (bug #20205,
  note 75), and since Ruby 3.4 the chilled-string warning appears only with `-W:deprecated`.
- Ruby 4.0's ZJIT is "not yet as fast as YJIT", and the release notes advise against using it in
  production. YJIT remains the production JIT; Ruby 4.1 adds YJIT on Windows (mswin x64).
- **Rails 8.1 is the newest series** (8.1.4.1, 4 Nov 2026, a security release fixing 21 issues).
  Per the maintenance page its bug-fix window ended on 10 Oct 2026, and 8.0's security window
  ended on 7 Nov 2026. No Rails 8.2 release or beta was found. Rails 8.1 needs Ruby >= 3.2.
- **Java:** JDK 27 came out on 15 Sep 2026; JDK 28 is due 9 Mar 2027, and its Rampdown Phase One
  falls on the day of this run. The next LTS is **Java 29, in September 2027**. Java 25 is the
  current LTS.
- **Oracle JDK licensing changed:** Oracle JDK 21 updates released from 20 Oct 2026 are under the
  OTN licence, which is not free for production use. Oracle JDK 25 is free for all users until
  updates released after September 2028. Eclipse Temurin supports 25 to at least Sep 2033 and 21
  to at least Sep 2031.
- **Maven 4 is still not GA** (4.0.0-rc-7, 24 Sep 2026, needs Java 17). The current line is
  **Maven 3.10.2** (18 Nov 2026), with 3.9.16 also maintained. Gradle is at 9.9.3; it needs JVM
  17–27 to run.
- **JUnit 6** (6.0.0, 30 Sep 2025; now 6.1.3) needs Java 17. JUnit 5.14.x still gets releases
  (5.14.5, 27 Nov 2026). Spring Boot is at 4.2.0 and Spring Framework at 7.1.0; open-source support
  for Spring Boot 4.0.x ends 31 Dec 2026.
- **Kotlin 2.5.0 came out on 2 Dec 2026.** K2 has been the default compiler since 2.0.0. Kotlin/Wasm
  is now Stable. From 2.4 each release line gets an 18-month standard-library security window.
  Detekt's stable release (1.23.8) is built against Kotlin 2.0.21, and 2.0 is still in alpha.
- **Perl 5.44.0 is current** (15 Jul 2026), adding experimental named signature parameters. Perl 7
  remains shelved; the Perl Steering Council's 2022 position has not been replaced.

## 2. Corrections

Each line is a "What we believe" item, marked **Wrong**, **Out of date**, **Confirmed**, or
**Confirmed with additions**.

1. **Java (out of date):** "Java 27 is due in September 2026." JDK 27 reached General
   Availability on **15 September 2026**. JDK 28 is due **9 March 2027**, and the next LTS is
   **Java 29, in September 2027**.
   Sources: [openjdk.org/projects/jdk/27](https://openjdk.org/projects/jdk/27/), "JDK 27 reached
   General Availability on 15 September 2026."; [openjdk.org/projects/jdk/28](https://openjdk.org/projects/jdk/28/),
   "2027/03/09 General Availability"; [Oracle roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html),
   "the next planned LTS release is Java 29 in September 2027". The rest of the belief is
   confirmed: Java 25 is LTS (GA 16 Sep 2025), and Java 26 came out on 17 Mar 2026.
2. **Java 25 features (confirmed):** compact source files and instance main methods (JEP 512),
   module import declarations (JEP 511), flexible constructor bodies (JEP 513) and scoped values
   (JEP 506) are all listed as final in JDK 25 ([JDK 25](https://openjdk.org/projects/jdk/25/)).
3. **Spring, Gradle and JUnit (confirmed, now out of date):** Spring Framework 7.0.0 was published
   13 Nov 2025 (Maven Central POM), and Spring Boot 4.0.x's initial release is dated 2025-11 by
   spring.io's generations API. The current releases are Boot **4.2.0** and Framework **7.1.0**
   (POMs dated 19 Nov 2026). Gradle 9.0.0 came out on 31 Jul 2025; the current release is
   **9.9.3** (27 Nov 2026). JUnit 6.0.0 came out on 30 Sep 2025; the current release is **6.1.3**.
4. **Maven (to confirm, now settled):** Maven 4 is **still not GA**. The newest preview is
   4.0.0-rc-7 (24 Sep 2026), and the current GA line is **3.10.x**, not 3.9.
   Source: [maven.apache.org/download.cgi](https://maven.apache.org/download.cgi),
   "Apache Maven 3.10.2 is the latest release. It is the recommended version for all users."
5. **Kotlin K2 (confirmed):** "Starting with Kotlin 2.0.0, the Kotlin K2 compiler is enabled by
   default" ([K2 migration guide](https://kotlinlang.org/docs/k2-compiler-migration-guide.html)).
   The current version is **2.5.0** (2 Dec 2026).
6. **PHP 8.5, 8.1 and 8.2 (confirmed with additions):** PHP 8.5 came out on 20 Nov 2025 with the
   pipe operator and the URI extension. PHP 8.1 reached EOL on 31 Dec 2025, and PHP 8.2's security
   support ends 31 Dec 2026. Missing from the belief: **PHP 8.6 was released 19 Nov 2026**, and PHP
   8.4's active support also ends 31 Dec 2026.
   Sources: [supported versions](https://www.php.net/supported-versions.php) and
   [eol.php](https://www.php.net/eol.php).
7. **PER Coding Style (wrong in part):** The current version is **3.1**, not "2 or 3". PER-CS
   states that it "extends, expands and replaces PSR-12". The PSR-12 page itself carries no
   superseded notice; it only links to PER-CS under "Additional Info". So "supersedes" is PER's
   own claim, not a status PSR-12 displays.
   Sources: [PER-CS](https://www.php-fig.org/per/coding-style/) and
   [PSR-12](https://www.php-fig.org/psr/psr-12/).
8. **PHP tools (wrong in part):** PHPStan 2 and Rector 2 are confirmed current (2.3.7 and 2.9.2).
   **PHPUnit 12 is no longer current:** PHPUnit 13 came out on 6 Feb 2026, and PHPUnit 12 is in
   bug-fix support until 5 Feb 2027. **Pest 4 is no longer current:** Pest 5.0.0 came out on
   24 Jul 2026, and 5.3.7 is the latest.
   Sources: [phpunit.de/supported-versions](https://phpunit.de/supported-versions.html) and
   Packagist.
9. **Ruby (confirmed):** Ruby 3.4 (25 Dec 2024) switched the default parser to Prism. Ruby 4.0 came
   out on 25 Dec 2025. Sources: [3.4.0 announcement](https://www.ruby-lang.org/en/news/2024/12/25/ruby-3-4-0-released/)
   and [4.0.0 announcement](https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/).
10. **Rails (confirmed, with a support caveat):** Rails 8.1 is still the newest series (8.1.4.1).
    But per [rubyonrails.org/maintenance](https://rubyonrails.org/maintenance) its bug-fix window
    ended on **10 Oct 2026**, leaving it on security fixes until 10 Oct 2027. Rails 8.0's security
    support ended on **7 Nov 2026**.
11. **Perl (wrong):** **Perl 5.44.0** is current. Its track started 2026-07-15 per perlpolicy, and
    5.42 is now the "previous stable". Sources: [perl.org/get.html](https://www.perl.org/get.html)
    and [perlpolicy](https://perldoc.perl.org/perlpolicy).

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | PHP support length | 2 years active + 2 years security | https://www.php.net/supported-versions.php | "Each release branch of PHP is fully supported for two years from its initial stable release." | read 2026-12-03 |
| 2 | PHP 8.2 EOL | 31 Dec 2026 | https://www.php.net/supported-versions.php | "8.2 8 Dec 2022 … 31 Dec 2024 … 31 Dec 2026 _in 27 days_" | read 2026-12-03 |
| 3 | PHP 8.3 security end | 31 Dec 2027 | same | "8.3 23 Nov 2023 … 31 Dec 2025 … 31 Dec 2027" | read 2026-12-03 |
| 4 | PHP 8.4 active / security end | 31 Dec 2026 / 31 Dec 2028 | same | "8.4 21 Nov 2024 … 31 Dec 2026 … 31 Dec 2028" | read 2026-12-03 |
| 5 | PHP 8.5 dates | GA 20 Nov 2025; active to 31 Dec 2027; security to 31 Dec 2029 | same | "8.5 20 Nov 2025 … 31 Dec 2027 … 31 Dec 2029" | read 2026-12-03 |
| 6 | PHP 8.6 dates | GA 19 Nov 2026; active to 31 Dec 2028; security to 31 Dec 2030 | same | "8.6 19 Nov 2026 … 31 Dec 2028 … 31 Dec 2030" | read 2026-12-03 |
| 7 | Latest PHP patch releases | 8.6.0, 8.5.13, 8.4.28, 8.3.37, 8.2.36 | https://www.php.net/ | "19 Nov 2026: PHP 8.6.0 Released!" | 2026-11-19 |
| 8 | PHP 8.1 EOL | 31 Dec 2025 (last 8.1.34) | https://www.php.net/eol.php | "8.1 31 Dec 2025 (11 months ago) 8.1.34" | read 2026-12-03 |
| 9 | PHP 8.5 pipe operator | `\|>` | https://www.php.net/releases/8.5/en.php | "The `\|>` operator enables chaining callables left-to-right" | 2025-11-20 |
| 10 | PHP 8.5 URI extension | RFC 3986 + WHATWG | same | "PHP 8.5 adds a built-in URI extension to parse, normalize, and handle URLs following _RFC 3986_ and _WHATWG URL_ standards." | 2025-11-20 |
| 11 | PHP 8.5 deprecates backtick operator | yes | same | (paraphrase from page) "The backtick operator as an alias for `shell_exec()` is deprecated." | 2025-11-20 |
| 12 | PHP 8.6 partial function application | new | https://www.php.net/releases/8.6/en.php | "Allows some of a function's arguments to be provided in advance, returning a Closure that accepts the rest." | 2026-11-19 |
| 13 | PHP 8.6 session defaults | strict mode, HttpOnly, SameSite=Lax | same | "`session.use_strict_mode` and `session.cookie_httponly` are enabled, and `session.cookie_samesite` is set to `Lax`." | 2026-11-19 |
| 14 | PHP 8.4 property hooks | new | https://www.php.net/releases/8.4/en.php | "Property hooks provide support for computed properties that can natively be understood by IDEs and static analysis tools" | 2024-11-21 (date from supported-versions) |
| 15 | PHP 8.4 asymmetric visibility | new | same | "The scope to write to a property may now be controlled independently from the scope to read the property" | 2024-11-21 |
| 16 | PHP 8.4 PDO driver subclasses | Pdo\Dblib, Firebird, MySql, Odbc, Pgsql, Sqlite | same | "New subclasses `Pdo\Dblib`, `Pdo\Firebird`, `Pdo\MySql`, `Pdo\Odbc`, `Pdo\Pgsql`, and `Pdo\Sqlite` of `PDO` are available." | 2024-11-21 |
| 17 | PHP 8.4 implicit nullable deprecation | deprecated | same | "Implicitly nullable parameter types are now deprecated." | 2024-11-21 |
| 18 | `password_hash` bcrypt cost default | 12 since 8.4 | https://www.php.net/manual/en/function.password-hash.php | "The default value of the `cost` option of the `PASSWORD_BCRYPT` algorithm was increased from `10` to `12`." | read 2026-12-03 |
| 19 | PER Coding Style version | 3.1 | https://www.php-fig.org/per/coding-style/ | "PER Coding Style 3.1" | read 2026-12-03 (publication date not found) |
| 20 | PER-CS vs PSR-12 | replaces | same | "This specification extends, expands and replaces PSR-12, the extended coding style guide." | read 2026-12-03 |
| 21 | PER-CS 3.1 pipe rule | `\|>` leads each line | https://www.php-fig.org/per/coding-style/meta/migration-3.1 | "When a chain of pipe operators is split across multiple lines, the \|> operator MUST be at the beginning of each line" | read 2026-12-03 |
| 22 | PHP-CS-Fixer PER sets | `@PER-CS`, `@PER-CS3x0` (no 3x1) | https://raw.githubusercontent.com/PHP-CS-Fixer/PHP-CS-Fixer/master/doc/ruleSets/index.rst | "- `@PER-CS3x0 <./PER-CS3x0.rst>`_" | read 2026-12-03 (master) |
| 23 | PHPStan | 2.3.7 | https://repo.packagist.org/p2/phpstan/phpstan.json | registry: 2.3.7, 2026-11-19 | 2026-11-19 |
| 24 | Psalm | 7.24.1 (7.0.0 on 2026-11-02) | https://repo.packagist.org/p2/vimeo/psalm.json | registry: 7.24.1, 2026-11-29 | 2026-11-29 |
| 25 | Rector | 2.9.2 | https://repo.packagist.org/p2/rector/rector.json | registry: 2.9.2, 2026-11-24 | 2026-11-24 |
| 26 | PHP-CS-Fixer | 3.95.32 | https://repo.packagist.org/p2/friendsofphp/php-cs-fixer.json | registry: v3.95.32, 2026-11-17 | 2026-11-17 |
| 27 | PHPUnit support | 13 current (>= PHP 8.4); 12 bug fixes to 5 Feb 2027 | https://phpunit.de/supported-versions.html | "PHPUnit 14 is planned for February 5, 2027 . Bugfix Support for PHPUnit 12 ends on that day." | read 2026-12-03 |
| 28 | PHPUnit latest | 13.4.8 | https://repo.packagist.org/p2/phpunit/phpunit.json | registry: 13.4.8, 2026-11-19 | 2026-11-19 |
| 29 | Pest | 5.3.7; 5.0.0 on 2026-07-24; needs PHP ^8.4, PHPUnit ^13.4.7 | https://repo.packagist.org/p2/pestphp/pest.json | registry: v5.3.7, 2026-11-16, require php "^8.4" | 2026-11-16 |
| 30 | Composer | 2.11.3 | https://repo.packagist.org/p2/composer/composer.json | registry: 2.11.3, 2026-11-24 | 2026-11-24 |
| 31 | Composer 2.9 blocks advisories | yes | https://blog.packagist.com/composer-2-9/ | "Composer now automatically blocks updates to packages with known security advisories." | 2025-11-13 |
| 32 | Composer 2.10 malware filtering | yes | https://blog.packagist.com/composer-2-10-release/ | "introducing native malware filtering and consolidated future-proof customizable dependency policy configuration" | 2026-05-28 |
| 33 | Composer 2.11 cooldown | yes | https://blog.packagist.com/composer-2-11-release/ | "the new cooldown dependency policy, which withholds newly published package versions" | 2026-10-29 |
| 34 | Composer `policy.advisories.block` default | true | https://getcomposer.org/doc/06-config.md | "Defaults to `true`. When `true`, package versions with active security advisories are blocked" | read 2026-12-03 |
| 35 | Composer `audit.block-insecure` | deprecated, replaced by `policy.advisories.block` | same | (fetch-tool summary) "block-insecure (deprecated; replaced by `config.policy.advisories.block`)" | read 2026-12-03 |
| 36 | Laravel support policy | 18 months bug fixes, 2 years security | https://laravel.com/docs/master/releases | "For all Laravel releases, bug fixes are provided for 18 months and security fixes are provided for 2 years." | read 2026-12-03 |
| 37 | Laravel 12 security end | 24 Feb 2027 | same | "12 \| 8.2 - 8.5 \| February 24th, 2025 \| August 13th, 2026 \| February 24th, 2027" | read 2026-12-03 |
| 38 | Laravel 13 | 13.0.0 on 2026-03-17; PHP 8.3–8.5; latest 13.45.0 | https://repo.packagist.org/p2/laravel/framework.json and the releases page | "13 \| 8.3 - 8.5 \| Q1 2026 \| Q3 2027 \| Q1 2028" | 2026-12-01 |
| 39 | Symfony latest / LTS | 8.2.0 (to Jul 2027); LTS 7.4 (bugs to Nov 2028, security to Nov 2029) | https://symfony.com/releases | (fetch-tool summary) "Bug and security fixes until the end of July 2027." | read 2026-12-03 |
| 40 | Symfony 8.2 PHP floor | >= 8.4.1 | https://repo.packagist.org/p2/symfony/symfony.json | registry: v8.2.0, 2026-11-28, php ">=8.4.1" | 2026-11-28 |
| 41 | WordPress Coding Standards | 3.4.1; requires PHP_CodeSniffer ^3.13.5 (not 4.x) | https://repo.packagist.org/p2/wp-coding-standards/wpcs.json | registry: 3.4.1, 2026-07-27, require "squizlabs/php_codesniffer": "^3.13.5" | 2026-07-27 |
| 42 | PHP_CodeSniffer | 4.0.4 | https://repo.packagist.org/p2/squizlabs/php_codesniffer.json | registry: 4.0.4, 2026-08-06 | 2026-08-06 |
| 43 | `unserialize()` on untrusted input | never | https://www.php.net/manual/en/function.unserialize.php | "Do not pass untrusted user input to unserialize() regardless of the options value of allowed_classes ." | read 2026-12-03 |
| 44 | `allow_url_include` | default "0"; deprecated since 7.4 | https://www.php.net/manual/en/filesystem.configuration.php | "allow_url_include "0" INI_SYSTEM Deprecated as of PHP 7.4.0." | read 2026-12-03 |
| 45 | PHP SQL injection guidance | prepared statements | https://www.php.net/manual/en/security.database.sql-injection.php | "The recommended way to avoid SQL injection is by binding all data via prepared statements." | read 2026-12-03 |
| 46 | PHP 8.0 string-to-number comparison change | BC break | https://www.php.net/manual/en/migration80.incompatible.php | "Non-strict comparisons between numbers and non-numeric strings now work by casting the number to string and comparing the strings." | read 2026-12-03 |
| 47 | Rector PHP upgrade sets | `withPhpSets()` / `withPhpLevel()` | https://getrector.com/documentation/set-lists | "Prefer `->withPhpLevel()` over the full set and raise it one step at a time." | read 2026-12-03 |
| 48 | Ruby branch status | 4.0 and 3.4 normal; 3.3 legacy (EOL 2027-03-31 expected); 3.2 EOL 2026-04-01 | https://www.ruby-lang.org/en/downloads/branches/ | "3.3 … legacy maintenance … 2027-03-31 (expected)" | read 2026-12-03 |
| 49 | Ruby "legacy maintenance" renamed | was "security maintenance" | same | "Before Ruby 3.3.14 this phase was called security maintenance and received only security fixes." | read 2026-12-03 |
| 50 | Ruby latest patches | 4.0.10, 3.4.13, 3.3.14 | https://www.ruby-lang.org/en/news/ | "Ruby 4.0.10 Released" (18 Nov 2026) | 2026-11-18 |
| 51 | Ruby 4.0 patch cadence | every two months | https://www.ruby-lang.org/en/news/2026/01/13/ruby-4-0-1-released/ | "We intend to release the latest stable Ruby version (currently Ruby 4.0) every two months following the most recent release." | 2026-01-13 |
| 52 | Ruby 4.0 headline | Ruby Box, ZJIT | https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/ | "Ruby Box is a new (experimental) feature to provide separation about definitions." | 2025-12-25 |
| 53 | ZJIT status | slower than YJIT; enabled by `--zjit` | same | "ZJIT is faster than the interpreter, but not yet as fast as YJIT." | 2025-12-25 |
| 54 | Ruby 4.0 `Set` | now core | same | "`Set` is now a core class, instead of an autoloaded stdlib class." | 2025-12-25 |
| 55 | Ruby 3.4 Prism default | yes | https://www.ruby-lang.org/en/news/2024/12/25/ruby-3-4-0-released/ | "Switch the default parser from parse.y to Prism." | 2024-12-25 |
| 56 | Ruby 3.4 chilled strings | warn only with `-W:deprecated` | https://docs.ruby-lang.org/en/3.4/NEWS_md.html | "These warnings can be enabled with `-W:deprecated` or by setting `Warning[:deprecated] = true`." | 2024-12-25 |
| 57 | Frozen-string default deferred | not in 2025 / 4.0 | https://bugs.ruby-lang.org/issues/20205 | "Probably we would have Ruby4.0 in 2025, but I am not going to make frozen-string-literal default this year." (matz, note 75) | 2025-07-10 |
| 58 | Ruby 4.1 preview | 4.1.0-preview1 | https://www.ruby-lang.org/en/news/2026/10/12/ruby-4-1-0-preview1-released/ | "Ruby 4.1 introduces Ractor local GC, Windows support of YJIT, autoload_relative, and adds many improvements." | 2026-10-12 |
| 59 | Rails maintenance policy | bug fixes 1 year, security 2 years | https://rubyonrails.org/maintenance | "Minor releases will receive security fixes for two years after the first release in its series." | read 2026-12-03 |
| 60 | Rails 8.1 / 8.0 windows | 8.1: bug fixes to 10 Oct 2026, security to 10 Oct 2027; 8.0: security to 7 Nov 2026 | same | (fetch-tool table) "8.1.x \| October 10, 2026 \| October 10, 2027" | read 2026-12-03 |
| 61 | Rails latest | 8.1.4.1 (8.1.0 on 2025-10-22); requires Ruby >= 3.2.0 | https://rubygems.org/api/v1/versions/rails.json | registry: 8.1.4.1, 2026-11-04 | 2026-11-04 |
| 62 | Rails security release | 21 issues | https://rubyonrails.org/blog | "Rails Versions 8.0.5.2 and 8.1.4.1 have been released!" | 2026-11-04 |
| 63 | Rails 8 Solid Queue | replaces Redis-backed job runners | https://guides.rubyonrails.org/8_0_release_notes.html | "Solid Queue replaces the need for Redis, also a separate job-running framework, like Resque, Delayed Job, or Sidekiq." | 2024-11-07 (8.0.0) |
| 64 | Rails 8 authentication generator | session-based | same | "creates a starting point for a session-based, password-resettable, metadata-tracking authentication system." | 2024-11-07 |
| 65 | Rails 8.1 Kamal without registry | yes | https://guides.rubyonrails.org/8_1_release_notes.html | "Kamal no longer needs a remote registry, like Docker Hub or GHCR, to do basic deploys." | Oct 2025 |
| 66 | Strong Parameters | required for mass assignment | https://guides.rubyonrails.org/action_controller_overview.html | "parameters cannot be used in Active Model mass assignments until they have been explicitly permitted." | read 2026-12-03 |
| 67 | `Marshal.load` untrusted | RCE risk | https://docs.ruby-lang.org/en/master/Marshal.html | "you should never unmarshal user supplied input or other untrusted data." | read 2026-12-03 |
| 68 | `Psych.load` is safe by default | calls `safe_load` (Symbol allowed) | https://docs.ruby-lang.org/en/master/Psych.html | "This method is similar to safe_load except that Symbol objects are allowed by default." | read 2026-12-03 |
| 69 | RuboCop | 1.93.0 | https://rubygems.org/api/v1/versions/rubocop.json | registry: 1.93.0, 2026-11-25 | 2026-11-25 |
| 70 | Standard | 1.57.0 | https://rubygems.org/api/v1/versions/standard.json | registry: 1.57.0, 2026-10-05 | 2026-10-05 |
| 71 | RSpec | 3.13.x stable (rspec-core 3.13.7); 4.0.0.beta1 | https://rubygems.org/api/v1/versions/rspec-core.json | registry: 3.13.7, 2026-11-06; 4.0.0.beta1, 2026-02-18 | 2026-11-06 |
| 72 | Minitest | 6.1.0 (6.0.0 on 2025-12-17; bundled with Ruby 4.0) | https://rubygems.org/api/v1/versions/minitest.json | registry: 6.1.0, 2026-11-06 | 2026-11-06 |
| 73 | Sorbet / RBS / Steep | 0.6.13739 / 4.2.0 / 2.1.0 | RubyGems API for each gem | registry: sorbet 0.6.13739, 2026-12-03; rbs 4.2.0, 2026-08-23; steep 2.1.0, 2026-08-27 | as listed |
| 74 | Brakeman | 8.1.1 (Brakeman Public Use License) | https://rubygems.org/api/v1/versions/brakeman.json | registry: 8.1.1, 2026-11-20 | 2026-11-20 |
| 75 | JDK 21 GA | 19 Sep 2023 | https://openjdk.org/projects/jdk/21/ | "JDK 21 reached General Availability on 19 September 2023." | 2023-09-19 |
| 76 | JDK 25 GA (LTS) | 16 Sep 2025 | https://openjdk.org/projects/jdk/25/ | "JDK 25 reached General Availability on 16 September 2025." | 2025-09-16 |
| 77 | JDK 25 final language features | JEPs 506, 511, 512, 513 | same | "506: Scoped Values … 511: Module Import Declarations 512: Compact Source Files and Instance Main Methods 513: Flexible Constructor Bodies" | 2025-09-16 |
| 78 | JDK 26 GA | 17 Mar 2026 | https://openjdk.org/projects/jdk/26/ | "JDK 26 reached General Availability on 17 March 2026." | 2026-03-17 |
| 79 | JDK 27 GA | 15 Sep 2026 | https://openjdk.org/projects/jdk/27/ | "JDK 27 reached General Availability on 15 September 2026." | 2026-09-15 |
| 80 | JDK 27 G1 default everywhere | JEP 523 | same | "523: Make G1 the Default Garbage Collector in All Environments" | 2026-09-15 |
| 81 | JDK 28 GA | 9 Mar 2027 | https://openjdk.org/projects/jdk/28/ | "2027/03/09 General Availability" | updated 2026-12-01 |
| 82 | JDK 28 targeted JEPs | incl. 401 Value Objects (Preview), 543 Structured Concurrency (final), 540 Simple JSON API (Incubator) | same | "401: Value Objects (Preview) … 540: Simple JSON API (Incubator) … 543: Structured Concurrency" | updated 2026-12-01 |
| 83 | Oracle LTS cadence | next LTS Java 29, Sep 2027 | https://www.oracle.com/java/technologies/java-se-support-roadmap.html | "the next planned LTS release is Java 29 in September 2027." | updated 2026-10-20 |
| 84 | Oracle JDK 21 licence change | OTN from 20 Oct 2026 | same | "Oracle JDK 21 releases as of October 20, 2026, are available under the Java SE OTN license" | 2026-10-20 |
| 85 | Oracle JDK 25 free use | until updates after Sep 2028 | same | "Update releases of Oracle JDK 25 released after September of 2028 are planned to be offered under the Java SE OTN license" | 2026-10-20 |
| 86 | Oracle Premier support | 17: Sep 2026; 21: Sep 2028; 25: Sep 2030 | same | "17 (LTS) September 2021 September 2026**** September 2029****" | 2026-10-20 |
| 87 | Temurin LTS support | 25: at least Sep 2033; 21: Sep 2031; 17: Jan 2029; 11: Jan 2032; 8: Dec 2032 | https://adoptium.net/support/ | "Java 25 (LTS) Sep 2025 Nov 2026 jdk-25.0.5.1+2 Jan 2027 jdk-25.0.6 At least Sep 2033" | read 2026-12-03 |
| 88 | Temurin non-LTS | 26 EOSL Sep 2026; 27 ends Mar 2027 | same | "Java 26 Mar 2026 Aug 2026 jdk-26.0.2.1+1 EOSL [2] Sep 2026" | read 2026-12-03 |
| 89 | Maven current | 3.10.2 (2026-11-18); 3.9.16 maintained | https://maven.apache.org/docs/history.html | "The Apache Maven team maintains the last version of the last two series of GA releases. These are currently 3.10.2 and 3.9.16 ." | read 2026-12-03 |
| 90 | Maven 4 status | not GA; rc-7 needs Java 17 | same | "Maven 4.0+ (not yet GA) … 2026-09-24 4.0.0-rc-7 Java 17" | 2026-09-24 |
| 91 | Gradle current | 9.9.3 | https://services.gradle.org/versions/current | "version" : "9.9.3", "buildTime" : "20261127140414+0000" | 2026-11-27 |
| 92 | Gradle runtime JVM | 17 to 27 | https://docs.gradle.org/current/userguide/compatibility.html | "A JVM version between 17 and 27 is required to execute Gradle." | read 2026-12-03 |
| 93 | JUnit 6 baseline | Java 17, Kotlin 2.1 | https://junit.org/ | "JUnit 6 is the current generation of the JUnit testing framework … It requires Java 17 and Kotlin 2.1 or above" | read 2026-12-03 |
| 94 | JUnit 6.0.0 date | 30 Sep 2025 | https://docs.junit.org/current/release-notes/ | "6.0.0 Date of Release: September 30, 2025 Scope: Java 17 and Kotlin 2.1 baseline" | 2025-09-30 |
| 95 | JUnit latest | 6.1.3 (7 Aug 2026); 6.2.0-M1; 5.14.5 (27 Nov 2026) | same, plus https://docs.junit.org/5.14.5/release-notes/ | "6.1.3 Date of Release: August 7, 2026"; "5.14.5 Date of Release: November 27, 2026" | 2026-11-27 |
| 96 | Spring Boot support | 4.0.x OSS to 2026-12-31; 4.1.x to 2027-07-31; 4.2.x to 2027-12-31 | https://api.spring.io/projects/spring-boot/generations | 'name': '4.0.x', 'initialReleaseDate': '2025-11-30', … 'ossSupportEndDate': '2026-12-31' | read 2026-12-03 |
| 97 | Spring Framework support | 7.0.x OSS to 2027-07-31; 7.1.x to 2027-12-31 | https://api.spring.io/projects/spring-framework/generations | 'name': '7.1.x', 'initialReleaseDate': '2026-11-30', 'ossSupportEndDate': '2027-12-31' | read 2026-12-03 |
| 98 | Java secure coding: serialization filtering | apply filters | https://www.oracle.com/java/technologies/javase/seccodeguide.html | "For each context and use case, developers should construct and apply an appropriate filter." | "Last updated: November 2026" |
| 99 | Java secure coding: XML | restrict DTD inclusion | same | "Guideline 3-5 / INJECT-5: Restrict XML inclusion XML Document Type Definitions (DTDs) allow URLs to be defined as system entities" | Nov 2026 |
| 100 | JDK 11 removed Java EE modules | JEP 320 | https://openjdk.org/jeps/320 | "Remove the Java EE and CORBA modules from the Java SE Platform and the JDK." | Release 11 |
| 101 | JDK 17 strong encapsulation | JEP 403 | https://openjdk.org/jeps/403 | "It will no longer be possible to relax the strong encapsulation of internal elements via a single command-line option" | Release 17 |
| 102 | Jakarta namespace | javax → jakarta in EE 9 | https://jakarta.ee/news/jakarta-ee-9-released/ | "completing the transition from the use of the javax.* package namespace to jakarta.*" | 2020-12-08 |
| 103 | OpenRewrite migrate-java licence | Moderne Source Available License | https://raw.githubusercontent.com/openrewrite/rewrite-migrate-java/main/src/main/resources/META-INF/rewrite/java-version-25.yml | "Licensed under the Moderne Source Available License" | read 2026-12-03 |
| 104 | Kotlin latest | 2.5.0 | https://kotlinlang.org/docs/releases.html | "2.5.0 Released: December 2, 2026" | 2026-12-02 |
| 105 | Kotlin release plan | 2.5.20 Mar 2027; 2.6.0 Jun 2027 | same | "2.5.20 : Planned for March 2027 2.6.0 : Planned for June 2027" | read 2026-12-03 |
| 106 | Kotlin stdlib security window | 18 months per line from 2.4 | same | "Starting with Kotlin 2.4.0, the Kotlin standard library for the JVM has an 18–month support window for each release line." | read 2026-12-03 |
| 107 | Kotlin 2.4 / 2.5 support end | 3 Dec 2027 / 2 Jun 2028 | same | "2.5 December 2, 2026 June 2, 2028 2.5.0 2.4 June 3, 2026 December 3, 2027 2.4.21" | read 2026-12-03 |
| 108 | K2 default | since 2.0.0 | https://kotlinlang.org/docs/k2-compiler-migration-guide.html | "Starting with Kotlin 2.0.0, the Kotlin K2 compiler is enabled by default." | read 2026-12-03 |
| 109 | Kotlin/Wasm stable | 2.5.0 | https://kotlinlang.org/docs/whatsnew25.html | "The Kotlin 2.5.0 release is out and Kotlin/Wasm is Stable !" | 2026-12-02 |
| 110 | KMP platform stability | Android, iOS, JVM, JS Stable; Wasm listed Beta | https://kotlinlang.org/docs/multiplatform/supported-platforms.html | "Android Stable iOS Stable Desktop (JVM) Stable Server-side (JVM) Stable Web based on Kotlin/Wasm Beta" | read 2026-12-03 (contested with #109) |
| 111 | `GlobalScope` | delicate API | https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-global-scope/ | "This is a delicate API." | read 2026-12-03 |
| 112 | detekt compatibility | 1.23.8 built on Kotlin 2.0.21; 2.0.0-alpha.7 on Kotlin 2.4.21 | https://detekt.dev/docs/introduction/compatibility | "2.0.0-alpha.7 9.9.3 2.4.21 9.5.3 17 25" | read 2026-12-03 |
| 113 | Perl current | 5.44.0 | https://www.perl.org/get.html | "We recommend that you always run the latest stable version, currently 5.44.0." | read 2026-12-03 |
| 114 | Perl support | 5.44 and 5.42 full; 5.40 security only | https://perldoc.perl.org/perlpolicy | "5.44.x 2026-Jul-15 Full support (current stable) 5.42.x 2025-Jul-03 Full support (previous stable) 5.40.x 2024-Jun-09 Security fixes only" | read 2026-12-03 |
| 115 | Perl security window | 3 years from 5.x.0 | same | "we will provide "critical" security patches / releases for any major version of Perl whose 5.x.0 release was within the past three years." | read 2026-12-03 |
| 116 | Perl 5.44 named signature params | experimental | https://perldoc.perl.org/perl5440delta | "This feature is currently considered experimental" | 2026-07-15 |
| 117 | Perl 7 | original plan rejected | https://blogs.perl.org/users/psc/2022/05/what-happened-to-perl-7.html | "We have generally decided against doing this, rejecting the original Perl 7 plan." | 2022-05-25 |
| 118 | Perl::Critic / Perl::Tidy | 1.156 / 20260826 | https://fastapi.metacpan.org/v1/release/Perl-Critic and /Perl-Tidy | registry: 1.156, 2024-10-23; 20260826, 2026-08-25 | as listed |
| 119 | AI code security (secondary) | Java >70% failure rate | https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/ | "Veracode found Java to be the riskiest language for AI code generation, with a security failure rate over 70 percent." | 2025-07-30 |

## 4. Findings

### 4.1 Java

**Release and support status.** OpenJDK ships a feature release every six months. Oracle designates
an LTS every two years, and the current LTS is Java 25. The newest feature release is JDK 27
(15 Sep 2026); JDK 28 is due 9 Mar 2027 (#79, #81, #83). For Oracle Premier Support, a non-LTS
release is superseded as soon as the next one ships: JDK 26's support ended in Sep 2026 and JDK 27's
ends in Mar 2027 (#86). Temurin marks 26 as EOSL since Sep 2026 and supports LTS lines for "at least
four years" (#87, #88).

**Licensing.** This change matters to anyone pinning `oracle-jdk:21`. Oracle JDK 21 updates
released from 20 Oct 2026 are under the OTN licence, which is free only for personal and development
use. Oracle JDK 25 is free for all users until updates released after Sep 2028 (#84, #85). OpenJDK
builds (jdk.java.net, Temurin and others) are unaffected.

**What a new project should target.** **Java 25** is the newest LTS: it has the most vendor support
(Temurin to at least Sep 2033) and is the only Oracle JDK line currently free for production. Choose
**21** only when a dependency or platform pins it.

*Inference, not a quoted recommendation:* no primary source found says "target X". The advice above
is derived from the support dates.

**Features finalized in 21–27 that change idiomatic code** (from each JDK project page's JEP list):

| JDK | Finalized, changing everyday code |
|---|---|
| 21 | Record patterns (440), pattern matching for `switch` (441), virtual threads (444), sequenced collections (431) |
| 22 | Unnamed variables and patterns `_` (456), FFM API (454), multi-file source launch (458) |
| 23 | Markdown doc comments (467), ZGC generational by default (474) |
| 24 | Stream gatherers (485), Class-File API (484), Security Manager permanently disabled (486), virtual threads synchronize without pinning (491) |
| 25 | Scoped values (506), module import declarations (511), compact source files and instance `main` (512), flexible constructor bodies (513), compact object headers as an option (519), KDF API (510) |
| 26 | HTTP/3 for the HTTP client (517), Applet API removed (504), "Prepare to Make Final Mean Final" warnings (500) |
| 27 | G1 the default GC everywhere (523), compact object headers by default (534), post-quantum hybrid key exchange for TLS 1.3 (527) |

Still in preview or incubation in 27: structured concurrency (7th preview), lazy constants, primitive
types in patterns, PEM encodings and the Vector API. For 28, structured concurrency (543) and PEM
(542) are targeted as final, and Value Objects (401) as a preview.

**Build tools.**

- **Maven:** 3.10.2 is current, with 3.9.16 also maintained (#89). Maven 4 is at rc-7 and needs
  Java 17 (#90).
- **Gradle:** 9.9.3 is current (#91). It needs JVM 17–27 to run, and its toolchains support Java 27
  from 9.8.0 (#92). Gradle 9 itself came out on 31 Jul 2025. Gradle 10's date was not found.

**Static analysis and formatting** (Maven Central, latest release):

- Checkstyle 14.5.0 (2026-11-29)
- PMD 7.30.0 (2026-11-27)
- SpotBugs 4.10.5 (2026-10-12)
- Error Prone 2.53.0 (2026-11-18)
- NullAway 0.14.4 (2026-11-16)
- JSpecify 1.0.1 (2026-07-29)
- google-java-format **2.0.0** (2026-10-30, a new major; its changes were not read)
- palantir-java-format 2.103.0 (2026-10-27)
- Spotless Maven plugin 3.12.0

**JUnit.** JUnit 6 is "the current generation" (#93). 6.0.0 came out on 30 Sep 2025 with a Java 17
baseline, a single version number for Platform, Jupiter and Vintage, and JSpecify nullability (#94).
The latest release is 6.1.3, and 6.2.0-M1 is in milestone. The 5.14 line still gets bug-fix releases
(5.14.5, 27 Nov 2026) (#95). No published end date for JUnit 5 was found.

**OpenRewrite.** The `org.openrewrite.java.migrate.UpgradeToJava25` recipe exists. The
rewrite-migrate-java recipes are under the **Moderne Source Available License**, not Apache-2.0
(#103). docs.openrewrite.org recipe pages now redirect to codegenomeproject.org. The newest artifacts
found on Maven Central were dated Aug 2026 (rewrite-core 8.90.4, rewrite-migrate-java 3.42.1,
rewrite-maven-plugin 6.46.1); it is not verified whether newer releases are published elsewhere.

### 4.2 Kotlin

- **Version:** 2.5.0 came out on 2 Dec 2026 (#104). It makes Kotlin/Wasm Stable, enables the unused
  return value checker by default in check mode, makes name-based destructuring stable in
  only-syntax mode, adds Java 28 support, and puts Swift export in Beta (#109). 2.5.20 is planned
  for Mar 2027 and 2.6.0 for Jun 2027 (#105).
- **Support:** from 2.4.0, each release line gets an 18-month standard-library security window.
  2.4 ends 3 Dec 2027 (#106, #107).
- **K2:** the default since 2.0.0 (#108). The migration guide lists 2.0.0–2.5.0 as Stable.
- **Tooling:**
  - ktlint 1.8.0 (Maven Central `com.pinterest.ktlint:ktlint-cli`, 2025-11-14; no newer release
    found).
  - detekt 1.23.8 is the newest stable release but is built on Kotlin 2.0.21. 2.0.0-alpha.7
    (2026-11-29) moves to the `dev.detekt` group and is built on Kotlin 2.4.21 (#112).
  - Kover 0.9.11 (2026-09-29).
  - kotlinx.coroutines 1.11.0 (2026-05-07).
- **Coroutines guidance:** launch coroutines in a `CoroutineScope` that owns their lifecycle
  (structured concurrency). `GlobalScope` is marked `@DelicateCoroutinesApi` (#111). The
  coroutines-basics page: "To maintain structured concurrency, new coroutines can only be launched
  in a CoroutineScope that defines and manages their lifecycle."
- **Multiplatform:** Android, iOS, desktop and server JVM, and JS are Stable; watchOS and tvOS are
  Beta (#110). The stability page still lists Wasm as Beta while 2.5.0's release notes call it
  Stable. See section 9.

### 4.3 PHP

**Supported versions.** See #1–#8. PHP 8.6 is the newest release; PHP 9.0 is not mentioned on
php.net.

- PHP 8.4 features: property hooks, asymmetric visibility (`public private(set)`), `#[\Deprecated]`,
  `new` without parentheses, lazy objects, and the PDO driver subclasses (#14–#17). The subclasses
  are what `PDO::connect()` returns; that method name was not confirmed on the release page.
- PHP 8.5 features: the pipe operator, the URI extension, `clone()` with properties, `#[\NoDiscard]`,
  closures in constant expressions, and `array_first()`/`array_last()`. It deprecates backticks,
  non-canonical casts and `__sleep`/`__wakeup` (soft) (#9–#11).
- PHP 8.6 features: see #12 and #13. It also deprecates `return` in `finally`, the mbstring regex
  functions, `spl_object_hash()`, and custom session handlers without `create_sid()`/`validateId()`.

**Coding style.** PER-CS 3.1 is current (#19–#21). Its 3.1 changes include `clone()` always with
parentheses, `switch`/`case` rules, and pipe-operator layout. PHP-CS-Fixer offers `@PER-CS` (the
latest version it supports) and `@PER-CS3x0`. No `@PER-CS3x1` set was found on master (#22), so a
repository claiming "PER-CS 3.1 via PHP-CS-Fixer" is ahead of the tool.

**Tool versions:**

- PHPStan 2.3.7 (runs on PHP ^7.4|^8.0)
- Psalm 7.24.1
- Rector 2.9.2
- PHP-CS-Fixer 3.95.32 (#23–#26)

**Testing.**

- PHPUnit 13 needs PHP >= 8.4. Each major gets two years of bug fixes, and new majors arrive each
  February (PHPUnit 14 on 5 Feb 2027) (#27, #28).
- Pest 5 needs PHP ^8.4 and PHPUnit ^13.4.7 (#29).

**Composer.**

- 2.11.3 is current (#30).
- `composer audit` checks installed packages "against defined dependency policies" and also
  "detects abandoned packages and packages flagged as malware". It exits 1 on findings. Options:
  `--abandoned=ignore|report|fail`, `--ignore-severity`, `--format=table|plain|json|summary`
  ([CLI docs](https://getcomposer.org/doc/03-cli.md)).
- Blocking is on by default: advisories (2.9), malware (2.10), and a cooldown on newly published
  versions (2.11) (#31–#35).
- To bypass blocking: `--no-blocking` on `update` (`--no-security-blocking` is deprecated), or the
  `COMPOSER_NO_BLOCKING` environment variable.

**Frameworks.**

- Laravel 13 is current (13.45.0); see #36–#38. Laravel 14 is expected "every year (~Q1)", so in
  Q1 2027. That is inferred from the stated policy; no announced date was found.
- Symfony 8.2 is current; 7.4 is the LTS (#39, #40). Symfony 8.3 is planned for May 2027.

**WordPress.** WPCS 3.4.1 still requires PHP_CodeSniffer ^3.13.5 (#41), while PHPCS 4.0 has been out
since Sep 2025 (#42). Installing PHPCS 4 next to WPCS will not resolve.

### 4.4 Ruby

**Versions and support.** See #48–#51. Ruby's branch page gives no fixed support length; 3.4's and
4.0's EOL dates are "TBD". Ruby 4.0 patch releases come every two months (#51). Ruby releases
traditionally land on 25 December, but no source this run found states a 4.1 release date.

**Ruby 3.4** (25 Dec 2024):

- Prism is the default parser.
- `it` refers to a block parameter.
- Frozen-string ("chilled string") deprecation warnings appear only with `-W:deprecated`.
- YJIT performance work.
- Hash#inspect output changed.
- Happy Eyeballs v2 is on by default (#55, #56).

**Ruby 4.0** (25 Dec 2025):

- Ruby Box (experimental, `RUBY_BOX=1`) and ZJIT (`--zjit`; slower than YJIT, building it needs
  Rust 1.85.0+) (#52, #53).
- `Ractor::Port`; `Ractor.yield` and `Ractor#take` removed.
- `*nil` no longer calls `to_a`.
- Leading `||`/`&&` continue the previous line.
- `Set` is a core class (#54).
- ostruct, pstore and logger move to bundled gems; CGI is removed except `cgi/escape`.
- Bundled minitest 6.0.0; RubyGems and Bundler 4.0.3.
- `ObjectSpace._id2ref` is deprecated.
- Net::HTTP no longer sets a default `Content-Type`.

**Frozen string literal plan.** Bug #20205 proposed three phases: R0 warns under deprecation
warnings (done in 3.4), R1 warns always, R2 freezes by default. Its example mapping ("R1 be `3.7`
and R2 be `4.0`") was illustrative. Matz deferred the default switch (#57). As of the issue's 2026
comments, no release has been chosen for R1 or R2, and 4.0's NEWS says nothing about it. **Keep
`# frozen_string_literal: true` magic comments.**

**JIT.** YJIT is the production JIT; Ruby 4.1 adds mswin x64 support (#58). ZJIT is experimental in
4.0.

**Linters and types.** RuboCop 1.93.0; Standard 1.57.0 (#69, #70); rubocop-rails 2.38.0. RBS 4.2.0,
Steep 2.1.0 and Sorbet 0.6.x are actively released (#73). No primary statement on their relative
standing was sought.

**Rails 8.x.**

- 8.0 (7 Nov 2024) introduced Solid Queue, Solid Cache and Solid Cable (database-backed, replacing
  Redis), Kamal 2 and Thruster, Propshaft as the default asset pipeline, and the authentication
  generator (#63, #64).
- 8.1 (Oct 2025) added Active Job continuations, structured event reporting, local CI
  (`config/ci.rb`), markdown rendering, Kamal deploys without a registry, and deprecated
  associations (#65).
- Current gem versions: solid_queue 1.7.2, kamal 2.12.0, thruster 0.1.28.
- Rails 8.1 needs Ruby >= 3.2 (#61).

**Testing.**

- RSpec 3.13 is current; RSpec 4.0.0.beta1 came out on 18 Feb 2026 with no later beta (#71). No
  official announcement was found.
- Minitest 6 (6.0.0 on 17 Dec 2025, bundled with Ruby 4.0); 6.1.0 is the latest (#72).
- *Not researched in depth:* convention changes in Minitest 6 or RSpec 4. See section 9.

### 4.5 Security, by language

- **Java.**
  - Oracle's *Secure Coding Guidelines for Java SE*, document version 11.1, updated Nov 2026.
    Section 8: avoid serialization for security-sensitive classes (SERIAL-1); treat
    deserialization as object construction (SERIAL-3); filter untrusted serial data with
    serialization filters, context-specific since JDK 17 (SERIAL-6) (#98).
  - XXE: INJECT-5, "Restrict XML inclusion" (#99).
  - Dynamic SQL: INJECT-2, "Avoid dynamic SQL".
  - The Security Manager is permanently disabled from JDK 24 (JEP 486), so nothing can rely on it as
    a sandbox.
- **PHP.**
  - SQL: prepared statements (#45).
  - `unserialize()` must never see untrusted input, whatever `allowed_classes` says (#43).
  - Remote file inclusion: `allow_url_include` defaults off and is deprecated (#44).
  - Passwords: `password_hash()` with `PASSWORD_DEFAULT` (bcrypt today, so store the hash in 255
    bytes); cost default 12 since 8.4; the `salt` option is ignored since 8.0 (#18).
  - PHP 8.6 turns on secure session cookie defaults (#13).
- **Ruby and Rails.**
  - Mass assignment: Strong Parameters (`params.expect`/`permit`) (#66).
  - `Marshal.load` on untrusted data can lead to remote code execution (#67).
  - `Psych.load` has been safe by default since Psych 4; `unsafe_load` is the explicit escape
    hatch (#68).
  - The Rails Security Guide covers sessions, CSRF, redirection and files, injection (SQL, XSS,
    command, header), unsafe query generation, security headers, and dependency CVEs.
  - Recent advisories: Ruby on 18 Nov 2026 ("multiple vulnerabilities in Regexp and String case
    conversion"); Rails 8.0.5.2 and 8.1.4.1 on 4 Nov 2026.

### 4.6 Perl

- **Current:** 5.44.0 (track start 15 Jul 2026). It adds named signature parameters
  (experimental), multi-variable `foreach` with ref aliases, an `enhanced_xx` regex feature,
  Unicode 17, and three CVE fixes (#113, #116).
- **Support:** the two newest series get full support (5.44, 5.42). 5.40 gets security fixes only.
  Security cover is "within the past three years" of a 5.x.0 release (#114, #115), so 5.40, released
  2024-06-09, should drop around June 2027. That date is inferred from the policy.
- **Perl 7:** the original plan was rejected in 2022. A future 7.0 would keep Perl 5 compatibility
  by default, with `use v7;` to opt in (#117). No 2026 change was found.
- **Tools:** Perl::Critic 1.156 (Oct 2024; no newer release); Perl::Tidy 20260826 (#118).
- **Modernize versus rewrite:** not found in a primary source. The Perl project publishes no
  guidance on this.

### 4.7 Legacy upgrades

- **Java 8 to 21 or 25.** The usual breakages:
  - JDK 11 removed the Java EE and CORBA modules (JAXB, JAX-WS, javax.annotation) (#100); add them
    back as dependencies.
  - JDK 16–17 strongly encapsulate internals with no single opt-out flag (#101).
  - The Security Manager is disabled (JDK 24, JEP 486).
  - New integrity warnings arrive for JNI (JEP 472), `sun.misc.Unsafe` memory access (JEP 498) and
    final-field mutation (JEP 500).
  - Moving to Jakarta EE 9+, which Spring Boot 3+ requires, changes every `javax.*` EE import to
    `jakarta.*` (#102). The Spring Boot 3 requirement comes from general knowledge and was not
    re-sourced this run.
  - Tooling: OpenRewrite `UpgradeToJava21`/`UpgradeToJava25` (note its licence, #103) and the Eclipse
    Transformer for binaries (cited secondhand).
- **PHP 5 or 7 to 8.x.** PHP 8.0's string-to-number comparison change is the classic silent
  breakage (#46). Rector's advice is to raise `withPhpLevel()` "one step at a time" and then switch
  to `withPhpSets()` (#47). PHPUnit majors map to PHP floors (PHPUnit 9 for 7.3, 10 for 8.1, 11 for
  8.2, 12 for 8.3, 13 for 8.4), so the test runner usually moves in steps alongside PHP (#27).
- **Ruby 2.x to 3.x or 4.0.** Ruby 3.0 separated keyword arguments from positional ones: "code that
  prints a warning on Ruby 2.7 won't work"
  ([3.0.0 announcement](https://www.ruby-lang.org/en/news/2020/12/25/ruby-3-0-0-released/),
  2020-12-25). For 4.0, see its compatibility list in 4.4. Gems that moved to bundled gems
  (ostruct, logger, pstore) must now be declared in the Gemfile.
- **Rails.** The upgrade guide says to "move slowly, one minor version at a time", to upgrade Ruby
  first and Rails separately, and to get test coverage first
  ([upgrading guide](https://guides.rubyonrails.org/upgrading_ruby_on_rails.html)).

### 4.8 Mistakes AI assistants make

The one external study found is secondary (Veracode, 30 Jul 2025). In 45 percent of its test cases,
LLMs introduced OWASP-class vulnerabilities. Java was riskiest at over 70 percent, and XSS (CWE-80)
and log injection (CWE-117) went unsecured in 86 percent and 88 percent of cases (#119). The
language-specific items in section 7 are derived from the primary sources above, not from a study
of assistants.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| PHPStan | PHP static analysis | 2.3.7 | 2026-11-19 | `composer require --dev phpstan/phpstan` → `vendor/bin/phpstan analyse` | `phpstan.neon` / `phpstan.dist.neon` | Packagist |
| Psalm | PHP static analysis | 7.24.1 | 2026-11-29 | `composer require --dev vimeo/psalm` → `vendor/bin/psalm` | `psalm.xml` | Packagist |
| Rector | PHP automated refactoring/upgrades | 2.9.2 | 2026-11-24 | `composer require --dev rector/rector` → `vendor/bin/rector process --dry-run` | `rector.php` | Packagist; getrector.com |
| PHP-CS-Fixer | PHP formatter | 3.95.32 | 2026-11-17 | `composer require --dev friendsofphp/php-cs-fixer` → `vendor/bin/php-cs-fixer fix --dry-run --diff` | `.php-cs-fixer.dist.php` | Packagist; ruleSets index |
| PHP_CodeSniffer | PHP style checker | 4.0.4 (WPCS needs 3.13.x) | 2026-08-06 | `composer require --dev squizlabs/php_codesniffer` → `vendor/bin/phpcs` | `phpcs.xml.dist` | Packagist |
| WPCS | WordPress coding standards | 3.4.1 | 2026-07-27 | `composer require --dev wp-coding-standards/wpcs` | `phpcs.xml.dist` | Packagist |
| PHPUnit | PHP tests | 13.4.8 | 2026-11-19 | `composer require --dev phpunit/phpunit` → `vendor/bin/phpunit` | `phpunit.xml.dist` | phpunit.de; Packagist |
| Pest | PHP tests | 5.3.7 | 2026-11-16 | `composer require --dev pestphp/pest` → `vendor/bin/pest` | `tests/Pest.php` | Packagist |
| Composer | PHP dependencies + audit | 2.11.3 | 2026-11-24 | `composer audit` | `composer.json` (`config.policy`) | getcomposer.org |
| RuboCop | Ruby linter/formatter | 1.93.0 | 2026-11-25 | `bundle add rubocop --group development` → `bundle exec rubocop` | `.rubocop.yml` | RubyGems |
| Standard | Ruby linter (zero-config RuboCop) | 1.57.0 | 2026-10-05 | `bundle exec standardrb` | `.standard.yml` | RubyGems |
| RSpec | Ruby tests | 3.13.x (core 3.13.7); 4.0.0.beta1 | 2026-11-06 | `bundle exec rspec` | `.rspec`, `spec/spec_helper.rb` | RubyGems |
| Minitest | Ruby tests | 6.1.0 | 2026-11-06 | `bundle exec rake test` / `bin/rails test` | — | RubyGems |
| Sorbet | Ruby type checker | 0.6.13739 | 2026-12-03 | `bundle exec srb tc` | `sorbet/config` | RubyGems |
| RBS / Steep | Ruby signatures / checker | 4.2.0 / 2.1.0 | 2026-08-23 / 2026-08-27 | `bundle exec steep check` | `Steepfile`, `sig/` | RubyGems |
| Brakeman | Rails security scanner | 8.1.1 | 2026-11-20 | `bundle exec brakeman` | `config/brakeman.yml` | RubyGems |
| bundler-audit | Gem advisory check | 0.9.3 | 2025-11-28 | `bundle exec bundle-audit check --update` | `.bundler-audit.yml` | RubyGems |
| Kamal | Rails deploy | 2.12.0 | 2026-06-18 | `kamal deploy` | `config/deploy.yml` | RubyGems |
| Maven | Java build | 3.10.2 (4.0.0-rc-7 preview) | 2026-11-18 | `mvn verify` / `./mvnw` | `pom.xml` | maven.apache.org |
| Gradle | JVM build | 9.9.3 | 2026-11-27 | `./gradlew build` | `build.gradle(.kts)`, `settings.gradle(.kts)` | services.gradle.org |
| JUnit | JVM tests | 6.1.3 (5.14.5) | 2026-08-07 | `org.junit:junit-bom` | — | docs.junit.org |
| Checkstyle | Java style | 14.5.0 | 2026-11-29 | maven-checkstyle-plugin | `checkstyle.xml` | Maven Central |
| PMD | Java static analysis | 7.30.0 | 2026-11-27 | maven-pmd-plugin / `pmd check` | ruleset XML | Maven Central |
| SpotBugs | Java bytecode analysis | 4.10.5 | 2026-10-12 | spotbugs-maven-plugin | `spotbugs-exclude.xml` | Maven Central |
| Error Prone | javac bug checker | 2.53.0 | 2026-11-18 | javac plugin `-Xplugin:ErrorProne` | compiler args | Maven Central |
| NullAway | Null checking (Error Prone plugin) | 0.14.4 | 2026-11-16 | `-XepOpt:NullAway:AnnotatedPackages=…` | compiler args | Maven Central |
| google-java-format | Java formatter | 2.0.0 | 2026-10-30 | via Spotless | — | Maven Central |
| palantir-java-format | Java formatter | 2.103.0 | 2026-10-27 | via Spotless | — | Maven Central |
| OpenRewrite (migrate-java) | Automated Java migrations | rewrite-migrate-java 3.42.1 (newest on Central) | 2026-08-19 | `mvn org.openrewrite.maven:rewrite-maven-plugin:run -Drewrite.activeRecipes=org.openrewrite.java.migrate.UpgradeToJava25` (command form not re-verified) | `rewrite.yml` | Maven Central; recipe YAML |
| Kotlin | Compiler | 2.5.0 | 2026-12-02 | `kotlin("jvm") version "2.5.0"` | `build.gradle.kts` | kotlinlang.org |
| ktlint | Kotlin linter/formatter | 1.8.0 | 2025-11-14 | `ktlint` CLI | `.editorconfig` | Maven Central |
| detekt | Kotlin static analysis | 1.23.8 stable; 2.0.0-alpha.7 | 2025-02-21 / 2026-11-29 | Gradle plugin | `detekt.yml` | detekt.dev; Maven Central |
| Kover | Kotlin coverage | 0.9.11 | 2026-09-29 | Gradle plugin `org.jetbrains.kotlinx.kover` | `build.gradle.kts` | Maven Central |
| Perl::Critic | Perl static analysis | 1.156 | 2024-10-23 | `cpanm Perl::Critic` → `perlcritic` | `.perlcriticrc` | MetaCPAN |
| Perl::Tidy | Perl formatter | 20260826 | 2026-08-25 | `cpanm Perl::Tidy` → `perltidy` | `.perltidyrc` | MetaCPAN |

## 6. Changing in the next 12 months

| Date | What | Source |
|---|---|---|
| **2026-12-31** | **PHP 8.2 EOL**; PHP 8.4 moves to security-only | #2, #4 |
| **2026-12-31** | **Spring Boot 4.0.x OSS support ends** | #96 |
| 2027-01 (third Tuesday) | Quarterly JDK updates (25.0.6, 21.0.14, 17.0.22) | #87 |
| 2027-02-05 | PHPUnit 14 released; PHPUnit 12 bug-fix support ends | #27 |
| 2027-02-24 | Laravel 12 security support ends | #37 |
| 2027-03-09 | JDK 28 GA; JDK 27 support ends (Oracle Mar 2027; Temurin end of availability Mar 2027) | #81, #86, #87 |
| 2027-03 | Kotlin 2.5.20 | #105 |
| ~2027-Q1 | Laravel 14 (inferred from yearly ~Q1 policy) | #36 |
| **2027-03-31 (expected)** | **Ruby 3.3 EOL** | #48 |
| 2027-05 | Symfony 8.3 | symfony.com/releases |
| ~2027-06 | Perl 5.40 leaves the 3-year security window (inferred) | #115 |
| 2027-06 | Kotlin 2.6.0 | #105 |
| 2027-07 | Symfony 8.2 support ends | #39 |
| 2027-07-31 | Spring Boot 4.1.x and Spring Framework 7.0.x OSS end | #96, #97 |
| 2027-09 | **Java 29 (next LTS)** | #83 |
| 2027-10-10 | Rails 8.1 security support ends | #60 |
| 2027-12-03 | Kotlin 2.4 line security support ends | #107 |
| 2027-12-31 | PHP 8.3 EOL; PHP 8.5 leaves active support; Spring Boot 4.2.x OSS ends | #3, #5, #96 |
| Not dated | Ruby 4.1.0 (only preview1 so far); Rails 8.2; Maven 4.0.0 GA; RSpec 4.0; detekt 2.0 GA; frozen-string-literal default in Ruby | — |

Announced breaking changes still in the pipeline:

- JDK 28 deprecates the macOS/x64 port for removal (JEP 541) and makes Shenandoah generational by
  default (535).
- PHP 8.6 deprecations become removals in a later major.
- Composer's deprecated `audit.*` keys are to be removed. No date was found.

## 7. Common mistakes

Items 1–12 come from the primary sources above. Item 13 is from a secondary study.

1. **Recommending PHPUnit 12 or Pest 4 for a new project.** PHPUnit 13 and Pest 5 are current, and
   Pest 5 needs PHP 8.4 (#27, #29).
2. **Writing `function f(Foo $x = null)`.** Implicitly nullable types are deprecated since PHP 8.4;
   write `?Foo $x = null` (#17).
3. **Hand-rolling bcrypt costs or salts.** The `salt` option is ignored since 8.0, and the cost
   default is already 12 (#18).
4. **Pairing WPCS 3.x with PHP_CodeSniffer 4.** The constraint is `^3.13.5` (#41).
5. **Assuming PHP-CS-Fixer implements PER-CS 3.1.** No `@PER-CS3x1` set was found (#22).
6. **Assuming Composer needs `composer audit` in CI to stop vulnerable installs.** Blocking is on by
   default since 2.9. The opposite mistake is setting `--no-blocking` globally to "fix" CI (#31–#34).
7. **Calling `YAML.unsafe_load` or `Marshal.load` on input**, or assuming `YAML.load` deserializes
   arbitrary objects. Since Psych 4 it does not (#67, #68).
8. **Removing `# frozen_string_literal: true` "because Ruby 4.0 freezes literals".** It does not
   (#57).
9. **Recommending ZJIT for production.** The Ruby 4.0 release notes advise against it (#53).
10. **Mixing `javax.*` and `jakarta.*` EE imports** in Spring Boot 3+/4 code (#102).
11. **Telling users Oracle JDK 21 is free in production.** Updates released from 20 Oct 2026 are
    OTN-licensed (#84).
12. **Assuming Maven 4 is GA, or that OpenRewrite's migration recipes are Apache-2.0** (#90, #103).
13. **Java is the riskiest language for LLM-generated code** in Veracode's test (secondary, #119).
    XSS and log injection are the classes most often left open.

## 8. Sources and licences

"Quote?" means brief quotation with a citation, which an Apache-2.0 repository may do under fair-use
or quotation norms whatever the licence. "Adapt code?" means copying or modifying examples into this
repository.

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| PHP Manual (php.net/manual) | CC BY 3.0 ("This material may be distributed only subject to the terms and conditions set forth in the Creative Commons Attribution 3.0 License or later") | Yes | Yes | Yes, with attribution | "© The PHP Documentation Group, CC BY 3.0", plus a link |
| php.net site pages (releases, supported-versions) | Site terms: "view, download and print"; no open licence | Brief | Yes | No; rewrite examples | Cite URL |
| PHP-FIG PER-CS / PSR-12 | Not found (footer "© PHP Framework Interop Group"; GitHub LICENSE not reachable) | Brief | Yes | Code-style snippets: treat as unlicensed; write your own | Cite URL |
| getcomposer.org docs; blog.packagist.com | Not verified (docs live in the Composer repo, MIT, unconfirmed); blog © Packagist Conductors | Brief | Yes | Write your own | Cite URL |
| phpunit.de | © Sebastian Bergmann | Brief | Yes | No | Cite URL |
| laravel.com docs; symfony.com | Not verified | Brief | Yes | Write your own | Cite URL |
| getrector.com | Not verified | Brief | Yes | Config snippets are trivial; write your own | Cite URL |
| Packagist / RubyGems / Maven Central / MetaCPAN / services.gradle.org metadata | Facts (version numbers, dates) | n/a | Yes | n/a | Cite registry URL |
| ruby-lang.org news and branches | Not confirmed; footer links to the Ruby License | Brief | Yes | Write your own | Cite URL |
| docs.ruby-lang.org (NEWS, Marshal, Psych) | Generated from Ruby source; Ruby's licence (Ruby License / BSD-2-Clause) is likely but not confirmed on the page | Brief | Yes | Only with Ruby-licence attribution once confirmed | Cite URL |
| bugs.ruby-lang.org | Individual comment authors' copyright | Brief | Yes | No | Cite note number |
| Rails Guides (guides.rubyonrails.org) | CC BY-SA 4.0 (confirmed in footer) | Yes | Yes | Adapted text or snippets inherit ShareAlike, which an Apache-2.0 repository cannot impose, so prefer paraphrase and original examples | "Rails Guides, CC BY-SA 4.0", plus a link |
| rubyonrails.org (maintenance, blog) | Not verified | Brief | Yes | No | Cite URL |
| openjdk.org project pages and JEPs | Site © Oracle; footer "License: GPLv2" refers to the code, not page prose | Brief | Yes | JEP code samples: write your own | Cite JEP number and URL |
| Oracle Java SE Support Roadmap; Secure Coding Guidelines | Oracle copyright, terms of use | Brief | Yes | No | Cite URL and document version |
| adoptium.net | Docs "open source" per page; exact licence not confirmed (Eclipse sites are often EPL-2.0) | Brief | Yes | n/a | Cite URL |
| maven.apache.org | Apache-2.0 (ASF) | Yes | Yes | Yes | ASF NOTICE practice: cite URL |
| docs.gradle.org | Not verified | Brief | Yes | Write your own | Cite URL |
| junit.org / docs.junit.org | Not verified (JUnit code is EPL-2.0) | Brief | Yes | Write your own | Cite URL |
| api.spring.io generations | Facts | n/a | Yes | n/a | Cite URL |
| kotlinlang.org docs and API docs | Not verified this run (the kotlin-web-site repo has historically been Apache-2.0) | Brief | Yes | Yes only after confirming Apache-2.0; then keep notices | Cite URL |
| detekt.dev | Not verified (detekt code is Apache-2.0) | Brief | Yes | Write your own | Cite URL |
| OpenRewrite rewrite-migrate-java recipes | Moderne Source Available License (confirmed in file header) | Brief | Yes | **No**; do not vendor recipe YAML | Cite URL |
| perldoc.perl.org (perlpolicy, perldelta) | Perl documentation, typically under Perl's terms (Artistic or GPL); not confirmed on page | Brief | Yes | Write your own | Cite URL |
| perl.org | Not verified | Brief | Yes | n/a | Cite URL |
| blogs.perl.org (PSC) | Author copyright | Brief | Yes | No | Cite URL |
| jakarta.ee news | Not verified (Eclipse Foundation) | Brief | Yes | n/a | Cite URL |
| Veracode press release (secondary) | Veracode copyright | Brief | Yes | n/a | "Veracode, 2025 GenAI Code Security Report (secondary)" |

## 9. Not found, contested, not covered

**Not found.**

- The publication date of PER Coding Style 3.1. GitHub's release page lists 3.0.0 (14 Jul, year not
  shown) as the newest tag; the website serves 3.1 with a 3.0→3.1 migration document.
- PHP-FIG's licence for PER and PSR text.
- A Ruby 4.1.0 release date. Christmas is customary, but no source states it.
- A Rails 8.2 release date or beta.
- Maven 4 GA date.
- Gradle 10 date.
- An end-of-support date for JUnit 5.
- The RSpec 4 release plan or announcement.
- Primary guidance on whether to modernize or rewrite Perl.
- The exact Spring Boot 4.0.0 day; spring.io gives the month, Nov 2025.
- What changed in google-java-format 2.0.0.
- ktlint releases after 1.8.0 (Nov 2025).
- Why OpenRewrite artifacts on Maven Central stop at Aug 2026.

**Contested.**

- **Kotlin/Wasm stability:** "Kotlin/Wasm is Stable" in the 2.5.0 release notes (2 Dec 2026),
  against "Web based on Kotlin/Wasm Beta" on the KMP platform-stability page, read the same day.
  The stability page probably lags; it was not resolved.
- **Rails support windows:** the maintenance page puts 8.1's bug-fix end at 10 Oct 2026, which
  leaves no Rails series in bug-fix support while 8.2 is unreleased. This was read as stated and
  not cross-checked against a release-team post.
- **Maven 4.0.0-rc-7 date:** 2026-09-24 on Maven's history page, against a POM `Last-Modified` of
  2026-09-21. The upload preceded the announcement.

**Not covered** (time, in the priority order given):

- Minitest 6 and RSpec 4 convention changes.
- Sorbet versus RBS standing.
- RuboCop's new-cop policy.
- Spring Boot 4 migration specifics (Jackson 3, JSpecify).
- Gradle 9 breaking changes.
- Error Prone and NullAway JDK requirements.
- Kotlin coroutines 1.11 changes.
- PHP 8.6 migration-guide details beyond the release page.
- Laravel 13 features.
- Symfony 8 BC breaks.
- Perl perltidy and perlcritic recommended profiles.
- Java 8 upgrade specifics beyond the JEPs cited (Nashorn removal, TLS and cipher changes).
- Studies of AI assistants other than Veracode.
