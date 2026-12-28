# Verification: R71 work instructions people follow (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited, but for links to document-sharing sites, which are now plain notes.

Checked 2026-12-28 for the module `work-instructions`. Of 24 claims, 13 were verified, 7 were
contradicted in whole or part and 4 couldn't be checked and aren't used. 4 more rows fill gaps the
report named, from sources it didn't open. Studies were read as abstracts through PubMed's public API,
except two read whole. Most of the measured evidence comes from hospitals, cockpits and classrooms, not
from metal shops, and the module says what each one measured.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| ISO 9001:2026 is current; 2015 certificates to 2029-09-30 | verified; the dates are already in `shop-quality` | ISO/TC 176/SC 2 news |
| No procedure is asked for every task, 2026 included | verified by a registrar, writing from the draft months before publication; the 2026 text was not read | PJR |
| Lockout: written steps, certificate, retraining on change | verified | eCFR text of 2026-12-22, 1910.147(c); Cornell |
| Chemical training at first assignment and each new hazard | verified; left to `shop-safety-program` | eCFR text of 2026-12-22, 1910.1200(h) |
| Handing out procedures isn't training (OSHA letter, 2005-10-24) | couldn't be checked: osha.gov refuses scripts. The module makes the point from the rules and Oregon's memo | none |
| Learning styles have no good evidence | verified | Pashler, 2008 |
| Best gap grows with how long it must last | verified, for words; 317 experiments | Cepeda, 2006 |
| Spaced practice, d = 0.46 over 63 studies | couldn't be checked: the report's link is a copy on a third party's site, and no free abstract was found | ERIC, Crossref |
| Spanish 92%, Chinese 81% right; 2% and 8% harmful (search text in the report) | verified at the paper | Khoong, 2019, PMC |
| One machine-translation error came from complicated English | couldn't be checked: secondary | a news release, not opened |
| TWI: 11,575 firms, lasting effects | verified in the abstract; its percentages are not used | Bianchi and Giorcelli, 2022, RePEc |
| TWI has "the best record" | contradicted: no comparison with another method was found, as the report says | the same |
| Steps, key points and reasons are TWI's breakdown, and a skilled person reads its step column | contradicted: the 1944 course has two columns, steps and key points, and says the sheet is "NOT to be given to workers" | the 1944 manual, govinfo |
| The four steps of Job Instruction (manual not opened in the report) | verified | the 1944 manual |
| Surgery checklists: 1.5% to 0.8% in 8 hospitals; 0.71% to 0.65% in 101 (search text in the report) | verified | Haynes, 2009; Urbach, 2014 |
| No source on long checklists | contradicted: a 1990 NASA study reports pilots skipping items in long ones | NASA CR-177549 |
| No source that one action a step is followed best | contradicted in part: HSE lists it as good practice. That is guidance, not a measurement | HSE's procedures audit tool |
| No source that people follow what they helped write | contradicted in part: HSE says so, again as guidance | HSE, *Revitalising procedures* |
| No source on pictures | contradicted in part: a review covers pictures with text. Photo against drawing is still not found | Houts, 2006 |
| Take a value from the drawing or manual by reference | contradicted in part: HSE says not to send the reader to a table kept elsewhere. The module puts the value on the page with its source | HSE, *Revitalising procedures* |
| Learners who knew more spotted wrong AI feedback, N = 252 | verified; its license is CC BY-NC-ND 4.0 | Steinbach, 2025, PDF |
| A warning right before its step | verified at a free source | HSE's procedures audit tool |
| ANSI Z535.6-2023, placement of safety messages | couldn't be checked: ANSI's blog refused | none |
| Pharmacy pilot, 80% fewer defects | verified, and not used: one site, no control | Munir, 2022, PMC |
| Newer machine translation: ChatGPT-4 and Google, three languages | added | Kong, 2026 |
| Training by example, 117 studies | added | Taylor, 2005 |
| Training in words and a language workers know | added | Oregon OSHA, 2010; 1910.134(k) |
| Gear training ends in showing they can use it | added | eCFR text of 2026-12-22, 1910.132(f) |
| The rest of the report | not used | LibreOffice versions, installs, QR codes and AI vendors: not checked one by one |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R71 · FORM: research-result v1
Save as: R71-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R71: Work instructions and training people on a shop floor or in an office follow

The edition of ISO 9001 in force today is ISO 9001:2026, published 16 September 2026, not the 2015 edition.\[1\]\[2\] OSHA has said in writing that handing out written procedures is not training.\[3\] Of the eight beliefs, the TWI and checklist items overreach the evidence. "Learning styles" is confirmed as unsupported.\[4\] The rest are either reasonable but unproven by any source opened in this run, or confirmed with refinements. Module named: `work-instructions` (new). Facts to file: rows 1–24 of the Facts table.

## 1. Summary

**TL;DR**
- ISO 9001:2026 is the current edition (published 16 September 2026). ISO 9001:2015 certificates stay valid until 30 September 2029, and from 31 March 2028 new accredited certificates may only be issued to the 2026 edition. The "no written procedure for every task" belief matches the 2015 edition and secondary readings of 2026, but this run did not open the 2026 clause text itself.
- For OSHA, a written instruction supports training but never replaces it. In OSHA's 2005 interpretation letter, giving out lockout/tagout procedures or safety data sheets does not meet the training rules, and HazCom training must give workers a chance to ask questions.
- Teach from instructions with a show–try–check method and spaced practice. Spaced practice beat massed practice with a mean effect of d = 0.46 across 63 studies, smaller for complex tasks. TWI has real but quasi-experimental firm-level evidence and no head-to-head trial, so "best record" is not established.

**Further points**
- Matching instruction to a "learning style" has no adequate evidence base (Pashler et al., 2008).\[4\] Do not build training plans on learning-style questionnaires.
- Write steps in active voice and present tense, with short words and short sections (Digital.gov).\[5\] In procedures, the imperative ("Clamp the part") is the active form.
- Machine translation of instructions makes errors that can harm. In one emergency-discharge study (Khoong et al., JAMA Intern Med 2019), 2% of Spanish and 8% of Chinese sentence translations had potential for significant harm (figures from the publisher's search-result text; the opened page truncated before the Results). Have a bilingual person who does the work check every translated safety step.
- AI-written feedback with errors was spotted far more by learners who already knew the subject (Steinbach et al., 2025).\[6\] New workers, the people instructions are written for, are the least able to catch an AI tool's invented step.
- TWI training raised trained firms' sales 5.3% within a year and productivity up to 27% after 10 years, against firms that applied but were not trained (Bianchi & Giorcelli, 2022).\[7\] The effect is for all three TWI modules together, not Job Instruction alone.
- A modern Job Instruction pilot in a hospital pharmacy reported an 80% reduction in aseptic defects in one area (Munir et al., 2022).\[8\] It was a single site with no control group and no statistics.
- The surgical-checklist evidence is contested. Deaths fell from 1.5% to 0.8% (P=0.003) in an 8-hospital before–after study (Haynes et al., NEJM 2009), but adjusted mortality moved only from 0.71% to 0.65% (P=0.13) across 101 Ontario hospitals (Urbach et al., NEJM 2014) (both from publisher search-result text; see Not found).
- Retrain when the method changes, not only when the machine changes. OSHA says workers need supplemental training when using different methods to control the same energy sources.\[3\]
- 29 CFR 1910.147 (lockout/tagout) has had no changes after 3 January 2017, per eCFR as of 22 December 2026.\[9\] Your LOTO training content does not need a 2026 regulatory update.
- ANSI Z535.6-2023 covers the design and location of safety messages in manuals and instructions.\[10\] Use its signal-word layout for warnings placed immediately before the step they guard.
- Treat any vendor's AI feature as one product's feature. Ground every AI draft in your own source documents, mark every number as sourced or a placeholder, and have the process owner and an operator prove it on the machine or system before release.
- Write "not found" against the photo-versus-line-drawing and "people follow what they helped write" beliefs. No source opened in this run measured them. Keep them as practice, not as cited fact.

## 2. Corrections

| # | What we believed | What is right | Source |
|---|---|---|---|
| C1 | "A new edition was due in 2026." | It is no longer due: ISO 9001:2026 was published on 16 September 2026 and is the edition in force. Organisations already certified to ISO 9001:2015 have until 30 September 2029 to transition. From 31 March 2028, new and initial accredited certifications may only be issued to ISO 9001:2026.\[2\] | ISO/TC 176/SC 2 news, 28 Sep 2026: https://committee.iso.org/sites/tc176sc2/home/news/content-left-area/news-and-updates/news-2.html ; iso.org: https://www.iso.org/standard/75736.html |
| C2 | "The TWI four-step method still has the best record for teaching a manual job." | Overstated. The best evidence is a quasi-experimental study of 11,575 US firms that applied to TWI (1940–45). Training raised sales and productivity for at least 10 years, but the effects are for TWI training overall,\[7\]\[11\] and no study opened compared Job Instruction head to head with another method. A modern Job Instruction pilot (one hospital pharmacy) reported fewer defects without a control group.\[8\] Say "has good and long-lasting evidence"; do not say "best record". | Bianchi & Giorcelli, JPE 2022 (RePEc abstract and author PDF); Munir et al., Hosp Pharm 2022 (PMC9631004) |
| C3 | "Checklists help most for steps skilled people skip, and long ones are ticked without reading." | Contested, and the second half was not found. The well-known surgical-checklist result (8 hospitals, before–after) was not reproduced in a province-wide study of 101 hospitals.\[12\]\[13\] Both were seen only in search-result text in this run. No source opened measured "long checklists are ticked without reading". Keep checklists short as a design rule, but cite no figure. | See section 9 |
| C4 (refinement) | "Machine translation of safety steps needs a check by a person who does the work and speaks the language." | Confirmed in direction, with an addition: write the English source plainly first. Khoong told the UCSF release (ScienceDaily, 25 Feb 2019; secondary) that one error arose because "It confused the machine because the sentence structure was so complicated," and the release traced most problems to poor grammar or typos in the English original; the authors advised simple sentences. The exact percentages were seen only in search text. | Khoong et al., JAMA Intern Med 2019;179(4):580–582 (page opened, results section not reached); see section 9 |
| C5 (refinement) | "Learning styles have no good evidence behind them." | Confirmed, but state it precisely. The 2008 review found virtually no evidence for the "meshing" interaction and several studies that contradicted it. The authors also say many versions were simply never tested, so "disproved for every version" overstates it.\[4\] | Pashler et al., 2008, PubMed 26162104 |
| C6 (new) | (Not in list) Belief that issuing a procedure counts as OSHA training. | Wrong. OSHA: "The mere distribution of lockout/tagout procedures will not meet the training requirements of the Lockout/Tagout standard for such employees."\[3\] The same applies to HazCom and safety data sheets.\[3\] | OSHA interpretation letter, 24 Oct 2005 |

Items not corrected but not confirmed by any opened source: "one action a step, with the reason and a picture" (no measured study opened), "photos age quickly; line drawings teach some tasks better" (not found), "people follow an instruction they helped write more often" (not found). See section 9.

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Edition of ISO 9001 in force | ISO 9001:2026 | https://www.iso.org/standard/75736.html | "ISO 9001:2026 is the International Standard for quality management systems"\[1\] | page dated 2026-06-05 in metadata; read 2026-12-28 |
| 2 | Transition deadline for 2015 certificates | 30 Sep 2029; new certs 2026-only from 31 Mar 2028; ABs ready by 31 Mar 2027; CB declarations by 30 Jun 2027; AB decisions by 30 Sep 2027\[2\] | https://committee.iso.org/sites/tc176sc2/home/news/content-left-area/news-and-updates/news-2.html | "Organisations already certified to ISO 9001:2015 will have until 30 September 2029" | 2026-09-28 |
| 3 | Publication date of ISO 9001:2026 | 16 Sep 2026 | same as row 2 | (paraphrase; one quote per copyrighted source used in row 2) | 2026-09-28 |
| 4 | Current ISO guidance on documented information | ISO 10013:2021 (Edition 1, 2021-03) | https://www.iso.org/standard/75736.html | page title: "ISO 10013:2021 - Quality management systems — Guidance for documented information" (title, not a sentence)\[1\] | read 2026-12-28 |
| 5 | Handing out LOTO procedures is not training | OSHA interpretation | https://www.osha.gov/laws-regs/standardinterpretations/2005-10-24-0 | "The mere distribution of lockout/tagout procedures will not meet the training requirements of the Lockout/Tagout standard for such employees."\[3\] | 2005-10-24 |
| 6 | Handing out safety data sheets is not HazCom training | OSHA interpretation | same as row 5 | "The HCS training requirements are not satisfied by merely providing employees with copies of MSDSs."\[3\] | 2005-10-24 |
| 7 | HazCom training must allow questions | OSHA directive quoted in letter | same as row 5 | "This can be accomplished in many ways (audio visual, classroom instruction, interactive video), and should include an opportunity for employees to ask questions to ensure that they understand the information presented to them."\[3\] | 2005-10-24 |
| 8 | When HazCom training is due | initial assignment and new hazard | same as row 5 | "Employers must provide training on hazardous chemicals in an employee's work area when the employee receives his/her initial work assignment and whenever a new physical or health hazard is introduced into the employee's work area."\[3\]\[14\] | 2005-10-24 |
| 9 | Retrain on changed methods | supplemental training | same as row 5 | "Likewise, authorized employees must receive additional or supplemental training when using different methods to control the same hazardous energy sources that they have controlled in other contexts."\[3\] | 2005-10-24 |
| 10 | Training must reach proficiency, not attendance | OSHA interpretation | same as row 5 | "If prior training is insufficient to allow an authorized employee to follow an energy control procedure and to protect him/herself when servicing or maintaining a machine or piece of equipment, the employer is obligated to provide additional or supplemental training adequate to permit such proficiency."\[3\] | 2005-10-24 |
| 11 | Limits of interpretation letters | cannot add duties | same as row 5 | "Our interpretation letters explain these requirements and how they apply to particular circumstances, but they cannot create additional employer obligations."\[3\] | 2005-10-24 |
| 12 | LOTO rule unchanged since 2017 | no changes after 1/03/2017 | https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-J/section-1910.147 | "No changes found for this content after 1/03/2017."\[9\] | eCFR current to 2026-12-22 |
| 13 | eCFR currency | Title 29 current as of 22 Dec 2026 | same as row 12 | "Displaying title 29, up to date as of 12/22/2026."\[9\] | 2026-12-22 |
| 14 | Plain-language features that aid understanding | shorter words, short sections, active voice, present tense\[5\] | https://digital.gov/guides/plain-language/writing | "Research shows that content is easier to understand when you use language made up of, among other things,"\[5\] | 2025-09-15 |
| 15 | Active voice | say who does what | same as row 14 | "Active voice makes it clear who should do what."\[5\] | 2025-09-15 |
| 16 | Present tense | strongest verb form | same as row 14 | "The simplest and strongest form of a verb is present tense."\[5\] | 2025-09-15 |
| 17 | Learning styles | no adequate evidence base | https://pubmed.ncbi.nlm.nih.gov/26162104/ | "no adequate evidence base to justify incorporating learning-styles assessments"\[4\] | 2008-12 |
| 18 | Spaced vs massed practice, task performance | d = 0.46 (63 studies, 112 effect sizes); moderated by task and interval; larger in low-rigour studies\[15\] | https://gwern.net/doc/psychology/spaced-repetition/1999-donovan.pdf (copy of J Appl Psychol 84(5):795–805) | "overall mean weighted effect size of 0.46"\[15\] | 1999-10 |
| 19 | Best spacing grows with retention interval (verbal recall) | 839 assessments, 317 experiments, 184 articles\[16\] | https://pubmed.ncbi.nlm.nih.gov/16719566/ | "the ISI producing maximal retention increased as retention interval increased"\[16\] | 2006-05 |
| 20 | Erroneous AI feedback is detected mainly by those who already know | RCT, N = 252, 0/50/100% hallucinated feedback vs none\[6\] | https://educationaldatamining.org/EDM2025/proceedings/2025.EDM.doctoral-consortium-papers.254/index.html | "high-prior knowledge learners being better at identifying erroneous feedback as inaccurate"\[6\] | 2025-07 |
| 21 | TWI sample | 11,575 US firms that applied, 1940–45\[11\] | https://ideas.repec.org/a/ucp/jpolec/doi10.1086-719277.html | "all 11,575 US firms that applied to the program"\[11\] | JPE 2022, 130(6):1630–1675 |
| 22 | TWI effect size | sales +5.3% at 1 yr, peak +21.7%, +16% at 10 yrs; productivity +6% to +27%\[7\] | https://giorcellimichela.com/papers/bianchi_giorcelli_twi_paper.pdf | "sales of trained firms increased by 5.3% within 1 year"\[7\] | 2022 |
| 23 | Modern Job Instruction pilot | 67 trainers certified, 8 cohorts, 43/43 survey responses; 80% fewer aseptic defects in IV room; stockouts 0.56→0.41 per 100 dispenses\[8\] | https://pmc.ncbi.nlm.nih.gov/articles/PMC9631004 | "80% reduction in aseptic defects"\[8\] | 2022-07-22 |
| 24 | ANSI Z535.6-2023 scope | safety messages in manuals and instructions | https://blog.ansi.org/ansi/ansi-z535-6-2023-product-safety-information/ (secondary: ANSI, not the publisher NEMA) | "requirements for the design and location of product safety messages in collateral materials"\[10\] | 2024-02-02, updated 2026-02-19 |
| 25 | Khoong study bibliographic record | JAMA Intern Med 2019;179(4):580–582, doi 10.1001/jamainternmed.2018.7653\[17\] | https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2725080 | "Published Online: February 25, 2019 JAMA Intern Med 2019;179;(4):580-582"\[17\] | 2019-02-25 |

## 4. Findings

### 4.1 What to write and for whom

**Telling the documents apart.** The working definitions below are this report's recommendation for the module. They are not quoted from a standard: ISO 10013:2021 is the ISO guidance on documented information, but its text is paywalled and was not opened.\[1\]

| Document | Answers | Used | Typical reader |
|---|---|---|---|
| Procedure | Who does what, in what order, across a process (e.g., "Purchasing to receiving") | Read when planning or auditing | Supervisors, office staff, auditors |
| Work instruction | How one person does one task, step by step, with key points and reasons | At the workstation, during the task, by a learner or for an infrequent task | Operator, clerk |
| Checklist | Did I do each critical item? (no "how") | During or after the task, by a skilled person | Skilled operator, inspector |
| Job aid | One fact or decision at the point of use (torque table, decision chart, label key) | Glanced at mid-task | Anyone at that station |
| Training plan | Who learns which tasks, by when, from whom, and how competence is checked | Kept by the supervisor | Supervisor, trainer, quality |

**Which tasks earn one.** ISO 9001 leaves the amount of documented information to the organisation. In the 2015 edition this depends on size, process complexity and the competence of people.\[18\]\[19\] Secondary readings of the 2026 text say the same, but this run did not open the 2026 clause (see section 9). Our rule for a 20–200 person fabricator is to write a work instruction when any one of these holds:
- an error can hurt someone (hazardous energy, lifting, chemicals);
- an error escapes to the customer and is costly to find later;
- the task is done rarely (less than monthly);
- new or temporary people do it;
- people disagree on the right way.

A skilled, frequent, low-consequence task needs no instruction. Training and a competence record are enough.

**Detail for a new person versus a skilled one.** Write one instruction with two layers:
- the step line (action, imperative), which a skilled person reads;
- the key points and reasons, which a learner needs.

A skilled person then reads only the step column. Give the skilled person a checklist derived from the same document, so the two never drift apart. This layering is the TWI job breakdown pattern (important steps, key points, reasons). The original 1944 War Manpower Commission Job Instruction manual is held on GovInfo,\[20\] but this run did not open it (section 9).

**What OSHA requires and does not.** OSHA's training rules are about workers acquiring knowledge and skill, not about paper. The 2005 letter on lockout/tagout and HazCom says plainly that distributing procedures or safety data sheets "will not meet" the training requirements. Training must reach proficiency (Facts 5–10).\[3\] HazCom training is triggered at initial assignment and when a new physical or health hazard enters the work area (Fact 8).\[3\]\[14\] Lockout/tagout needs supplemental training when the control method changes (Fact 9).\[3\] An interpretation letter "cannot create additional employer obligations" (Fact 11).\[3\] It explains the standard; the standard is the duty.

Lockout/tagout itself (29 CFR 1910.147) does require written energy-control procedures. That is the one place in this scope where OSHA does require a written instruction for a task. Its paragraph text was not reached in the opened eCFR page (the fetch truncated), so its wording is under Not found.

**Safety warnings, placed where they're read.** ANSI Z535.6-2023 sets "requirements for the design and location" of safety messages in manuals and instructions (Fact 24).\[10\] Its detailed rules are paywalled and were not opened. Our practice rule, consistent with that scope:
- Put the warning immediately before the step it guards, never in a block at the top.
- Use the signal word (DANGER/WARNING/CAUTION/NOTICE), the hazard, the consequence and the avoidance action.
- Repeat it on the machine with a label, not only in the document.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Document types and when to write one | the same on both (content, not software) | the same on both | the same on both | Company's QMS may already define document types and numbering; follow it |
| ISO 9001:2026 edition and transition dates | the same on both | the same on both | not relevant | Certification body sets the audit date for transition |
| OSHA training rules | the same on both | the same on both | not relevant | Employer duty; training records are company data |
| Buying ISO 10013 / ANSI Z535.6 texts | the same on both (PDF) | the same on both | personal purchase licences usually bar sharing (not checked) | Company licence needed to share inside the firm (not checked) |

### 4.2 How to write one that's followed

**Steps and verbs.** Use one action per step, in active voice and present tense (Facts 14–16). Digital.gov's research-based list is shorter words, short sections, active voice and present tense.\[5\] The belief that "one action a step, with the reason and a picture where the hand or eye goes, is read and followed best" is reasonable practice. However, no study opened in this run measured it as a whole package, so cite it as a design rule, not a finding.

**Reasons.** Give the reason for every key point that a skilled person might be tempted to skip. TWI's job breakdown carries a "reasons" column for this purpose (manual not opened; see section 9). A measured effect of adding reasons was not found.

**Pictures, drawings, video.** No source opened compared photos, line drawings and video for instruction-following. "Photos age quickly; line drawings teach some tasks better" stays unconfirmed. Practical rule (ours):
- Take photos from the worker's viewpoint, with one callout per photo.
- Redraw as line art when the background clutter hides the point, or when the machine guard or part colour changes often.
- Use video to show motion and force (e.g., deburring pressure), and keep a still with callouts in the paper copy.

**Numbers, tolerances, units.**
- Never type a setting or tolerance into an instruction from memory. Reference the drawing and revision, or the machine manual section, and copy the value with its unit and tolerance in the form used on the drawing (e.g., "12.0 ± 0.1 mm").
- Do not mix metric and inch on one sheet unless the drawing does. If it does, give both, with the drawing's unit first.
- Write a number with its unit every time, and do not use symbols that translation can corrupt (e.g., use "mm", not a bare dash).

**Decision points.** Put a decision as an if/then row with both branches shown ("If the burr is higher than [value from drawing], then …; otherwise …"). Every branch must end in an action or a stop-and-call. Never leave "use judgement" without saying whose judgement and how to reach them.

**Reading level and second languages.**
- Readability formulas measure word and sentence length, not whether the reader can do the task. Test the instruction by watching a new person use it (section 4.4).
- For translation, one study found Google Translate mostly accurate for discharge instructions, yet 2% of Spanish and 8% of Chinese sentence translations had potential for significant harm (Khoong et al., 2019, JAMA Intern Med 179(4):580–582; figures from the publisher's search-result text, see section 9).
- Write the English plainly before translating, keep terms consistent (one word per part), and have a bilingual worker who does the task check each safety step in the translation. That check is the confirmed form of belief 7.

#### Worked example A, shop task (ILLUSTRATIVE, written for this report; all values are placeholders)

**WI-[number] Rev [letter] · Deburr and check a laser-cut bracket, part [P/N] · Owner: [name, role] · Review by: [date] · Approved: [name, date]**

Drawing: [drawing number, revision]. Material: [from drawing]. Time: about [measured minutes] per part.
PPE: [from the site's hazard assessment, e.g., safety glasses, cut-resistant gloves rated [level]].

| # | Step (do this) | Key points (how) | Reason (why) |
|---|---|---|---|
| 1 | Check the traveller matches the part. | P/N and revision on the traveller = P/N on the part tag. | A wrong revision means wrong hole positions. |
| 2 | Put on gloves and glasses. | **WARNING – Cut hazard.** Laser-cut edges are sharp. Wear the gloves listed above before touching parts. | Edges cut through ordinary gloves. |
| 3 | Clamp the part in the bench fixture [fixture ID]. | Flat face down. Tab against the stop. | The part moves if it is not against the stop. |
| 4 | Deburr all outside edges with [tool, from manual]. | One pass per edge at [angle from tool manual]. Do not dwell at corners. | Dwelling rounds corners beyond the drawing limit. |
| 5 | Deburr each hole with [countersink tool, size from drawing]. | Two turns by hand. Stop when the burr is gone. | Extra turns make a chamfer the drawing does not allow. |
| 6 | Feel each edge with a gloved fingertip. | No catch anywhere. | A burr left here cuts the assembler. |
| 7 | Check hole position with gauge [gauge ID]. | Gauge pins drop in freely; no forcing. | A forced pin hides an out-of-position hole. |
| 8 | Decide. | **If** the gauge fits and no burr remains, **then** put the part in the "Good" bin. **If not**, put it in the red "Hold" bin and tell [role]. | Bad parts must not reach welding. |
| 9 | Initial the traveller. | Initials, date, quantity good, quantity on hold. | Record of who checked (ISO 9001 retained information). |

Placeholders to fill from the drawing and manuals: tolerance on hole position [± __ mm], maximum edge break [__ mm], tool angle [__°], gauge ID, PPE rating. Do not release this instruction until every bracket [ ] is filled and an operator has run three parts from it while the writer watches.

#### Worked example B, office task (ILLUSTRATIVE, written for this report; screen names are placeholders)

**WI-[number] Rev [letter] · Enter a customer purchase order in [ERP name] and confirm material · Owner: [name] · Review by: [date]**

| # | Step (do this) | Key points (how) | Reason (why) |
|---|---|---|---|
| 1 | Open the customer PO from the shared inbox [mailbox name]. | Save the PDF to [folder path] named `PO-[customer]-[PO number].pdf`. | One copy everyone can find. |
| 2 | Check PO against the quote. | Price, quantity, revision, delivery date match quote [number]. | Mismatches are cheapest to fix before entry. |
| 3 | Decide. | **If** anything differs, **then** email the customer contact and stop; mark the PO "On hold – query" in [tracker]. **Otherwise** go on. | Prevents building to the wrong revision. |
| 4 | In [ERP], go to [menu path] and create a sales order. | Customer code from [customer list]. Enter the PO number exactly as printed. | The PO number is how the customer matches invoices. |
| 5 | Add each line. | Part number and revision from the drawing list, not from memory. Unit of measure as on the PO (each, kg, m). | Wrong units are the most common entry error (our observation; not sourced). |
| 6 | Run the material check [report name]. | Look at "available" for each raw material. | Confirms the date is possible. |
| 7 | Decide. | **If** material is short, **then** tell purchasing [name] with the quantity and date needed. | Buying lead time starts now. |
| 8 | Send the order acknowledgement. | Template [name]; attach the PDF from step 1. | Customer confirms we read the PO correctly. |

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Writing rules (steps, units, decisions) | the same on both | the same on both | the same on both | the same on both |
| Editing the instruction | Word or LibreOffice Writer (LibreOffice version not verified, section 5) | LibreOffice Writer | Any editor you own | Use the company's controlled template and storage; IT may block installing other editors |
| Machine translation | Browser or app | Browser or app | Personal accounts allowed | Pasting company drawings or customer data into a cloud translator may breach company policy (check with IT; not sourced) |
| Photos | Phone or camera, any OS | same | Personal phone fine | Company may forbid personal phones on the floor or photos of customer parts (check policy) |

### 4.3 Teaching from it

**Training Within Industry Job Instruction.**
- **What TWI is.** The US War Manpower Commission ran the programme in 1940–45. Job Instruction is one of three "J" courses (with Job Relations and Job Methods).\[7\]\[21\]
- **Firm-level evidence.** The largest study used a panel of all 11,575 US firms that applied (Fact 21). It compared firms that received training with applicants that did not, from 5 years before to 10 years after. Sales of trained firms rose 5.3% within a year, peaked at +21.7%, and were +16% at 10 years. Productivity rose from +6% to +27% (Fact 22). The authors describe instructor availability across 364 subdistricts as "as-good-as-random".\[7\] The design is quasi-experimental, not randomised, and the headline effects pool all three modules. A replication comment exists (Lima et al., 2023, I4R Discussion Paper 66),\[11\] but this run did not open it.
- **Modern evidence.** A single-centre pharmacy pilot (Munir et al., 2022) certified 67 staff as Job Instruction trainers. It reported an 80% reduction in aseptic defects in the IV room 4 months after training, up to 9% fewer cabinet-audit defects, and stockouts falling from 0.56 to 0.41 per 100 dispenses.\[8\] There was no control group and no statistical tests, and each cohort chose its own measures. Self-reported use rose for three of the four Job Instruction steps but not for step 4, follow-up.\[8\]
- **Verdict on belief 5.** Use Job Instruction: it is cheap, structured and has the longest-running evidence for on-the-job instruction. But do not claim it has the best record. No head-to-head trial against another method was found.

**Showing and watching.** The core of Job Instruction is that the learner does the job and explains the key points while the instructor watches and corrects. That is the "sign-off that means something" below.

**Spaced practice.**
- **Task performance.** Spreading practice over sessions beat massed practice with a mean weighted effect size of 0.46 across 63 studies (Fact 18). The size depended on the kind of task and the interval between sessions, and effects were larger in less rigorous studies.\[15\]
- **Verbal recall.** A separate meta-analysis (839 assessments) found that the best gap between sessions grows with how long the skill must be remembered (Fact 19).\[16\]
- **In practice.** Teach a new task in short sessions on several days, not one long day. Schedule a supervised repeat before an infrequent task (e.g., annual die change), not just at hiring.

**Sign-off that means something.** OSHA's lockout/tagout reading is the model: training must leave the worker able "to follow an energy control procedure and to protect him/herself" (Fact 10).\[3\] An attendance sheet does not show that. A sign-off should record:
- the instruction and revision taught;
- that the learner did the task unaided while the trainer watched;
- that the learner stated the key points and reasons;
- the date and both names.

For lockout/tagout, the regulation's certification requirements (name and dates of training) were seen in search text\[22\] but not in the opened eCFR page (section 9).

**Skills matrices and refreshers.** No study measuring skills matrices was found. Use the matrix as the training plan:
- rows: people; columns: work-instruction numbers;
- cells: "learning / can do with help / can do alone / can teach", with the date of last observed performance.

Trigger a refresher on any of these:
- a new revision of the instruction;
- a change of method (Fact 9);\[3\]
- a new hazard (Fact 8);\[3\]
- an observed error;
- a long gap since the person last did the task. The interval should be set by how rarely the task is done, consistent with the spacing evidence; no source sets a number.

**Learning styles.** Do not ask workers whether they are "visual" or "hands-on" learners to choose a method. The 2008 review found virtually no evidence for matching instruction to style, and several properly designed studies contradicted it (Fact 17).\[4\] Show, tell and have them do it, for everyone.

**AI-made training material and its measured faults.**
- **What holds for all AI tools.** Large language models produce fluent text that can be wrong. In a preregistered randomised study (N = 252), learners given AI feedback that was wrong 100% of the time still learned, because they noticed and worked harder. Learners rated wrong feedback as less accurate, and those with high prior knowledge were better at spotting it (Fact 20).\[6\] The implication for a shop is direct. The people a training sheet is written for are new, so they are least able to detect an invented step, and a wrong safety step is not a maths hint.
- **Rule for every tool.** AI may draft from your source documents, and a qualified person verifies every step on the job before anyone is trained from it.
- **Vendor differences** (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models): not researched in this run. See section 9.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Job Instruction, spacing, sign-off | the same on both (method) | the same on both | the same on both | the same on both |
| Skills matrix | Spreadsheet (Excel or LibreOffice Calc) | LibreOffice Calc | any | Keep on company storage; training records are personal data of employees |
| AI drafting of training material | any browser or desktop client | same; some vendor desktop apps may be Windows/macOS only (not checked) | Personal plans fine for public material | Company policy and data rules decide which AI tools may see drawings and procedures; local models keep data on the PC (reasoning, not sourced) |

### 4.4 Keeping it true

**Finding where people have left the instruction and why.**
- Watch the task being done with the instruction in hand, at least once per review cycle, and note every difference.
- Treat each difference as either a better method or a hazard: update the instruction, or retrain and fix the cause.
- The repository's existing modules on studying work and on why workarounds exist cover the method. This run found no measured study of instruction deviation in fabrication.

**Owners and review dates.** Give every instruction one named owner (a role, with the current holder) and a review-by date. Review early on any of these triggers:
- a revision of the drawing or machine;
- a method change (OSHA requires retraining for a changed method; Fact 9);\[3\]
- a near miss or nonconformance;
- an observed deviation.

No source opened sets a fixed review interval. ISO 9001 leaves it to the organisation.

**Approval without a queue.** ISO 9001 requires that documented information be reviewed and approved for suitability.\[23\] That is the 2015 clause 7.5.2 as widely quoted; the 2026 wording was not opened. It does not require a committee.\[23\] Our recommendation:
- the owner plus one qualified checker (the operator who proved it) approves;
- quality samples afterward instead of gating every change;
- typo-level changes are a minor revision with owner approval alone.

**One current copy on the floor.** The aim is to prevent use of obsolete documents (the clause 7.5.3 aim in the 2015 edition; 2026 text not opened).
- On paper: one controlled printed copy per station, with revision and "uncontrolled when printed – check [location]" in the footer. Take back the old copy when the new one is posted.
- On a screen or tablet: open the instruction from the controlled folder or system, never from a downloaded copy. A QR code on the station label should point to the document's permanent address, not to a versioned file.

**Revision history.** Keep a table at the end:
- revision letter;
- date;
- what changed and why, in one line;
- who approved;
- whether retraining is required (yes/no).

The "retraining required" column connects document control to the training plan.

**Photos and QR codes that still work in five years.** Not found. No standard or study opened. Our recommendation:
- Store photos beside the document under the document number, not in a chat app or personal phone.
- Point QR codes at an address you control (company domain or document-system ID) that will survive a change of software.
- Print the human-readable document number under every QR code so the paper still works when the link does not.

**Tools a small company can afford.** Not covered in depth (section 9). A controlled shared folder plus a word processor, a revision table and a QR label is a workable floor.

**Letting an AI tool draft or check instructions without inventing steps.** These rules hold for every tool:
1. Give it the sources: the machine manual section, the drawing and revision, the existing instruction, and notes from watching the job.
2. Instruct it to add no step, value or warning that is not in a source. It must mark each number "[source, page]" or "[PLACEHOLDER]" and list anything it was unsure of.
3. Use it to check as well as draft. Ask it to list steps in the old instruction that the new draft dropped, and any undefined terms or mixed units.
4. A person who does the task proves the draft on the job (watched run) before approval.
5. Record in the revision history that AI assisted and who verified.

The reason for steps 4–5 is measured: wrong AI output is caught mainly by people who already know the subject (Fact 20).\[6\]

Vendor-specific features (project knowledge, file grounding, local execution, data-retention terms) were not researched in this run. Do not assume one product's feature exists in another.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Controlled folder, one current copy | the same on both (file share or web system) | the same on both | Personal cloud folder acceptable for personal templates | Use IT-managed storage; permissions and backup are IT's |
| QR codes to a permanent address | the same on both | the same on both | — | Domain and document system are company-controlled; agree permanence with IT |
| AI drafting/checking | the same on both (browser) | the same on both | Free/personal plans may train on inputs (not checked per vendor) | Use only company-approved AI tools; local models keep data on-device (reasoning) |
| Approval and revision history | the same on both | the same on both | — | Follow the QMS approval matrix |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| LibreOffice (Writer, Calc, Draw) | Write instructions, skills matrix, line drawings | Not confirmed from an opened page. Search text showed the 26.8 branch (26.8.3 on 12 Nov 2026; 26.8.4 on 22 Dec 2026) with support to 13 Jun 2027, and 26.2 end of life 30 Nov 2026.\[24\]\[25\]\[26\]\[27\] | see left | `winget install --id TheDocumentFoundation.LibreOffice` (not verified this run; IT may block winget on company PCs) | Fedora `sudo dnf install libreoffice`; Debian/Ubuntu `sudo apt install libreoffice`; Arch `sudo pacman -S libreoffice-fresh`; Bazzite/immutable `flatpak install flathub org.libreoffice.LibreOffice` (none verified this run) | MPL-2.0 per search text (not opened); free for work use is the project's general position (not verified this run) | endoflife.date page opened but truncated before the table; see section 9 |
| Word processor of the company's QMS (e.g., Microsoft Word) | Controlled templates | not researched | — | — | No native Linux client (not verified this run) | Commercial | not researched |
| AI assistants (any) | Draft and check against sources | not researched | — | — | — | Varies; check plan terms for work data | not researched |
| QR generator, document-control software | Floor access, control | not researched | — | — | — | — | not researched |

## 6. Changing in the next 12 months

- **ISO 9001:2026 accreditation milestones** (opened, ISO/TC 176/SC 2, 28 Sep 2026):
  - accreditation bodies ready to assess ISO 9001:2026 by 31 Mar 2027;\[2\]
  - certification bodies submit transition declarations by 30 Jun 2027;\[2\]
  - accreditation-body decisions by 30 Sep 2027.\[2\]
  - Just beyond 12 months: new and initial certifications to 2026 only from 31 Mar 2028, and the 2015 certificate deadline is 30 Sep 2029.\[2\]
- **LibreOffice 26.8 end of support, 13 Jun 2027.** FLAG: within 12 months (search text only; verify).\[26\]\[28\] LibreOffice 27.2 was in beta in December 2026, per search text, so a release is likely within 6 months (unverified).\[27\]
- **OSHA HazCom update deadlines.** Search text from eCFR showed employer deadlines to update labels, the written programme and training for newly identified hazards: 20 November 2026 for substances (already passed) and 19 May 2028 for mixtures.\[29\]\[30\] This was not opened; verify before relying on it. If confirmed, retrain affected workers as relabelled products arrive.
- **ANSI Z535 series.** The current editions are dated 2022–2023 (Z535.4 and Z535.6 are 2023).\[31\]\[32\] The next revision date was not found.

## 7. Common mistakes

| Mistake (including AI assistants') | Correct position | Source |
|---|---|---|
| Saying ISO 9001:2015 is current, or that the new edition is "expected in 2026" | ISO 9001:2026 was published 16 Sep 2026\[2\] | ISO/TC 176/SC 2 news (opened) |
| "ISO 9001 requires a written procedure for every task / a quality manual / six mandatory procedures" | No procedure is mandated; the organisation decides the extent of documented information (2015 edition; 2026 per secondary sources, not opened). The six mandatory procedures were an ISO 9001:2008 feature.\[19\]\[33\] | Section 9 (secondary, not opened) |
| Treating issued procedures, a signed read-and-understood sheet, or SDS handouts as OSHA training | Not sufficient; training must build proficiency and allow questions\[3\] | OSHA letter 2005-10-24 (Facts 5–7, 10) |
| Assuming every OSHA training rule has an annual refresher | Triggers differ by standard: HazCom is at initial assignment and new hazards (Fact 8); LOTO adds changes in method (Fact 9).\[3\]\[34\] Some standards (e.g., respirators) do require annual retraining (OSHA 2254, seen in search text, not opened). | OSHA letter; section 9 |
| Citing an OSHA interpretation letter as if it were the regulation | Letters explain; they "cannot create additional employer obligations"\[3\] | Fact 11 |
| "Checklists cut errors by a third" | Contested: the 8-hospital result was not reproduced province-wide\[12\]\[35\] | Section 9 |
| Designing training around learning styles (VARK etc.) | No adequate evidence base for matching\[4\] | Fact 17 |
| Using a readability grade score as proof an instruction works | A formula measures word and sentence length only; test with a new reader on the job. Harder English was associated with more machine-translation errors (search text only).\[36\] | Digital.gov (writing guide, opened); section 9 |
| Letting an AI tool fill in settings, torques or tolerances "typical for this machine" | Every value must come from the drawing or manual; mark gaps as placeholders | Fact 20 (detection depends on expertise); this report's rule |
| Presenting one AI product's feature (e.g., project files, offline mode) as universal | Check each tool; not researched here | Rule 7 of the brief |

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| OSHA interpretation letter 2005-10-24 (osha.gov) | US federal government work, public domain in the US (general rule; not stated on page) | Yes, full sentences | Yes | n/a | "OSHA, Standard Interpretation, 24 Oct 2005" + URL (courtesy) |
| eCFR 29 CFR 1910.147 (ecfr.gov) | US government work; eCFR is "authoritative but unofficial" | Yes | Yes | n/a | "eCFR, 29 CFR 1910.147, current to 22 Dec 2026" |
| Digital.gov plain language guide | US federal work (GSA), public domain in US (general rule) | Yes, full sentences | Yes | n/a | "Digital.gov, Writing for understanding" + URL |
| ISO/TC 176/SC 2 news page | © ISO / committee site (managed by third party per its disclaimer) | Brief (<15 words) | Yes | n/a | "ISO/TC 176/SC 2, 28 Sep 2026" |
| iso.org standard pages | © ISO | Brief | Yes | n/a | "ISO" + URL |
| Pashler et al. 2008 (PubMed abstract) | © authors/publisher (Psychol Sci Public Interest) | Brief | Yes | n/a | Full citation + PMID 26162104 |
| Donovan & Radosevich 1999 (copy hosted on gwern.net) | © American Psychological Association; third-party copy | Brief | Yes | n/a | Full citation; prefer DOI 10.1037/0021-9010.84.5.795 |
| Cepeda et al. 2006 (PubMed abstract) | © APA | Brief | Yes | n/a | Full citation + PMID 16719566 |
| Steinbach et al. 2025 (EDM extended abstract) | Creative Commons Attribution-NonCommercial (page text truncated at "NonCommercia…"; version not read)\[6\] | Brief | Yes | No (NC terms conflict with Apache-2.0 reuse) | Authors, title, EDM 2025, DOI 10.5281/zenodo.15870127 |
| Bianchi & Giorcelli 2022 (RePEc abstract; author PDF) | © University of Chicago Press | Brief | Yes | n/a | Full citation, DOI 10.1086/719277 |
| Munir et al. 2022 (PMC) | License not checked (Sage, PMC full text) | Brief | Yes | n/a | Full citation, PMCID PMC9631004 |
| Khoong et al. 2019 (JAMA Intern Med) | © American Medical Association | Brief | Yes | n/a | Full citation, doi 10.1001/jamainternmed.2018.7653 |
| ANSI blog on Z535.6-2023 | © ANSI (secondary; publisher of Z535 is NEMA) | Brief | Yes | n/a | "ANSI Blog, 2 Feb 2024" |

## 9. Not found, contested, not covered

**Not found (page not opened, refused, or only search text seen):**
- **ISO 9001:2026 clause 7.5 wording**, and the "no mandatory procedures" reading for 2026. Seen only in secondary search text (iso-9001-checklist.co.uk, iso9001help.co.uk, iso-philippines.com).\[19\]\[37\]\[38\] The ISO Online Browsing Platform preview was not opened. Belief 1's documentation half is therefore unverified for 2026.
- **ISO 10013:2021 text** (paywalled; preview copies exist on third-party hosts, not used).
- **29 CFR 1910.147(c)(7) and 1910.147(c)(4) text.** The eCFR page opened but truncated before the paragraphs. Search text showed: training for "authorized" and "affected" employees, retraining on changes, and certification with "each employee's name and dates of training".\[22\]\[39\] The OSHA letter quotes (c)(7)(i)(A) with the words "all potentially hazardous energy sources", whereas search text of the current regulation reads "applicable hazardous energy sources".\[3\]\[22\] Check the current eCFR wording before quoting.
- **29 CFR 1910.1200(h) text and HazCom update deadlines** (20 Nov 2026 substances; 19 May 2028 mixtures): search text only.\[29\]\[30\]
- **OSHA 2254, Training Requirements in OSHA Standards** (PDF): not opened. Hoped for: the list of standards with annual retraining.
- **Khoong et al. 2019 results.** The JAMA page opened but truncated before the Results. Search text: 92% of Spanish and 81% of Chinese translations accurate; 2% (Spanish) and 8% (Chinese) of sentences with potential for significant harm.\[36\]\[40\] A related abstract (search text) reported more errors when instructions were above 8th-grade readability (OR 4.0).\[36\] Replication: a 2021 pragmatic assessment (PMC8606479, not opened) concluded Google Translate was inconsistent between languages.\[41\]
- **Checklists: contested, search text only.**
  - Haynes et al., NEJM 2009 (8 hospitals, 3,733 before / 3,955 after): deaths 1.5% → 0.8%, complications 11.0% → 7.0%.\[12\]\[42\]
  - Urbach et al., NEJM 2014 (101 Ontario hospitals, 215,711 procedures: 109,341 before and 106,370 after): adjusted mortality 0.71% → 0.65%, not significant.
  - PubMed pages for both returned empty.
- **TWI Job Instruction manual** (War Manpower Commission, 1944, GovInfo GOVPUB-PR32_5200-cbe7bf832156217f23a0f884a831b94c):\[20\] not opened, so no TWI wording is quoted.
- **FAA Human Factors Guide for Aviation Maintenance and the FAA Operator's Manual**: search text only. Hoped for: documentation-design guidance and the claim that errors from one work card occurred where design guidelines were not met.\[43\]\[44\]\[45\]
- **NASA procedure-writing guide, NIST training documents**: not searched (not covered).
- **NEMA's own Z535 overview**: not opened. ANSI's blog was used instead (secondary).
- **NBER page for Bianchi & Giorcelli**: refused (bot detection). The Sage and PubMed pages for Munir et al. were also refused or empty; PMC was used.
- **Belief 2** (one action per step + reason + picture is followed best): no measured study opened.
- **Belief 3** (photos age; line drawings teach better): no study opened.
- **Belief 4** (people follow instructions they helped write): no study opened. The FAA guidance on "participative design" was seen in search text only.
- **"Long checklists are ticked without reading"**: no measured source found.
- **LibreOffice current version, release dates, licence and install commands**: search text only; the endoflife.date page truncated before the table.
- **Lima et al. 2023 I4R replication comment on Bianchi & Giorcelli**:\[11\] not opened.
- **LLM summary-hallucination rates** ("up to 75%", ACL Findings 2025): search text only.\[46\]

**Contested:**
- Checklist effectiveness (Haynes 2009 vs Urbach 2014), as above.\[12\]\[47\]
- "Best record" for TWI: evidence is positive but not comparative.

**Not covered in this run:**
- AI vendor differences (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models).
- Affordable document-control tools and prices.
- QR-code permanence evidence.
- Training-transfer meta-analyses (e.g., Blume et al. 2010).
- Pictorial-instruction reviews (e.g., Houts et al. 2006).
- NASA and NIST guides.
- Windows Home versus Pro/Enterprise policy differences for specific tools.

## Sources

1. [ISO 10013:2021](https://www.iso.org/standard/75736.html)
2. [ISO 9001:2026 has been released!](https://committee.iso.org/sites/tc176sc2/home/news/content-left-area/news-and-updates/news-2.html)
3. [Training programs for the Control of Hazardous Energy (LOTO) and for the Hazard Communication standard are not satisfied solely by merely providing employees written documentation. | Occupational Safety and Health Administration](https://www.osha.gov/laws-regs/standardinterpretations/2005-10-24-0)
4. <https://pubmed.ncbi.nlm.nih.gov/26162104/>
5. [Writing for understanding](https://digital.gov/guides/plain-language/writing)
6. [When LLMs Hallucinate: Examining the Effects of Erroneous Feedback in Math Tutoring Systems](https://educationaldatamining.org/EDM2025/proceedings/2025.EDM.doctoral-consortium-papers.254/index.html)
7. <https://giorcellimichela.com/papers/bianchi_giorcelli_twi_paper.pdf>
8. [The Impact of Job Instruction Training Within Pharmacy - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9631004)
9. [29 CFR 1910.147 -- The control of hazardous energy (lockout/tagout).](https://ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-J/section-1910.147)
10. [ANSI Z535.6-2023: Key Updates to Product Safety Labels - ANSI Blog](https://blog.ansi.org/ansi/ansi-z535-6-2023-product-safety-information/)
11. [The Dynamics and Spillovers of Management Interventions: Evi](https://ideas.repec.org/a/ucp/jpolec/doi10.1086-719277.html)
12. [Surgical Safety Checklist: Phases and the Evidence](https://www.caehealthcare.com/blog/surgical-safety-checklist/)
13. [The Surgical Safety Checklist - What the Evidence Really Shows - Lean Hospital](https://lean-hospital.de/en/the-surgical-safety-checklist-what-the-evidence-really-shows/)
14. [OSHA's Hazard Communications Standard - Training Requirements](https://www.ehso.com/hazcomOSHA1200.htm)
15. <https://gwern.net/doc/psychology/spaced-repetition/1999-donovan.pdf>
16. <https://pubmed.ncbi.nlm.nih.gov/16719566>
17. [Assessing Google Translate for Spanish and Chinese Translations of ED Discharge Instructions](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2725080)
18. [ISO 9001 Clause 7.5 Documented Information Explained](https://qualityfieldguides.com/iso-9001/clause-7-5-documented-information/)
19. [ISO 9001:2026 Documented Information: Every Document and Record the Standard Asks For](https://iso-philippines.com/iso-9001-2026-documented-information/)
20. [Job Instruction: Sessions Outline and Reference Material - GOVPUB-PR32\_5200-cbe7bf832156217f23a0f884a831b94c](https://www.govinfo.gov/app/details/GOVPUB-PR32_5200-cbe7bf832156217f23a0f884a831b94c)
21. [Training Within Industry](https://en.wikipedia.org/wiki/Training_Within_Industry)
22. [496 29 CFR Ch. XVII (7–1–18 Edition) § 1910.147 service should perform a](https://www.govinfo.gov/content/pkg/CFR-2018-title29-vol5/pdf/CFR-2018-title29-vol5-sec1910-147.pdf)
23. [ISO 9001 Clause 7.5: Control Documents Where Work Happens](https://sterling-grc.com/standards/iso-9001/requirements/clause-7-5/)
24. [LibreOffice](https://endoflife.date/libreoffice)
25. [LibreOffice 26.8.3 Releases as Stable Update Ahead of 26.2 End of Life](https://www.linuxcompatible.org/story/libreoffice-2683-releases-as-stable-update-ahead-of-262-end-of-life/)
26. [LibreOffice end of life & support dates · OpenAdvisories](https://www.openadvisories.org/eol/libreoffice)
27. [LibreOffice Writer](https://en.wikipedia.org/wiki/LibreOffice_Writer)
28. [LibreOffice End of Life & End of Support Dates · StraitOfVuln](https://straitofvuln.com/lifecycle/libreoffice)
29. [eCFR :: 29 CFR 1910.1200 -- Hazard communication.](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/section-1910.1200)
30. [29 CFR 1910.1200](https://ecfr.io/Title-29/Section-1910.1200)
31. [ANSI Z535.4-2023 - Product Safety Signs and Labels](https://webstore.ansi.org/standards/nema/ansiz5352023-2516192)
32. [ANSI Z535’s Final Three Standards Updates Are Here - Clarion Safety Systems](https://www.clarionsafety.com/blog/ansi-z535-final-revisions-for-2022-and-2023-cycle/)
33. [ISO 9001:2015 Clause 7.5 Documented Information - PRETESH BISWAS](https://preteshbiswas.com/2019/05/11/iso-90012015-clause-7-5-documented-information/)
34. [HazCom Training: What OSHA 1910.1200(h) Requires and When to Retrain](https://www.blankslatetech.co/articles/hazcom-training)
35. [A Surgical Safety Checklist](https://www.nejm.org/doi/abs/10.1056/NEJMc090417)
36. [Aaem](https://apps.aaem.org/UserFiles/file/WestJEM19_UseoftheUpdatedGoogleTranslateAlgorithmforSpanishandChineseDischargeInstructions.pdf)
37. [7.5 What is Documented Information in ISO 9001? \[with Template\]](https://www.iso-9001-checklist.co.uk/7.5-what-is-documented-information-in-iso-9001.htm)
38. [7.5 Documented Information](https://www.iso9001help.co.uk/7.5-Documented-Information.html)
39. [Oregon Occupational Safety and Health : Subdivision J, General Environmental Controls : Division 2 : State of Oregon](https://osha.oregon.gov/rules/final/division-2/Pages/div2-subdivision-J.aspx)
40. [Google Translate in ER for Spanish, Chinese discharge orders better than nothing, UCSF researchers say - Becker's Hospital Review](https://www.beckershospitalreview.com/patient-experience/google-translate-in-er-for-spanish-chinese-discharge-orders-better-than-nothing-ucsf-researchers-say/)
41. [\[PDF\] Assessing the Use of Google Translate for Spanish and Chinese Translations of Emergency Department Discharge Instructions](https://www.semanticscholar.org/paper/Assessing-the-Use-of-Google-Translate-for-Spanish-Khoong-Steinbrook/cbe4ebc558e3497019bc869aa02b2e5a99720066)
42. [\[PDF\] A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population](https://www.semanticscholar.org/paper/A-Surgical-Safety-Checklist-to-Reduce-Morbidity-and-Haynes-Weiser/594463ec69b417dacbaa20efbae1b4b5dbc4021b)
43. [Human Factors Guide for Aviation Maintenance and Inspection](https://www.faasafety.gov/files/gslac/courses/content/718/2173/hf_guide.pdf)
44. [Human Factors Guidelines for Aircraft Maintenance Manual First Edition — 2003](https://news.ncac.mn/uploads/bookSubject/2022-10/6358b7b123553.pdf)
45. Human Factors in Aviation Maintenance (copy of an FAA manual on a document-sharing site, read but not linked)
46. [Findings of the Association for Computational Linguistics:](https://aclanthology.org/2025.findings-naacl.293.pdf)
47. [Do Checklists Reduce Errors? What the Evidence Says](https://checklist.gg/blogs/do-checklists-reduce-errors)
