# Payment fraud and cyber insurance

Read this for money sent to a thief, or about to be: the first hour, changed bank details, fake
invoices, payroll diversion, what a US bank can get back, a rule to adopt, cyber insurance, and the
lists that keep these true.

Stopping mail forged in your name is `email-authentication`. Hijacked mailboxes, MFA and logs are
`microsoft-365-admin`'s, ending sessions `people-leaving`'s, ransomware's first day
`backup-and-recovery`'s, and shop machines `shop-floor-network`'s.

This covers US business accounts, not personal ones. It isn't legal or insurance advice.

## Rules

### Money has gone: the first hour

1. **Phone your own bank's fraud desk now,** on the number from the bank's portal or your contract.
   Say: "This payment was induced by fraud. Recall it, and ask the receiving bank to freeze the
   funds." Have someone who can sign for the company on the call: the bank may want indemnity
   papers (fact `pfi-recall`). Get a case number.
2. **File at ic3.gov, whatever the amount** (fact `pfi-recall`). Give your bank and account, the
   thief's name, bank and account, the date, the amount and what happened. In 2025 the FBI's team
   froze 58% of the money in the cases it took up (fact `pfi-ic3`).
3. **If it went abroad, say so to both.** FinCEN can press foreign authorities once law enforcement
   refers the case, and does best within 72 hours (fact `pfi-72h`). Don't contact FinCEN yourself.
4. **Hold every unpaid item to that payee,** and any payee whose details changed lately.
5. **Notify the cyber and the crime insurer,** through the broker and as the policy says. Don't
   hire a firm first: some policies pay only firms on their list (fact `pfi-panel`).
6. **Phone the real supplier or employee** on the number you had before. The thief may be reading
   their mailbox, or yours. Delete nothing. Save the messages with full headers.
7. **Have IT check your mailbox** for strange sign-ins and forwarding rules, and end its sessions.

Do all of it even days later. The bank comes first because the money moves on.

### What the bank can do

| Payment | What you can ask | What you can't count on |
|---|---|---|
| Wire you sent | Cancel it before the bank accepts it; after that, a recall | Once accepted, a recall works only if the banks agree or their system's rules allow it (fact `pfi-4a-cancel`) |
| ACH credit you sent | A request for return, for any reason. The other bank must answer in 10 banking days | It may say no (fact `pfi-ach-return`). A *reversal* is for listed errors, within 5 banking days (fact `pfi-ach-reversal`); being tricked isn't on the list |
| ACH debit someone pulled | Return as unauthorized, within 2 banking days for a business (fact `pfi-ach-debit`) | The 60 days are for consumers |
| Check | Stop payment until it's paid (fact `pfi-check-stop`) | Forged or altered checks: read statements promptly, 30 days at most (fact `pfi-check-report`) |

- **Tricked isn't hacked.** A wire or ACH credit your own employee sent is an *authorized* order,
  so the bank owes no refund (fact `pfi-4a-auth`).
- **If an intruder sent it,** the bank refunds unless it followed a commercially reasonable
  security procedure you agreed to. Report it at once: interest is lost after 90 days, and the
  claim after a year (fact `pfi-4a-unauth`). Your bank agreement may ask for less. Call a lawyer.
- **The account number wins over the name.** The receiving bank may pay by number, and needn't
  compare them (fact `pfi-4a-number`). A steel buyer lost $558,868.71 that way, and its suit (fact
  `pfi-studco`).
- **Refusing the bank's dual approval in writing can shift the loss to you** (fact `pfi-4a-auth`).
  Turn it on, with ACH debit blocks and positive pay, where the bank pays only checks you listed.

You may still owe the supplier: the steel buyer paid twice. Ask a lawyer before you pay again or
refuse to.

### The written rule, ready to adopt

> **Changing where we send money.** This covers new payees, changed bank details, addresses or phone
> numbers, and payroll deposits.
>
> 1. No email, letter, text, portal message or incoming call is enough to make a change.
> 2. We call the payee on a number we held before the request, never one in it, and speak to a
>    person we know. We ask an employee in person, or call a number held before the request.
> 3. We read back the account's last four digits, and log the date, number, person and caller.
> 4. A second person checks the log and approves the change before any payment runs.
> 5. No call, no change. We wait to pay.
> 6. Nobody can waive this, owners included. Urgency or secrecy is a reason to stop.

- **A new phone number is a change too.** It may be the first step before new bank details.
- **For a new payee,** take the number from the signed contract, not the invoice.
- **You may be under a rule already.** Since June 2026 every business that sends ACH payments needs
  a risk-based way to spot fraud, reviewed yearly (fact `pfi-nacha`).

| The trick | What stops it |
|---|---|
| Changed bank details, from a look-alike address | The call. The thief's own domain passes email checks |
| Hijacked supplier mailbox: the real address, in a real thread | Only the call |
| Fake invoice | An order and a receipt to match it |
| Payroll diversion, by email or a stolen payroll login | The call, and MFA on the payroll site |
| The boss, by email or cloned voice | Calling back; no waivers |

### Cyber insurance

- **Answer the form as if each word will be tested.** Two real ones ask about MFA on remote access
  and email, offline backups, restore or plan tests, EDR (software that watches PCs for attacks),
  training, and past incidents. Both ask whether payment changes are confirmed another way (facts
  `pfi-corvus`, `pfi-hartford`).
- **"All" means all.** If one server, mailbox or person is outside, answer no and explain. IT and
  accounting each check their part before an officer signs.
- **Tell the insurer if an answer changes** before the policy starts (fact `pfi-hartford`).
- **A wrong yes can void the policy from its first day.** A manufacturer attested MFA, was hit by
  ransomware, and agreed to rescission (fact `pfi-ics`). New York's test is whether the insurer
  would have refused the policy (fact `pfi-rescind`), and a knowing lie is also a crime there (fact
  `pfi-nyfraud`). States differ: ask a lawyer.

**The words that decide a claim.** In one Travelers form, *funds transfer fraud* is an order an
outsider sends your bank without your knowledge. It excludes *social engineering fraud*, an
employee misled into paying (fact `pfi-wording`). Policyholder lawyers say cover for the second is
often $250,000 or less, or left out (fact `pfi-sublimit`); no survey was found. Ask the broker in
writing:

1. If our clerk is tricked into paying, which policy pays first, cyber or crime, up to what limit,
   and after what deductible?
2. Is a call-back a condition of that cover? What proof do you want?
3. Are we covered if our mailbox is hijacked and a *customer* pays the thief?
4. How and how fast do we give notice, and when is proof of loss due? One form wants it sworn, in
   120 days (fact `pfi-wording`).
5. Which firms must we use, and what needs consent first?

**In a folder before renewal,** dated: last year's signed form, every user's MFA status, the EDR
count against the equipment list, a restore test, the rule with two log entries, training records,
and what's past support.

### The lists

| List | Holds | Who checks, how often |
|---|---|---|
| Vendors | Verified phone, person, date last called | Accounting, each change; owner samples five a quarter |
| Equipment and software | Who has it, version, end-of-support date | IT, quarterly |
| Accounts | People, admins, vendors, bank and payroll users, MFA | IT monthly; owner reads the bank's |
| Domains, certificates, renewals | Expiry, registrar sign-in, who pays | IT monthly; alerts to two people |
| Emergency numbers | Bank fraud desk, broker, policies, lawyer | Controller, twice a year; on paper |

The intervals are this repository's practice.

## Mistakes

- **Waiting for the police or the insurer before calling the bank.**
- **Expecting a refund because "it was fraud",** or asking for an ACH *reversal*.
- **Quoting "$50,000 and 72 hours" as the FBI's threshold.** IC3 says to file any amount, and
  FinCEN's 72 hours is when it does best, not a cutoff.
- **Replying to the email to verify it,** or calling the number in its signature.
- **Ranking email payment fraud over ransomware on IC3's figures alone:** $3.05 billion against $32
  million in 2025, but the second leaves out downtime (fact `pfi-ic3`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Changes without a call | The last five bank changes, each with a log entry | `BLOCKER` | Adopt the rule; call all five |
| One person can pay | One login adds a payee and releases a payment | `BLOCKER` | Dual approval at the bank |
| Bank's number unknown | Ask accounting; time it | `BLOCKER` | On paper by the desk |
| Form not true | Each "yes" on the signed form against evidence | `BLOCKER` | Tell the broker; a lawyer first if a loss is open |
| Cover unknown | The limit for social engineering | `GAP` | The five questions |
| Lists gone stale | No check date this quarter | `DRIFT` | Name one person |

## Why

### Call before changing

- **The reason:** a hijacked supplier's mail is real mail, so nothing on the screen can settle it.
- **What it costs:** minutes a change, and a late payment now and then.
- **When to choose differently:** a service that proves who owns the account may replace the call,
  if the insurer agrees in writing.

### What isn't settled

Your state's code and your bank agreement decide a real case. Only two application forms and two
policies were read. The rescission rests on the trade press, not the court papers.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pfi-recall` | Recall with indemnity papers; file any amount | [IC3](https://www.ic3.gov/PSA/2024/PSA240911) | "request a recall of the funds along with any necessary indemnification documents" and "Regardless of the amount lost, file a complaint" | 2026-12-26 | 2027-12-26 |
| `pfi-ic3` | 2025: BEC $3,046,598,558, ransomware $32,320,105; $679,013,183 frozen of $1,163,919,846 | [IC3 report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf) | Checked by hand, 2026-12-26: “58% Success Rate” and “creating an artificially low overall ransomware loss rate” | 2026-12-26 | 2027-06-26 |
| `pfi-72h` | Money sent abroad | [FinCEN, April 2026](https://www.fincen.gov/system/files/2026-04/RRPFactSheet.pdf) | Checked by hand, 2026-12-26: “reported to law enforcement within 72 hours of the transaction” | 2026-12-26 | 2027-12-26 |
| `pfi-4a-auth` | Authorized orders; refused procedures | [UCC 4A-202](https://www.law.cornell.edu/ucc/4A/4A-202) | "if that person authorized the order" and "the customer refused, a security procedure" | 2026-12-26 | 2027-12-26 |
| `pfi-4a-unauth` | Unauthorized orders | [UCC 4A-204](https://www.law.cornell.edu/ucc/4A/4A-204); [4A-505](https://www.law.cornell.edu/ucc/4A/4A-505) | "a reasonable time not exceeding 90 days" and "objection to the payment within one year" | 2026-12-26 | 2027-12-26 |
| `pfi-4a-cancel` | Canceling after acceptance | [UCC 4A-211](https://www.law.cornell.edu/ucc/4A/4A-211) | "is not effective unless the receiving bank agrees or a funds-transfer system rule allows" | 2026-12-26 | 2027-12-26 |
| `pfi-4a-number` | Paid by number | [UCC 4A-207](https://www.law.cornell.edu/ucc/4A/4A-207) | "need not determine whether the name and number refer to the same person" | 2026-12-26 | 2027-12-26 |
| `pfi-studco` | A 2018 case, decided 2025 | [Fourth Circuit](https://www.ca4.uscourts.gov/opinions/231148.P.pdf) | Checked by hand, 2026-12-26: “no liability under § 8.4A-207 unless it had actual knowledge” | 2026-12-26 | 2027-12-26 |
| `pfi-ach-return` | Request for return | [Nacha](https://www.nacha.org/rules/risk-management-topics-october-1-2024) | "to request a return from the RDFI for any reason" and "Compliance by the RDFI would remain optional." | 2026-12-26 | 2027-12-26 |
| `pfi-ach-reversal` | Reversals | [Nacha](https://www.nacha.org/news/second-chance-understanding-ach-reversals) | "within five banking days of the original settlement date" | 2026-12-29 | 2027-12-29 |
| `pfi-ach-debit` | Business debits | [Nacha guide](https://www.nacha.org/sites/default/files/2024-10/RMAG_Originator_Essentials.pdf) | Checked by hand, 2026-12-26: “Corporate SEC codes allow for standard right of return (two days).” | 2026-12-26 | 2027-12-26 |
| `pfi-nacha` | All business senders since 2026-06-19 | [Nacha, Phase 2](https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-2) | "regardless of origination or transmission volume" and "at least annually" | 2026-12-26 | 2027-06-26 |
| `pfi-check-stop` | Stop payment | [UCC 4-403](https://www.law.cornell.edu/ucc/4/4-403) | "A stop-payment order is effective for six months" | 2026-12-26 | 2027-12-26 |
| `pfi-check-report` | Repeat forgeries by one person; a year for any | [UCC 4-406](https://www.law.cornell.edu/ucc/4/4-406) | "a reasonable period of time, not exceeding 30 days" | 2026-12-26 | 2027-12-26 |
| `pfi-corvus` | Version 3.2, question 19 | [Corvus form](https://info.corvusinsurance.com/hubfs/Corvus%20Smart%20Cyber%20Application.pdf) | Checked by hand, 2026-12-26: “via a separate means of communication” | 2026-12-26 | 2027-12-26 |
| `pfi-hartford` | CB 00 H027, for revenue of $10M or more | [Hartford form](https://hig-res.cloudinary.com/image/upload/cyberchoice_cyber_new_business_application.pdf) | Checked by hand, 2026-12-26: “confirming all funds transfer requests” and “IMMEDIATELY NOTIFY THE INSURER OF SUCH CHANGES” | 2026-12-26 | 2027-12-26 |
| `pfi-ics` | Travelers v. ICS, 2022 | [Insurance Journal](https://www.insurancejournal.com/news/national/2022/08/30/682564.htm) | "null and void, from its inception" | 2026-12-26 | 2027-12-26 |
| `pfi-rescind` | New York Insurance Law 3105 | [NY regulator](https://www.dfs.ny.gov/insurance/ogco2004/rg040813.htm) | "would have led to a refusal by the insurer to make such contract" | 2026-12-26 | 2027-12-26 |
| `pfi-nyfraud` | Up to $5,000 and the claim's value | [11 NYCRR 86.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-86.4) | "a civil penalty not to exceed five thousand dollars" | 2026-12-26 | 2027-12-26 |
| `pfi-wording` | CYB-16002, 06-20 | [Travelers sample](https://foragents.travelers.com/lscontent/iw-documents/business/technology/tech-cyberrisk-cov-details-CYB-16002.pdf) | Checked by hand, 2026-12-26: “Does not include Social Engineering Fraud.” and “sworn Proof of Loss within 120 days” | 2026-12-26 | 2027-12-26 |
| `pfi-panel` | One insurer's breach costs | [Hiscox form](https://www.hiscox.com/documents/brokers/cyber/CyberClear_Admitted_Cyber_Coverage_Part.pdf) | Checked by hand, 2026-12-26: “must be provided by a firm or vendor on our breach response providers list” | 2026-12-26 | 2027-12-26 |
| `pfi-sublimit` | Lawyers' account, not a survey | [Insurance Journal, 2026](https://www.insurancejournal.com/magazines/mag-features/2026/06/22/874411.htm) | "often $250,000 in total coverage or less" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [IC3](https://www.ic3.gov/), FinCEN, Fourth Circuit | Losses, recovery, a case | US government works |
| [Cornell LII](https://www.law.cornell.edu/ucc), [Nacha](https://www.nacha.org/), NY regulator | Payment and insurance law | Short quotes |
| Insurers' forms, Insurance Journal | Wording, practice | Short quotes |
