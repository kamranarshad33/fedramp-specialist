# FedRAMP Timeline, Deadlines, Transition and Rule Changes

_Verified against rules CR26.v33 and the 2026-11-03 markdown snapshot._

Citation key: bare paths are relative to `corpus/2026-markdown/`. `rules/…` means the FedRAMP/rules
clone at `corpus/rules/`. `FRR.X.info…` is a path inside `fedramp-consolidated-rules.json`. Dates
per family come from `scripts/rules.py dates`, which reads `FRR.<family>.info.effective` or
`FRR.<family>.info.{20x,rev5}.effective`. "Repo history" means the local git log of a corpus clone.
Treat it as provenance only, not as rule content. The markdown snapshot was built from rules
2026.11.02.01 and predates CR26.v33 (`rules.py info`). Where CR26.v33 changed something, this guide
cites the rule ID, `rules/CHANGELOG.yml` or `rules.py`, not a markdown page. `NTC-…` is a FedRAMP
public notice in `corpus/secondary/notices/`, a secondary source.

## Answer first

- **The two tracks have separate clocks.** New **20x** applications MUST follow all applicable Consolidated Rules for 2026 (CR26) from **2026-07-04**. New **Rev5** applications must follow them from **2027-01-01**. Active **20x** certifications must follow them by **2027-01-01**, or FedRAMP requests corrective action (`providers/updating/deadlines/index.md:28-31`).
- **Every ruleset has four dates: optional adoption, obtain, maintain and grace ends.** The corpus explains them in two places: `providers/updating/deadlines/index.md:43-46` and, since release 2026.09.22.01, above each deadline table (`providers/updating/deadlines/20x.md:14-20`). That release also renamed the labels on the generated pages (section 1). FedRAMP Definitions has no entry for them (`rules.py define grace|obtain|maintain` returns no match).
- **Grace ends is a hard stop.** FedRAMP grants no extensions past the default grace period. A non-compliant offering has its certification revoked with public notice, and it can regain certification by demonstrating that it follows the rules (`providers/updating/deadlines/index.md:48-57`). An "until next assessment" grace ends at the **first FedRAMP independent assessment _started_ after** the default date (`providers/updating/deadlines/20x.md:30`). Release 2026.06.25.01 changed this from "completed" to "started" (`changelog.md:186`).
- **Already fully enforceable on both tracks:** AFC (obtain/maintain 2026-01-05) and SCG (2026-03-01), whose grace periods both ended 2026-07-01; and MKT, REC and AGU, where every date is 2026-07-04, so there is **zero grace** (`providers/updating/deadlines/20x.md:25-27`, `rules.py dates`). **Class scope matters:** every SCG subset applies to Class B/C/D only (`FRR.SCG.info.subsets.*.applicability.classes`). Since CR26.v33 both AFC subsets list Classes A–D, so all eight AFC provider rules apply to Class A as well (`rules.py rule AFC-CSO-INB`). Before, a 20x Class A applicant picked up only the three AFC rules that `FRC-CLA-MFR` listed.
- **VDR and VER have applied since 2026-12-07.** Vulnerability Detection and Response (VDR) and Vulnerability Evaluation and Reporting (VER) reached obtain and maintain for **both** tracks on that date. Their grace ends 2027-03-07, and both are labelled "Mandated by CISA BOD 26-04" (`reference/vulnerability-detection-and-response.md:21`, `providers/updating/deadlines/rev5.md:28-29`). VER applies to Class B/C/D only. Since CR26.v33 the VDR subsets list Classes A–D, and 13 VDR rules reach 20x Class A (`rules.py profile 20x A`). Before, Class A reached only `VDR-CSO-DET`, through `FRC-CLA-MFR`. The next date that adds obligations is **2027-01-01** (section 3).
- **Class A was redefined on 2026-12-03 (CR26.v33).** The separate Class A lists are gone. Each rule now says whether it applies to Class A, and the 20x Class A provider profile has 71 rules (`rules/CHANGELOG.yml:7`; `rules.py profile 20x A`). The JSON gives Class A no dates of its own. NTC-0021 (2026-12-03) says Class A applicants should switch now, that Class A applications after **2027-01-01** must comply with CR26.v33, and that certified Class A offerings need no immediate action (section 4).
- **How Rev5 ends:** no new Rev5 applications after **2027-06-11** (`timeline.md:28`). Existing Rev5 certifications stay active "until at least" **2028-12-31** (`providers/updating/changes.md:40`), and all CR26 practices expire "no later than" that same date (`providers/updating/deadlines/index.md:62`). The last fixed Rev5 grace date is **2028-02-01** (CDS) (`providers/updating/deadlines/rev5.md:38`).
- **FedRAMP Ready is being retired.** No Ready submissions after **2026-07-28** (`timeline.md:23`). Ready holders MUST convert by the later of their annual-assessment expiration or **2026-11-17**, and the legacy Ready status is removed entirely on **2027-12-31** (`FRC-CSF-RDY`).
- **Intake pipelines:** 20x Class A opened 2026-08-03 (`timeline.md:24`). The Rev5 Lost Sponsor/Ready Conversion pipeline (Class B/C Program) opened 2026-08-10, and its CR26 grace ends 2027-02-19 (`providers/start/path.md:77-79`). 20x Class B and C opened 2026-08-31 (`timeline.md:26`). 20x Class D is "Coming In 2027" (`providers/start/path.md:44`).
- **The rules change often.** The snapshot's changelog lists eleven releases since launch (2026.06.25.01 through 2026.11.02.01), named `YYYY.MM.DD.NN` (`changelog.md:19-179`). CR26.v33 followed on 2026-12-03 and replaced date names with a number: `info.version` is now `33` (`rules/CHANGELOG.yml:2,35`). After the November release FedRAMP plans a monthly one, "typically in the first week of each month" (`changelog.md:21`). The per-rule `updated` history **misses** several changes, and a removed rule leaves no record at all; CR26.v33 removed five rules, the Class A lists among them. Detecting a change reliably means diffing the JSON (see section 7).
- **Advisors have been bound since 2026-07-04, with no grace.** MKT-CAS-WEB, MKT-CAS-LRQ and MKT-CAS-RFR are all in force (`advisors/rules/marketplace-listing.md:17-22`). Advisors MUST reply to @fedramp.gov or @gsa.gov requests within 5 business days (`MKT-CAS-RFR`).

## Contents

1. [Effective-date vocabulary](#1-effective-date-vocabulary)
2. [Every family by track and date](#2-every-family-by-track-and-date)
3. [Headline dates, in order](#3-headline-dates-in-order)
4. [What the dates mean for each party](#4-what-the-dates-mean-for-each-party)
5. [Existing and legacy providers: what to do by when](#5-existing-and-legacy-providers-what-to-do-by-when)
6. [Version history](#6-version-history)
7. [How the rules change and how to detect it](#7-how-the-rules-change-and-how-to-detect-it)
8. [Required today (2026-12-18) vs later](#8-required-today-2026-12-18-vs-later)
9. [Gaps and inconsistencies](#9-gaps-and-inconsistencies)

## 1. Effective-date vocabulary

| JSON field (`…effective.`) | Site label | Meaning as the corpus states it | Source |
|---|---|---|---|
| `is` | "Required" | Allowed values are `required`, `optional` and `no`. Every family in CR26.v33 is `required`. | `rules/schemas/fedramp-consolidated-rules.schema.json:501`; `rules.py dates` |
| `current_status` | text in parentheses | "Consolidated Rules for 2026". VDR and VER instead read "Mandated by CISA BOD 26-04". | `reference/vulnerability-evaluation-and-reporting.md:26` |
| `date.optional_adoption` | Optional Adoption Allowed | Offerings "may begin intentionally and responsibly adopting" the ruleset after this date. The entire ruleset "should be adopted as quickly as possible once adoption begins". | `providers/updating/deadlines/index.md:43` |
| `date.obtain` | Obtaining Initial Certification | Offerings "must be following the rules … in order to obtain a new FedRAMP Certification after this date". | `providers/updating/deadlines/index.md:44` |
| `date.maintain` | Maintaining Ongoing Certification | Active certifications must follow the rules by this date. FedRAMP requests corrective action during the grace period after this date. | `providers/updating/deadlines/index.md:45` |
| `date.grace.default` | Grace Period Ends | Offerings not following the rules by this date "will lose their FedRAMP Certification until they follow the rules". | `providers/updating/deadlines/index.md:46` |
| `date.grace.until_next_assessment: true` | "On the first FedRAMP independent assessment started after <default>" | Grace runs until the first independent assessment started after the default date. Release 2026.06.25.01 made the trigger the assessment's **start**, "this change ensures the rules do not change during an assessment". | `providers/updating/deadlines/20x.md:30`; `changelog.md:186` |

The timeline page uses two different milestone labels: "Optional Early Adoption" on 2026-07-04 and
"Mandatory Adoption" on 2027-01-01 (`timeline.md:21`, `timeline.md:27`).

Notes:

- **Labels.** The site labels in the table are the ones the generated ruleset pages have used since release 2026.09.22.01 (for example `reference/marketplace-listing.md:28-31`). Before that they read "Optional Adoption", "Obtain", "Maintain" and "Grace Ends", and `providers/updating/deadlines/index.md:43-46` still uses those short names.
- **A second set of explanations.** Since the same release, the two deadline pages explain the dates above their tables (`providers/updating/deadlines/20x.md:14-20`; `providers/updating/deadlines/rev5.md:14-20`):
  - Optional Adoption Allowed: providers "may adopt this ruleset in its entirety after this date for both initial and ongoing FedRAMP Certification".
  - Obtaining Initial Certification: for an application after this date, "the ruleset MUST be adopted or FedRAMP Certification will be denied".
  - Maintaining Ongoing Certification: certified providers "SHOULD adopt the ruleset by this date"; if they do not, "a corrective action plan to adopt the ruleset by the end of the grace period will be required to maintain FedRAMP Certification".
  - Grace Period Ends: certified providers "MUST adopt the ruleset by this date or FedRAMP Certification will be revoked".
- **Where the dates live in the JSON.** A family's dates sit either in one common `info.effective` block or in paired `info.20x.effective` and `info.rev5.effective` blocks (`rules/schemas/fedramp-consolidated-rules.schema.json:383-411`). FedRAMP's agent guide calls this effective metadata, "common or framework-specific" (`rules/AGENTS.md:27`).
  - The schema also allows `effective_date` on individual entries and on class variants (`rules/schemas/fedramp-consolidated-rules.schema.json:624`, `:722`), and the agent guide says to check "any entry or class effective date" (`rules/AGENTS.md:27`). A full scan of CR26.v33 found **no** such overrides, so family dates apply to every rule, including the rules CR26.v33 extended to Class A.
  - The agent guide says to read status together with the effective metadata and to "Distinguish required, optional, and future adoption" (`rules/AGENTS.md:27`). Its 2026.11.02.01 version also warned that neither `stable` nor an update date alone establishes current applicability. CR26.v33 rewrote the guide without that sentence (repo history).
- **AFC and SCG have no `optional_adoption` date** (`providers/updating/deadlines/20x.md:25-26`, empty cell).
- **In every `until_next_assessment` case, `grace.default` equals the maintain date.** This is an observation from the table in section 2.
- **A different "grace period".** `IEC-FRP-ORV`'s corrective action says FedRAMP "will grant a 3 month grace period to implement proper procedures". That is an enforcement grace, not an effective-date grace (`reference/incident-evaluation-and-communication.md:105`).
- **Consequences of missing grace ends:**
  - No extensions, "regardless of notification, corrective action, or progress".
  - Revocation with public notice.
  - "no other punitive action".
  - Certification can be regained by following the rules.
  - Source: `providers/updating/deadlines/index.md:48-57`.

## 2. Every family by track and date

This table was generated from `rules.py dates`. It is rendered for providers at
`providers/updating/deadlines/20x.md:25-39` and `providers/updating/deadlines/rev5.md:25-39`.

"NA>date" means the grace ends at the first FedRAMP independent assessment **started** after that date.

| Family | Affects | Track | Optional adoption | Obtain | Maintain | Grace ends |
|---|---|---|---|---|---|---|
| AFC Addressing FedRAMP Communication | FedRAMP, Providers | both | — | 2026-01-05 | 2026-01-05 | 2026-07-01 |
| SCG Secure Configuration Guide | Providers | both | — | 2026-03-01 | 2026-03-01 | 2026-07-01 |
| MKT Marketplace Listing | Advisors, Assessors, FedRAMP, Providers | both | 2026-07-04 | 2026-07-04 | 2026-07-04 | 2026-07-04 |
| REC FedRAMP Recognition | Assessors, FedRAMP | both | 2026-07-04 | 2026-07-04 | 2026-07-04 | 2026-07-04 |
| AGU Agency Use (JSON `status: placeholder`) | Agencies | both | 2026-07-04 | 2026-07-04 | 2026-07-04 | 2026-07-04 |
| FRD Definitions | all | both | 2026-07-04 | 2026-07-04 | 2026-07-04 | 2026-05-04 (sic) |
| VDR Vulnerability Detection & Response | Providers | both | 2026-07-04 | **2026-12-07** | **2026-12-07** | 2027-03-07 |
| VER Vulnerability Evaluation & Reporting | Agencies, FedRAMP, Providers | both | 2026-07-04 | **2026-12-07** | **2026-12-07** | 2027-03-07 |
| CCM Collaborative Continuous Monitoring | Agencies, Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-04-02 | 2027-10-01 |
| CDS Certification Data Sharing | Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-08-01 | **2028-02-01** |
| CMU Cryptographic Module Use | Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-01-01 | 2027-06-01 |
| CPO Certification Package Overview | Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-07-01 | NA>2027-07-01 |
| FRC FedRAMP Certification | Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-01-01 | NA>2027-01-01 |
| IEC Incident Evaluation & Communication | FedRAMP, Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-01-01 | 2027-06-01 |
| IVV Independent Verification & Validation | Assessors, Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-01-01 | NA>2027-01-01 |
| MAS Minimum Assessment Scope | Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-01-01 | NA>2027-01-01 |
| SCN Significant Change Notification | FedRAMP, Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-01-01 | 2027-06-01 |
| SDR Security Decision Record | Providers | 20x | 2026-07-04 | 2026-07-04 | 2027-01-01 | NA>2027-01-01 |
| | | Rev5 | 2026-07-04 | 2027-01-01 | 2027-08-01 | NA>2027-08-01 |

Sources for the table:

- The "Affects" column comes from `references/rule-families.md`.
- FRD dates come from `FRD.info.effective`.
- The AGU placeholder status comes from `FRR.AGU.info.status`, which the rendered page does not show (`agencies/rules/agency-use.md:23-28`).
- Rules in the CCM and VER agency subsets (for example `CCM-AGM-ROR`) carry their family's track dates.
- **Dates do not widen class scope.** A family's dates bind a rule only for the classes the rule applies to. Since CR26.v33 those are the classes its subset lists, plus any class its own `varies_by_class.<class>.applicable` flag adds and minus any it removes (`rules/AGENTS.md:26`; `rules/CHANGELOG.yml:33`; `rules.py rule <ID>` "applies to" and "classes").
  - Subsets that list Class A: AFC CSO/FRP, CDS CSO/UTC, CPO 20x CSX, FRC CSO/APP/CCL/CLA and 20x CSX, IEC CSO/FRP, MKT CSO/FRP/IIP, SDR CSO and 20x CSX, VDR CSO/TFR, and AGU AGC/USE (`FRR.<family>.info[.20x|.rev5].subsets.*.applicability.classes`).
  - Every subset of CCM, CMU, IVV, MAS, SCG, SCN and VER is limited to Class B, C and D, and so are AGU SPN, CDS TRC, CPO CSO, FRC APS and every Rev5 CSF subset. Nine rules in them add Class A by flag: CCM-OCR-AVL/NRD/LSI/RPS, CMU-CSO-UVM, CPO-CSO-OVR/MTD, IVV-CSX-AIA and MAS-CSO-IIR. Fourteen rules in Class A subsets remove it, for example FRC-APP-FIA and VDR-CSO-DFR.
  - The MKT IAS/CAS and REC subsets list no class.
  - `rules.py profile 20x A` lists the 71 rules that apply to a 20x Class A provider. Before CR26.v33 most of these subsets listed Class B, C and D only, and Class A took its other obligations from the list in `FRC-CLA-MFR`. The markdown's Class A reference set (`reference/20x/a/`, with only CPO, FRC, KSI and MKT pages) still shows that model.

## 3. Headline dates, in order

| Date | Event | Source |
|---|---|---|
| end of 2022 | The FedRAMP Authorization Act creates a new FedRAMP. | `providers/updating/index.md:24-26` |
| 2024-07-25 | OMB M-24-15 rescinds and replaces the program. | `providers/updating/index.md:28-32` |
| early 2025 | The FedRAMP 20x modernization begins. | `providers/updating/index.md:48-51` |
| Jan 2025 – Mar 2026 | Qualifying window for Lost Sponsor/Ready Conversion eligibility. | `providers/start/path.md:81` |
| 2026-01-05 / 2026-03-01 | AFC and SCG obtain and maintain dates. | `providers/updating/deadlines/20x.md:25-26` |
| 2026-06-16 | Public notice NTC-0014, "FedRAMP Response to CISA BOD 26-04". | `agencies/support/cisa-directives.md:27` |
| 2026-06-24 | Official launch (version 2026.06.24.01). CR26.v33 holds 360 "Official launch" history records; the five rules it removed took theirs with them (365 before). CPO-CSO-OSA (added 2026-06-25), FRD-MST/MNT/SHD/SNT/MAY (added 2026-09-13), FRD-MAS (added 2026-10-31) and CDS-TRC-NAA, CDS-TRC-NDA and FRC-CLA-KSI (added 2026-12-01) have no launch record. | `rules.py changed`; repo history |
| 2026-07-01 | AFC and SCG grace ends. | `providers/updating/deadlines/rev5.md:25-26` |
| **2026-07-04** | CR26 "in effect for widespread adoption". 20x new applicants MUST follow CR26. MKT, REC, AGU and FRD are fully in force. | `providers/updating/deadlines/index.md:28-29`; `timeline.md:21` |
| 2026-07-06 | Initial Implementation Phase Marketplace listings open. | `timeline.md:22` |
| 2026-07-28 | "FedRAMP Ready goes Legacy": no more Ready submissions. | `timeline.md:23` |
| 2026-08-03 | The 20x Class A pipeline opens. | `timeline.md:24` |
| 2026-08-10 | Temporary Rev5 Program pipelines (Lost Sponsor/Ready Conversion, Class B/C) open. | `timeline.md:25`; `providers/start/path.md:77` |
| 2026-08-31 | The 20x Class B and C pipeline opens. | `timeline.md:26` |
| 2026-09-13 | Release 2026.09.13.02. | `changelog.md:87` |
| 2026-11-02 | Release 2026.11.02.01. FedRAMP says it will move to a monthly release, "typically in the first week of each month". | `changelog.md:19-21` |
| 2026-11-17 | Ready conversion deadline: whichever is later, this date or the expiration of the provider's annual assessment. | `FRC-CSF-RDY` (`providers/rev5/rules/fedramp-certification.md:1487`) |
| late 2026 | FedRAMP "anticipates piloting 20x Class D". | `providers/start/type.md:39` |
| 2026-12-03 | Current release CR26.v33: Class A defined rule by rule, releases numbered instead of dated (section 6). The same day NTC-0021 set the Class A transition (section 4). | `rules/CHANGELOG.yml:2-3`; NTC-0021 |
| **2026-12-07** | VDR and VER obtain and maintain, both tracks. | `providers/updating/deadlines/20x.md:28-29` |
| _2026-12-18_ | _Today_ | |
| **2027-01-01** | "Mandatory Adoption" (see the list below this table). | `timeline.md:27`; `providers/updating/deadlines/index.md:30-31`; `providers/start/path.md:68-71` |
| early 2027 | 20x Class D expected as a "formal option". | `providers/start/type.md:39-40` |
| 2027-02-19 | "CR26 Grace Period Ends" for Lost Sponsor/Ready Conversion applicants. | `providers/start/path.md:78`, `:91` |
| 2027-03-07 | VDR and VER grace ends. | `providers/updating/deadlines/rev5.md:28-29` |
| 2027-04-02 | Rev5 CCM maintain. | `providers/updating/deadlines/rev5.md:36` |
| 2027-06-01 | Rev5 grace ends for CMU, IEC and SCN. | `providers/updating/deadlines/rev5.md:30,32,35` |
| **2027-06-11** | No new Rev5 applications. The temporary Rev5 Program pipelines close, and sponsored Agency Certification applications stop. | `timeline.md:28`; `providers/start/path.md:58-59`; `agencies/sponsoring/index.md:18` |
| mid-2027 | Rev5 is retired "as a new Certification Type". | `providers/start/type.md:48` |
| 2027-07-01 | Rev5 CPO maintain. The CPO grace then runs until the next assessment starts. | `providers/updating/deadlines/rev5.md:37` |
| 2027-08-01 | See the list below this table. | `providers/updating/deadlines/rev5.md:38-39`; `agencies/use/packages/index.md:41` |
| 2027-10-01 | Rev5 CCM grace ends. | `providers/updating/deadlines/rev5.md:36` |
| 2027-12-31 | Legacy FedRAMP Ready status is "entirely removed". | `FRC-CSF-RDY` |
| **2028-02-01** | Rev5 CDS grace ends. The corpus also says "All grace periods … expire" on this date. | `providers/updating/deadlines/rev5.md:38`; `providers/updating/deadlines/index.md:33` |
| **2028-12-31** | CR26 practices expire "no later than" this date. Rev5 certifications stay active "until at least" this date. | `providers/updating/deadlines/index.md:62`; `providers/updating/changes.md:40` |

**What happens on 2027-01-01:**

- 20x maintain date for the 10 split families (CCM, CDS, CMU, CPO, FRC, IEC, IVV, MAS, SCN, SDR).
- Rev5 obtain date for the same 10 families.
- Rev5 maintain date for CMU, FRC, IEC, IVV, MAS and SCN.
- Lost Sponsor/Ready Conversion applicants who apply on or after this date must follow CR26.
- Class A applications after this date must comply with CR26.v33 (NTC-0021, 2026-12-03).

**What happens on 2027-08-01:**

- Rev5 CDS and SDR maintain dates. The SDR grace then runs until the next assessment starts.
- Self-managed Rev5 Class D repositories must move to a FedRAMP-compatible trust center.

## 4. What the dates mean for each party

**New 20x provider (Program path only).** Program Certification "is required" for 20x Class A, B and C
(`providers/start/path.md:41-43`).

- **Listing first.** "All cloud service providers must obtain a Initial Implementation Phase Marketplace Listing before they can apply for FedRAMP Certification" (`providers/implement/marketplace/marketplace-listing.md:95`).
  - MKT-IIP rules apply from 2026-07-04. Since CR26.v33 their subset lists Classes A–D (`rules/CHANGELOG.yml:19`).
  - Providers MUST update their progress at least quarterly (`MKT-IIP-DCP`).
  - Providers MUST advance from the Initial Implementation Phase within 2 years of listing, by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment. At listing, only an acknowledgement of that limit is needed (`MKT-IIP-DLA`, reworded in CR26.v33). Before, the rule asked for a Class B, C or D assessment scheduled within 2 years.
- **CR26 applies now.** The 10 split families reached their 20x obtain date on 2026-07-04 (`providers/updating/deadlines/20x.md:30-39`), and VDR and VER reached theirs on 2026-12-07. The full set binds **Class B and C** applicants. Since CR26.v33 every split family except SCN also has rules that reach Class A (section 2).
- **Class A applicants.** CR26.v33 removed the lists in `FRC-CLA-MFR`, `FRC-CLA-RFR` and `FRC-CLA-OFR` and the rule `FRC-CLA-IVV`. Each rule now says whether it applies to Class A (`rules/CHANGELOG.yml:7`), and the 20x Class A provider profile has 71 rules (`rules.py profile 20x A`).
  - They MUST address the 3 required KSIs (KSI-CMT-LMC, KSI-CNA-RNT, KSI-SVC-SIN) and any 5 optional ones in their Security Decision Record (`FRC-CLA-KSI`; `rules.py ksi --class A`). `FRC-CLA-MFR` had named 7 KSIs.
  - They MUST hold an alternative-framework result from the past 12 months: Rev5 (including Ready), SOC 2 Type II, or GovRAMP (`FRC-CLA-ASF`).
  - Timing (NTC-0021, 2026-12-03): applicants should switch to the new Class A rules "immediately", and FedRAMP "will require all Class A applications after January 1, 2027, to comply with CR26 v33 rules". The rules JSON gives Class A no dates of its own (section 9, item 17).
- **Pick one Program type.** A provider MUST NOT seek both a Rev5 and a 20x Program Certification for the same offering (`FRC-CSO-POP`).

**Active 20x certified provider.**

- All split families must be followed by 2027-01-01. After that, grace lasts until the first independent assessment started after that date (`providers/updating/deadlines/20x.md:30-39`).
- Class B, C and D certifications MUST include all KSIs in an independent assessment at least yearly (`IVV-CSX-AIA`). Since CR26.v33 the same rule tells Class A certifications to meet the expectations of their alternative security framework instead: "a separate FedRAMP independent assessment is not necessary".
- Certified Class A offerings, and Class A applications already in FedRAMP's review, "do not need to take any immediate action" on CR26.v33. FedRAMP recommends updating the package during normal operations (NTC-0021, 2026-12-03).

**New Rev5 applicant, Agency path.** Agency Certification "is only available for the Rev5 Certification Type" (`providers/start/path.md:24`).

- Before 2027-01-01, only AFC, SCG, MKT and (since 2026-12-07) VDR/VER are mandatory. "only a few rulesets are mandatory prior to January 1, 2027" (`providers/updating/changes.md:76-77`).
- From 2027-01-01, all applicable rules are mandatory (`providers/updating/deadlines/index.md:30`).
- Applications stop on 2027-06-11.
- Sponsoring agencies MUST apply the most recent CR26 when they initiate a sponsorship (`AGU-SPN-MRC`).

**Lost Sponsor/Ready Conversion applicant (Rev5 Program path, Class B/C).**

- Opened 2026-08-10. FedRAMP must confirm eligibility before submission (`providers/start/path.md:93`).
- Applicants agree "to follow all updated rules for FedRAMP Rev5 by February 19, 2027" (`providers/start/path.md:91`).
- Anyone who applies on or after 2027-01-01 must follow CR26 from the day they apply (`providers/start/path.md:68-71`).

**Existing Rev5 certified provider.** Follow the Rev5 column in section 2: AFC and SCG now; VDR and VER since 2026-12-07 (grace ends 2027-03-07); CMU, FRC, IEC, IVV, MAS and SCN by 2027-01-01; CCM by 2027-04-02; CPO by 2027-07-01; CDS and SDR by 2027-08-01. The last fixed grace date is 2028-02-01 (details in section 5).

**FedRAMP Ready holder.**

- No new Ready submissions after 2026-07-28 (`timeline.md:23`).
- Holders MUST convert by the later of their annual-assessment expiration or 2026-11-17 (`FRC-CSF-RDY`).
- FedRAMP's notes say "The simplest conversion in most cases" is to a 20x Class A Certification. Holders that do not wish to convert, or do not meet the conversion criteria, are renamed "Legacy FedRAMP Ready" (`FRC-CSF-RDY` notes). `FRC-CSF-RDY` itself is a Rev5-track rule scoped to Class B/C/D.
- The status is removed entirely on 2027-12-31.

**Agencies.**

- **AGU (20 rules) has bound agencies since 2026-07-04 with no grace.** AGU-USE-AFR says: "Agencies MUST allow FedRAMP Certified cloud service offerings to follow FedRAMP rules."
- **CCM-AGM-ROR (MUST)** follows the CCM dates:
  - 20x: obtain 2026-07-04, maintain 2027-01-01.
  - Rev5: obtain 2027-01-01, maintain 2027-04-02, grace ends 2027-10-01.
- **VER-AGM-RVR and VER-AGM-MAP (both SHOULD)** have applied since the VER date, 2026-12-07.
- **Class A duration.** Agencies SHOULD NOT authorize a Class A offering for more than 12 months unless it is actively seeking Class B, C or D (`AGU-USE-CLA`).
- **Sponsorship.** Agencies should be "cautious about starting new sponsorship work". Sponsorship makes sense only with "a credible path to FedRAMP submission before June 11, 2027" (`agencies/sponsoring/index.md:16`, `:50`).

**Assessors.**

- **REC has been in force since 2026-07-04 with no grace.**
  - `REC-IAS-ADA` requires at least 2 Class B, C or D assessments every 2 years.
  - For assessors newly recognized after 2026-06-01, that clock starts on their recognition date.
  - FedRAMP warns assessors 6 months before recognition would lapse.
  - The corpus tells assessors: "If you haven't done any assessments, you have 2 years to actually do them!" (`assessors/updating/changes.md:90`).
- **IVV-IAS-* rules** follow the IVV track dates (20x obtain 2026-07-04; Rev5 obtain 2027-01-01).
- **Rules are fixed at assessment start.** Because a grace period now ends when an assessment starts, the rules do not change during an assessment (`changelog.md:186`).
- **Every applicable rule is in scope.** "Every single rule must be verified and validated during each FedRAMP independent assessment" (`assessors/updating/changes.md:71-73`).
- **Sponsored Rev5 work is a hybrid.** Assessors on sponsored Rev5 work follow "a hybrid of the legacy process for agencies combined with a more modern process for FedRAMP". The same notice says sponsored applications stop on 2027-06-11 (`assessors/fedramp-assessments/rev5.md:17-22`).

**Advisors.**

- **All three advisor rules have applied since 2026-07-04 with no grace.**
  - `MKT-CAS-WEB` and `MKT-CAS-LRQ` cover listing information and listing requests.
  - `MKT-CAS-RFR` requires a reply within 5 business days. If the advisor misses a request, FedRAMP sends a follow-up. If that is also unanswered after 5 business days, FedRAMP removes the listing, and the advisor is ineligible for at least 6 months "unless there are extenuating circumstances" (corrective actions).
- **Providers are expected to use advisors.** "FedRAMP expects providers to work with advisors or other third-parties" to complete everything before they request a listing (`providers/implement/marketplace/index.md:49-51`).
- Inference: an advisor listed after 2026-07-04 has been subject to these three MUSTs since its listing date. No advisor-specific rule has a later date.

## 5. Existing and legacy providers: what to do by when

The corpus is explicit about the stakes:

- "Cloud service providers that do not adjust to the updated rules will lose their FedRAMP Certification!" (`providers/updating/index.md:20`).
- "Every single cloud service provider will need to adjust their processes, tools, capabilities, and methodologies" (`providers/updating/index.md:67-69`).

**Mandatory Rev5 changes** (`providers/updating/changes.md:52-71`):

- Rework ongoing certification.
- Replace Word and Excel templates with JSON (OSCAL optional in some cases).
- Define most "organizational requirements" in the SP 800-53 baselines yourself; FedRAMP removed most of its own values.
- Document FIPS-140 use; it is expected only for sensitive data.
- Scale vulnerability detection and response beyond monthly scanning.
- POA&Ms are "eliminated entirely".

**Old concepts and their replacements.** Practitioners still use the old terms; the corpus replaces them as follows.

| Old concept | Replacement in CR26 | Source |
|---|---|---|
| FedRAMP authorization | FedRAMP Certification | `providers/updating/changes.md:31` |
| Impact Levels Low/Moderate/High | Certification Class A/B/C/D | `providers/updating/changes.md:32` |
| Legacy Rev5 High | Class D. The corpus writes "legacy Rev5 Class D (High)". | `agencies/use/packages/index.md:37-39` |
| SSP & appendices | Certification Package Overview + Security Decision Record. For Rev5, the CPO replaces the base SSP. | `providers/updating/changes.md:33`; `CPO-CSO-OVR` note |
| Continuous monitoring (provider side) | Ongoing Certification | `providers/updating/changes.md:34` |
| POA&Ms (provider) | Accepted vulnerabilities. changes.md calls them "Accepted Weaknesses"; the defined term is "Accepted Vulnerability". | `providers/updating/changes.md:67-69`; `definitions.md:40` |
| 3PAO | Independent assessment service | `assessors/updating/index.md:20-37` |
| SAP/SAR, and assessor recommendations for certification (Program path) | Removed | `assessors/updating/changes.md:49-50` |
| FedRAMP Security Inbox rules | AFC ("formerly FedRAMP Security Inbox") | `providers/20x/rules/addressing-fedramp-communication.md:14` |
| Incident "Response" wording | "Communication" | `changelog.md:155` |
| FedRAMP Ready | Legacy FedRAMP Ready, then removed. 20x Class A is the suggested successor. | `FRC-CSF-RDY`; `timeline.md:23` |
| FedRAMP templates | "FedRAMP no longer provides templates" | `assessors/updating/changes.md:66-69`; `providers/rev5/index.md:55-58` |

**Rev5 sequenced plan.** Every date below is from `providers/updating/deadlines/rev5.md:25-39`.

- **Now:** AFC and SCG. Both grace periods are already over.
- **Since 2026-12-07:** VDR and VER. Grace ends 2027-03-07.
- **By 2027-01-01:**
  - CMU and IEC (grace ends 2027-06-01).
  - SCN (grace ends 2027-06-01).
  - FRC, IVV and MAS (grace until the next assessment started after 2027-01-01).
  - `IVV-CSF-AIA` requires each Rev5 Class B, C or D certification to include the listed Rev5 controls in an independent assessment at least once per year.
  - `IVV-CSF-MCA` requires all applicable Rev5 controls to be covered every 3 years.
- **By 2027-04-02:** CCM (Ongoing Certification Reports, Quarterly Reviews). Grace ends 2027-10-01.
- **By 2027-07-01:** CPO.
  - Grace runs until the next assessment starts; release 2026.09.13.02 moved this from 2027-01-01 (`changelog.md:112`).
  - `CPO-CSF-CPM` then requires the package to be kept complete at least yearly (Class B/C) or every six months (Class D).
- **By 2027-08-01:** CDS (grace ends 2028-02-01) and SDR (grace until the next assessment starts).
  - Self-managed Rev5 Class D repositories must move to a FedRAMP-compatible trust center by this date (`agencies/use/packages/index.md:41`).
- **Plan the move to 20x.**
  - "All cloud service providers with a FedRAMP Rev5 Certification should begin planning now to transition to FedRAMP 20x as quickly as possible" (`providers/updating/changes.md:40-42`).
  - A 20x Class A certification can later be changed to Rev5 Class B, C or D via Agency Certification (`providers/start/path.md:35`).
  - Holding a Rev5 Agency Certification and a 20x Program Certification together is allowed but "strongly discouraged" (`FRC-CSO-POP` note).

Inference: for "until next assessment" graces, the annual assessment duties (`IVV-CSF-AIA`, `IVV-CSX-AIA`) mean the triggering assessment normally starts within about 12 months of the default date. The corpus never states an outer bound (see section 9). This does not cover 20x Class A: since CR26.v33, `IVV-CSX-AIA` tells Class A that "a separate FedRAMP independent assessment is not necessary", and `IVV-CSO-FIA` no longer applies to it.

## 6. Version history

The changelog covers "each release after June 23, 2026" (`changelog.md:12`). Pre-launch versions
(`2026.0.1.1-wip-preview`, first committed 2026-04-19, through `2026.06.21.01-preview`) appear only in the repo
history of `corpus/rules`. The snapshot's `changelog.md` stops at 2026.11.02.01. FedRAMP also writes notes
on its rules releases in `rules/CHANGELOG.yml`. The file has held one entry at a time: 2026.11.02.01's,
then CR26.v33's (repo history). NTC-0021 says that file and the "Latest Rules" page on fedramp.gov carry
the rules changelog from now on.

**2026.06.24.01 (2026-06-24): official launch.**

- Not in the changelog.
- 366 per-rule "Official launch" records.

**2026.06.25.01 (2026-06-25)** (`changelog.md:179-201`). Materially changed:

- The until-next-assessment grace now ends when an assessment **starts**, not when it completes.
- `CPO-CSO-OSA` was added: MUST for Class B/C/D, optional for Class A.
- The FRC CLA subset was narrowed to 20x Program only.
- `FRC-CSO-PKG` now applies to all classes.
- The IEC contact was renamed to `fedramp_security@fedramp.gov`.
- Four agency rules were removed: CCM-AGM-NAR, CCM-AGM-NFA, VER-AGM-DRE and VER-AGM-NFR. AGU-AGC-NAI and AGU-AGC-NAR now cover them.

**2026.07.01.01 (2026-07-01)** (`changelog.md:158-177`).

- The mandatory list in `FRC-CLA-MFR` dropped:
  - `IVV-CSF-AIA`, because Class A uses the 20x rules;
  - `CDS-CSO-AVR`, a SHOULD that stayed in FRC-CLA-RFR.
- Schema files were renamed and typos fixed. The changelog says "No significant changes to requirements".

**2026.07.02.01 (2026-07-02)** (`changelog.md:148-156`).

- IEC terms changed from "Response" to "Communication" (FRD-IIR, FRD-OIR, FRD-FIR, IEC-CSO-EFR, IEC-FRP-ORV).
- Schema keys were renamed.
- "No significant changes to requirements."

**2026.07.06.01 (2026-07-06)** (`changelog.md:139-146`).

- Content only: the Lost Sponsor and Ready Conversion pipelines were merged into one description, and eligibility was clarified.

**2026.07.14.01 (2026-07-14)** (`changelog.md:126-137`).

- `CPO-CSF-CPM`: Class A variant removed.
- `FRC-CLA-MFR` note: KSIs are required for Class A even if a Rev5 Program path comes later.
- `FRD-PAI`: note added that PAIN levels are defined in VER-EVA-EPA.
- `FRC-CSO-PKG`: bullets now point to CPO-CSO-OVR and SDR-CSO-FRR.
- IA-05 guidance now cites the latest NIST Digital Identity Guidelines.
- Display name renamed to "FedRAMP Certification Package Overview".

**2026.09.13.02 (2026-09-13)** (`changelog.md:87-124`).

- **CPO Rev5 grace** moved from 2027-01-01 to **2027-07-01**, keeping until-next-assessment (confirmed by a JSON diff against 2026.07.14.01).
- **Subset applicability narrowed from A–D to B–D:**
  - `CPO-CSF-CPM`.
  - `FRC-CCL-UCC`, `FRC-CCL-DCC` and `FRC-CCL-DNP`. This subset was Rev5 Agency only until CR26.v33 widened it again.
- **Force definitions added:** FRD-MST, FRD-MNT, FRD-SHD, FRD-SNT and FRD-MAY.
- **`CCM-OCR-AVL`:** listed contents are now required "if applicable". The release also adds metadata for the existing 3-month reporting interval.
- **Timeframe metadata only, no new obligation:** CCM-QTR-SAR, IVV-CSF-MCA, MKT-CAS-RFR, MKT-IIP-DLA and VDR-TFR-NMV.
- **URL fixes:** AGU-AGC-LIA and AGU-USE-ABU.

**2026.09.22.01 (2026-09-22)** (`changelog.md:69-85`).

- The changelog calls it "purely a content (and build pipeline) update"; the rules JSON has no release of this date (repo history).
- The generated ruleset pages now label the dates "Optional Adoption Allowed", "Obtaining Initial Certification", "Maintaining Ongoing Certification" and "Grace Period Ends".
- The two provider deadline pages explain how to apply each date (section 1).

**2026.10.05.01 (2026-10-05)** (`changelog.md:53-67`).

- `VER-EVA-EPA`: providers estimate the "likely" potential agency impact, and a sixth rating, N0, covers exploitation that is "extremely unlikely to have any adverse effects on agencies".
- `FRC-CSO-JSN`: "public JSON data MUST be supplied in a manner compatible with modern web frameworks"; the rule lists CORS and JSON content-type headers.
- `CDS-CSO-PUB`: the product logo link "must be a valid image link, properly named, that will display in a browser without processing".
- `CMU-CSO-UVM`: a new note says that algorithms an update stream adds to a module, if not previously validated, "can not be considered within the scope of update stream usage under these rules".
- `MKT-IAS-LRQ` and `MKT-CAS-LRQ`: assessors and advisors now have separate listing forms, and the assessor form has a new URL.
- `FRC-CSF-RDY`: "follow dates" corrected to "following dates".

**2026.10.08.01 (2026-10-08)** (`changelog.md:44-51`).

- `FRC-CSX-MOT` (Metrics Over Time for Key Security Indicators) was removed "as duplicative with" `SDR-CSX-KMT`. Its Class C and D statements had asked for metric history "over at least the past 6 months" and "18 months" (JSON at 2026.10.05.01). `SDR-CSX-KMT` asks instead for a 30-day summary and data "up to the past year (where available)".
- `SDR-CSX-KMT`: Class B changed from MUST to SHOULD, a note on initial certification was added, and the Class C daily data now names the "status of persistent validation".
- `FRD-SNT` and `rules.md`: "understand" corrected to "understood".
- A new page, `trigrams.md`, explains the three-letter codes used in rule IDs.

**2026.10.13.01 (2026-10-13): rules JSON only.**

- Not in the changelog. The rules repository carried this version (repo history), and 75 per-rule records dated 2026-10-13 read "Updated control mappings": 35 rules and 40 KSIs.
- Only the mapped SP 800-53 controls changed. No statement, force or date did (JSON diff against 2026.10.08.01).

**2026.10.14.01 (2026-10-14)** (`changelog.md:37-42`).

- Site search only: "No rules were harmed". Generated ruleset pages other than the Ruleset Reference are excluded from search, and per-rule changelogs are hidden from it.
- The markdown gained a `{ data-search-exclude }` line after each changelog entry, so every line number below the first rule on a generated page moved (repo history of `corpus/2026-markdown`). `scripts/check_citations.py` finds citations that such a rebuild leaves stale.

**2026.11.02.01 (2026-11-02)** (`changelog.md:19-34`).

- FedRAMP "will transition to a monthly release cadence after this update, typically in the first week of each month".
- `FRD-MAS`: "Minimum Assessment Scope" became a defined term.
- `FRC-CLA-MFR`: `SDR-CSX-KSI` joined the mandatory Class A list, which then named 17 rules and 7 KSIs.
- `FRC-CLA-RFR`: `CPO-CSF-CPM` left the recommended Class A list.
- `FRC-CCL-UCC`: the statement now says "all applicable requirements to obtain the new FedRAMP Certification MUST be met in advance", and a new note ties an upgrade to each ruleset's obtain date.
- `FRC-CCL-DCC`: the note now reads "without providing advance notification".
- `IEC-CSO-IIR`, `IEC-CSO-OIR` and `IEC-CSO-FIR`: the update to all necessary parties through the trust center or USDA Connect is marked optional in the notification metadata.
- `MKT-CSO-PML`: the form name in the statement was corrected from "Providing" to "Provider".
- `KSI-SCR-MIT`: reworded "without any material impact".
- Not in the changelog (JSON diff against 2026.10.13.01): the `reference` fields of FRD-FCT, FRD-FCR, FRD-VRF and FRD-VLN were removed, and FRD-CRP's reference URL moved from `fedramp.gov/docs` to `fedramp.gov/2026`.

**CR26.v33 (2026-12-03)** (`rules/CHANGELOG.yml:1-45`; NTC-0021). The markdown snapshot predates it, so `changelog.md` does not list it.

- **Releases are numbered, not dated.** `info.version` is now the two-digit string `33`, and the release name is `info.meta.baseline` + `.v` + `info.version` (`rules/AGENTS.md:5`; `rules/CHANGELOG.yml:35,45`). See section 7.
- **Class A is defined rule by rule.** `FRC-CLA-MFR`, `FRC-CLA-RFR`, `FRC-CLA-OFR` and `FRC-CLA-IVV` were removed: "Class A responsibilities now appear in the rules themselves" (`rules/CHANGELOG.yml:7`). Thirteen subsets that listed Class B, C and D (or, for MKT IIP, no class) now list Classes A–D, and 23 rules add or remove a class with their own `applicable` flag (section 2). `rules.py profile 20x A` gives the 71 rules of the 20x Class A provider profile.
- **Class A KSIs.** The new `FRC-CLA-KSI` asks for 3 required KSIs plus any 5 optional ones, in place of the 7 that `FRC-CLA-MFR` named (`rules/CHANGELOG.yml:8`).
- **Class labels left the statements.** "Providers with Class B Certifications SHOULD ..." became "Providers SHOULD ...", and the JSON says which classes each rule applies to (`rules/CHANGELOG.yml:6`; JSON diff against 2026.11.02.01).
- **Other rule changes.**
  - `CDS-UTC-AAD` was removed: providers no longer tell FedRAMP when they deny an agency access request. Two trust-center rules were added for Class B/C/D: a trust center MUST NOT require FedRAMP, and SHOULD NOT require agency representatives, to accept an agreement to reach certification data (`CDS-TRC-NDA`, `CDS-TRC-NAA`; `rules/CHANGELOG.yml:23`).
  - The FRC CCL subset now covers both types, both paths and Classes A–D; the downgrade rules exclude Class A (`rules/CHANGELOG.yml:17-18`).
  - `MKT-IIP-DLA` was reworded (section 4). `AFC-CSO-NOC` gained a second way to report an inbox change (`rules/CHANGELOG.yml:24`). `FRC-CSO-PKG` now asks for an SDR that follows the applicable rules of the whole SDR ruleset (`rules/CHANGELOG.yml:20`).
- **Data.** The shared `info.default_artifacts` list was dropped (`rules/CHANGELOG.yml:35`). KSIs record a force per class: Class A has 3 MUST and 43 MAY (`rules/CHANGELOG.yml:28`; `rules.py ksi --class A`). CTL grew from 79 to 409 entries, each with a force and an annual-assessment flag per class (`rules/CHANGELOG.yml:29`). Counts: 243 rules (5 removed, 3 added), 81 definitions, 46 KSIs (`rules.py info`).
- **Dates did not change.** No family date moved, and the JSON still has no `effective_date` override (JSON diff against 2026.11.02.01). NTC-0021 gives the Class A transition (section 4).
- **The changelog entry repeats older items.** It replaced the 2026.11.02.01 entry in `rules/CHANGELOG.yml` and repeats some of that release's changes: FRD-MAS (`rules/CHANGELOG.yml:21`), the optional trust-center update in incident notifications (`:25`), and the MKT-CSO-PML and KSI-SCR-MIT wording (`:30`) (JSON diff against 2026.11.02.01; repo history).

**Per-rule change records** (`rules.py changed --since 2026-06-01`, 528 records in CR26.v33):

| Date | Records | Non-launch records (IDs) |
|---|---|---|
| 2026-06-24 | 360 | none (all "Official launch") |
| 2026-06-25 | 2 | FRC-CSO-PKG (Class B mention removed), CPO-CSO-OSA (added after launch) |
| 2026-07-01 | 1 | VDR-TFR-PVR (terms and related controls only; "No change to the requirement") |
| 2026-07-02 | 5 | IEC-FRP-ORV, IEC-CSO-EFR, FRD-OIR, FRD-IIR, FRD-FIR ("Response" renamed "Communication") |
| 2026-07-14 | 1 | CPO-CSF-CPM (Class A removed) |
| 2026-09-13 | 8 | IEC-CSO-OIR (typo), FRD-MST/MNT/SHD/SNT/MAY (added), CCM-OCR-AVL ("if applicable"), AGU-AGC-LIA (URL) |
| 2026-10-05 | 7 | VER-EVA-EPA, FRC-CSO-JSN, CDS-CSO-PUB, CMU-CSO-UVM, MKT-IAS-LRQ, MKT-CAS-LRQ, FRC-CSF-RDY |
| 2026-10-08 | 2 | SDR-CSX-KMT (Class B now SHOULD), FRD-SNT (typo) |
| 2026-10-13 | 75 | 35 rules and 40 KSIs, all "Updated control mappings" |
| 2026-10-31 | 4 | FRC-CCL-UCC, MKT-CSO-PML, FRD-MAS (added), KSI-SCR-MIT |
| 2026-11-02 | 1 | FRC-CCL-DCC (note typo) |
| 2026-11-14 | 1 | VER-RPT-PER ("responsibly report") |
| 2026-12-01 | 59 | 41 KSIs ("Added force_by_class attributes"); FRC-CLA-KSI, CDS-TRC-NAA and CDS-TRC-NDA (added); Class A changes to CDS-CSO-PUB, CDS-CSO-UTC, CDS-CSO-HAD, SDR-CSO-FRR, FRC-APP-FIA, IVV-CSX-AIA and VDR-TFR-NMV; MKT-IIP-DLA (reworded); VDR-TFR-MVX (Class D placeholder); artifacts trimmed in AFC-CSO-EMR/TFG and MAS-CSO-FLO/IIR/MDI/TPR |
| 2026-12-03 | 2 | AFC-CSO-NOC (second notification method), FRC-CSO-PKG (whole SDR ruleset) |

The four records dated 2026-10-31 and the one dated 2026-11-02 belong to release 2026.11.02.01. The records dated 2026-11-14 to 2026-12-03 belong to CR26.v33.

In 2026.11.02.01 this table held 475 records. The five rules CR26.v33 removed took 9 with them: their 5 launch records, `FRC-CLA-MFR`'s records of 2026-07-01 (IVV-CSF-AIA and CDS-CSO-AVR removed), 2026-07-14 (KSI note) and 2026-10-31, and `FRC-CLA-RFR`'s of 2026-10-31.

The per-rule history (the `updated` arrays) is incomplete. The following changelog items from the releases through 2026.09.13.02 have **no** per-rule record:

- the CPO grace move (family level) and the subset narrowing;
- the timeframe metadata on CCM-QTR-SAR, IVV-CSF-MCA, MKT-CAS-RFR, MKT-IIP-DLA and VDR-TFR-NMV;
- the AGU-USE-ABU URL fix;
- the 07-14 changes to FRD-PAI and FRC-CSO-PKG;
- the `terms` arrays that changed on almost every rule in September.

The last item was confirmed by a JSON diff: FRD-ADV, FRD-AGY, FRD-ASR and FRD-PRV gained `ignore_in_terms`. Also, `rules.py changed` does not scan CTL, so it misses the IA-05 record (2026-07-14).

The October and November releases added more changes without a record (JSON diffs between each pair of versions):

- the removal of FRC-CSX-MOT. A removed rule takes its history with it, so `rules.py changed` cannot show it;
- the optional flag on the trust-center notification of IEC-CSO-IIR, IEC-CSO-OIR and IEC-CSO-FIR. The changelog says the `updated` array "was not updated for this change" (`changelog.md:30-32`);
- the reference fields removed from FRD-FCT, FRD-FCR, FRD-VRF and FRD-VLN, and FRD-CRP's new URL. These are in neither the changelog nor the history;
- the term "Minimum Assessment Scope" added to the `terms` arrays of CDS-CSO-SVC, CPO-CSO-OVR, FRC-CSX-MAS, MAS-CSO-MDI and MAS-CSO-TPR when FRD-MAS was defined.

CR26.v33's records leave out most of its changes (JSON diff against 2026.11.02.01):

- the removal of FRC-CLA-MFR, FRC-CLA-RFR, FRC-CLA-OFR, FRC-CLA-IVV and CDS-UTC-AAD;
- the thirteen widened subsets, and most of the 23 class flags. Only FRC-APP-FIA, IVV-CSX-AIA and VDR-TFR-NMV have a record that mentions the flag, and VDR-TFR-NMV's contradicts the data (section 9, item 16);
- the class labels dropped from statements, the Class A rewrite of VDR-TFR-PVR (its timeframe table removed), and "must" becoming "MUST" in IEC-CSO-EFR;
- the force per class added to five of the six Class B optional KSIs: KSI-CNA-EIS, KSI-MLA-ALA, KSI-SVC-PRR, KSI-SVC-RUD and KSI-SVC-VCM.

## 7. How the rules change and how to detect it

**Cadence.**

- Five releases shipped in the first three weeks after launch (06-25, 07-01, 07-02, 07-06, 07-14). None followed for two months. Six more came between September and November: 09-13, 09-22, 10-05, 10-08, 10-14 and 11-02 (`changelog.md:19-179`). CR26.v33 followed on 2026-12-03 (`rules/CHANGELOG.yml:2-3`).
- **Monthly from now on.** The 11-02 release says FedRAMP "will transition to a monthly release cadence after this update, typically in the first week of each month" (`changelog.md:21`).
- FedRAMP says it "will minimize changes … but may occasionally need to update things due to typos, confusion, or urgent critical updates", and practitioners should read the changelog "occasionally" (`changelog.md:14-17`).
- The CR26 are "intended to be quite fixed in time" (`support.md:93`).
- **Yearly rule sets.** Rules are updated "on a yearly basis"; CR26 "is the first major milestone … but it will continue every year" (`providers/updating/index.md:53-57`). Providers must move to the "Consolidated Rules for 2027 or 2028" before CR26 expires on 2028-12-31 (`providers/updating/deadlines/index.md:62-66`).
- **Public comment.** FedRAMP "is required by law to seek public comment before publishing guidance" through its RFCs (`support.md:128`).

**Version numbering.**

- Since CR26.v33, `info.version` is a two-digit string (`33`) and `info.meta.baseline` holds `CR26`. The release name joins them: `info.meta.baseline` + `.v` + `info.version` (`rules/AGENTS.md:5`; `rules/CHANGELOG.yml:35,45`). `info.last_updated` is still an ISO date (`rules.py info` shows `CR26.v33 (info.version 33)` and `2026-12-03`). The schema requires `version` to be exactly two digits (`rules/schemas/fedramp-consolidated-rules.schema.json:14-19`).
- NTC-0021 explains the change: some releases of the Consolidated Rules for 2026 will come out in 2027, and a date name would then start with 2027. Releases now count up instead: 33 is the number of times CR26 has changed since the first preview, and the next release would be v34. The notice also says the rules piloted in 20x Phase 4 will be kept apart in files baselined CR27, starting at CR27 v01.
- Until 2026.11.02.01, `info.version` was `YYYY.MM.DD.NN` (`2026.11.02.01` / `2026-11-02`), and the schema only required a string. Pre-launch builds carried `-preview` or `-wip` suffixes (repo history).
- Inference: `.NN` counted releases on the same day. Repo history shows short-lived intermediates (`2026.07.02.02`, `2026.09.13.01`) that the changelog does not list. It also shows `2026.10.13.01`, the control-mapping release, which the changelog never mentions; the changelog's `2026.10.14.01` was a site update and never a JSON version.

**Detection checklist.**

1. **Check provenance.** `_sources.json:1-13` records the site and rules commit SHAs and `generated_at` (2026-11-03T00:38:35Z; rules@64fa7695). `bash scripts/sync.sh --status` compares that SHA with the rules checkout. On 2026-12-18 they differ: the markdown was built from 2026.11.02.01 and the rules checkout is CR26.v33 (`43e916b`), so the rendered pages, `changelog.md` included, predate CR26.v33 (`rules.py info`). `sources.md:24-25` names FedRAMP/rules (the structured source of truth) and FedRAMP/2026-markdown (the unstructured source of truth).
2. **Check the release.** `python3 scripts/rules.py info` shows the release name and date. `rules/CHANGELOG.yml` holds FedRAMP's notes on the latest rules release, so far one release at a time; `changelog.md` covers the releases up to 2026.11.02.01 (section 6).
3. **Check per-rule history.** `python3 scripts/rules.py changed --since <last-check>` reads the `updated` arrays of FRR, FRD and KSI. The schema requires those arrays on definitions and on rule entries (`rules/schemas/fedramp-consolidated-rules.schema.json:546`, `:590`). Maintainers are told to "Update entry history when changing meaning" (`rules/tools/AGENTS-TOOLS.md:8`). Metadata, applicability and family-date changes are not always recorded (section 6), so do step 4 as well.
4. **Diff the JSON.** Compare `git show <old>:fedramp-consolidated-rules.json` against HEAD in `corpus/rules`, covering both `FRR.*.info` (dates, subsets, status) and the entries.
5. **Know the rebuild timing.** The markdown mirror rebuilds on the cron `17 */6 * * *` (`.github/workflows/rebuild-markdown.yml:5`). The generated pages can lag the JSON, and they lag it now (step 1). For implementation, rely on the machine-readable rules (`rules.md:32-35`).
6. **Watch outside the corpus.** The fedramp.gov changelog, public notices and RFCs are listed only as pointers (`support.md:99-130`). They are not rules. Since 2026-09-16, `sync.sh` bundles every public notice as a labelled secondary source (`corpus/secondary/notices/`). A new notice is often the first sign of a rule change, so read any notice the sync reports as NEW.

## 8. Required today (2026-12-18) vs later

| Scope | Required today | Becomes required later |
|---|---|---|
| Everyone | FRD definitions (2026-07-04) | — |
| All providers, both tracks | MKT (listing rules, all classes); AFC (Classes A–D since CR26.v33) and SCG (Class B/C/D), grace over; VDR (Classes A–D, some rules exclude Class A) and VER (Class B/C/D) since 2026-12-07 | VDR and VER grace ends 2027-03-07 |
| New 20x Class B/C applicants | All applicable rules of the 10 split families, and VDR and VER since 2026-12-07 | 20x Class D in 2027 |
| New 20x Class A applicants | By the JSON's family dates, the 71 rules of the 20x Class A provider profile (`rules.py profile 20x A`), with the 3 required KSIs plus any 5 optional (`FRC-CLA-KSI`). Every family in the profile has passed its 20x obtain date. NTC-0021 asks applicants to switch to these rules "immediately" | NTC-0021: Class A applications after 2027-01-01 must comply with CR26.v33 |
| Active 20x certifications | AFC, SCG (Class B/C/D) and MKT. VDR and VER passed their maintain date on 2026-12-07; until their grace ends, an offering that has not adopted them needs a corrective action plan (section 1). The other families are in optional adoption, which should proceed "as quickly as possible". NTC-0021 says certified Class A offerings need no immediate action on CR26.v33 | 10 split families on 2027-01-01, grace until the next assessment started after that date; VDR and VER grace ends 2027-03-07 |
| New Rev5 applicants | AFC, SCG, MKT, and since 2026-12-07 VDR and VER. The Rev5 split families are optional adoption | 2027-01-01 obtain for all; applications close 2027-06-11 |
| Existing Rev5 certifications | AFC, SCG, MKT; VDR and VER since 2026-12-07 (grace ends 2027-03-07) | Staged 2027-01-01 through 2027-08-01; fixed graces end by 2028-02-01 (section 5) |
| FedRAMP Ready holders | No new Ready submissions (since 2026-07-28). 2026-11-17 has passed, so conversion is already due for a holder whose annual assessment has also expired (`FRC-CSF-RDY`) | Other holders convert by their annual-assessment expiry; status removed 2027-12-31 |
| Agencies | AGU (20 rules); CCM-AGM-* for 20x offerings; VER-AGM-* since 2026-12-07 | CCM-AGM-* for Rev5 on 2027-01-01 (maintain 2027-04-02) |
| Assessors | REC, MKT-IAS-*; IVV-IAS-* on 20x assessments | IVV-IAS-* on Rev5 assessments from 2027-01-01 |
| Advisors | MKT-CAS-WEB, MKT-CAS-LRQ, MKT-CAS-RFR | Nothing dated later |

Sources for this table: section 2; `providers/updating/deadlines/index.md:28-33`; `providers/updating/changes.md:75-81`; `rules.py dates`; `rules.py profile 20x A`; NTC-0021.
Where a family is optional today, its rules still carry their MUST/SHOULD force. The force applies once the obtain or maintain date arrives.

## 9. Gaps and inconsistencies

1. **"Completed" vs "started".** The deadlines narrative still says some graces "coincide with the next **completed** FedRAMP independent assessment" (`providers/updating/deadlines/index.md:46`). The 2026.06.25.01 change and the generated tables say "started" (`changelog.md:186`; `providers/updating/deadlines/20x.md:30`).
2. **"All grace periods" on 2028-02-01.** `providers/updating/deadlines/index.md:33` says all grace periods expire on 2028-02-01. Rev5 SDR's grace, however, runs to the first assessment started after 2027-08-01, and Rev5 CPO's to the first started after 2027-07-01. Those assessments could start after 2028-02-01. The corpus gives no outer bound for until-next-assessment graces, and does not say whether the rules must be met at the start or verified by the end of that assessment. For a 20x Class A certification the trigger may never come: since CR26.v33, `IVV-CSO-FIA` (the yearly FedRAMP independent assessment) excludes Class A, and `IVV-CSX-AIA` says "a separate FedRAMP independent assessment is not necessary" (`rules.py rule IVV-CSO-FIA IVV-CSX-AIA`). The corpus does not say when the 20x until-next-assessment graces end for Class A.
3. **FRC-CSF-RDY's own date precedes its family dates.** The rule sets 2026-11-17, but Rev5 FRC's obtain and maintain dates are 2027-01-01.
4. **Class A rules pulled in VDR early.** Until CR26.v33, `FRC-CLA-MFR` required `VDR-CSO-DET` for 20x Class A from 2026-07-04, while the VDR family obtain date is 2026-12-07. **Changed in CR26.v33:** the list is gone, and the VDR rules reach Class A through their own subsets with VDR's dates (`rules.py profile 20x A`; `rules.py dates`).
5. **FRD grace default precedes obtain.** `FRD.info.effective.date.grace.default` is 2026-05-04, earlier than obtain (2026-07-04).
6. **AGU placeholder status is hidden.** `FRR.AGU.info.status` is `placeholder`, but the rendered pages show AGU as Required with no caveat (`agencies/rules/agency-use.md:23-28`).
7. **AFC and SCG predate launch.** Their obtain dates (2026-01-05, 2026-03-01) predate the 2026-06-24 launch, and the corpus never explains why. Inference: they carry over earlier FedRAMP releases (AFC is "formerly FedRAMP Security Inbox").
8. **timeline.md is incomplete.** It omits 2026-11-17, 2026-12-07, 2027-12-31, 2028-02-01 and 2028-12-31. The 2027-01-01 row says "Over the next year", but fixed Rev5 graces run to 2028-02-01.
9. **Change records are incomplete.** Per-rule `updated` history misses several changelog items (section 6). The changelog lists 2026.07.02.01 while the JSON carried 2026.07.02.02, and 2026.09.13.01 is unlisted (repo history). The JSON's 2026.10.13.01 is unlisted too, and FRC-CSX-MOT's removal on 2026-10-08 appears only in the changelog (`changelog.md:50`). CR26.v33 adds more: most of its changes have no record, and the five rules it removed took theirs with them (section 6).
10. **2-year listing deadline: "scheduled" vs "beginning".** Until CR26.v33, `MKT-IIP-DLA` required an assessment "scheduled" within 2 years. The narrative says "beginning an assessment" within 2 years (`providers/implement/marketplace/index.md:43-44`). **Changed in CR26.v33:** the rule now asks providers to advance from the Initial Implementation Phase within 2 years, "either by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment", and its note asks only for an acknowledgement at listing. Its corrective action still speaks of failing "to schedule an assessment for a FedRAMP Certification Class B, C, or D" (`rules.py rule MKT-IIP-DLA`). The rule, its corrective action and the narrative now give three versions.
11. **Dates the corpus leaves open.**
    - No firm date for 20x Class D.
    - No date for "Consolidated Rules for 2027".
    - No date for when existing Rev5 certifications end. It says only "until at least" 2028-12-31, "unless FedRAMP is otherwise directed".
    - No definition of NTC-0008 (`providers/start/path.md:75`). The notice itself is bundled as a secondary source at `corpus/secondary/notices/NTC-0008.md`.
12. **Missing files named in AGENTS.md.** `AGENTS.md:66` lists `certification.md` and `shared-responsibilities.md`, but neither exists at the corpus root.
13. **Accepted Weaknesses vs Accepted Vulnerability.** `providers/updating/changes.md:68` says "Accepted Weaknesses", but the defined term is "Accepted Vulnerability" (`definitions.md:40`).
14. **A label the changelog gets wrong.** Release 2026.09.22.01 says "_Maintain_ is now _Maintaining Initial Certification_" (`changelog.md:84`). The generated pages say "Maintaining Ongoing Certification" (`providers/updating/deadlines/20x.md:18`).
15. **Class A variants inside B/C/D-only subsets.** Until CR26.v33, `IVV-CSX-AIA` and `CPO-CSO-OSA` carried Class A statements while their subsets (IVV 20x CSX; CPO CSO) listed only Classes B, C and D, and Class A relied on the `FRC-CLA-MFR` list, which named `IVV-CSX-AIA`. **Changed in CR26.v33:** `IVV-CSX-AIA` sets Class A `applicable: true`, and `CPO-CSO-OSA` lost its Class A statement, so it no longer applies to Class A (`rules.py rule IVV-CSX-AIA CPO-CSO-OSA`; `rules/CHANGELOG.yml:33`).
16. **A change record contradicts the data.** `VDR-TFR-NMV`'s record of 2026-12-01 says "Changed Class A to SHOULD". CR26.v33, however, sets Class A to `applicable: false` and gives no Class A statement, and FedRAMP's changelog lists non-machine verification among the rules "excluded from the Class A rules" (`rules.py rule VDR-TFR-NMV`; `rules/CHANGELOG.yml:16`).
17. **The Class A transition is only in a notice.** CR26.v33 gives Class A no dates of its own: the JSON has no `effective_date` at any level, so the rules it extended to Class A carry their family's dates. AFC's grace period had ended on 2026-07-01, and VDR's obtain and maintain date fell four days after the release (`rules.py dates`). NTC-0021, published the same day as CR26.v33, sets the transition instead. Class A applicants should switch "immediately"; Class A applications after 2027-01-01 must comply; offerings already certified or in review "do not need to take any immediate action". The JSON does not record this.

## Where to look

| Question | Files | Command |
|---|---|---|
| What are a family's dates for 20x vs Rev5? | `providers/updating/deadlines/20x.md`, `providers/updating/deadlines/rev5.md`, `reference/<family>.md` header | `rules.py dates --family FRC` |
| What does obtain, maintain or grace mean? | `providers/updating/deadlines/index.md:41-57` | `rules.py define grace` (confirms it is undefined) |
| Program-wide milestones (pipelines, Ready, Rev5 cutoff) | `timeline.md`, `providers/start/path.md`, `providers/start/type.md` | — |
| What must an existing Rev5 provider change? | `providers/updating/index.md`, `providers/updating/changes.md`, `providers/rev5/index.md` | `rules.py search . --track rev5 --brief` |
| FedRAMP Ready conversion | `providers/rev5/rules/fedramp-certification.md:1469-1495`, `timeline.md:23` | `rules.py rule FRC-CSF-RDY` |
| Lost Sponsor/Ready Conversion eligibility and deadline | `providers/start/path.md:56-97` | — |
| Class A entry requirements and timing | `rules/CHANGELOG.yml:7-16`; NTC-0021 for the transition. `providers/20x/rules/fedramp-certification.md:173-374` and `reference/20x/a/` predate CR26.v33 | `rules.py profile 20x A`; `rules.py rule FRC-CLA-ASF FRC-CLA-KSI` |
| Dates binding agencies, assessors or advisors | `agencies/rules/*.md`, `assessors/rules/fedramp-recognition.md`, `advisors/rules/marketplace-listing.md` headers | `rules.py party Agencies` (or Assessors, Advisors) |
| What changed in release X? | `changelog.md` (to 2026.11.02.01); `rules/CHANGELOG.yml` (the latest release, so far one at a time) | `rules.py changed --since 2026-09-01` |
| Is my copy current, and which commit is it? | `_sources.json`, `sources.md` | `rules.py info`; `bash scripts/sync.sh --status` |
| Did anything change that the changelog or history missed? | `corpus/rules` repo history | `git -C corpus/rules log --oneline`, then diff `git show <sha>:fedramp-consolidated-rules.json` |
| When do the CR26 practices expire, and what comes next? | `providers/updating/deadlines/index.md:60-66`, `providers/updating/index.md:53-57` | — |
| Class D repository and trust center deadline | `agencies/use/packages/index.md:37-41` | `rules.py family CDS` |
