# Kotlin coding

Read this for writing, reviewing or fixing Kotlin on the JVM: the release lines and how long the
standard library gets security fixes, K2, `compilerOptions` and toolchains, explicit API mode,
ktlint and detekt, coroutines and cancellation, nulls from Java, Spring's compiler plugin, and
Kotlin/Wasm's disputed status.

The JDK, Maven and Gradle, and the security calls are `java-coding`'s; JUnit and coverage the
testing skill's (fact `tp-jvm-tools`); structured concurrency in general
`performance-and-concurrency`'s; exceptions `error-handling`'s; lockfiles `security`'s
`supply-chain-security`. Android's own tooling is outside this module.

## Rules

1. **Build on the newest release line, and never on one outside the support table.** From
   2.4.0, each line gets 18 months of standard library security fixes (fact
   `kt-stdlib-support`). A language release comes every six months, a tooling release three
   months after it (fact `kt-cadence`).
2. **Configure the compiler in `compilerOptions`, and set `jvmToolchain`.** `kotlinOptions` is
   deprecated since 2.0.0 (fact `kt-compiler-options`). A toolchain set on `kotlin` sets Java's
   compile tasks too (fact `kt-toolchain`). Turn `allWarningsAsErrors` on in CI: it is off by
   default.
3. **A library compiles in explicit API mode** (fact `kt-explicit-api`): each public
   declaration says so and names its type.
4. **ktlint formats and detekt analyzes, both pinned and both in CI** (facts `kt-ktlint`,
   `kt-detekt`). Check which Kotlin each was built with before a compiler bump.
5. **Launch a coroutine only in a scope that owns it.** No `GlobalScope` (fact `kt-coroutines`).
   Never swallow `CancellationException`: it is how cancellation travels (fact
   `kt-cancellation`).
6. **Treat a Java return as nullable until annotated.** JSpecify's annotations are read as
   errors by default (fact `kt-jspecify`); `!!` only with a comment saying why it can't be
   null.
7. **No SQL or command built from a string template.** `"... WHERE email = '$email'"` is
   injection. Bind values, and use `ProcessBuilder` with a list, by `java-coding`'s Security.
8. **Write current Kotlin:** data and sealed classes, `when` over a sealed type with no `else`,
   `use` for anything closeable, `val` unless it must change.

### Releases

| Line | Released | Standard library security fixes |
|---|---|---|
| 2.5 | 2026-12-02 | Until 2028-06-02 |
| 2.4 | 2026-06-03 | Until 2027-12-03 |

2.5.20 is planned for March 2027, 2.6.0 for June 2027 (fact `kt-current`). K2 has been the
compiler since 2.0.0 (fact `kt-k2`): no flag turns it on. 2.5.0 makes the unused return value
checker on by default in check mode, makes name-based destructuring the default in only-syntax
mode, and reads Java 28 bytecode (fact `kt-25`).

### The build

```kotlin
// build.gradle.kts
plugins {
    kotlin("jvm") version "2.5.0"
}

kotlin {
    jvmToolchain(25)
    explicitApi() // a library only
    compilerOptions {
        allWarningsAsErrors = true
    }
}
```

In CI, `./gradlew build` with `ktlint --relative` or its Gradle plugin, and `detekt`. ktlint's
default style, `ktlint_official`, takes over formatting from the IDE (fact `kt-ktlint`).

- **ktlint 1.8.0** is the newest stable. The 2.0 alphas move to the `io.github.ktlint.core`
  coordinates, since Pinterest no longer maintains it (fact `kt-ktlint`).
- **detekt 1.23.8** is the newest stable and was built with Kotlin 2.0.21; the 2.0 alphas, under
  `dev.detekt`, with Kotlin 2.4.21 (fact `kt-detekt`). On a newer compiler, 1.23 may misread
  syntax it predates: run its CLI on the source, or a 2.0 alpha knowingly.

### Coroutines

- **`coroutineScope` or `supervisorScope` in a suspending function,** a lifecycle-bound scope
  in a framework. `GlobalScope` has no job, so nothing cancels or awaits what it starts (fact
  `kt-coroutines`).
- **Catch the exception you mean.** `runCatching` catches every `Throwable` (fact
  `kt-runcatching`), `CancellationException` included, so a canceled coroutine runs on as if
  it had failed. Rethrow it, or catch narrower types.
- **Blocking calls,** such as JDBC, run on `Dispatchers.IO`, never on the main dispatcher.
- **kotlinx.coroutines 1.11.0** is the newest stable (fact `kt-current`).

```kotlin
suspend fun <T> loadAll(ids: List<Long>, load: suspend (Long) -> T): List<T> =
    coroutineScope { ids.map { id -> async { load(id) } }.awaitAll() }
```

If one `load` fails, `coroutineScope` cancels the rest and rethrows: nothing is left running.

### Java, nulls and SQL

A Java method's return is a platform type, `String!`, which Kotlin lets you use as non-null
and which then fails where it's used. JSpecify's `@NullMarked` and `@Nullable` make the
compiler check it (fact `kt-jspecify`), as NullAway does on the Java side.

```kotlin
import java.sql.Connection

data class User(val id: Long, val name: String)

fun findByEmail(db: Connection, email: String): User? =
    db.prepareStatement("SELECT id, name FROM users WHERE email = ?").use { statement ->
        statement.setString(1, email)
        statement.executeQuery().use { rows ->
            if (rows.next()) User(rows.getLong("id"), rows.getString("name")) else null
        }
    }
```

### Frameworks and platforms

- **Spring:** Kotlin classes are final, and Spring proxies by subclassing, so the
  `kotlin-spring` compiler plugin opens classes that carry Spring's annotations (fact
  `kt-all-open`). Spring Boot's versions are `java-coding`'s (fact `java-spring-boot`).
- **Kotlin/Wasm's status is disputed.** The 2.5.0 release notes and the component stability
  page call it Stable from 2.5.0 (fact `kt-wasm-stable`); the Multiplatform platform page, dated
  10 September 2025, still lists web on Kotlin/Wasm, and Compose Multiplatform's, as Beta
  (fact `kt-wasm-beta`). State both, and test in the browsers you ship to.

## Mistakes

- **`kotlinOptions { jvmTarget = "17" }`** in a new build, or a flag to "turn on K2".
- **`GlobalScope.launch`,** or `runBlocking` inside a coroutine or a request handler.
- **`catch (e: Exception)` or `runCatching` around a suspending call,** which swallows
  cancellation.
- **`!!` on whatever a Java method returned.**
- **SQL or a shell command built with `$`** templates.
- **detekt 1.23 called current with Kotlin 2.5,** or ktlint 2.0's alphas under
  `com.pinterest.ktlint`.
- **"Kotlin/Wasm is Beta"** or "is Stable", each without the other source.
- **A Kotlin version from memory:** check the releases page (fact `kt-current`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Kotlin line | The plugin version older than the lines in fact `kt-stdlib-support` | `GAP` | The newest line |
| Old options | `kotlinOptions` blocks | `DRIFT` | `compilerOptions` (fact `kt-compiler-options`) |
| Toolchain | No `jvmToolchain` or Java toolchain | `GAP` | Add one |
| Warnings | `allWarningsAsErrors` off in CI | `GAP` | On, with each warning fixed or suppressed with a reason |
| Library API | A published library without `explicitApi()` | `GAP` | Turn it on (fact `kt-explicit-api`) |
| Lint | No ktlint or detekt in CI, or unpinned | `GAP` | Add and pin them |
| Coroutines | `GlobalScope`, `runCatching` or `catch (e: Exception)` in suspending code | `GAP` | A scope; rethrow `CancellationException` |
| Templates | SQL or commands built with `$` from outside input | `BLOCKER` | Bound values, argument lists |

```sh
git grep -nE 'GlobalScope|kotlinOptions|runCatching|!!' -- '*.kt' '*.kts'
git grep -nE '"(SELECT|UPDATE|DELETE|INSERT) [^"]*\$' -- '*.kt'
```

## Why

**1. A supported line.** Only the lines in the table get standard library security fixes (fact
`kt-stdlib-support`). Cost: a bump every six months, small with tests and warnings as errors.
Otherwise: a library may hold its `apiVersion` lower for its users, while building with the
newest compiler.

**2. `compilerOptions` and a toolchain.** The deprecated block is going (fact
`kt-compiler-options`), and a toolchain makes the JDK a fact of the build, not of the machine.
Warnings as errors stop deprecations piling up before a release removes them.

**3. Explicit API mode.** An inferred public type changes when the body does, which breaks
callers without anyone choosing to (fact `kt-explicit-api`). Cost: more annotations to write.

**4. ktlint and detekt.** One style ends layout review; detekt finds complexity and misuse.
Cost: each lags the compiler for a while (facts `kt-ktlint`, `kt-detekt`). Otherwise: the
IDE's formatter alone, where everyone uses the same IDE settings.

**5. Structured concurrency.** A coroutine nobody owns leaks work and hides its failure (fact
`kt-coroutines`); a swallowed cancellation keeps canceled work running (fact
`kt-cancellation`).

**6 and 7.** Platform types move a Java null to where it's used, far from its cause. String
templates make injection the shortest code, so the rule is against the template, not the
input.

**8. Current Kotlin.** A `when` without `else` over a sealed type fails to compile when a case
is added, which a test might miss.

## Facts

Each named here by its ID; `java-coding` holds `java-spring-boot`, and the testing skill's
`testing-patterns` `tp-jvm-tools`.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `kt-current` | Kotlin 2.5.0 on 2026-12-02; 2.5.20 March 2027, 2.6.0 June 2027; kotlinx.coroutines 1.11.0, 1.12.0 at rc01 | [Releases](https://kotlinlang.org/docs/releases.html), [coroutines](https://repo1.maven.org/maven2/org/jetbrains/kotlinx/kotlinx-coroutines-core/maven-metadata.xml) | "2.5.0 Released: December 2, 2026" and "2.5.20: Planned for March 2027 2.6.0: Planned for June 2027" and "<version>1.11.0</version>" and "<version>1.12.0-rc01</version>" | 2026-12-24 | 2027-02-24 |
| `kt-cadence` | A language release every six months, a tooling release three months later | [Releases](https://kotlinlang.org/docs/releases.html) | "Released once in 6 months." and "Released in 3 months after corresponding language release." | 2026-12-03 | 2027-12-03 |
| `kt-stdlib-support` | From 2.4.0, 18 months per line: 2.5 supported until 2028-06-02, 2.4 until 2027-12-03 | [Releases](https://kotlinlang.org/docs/releases.html) | "Starting with Kotlin 2.4.0, the Kotlin standard library for the JVM has an 18" and "2.5 December 2, 2026 June 2, 2028" and "2.4 June 3, 2026 December 3, 2027" | 2026-12-03 | 2027-06-03 |
| `kt-k2` | K2 is the default from 2.0.0 | [K2 migration](https://kotlinlang.org/docs/k2-compiler-migration-guide.html) | "Starting with Kotlin 2.0.0, the Kotlin K2 compiler is enabled by default." | 2026-12-03 | 2027-12-03 |
| `kt-25` | 2.5.0: return value checker, destructuring default, Java 28 | [What's new in 2.5.0](https://kotlinlang.org/docs/whatsnew25.html) | "The unused return value checker, which is now enabled by default in check mode." and "Name-based destructuring in only-syntax mode, which is now the default." and "support for Java 28 bytecode" | 2026-12-03 | 2027-06-03 |
| `kt-wasm-stable` | Kotlin/Wasm Stable from 2.5.0 | [What's new in 2.5.0](https://kotlinlang.org/docs/whatsnew25.html), [Stability](https://kotlinlang.org/docs/components-stability.html) | "Kotlin/Wasm is Stable" and "Kotlin/Wasm Stable 2.5.0" | 2026-12-03 | 2027-03-03 |
| `kt-wasm-beta` | The Multiplatform page, dated 2025-09-10, lists Wasm as Beta | [Platforms](https://kotlinlang.org/docs/multiplatform/supported-platforms.html) | "Web based on Kotlin/Wasm Beta" and "10 September 2025" | 2026-12-03 | 2027-03-03 |
| `kt-compiler-options` | `kotlinOptions` deprecated from 2.0.0; `allWarningsAsErrors` defaults to false | [Compiler options](https://kotlinlang.org/docs/gradle-compiler-options.html) | "the kotlinOptions {} block is deprecated from Kotlin 2.0.0" and "allWarningsAsErrors Report an error if there are any warnings false" | 2026-12-03 | 2027-06-03 |
| `kt-toolchain` | `jvmToolchain` on `kotlin` sets Java's too | [Gradle setup](https://kotlinlang.org/docs/gradle-configure-project.html) | "setting a toolchain via the kotlin extension updates the toolchain for Java compile tasks as well" | 2026-12-03 | 2027-12-03 |
| `kt-explicit-api` | Explicit API mode recommended for libraries | [API guidelines](https://kotlinlang.org/docs/api-guidelines-simplicity.html) | "We recommend using the explicit API mode feature of the Kotlin compiler" | 2026-12-03 | 2027-12-03 |
| `kt-jspecify` | JSpecify is the one annotation flavor reported as errors by default | [Java interop](https://kotlinlang.org/docs/java-interop.html) | "JSpecify is the only supported flavor that uses strict report level by default." | 2026-12-03 | 2027-12-03 |
| `kt-ktlint` | ktlint 1.8.0, 2025-11-12; 2.0.0-ALPHA-5, 2026-11-23, moves coordinates; `ktlint_official` default since 1.0 | [Changelog](https://raw.githubusercontent.com/pinterest/ktlint/master/CHANGELOG.md), [Code styles](https://raw.githubusercontent.com/pinterest/ktlint/master/documentation/release-latest/docs/rules/code-styles.md) | "## [1.8.0] - 2025-11-12" and "## [2.0.0-ALPHA-5] - 2026-11-23" and "This project is no longer maintained by Pinterest." and "from com.pinterest.ktlint to io.github.ktlint.core" and "Starting from version 1.0, ktlint_official is the default code style." | 2026-12-03 | 2027-03-03 |
| `kt-detekt` | detekt 1.23.8 built on Kotlin 2.0.21; 2.0.0-alpha.7 on 2.4.21, under `dev.detekt` | [Compatibility](https://detekt.dev/docs/introduction/compatibility), [Maven Central](https://repo1.maven.org/maven2/dev/detekt/detekt-cli/maven-metadata.xml) | "1.23.8 8.12.1 2.0.21" and "2.0.0-alpha.7 9.9.3 2.4.21" and "<groupId>dev.detekt</groupId>" | 2026-12-03 | 2027-03-03 |
| `kt-coroutines` | `GlobalScope` is delicate; launch in a scope that manages the lifecycle | [GlobalScope](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-global-scope/), [Basics](https://kotlinlang.org/docs/coroutines-basics.html) | "This is a delicate API." and "new coroutines can only be launched in a CoroutineScope that defines and manages their lifecycle" | 2026-12-03 | 2027-12-03 |
| `kt-cancellation` | Cancellation travels as `CancellationException` | [Exceptions](https://kotlinlang.org/docs/exception-handling.html) | "Coroutines internally use CancellationException for cancellation" | 2026-12-03 | 2027-12-03 |
| `kt-runcatching` | `runCatching` catches any `Throwable` | [runCatching](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/run-catching.html) | "catching any Throwable exception that was thrown from the block function execution" | 2026-12-03 | 2027-12-03 |
| `kt-all-open` | Classes are final; `kotlin-spring` opens Spring-annotated ones | [all-open](https://kotlinlang.org/docs/all-open-plugin.html) | "classes and their members are final by default" and "you can use the kotlin-spring compiler plugin" | 2026-12-03 | 2027-12-03 |

## Sources

The rules, examples and commands are this module's own.

| Source | Used for | License |
|---|---|---|
| [Kotlin docs](https://kotlinlang.org/docs/) and API reference | Releases, compiler, coroutines, interop | JetBrains' docs, not re-checked here: short quotes |
| ktlint and detekt | Versions, compatibility | Their projects' terms: short quotes |
| Maven Central metadata | Versions | Facts only |
