# Outbound requests

Read this when a server fetches a URL that someone else had a hand in: webhooks, link previews,
importing from a URL, image proxies, PDF renderers, and an agent's web tool. The attack is
server-side request forgery, SSRF: the caller aims your server at something only it can reach,
such as a cloud metadata address, an admin page or a database.

Checking and parsing a URL as input is the coding skill's `input-handling`. What an agent may
reach is the agent-engineering skill's `ai-agent-security`. Network rules themselves are
`operations`' `networking-security` and `cloud`.

## Rules

1. **Send only to hosts on a list you keep, whenever you can.** A list of what's blocked is
   always missing something (fact `out-allow`).
2. **Where any public host is allowed, check the address you connect to, not the name.** Resolve
   once, check every address that comes back, then connect to one of those. A name can resolve to
   something else a moment later (fact `out-rebinding`).
3. **Follow no redirect by itself.** Turn it off, or run every check again on each hop (facts
   `out-py-redirect`, `out-net-redirect`, `out-fetch-redirect`).
4. **Allow HTTPS on port 443 only,** with no user name in the URL.
5. **Set a time limit and a size limit** on every fetch.
6. **Put a second wall outside the code:** an egress proxy or firewall that refuses private and
   metadata addresses for the process that fetches.
7. **Harden the metadata service too** (fact `out-imds`), and give the machine's role as little as
   it needs.
8. **Return only what the feature needs,** never the raw reply or the raw error.

### Which addresses to refuse

Everything that isn't a public unicast address: loopback, private ranges, link-local, carrier-grade
NAT, multicast, IPv6 unique-local, and IPv4 addresses wrapped in IPv6. The ones that matter most
in a cloud are the metadata addresses:

<!-- content: allowed, the real metadata addresses a server must refuse -->
```text
169.254.169.254   AWS, Azure and Google Cloud
fd00:ec2::254     AWS over IPv6
```

**A library's "is it public?" isn't enough by itself.** Measured on Python 3.13, `is_global` is
true for IPv4 multicast and for `64:ff9b::7f00:1`, which is loopback behind NAT64. Allow
IPv6 only inside `2000::/3`, the range handed out for public use, and test multicast as well.
OWASP names the same traps.

### In Python

Standard library only. It resolves, checks and connects in one step, and the certificate is
still checked against the name.

```python
import http.client
import ipaddress
import socket
import ssl
from urllib.parse import urlsplit

IPV6_UNICAST = ipaddress.ip_network("2000::/3")
MAX_BYTES = 5_000_000


def is_public(address: str) -> bool:
    ip = ipaddress.ip_address(address)
    ip = getattr(ip, "ipv4_mapped", None) or ip
    if ip.version == 6 and ip not in IPV6_UNICAST:
        return False  # NAT64 and other ranges is_global lets through
    return ip.is_global and not ip.is_multicast


class PublicOnly(http.client.HTTPSConnection):
    def connect(self) -> None:
        found = socket.getaddrinfo(self.host, self.port, type=socket.SOCK_STREAM)
        addresses = [entry[4][0] for entry in found]
        if not addresses or not all(is_public(a) for a in addresses):
            raise ValueError("address not allowed")
        # Connect to the address just checked, not to the name.
        raw = socket.create_connection((addresses[0], self.port), self.timeout)
        context = ssl.create_default_context()
        self.sock = context.wrap_socket(raw, server_hostname=self.host)


def fetch(url: str) -> bytes:
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.port not in (None, 443):
        raise ValueError("URL not allowed")
    connection = PublicOnly(parts.hostname, 443, timeout=10)
    try:
        target = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
        connection.request("GET", target)
        response = connection.getresponse()  # never follows a redirect
        if response.status != 200:
            raise ValueError(f"unexpected status {response.status}")
        body = response.read(MAX_BYTES + 1)
        if len(body) > MAX_BYTES:
            raise ValueError("response too large")
        return body
    finally:
        connection.close()
```

`timeout` covers each socket operation, not the whole fetch: a server that drips bytes can hold
it open, so run it under a deadline of your own.

### In Node.js

`fetch` follows redirects and gives no say over the address. `https.get` takes a `lookup`, and
connects to what that returns. It isn't called for a literal address, so check those apart.

<!-- content: allowed, the reserved ranges the code refuses -->
```javascript
import dns from "node:dns";
import https from "node:https";
import net from "node:net";

const blocked = new net.BlockList();
for (const range of [
  "0.0.0.0/8", "10.0.0.0/8", "100.64.0.0/10", "127.0.0.0/8", "169.254.0.0/16",
  "172.16.0.0/12", "192.0.0.0/24", "192.0.2.0/24", "192.88.99.0/24", "192.168.0.0/16",
  "198.18.0.0/15", "198.51.100.0/24", "203.0.113.0/24", "224.0.0.0/3",
]) {
  const [address, bits] = range.split("/");
  blocked.addSubnet(address, Number(bits), "ipv4");
}
const unicast6 = new net.BlockList();
unicast6.addSubnet("2000::", 3, "ipv6");
for (const [address, bits] of [["2001::", 23], ["2001:db8::", 32], ["2002::", 16], ["3fff::", 20]]) {
  blocked.addSubnet(address, bits, "ipv6");
}

export function isPublic(address) {
  if (net.isIPv4(address)) return !blocked.check(address, "ipv4");
  return net.isIPv6(address) && unicast6.check(address, "ipv6") && !blocked.check(address, "ipv6");
}

// Node connects to exactly what this returns, so nothing resolves the name again.
function lookup(hostname, options, callback) {
  dns.lookup(hostname, { ...options, all: true }, (error, addresses) => {
    if (error) return callback(error);
    if (!addresses.length || !addresses.every(({ address }) => isPublic(address))) {
      return callback(new Error("address not allowed"));
    }
    if (options.all) return callback(null, addresses);
    callback(null, addresses[0].address, addresses[0].family);
  });
}

export function fetchPublic(input, maxBytes = 5_000_000) {
  const url = new URL(input);
  const host = url.hostname.replace(/^\[|\]$/g, "");
  if (url.protocol !== "https:" || url.port !== "" || url.username || url.password) {
    throw new Error("URL not allowed");
  }
  // lookup isn't called for a literal address, so check that here.
  if (net.isIP(host) && !isPublic(host)) throw new Error("address not allowed");
  return new Promise((resolve, reject) => {
    const signal = AbortSignal.timeout(10_000);
    const request = https.get(url, { lookup, signal, agent: false }, (response) => {
      if (response.statusCode !== 200) {
        response.resume();
        return reject(new Error(`unexpected status ${response.statusCode}`));
      }
      const chunks = [];
      let size = 0;
      response.on("data", (chunk) => {
        size += chunk.length;
        if (size > maxBytes) request.destroy(new Error("response too large"));
        else chunks.push(chunk);
      });
      response.on("end", () => resolve(Buffer.concat(chunks)));
      response.on("error", reject);
    });
    request.on("error", reject);
  });
}
```

### In .NET

`HttpClient` follows redirects by default. Build it on a `SocketsHttpHandler` with
`AllowAutoRedirect = false`, `UseProxy = false`, and a `ConnectCallback` that resolves the host,
checks every address and connects a socket to one of them. TLS still checks the name. The
callback isn't used for HTTP/3, so leave the version at its default, and set
`MaxResponseContentBufferSize` and `Timeout`.

### Webhooks you send

The customer chooses the URL, so the whole of this module applies. Check the address at each
delivery, not only when it's saved; send from workers that can reach nothing internal; sign the
body; and don't show the customer the reply.

## Mistakes

- **Checking the name with one lookup and fetching with another.** The answer can change between.
- **Checking the text of the URL** for `localhost` or `127.`. The same address is also
  `2130706433`, `0x7f000001` and `[::ffff:127.0.0.1]`.
- **Checking the first address only,** when the name returned a public and a private one.
- **An allowed host with an open redirect,** and a client that follows it.
- **Trusting the metadata service's required header.** Google and Azure want one, and a request
  whose headers the caller controls can send it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A URL from a user reaches an HTTP client unchecked | `requests.get`, `fetch`, `HttpClient`, a renderer or image library, given input | `BLOCKER` | A host list, or the code above |
| Redirects followed | `allow_redirects`, `redirect`, `AllowAutoRedirect` left at the default | `BLOCKER` where input picks the URL | Off, or each hop checked |
| Checked by name or by text | A regular expression or `startswith` on the URL | `BLOCKER` | Check the connected address |
| No size or time limit | The client's settings | `BLOCKER` in a request handler, else `GAP` | Set both |
| Metadata service open to plain requests | IMDSv1 allowed | `GAP` | Require IMDSv2 |
| No limit on what the process can reach | Egress rules for the service | `GAP` | A proxy or firewall rule |

## Why

### Checking the connected address

- **The reason:** SSRF turns your server into the attacker's browser inside your network, and it
  sits in A01:2025 (fact `sec-a01`). Only the address the socket uses is a fact; the name is a
  claim.
- **What others do:** check the host name, then hand the URL to a client, which looks it up again.
- **What it costs:** forty lines and a test per language. It refuses everything on a network
  that reaches IPv4 only through NAT64, which is the safe way to fail.
- **When to choose differently:** with a fixed list of hosts, the list is enough, redirects off.

### A wall outside the code

- **The reason:** renderers, PDF tools and media libraries fetch by themselves, and no check in
  your code sees them.
- **What it costs:** a proxy to run and rules to keep.
- **When to choose differently:** a service with no route to anything private needs less.

The Python, Node.js and .NET versions were run on 2026-12-24 against loopback, private, metadata,
mapped, NAT64 and multicast addresses, decimal and hexadecimal forms, a name with one public and
one private answer, redirects, an oversized reply and a certificate for another name. Each
refused them all and fetched the good URL.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `out-allow` | Allow lists over block lists | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) | "Deny-lists are bypass-prone. Prefer allow-lists." | 2026-12-24 | 2027-06-24 |
| `out-rebinding` | A list of names doesn't stop rebinding | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) | "Domain allowlisting alone does not prevent DNS rebinding." | 2026-12-24 | 2027-06-24 |
| `out-py-redirect` | `requests` follows redirects unless told not to | [Requests](https://requests.readthedocs.io/en/latest/user/quickstart/) | "By default Requests will perform location redirection for all verbs except HEAD." | 2026-12-24 | 2027-06-24 |
| `out-net-redirect` | .NET follows them by default | [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclienthandler.allowautoredirect) | "The default value is true." | 2026-12-24 | 2027-06-24 |
| `out-fetch-redirect` | So does `fetch` | [MDN](https://developer.mozilla.org/en-US/docs/Web/API/RequestInit) | "Defaults to follow." | 2026-12-24 | 2027-06-24 |
| `out-imds` | Plain IMDSv1 may still be on; require IMDSv2 | [AWS](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html) | "By default, you can use either IMDSv1 or IMDSv2, or both." | 2026-12-24 | 2027-06-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | SSRF and webhook rules | CC BY-SA 4.0: brief quotes with attribution, our own words and code otherwise |
| [Requests](https://requests.readthedocs.io/), [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/), [MDN](https://developer.mozilla.org/) | Redirect defaults | Apache-2.0; CC BY 4.0; CC BY-SA 2.5: short quotes |
| [AWS](https://docs.aws.amazon.com/) | Metadata service | Copyright Amazon: a short quote |
