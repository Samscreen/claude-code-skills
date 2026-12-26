# Error responses

Read this for what an HTTP API sends when a request fails: RFC 9457 problem details, which status
code, what ASP.NET Core, Spring, FastAPI, Django, Express, Fastify and Go send by default, the
packages that change it, contract tests for error bodies, and a client reading them. Read it too for
an error message a person reads, in a dialog, a page or a terminal: what it says and its tone.

What to catch, causes, exit codes, retries and timeouts are `error-handling`'s; each language's
syntax its own module's; the log logging-and-observability's. Where an error shows on screen is
`user-experience`'s interface-patterns; preventing it, its usability-review. API design beyond
errors is `architecture`'s `api-patterns`.

## Rules

1. **An HTTP API answers every error with problem details,** RFC 9457's JSON shape, which one client
   handler reads.
2. **The status is honest:** 4xx when the request is wrong, 5xx when the server or its dependency
   failed. The body's `status` matches the response's, and an error is never a 200.
3. **Turn the framework's support on, then check what it sends.** No framework in the table covers
   every error by default, and each version changes what it fills in.
4. **Contract tests pin what you set, not what the framework fills in:** the status, your own `type`
   URIs and extension members. Never assert `"about:blank"` or a generated `instance`.
5. **Internals stay out of the response, the dialog and the terminal.** No stack trace, exception
   text, SQL or path; they go to the log, with an ID the response carries.
6. **A message for a person says what happened and what to do,** in plain words, without blaming
   them. A code or ID follows the sentence, never replaces it.

### Problem details

RFC 9457 replaced RFC 7807 (fact `eh-rfc9457`). Clients branch on `type` and extension members,
never on `detail` (fact `eh-rfc9457-members`). A failed dependency is 5xx (fact
`eh-rfc9110-classes`).

```json
{
  "type": "https://example.com/problems/invalid-date",
  "title": "The date is not valid",
  "status": 422,
  "detail": "Month 13 in 2026-13-01. Use a month from 01 to 12.",
  "instance": "/bookings/7f3a"
}
```

### What each framework does by default

| Framework | By default | To cover every error |
|---|---|---|
| ASP.NET Core controllers | `[ApiController]` error results (status 400 and up) become problem details (fact `er-aspnet-controllers`) | Nothing more for those results |
| ASP.NET Core, everything else | An unhandled exception or an empty-body status code gets no problem details | `AddProblemDetails()` with `UseExceptionHandler()` and `UseStatusCodePages()`; an `Accept` of XML or HTML falls back to plain text (fact `er-aspnet-addproblemdetails`) |
| Spring Boot | `spring.mvc.problemdetails.enabled` and `spring.webflux.problemdetails.enabled` are false (fact `er-spring-boot-off`) | Set the one for your stack |
| Spring Framework 7.0 | `type` is unset, so the JSON omits it; 6.2 set `about:blank` (fact `er-spring-type`) | Set `type` yourself where clients branch on it |
| Spring Framework 7.1 | 7.1.0 stops setting `instance` (fact `er-spring-71`) | Opt in for unhandled exceptions: `renderUnhandledExceptions(true)` in `configureProblemDetails` |
| FastAPI | `HTTPException` and invalid requests get FastAPI's own JSON, not problem details (fact `er-fastapi`) | `@app.exception_handler` for Starlette's `HTTPException`, `RequestValidationError` and `Exception` |
| Fastify | Its own JSON, with a crash's message in it, in our run | `setErrorHandler`, plus `setNotFoundHandler` for unknown routes |
| Django REST framework | Its own JSON for errors it knows; Django's HTML for unknown URLs and crashes, in our run | `EXCEPTION_HANDLER`, plus Django's own 404 and 500 handlers |
| Express | Its built-in handler sends HTML, or `err.stack` unless `NODE_ENV` is `production` (fact `er-express`) | An error-handling middleware, with four arguments, added last |
| Go `net/http` | `http.Error` writes plain text; a handler that panics gets no response (fact `er-go-http`) | A helper that writes problem details, and a middleware that recovers panics |

Through ASP.NET Core 10, an unhandled `BadHttpRequestException` becomes a 500, a client's mistake
read as a server failure, unless the handler copies its status; 11 keeps it (fact `er-aspnet-11`).

### Packages that add it

We ran the Python and Node.js ones. **All three FastAPI packages put a crash's exception text in
`detail` by default,** and return the submitted values, passwords too, with a 422. In
fastapi-rfc9457, `add_problem_handlers(app, strip_debug=True)` stopped both.

| Framework | Package | What we saw |
|---|---|---|
| FastAPI | fastapi-rfc9457 0.2.5; fastapi-problem 0.13.0; fastapi-problem-details 0.1.5 (fact `er-fastapi-packages`) | 422s, `HTTPException` and unknown routes converted, with field errors in `errors` |
| Django REST framework | drf-canon 0.1.0, its only release (fact `er-drf`) | 400 and 404 converted; unknown URLs and crashes stayed HTML |
| Fastify | `createRFC9457Error` in @fastify/error, from 4.3.0 (fact `er-fastify`) | It builds the body with `toProblemDetails()`; your handler must still send it |
| Go | huma v2 sends them by default (fact `er-huma`) | Not run |
| Express | None kept up that we found | Write the middleware |

### Messages for people

- **Answer three questions:** what happened and why, what it means for the person, and what they can
  do (fact `er-win32-questions`). One message per known cause, not one for all.
- **Plain words, precise, with a fix** (fact `eh-govuk`): "The file is over 10 MB. Choose a smaller
  one." A code or ID goes after, for support.
- **Don't blame** (fact `er-ms-blame`): "The date isn't valid", not "You entered an invalid date".
- **No "please" in an instruction:** it makes a required action sound optional (fact
  `er-win32-questions`).
- **A desktop or command-line program maps causes, never prints exceptions:** a sentence per known
  cause, and the log's path for the rest. An argument error names the option as typed and points to
  `--help`: "--start: 25:00 isn't a time. Use HH:MM. See --help."
- **The client reads the body by its real shape.** FastAPI's 422 sends `detail` as a list of errors,
  each with `loc` and `msg` (fact `er-fastapi`); read as a string, it shows `undefined` or
  `[object Object]`. Put each message by its field, and give an unreadable body a sentence of your
  own.

## Mistakes

- **400 with a plain string when the database is down.** The client blames its request, and won't
  retry. Send 503 or 500.
- **A stack trace or `exception.Message` in `detail` or a dialog,** or Express run without
  `NODE_ENV=production` (fact `er-express`): an attacker can act on it, the person can't.
- **A contract test asserting `"type": "about:blank"`,** which fails on Spring 7 (fact
  `er-spring-type`). Assert the `type` you set, or none.
- **A package trusted to hide a crash's message.** Raise an exception in a test and read the 500.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Wrong status class | 4xx for a server or dependency failure; 200 with an error body | `DRIFT` | 5xx, problem details |
| No common error shape | Ad hoc bodies, several shapes, `text/plain` errors | `GAP` | Rule 1 |
| Support left off | Spring Boot without the property; ASP.NET Core without `AddProblemDetails()` | `GAP` | Rule 3 and the table |
| Internals shown | A stack trace, exception text, SQL or path in a response, dialog or terminal | `GAP` | Message and ID; detail to the log |
| A message with no way out | No cause or next step; a bare code; blame; `undefined`, `[object Object]`, `[Errno` or an internal name on screen | `GAP` | Rule 6; parse the body's shape; map causes |

## Why

### Problem details and an honest status

- **The reason:** clients decide from the class whether to retry (fact `eh-aws-retry`), so a 4xx for
  an outage stops a retry that would have worked. One shape lets one handler read every error.
- **What it costs:** a documented `type` URI per problem a client acts on.
- **When to choose differently:** a public API with its own published error schema keeps it.

### Framework defaults

- **The reason:** defaults differ by framework and move by version. Spring 7.0 stopped setting
  `type` and 7.1 `instance`, so a test pinned to either breaks on an upgrade.

### Internals out of the response

- **The reason:** exception text tells an attacker the stack, queries and paths. Microsoft calls
  serving it a security risk (fact `er-aspnet-sensitive`).

### Messages for people

- **The reason:** a person can act on a cause and a fix, not on `Error 0x80070057`. Reviews of two
  programs found exception text and internal names in their messages (lesson L68).
- **When to choose differently:** for developers, add the code and cause after the sentence.

## Facts

Each named elsewhere by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eh-rfc9457` | RFC 9457 replaces RFC 7807 | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) | "This document obsoletes RFC 7807." | 2026-11-11 | 2027-05-11 |
| `eh-rfc9457-members` | `status` matches; `detail` isn't parsed | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) | "Generators MUST use the same status code in the actual HTTP response" and "Consumers SHOULD NOT parse the "detail" member for information" | 2026-11-11 | 2027-05-11 |
| `eh-rfc9110-classes` | 4xx: the client erred; 5xx: the server | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) | "indicates that the client seems to have erred." and "indicates that the server is aware that it has erred" | 2026-11-11 | 2027-05-11 |
| `eh-govuk` | Say what went wrong and how to fix it | [GOV.UK](https://design-system.service.gov.uk/components/error-message/) | "In the error message explain what went wrong and how to fix it." | 2026-11-11 | 2027-05-11 |
| `er-aspnet-controllers` | API controllers' error results become problem details | [API errors](https://learn.microsoft.com/aspnet/core/fundamentals/error-handling-api?view=aspnetcore-10.0) | "The automatic creation of a ProblemDetails for error status codes is enabled by default." | 2026-11-16 | 2027-05-16 |
| `er-aspnet-addproblemdetails` | `AddProblemDetails` turns middleware on; non-JSON falls back | [API errors](https://learn.microsoft.com/aspnet/core/fundamentals/error-handling-api?view=aspnetcore-10.0) | "the following middleware generates problem details HTTP responses when AddProblemDetails is called" and "Non-JSON media types, such as application/xml or text/html, are not supported and trigger the fallback behavior." | 2026-11-16 | 2027-05-16 |
| `er-aspnet-11` | ASP.NET Core 11 keeps `BadHttpRequestException`'s status | [API errors](https://learn.microsoft.com/aspnet/core/fundamentals/error-handling-api?view=aspnetcore-10.0) | "In ASP.NET Core 11 and later, UseExceptionHandler preserves BadHttpRequestException.StatusCode by default in problem details responses." | 2026-11-16 | 2027-02-16 |
| `er-aspnet-sensitive` | Don't send error detail to clients | [Errors](https://learn.microsoft.com/aspnet/core/fundamentals/error-handling?view=aspnetcore-10.0) | "Do not serve sensitive error information to clients. Serving errors is a security risk." | 2026-11-16 | 2027-05-16 |
| `er-spring-boot-off` | Spring Boot 4.1.2: both properties default to false | [Properties](https://docs.spring.io/spring-boot/appendix/application-properties/index.html) | "Whether RFC 9457 Problem Details support should be enabled." | 2026-11-16 | 2027-02-16 |
| `er-spring-type` | Spring Framework 7.0.10: `type` unset by default | [ProblemDetail](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/http/ProblemDetail.html) | "By default, this is not set. According to the spec, when not present, the type is assumed to be "about:blank"" | 2026-11-16 | 2027-02-16 |
| `er-spring-71` | Spring Framework 7.1.0 is out; `instance` not set; unhandled exceptions opt-in | [7.1 Release Notes](https://raw.githubusercontent.com/wiki/spring-projects/spring-framework/Spring-Framework-7.1-Release-Notes.md), [Maven](https://repo1.maven.org/maven2/org/springframework/spring-core/maven-metadata.xml) | "7.1.0" and "The instance field of ProblemDetail is no longer set automatically" and "This is opt-in through WebMvcConfigurer" | 2026-12-24 | 2027-03-24 |
| `er-fastapi` | FastAPI's own JSON by default, a 422's `detail` a list; handle Starlette's `HTTPException` | [Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/), [Starlette](https://starlette.dev/exceptions/) | "These handlers are in charge of returning the default JSON responses when you raise an HTTPException and when the request has invalid data." and "you should register it for Starlette's HTTPException" and "\"detail\": [ { \"loc\": [" | 2026-11-24 | 2027-05-24 |
| `er-fastapi-packages` | fastapi-rfc9457 0.2.5 (2026-12-01), fastapi-problem-details 0.1.5 (2026-08-06), MIT; fastapi-problem 0.13.0 (2026-12-18), Apache-2.0 | [PyPI](https://pypi.org/pypi/fastapi-rfc9457/json), [PyPI](https://pypi.org/pypi/fastapi-problem/json), [PyPI](https://pypi.org/pypi/fastapi-problem-details/json) | "\"version\":\"0.2.5\"" and "\"version\":\"0.13.0\"" and "\"version\":\"0.1.5\"" | 2026-12-26 | 2027-03-26 |
| `er-drf` | drf-canon 0.1.0 (2026-09-21), MIT | [PyPI](https://pypi.org/pypi/drf-canon/json) | "\"version\":\"0.1.0\"" | 2026-12-26 | 2027-03-26 |
| `er-fastify` | @fastify/error 5.0.0 (2026-12-05), MIT; Fastify 5 installs 4.x | [README](https://raw.githubusercontent.com/fastify/fastify-error/main/README.md), [npm](https://registry.npmjs.org/@fastify/error) | "The module also exports `createRFC9457Error`" and "\"latest\":\"5.0.0\"" | 2026-12-26 | 2027-03-26 |
| `er-huma` | huma 2.41.0 (2026-11-17), MIT | [README](https://raw.githubusercontent.com/danielgtaylor/huma/main/README.md) | "`application/problem+json` by default" | 2026-12-26 | 2027-06-26 |
| `er-express` | HTML in production, else the stack; a handler takes four arguments, last | [Error handling](https://expressjs.com/en/guide/error-handling.html) | "The body will be the HTML of the status code message when in production environment, otherwise will be err.stack." and "error-handling functions have four arguments instead of three" and "You define error-handling middleware last" | 2026-11-16 | 2027-05-16 |
| `er-go-http` | `http.Error` writes plain text; a panic ends the request unanswered | [net/http](https://pkg.go.dev/net/http) | "The error message should be plain text." and "It recovers the panic, ... either closes the network connection or sends an HTTP/2 RST_STREAM" | 2026-11-16 | 2027-05-16 |
| `er-win32-questions` | Three questions; avoid "please" | [Win32](https://learn.microsoft.com/windows/win32/debug/error-message-guidelines) | "What happened and why?" and "Avoid the word "please". It can be interpreted to mean that a required action is optional." | 2026-11-16 | 2027-05-16 |
| `er-ms-blame` | Don't blame the user | [Writing style](https://learn.microsoft.com/windows/apps/design/style/writing-style) | "it's important that your error message doesn't blame the user." | 2026-11-16 | 2027-05-16 |

## Sources

| Source | Used for | License |
|---|---|---|
| RFC 9457, RFC 9110 | Problem details, status | IETF Trust: short quotes, cited |
| Microsoft Learn: ASP.NET Core, Win32, Windows apps | Defaults; messages | CC BY 4.0: quoted, attributed |
| Spring Boot and Spring Framework docs, wiki | Defaults | Apache-2.0 projects; docs license not re-checked: short quotes, cited |
| GOV.UK Design System | Messages | Open Government Licence v3.0: quoted, attributed |
| FastAPI, Starlette, Express and Go docs; the packages | Defaults | MIT, BSD-3-Clause, CC BY 4.0 and Apache-2.0: short quotes, cited |
