# FedRAMP Certification model: types, paths, classes, profiles

_Verified against rules 2026.11.02.01 and the 2026-11-03 markdown snapshot._

Paths are relative to `corpus/2026-markdown/`. Rule IDs resolve with `python3 scripts/rules.py rule <ID>`. "Inference:" marks reasoning that the corpus does not state outright. Status statements ("open", "offered") are as of 2026-11-21, based on the dates in the corpus.

## Answer first

- **The term changed.** "FedRAMP Certification" is the 2026 name for what the law calls a "FedRAMP authorization" (`providers/updating/changes.md:31`). "FedRAMP Certified" is the status that meets the legal requirement to be FedRAMP authorized (FRD-FCT, `definitions.md:481-485`).
- **Every certification is a Profile.** A Profile is Type (20x or Rev5) + Path (Program or Agency) + Class (A, B, C or D) (FRD-CPF, `definitions.md:305`). Providers MUST pick a target Profile (FRC-CSO-FCP).
- **Profiles available on 2026-11-21:**
  - 20x Program, Classes A, B and C.
  - Rev5 Agency, Classes B, C and D.
  - Rev5 Program, Classes B and C, but only through the Lost Sponsor/Ready Conversion pipeline.
  - 20x Class D is "Coming In 2027".
  - Rev5 Class A and a 20x Agency path do not exist (`providers/start/path.md:39-53`, `providers/start/type.md:37-42`).
- **20x vs Rev5.**
  - 20x is based on measured outcomes (Key Security Indicators, KSIs). It is meant for services built on FedRAMP Certified infrastructure. FedRAMP processes it directly, with no sponsor.
  - Rev5 is based on documented plans (NIST SP 800-53 Rev. 5 controls). It is for providers that run their own infrastructure or need Class D, and it typically requires a sponsor (FRD-CTY `definitions.md:322`; `providers/start/type.md:28-35`).
  - FedRAMP stops accepting new Rev5 applications on June 11, 2027 (`providers/rev5/index.md:14`).
- **Pick one Program type.** Providers MUST NOT seek both a Rev5 Program Certification and a 20x Program Certification for the same offering. Holding a Rev5 Agency Certification and a 20x Program Certification together is allowed but "strongly discouraged" (FRC-CSO-POP).
- **Class A is 20x Program only.** It requires a SOC 2 Type II, GovRAMP, or FedRAMP Rev5 (including Ready) certification or equivalent process completed within the past 12 months (FRC-CLA-ASF). It also requires a fixed list of 17 rules plus 7 KSIs (FRC-CLA-MFR). A fresh independent assessment is optional (FRC-APP-FIA Class A = MAY; FRC-CLA-IVV).
- **A class measures assurance, not security.** Classes do not map one-to-one to Low, Moderate or High (`agencies/use/classes.md:22-28`, `:44`; `providers/start/class.md:76-78`). FedRAMP advises starting with Class A and says to "never plan to go straight to Class D" (`providers/start/class.md:38-47`; `providers/start/index.md:35`).
- **How to apply.**
  - The provider must be listed on the Marketplace first (FRC-APP-MLF).
  - The provider applies itself through the form. No third party may apply for it, including an assessor (FRC-APP-AFC, FRC-APP-NTP).
  - The package must have been verified and validated within 7 days (FRC-APP-FCP).
  - Classes B, C and D need a fresh initial FedRAMP independent assessment by a FedRAMP Recognized independent assessment service, completed within the previous 3 months (FRC-APP-FIA). A stale one may be refreshed by a change review unless it is more than 9 months old (FRC-APP-USA).
  - Rev5 Agency also needs a signed ATO letter that the agency sends to FedRAMP (FRC-APS-ATO).
- **The package.** It contains a Certification Package Overview (CPO), a Security Decision Record (SDR), and a real or example Ongoing Certification Report (OCR) (FRC-CSO-PKG). Where a rule carries a FedRAMP schema, the content MUST be JSON valid against that schema (FRC-CSO-JSN). The provider stays accountable when an advisor or assessor supplies content (FRC-CSO-MRA).
- **Legacy statuses.**
  - FedRAMP Ready stopped accepting submissions on July 28, 2026 (`timeline.md:23`).
  - Ready holders MUST convert by the later of their annual assessment expiry or November 17, 2026. The legacy Ready status is removed entirely on December 31, 2027 (FRC-CSF-RDY).
  - Existing Rev5 Certifications stay active until at least December 31, 2028, "unless FedRAMP is otherwise directed" (`providers/updating/changes.md:40`).
  - All CR26 grace periods end February 1, 2028 (`providers/updating/deadlines/index.md:33`).

## Contents

1. [Terminology: what "Certification" replaced](#1-terminology-what-certification-replaced)
2. [Certification Profile and choosing a target](#2-certification-profile-and-choosing-a-target)
3. [Certification Types: 20x vs Rev5](#3-certification-types-20x-vs-rev5)
4. [Certification Paths: Program vs Agency](#4-certification-paths-program-vs-agency)
5. [Certification Classes A–D and what each type/path offers](#5-certification-classes-ad-and-what-each-typepath-offers)
6. [Class A in full (FRC-CLA)](#6-class-a-in-full-frc-cla)
7. [The Certification Package](#7-the-certification-package)
8. [Applying for certification](#8-applying-for-certification)
9. [Existing Rev5, legacy authorizations and FedRAMP Ready](#9-existing-rev5-legacy-authorizations-and-fedramp-ready)
10. [Decision table](#10-decision-table)
11. [Gaps and internal inconsistencies](#11-gaps-and-internal-inconsistencies)

## 1. Terminology: what "Certification" replaced

The corpus states that FedRAMP changed its terms so they line up with private-sector or plain-language meaning (`providers/updating/changes.md:24-25`).

| Historical term | 2026 term | Corpus basis |
|---|---|---|
| FedRAMP authorization | FedRAMP Certification | The goal is to avoid confusing it with an agency ATO under OMB A-130 (`providers/updating/changes.md:31`) |
| "FedRAMP authorized" | "FedRAMP Certified" | The current program term for the statutory concept (FRD-FCT, `definitions.md:485`) |
| Impact Levels (Low / Moderate / High) | Certification Class (A / B / C / D) | `providers/updating/changes.md:32`. There is no direct correlation (`providers/start/class.md:76-82`) |
| System Security Plan and appendices | Certification Package Overview + Security Decision Record | `providers/updating/changes.md:33`. For Rev5, the CPO replaces the SSP "not including appendices" (CPO-CSO-OVR note) |
| Continuous Monitoring (provider side) | Ongoing Certification | "Continuous monitoring" is now "generally" used only for Collaborative Continuous Monitoring with agencies (`providers/updating/changes.md:34`) |
| 3PAO | Independent assessment service | `definitions.md:196`; `assessors/updating/index.md:20-37` |
| Authorization package | Certification Package | FRD-CRP takes the meaning of "authorization package" from 44 USC § 3607(b)(8) (`definitions.md:266`) |
| FedRAMP Ready | Legacy FedRAMP Ready (retired) | FRC-CSF-RDY note; `timeline.md:23` |

- M-24-15 defines Agency authorizations as signed by the agency authorizing official (`authority/m-24-15/process.md:99`). It defines Program authorizations as signed by the FedRAMP Director (`authority/m-24-15/process.md:123`).
  - Inference: the 2026 Agency and Program Certification Paths are the successors of these two M-24-15 paths. The corpus does not state this mapping in one sentence.
- M-24-15 says existing JAB P-ATOs "will be re-designated as determined by the FedRAMP PMO in collaboration with the CSP" (`authority/m-24-15/process.md:275-277`). The 2026 pages do not say what they were re-designated to (see §11).
- Neither "Program Certification" nor "Agency Sponsor" is a defined term (`rules.py define` returns no match). Plain-language meaning therefore applies (`providers/implement/rules.md:21-23`).

## 2. Certification Profile and choosing a target

> **FRC-CSO-FCP** (MUST, Providers, all types/paths/classes): "Providers MUST identify a target FedRAMP Certification Profile and apply all relevant FedRAMP Practices to the cloud service offering." Note: information resources "MAY vary by security category as appropriate to the type of information handled by or impacted by the information resource." (`reference/fedramp-certification.md:57`)

| Component | Definition (verbatim core) | Values |
|---|---|---|
| Certification Type (FRD-CTY) | "The form of assurance ... either Rev5 or 20x. Rev5 follows a legacy approach based primarily on documented plans while 20x follows a modern approach based primarily on measured outcomes." (`definitions.md:322`) | 20x, Rev5 |
| Certification Path (FRD-CPH) | "The underlying source of the FedRAMP Certification, either from a federal agency sponsored authorization to operate or directly from FedRAMP itself. The agency path is a legacy path that is only available for FedRAMP Rev5 and still requires review and approval from FedRAMP." (`definitions.md:288`) | Program, Agency |
| Certification Class (FRD-CCL) | "The category of assurance ... increasing from minimal assurance at Class A to significant assurance at Class D" (`definitions.md:212`) | A, B, C, D |
| FedRAMP Practices (FRD-FPR) | Practices are "expressed in FedRAMP 20x Key Security Indicators or FedRAMP Rev5 Controls and supplemented by FedRAMP rules" | — |

FedRAMP's recommended order for choosing (`providers/start/index.md:31-37`):

1. **Get an advisor** (`:33`).
2. **Target a Profile** (`:34`). The path follows from your circumstances. If an agency sponsor is ready to grant a Rev5 Agency Certification, the path is already set. Otherwise FedRAMP itself can be the sponsor for 20x.
3. **Pick a class** (`:35`). Class A is the simplest start, with an upgrade later. A contract may dictate the class. "Never plan to go straight to Class D."
4. **Pick a type** (`:36`). A service that can deploy on FedRAMP Certified infrastructure or platforms should target 20x. A provider that runs its own infrastructure should use Rev5.
5. **Implement.** Start with the Marketplace listing (`:37`).

- **"Choice is a misnomer."** The path follows from earlier choices (`providers/start/path.md:27-33`):
  - 20x always means the Program path.
  - An existing Rev5 sponsor likely means the Agency path.
  - Rev5 Program is open only "in very limited circumstances".
- **Class decision workflow** (`providers/start/class.md:49-65`):
  - Already certified: invest in a higher class based on what agency customers need.
  - Agency customers require certification: choose the lowest class that meets their requirements.
  - Neither applies: Class A.

## 3. Certification Types: 20x vs Rev5

| Dimension | 20x | Rev5 |
|---|---|---|
| Positioning | "Modern" type, new in 2026 (`providers/start/type.md:23`, `:46`) | "Legacy" type that "will be retired in the future" (`providers/start/type.md:24`, `:46`). It is being replaced entirely by 20x (`providers/rev5/index.md:50`) |
| Intended for | Cloud-native services built on FedRAMP Certified infrastructure or platforms (`providers/start/type.md:28`, `:47`) | Standalone services entirely owned and operated by the provider. It is "currently the only option" for providers running their own infrastructure or needing Class D (`providers/start/type.md:34-35`, `:47`) |
| Commercial vs gov-only | Discourages separate government-only versions (`providers/start/type.md:49`) | Typically a separate government-only version (`providers/start/type.md:49`) |
| Sponsor | Processed directly by FedRAMP. No agency contract or sponsor needed (`providers/start/type.md:30-31`) | "Typically require an active agency contract or sponsor in advance" (`providers/start/type.md:35`) |
| Practices / evidence | KSIs (FRD-FPR). SDR summaries per KSI (SDR-CSX-KSI). Automated KSI validation (FRC-CSX-VVK) and metrics in the SDR (SDR-CSX-KMT). Annual assessment of all KSIs for B–D (IVV-CSX-AIA) | NIST SP 800-53 Rev. 5 controls in the SDR (FRC-CSF-BSL). Assign all ODPs (FRC-CSF-ACP). Follow Rev5 Controls Guidance (FRC-CSF-FFG). Per-control SDR entries (SDR-CSF-CTF). Annual control subset (IVV-CSF-AIA). All applicable controls assessed every 3 years (IVV-CSF-MCA) |
| Documents | JSON-first package (FRC-CSO-JSN) | No more Word/Excel templates. JSON schemas, or "optional OSCAL" in some cases (`providers/rev5/index.md:55-58`; `providers/updating/changes.md:56-59`) |
| Assessment artifacts | No SAP/SAR on the Program path (`assessors/updating/changes.md:49`) | The Rev5 Agency path may still need a legacy SAP/SAR for the sponsor, plus a modern IV&V assessment (`assessors/fedramp-assessments/rev5.md:36-48`). Rev5 Program: "The legacy Security Assessment Plan, Security Assessment Report, etc. is not necessary" (`:56`) |
| Classes offered | Program A, B, C. D "Coming In 2027" (`providers/start/path.md:41-44`) | Agency B, C, D. Program B/C "Limited". No Class A (`providers/start/path.md:50-53`) |
| FRC effective dates | obtain 2026-07-04, maintain 2027-01-01 | obtain 2027-01-01, maintain 2027-01-01 |
| Grace (both types) | Ends at "the first FedRAMP independent assessment started after 2027-01-01" (`reference/fedramp-certification.md:30`, `:37`) | Same |
| New applications | Pipelines opened Aug 3, 2026 (Class A) and Aug 31, 2026 (Classes B and C) (`timeline.md:24`, `:26`) | Not accepted after June 11, 2027 (`timeline.md:28`; `providers/updating/changes.md:38`) |
| FRC rule count in the class-filtered reference | 20 rules in 4 subsets: CSO, CLA, APP, CSX (`reference/20x/index.md:31`) | 19 rules in 5 subsets: CSO, APP, APS, CCL, CSF (`reference/rev5/index.md:31`) |

- The Rev5 control baseline grows with class. Counted from the `rev5_controls_list` entries under FRC-CSF-BSL in the JSON:
  - Class B: 155 controls/enhancements across 18 families.
  - Class C: 322.
  - Class D: 409.
- Rev5 providers are expected to adopt 20x-era Practices through "Balance Improvement Releases" (`providers/rev5/index.md:50-53`).

> **FRC-CSO-POP** (MUST NOT, Providers, all): "Providers MUST NOT seek both FedRAMP Rev5 Program Certification and FedRAMP 20x Program Certification for the same cloud service offering; pick one type." Note: this "does not prevent a provider from seeking and maintaining a FedRAMP Rev5 Agency Certification and a FedRAMP 20x Program Certification for the same cloud service offering, however, doing so is strongly discouraged". (`reference/fedramp-certification.md:161`; restated at `providers/start/path.md:61-63`)

## 4. Certification Paths: Program vs Agency

| | Program Certification | Agency Certification |
|---|---|---|
| Meaning | "Provided directly by FedRAMP and does not require a federal agency to 'sponsor' the service" (`providers/start/path.md:23`) | "Requires a federal agency to authorize the service in advance, following the legacy FedRAMP process, then 'sponsor' the service" (`providers/start/path.md:24`) |
| Types | "Mostly only available for the 20x Certification Type" (`providers/start/path.md:23`). Rev5 only through the limited pipelines (`providers/start/path.md:56-59`) | "Only available for the Rev5 Certification Type" (`providers/start/path.md:24`; FRD-CPH) |
| Who assesses | FedRAMP completes the official assessment. Assessors verify and validate but no longer make certification recommendations (`assessors/updating/changes.md:39-50`). FedRAMP is "the final assessor" (FRD-ASR, `definitions.md:192`) | The agency AO relies on the assessor's recommendation. Both the agency's and FedRAMP's expectations must be met (`assessors/updating/changes.md:19-35`) |
| Extra FRC rules | none | FRC-APS-ATO (signed ATO letter). FRC-CCL-* (class change) |
| FedRAMP Certification Report | Provided for all Program-path offerings (CDS-CSO-FRC note, a Classes B–D rule; `reference/certification-data-sharing.md:167`) | "May" be provided (same note) |
| Future | FedRAMP's strategy is that "only FedRAMP provides the initial FedRAMP Certification via the Program Certification Path" (`agencies/sponsoring/initial.md:18-19`) | Temporary. No sponsored applications after June 11, 2027 (`agencies/sponsoring/index.md:16-18`) |

**Sponsorship facts** (all from `agencies/sponsoring/`):

- The sponsor completes the first agency authorization that supports the Rev5 Agency request (`agencies/sponsoring/index.md:30`).
- The sponsor "accepts risk only for its own use" and is not a government-wide authorizing official (`agencies/sponsoring/index.md:32-36`).
- Sponsor duties end when the certification is granted. The provider then moves straight to Collaborative Continuous Monitoring (`agencies/sponsoring/ongoing.md:14-18`).
- Agencies MUST follow the most recent Consolidated Rules when starting agency-sponsored certification (AGU-SPN-MRC, Rev5 Agency B–D).
- Sponsorship still makes sense only when all four of these hold (`agencies/sponsoring/index.md:40-52`): urgent mission need, realistic completion, quick package production, and a credible path to submission before June 11, 2027.
- Active sponsorships with real progress should be finished (`agencies/sponsoring/index.md:22-26`).

**Temporary Rev5 Program pipeline ("Lost Sponsor/Ready Conversion")** (`providers/start/path.md:56-97`; `timeline.md:25`):

- **Dates.** Opens August 10, 2026. The CR26 grace period ends February 19, 2027. The pipeline closes June 11, 2027.
- **Classes.** Available for Class B or Class C only.
- **Eligibility.** The provider must meet one of these criteria between January 2025 and March 2026:
  - In Process on the Marketplace, then lost the sponsor.
  - Completed a full assessment with SAP/SAR under an informal agency agreement.
  - Completed a FedRAMP Ready assessment (RAR).
  - Achieved FedRAMP Ready.
- **What to submit.** A fresh version of the legacy Rev5 materials (including a completed assessment), with an agreement to follow the updated Rev5 rules by February 19, 2027 (`:91`).
- **Eligibility confirmation.** FedRAMP must confirm eligibility before submission, using the Ready Conversion or Lost Sponsor form (`:93-97`).
- **After January 1, 2027.** All CR26 requirements apply to any pipeline applicant that did not apply before that date (`:66-71`).

## 5. Certification Classes A–D and what each type/path offers

**What a class is.**

- A class measures "the level of assurance provided, not the level of security or protection provided" (`agencies/use/classes.md:22-28`).
- It reflects "the depth, frequency, and quality of FedRAMP Certification Data available to agencies" (`agencies/use/classes.md:35`).
- Each higher class requires more preparation, federal process maturity, automation, verification and validation, agency assurance and cost (`providers/start/class.md:27-36`).

**Adequacy by class.** The table below shows FedRAMP's framing; it is not a rule. FedRAMP says there is no direct correlation with impact levels (`providers/start/class.md:76-82`). Agencies are required by FIPS 199/200 to categorize their own systems (`agencies/use/classes.md:33`) and "should categorize their own information system first", then review the package (`agencies/use/classes.md:44-46`).

| Class | Provider-facing framing (`providers/start/class.md:101-104`) | Agency-facing "presumption of adequacy" (`agencies/use/classes.md:54-59`) |
|---|---|---|
| A | Most non-sensitive use cases and some Low, Moderate or High objectives | Pilots, configuration/testing, extremely low or negligible risk (for example, public information, very few users) |
| B | Most Low, some Moderate or High | Most Low systems, some Moderate or High with compensating controls |
| C | Most Low and Moderate, some High | Most Low or Moderate, some High with compensating controls |
| D | Most use cases regardless of objective (not classified) | Most systems regardless of impact level |

- FedRAMP's guidance says start with Class A when you have an existing commercial product with SOC 2 Type II and a mature program (`providers/start/class.md:38-41`).
- Do not go straight to C or D without an agency contract that requires it (`providers/start/class.md:43-47`).

**Rules whose force changes by class (verbatim force; Providers):**

| Rule | A | B | C | D |
|---|---|---|---|---|
| FRC-APP-FIA fresh initial FedRAMP independent assessment, ≤ 3 months old, by a Recognized assessor | MAY | MUST | MUST | MUST |
| IVV-CSO-FIA annual FedRAMP independent assessment of all applicable rules | MAY | MUST | MUST | MUST |
| CPO-CSO-OSA assessor's overall summary in the CPO | MAY | MUST | MUST | MUST |
| FRC-CSX-VVK (20x) automated KSI verification and validation | MAY | SHOULD, ≥1 method per KSI | MUST, ≥2 | MUST, ≥4 |
| FRC-CSX-VVR (20x) automated SDR verification and validation for rules | MAY | SHOULD | SHOULD | SHOULD |
| SDR-CSX-KMT (20x) historical KSI metrics in the SDR | MAY | SHOULD (MUST until 2026-10-08) | MUST | MUST "significantly supersede ... specifics to be set during the 20x Phase 4 Pilot" |
| IVV-CSX-AIA (20x) annual assessment | MUST meet the underlying alternative framework's expectations | MUST include all KSIs yearly | same as B | same as B |
| CPO-CSX-CPM (20x) package kept current | SHOULD, every 3 months | MUST, monthly | MUST, every 2 weeks | MUST, weekly |
| CPO-CSF-CPM (Rev5) package kept current | n/a (Class A variant removed, `changelog.md:134`) | MUST, yearly | MUST, yearly | MUST, every six months |
| FRC-CSF-BSL (Rev5) minimum controls in the SDR | n/a | MUST (155) | MUST (322) | MUST (409) |

- FRC-CSX-MAS (20x, SHOULD) is not class-specific. It says: apply ALL KSIs to ALL aspects of the offering within the Minimum Assessment Scope.
- FRC-CSX-MOT (20x historical KSI metrics: Class C at least 6 months, Class D at least 18) no longer exists. FedRAMP removed it on 2026-10-08 "as duplicative with" SDR-CSX-KMT (`changelog.md:50`). SDR-CSX-KMT asks for a 30-day summary and, for Class C, daily data "up to the past year (where available)".

**Which classes each type and path actually offers (settled):**

| Type × Path | A | B | C | D |
|---|---|---|---|---|
| 20x Program | Offered (pipeline opened 2026-08-03) | Offered (2026-08-31) | Offered (2026-08-31) | **Not yet offered.** "Coming In 2027" |
| 20x Agency | Unavailable | Unavailable | Unavailable | Unavailable |
| Rev5 Program | Unavailable | Limited (pipeline) | Limited (pipeline) | Unavailable |
| Rev5 Agency | Unavailable | "Generally Required" | "Generally Required" | Required |

Sources for the table: `providers/start/path.md:39-53`; `timeline.md:24-26`.

**The 20x Class D question.** The rule data and the narrative point in different directions.

- **Rule data includes 20x Class D.**
  - The JSON gives the FRC 20x-specific subset (CSX) applicability as classes B, C, D (`rules.py rule FRC-CSX-VVK`).
  - FRC-CSX-VVK and FRC-CSX-VVR carry "Providers seeking 20x Class D Certification ..." statements (`providers/20x/rules/fedramp-certification.md:564`, `:600`).
  - CPO-CSX-CPM, IVV-CSX-AIA and SDR-CSX-KMT do the same (`providers/20x/rules/certification-package-overview.md:182`; `providers/20x/rules/independent-verification-and-validation.md:286`; `providers/20x/rules/security-decision-record.md:171`).
- **The narrative says it is not available yet.**
  - Program Certification is available "for Class A, Class B, and Class C" (`providers/start/type.md:50`).
  - 20x Class D is "Coming In 2027" (`providers/start/path.md:44`).
  - FedRAMP "anticipates piloting 20x Class D Certifications in late 2026 and making them available as a formal option in early 2027" (`providers/start/type.md:37-40`).
  - The generated 20x reference has only Class A, B and C pages; there is no `reference/20x/d/` (`reference/20x/index.md:22-40`).
  - The Class D metrics rule defers its specifics to "the 20x Phase 4 Pilot" (SDR-CSX-KMT).
- **Settled reading:** 20x Class D rule text exists ahead of availability, and applications cannot target it today.
  - Class D today means Rev5 Agency (`providers/start/path.md:53`; `providers/start/type.md:34-35`).
  - FedRAMP suggests early-stage providers pursue 20x Class C now and plan for 20x Class D (`agencies/sponsoring/index.md:58`; `providers/start/type.md:40-42`).
- **Rev5 Class A does not exist either.** Class A rules (FRC-CLA) were narrowed to 20x Program (`changelog.md:191`). "All class a packages will use the 20x rules" (`changelog.md:170`).

**Changing class (FRC-CCL).** JSON applicability for these rules is Rev5, Agency path, Classes B–D. The corpus notes that this range was narrowed from A–D on 2026-09-13 (`changelog.md:114`).

- **FRC-CCL-UCC** (MUST): "Providers MUST apply for a new FedRAMP Certification to upgrade their Certification Class; all applicable requirements to obtain the new FedRAMP Certification MUST be met in advance." The words "to obtain the new FedRAMP Certification" were added on 2026-10-31.
  - Notes list A→B/C/D, B→C/D and C→D as upgrade paths.
  - The preferred approach is to upgrade incrementally within the current class, then apply.
  - A note added on 2026-10-31 says the applicable CR26 requirements "are based on the obtain deadlines in each CR26 ruleset when applying to obtain a new FedRAMP Certification, even if it is an upgrade". FedRAMP "may make case-by-case exceptions" and asks providers to contact it "when planning an upgrade in 2027".
- **FRC-CCL-DCC** (MUST): "Providers MUST apply for a new FedRAMP Certification to downgrade their Certification Class."
- **FRC-CCL-DNP** (SHOULD): notify all necessary parties "at least 120 days in advance of an intended downgrade or cancellation".
- **20x Class A to Rev5.** FedRAMP says a provider "may obtain a FedRAMP 20x Class A Certification then change it to FedRAMP Rev5 Class B, C, or D via Agency Certification" (`providers/start/path.md:35`).
- **Class A duration.** Agencies SHOULD NOT authorize use of a Class A offering for more than 12 months unless it is "actively seeking a FedRAMP Class B, C, or D Certification" (AGU-USE-CLA, Agencies).
  - Initial Implementation listings MUST show a Class B/C/D assessment scheduled within 2 years (MKT-IIP-DLA).
  - Inference: Class A is designed as an entry class. The corpus calls B–D a "permanent Certification Class" (`providers/implement/index.md:52`) but states no Class A expiry.

## 6. Class A in full (FRC-CLA)

All FRC-CLA rules apply to Providers, 20x, Program path, Class A (JSON subset applicability; rendered at `providers/20x/rules/fedramp-certification.md:173-373`).

> **FRC-CLA-ASF** (MUST): "Providers seeking a FedRAMP Class A Certification MUST have completed a certification or equivalent process, including an independent assessment if applicable, from one of the following alternative security frameworks within the past 12 months:" — (1) "FedRAMP Rev5 (including FedRAMP Ready) at any historical Impact Level"; (2) "SOC 2 Type II"; (3) "GovRAMP at any Impact Level". (`providers/20x/rules/fedramp-certification.md:186`)

> **FRC-CLA-EAM** (MUST): "Providers seeking a FedRAMP Class A Certification MUST supply the following materials from their alternative security framework assessment to all necessary parties:" (`providers/20x/rules/fedramp-certification.md:209`)

| Framework | Required materials (FRC-CLA-EAM, verbatim) |
|---|---|
| SOC 2 Type II | "Complete report, bridge or gap letter (if applicable), verified audit engagement documentation, estimated schedule for upcoming report, supplemental compliance evidence (if applicable)" |
| FedRAMP Ready | "Readiness Assessment Report, Security Assessment Plan, and any other materials required by FedRAMP." |
| GovRAMP | "Readiness Assessment Report, Security Assessment Plan, and any other materials required by GovRAMP." |

> **FRC-CLA-MFR** (MUST): "Providers seeking a Class A FedRAMP Certification MUST address all rules in this FedRAMP Class A Certification subset (FRC-CLA) AND the following additional FedRAMP Class A rules; the appropriate artifacts or information mapping for all rules MUST be supplied in the FedRAMP Certification Package." (`providers/20x/rules/fedramp-certification.md:232`)

| Area | Mandatory for Class A (FRC-CLA-MFR) |
|---|---|
| FedRAMP Certification | FRC-CSO-PKG, FRC-CSO-JSN, FRC-CSO-POP |
| Minimum Assessment Scope | MAS-CSO-IIR |
| Certification Data Sharing | CDS-CSO-PUB, CDS-CSO-UTC, CDS-UTC-AAD |
| Addressing FedRAMP Communication | AFC-CSO-INB, AFC-CSO-RCV, AFC-CSO-CRA |
| Incident Evaluation and Communication | IEC-CSO-EFR, IEC-CSO-FIR |
| Vulnerability Detection and Response | VDR-CSO-DET |
| Collaborative Continuous Monitoring | CCM-OCR-AVL, CCM-OCR-NRD |
| Independent Verification and Validation | IVV-CSX-AIA |
| Security Decision Record | SDR-CSX-KSI (added 2026-10-31, `changelog.md:26`) |
| Key Security Indicators (7) | KSI-CMT-LMC, KSI-CNA-RNT, KSI-CED-RAT, KSI-IAM-AAM, KSI-IAM-APM, KSI-INR-RIR, KSI-SVC-SIN (listed at `reference/20x/a/key-security-indicators.md`) |

The FRC-CLA-MFR notes say:

- Some of these rules have no counterpart in external frameworks, so new processes will be needed.
- Each summary must stand alone; "just saying 'see SOC 2 report' is not particularly helpful".
- KSI information is required for Class A "even if the provider intends to pursue a Rev 5 Program Certification path in the future" (this note was added 2026-07-14).

The FRC-CSO and FRC-APP subsets (Classes A–D) also apply to Class A through their own applicability, including FRC-CSO-FCP and FRC-CSO-MRA.

| Force | Rule | Content |
|---|---|---|
| SHOULD | FRC-CLA-RFR | CDS-CSO-AVR, CPO-CSX-CPM, IEC-CSO-IIR, IEC-CSO-OIR, VDR-TFR-MVX, VDR-TFR-PCD, VDR-TFR-PDD, VDR-TFR-PSD, VDR-TFR-PVR, VER-TFR-EVU (all "if applicable") |
| MAY | FRC-CLA-OFR | CCM-QTR-MTG, CDS-CSO-PSM, CMU-CSO-UVM, FRC-APP-FIA, IVV-CSO-FIA, SDR-CSX-KMT, VER-TFR-IRI, VER-TFR-MRH, VER-TFR-NRI |
| MAY | FRC-CLA-IVV | "Providers seeking a FedRAMP Class A Certification MAY have the FedRAMP Certification Package independently verified and validated by a FedRAMP Recognized assessor before submission to FedRAMP." |

- **Class A practical reading.** A Class A applicant needs a qualifying framework result from the last 12 months and its materials, plus the Marketplace listing (FRC-APP-MLF). It must also supply the MFR package content, including the 7 KSIs with their SDR summaries (SDR-CSX-KSI), a trust center (CDS-CSO-UTC) and a real or example OCR (CCM-OCR-AVL).
  - A fresh FedRAMP independent assessment is optional (FRC-APP-FIA A = MAY).
  - Step 3 of the implementation guidance says the assessor step "you can skip ... for a Class A FedRAMP Certification" (`providers/implement/index.md:52`).
- **Class A ongoing.** IVV-CSX-AIA Class A: "MUST meet the expectations of their underlying alternative security framework as part of their persistent independent verification and validation assessment."
  - Inference: for a SOC 2 Type II basis, this means keeping the SOC 2 Type II cycle current. The rule names no specific cadence.
- **Where to read Class A rules.** The class-filtered pages are `reference/20x/a/index.md` (CPO, FRC, MKT only) and `reference/20x/a/related.md`. The second page groups the MFR, RFR and OFR rules pulled in from other families under "Mandatory", "Recommended" and "Optional" headings (`reference/20x/a/related.md:21`, `:481`, `:792`).

## 7. The Certification Package

> **FRC-CSO-PKG** (MUST, Providers, A–D, both types): "Providers seeking a Certification MUST supply a complete FedRAMP Certification Package to FedRAMP for initial certification; the FedRAMP Certification Package MUST include at least the following information:" (`reference/fedramp-certification.md:80`)

| Package element (FRC-CSO-PKG) | Points to | What that rule requires |
|---|---|---|
| "Information about the Cloud Service Offering following CPO-CSO-OVR" | CPO-CSO-OVR (MUST; human-readable **and** JSON) | CPO-CSO-MTD metadata (accountable official, version, date/time, source of update); CDS-CSO-PUB; CDS-CSO-SVC; CDS-CSO-IRP; MAS-CSO-IIR; MAS-CSO-FLO; MAS-CSO-TPR; CMU-CSO-CMD; IVV-CSO-ICP. Rules that do not apply to the class or type are not required (CPO-CSO-OVR note) |
| "Implementation, Validation, and Assessment information for each relevant FedRAMP requirement/control/ksi as defined in SDR-CSO-FRR" | SDR-CSO-FRR (MUST; human-readable **and** JSON) | For each applicable rule: explanation (or reason and risk for not following it); verification; validation; independent verification; independent validation; responses to assessor comments; rule-specific artifacts. Plus SDR-CSO-MTD. 20x adds SDR-CSX-KSI (per-KSI summaries). Rev5 adds SDR-CSF-CTF (per-control ODPs, status, mechanisms/inheritance, V&V, independent V&V, artifacts) |
| "A real or example Ongoing Certification Report following CCM-OCR-AVL" | CCM-OCR-AVL (MUST; every 3 months; human-readable, with a JSON schema) | High-level summaries, "(if applicable)", of: changes to Certification Data; planned changes for at least the next 3 months; accepted vulnerabilities; transformative changes; updated recommendations; all agencies directly using the product; FedRAMP Reportable Incidents or an attestation of none; lessons learned if such incidents occurred. The 2026-09-13 change added "(if applicable)" to the whole list because some items depend on Type or Class. If no report exists yet, a sample report with all required information MUST be provided (rule artifacts) |

Related package obligations:

- **FRC-CSO-JSN** (MUST): JSON documents valid against the schema whenever a rule contains a FedRAMP JSON schema, "UNLESS otherwise specified in the rule". Since 2026-10-05 it adds that "public JSON data MUST be supplied in a manner compatible with modern web frameworks", and lists CORS for other domains and headers that set `Content-Type` to `application/json` and `X-Content-Type-Options: nosniff`. The schema for FRC-CSO-PKG is `fedramp-certification-package-overview-schema-2026-06-24.json`.
- **FRC-CSO-MRA** (MUST): the provider stays responsible and accountable for accuracy and completeness, "especially when they engage a third party (such as an independent assessor, advisory service, or external tools) to supply information on their behalf".
- **CPO-CSO-OSA:** the assessor-supplied overall summary is MUST for B–D and MAY for A.
- **FedRAMP Certification Report (FRD-FCR):** FedRAMP produces it, and offerings "must include these reports in their FedRAMP Certification Package" (`definitions.md:464`). CDS-CSO-FRC (MUST; subset applicability Classes B–D) requires including them with Certification Data without inappropriate modification and making them available within 2 weeks of receipt.
- **Freshness at application:** verified and validated within the previous 7 days (FRC-APP-FCP).
- **Maintenance cadence** by class: CPO-CSX-CPM (20x) and CPO-CSF-CPM (Rev5), shown in §5.
- **The package is living data.** It is shared through a trust center, portal, files or APIs, not as a static folder (`agencies/use/packages/20x.md:13-15`). Depending on the Certification Class, a 20x package may include a CPO, SDR, KSIs, a Secure Configuration Guide and ongoing certification data (`agencies/use/packages/20x.md:19-29`). For Rev5, they should also expect control documentation and independent assessment materials (`agencies/use/packages/rev5.md:27-39`).

## 8. Applying for certification

**Rules that apply to every applicant** (FRC-APP subset: Providers; both types; both paths; Classes A–D):

| Step | Rule | Requirement (verbatim core) |
|---|---|---|
| 1 | FRC-CSO-FCP | Identify the target Profile and apply all relevant Practices |
| 2 | FRC-APP-MLF (MUST) | "Providers MUST be listed in the FedRAMP Marketplace before applying". This includes MKT-CSO-MLR (address CDS-CSO-PUB), MKT-CSO-PML (listing request form; "does not accept applications ... via email"), MKT-IIP-AGU (direct or indirect agency use case) and MKT-IIP-DCP (progress updated at least quarterly) |
| 3 | FRC-APP-FCP (MUST) | "fresh initial FedRAMP Certification Package ... verified and validated by the provider within the previous 7 days" |
| 4 | FRC-APP-FIA (A: MAY; B/C/D: MUST) | "fresh initial FedRAMP independent assessment that was completed by a FedRAMP Recognized independent assessment service within the previous 3 months" |
| 4a | FRC-APP-USA (MAY) | A stale assessment may be refreshed through a Recognized assessor's review of changes instead of a full reassessment, "UNLESS the stale assessment is more than 9 months old" |
| 5 | FRC-APP-AFC (MUST) | "complete the FedRAMP Certification Application Form in full to request an initial assessment by FedRAMP" (form: "[For CSPs] FedRAMP Certification Application Form") |
| — | FRC-APP-NTP (MUST NOT) | "Providers MUST NOT use a third party to apply for a FedRAMP Certification on their behalf; this includes independent assessment services." Notes: this was previously allowed for assessors and caused confusion about accountability. Third parties "may ... help them prepare their application and assessment materials" |

**With an agency sponsor.** This applies only to Rev5 Agency, Classes B–D.

> **FRC-APS-ATO** (MUST): "Providers seeking a FedRAMP Rev5 Agency Certification MUST have completed the Authorization to Operate (ATO) process with their agency sponsor for the cloud service offering, concluding with a formal signed ATO letter that the agency has sent over official government channels to FedRAMP." (`providers/rev5/rules/fedramp-certification.md:337`)

- FedRAMP still requires rules-compliant materials even when the sponsor requests a legacy SAP/SAR or static evidence (`assessors/updating/changes.md:28-35`).
- Agencies starting a sponsorship use the legacy documentation reference (`agencies/sponsoring/initial.md:26`).

**Without a sponsor.**

- 20x "do[es] not require an active agency contract or sponsor" (`providers/start/type.md:30-31`).
- Rev5 without a sponsor is possible only through the Lost Sponsor/Ready Conversion pipeline (§4).

**FedRAMP review** (`providers/implement/get-certified.md`):

- **Target timing.** FedRAMP aims for an initial decision within 30 days. It offers no SLA (`:47-52`), and the clock stops while FedRAMP waits on the provider (`:72-78`).
- **Review steps** (`:57-70`):
  1. Completeness scan.
  2. A Review Team is assigned and requests access to the trust center.
  3. The team reviews the CPO.
  4. For 20x, a likely "Deep Dive" on the CPO and SDR.
  5. Early rejection or change requests if there are serious problems.
  6. Final assessment, then a certification notice.
- **No special handling.** FedRAMP "cannot provide guidance or special considerations", including prioritized or delayed reviews and exemptions (`:80-90`).
- **Assessor's role on the Program path.** FedRAMP expects the assessor to take part in FedRAMP's assessment and explain its process and findings (`assessors/updating/changes.md:57-59`).

**Relevance for advisors.** FRC-APP-NTP bars the advisor from submitting the application. FRC-CSO-MRA keeps accuracy accountability with the provider for anything the advisor drafts. FedRAMP expects providers to use advisors or other third parties to make listing requests complete before submission (`providers/implement/marketplace/index.md:47-51`).

## 9. Existing Rev5, legacy authorizations and FedRAMP Ready

| Date | What happens | Source |
|---|---|---|
| 2026-07-04 | CR26 in effect. New 20x applications MUST follow CR26 | `providers/updating/deadlines/index.md:28-29` |
| 2026-07-28 | "FedRAMP Ready goes Legacy". No Ready submissions accepted; seek 20x Class A instead | `timeline.md:23` |
| 2026-08-03 | 20x Class A pipeline opens | `timeline.md:24` |
| 2026-08-10 | Rev5 Program Lost Sponsor/Ready Conversion pipeline opens (B/C) | `timeline.md:25`; `providers/start/path.md:77` |
| 2026-08-31 | 20x Class B and C pipeline opens | `timeline.md:26` |
| 2026-11-17 | FedRAMP Ready conversion deadline (or annual assessment expiry, if later) | FRC-CSF-RDY |
| 2027-01-01 | New Rev5 applications MUST follow CR26. Active 20x offerings MUST follow CR26 or face corrective action | `providers/updating/deadlines/index.md:30-31` |
| 2027-02-19 | CR26 grace period ends for the Lost Sponsor/Ready Conversion pipeline | `providers/start/path.md:78` |
| 2027-06-11 | No new Rev5 applications (Agency or Program) | `providers/updating/changes.md:38`; `agencies/sponsoring/index.md:18` |
| 2027-12-31 | Legacy FedRAMP Ready status "entirely removed" | FRC-CSF-RDY |
| 2028-02-01 | All CR26 grace periods expire. Non-conforming offerings lose certification | `providers/updating/deadlines/index.md:33` |
| 2028-12-31 | Existing Rev5 Certifications remain active "until at least" this date, "unless FedRAMP is otherwise directed". CR26 Practices expire no later than this date | `providers/updating/changes.md:40-42`; `providers/updating/deadlines/index.md:62` |

> **FRC-CSF-RDY** (MUST; Rev5-specific subset): "Providers with FedRAMP Rev5 Ready status MUST convert to a FedRAMP Certification by whichever of the following dates is later: the expiration of their annual assessment or November 17, 2026 (the legacy FedRAMP Ready status will be entirely removed on December 31, 2027)." Notes: "The simplest conversion in most cases would be to a FedRAMP 20x Class A Certification." Services that do not convert or do not meet conversion criteria "will be renamed Legacy FedRAMP Ready and otherwise retired from FedRAMP Ready." (`providers/rev5/rules/fedramp-certification.md:1471`)

**Existing Rev5 Certifications.**

- These providers must adopt CR26 or "will lose their FedRAMP Certification" (`providers/updating/index.md:20`).
- They should "begin planning now to transition to FedRAMP 20x as quickly as possible" (`providers/updating/changes.md:41-42`).
- The mandatory Rev5 changes include (`providers/updating/changes.md:52-71`):
  - Ongoing Certification methodology.
  - A JSON package.
  - Provider-defined organizational parameters.
  - Documented FIPS-140 use.
  - Expanded vulnerability detection and response.
  - Elimination of POA&Ms.
- Losing certification under the grace deadline means revocation with public notice. The provider can regain it by following the rules (`providers/updating/deadlines/index.md:48-57`).

**Legacy authorization mapping.** The 2026 corpus does not say which Certification Class an existing Rev5 authorization holds (see §11).

## 10. Decision table

| Provider situation | Fits | Why (cited) |
|---|---|---|
| Commercial SaaS on FedRAMP Certified IaaS/PaaS, SOC 2 Type II within 12 months, no agency contract yet | 20x · Program · Class A | 20x is for services on FedRAMP Certified infrastructure, no sponsor needed (`providers/start/type.md:28-31`). Class A is designed for SOC 2 Type II products (`providers/start/class.md:38-41`; FRC-CLA-ASF) |
| Same, but no SOC 2 Type II, GovRAMP or FedRAMP history in the last 12 months | Not eligible for Class A. 20x · Program · Class B | FRC-CLA-ASF is a MUST. Class B needs a fresh assessment (FRC-APP-FIA). "With FedRAMP 20x, you should be able to qualify for a FedRAMP Class B Certification within a few months" (`providers/implement/marketplace/index.md:44-45`) |
| GovRAMP (any level) or FedRAMP Rev5/Ready result within 12 months, cloud-native | 20x · Program · Class A | FRC-CLA-ASF lists both. For Ready or GovRAMP, supply the RAR, SAP and other required materials per FRC-CLA-EAM (EAM names no materials for a full Rev5 certification; see §11) |
| An agency contract requires a specific class (B or C), service can run on FedRAMP Certified infrastructure | 20x · Program at the lowest class that meets the requirement | `providers/start/class.md:43-47`, `:56-64`; `providers/start/index.md:36` |
| Agency needs Class D; provider early in the process | 20x · Program · Class C now, then 20x Class D when available (2027) | `agencies/sponsoring/index.md:58`; `providers/start/type.md:37-42` |
| Agency urgently needs Class D; provider close to final assessment with a sponsor | Rev5 · Agency · Class D, submitted before 2027-06-11 | `agencies/sponsoring/index.md:54-56`; `providers/start/path.md:53`; FRC-APS-ATO |
| Provider runs its own infrastructure (not on FedRAMP Certified platforms) | Rev5 · usually Agency · B/C/D, submitted before 2027-06-11 | `providers/start/type.md:33-35`; `providers/start/index.md:36`; `providers/rev5/index.md:14` |
| Rev5 sponsorship already well advanced | Finish Rev5 · Agency | `agencies/sponsoring/index.md:22-26`; `providers/start/path.md:32` |
| Lost sponsor between Jan 2025 and Mar 2026 (In Process, or SAP/SAR under an informal agreement) | Rev5 · Program · B or C (Lost Sponsor pipeline, eligibility confirmed first) | `providers/start/path.md:73-97` |
| FedRAMP Ready achieved, or RAR completed, between Jan 2025 and Mar 2026 | Ready Conversion pipeline (Rev5 · Program · B/C) **or** 20x · Program · Class A ("simplest") | `providers/start/path.md:87-89`; FRC-CSF-RDY note; `timeline.md:23` |
| FedRAMP Ready outside that window | Convert by the FRC-CSF-RDY deadline. 20x · Program · Class A works if the Ready result is within 12 months (FRC-CLA-ASF). Services that do not convert or do not meet conversion criteria are renamed Legacy FedRAMP Ready (FRC-CSF-RDY note) | FRC-CLA-ASF; FRC-CSF-RDY |
| Already Rev5 Certified | Keep it, adopt CR26 by the Rev5 maintain dates, and plan the move to 20x. Do not also seek 20x Program if the Rev5 certification is a Program Certification | `providers/updating/changes.md:40-42`; FRC-CSO-POP |
| Holds 20x Class A and wants Rev5 B/C/D | Apply for a new certification via Rev5 · Agency (sponsor and signed ATO letter required), submitted before 2027-06-11 | `providers/start/path.md:35`; FRC-CCL-UCC; FRC-APS-ATO; `agencies/sponsoring/index.md:18` |
| Holds Rev5 Agency and wants 20x Program too | Permitted but "strongly discouraged" | FRC-CSO-POP note |
| Service used only by private companies for other compliance (for example, CMMC), with no direct or indirect agency use | Not eligible for a Marketplace listing, so it cannot apply | MKT-IIP-AGU note; FRC-APP-MLF |

## 11. Gaps and internal inconsistencies

1. **20x Class D.** The rule text and JSON applicability include it. The narrative says it is not available until 2027, and no `reference/20x/d/` exists (§5).
2. **No class-change rule for 20x.** FRC-CCL applies only to Rev5 Agency, Classes B–D (`changelog.md:114`). Yet its notes describe moves from Class A, and FedRAMP recommends starting at A and upgrading (`providers/start/class.md:38-41`). The corpus has no rule for moving from 20x A to 20x B or C.
3. **FRC-CLA-MFR vs FRC-CSO-POP.** The MFR note contemplates a later "Rev 5 Program Certification path", which sits uneasily with FRC-CSO-POP (one Program type per offering). It also conflicts with the Rev5 Program pipeline closing on 2027-06-11 (`providers/start/path.md:58-59`), and `providers/start/path.md:35` names the Agency path for that move.
4. **Resolved 2026-10-31: Rev5 rule in the Class A recommendations.** FRC-CLA-RFR recommended CPO-CSF-CPM (Rev5 maintenance) after that rule's Class A variant had been removed. Release 2026.11.02.01 took it off the list (`changelog.md:27`).
5. **Class A reaches some rules only indirectly.** These rules have their own subset applicability set to Classes B–D, yet Class A must or may follow them through FRC-CSO-PKG, FRC-CLA-MFR or FRC-CLA-OFR (`rules.py rule <ID>`):
   - Required: CPO-CSO-OVR, SDR-CSO-FRR, and every non-FRC, non-KSI rule named in FRC-CLA-MFR (MAS-CSO-IIR, CDS-CSO-PUB, CDS-CSO-UTC, CDS-UTC-AAD, AFC-CSO-INB/RCV/CRA, IEC-CSO-EFR/FIR, VDR-CSO-DET, CCM-OCR-AVL, CCM-OCR-NRD, IVV-CSX-AIA, SDR-CSX-KSI).
   - Optional: FRC-CLA-OFR items such as CCM-QTR-MTG, CDS-CSO-PSM, CMU-CSO-UVM, IVV-CSO-FIA and SDR-CSX-KMT.
   - Some of these rules even carry Class A wording. Follow MFR and PKG.
6. **Generated 20x pages show an Agency path.** They display "Path: Program, Agency" for the CSO and APP subsets (`reference/20x/b/fedramp-certification.md:40`, `:178`). This contradicts FRD-CPH and `providers/start/path.md:41-44`; it is a generator artifact.
7. **FRC-CLA-EAM gaps.** It lists materials for SOC 2 Type II, FedRAMP Ready and GovRAMP, but none for a full FedRAMP Rev5 certification, which FRC-CLA-ASF accepts.
8. **FRC-CSF-RDY placement and wording.**
   - It sits in the Rev5 subset (Rev5 obtain date 2027-01-01) but sets a 2026-11-17 deadline and recommends 20x Class A.
   - "Conversion criteria" is not defined.
9. **Stale or broken references.**
   - `providers/implement/get-certified.md:38` cites "IFP-APP-AFC", which does not exist (`rules.py rule IFP-APP-AFC` → not found). The actual rule is FRC-APP-AFC.
   - `providers/start/path.md:75` cites NTC-0008, which is not in the corpus. It is bundled as a secondary source at `corpus/secondary/notices/NTC-0008.md`.
   - `providers/start/path.md:58` says "Two ... pipelines", but `:73` describes one combined pipeline (`changelog.md:145-146`).
10. **No mapping of existing authorizations to classes.** The corpus does not state which Class existing Rev5 authorizations or re-designated JAB P-ATOs hold. It only mentions, for example, "self-managed Rev5 Class D repositories" (`agencies/use/packages/index.md:41`) and the M-24-15 re-designation (`authority/m-24-15/process.md:275-277`).
11. **Class A lifetime is never stated.** The only signals are AGU-USE-CLA (Agencies, SHOULD NOT beyond 12 months), MKT-IIP-DLA and "permanent Certification Class" (`providers/implement/index.md:52`).
12. **Class A adequacy is described two ways.** Compare `providers/start/class.md:101` ("some Low, Moderate, or High") with `agencies/use/classes.md:56` (pilots and negligible risk).
13. **Self-hosted providers after June 11, 2027.** The corpus gives no new-certification path for providers that run their own infrastructure once Rev5 closes (`providers/start/type.md:29-30`, `:33-35`).
14. **Resolved 2026-11-02: typo in FRC-CCL-DCC.** The note said "with providing advance notification". It now says "please DO NOT downgrade Certification Class without providing advance notification to all necessary parties!" (`providers/rev5/rules/fedramp-certification.md:421`).
15. **AGENTS.md points to files that do not exist.** It references `certification.md` and `shared-responsibilities.md` (`AGENTS.md:66`) and `assessors/20x/rules/` and `assessors/rev5/rules/` (`AGENTS.md:82-83`). None exist in this snapshot; only `assessors/rules/` does. Use the files below instead.

## Where to look

| Question | File(s) | Command |
|---|---|---|
| Full FRC rule text (all subsets) | `reference/fedramp-certification.md`; provider views `providers/20x/rules/fedramp-certification.md`, `providers/rev5/rules/fedramp-certification.md` | `rules.py family FRC` |
| One rule's exact wording, force, applicability, dates | rendered locations printed by the tool | `rules.py rule FRC-CSO-POP FRC-APP-FIA` |
| Type, path or class definitions | `definitions.md:201-322`, `:453-485` | `rules.py define "Certification Profile"` |
| Which type to choose | `providers/start/type.md` | `rules.py define "Certification Type"`; `rules.py family FRC` |
| Which path; Rev5 Program pipelines | `providers/start/path.md`; `timeline.md` | `rules.py rule FRC-APS-ATO` |
| Which class; class vs impact level | `providers/start/class.md`; `agencies/use/classes.md` | `rules.py search "Class D" --brief` |
| Class-specific rule sets | `reference/20x/{a,b,c}/`, `reference/rev5/{b,c,d}/`, `reference/20x/a/related.md` | `rules.py rule FRC-CLA-MFR FRC-CLA-RFR FRC-CLA-OFR`. Caution: `search --class X` also keeps rules whose subset record has no class list, so it over-includes |
| Class A entry requirements | `providers/20x/rules/fedramp-certification.md:173-373`; `reference/20x/a/key-security-indicators.md` | `rules.py rule FRC-CLA-ASF FRC-CLA-EAM FRC-CLA-MFR` |
| Package contents | `reference/certification-package-overview.md`; `reference/security-decision-record.md`; `agencies/use/packages/{20x,rev5}.md` | `rules.py rule FRC-CSO-PKG CPO-CSO-OVR SDR-CSO-FRR CCM-OCR-AVL` |
| How to apply; review process | `providers/implement/index.md`; `providers/implement/get-certified.md`; `providers/implement/marketplace/index.md` | `rules.py rule FRC-APP-MLF FRC-APP-AFC FRC-APP-NTP` |
| Sponsorship (agency side) | `agencies/sponsoring/index.md`, `initial.md`, `ongoing.md` | `rules.py party Agencies` |
| Changing class | `providers/rev5/rules/fedramp-certification.md:354-445` | `rules.py rule FRC-CCL-UCC FRC-CCL-DCC FRC-CCL-DNP` |
| FedRAMP Ready and legacy deadlines | `timeline.md`; `providers/updating/changes.md`; `providers/updating/deadlines/index.md` | `rules.py rule FRC-CSF-RDY` |
| FRC effective dates | `providers/updating/deadlines/{20x,rev5}.md` | `rules.py dates --family FRC` |
| Terminology history (JAB, Program/Agency authorization) | `providers/updating/changes.md:15-34`; `authority/m-24-15/process.md:91-153` | `rules.py define "FedRAMP Certified"` |
| What changed recently in FRC | `changelog.md` | `rules.py changed --since 2026-06-24` |
