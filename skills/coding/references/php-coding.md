# PHP coding

Read this for writing, reviewing or fixing PHP 8: which branch to target and when it ends,
Composer, `strict_types`, PER Coding Style, PHPStan, Psalm and Rector, PHPUnit and Pest,
Composer's blocking, the security calls that bite, and Laravel and Symfony versions.

Errors are `error-handling`'s, `Throwable` included (fact `eh-php-throwable`); Monolog
`logging-libraries`'; test design the testing skill's; lockfiles and invented packages
`security`'s `supply-chain-security`; HTML output `web-security`'s; input `input-handling`'s.

## Rules

1. **Target a supported branch, and declare it.** 8.2's security support ends on 2026-12-31,
   the day 8.4 leaves active support (fact `php-branches`); start new work on 8.5 or 8.6. Each
   branch gets two years of fixes, then two of security fixes (fact `php-support-policy`). Set
   `require.php` to the oldest version you test, and `config.platform.php` to production's.
2. **Composer for dependencies and autoloading:** PSR-4 under `src/`, tools in `require-dev`,
   run from `vendor/bin`. An application commits `composer.lock`.
3. **`declare(strict_types=1);` in every file, and a type on every parameter, return and
   property.** It covers calls made from that file only (fact `php-strict-types`). Write
   `?Foo $x = null`: the implicit form is deprecated since 8.4 (fact `php-84`).
4. **Format to PER Coding Style, checked in CI.** PER-CS 3.1 replaces PSR-12 (fact
   `php-per-cs`); PHP-CS-Fixer's newest versioned set is `@PER-CS3x0` (fact `php-cs-fixer-per`).
5. **PHPStan 2 or Psalm 7 in CI, at a level raised over time.** PHPStan's levels run 0 to 10,
   default 0 (fact `php-phpstan-levels`); a baseline holds old errors while new code meets the
   level. Upgrade with Rector 2, one PHP level at a time (fact `php-rector-level`).
6. **Test with PHPUnit 13 or Pest 5,** both needing 8.4 (facts `php-phpunit`, `php-pest`,
   `tp-php-tools`); on 8.3, PHPUnit 12, whose bug fixes end on 2027-02-05.
7. **Leave Composer's blocking on.** Advisories and malware are blocked by default; a cooldown on
   new releases is opt-in (facts `php-composer-blocking`, `php-composer-policy`). Ignore one
   advisory by ID with a reason, never `--no-blocking` in CI.
8. **Outside data goes through prepared statements, JSON and `password_hash()`,** never
   string-built SQL, `unserialize()` or a hand-made hash (Security, below).

### Versions

| Branch | Released | Active support | Security support |
|---|---|---|---|
| 8.2 | 2022-12-08 | Ended | Ends 2026-12-31 |
| 8.3 | 2023-11-23 | Ended | Ends 2027-12-31 |
| 8.4 | 2024-11-21 | Ends 2026-12-31 | Ends 2028-12-31 |
| 8.5 | 2025-11-20 | Ends 2027-12-31 | Ends 2029-12-31 |
| 8.6 | 2026-11-19 | Ends 2028-12-31 | Ends 2030-12-31 |

8.1 and older have ended. 8.4 brought property hooks and asymmetric visibility (fact `php-84`);
8.5 the pipe operator `|>` and a URI extension, deprecating backticks (fact `php-85`); 8.6
partial function application and `clamp()`, deprecating `return` in `finally`, and turns on
strict session IDs, HttpOnly cookies and `SameSite=Lax` by default (fact `php-86`).

### The project and its tools

```json
{
    "name": "example/tool",
    "type": "project",
    "require": {"php": ">=8.4"},
    "require-dev": {
        "friendsofphp/php-cs-fixer": "^3.95",
        "phpstan/phpstan": "^2.3",
        "phpunit/phpunit": "^13.5"
    },
    "autoload": {"psr-4": {"Example\\Tool\\": "src/"}},
    "autoload-dev": {"psr-4": {"Example\\Tool\\Tests\\": "tests/"}},
    "config": {"platform": {"php": "8.4.0"}, "sort-packages": true}
}
```

The CI steps, each failing on a finding:

```sh
composer validate --strict
composer install --no-interaction --no-progress
vendor/bin/php-cs-fixer fix --dry-run --diff
vendor/bin/phpstan analyse --no-progress
vendor/bin/phpunit
```

On 2026-12-03: PHPStan 2.3.7, Psalm 7.24.1, Rector 2.9.2, Composer 2.11.3 (fact
`php-tool-versions`). `rector process --dry-run` shows a change before it's made.

### Types and comparisons

- **8.0 changed loose comparison:** `0 == "foo"` was `true`, and is `false` (fact
  `php-80-compare`). Use `===` unless a conversion is meant.
- **Without `strict_types`, `"5"` passes to an `int` parameter.** The declaration comes
  first in the file, as in the example under Security.

### Security

- **SQL:** prepared statements with bound values (fact `php-sql-prepared`); a table or column
  name can't be bound, so pick it from a fixed list.
- **`unserialize()` never sees outside input,** whatever `allowed_classes` says (fact
  `php-unserialize`): use `json_decode()` with `JSON_THROW_ON_ERROR`.
- **Passwords:** `password_hash($p, PASSWORD_ARGON2ID)` where the build has it. `PASSWORD_DEFAULT`
  is bcrypt, which cuts off at 72 bytes, so refuse longer ones (fact `php-password-hash`). Then
  `password_verify()` and `password_needs_rehash()`, a 255-byte column, no `salt`. Tokens come from
  `random_bytes()`.
- **Commands:** `proc_open()` with an array runs no shell (fact `php-proc-open`); otherwise
  `escapeshellarg()` on each argument.
- **Output:** `htmlspecialchars()`, or the template engine's escaping, left on.

```php
<?php

declare(strict_types=1);

function findUser(PDO $db, string $email): ?array
{
    $statement = $db->prepare('SELECT id, name FROM users WHERE email = ?');
    $statement->execute([$email]);
    $row = $statement->fetch(PDO::FETCH_ASSOC);

    return $row === false ? null : $row;
}
```

### Frameworks

Laravel 13 runs on 8.3 to 8.5, each release with two years of security fixes (fact
`php-laravel`). Symfony 8.2 needs 8.4; 7.4 is its long-term release, with security fixes to
November 2029 (fact `php-symfony`). Use the framework's validation, escaping and CSRF tokens.

## Mistakes

- **PHPUnit 12 or Pest 4 for a new project.**
- **`function f(Foo $x = null)`,** deprecated since 8.4.
- **`mysql_query()`,** gone since 7.0, or SQL joined with `.`.
- **A `salt` for `password_hash()`, or `md5()` and `sha1()` for passwords.**
- **"PER-CS 3.1 through PHP-CS-Fixer":** no 3.1 set exists yet.
- **`composer audit` added "to stop vulnerable installs",** which blocking already does, or
  `--no-blocking` added to clear a red build, turning every policy off.
- **`unserialize()` on a cookie or a form field,** or testing on the developer's PHP, not the
  declared floor.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Supported branch | `require.php`, `config.platform.php`, the CI matrix or image naming 8.2 or older | `GAP`; `BLOCKER` once ended | 8.4 or later (fact `php-branches`) |
| Strict types | Files without `declare(strict_types=1)` | `GAP` | Add it, tests run |
| Static analysis | No PHPStan or Psalm in CI, or no level set | `GAP` | A level that passes, and a baseline |
| Format | No `--dry-run` style check in CI | `GAP` | PHP-CS-Fixer `@PER-CS`, or PHP_CodeSniffer |
| Blocking off | `--no-blocking`, `COMPOSER_NO_BLOCKING`, `"block": false` | `DRIFT` | Remove it; ignore one advisory |
| Old keys | `audit.block-insecure` | `DRIFT` | `policy.advisories.block` |
| Unsafe calls | `unserialize(`, `mysql_`, backticks, `md5(` on passwords, SQL joined with `.` | `BLOCKER` on outside input, else `GAP` | Security, above |

```sh
git grep -nE 'unserialize\(|mysql_[a-z_]+\(|`[^`]*\$|md5\(\$_|->query\(".*\$' -- '*.php'
git grep -L -F 'declare(strict_types=1)' -- '*.php'
```

## Why

**1. A supported branch.** An ended branch gets no fixes, even for a remote exploit. Cost: a
yearly step, small with Rector and a test run clean of deprecations. Otherwise: a library
supports the oldest branch its users run, tested on each.

**2. Composer and PSR-4.** One autoloader replaces `require_once` chains. Cost: a `vendor/` to
install. Otherwise: a one-file script with no dependencies stands alone.

**3. Strict types.** Coercion turns `"12abc"` into a value far from the bug. Cost: callers that
relied on it fail loudly once. Otherwise: add it a file at a time in old code, tests first.

**4. PER-CS.** PSR-12 predates enums, readonly properties and the pipe operator. Cost: one large
reformat, in a change of its own. Otherwise: WordPress and Drupal code keeps its own standard
through PHP_CodeSniffer.

**5. Static analysis.** PHP checks types only at run time, on the paths a test reaches. A
baseline raises the bar for new code without fixing all the old first; the old errors stay
until worked down. PHPStan and Psalm find much the same: pick one.

**6. PHPUnit 13 or Pest 5.** Pest runs on PHPUnit: the choice is syntax. Both need 8.4.

**7. Composer's blocking.** It stops a known-bad release entering the lock at update, before any
CI step runs. Cost: an update can fail until an advisory is reviewed. A cooldown adds a wait for
new releases; its period is `supply-chain-security`'s call.

**8. The security calls.** `unserialize()` can run code through magic methods, and string-built
SQL is injection; the manual says so of both, and the safe form costs a line.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `php-support-policy` | Two years' full support, then two of security fixes | [Supported versions](https://www.php.net/supported-versions.php) | "fully supported for two years" and "two additional years for critical security issues only" | 2026-12-03 | 2027-06-03 |
| `php-branches` | 8.2's security support ends 2026-12-31, 8.3's 2027-12-31; 8.4's active support ends 2026-12-31; 8.6 released 2026-11-19 | [Supported versions](https://www.php.net/supported-versions.php) | "8.2 8 Dec 2022" and "8.4 21 Nov 2024" and "8.6 19 Nov 2026" | 2026-12-03 | 2027-03-03 |
| `php-84` | 8.4: hooks, asymmetric visibility; implicit nullable deprecated | [PHP 8.4](https://www.php.net/releases/8.4/en.php) | "Property hooks provide support for computed properties" and "Implicitly nullable parameter types are now deprecated." | 2026-12-03 | 2027-12-03 |
| `php-85` | 8.5: pipe operator, URI extension; backticks deprecated | [PHP 8.5](https://www.php.net/releases/8.5/en.php) | "enables chaining callables left-to-right" and "built-in URI extension" and "The backtick operator as an alias for shell_exec() has been deprecated." | 2026-12-03 | 2027-12-03 |
| `php-86` | 8.6: partial application, `clamp()`, safer sessions; `return` in `finally` deprecated | [PHP 8.6](https://www.php.net/releases/8.6/en.php) | "using ? and ... placeholders" and "session.cookie_samesite is set to Lax" and "Using return inside a finally block is now deprecated" | 2026-12-03 | 2027-12-03 |
| `php-strict-types` | Strict typing covers calls from its own file | [Type declarations](https://www.php.net/manual/en/language.types.declarations.php) | "applies to function calls made from within the file with strict typing enabled" | 2026-12-03 | 2027-12-03 |
| `php-80-compare` | 8.0 changed number-to-string comparison | [Migrating to 8.0](https://www.php.net/manual/en/migration80.incompatible.php) | "now work by casting the number to string and comparing the strings" | 2026-12-03 | 2027-12-03 |
| `php-per-cs` | PER Coding Style 3.1 replaces PSR-12 | [PER-CS](https://www.php-fig.org/per/coding-style/) | "PER Coding Style 3.1" and "extends, expands and replaces PSR-12" | 2026-12-03 | 2027-06-03 |
| `php-cs-fixer-per` | PHP-CS-Fixer's newest versioned PER set is 3.0 | [Rule sets](https://raw.githubusercontent.com/PHP-CS-Fixer/PHP-CS-Fixer/master/doc/ruleSets/index.rst) | "@PER-CS3x0 <./PER-CS3x0.rst>" | 2026-12-03 | 2027-03-03 |
| `php-phpstan-levels` | PHPStan: levels 0 to 10, default 0 | [Rule levels](https://phpstan.org/user-guide/rule-levels) | "0 is the loosest and 10 is the strictest" and "The default level is 0." | 2026-12-03 | 2027-06-03 |
| `php-tool-versions` | PHPStan 2.3.7, Psalm 7.24.1, Rector 2.9.2, Composer 2.11.3 | [phpstan](https://repo.packagist.org/p2/phpstan/phpstan.json), [psalm](https://repo.packagist.org/p2/vimeo/psalm.json), [rector](https://repo.packagist.org/p2/rector/rector.json), [composer](https://repo.packagist.org/p2/composer/composer.json) | "2.3.7" and "7.24.1" and "2.9.2" and "2.11.3" | 2026-12-03 | 2027-03-03 |
| `php-rector-level` | Rector: raise the level a step at a time | [Set lists](https://getrector.com/documentation/set-lists) | "raise it one step at a time" | 2026-12-03 | 2027-06-03 |
| `php-phpunit` | PHPUnit 13 needs 8.4; 14 is due 2027-02-05, when 12's bug fixes end | [Supported versions](https://phpunit.de/supported-versions.html) | "PHPUnit 13 Bugfix Support 13.5 >= PHP 8.4" and "PHPUnit 14 is planned for February 5, 2027" | 2026-12-24 | 2027-02-12 |
| `php-pest` | Pest 5 is current, needing 8.4 | [Installation](https://pestphp.com/docs/installation) | "Pest 5 now available" and "Pest requires PHP 8.4+ to run." | 2026-12-03 | 2027-06-03 |
| `php-composer-blocking` | Blocking: advisories from 2.9, malware from 2.10, a cooldown from 2.11 | [2.9](https://blog.packagist.com/composer-2-9/), [2.10](https://blog.packagist.com/composer-2-10-release/), [2.11](https://blog.packagist.com/composer-2-11-release/) | "automatically blocks updates to packages with known security advisories" and "native malware filtering" and "is not enabled by default" | 2026-12-03 | 2027-06-03 |
| `php-composer-policy` | Advisory and malware blocks default on, cooldown off; `audit.block-insecure` deprecated; `--no-blocking` drops all | [Config](https://getcomposer.org/doc/06-config.md), [CLI](https://getcomposer.org/doc/03-cli.md) | "Defaults to true. When true, package versions flagged as malware are blocked." and "Defaults to null (no cooldown period)." and "Use config.policy.advisories.block instead." and "disables all policy based dependency blocking" | 2026-12-03 | 2027-06-03 |
| `php-sql-prepared` | Prepared statements avoid SQL injection | [SQL injection](https://www.php.net/manual/en/security.database.sql-injection.php) | "binding all data via prepared statements" | 2026-12-03 | 2027-12-03 |
| `php-unserialize` | Never `unserialize()` untrusted input | [unserialize](https://www.php.net/manual/en/function.unserialize.php) | "Do not pass untrusted user input to unserialize() regardless of the options value of allowed_classes." | 2026-12-03 | 2027-12-03 |
| `php-password-hash` | The default is bcrypt, cut at 72 bytes; Argon2id only if built in; 255-byte column; no salt | [password_hash](https://www.php.net/manual/en/function.password-hash.php) | "Use the bcrypt algorithm (default as of PHP 5.5.0)" and "maximum length of 72 bytes" and "only available if PHP has been compiled with Argon2 support" and "255 bytes would be a good choice" | 2026-12-28 | 2027-12-28 |
| `php-proc-open` | `proc_open()` with an array skips the shell, from 7.4 | [proc_open](https://www.php.net/manual/en/function.proc-open.php) | "As of PHP 7.4.0, command may be passed as array" and "without going through a shell" | 2026-12-03 | 2027-12-03 |
| `php-laravel` | Laravel: 18 months' fixes, 2 years' security; 13 on 8.3 to 8.5 | [Releases](https://laravel.com/docs/master/releases) | "bug fixes are provided for 18 months and security fixes are provided for 2 years" and "13 8.3 - 8.5" | 2026-12-03 | 2027-06-03 |
| `php-symfony` | Symfony 8.2 needs 8.4; 7.4 LTS security to 2029-11 | [Releases](https://symfony.com/releases) | "Stable Release 8.2...Requires PHP 8.4.0 or higher" and "security fixes until the end of November 2029" | 2026-12-24 | 2027-06-24 |

## Sources

The rules, examples and commands are this module's own.

| Source | Used for | License |
|---|---|---|
| [PHP manual](https://www.php.net/manual/en/) and [php.net](https://www.php.net/supported-versions.php) | The language, branches, security calls | Manual CC BY 3.0, © the PHP Documentation Group; the site's own terms: short quotes |
| PHP-FIG, Composer and the Packagist blog; PHPStan, Rector, PHPUnit, Pest, PHP-CS-Fixer, Laravel and Symfony | Style, Composer, tools, frameworks | Not stated or their own terms: short quotes |
| [Packagist](https://packagist.org/) metadata | Versions | Facts only |
