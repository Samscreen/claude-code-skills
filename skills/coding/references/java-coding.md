# Java coding

Read this for writing, reviewing or fixing Java: the JDK and its license, `--release`, Maven
and Gradle, Error Prone, NullAway and SpotBugs, JUnit 6, the security calls that bite, Spring
Boot's versions, and OpenRewrite.

Exceptions are `error-handling`'s (fact `eh-java-cause`); SLF4J and Log4j `logging-libraries`';
virtual threads and structured concurrency `performance-and-concurrency`'s (facts `pc-java-vt`,
`pc-java-sc`); Spring's problem details `error-responses`'; JUnit, jqwik and PIT the testing
skill's (fact `tp-jvm-tools`); untrusted XML `config-formats`' (fact `cfmt-xxe`); lockfiles
`security`'s `supply-chain-security`; Kotlin `kotlin-coding`'s.

## Rules

1. **Target an LTS, 25 for new work, and compile with `--release`.** It checks the release's
   language and API, which `-source` and `-target` don't (fact `java-release`). Choose 21 only
   where a platform pins it.
2. **Run an OpenJDK build whose license you've read.** Oracle JDK 21's updates from 2026-10-20
   are under the OTN license, not free in production; Oracle JDK 25's are free until those
   after September 2028 (fact `java-oracle-license`). Temurin's builds aren't affected.
3. **Maven 3.10 or Gradle 9, through a committed wrapper, every plugin pinned.** Maven 4 is a
   release candidate, "not safe for production use" (fact `java-maven`).
4. **One formatter, checked in CI:** google-java-format or palantir-java-format, through
   Spotless.
5. **Error Prone with NullAway in the compiler, at error level, and SpotBugs in CI** (facts
   `java-errorprone`, `java-nullaway`). Checkstyle only for what the formatter doesn't own.
6. **New tests on JUnit 6's Jupiter API.** The Vintage engine for JUnit 4 tests is deprecated
   (fact `java-junit`).
7. **Outside data never reaches `ObjectInputStream`, an XML parser with DTDs on, string-built
   SQL or a command line** (Security, below).
8. **Write the release's idioms:** records, sealed types, pattern-matching `switch`, text
   blocks. No preview feature in production: `--enable-preview` ties a build to one JDK.

### Releases

| Release | GA | Oracle Premier support | Temurin |
|---|---|---|---|
| 17 LTS | 2021-09 | Ended September 2026 | At least January 2029 |
| 21 LTS | 2023-09 | To September 2028 | At least September 2031 |
| 25 LTS | 2025-09 | To September 2030 | At least September 2033 |
| 26 | 2026-03 | Ended | Ended September 2026 |
| 27 | 2026-09 | To March 2027 | To March 2027 |
| 28 | Due March 2027 | | |
| 29 LTS | September 2027, planned | | |

Facts `java-oracle-roadmap`, `java-temurin`. A non-LTS release ends when the next ships:
pick one only with a plan to move every six months. Final features that change everyday code
(fact `java-features`):

| JDK | Final |
|---|---|
| 21 | Record patterns, pattern matching for `switch`, virtual threads, sequenced collections |
| 22 | Unnamed variables and patterns (`_`) |
| 24 | Stream gatherers; the Security Manager permanently disabled |
| 25 | Scoped values, module imports, compact source files, flexible constructor bodies |

### The build

```xml
<properties>
  <maven.compiler.release>25</maven.compiler.release>
  <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
</properties>
```

In Gradle, `java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }`: it
separates the JDK that compiles from the one running Gradle, which needs JVM 17 to 27 (fact
`java-gradle`). CI runs `./mvnw -B verify` or `./gradlew build`, failing on a finding.

- **Error Prone** finds bug patterns as `javac` runs, on JDK 21 or later (fact
  `java-errorprone`).
- **NullAway** needs `AnnotatedPackages` or `OnlyNullMarked`, and warns until set to error;
  JSpecify's annotations are its recommended ones (fact `java-nullaway`), and Kotlin reads
  them as strict (fact `kt-jspecify`).
- **SpotBugs** reads bytecode; PMD reads source. Versions: fact `java-tool-versions`.

### Security

Oracle's Secure Coding Guidelines are the reference (fact `java-seccode`).

- **SQL:** a `PreparedStatement` with bound values (INJECT-2), as below.
- **Deserialization:** none of untrusted data. Where `ObjectInputStream` stays, an
  `ObjectInputFilter` that allows named classes only; better, JSON into a typed class.
- **XML:** DTDs off on every parser reading outside XML (INJECT-5), by `config-formats`.
- **Processes:** `ProcessBuilder` with a list, and untrusted data off the command line
  (INJECT-4). `Runtime.exec(String)` is deprecated as "error-prone" (fact `java-runtime-exec`).
- **No Security Manager** since JDK 24: isolate code in a process or container.

```java
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Optional;

public final class Users {
    public record User(long id, String name) {}

    public static Optional<User> findByEmail(Connection db, String email) throws SQLException {
        String sql = "SELECT id, name FROM users WHERE email = ?";
        try (PreparedStatement statement = db.prepareStatement(sql)) {
            statement.setString(1, email);
            try (ResultSet rows = statement.executeQuery()) {
                return rows.next()
                        ? Optional.of(new User(rows.getLong("id"), rows.getString("name")))
                        : Optional.empty();
            }
        }
    }
}
```

### Frameworks and migration

- **Spring Boot 4.2.0** needs Java 17 to 27 (fact `java-spring-boot`). 4.0.x's open-source
  support ends 2026-12-31 (fact `java-boot-support`).
- **`jakarta.*`, not `javax.*`,** for enterprise APIs since Jakarta EE 9 (fact `java-jakarta`).
- **OpenRewrite's `UpgradeToJava25`** is in rewrite-migrate-java, under the Moderne Source
  Available License (fact `java-openrewrite`): source-available, not open source. It allows
  in-house use and changes, not offering the recipes' function to others as a service.

## Mistakes

- **"Oracle JDK 21 is free in production":** updates from 2026-10-20 aren't.
- **`-source` and `-target`** where `--release` exists, or Maven 4 called released.
- **`javax.servlet` or `javax.persistence`** with Spring Boot 4, on Jakarta's Servlet 6.1
  (fact `java-spring-boot`).
- **`Runtime.exec("cmd " + input)`,** or `sh -c` with a joined string.
- **`new ObjectInputStream(request.getInputStream()).readObject()`.**
- **A `DocumentBuilderFactory` at its defaults** on uploaded XML.
- **`StructuredTaskScope` in production on JDK 27,** a preview (fact `pc-java-sc`).
- **"OpenRewrite's recipes are Apache-2.0":** the Java migration recipes aren't.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Supported release | Release, toolchain, CI or image on 26, or on 17 or older | `GAP`; `BLOCKER` once its builds end | 25, or 21 (fact `java-temurin`) |
| Release flag | `-source` and `-target`, no `--release` | `GAP` | `maven.compiler.release` or a toolchain |
| Oracle JDK 21 | Oracle JDK 21 in images or CI | `GAP` | An OpenJDK build, or Oracle JDK 25 |
| Build pinned | No wrapper, unversioned plugins, Maven 4 candidates | `DRIFT` | Pin them |
| Analysis | No Error Prone or SpotBugs in CI; NullAway at warning | `GAP` | Add them; errors for new code |
| Unsafe calls | `ObjectInputStream`, `Runtime.exec(`, SQL joined with `+`, parsers with no DTD setting | `BLOCKER` on outside input, else `GAP` | Security, above |
| Old namespace | `javax.servlet` or `javax.persistence` on Jakarta EE 9 or later | `DRIFT` | `jakarta.*` |
| Spring Boot | 4.0.x after 2026-12-31 | `GAP` | 4.1 or 4.2 (fact `java-boot-support`) |

```sh
git grep -nE 'ObjectInputStream|Runtime\.getRuntime\(\)\.exec\(|"(SELECT|UPDATE|DELETE) .*" *\+' -- '*.java'
git grep -nE 'import javax\.(servlet|persistence|validation|ws\.rs)' -- '*.java'
```

## Why

**1. An LTS and `--release`.** An LTS gets fixes for years, the rest for months. Without
`--release`, a newer JDK compiles calls the target lacks, failing at run time (fact
`java-release`). Cost: a move every two years. Otherwise: a library may target 17 for its
users, and test on each LTS above it.

**2. The JDK's license.** The same `java` binary is free or licensed by vendor and update (fact
`java-oracle-license`). Cost: choosing a vendor once.

**3. A wrapper and pinned plugins.** Unpinned plugins change under a build nobody touched, and
Maven 4's own page warns against production (fact `java-maven`). Otherwise: Gradle where the
project uses it, or builds Kotlin.

**4. One formatter.** Layout leaves review. Cost: one reformat, in its own change.

**5. Error Prone, NullAway, SpotBugs.** Null dereferences and misused APIs are common bugs,
and the compiler catches them earliest. Cost: compiler flags, and a JDK 21
build (fact `java-errorprone`). Otherwise: SpotBugs alone where the compiler can't change.

**6 to 8.** JUnit 6 is the current line (fact `java-junit`); a project held on Java 8 stays on
JUnit 5. Each security call runs outside text as code or a query, and the safe form costs a
line. Records and sealed types let the compiler check what casts left to tests; previews
change between releases (fact `pc-java-sc`).

## Facts

Each named here by its ID; `error-handling` holds `eh-java-cause`, `performance-and-concurrency`
`pc-java-vt` and `pc-java-sc`, `config-formats` `cfmt-xxe`, `kotlin-coding` `kt-jspecify`, and
the testing skill's `tp-jvm-tools`.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `java-oracle-roadmap` | GA months, 28 due 2027-03, LTS 29 in 2027-09; Premier support: 17 ended 2026-09, 21 to 2028-09, 25 to 2030-09, 26 ended 2026-09, 27 to 2027-03 | [Roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) | "the next planned LTS release is Java 29 in September 2027" and "17 (LTS) September 2021 September 2026" and "21 (LTS) September 2023 September 2028" and "25 (LTS) September 2025 September 2030" and "26 (non-LTS) March 2026 September 2026" and "27 (non-LTS)*** September 2026 March 2027" and "28 (non-LTS)*** March 2027" | 2026-12-03 | 2027-03-03 |
| `java-oracle-license` | Oracle JDK 21 updates from 2026-10-20 under OTN; 25's free until after September 2028 | [Roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) | "Oracle JDK 21 releases as of October 20, 2026, are available under the Java SE OTN license" and "Update releases of Oracle JDK 25 released after September of 2028" | 2026-12-03 | 2027-06-03 |
| `java-temurin` | Temurin: LTS four years at least; 17, 21 and 25 as the table gives; 26 ended | [Adoptium](https://adoptium.net/support/) | "We will support LTS releases for at least four years" and "At least Sep 2033" and "At least Sep 2031" and "At least Jan 2029" and "Java 26 Mar 2026 Aug 2026" and "EOSL[2] Sep 2026" | 2026-12-03 | 2027-03-03 |
| `java-features` | JEPs final in 21, 22, 24 and 25, as the table gives | [21](https://openjdk.org/projects/jdk/21/), [22](https://openjdk.org/projects/jdk/22/), [24](https://openjdk.org/projects/jdk/24/), [25](https://openjdk.org/projects/jdk/25/) | "441: Pattern Matching for switch" and "486: Permanently Disable the Security Manager" and "512: Compact Source Files" | 2026-12-03 | 2027-12-03 |
| `java-release` | `--release` checks the release's API | [Maven guide](https://maven.apache.org/plugins/maven-compiler-plugin/examples/set-compiler-release.html) | "the compiler detects and reports an error when the code uses APIs that don't exist in earlier releases" | 2026-12-03 | 2027-12-03 |
| `java-maven` | Maven 3.10.2 and 3.9.16 maintained; 4.0.0-rc-7 not for production | [Download](https://maven.apache.org/download.cgi), [History](https://maven.apache.org/docs/history.html) | "Apache Maven 3.10.2 is the latest release." and "it is not safe for production use" and "These are currently 3.10.2 and 3.9.16" | 2026-12-03 | 2027-03-03 |
| `java-gradle` | Gradle 9.9.3, on JVM 17 to 27 | [Current](https://services.gradle.org/versions/current), [Compatibility](https://docs.gradle.org/current/userguide/compatibility.html) | "\"version\" : \"9.9.3\"" and "A JVM version between 17 and 27 is required to execute Gradle." | 2026-12-03 | 2027-03-03 |
| `java-tool-versions` | Error Prone 2.53.0, NullAway 0.14.4, SpotBugs 4.10.5 | [Error Prone](https://repo1.maven.org/maven2/com/google/errorprone/error_prone_core/maven-metadata.xml), [NullAway](https://repo1.maven.org/maven2/com/uber/nullaway/nullaway/maven-metadata.xml), [SpotBugs](https://raw.githubusercontent.com/spotbugs/spotbugs/master/CHANGELOG.md) | "<release>2.53.0</release>" and "<release>0.14.4</release>" and "## 4.10.5 - 2026-10-11" | 2026-12-03 | 2027-03-03 |
| `java-errorprone` | Error Prone runs on JDK 21+; 2.42.0 was the last on 17 | [Installation](https://errorprone.info/docs/installation) | "Error Prone must be run on JDK 21 or newer." and "2.42.0 is the latest version to support running on JDK 17" | 2026-12-03 | 2027-06-03 |
| `java-nullaway` | NullAway warns by default; needs one of two options | [README](https://raw.githubusercontent.com/uber/NullAway/master/README.md) | "by default NullAway emits warnings" and "exactly one of the AnnotatedPackages or OnlyNullMarked" | 2026-12-03 | 2027-06-03 |
| `java-junit` | JUnit 6 needs Java 17; Vintage deprecated | [junit.org](https://junit.org/), [User guide](https://docs.junit.org/current/user-guide/) | "It requires Java 17 and Kotlin 2.1 or above" and "the JUnit Vintage engine is deprecated" | 2026-12-03 | 2027-06-03 |
| `java-seccode` | Oracle's guidelines 11.1: SQL, command lines, XML, serialization filters | [Guidelines](https://www.oracle.com/java/technologies/javase/seccodeguide.html) | "Document version: 11.1" and "INJECT-2: Avoid dynamic SQL" and "INJECT-4: Avoid any untrusted data on the command line" and "INJECT-5: Restrict XML inclusion" and "construct and apply an appropriate filter" | 2026-12-03 | 2027-06-03 |
| `java-runtime-exec` | `Runtime.exec(String)` is deprecated | [Runtime (SE 25)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runtime.html) | "This method is error-prone and should not be used" | 2026-12-03 | 2027-12-03 |
| `java-spring-boot` | Spring Boot 4.2.0: Java 17 to 27; Servlet 6.1 containers | [Requirements](https://docs.spring.io/spring-boot/system-requirements.html) | "requires at least Java 17 and is compatible with versions up to and including Java 27" and "Tomcat 11.0.x 6.1" | 2026-12-03 | 2027-03-03 |
| `java-boot-support` | Boot open-source support: 4.0.x ends 2026-12-31, 4.1.x ends 2027-07-31 | [Generations](https://api.spring.io/projects/spring-boot/generations) | "\"ossSupportEndDate\" : \"2026-12-31\"" and "\"ossSupportEndDate\" : \"2027-07-31\"" | 2026-12-03 | 2027-03-03 |
| `java-jakarta` | Jakarta EE 9 moved `javax.*` to `jakarta.*` | [Jakarta EE 9](https://jakarta.ee/news/jakarta-ee-9-released/) | "from the use of the javax.* package namespace to jakarta.*" | 2026-12-03 | 2027-12-03 |
| `java-openrewrite` | Java migration recipes: Moderne's license, in-house use only | [Recipe](https://raw.githubusercontent.com/openrewrite/rewrite-migrate-java/main/src/main/resources/META-INF/rewrite/java-version-25.yml), [License](https://docs.moderne.io/licensing/moderne-source-available-license) | "Licensed under the Moderne Source Available License" and "distribute internally" and "available to third parties as a service" | 2026-12-03 | 2027-06-03 |

## Sources

The rules, examples and commands are this module's own.

| Source | Used for | License |
|---|---|---|
| [OpenJDK](https://openjdk.org/) and Oracle's pages | Releases, support, license, security | © Oracle: short quotes |
| [Adoptium](https://adoptium.net/support/), Maven and Maven Central, Gradle, Error Prone, NullAway, SpotBugs, JUnit, Spring, Jakarta EE | Support, tools, versions | Their own terms: short quotes |
| OpenRewrite's recipe and Moderne's license | The license | Moderne Source Available License: quoted, nothing adapted |
