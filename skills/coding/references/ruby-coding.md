# Ruby coding

Read this for writing, reviewing or fixing Ruby 3.3 to 4.0: which branch to target, Bundler,
frozen string literals, RuboCop and Standard, RBS, Steep and Sorbet, YJIT and ZJIT, RSpec and
Minitest, loading YAML and Marshal data, running commands, and Rails versions and Strong
Parameters.

Errors are `error-handling`'s, `cause` included (fact `eh-ruby-cause`); semantic_logger
`logging-libraries`'; test design the testing skill's; `Gemfile.lock` and invented gems
`security`'s `supply-chain-security` (fact `bundler-frozen`); YAML in general `config-formats`';
HTML output `web-security`'s; input `input-handling`'s.

## Rules

1. **Target a supported branch, and pin it.** 4.0 and 3.4 are in normal maintenance; 3.3 gets
   security and chosen fixes until an expected end of life on 2027-03-31; 3.2 has ended (fact
   `rb-branches`). The newest branch gets a patch release every two months (fact
   `rb-patch-cadence`). Name it in `.ruby-version`, which the Gemfile's `ruby file:` can read
   (fact `rb-gemfile-ruby`); a gem sets `required_ruby_version`.
2. **Bundler for every dependency, and `bundle exec` for every tool.** An application commits
   `Gemfile.lock`, and CI installs it frozen.
3. **Keep `# frozen_string_literal: true` at the top of each file.** Ruby 4.0 doesn't freeze
   literals by default; the change was deferred (fact `rb-frozen-deferred`). Since 3.4 mutating
   an unfrozen literal warns only with `-W:deprecated` (fact `rb-chilled`), so run the tests
   with it.
4. **Lint and format with RuboCop or Standard, in CI.** RuboCop adds new cops as pending, and
   asks you to set `NewCops` (fact `rb-rubocop-pending`); Standard is RuboCop with a
   configuration you can't change (fact `rb-standard`).
5. **Types are optional; add them gradually.** RBS signatures checked by Steep, or Sorbet's
   inline `sig` and `# typed:` levels (facts `rb-type-tools`, `rb-sorbet-typed`). Pick one.
6. **YJIT in production, not ZJIT.** 4.0's ZJIT is slower than YJIT, and its release notes
   advise against deploying it (fact `rb-zjit`).
7. **Outside data never reaches `Marshal.load` or `YAML.unsafe_load`.** Parse it with
   `JSON.parse` or `YAML.safe_load` (facts `rb-marshal`, `rb-psych-load`).
8. **Run commands with separate arguments, never a string built from input** (Security,
   below).

### Versions

| Branch | Released | Phase on 2026-12-03 | End of life |
|---|---|---|---|
| 4.0 | 2025-12-25 | Normal maintenance | Not announced |
| 3.4 | 2024-12-25 | Normal maintenance | Not announced |
| 3.3 | 2023-12-25 | Legacy maintenance | 2027-03-31, expected |
| 3.2 | 2022-12-25 | Ended | 2026-04-01 |

3.4 made Prism the default parser and added `it` for a block's parameter (fact `rb-34`). 4.0
made `Set` a core class, added the experimental Ruby Box and ZJIT (fact `rb-40`), and removed
process creation by `Kernel#open` and `IO` methods with a leading `|` (fact `rb-open-pipe`).

### The project and its tools

```ruby
# frozen_string_literal: true

source "https://rubygems.org"

ruby file: ".ruby-version"

group :development, :test do
  gem "rubocop", require: false
  gem "rspec", require: false
end
```

```yaml
# .rubocop.yml
AllCops:
  NewCops: enable
  TargetRubyVersion: 3.4
```

The CI steps, each failing on a finding:

```sh
bundle config set frozen true
bundle install
RUBYOPT=-W:deprecated bundle exec rspec
bundle exec rubocop
```

On 2026-12-03: RuboCop 1.93.0 and Standard 1.57.0 (fact `rb-lint-versions`); RSpec 3.13 and
Minitest 6 (fact `tp-ruby-tools`).

### Security

- **Deserializing:** `Marshal.load` on untrusted data can run code; so can `YAML.unsafe_load`.
  `YAML.load` has been `safe_load` with symbols allowed since Psych 4 (fact `rb-psych-load`),
  but say `safe_load` and list any `permitted_classes`.
- **Commands:** `system`, `exec`, `spawn`, backticks and `%x` pass a string to a shell (fact
  `rb-command-injection`). Give the program and each argument separately, and set `exception:
  true` so a failure raises (fact `rb-system`).
- **`send` and `constantize` on input** call whatever the input names: map input to an allowed
  method or class instead.

```ruby
# frozen_string_literal: true

require "yaml"

def read_settings(text)
  YAML.safe_load(text, permitted_classes: [], aliases: false)
end

def archive(path)
  system("tar", "-czf", "#{path}.tar.gz", "--", path, exception: true)
end
```

### Rails

Rails 8.1 is the newest series, released last on 2026-11-04, and needs Ruby 3.2 or later (fact
`rb-rails-version`). The maintenance page lists 8.1's bug fixes until 2026-10-10 and its security
fixes until 2027-10-10, and 8.0's security fixes until 2026-11-07 (fact `rb-rails-maintenance`).
The same policy extends the previous series' support when no feature release comes for a year (fact
`rb-rails-extension`), and no new series has come since 8.1.0, so whether 8.1 still gets bug fixes
isn't settled: be on 8.1 either way. Upgrade one minor version at a time, Ruby first (fact
`rb-rails-upgrade`).

- **Strong Parameters:** request parameters can't be mass-assigned until permitted (fact
  `rb-strong-params`). `params.expect` requires and permits in one call.
- **Brakeman** scans a Rails application for injection and more; it's free for non-commercial
  use only (fact `rb-brakeman`), so read its license before a company uses it.

```ruby
class OrdersController < ApplicationController
  def create
    order = Order.create!(order_params)
    redirect_to order
  end

  private

  def order_params
    params.expect(order: [:quantity, :note])
  end
end
```

## Mistakes

- **Removing `# frozen_string_literal: true` "because Ruby 4 freezes literals".** It doesn't.
- **ZJIT recommended for production.**
- **`Marshal.load` on a cookie, a cache from another service, or an upload.**
- **`YAML.load` "is unsafe, so use `unsafe_load`",** which reads the advice backwards.
- **``system("convert #{name} out.png")``** or backticks with input in them.
- **`params.require(:order).permit!`**, or `permit` with every attribute, `admin` included.
- **`open(name)` with input:** a leading `|` ran a command before 4.0. Use `File.open`.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Supported branch | `.ruby-version`, the Gemfile's `ruby`, the CI matrix or image naming 3.2 or older | `GAP`; `BLOCKER` when public-facing | 3.4 or 4.0 (fact `rb-branches`) |
| Lockfile | An application with no committed `Gemfile.lock`, or CI not frozen | `GAP` | Commit it; `frozen true` |
| Lint in CI | No RuboCop or Standard step | `GAP` | Add one |
| Pending cops | `.rubocop.yml` without `NewCops` | `DRIFT` | `enable`, or `disable` with a date |
| Frozen literals | Files without the magic comment, where the project uses it | `DRIFT` | RuboCop's `Style/FrozenStringLiteralComment` |
| Unsafe loads | `Marshal.load`, `unsafe_load`, `YAML.load(` of outside data | `BLOCKER` on outside input, else `GAP` | `JSON.parse` or `safe_load` |
| Shell strings | `system("…#{`, backticks or `%x` with interpolation, `open(` on input | `BLOCKER` on outside input, else `GAP` | Separate arguments |
| Rails series | `gem "rails"` below 8.1 | `GAP` | 8.1, one minor at a time |
| Rails scanning | A Rails app with no Brakeman or equivalent in CI | `GAP` | Add one its license allows |

```sh
git grep -nE 'Marshal\.load|unsafe_load|YAML\.load\(|`[^`]*#\{|%x|system\("[^"]*#\{|\.permit!' -- '*.rb'
```

## Why

**1. A supported branch.** Ruby's branches have no fixed length: the branch page dates each end
of life as it's announced, so read it rather than counting. Cost: a yearly move. Otherwise: a
gem supports the oldest branch its users run, tested on each.

**2. Bundler, frozen.** Only a lock installed unchanged makes two runs test the same code.

**3. The magic comment.** It makes a mutation of a literal fail now instead of at whatever
release freezes them, and it saves allocations. Cost: a line per file, which RuboCop adds.
Otherwise: a project that has measured its string mutations under `-W:deprecated` and has none
may drop it, at the risk of new ones.

**4. RuboCop or Standard.** Standard ends style arguments; RuboCop fits a codebase with its own
rules. `NewCops: enable` takes each new cop on upgrade; `disable` keeps CI stable, at the cost
of reviewing them by hand.

**5. Gradual types.** Ruby has no checker built in, and both tools cost signatures. Sorbet puts
types inline; RBS is Ruby's own format, in files beside the code. Start where bugs cluster.

**6. YJIT.** A faster JIT that's still experimental trades speed you have for faults you
don't. Revisit ZJIT when a release calls it ready.

**7. Safe loading.** `Marshal` and unsafe YAML build any object the data names, and a crafted
object chain runs code. Cost: listing the classes you allow.

**8. Separate arguments.** A string with shell characters goes to a shell, and input becomes a
command. Cost: none; it's also clearer.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rb-branches` | 4.0 and 3.4 in normal maintenance; 3.3's end of life expected 2027-03-31; 3.2 ended 2026-04-01 | [Branches](https://www.ruby-lang.org/en/downloads/branches/) | "status: normal maintenance release date: 2025-12-25" and "eol: 2027-03-31 (expected)" and "eol: 2026-04-01" | 2026-12-03 | 2027-03-03 |
| `rb-patch-cadence` | The newest branch gets a patch every two months | [4.0.1](https://www.ruby-lang.org/en/news/2026/01/13/ruby-4-0-1-released/) | "every two months following the most recent release" | 2026-12-03 | 2027-06-03 |
| `rb-frozen-deferred` | Frozen literals by default were deferred past 4.0 | [Feature #20205](https://bugs.ruby-lang.org/issues/20205) | "I am not going to make frozen-string-literal default this year" | 2026-12-03 | 2027-06-03 |
| `rb-gemfile-ruby` | A Gemfile can read the Ruby version from a file | [Gemfile](https://guides.rubygems.org/gemfile/) | "you can use the file option instead" | 2026-12-03 | 2027-12-03 |
| `rb-chilled` | 3.4 warns on mutating a literal only with `-W:deprecated` | [3.4 NEWS](https://docs.ruby-lang.org/en/3.4/NEWS_md.html) | "These warnings can be enabled with -W:deprecated" | 2026-12-03 | 2027-12-03 |
| `rb-34` | 3.4: `it`, and Prism as the default parser | [3.4.0](https://www.ruby-lang.org/en/news/2024/12/25/ruby-3-4-0-released/) | "adds it block parameter reference" and "Switch the default parser from parse.y to Prism." | 2026-12-03 | 2027-12-03 |
| `rb-40` | 4.0: `Set` in core; Ruby Box and ZJIT | [4.0.0](https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/) | "Set is now a core class" and "Ruby Box is a new (experimental) feature" | 2026-12-03 | 2027-12-03 |
| `rb-zjit` | ZJIT is slower than YJIT; not for production in 4.0 | [4.0.0](https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/) | "ZJIT is faster than the interpreter, but not yet as fast as YJIT" and "advise against deploying it in production for now" | 2026-12-03 | 2027-03-03 |
| `rb-open-pipe` | 4.0 removed process creation by a leading pipe | [4.0.0](https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/) | "process creation by Kernel#open with a leading" | 2026-12-03 | 2027-12-03 |
| `rb-rubocop-pending` | RuboCop adds new cops as pending; `NewCops` decides | [Versioning](https://raw.githubusercontent.com/rubocop/rubocop/master/docs/modules/ROOT/pages/versioning.adoc) | "new cops (added as *pending*)" and "set NewCops to either enable or disable" | 2026-12-03 | 2027-06-03 |
| `rb-standard` | Standard is RuboCop with a fixed configuration | [README](https://raw.githubusercontent.com/standardrb/standard/main/README.md) | "unconfigurable configuration" | 2026-12-03 | 2027-12-03 |
| `rb-lint-versions` | RuboCop 1.93.0, Standard 1.57.0 | [rubocop](https://rubygems.org/api/v1/versions/rubocop.json), [standard](https://rubygems.org/api/v1/versions/standard.json) | "1.93.0" and "1.57.0" | 2026-12-03 | 2027-03-03 |
| `rb-type-tools` | Sorbet 0.6.13739, Steep 2.1.0, RBS 4.2.0 | [sorbet](https://rubygems.org/api/v1/versions/sorbet.json), [steep](https://rubygems.org/api/v1/versions/steep.json), [rbs](https://rubygems.org/api/v1/versions/rbs.json) | "0.6.13739" and "2.1.0" and "4.2.0" | 2026-12-03 | 2027-03-03 |
| `rb-sorbet-typed` | Sorbet checks a file once it's marked `# typed: true` | [Adopting Sorbet](https://sorbet.org/docs/adopting) | "type checking happens when we add # typed: true to files" | 2026-12-03 | 2027-12-03 |
| `rb-marshal` | Never unmarshal untrusted data | [Marshal](https://docs.ruby-lang.org/en/master/Marshal.html) | "you should never unmarshal user supplied input or other untrusted data" | 2026-12-03 | 2027-12-03 |
| `rb-psych-load` | `YAML.load` is `safe_load` with symbols | [Psych](https://docs.ruby-lang.org/en/master/Psych.html) | "similar to safe_load except that Symbol objects are allowed by default" | 2026-12-03 | 2027-12-03 |
| `rb-command-injection` | These methods take a shell command | [Command injection](https://docs.ruby-lang.org/en/master/security/command_injection_rdoc.html) | "should not be called with unknown or unsanitized commands" and "Kernel.system" | 2026-12-03 | 2027-12-03 |
| `rb-system` | `system` takes a path and arguments, and raises on request | [Kernel](https://docs.ruby-lang.org/en/master/Kernel.html) | "system([env, ] exe_path, *args" and "if keyword argument exception is set to true" | 2026-12-03 | 2027-12-03 |
| `rb-rails-version` | The newest Rails, of 2026-11-04, is in the 8.1 series, needing Ruby 3.2 | [rails](https://rubygems.org/api/v1/versions/rails.json) | "8.1.4" and "2026-11-04" and ">= 3.2.0" | 2026-12-03 | 2027-03-03 |
| `rb-rails-maintenance` | 8.1: bug fixes listed until 2026-10-10, security until 2027-10-10; 8.0's security ended 2026-11-07 | [Maintenance](https://rubyonrails.org/maintenance) | "8.1.x - supported until October 10, 2026" and "8.1.x - supported until October 10, 2027" and "8.0.x - supported until November 7, 2026" | 2026-12-03 | 2027-03-03 |
| `rb-rails-extension` | No release in a year extends the previous one | [Maintenance](https://rubyonrails.org/maintenance) | "we will extend the support period for the previous release until the next release is made" | 2026-12-03 | 2027-03-03 |
| `rb-rails-upgrade` | Upgrade one minor at a time, Ruby first | [Upgrading](https://guides.rubyonrails.org/upgrading_ruby_on_rails.html) | "one minor version at a time" and "upgrade to the latest Ruby you can first" | 2026-12-03 | 2027-12-03 |
| `rb-strong-params` | Parameters must be permitted before mass assignment | [Action Controller](https://guides.rubyonrails.org/action_controller_overview.html) | "until they have been explicitly permitted" and "concise and safe way to require and permit parameters" | 2026-12-03 | 2027-12-03 |
| `rb-brakeman` | Brakeman is free for non-commercial use | [README](https://raw.githubusercontent.com/presidentbeef/brakeman/main/README.md) | "Brakeman is free for non-commercial use." | 2026-12-03 | 2027-06-03 |

## Sources

The rules, examples and commands are this module's own; nothing is adapted from the Rails Guides.

| Source | Used for | License |
|---|---|---|
| [ruby-lang.org](https://www.ruby-lang.org/en/), its docs and issue tracker | Branches, releases, core classes | Not stated on the pages: short quotes |
| [Rails Guides](https://guides.rubyonrails.org/) | Strong Parameters, upgrading | CC BY-SA 4.0: short quotes, attributed, nothing adapted |
| [rubyonrails.org](https://rubyonrails.org/maintenance) | Maintenance policy | Not stated: short quotes |
| RuboCop, Standard, Sorbet, Brakeman, [RubyGems](https://rubygems.org/) | Tools, versions | Their own terms: short quotes |
