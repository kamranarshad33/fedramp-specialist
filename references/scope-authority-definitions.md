# FedRAMP Scope, Legal Authority, Rule-Reading and Key Definitions

_Verified against rules CR26.v33 and the 2026-11-03 markdown snapshot._

Paths are relative to `corpus/2026-markdown/`. Rule IDs resolve with `python3 scripts/rules.py rule <ID>`.
"Inference:" marks our reasoning, not corpus text.

## Answer first

- **Where the law comes from.** Congress created FedRAMP on December 23, 2022, in Section 5921 of Public Law 117-263 (the FY2023 NDAA). That section added 44 U.S.C. §§ 3607–3616 (`authority/law/index.md:15-16`). The law **sunsets**: those sections are struck "5 years after the date of enactment" (`authority/law/index.md:87-99`). Inference: that is December 23, 2027. The corpus never states the date.
- **The pre-2024 program no longer exists.** OMB M-24-15 (July 25, 2024) "formally rescinded and replaced FedRAMP in its entirety" (`authority/law/index.md:18`; `authority/m-24-15/index.md:15-17`). The 2011 memo is historical only, and the corpus says "No aspect of this memo is applicable" (`authority/rescinded-2011-fedramp-memo.md:16-21`).
- **What is in scope.** FedRAMP covers cloud products and services that "create, collect, process, store, or maintain Federal information on behalf of a Federal agency" and are not excluded (`scope.md:39-42`). It covers unclassified, non-national-security systems only (`authority/m-24-15/scope.md:73-76`).
- **Only the agency decides scope,** and it decides per use case, not per product (`scope.md:29-33`, `scope.md:74-79`). FedRAMP will not list or certify an out-of-scope offering (`MKT-FRP-SOF`, MUST NOT). A provider MUST demonstrate a direct-use or indirect-use case (`MKT-IIP-AGU`); the narrative calls these "government-wide" use cases (`providers/index.md:19-23`). Services used to meet other compliance requirements such as CMMC, without also meeting one of those use cases, are out of scope (`MKT-IIP-AGU` note; `providers/index.md:25-30`).
- **The presumption of adequacy is statutory.** An agency must presume a FedRAMP package is adequate (`authority/law/agencies.md:47`). Agencies MUST NOT require information or materials beyond FedRAMP's, or require a specific Certification Type or Path, UNLESS the head of the agency or an authorized delegate determines there is a demonstrable need and notifies FedRAMP (`AGU-AGC-NAR`, `AGU-AGC-TPP`, both MUST NOT, classes A–D, both tracks). Seeking clarification or asking general questions is not restricted (`AGU-AGC-NAR`).
- **Force words are defined terms.** Since 2026-09-13 they are FRD-MST, FRD-MNT, FRD-SHD, FRD-SNT and FRD-MAY (`changelog.md:120-124`). They carry that meaning only when written in all capitals (`definitions.md:860`).
  - A SHOULD still has to be addressed in your security documentation (`definitions.md:1264`).
  - Failing a MUST "is a vulnerability likely requiring corrective action and/or the denial of initial or ongoing FedRAMP Certification" (`definitions.md:898`).
- **Defined terms override common usage.** A defined term "must be followed precisely, even if the term is commonly used differently elsewhere" (`definitions.md:17`). For example, "authorized" is an alias of FedRAMP Certified (`FRD-FCT` alts), and "Federal Customer Data" excludes provider telemetry and metadata (`FRD-FCD`).
- **Class A is excluded more often than `rules.md` suggests.** `rules.md:63` says class applicability "is universal by default". In the CR26.v33 JSON, however, 23 of the 45 ruleset-level subsets (29 of 54 counting the 20x- and Rev5-specific subsets) list classes B, C and D only, and 23 rules add or drop a class with their own flag. FedRAMP's 20x Class A provider profile holds 71 of the 243 rules (`rules.py profile 20x A`). `rules.py search . --class A` matches 122, because it also counts 19 agency rules, 10 FedRAMP rules and 22 rules from the assessor, advisor and recognition subsets, which list no class. Check the class for every rule.
- **FedRAMP gives information, not advice.** It will not meet with individual companies, give advice, or mediate provider–assessor–advisor disputes (`support.md:189-203`). If a different party asks for help on behalf of a specific provider, FedRAMP will "typically" advise that party to tell the provider to contact FedRAMP directly (`support.md:142-146`). Everything sent to FedRAMP is a federal record (`support.md:148-152`).
- **Machine-readable data is the authority.** The source of truth is the machine-readable data: the rules JSON for rules and the markdown repository for narrative (`sources.md:16-25`, `rules.md:32-35`). The rendered website is for humans (`rules.md:27-30`). In `support.md:45-46`, FedRAMP says: "If it is not written down in these rules or on fedramp.gov then it is not real".

## Contents

1. Statutory basis: FedRAMP Authorization Act
2. OMB M-24-15: key directives
3. Scope of FedRAMP
4. How to read the rules
5. Old model to 2026 model
6. The 30 definitions that matter most
7. Support channels and what FedRAMP won't do
8. Inconsistencies to handle carefully
9. Where to look

---

## 1. Statutory basis: FedRAMP Authorization Act

**Enactment.** "SEC. 5921. FEDRAMP AUTHORIZATION ACT" (`authority/law/index.md:27`) amended Chapter 36 of Title 44 (`authority/law/index.md:35-36`). The corpus text was "modified slightly for readability" with "no material content or words" changed (`authority/law/index.md:22-23`).

**Who the law means.**
- **"Administrator"** means the GSA Administrator. The Administrator's authority under §§ 3607–3616 is delegated to the **FedRAMP Director** (`authority/law/definitions.md:15`, `:36`).
- **"Director"** means the **OMB Director**, not the FedRAMP Director. That authority is delegated to the **Federal CIO** (`authority/law/definitions.md:17-20`).
- **"Secretary"** means the Secretary of Homeland Security (`authority/law/definitions.md:89`).

| Section heading (exact) | What it establishes | Where |
|---|---|---|
| Sec. 3607. Definitions | Definitions in §§ 3502 and 3552 apply (`:26`). ATO and "Federal information" take their meaning from Circular A-130 (`:45`). "Cloud computing" takes its meaning from SP 800-145 (`:50`). A "cloud service provider" is "an entity offering cloud computing products or services to agencies" (`:55`). A **"FedRAMP authorization"** is "a certification" that a product completed a FedRAMP authorization process or received a FedRAMP provisional ATO (`:65-70`). "FedRAMP authorization package" is defined at `:76`. An **"independent assessment service"** is "a third-party organization accredited by the Administrator" (`:85`). | `authority/law/definitions.md:22` |
| Sec. 3608. Federal Risk and Authorization Management Program | Establishes FedRAMP inside GSA as a "Government-wide program" for cloud products and services "that process unclassified information used by agencies" (`:15`). "Agency" follows the § 3502(1) definition (`:19-28`). | `authority/law/gsa.md:13` |
| Sec. 3609. Roles and responsibilities of the General Services Administration | Lists 13 "shall" duties (`:35-67`). They include a reuse process, eligibility criteria, templates and technical assistance, boundary guidance, granting authorizations "consistent with the guidance and direction of the FedRAMP Board", a public comment process (`:47`), a continuous monitoring framework, a secure package repository (`:51`), status updates to applicants, and cost and foreign-interest review. Other duties: a public website as "the authoritative repository" (`:73`), prioritization criteria (`:77`), automation of assessments within 1 year (`:83-87`, footnote Dec 23, 2023 at `:93`), and annual time and quality metrics (`:91`). | `authority/law/gsa.md:31` |
| Sec. 3610. FedRAMP Board | The Board gives input and recommendations to the Administrator (`:17`). It has at most 7 members, drawn from DoD, DHS, GSA and other agencies (`:21-29`), who need technical expertise (`:33-43`). Duties (`:47-57`) include setting "requirements and guidelines for security authorizations" and overseeing agency determinations under § 3613(b). It may set a demand-based prioritization process with the CIO Council (`:61`). | `authority/law/board.md:13` |
| Sec. 3611. Independent assessment | The Administrator "may determine" whether FedRAMP may use an independent assessment service "to analyze, validate, and attest" (`:15`). | `authority/law/assessment.md:13` |
| Sec. 3612. Declaration of foreign interests | Assessment services must disclose foreign interest, influence or control every year (`:21`). They must update within **48 hours** of a change in foreign ownership or control (`:25`). The Administrator may require certification of accuracy (`:29`). | `authority/law/assessment.md:17` |
| Sec. 3613. Roles and responsibilities of agencies | Agencies must promote FedRAMP-meeting services, check the secure mechanism first, reuse existing packages "to the extent practicable", and supply data to OMB (`:21-29`). **Attestation (b):** if a package is "wholly or substantially deficient", the agency documents why (`:33`). Agencies must submit ATO letters to the Administrator (`:37`) and submit their cloud policies within 180 days of OMB guidance (`:41`). **Presumption of Adequacy (e):** packages "shall be presumed adequate" (`:47`). This does not change FISMA duties or an agency head's power to find a "demonstrable need" (`:51-56`). | `authority/law/agencies.md:17` |
| Sec. 3614. Roles and responsibilities of the Office of Management and Budget | OMB issues guidance on scope, on agencies' obligation to obtain FedRAMP authorization for in-scope services "as a Federal information system", and on additional duties for FedRAMP and the Board. OMB also reviews packages periodically, oversees effectiveness and promotes consistency (`:19-37`). M-24-15 is this guidance (`:15`). | `authority/law/omb.md:17` |
| Sec. 3615. Reports to Congress; GAO report | OMB reports to Congress every year (`:17-41`). The report covers authorization counts and timing, automation progress, and data-security measures such as geolocation, foreign supply chain, foreign ownership and encryption. GAO had a one-time report due within 180 days (`:45-53`): GAO-24-106591, released January 18, 2024 (`:55-59`). | `authority/law/reports.md:13` |
| Sec. 3616. Federal Secure Cloud Advisory Committee | The FSCAC has at most 15 members (`:51`). They include at least 1 independent assessment service representative and at least 5 cloud businesses, of which at least 2 are small businesses (`:62-64`). It meets at least 3 times a year (`:88`) and reports every year (`:128`). Its purposes include reuse, lower burden and cost, and more small-business authorizations (`:26-40`). | `authority/law/fscac.md:13` |

**Rule of construction.** Nothing in the Act alters OMB's or DHS's authorities under 44 U.S.C. chapter 35, subchapter II (FISMA) (`authority/law/index.md:101-106`).

## 2. OMB M-24-15: key directives

M-24-15 is titled "Modernizing the Federal Risk and Authorization Management Program (FedRAMP)" and dated July 25, 2024 (`authority/m-24-15/index.md:25`). It rescinds the December 8, 2011 memo (`authority/m-24-15/rescissions.md:13`). Questions about it go to OMB OFCIO at ofcio@omb.eop.gov (`authority/m-24-15/assistance.md:13`).

| Section | Key directives as the corpus presents them | Where |
|---|---|---|
| I. Background | FedRAMP's "primary purpose: to assist agencies in selecting and adopting cloud solutions". FedRAMP "must be an expert program" that validates CSP claims (`:61-67`). | `authority/m-24-15/background.md:11` |
| II. Vision | Increase secure adoption through a standardized, reusable approach (`:13-22`). The Marketplace "must scale dramatically" (`:28-31`). Four goals (`:37-79`): an expert risk-based program, more authorization paths, automation, and shared commercial infrastructure. FedRAMP "should not incentivize or require" separate federal offerings (`:72-74`). Structure: a PMO led by the FedRAMP Director, plus the OMB-appointed Board (`:83-93`). | `authority/m-24-15/vision.md:11` |
| III. Scope | Agencies "must obtain and maintain a FedRAMP authorization" for in-scope products (`:17-18`). FedRAMP does not cover every internet service (`:22-23`). The scope definition and six exclusions are at `:27-56`. FedRAMP publishes the interpretive guidelines, now in `scope.md` (`:60-69`). | `authority/m-24-15/scope.md:13` |
| IV. Authorization Process | A CSO counts as authorized when the PMO confirms it and approves it for the Marketplace. Authorization "is not an endorsement" (`:18-28`). **Presumption** applies at or below the FIPS 199 level (`:37-43`) while the authorization is "actively maintained" (`:45-47`). It is overcome by "demonstrable need" or a "wholly or substantially deficient" package. The agency then documents its reasons and informs the PMO, and the FedRAMP Director decides whether more FedRAMP work is warranted (`:52-67`). Out-of-scope products need no FedRAMP authorization (`:73-74`). **Paths:** Agency (single or joint, `:97-119`), Program (signed by the FedRAMP Director for services with no sponsor but expected multi-agency use, `:121-133`), and Other paths approved by the Board (`:135-140`). The Board "is not expected to participate in the approval of individual authorization packages" (`:172-174`). Red-team assessments are possible (`:163-165`). Agencies may require FedRAMP as a contract-award condition only if there are enough vendors for effective competition or a legal competition exception applies (`:202-205`). FedRAMP "will provide procedures" for a **temporary authorization** that may run "not to exceed twelve months" (`:218-230`). **JAB P-ATOs** are "re-designated as determined by the FedRAMP PMO" (`:270-277`). | `authority/m-24-15/process.md:14` |
| V. Automation and Efficiency | All artifacts should arrive as machine-readable data via APIs (`:17-22`). PDF and Word do not count as machine-readable (`:92-97`). There is an AI pilot (`:24-29`). OSCAL "or any succeeding protocol" (`:33-40`); agencies "must use OSCAL until" NIST names a successor (`:100-102`). Service inventories are required (`:48-55`). FedRAMP will set criteria for accepting external frameworks, aimed at FIPS 199 low, and "all cloud services must meet the FedRAMP continuous monitoring requirements" (`:57-74`). Authorizations based on external frameworks "shall also be presumed adequate" (`:86-88`). | `authority/m-24-15/automation.md:13` |
| VI. Continuous Monitoring | Oversight should move to the CSP's change process rather than approving individual changes (`:34-39`). Avoid government-only instances (`:44-47`). The PMO provides a standard monitoring level (`:58-68`). **Special reviews** are Board-approved with an expedited deadline (`:72-83`). **Emergency directives:** unresolved concerns "may be noted to potential agency customers on the FedRAMP Marketplace", and the PMO keeps CISA BOD/ED procedures (`:87-94`). CISA collaboration is at `:98-102`. | `authority/m-24-15/monitoring.md:13` |
| VII. Roles and Responsibilities | GSA has 18 duties, including granting authorizations and program authorizations and setting criteria for external frameworks (`:25-59`). The Board has up to 7 members, with at least GSA, DHS and DoD, and must reach final decisions even without unanimity (`:65-67`). Its 9 duties include forming joint authorization groups and approving external-framework criteria (`:71-87`). The **TAG** is a group of federal practitioners and "is not a governance body" (`:93-95`). **Agencies** have 10 duties (`:107-127`): send ATO letters, produce reuse-quality artifacts in machine-readable formats, use GRC tools that handle OSCAL (`:119`), report costs, put FedRAMP language in contracts, and "Regularly review continuous monitoring materials" (`:127`). NIST duties are at `:131-139`. | `authority/m-24-15/roles.md:15` |
| VIII. Industry Engagement | Engage industry through the FSCAC and other means (`:18-22`). The PMO serves as the "central point of contact" for government-wide data calls to CSPs (`:26`). | `authority/m-24-15/industry.md:14` |
| IX. Implementation | Agencies had 180 days (Jan 21, 2025) to issue aligned policy. Policies "should not assume that particular paths or sponsors ... are unacceptable" (`:18`, `:28`). GSA had deadlines to update continuous monitoring (Jan 21, 2025), plan the move away from government-specific cloud infrastructure (Jul 25, 2025), and accept machine-readable artifacts (Jan 25, 2026). Agency GRC and system-inventory tools must handle machine-readable artifacts using OSCAL "or any succeeding protocol as identified by FedRAMP" by Jul 25, 2026 (`:22-32`). | `authority/m-24-15/implementation.md:12` |

**How the 2026 rules implement M-24-15.** The AGU rules below apply to classes A–D, both tracks and both paths; the non-AGU rules carry their own applicability, noted in the row.

| M-24-15 / statute directive | 2026 rule (force) |
|---|---|
| Agency-wide policy aligned to M-24-15 (IX) | `AGU-AGC-AIP` (MUST) |
| Send ATO letter to FedRAMP (§ 3613(c); VII.d.1) | `AGU-AGC-NAA` (MUST), through the "Submit an ATO Letter" form |
| Presumption of adequacy / demonstrable need (§ 3613(e); IV.a) | `AGU-AGC-NAR` (MUST NOT require extra material unless the agency head or a delegate finds demonstrable need **and** notifies FedRAMP). `AGU-AGC-NAI` (MUST notify after requesting extra material). |
| No preferred paths or sponsors (IX) | `AGU-AGC-TPP` (MUST NOT require a specific Certification Type or Path, with the same demonstrable-need exception) |
| GRC tools produce and ingest machine-readable data (VII.d.6; IX) | `AGU-AGC-GRC` (MUST; "at least" OSCAL and JSON) |
| Regularly review continuous monitoring materials (VII.d.10) | `AGU-USE-ROR` (SHOULD, classes A–D) **and** `CCM-AGM-ROR` (MUST, classes B–D). See §8. |
| Scope (III) | `MKT-FRP-SOF` (FedRAMP MUST NOT list or certify out-of-scope offerings; classes A–D); `MKT-IIP-AGU` (Providers MUST show direct or indirect use; Initial Implementation Phase listing subset, which listed no class until CR26.v33 and now lists classes A–D) |
| Reuse external certifications (V) | `FRC-CLA-ASF` (20x, Program, Class A only: Rev5/FedRAMP Ready, SOC 2 Type II, or GovRAMP within the past 12 months) and `IVV-CSX-AIA` for Class A (MUST meet the alternative framework's expectations; since CR26.v33 the rule adds "a separate FedRAMP independent assessment is not necessary") |

Inference: the corpus maps no rule to M-24-15's 12-month temporary authorization (`process.md:218-230`). The closest parallel is `AGU-USE-CLA` (SHOULD NOT authorize Class A for more than 12 months unless the CSO is actively seeking Class B, C or D). Do not present the two as the same instrument.

## 3. Scope of FedRAMP

**Definition.** "The scope of FedRAMP is **cloud computing products and services** (such as IaaS, Platform-as-a-Service (PaaS), and SaaS) that create, collect, process, store, or maintain Federal information on behalf of a Federal agency, and that are **not otherwise specified as out of scope**" (`scope.md:39-42`). The scope is limited to unclassified, non-NSS systems (`authority/m-24-15/scope.md:73-76`). In-scope agency use must promote FedRAMP Certified services (`scope.md:17-19`).

**Who decides.**
- "Only a federal agency can determine if their use case for a cloud service falls within the scope of FedRAMP." Providers may use the guidance, but "the specific agency use case for adoption is what matters, not the service itself" (`scope.md:29-33`).
- A single service can be in or out of scope depending on the use case, which is why FedRAMP publishes no list of always-excluded services (`scope.md:74-79`).

**The six exclusion categories.** They apply "subject to exceptions made by the FedRAMP Director with the approval of OMB" (`scope.md:46-48`).

1. Single-agency information systems hosted on cloud infrastructure or platform that are not offered as a shared service or do not operate with a shared responsibility model (`scope.md:50-52`)
2. Social media and communications platforms used in line with agency social media policies (`scope.md:54-55`)
3. Search engines (`scope.md:57`)
4. Widely available services that provide commercially available information but "do not collect Federal information" (`scope.md:59-60`)
5. Ancillary services whose compromise poses "negligible risk", such as external measurement or ingesting only public data (`scope.md:62-65`)
6. Other categories the FedRAMP Board identifies, with the concurrence of the Federal CIO (`scope.md:67-68`)

**Agency use case indicators.** The agency "should review at least" these four (`scope.md:81-97`):

| # | Indicator |
|---|---|
| 1 | Does the planned use fall within agency responsibilities under 44 U.S.C. § 3506, i.e. will it handle sensitive federal information? (`scope.md:83-85`) |
| 2 | Does it require configuring and maintaining an agency-specific tenant or other centralized administration? (`scope.md:87-89`) |
| 3 | Will it integrate into enterprise security services such as IAM, SIEM, SSO or SASE? (`scope.md:91-93`) |
| 4 | Is it available to multiple agencies or third parties, and can other agencies reasonably be expected to use it? (`scope.md:95-97`) |

**Decision logic** (`scope.md:99-102`):
- All yes: in scope.
- All no: out of scope.
- Mixed: "it's complicated", and the agency should apply the category guidance.

**Quick reference** (`scope.md:106-112`, verbatim overviews condensed; the table covers five categories, not the Board-designated sixth):

| Exclusion category | Overview | Key tests / examples |
|---|---|---|
| Single Agency Systems | Systems operated by or for one agency where "no other agency will likely need to authorize" use (`:108`) | Tests: built and managed for one agency; other agencies use it only as normal internet users (`:126-132`). An ISV application installed in one IaaS/PaaS tenant is out of scope, but the host service is in scope (`:139-142`). In: USDA AMPS, because it is a shared responsibility model (`:146-158`). Out: Data.gov, which has no shared responsibility (`:160-169`). |
| Social Media & Communications | No collection of federal information "that is sensitive in the context of collection" (`:109`) | Out: public communications, and platform AI features "that do not respond on behalf of the agency" (`:186-188`). **In:** the *same* tools (Slack, Teams, Zoom, GitHub, SharePoint and others) when used for sensitive internal or cross-agency work (`:193-206`). |
| Search Engines | Public information where the search context "does not include sensitive federal information" (`:110`) | Out: public search and public AI chatbots with public or non-sensitive data (`:263-266`), and an AI coding assistant on public code (`:294-306`). **In:** an AI coding assistant on private, controlled code (`:270-281`), and internal data search (`:283-292`). |
| Information Providers | No collection, or only non-sensitive collection such as usernames and emails (`:111`) | Tests: may process non-sensitive data temporarily, with no expectation of retention (`:317-322`). Out: maps, public CAs and DNS resolvers, training platforms (`:326-340`), attack surface management with no privileged or internal access (`:403-418`), commercial trust centers from the agency's point of view (`:420-434`), and verify-and-discard APIs (`:436-445`). **In:** identity verification that stores PII (`:344-353`). |
| Negligible Risk Services | A breach would have "a negligible adverse effect" (`:112`) | Out: basic CAPTCHA, public analytics and uptime monitoring, unauthenticated scanning of public assets, and font libraries (`:462-467`). **In:** an APM service with agents or privileged access to internal systems (`:471-481`). |

**Provider-side eligibility.** Scope is decided per agency use, but a provider must still show a government-wide use case to be listed or certified:
- **Direct use** (integration into § 3506-scope federal systems with an agency ATO) or **indirect use** (as a third-party information resource inside a directly used CSO). Source: `MKT-IIP-AGU` (MUST); `providers/index.md:19-23`.
- **CMMC:** "FedRAMP does not support or provide 'equivalency.'" CMMC questions go to the Department of War (`providers/index.md:25-30`). Services that exist only for compliance regimes such as CMMC are out of scope (`MKT-IIP-AGU` note; `providers/20x/rules/marketplace-listing.md:127`).
- **Federal information systems:** commercial cloud services "are not usually federal information systems" (`providers/start/class.md:84-91`).

Inference for advisors: the scope screen belongs in the first client conversation. Ask for the agency use case in writing and run it against the four indicators. A product that fails every indicator for every plausible agency buyer has no FedRAMP path, whatever the product category.

## 4. How to read the rules

**Hierarchy.** Consolidated Rules contain **Rulesets** (by process or subject), which contain **Subsets** (by responsibility or task), which contain **Rules**, "individual guidelines or instructions that must be addressed" (`rules.md:20-23`). Common subsets:
- General Provider Responsibilities
- 20x-Specific and Rev5-Specific Provider Responsibilities
- General Independent Assessor Responsibilities, and their 20x and Rev5 variants

Other subsets are task-based (`rules.md:71-80`). The 17 rule families are listed in `references/rule-families.md`.

**Which source governs.**
- The website is "**only** intended as a human-readable reference". The JSON in the FedRAMP Rules repo "is the machine-readable source of truth" (`rules.md:27-35`).
- The JSON lacks the narrative, so use the markdown for context (`AGENTS.md:58`).
- Do not use `fedramp.gov/docs` or other secondary sources as authority (`AGENTS.md:27`).
- The 2026-11-03 markdown snapshot was built from rules 2026.11.02.01 (`rules.py info` prints the commit), so its rule pages still show text that CR26.v33 changed, such as the removed Class A rule lists. For rule text, the JSON governs.

**Anatomy of a rule** (`rules.md:92-103`): `[Responsible party] + [rule force] + [action or condition] + [when, where, or how]`.
- Linked words are FRD terms.
- Undefined words take their plain-language meaning (`rules.md:103`; `providers/implement/rules.md:21-23`).

**Identifiers.** Each rule ID has the form `SET-SUBSET-KEY`, for example `MAS-CSO-TPR`. Cite the ID together with its name, because names and keys repeat across sets (`rules.md:155-157`). Erratum: the `rules.md:167` example `VDR-RPT-VDT` does not exist. The rule is `VER-RPT-VDT` (Vulnerability Evaluation and Reporting).

**Applicability** (`rules.md:58-63`) is set by four things:
- **Type** (20x or Rev5), at ruleset and subset level
- **Stakeholder**, per rule
- **Task**, per subset
- **Class**, which `rules.md` calls "universal by default"

In the JSON, each subset carries `types`, `paths` (Program or Agency), `classes` and `affects`. `rules.py rule <ID>` prints all four. Read the class list; do not assume it:
- **Subset classes.** In CR26.v33, 23 of the 45 ruleset-level subsets list **B, C, D** only. For example, the SCN, SCG and VER subsets exclude Class A (`rules.py rule SCN-CSO-EVA` prints the subset's classes). The AFC subsets listed B–D until CR26.v33 and now list A–D.
- **Rule-level class flags.** Since CR26.v33 a rule can add a class to its subset's list or drop one from it. In FedRAMP's guide, a class-level `applicable` value of true includes that class, and "false excludes it, and omission inherits subset membership" (`rules/AGENTS.md:26`). 23 rules do this: `CCM-OCR-AVL` adds Class A to a B–D subset, and `FRC-APP-FIA` drops it from an A–D one. `rules.py rule <ID>` prints a `classes:` line for these.
- **Class-varying force.** Some rules carry a different force per class under `varies_by_class`. Example: `VDR-TFR-MVX` (20x only) is SHOULD at least monthly for Class A, MUST at least every 7 days for Class B, and MUST at least every 3 days for Class C; CR26.v33 added a Class D placeholder with the same 3 days. Its TFR subset listed classes B–D only until CR26.v33 and now lists A–D. `rules.py` shows these as `[MUST/SHOULD]`.
- **No class labels in statements.** "Provider statements now omit repeated certification class labels" (`rules/CHANGELOG.yml:6`): "Providers with Class B Certifications SHOULD" became "Providers SHOULD", and the JSON's class fields say which class a statement belongs to. The rendered pages still show the labels.
- **Conditional rules.** "ONLY IF" and "UNLESS" clauses switch a rule on or off. `MAS-CSO-TPR` applies ONLY IF `MAS-CSO-IIR` applies.
- **Lists with "available and applicable".** You supply what exists and mark the rest "not available", e.g. the FedRAMP ID in `CDS-CSO-PUB` before one is assigned (`providers/implement/rules.md:57-71`).
- **Class-scoped rules.** If a rule applies only to Class D, a Class C offering ignores it (`providers/implement/rules.md:43-55`).

**Addressing vs following.**
- To "address" a rule means to show you read, understood and implemented it, or documented a decision not to, and to include it in the Security Decision Record (`providers/implement/rules.md:31-36`).
- "Following" is the implementation part of addressing (`providers/implement/rules.md:40-41`).

**Default artifacts for every FRR rule (removed in CR26.v33).** Until CR26.v33 the JSON's `info.default_artifacts` listed five artifacts for every FRR rule:
1. An explanation of how the rule is followed, or of the reason and customer risk if it is not
2. Verification, or senior-official acceptance of the reason
3. Validation, or senior-official acceptance
4. Independent verification
5. Independent validation

The dataset "no longer includes the shared default artifact lists for rules and indicators" (`rules/CHANGELOG.yml:35`). A rule that needs artifacts carries its own `artifacts` field (`rules.py rule <ID>`). The same five items are items 1 to 5 of the Classes B–D list in `SDR-CSO-FRR`. Since CR26.v33 its first item says "implemented" where the old list said "followed", and adds that partial implementations need both explanations. The rule's new Class A list keeps only the explanation and adds a link to each supporting document referenced.

**Force of the rule.** The words derive from RFC 2119 (`rules.md:107`). FRD definitions were added 2026-09-13 (`changelog.md:120-124`), with the same text as `rules.md:111-151`. Each FRD applies only when the word is written in ALL CAPS; otherwise the plain meaning applies (`definitions.md:860`, `:913`, `:931`, `:1279`, `:1300`).

| Force | FRD ID | Meaning (verbatim, first sentence) | Documentation duty | Where |
|---|---|---|---|---|
| MUST | FRD-MST | "The rule is an absolute requirement." | Parties MUST meet it and address it in their security documentation. Failure is "a vulnerability likely requiring corrective action and/or the denial of initial or ongoing FedRAMP Certification." | `definitions.md:898` |
| MUST NOT | FRD-MNT | "The rule is an absolute prohibition." | Same as MUST | `definitions.md:916` |
| SHOULD | FRD-SHD | "There may exist valid reasons in particular circumstances to ignore this rule, but the full implications must be understood and carefully weighed." | Parties **MUST** document their decision | `definitions.md:1264` |
| SHOULD NOT | FRD-SNT | "There may exist valid reasons in particular circumstances when the particular action is acceptable or even useful, but the full implications must be understood and carefully weighed." | Parties **MUST** document their decision | `definitions.md:1282` |
| MAY | FRD-MAY | "The rule is truly optional." | Parties **SHOULD** document their decision | `definitions.md:845` |

Inference: lowercase bold "**must**" in narrative (`scope.md:17`) and "**shall**" in statute pages are plain-language or statutory. They are not FRD force words.

**Effective dates.** `rules.py` prints four dates per track (`providers/updating/deadlines/index.md:43-46`):
- **optional_adoption**: you may start adopting the rules.
- **obtain**: new certifications must follow the rules.
- **maintain**: existing certifications must follow them, and corrective action is requested after this date.
- **grace**: certification is lost, until the rules are followed, if you are still not compliant. Some grace periods end with the next completed FedRAMP independent assessment (`:46`).

"There will be no extensions past the ending of the default grace period"; it applies "regardless of notification, corrective action, or progress" (`providers/updating/deadlines/index.md:48-53`).

**It's Not a Trap!** (`rules.md:179-198`)
- Rules avoid "opinionated implementations". Providers are "truly expected to implement innovative solutions" and to compete on experience.
- An implementation is fine "as long as it's applied consistently and makes sense".
- A report can be "as simple as a spreadsheet".
- **Maximum timeframes** are "the absolute worst case lazy approach". Aim to beat them by a wide margin.
- **"Persistently"** gives room to stand out; for example, a provider that automates a task every 3 hours looks better than one that runs it once a year.
- In short (`providers/implement/rules.md:25-27`): "If it feels like a trap then you are most likely overthinking it."

## 5. Old model to 2026 model

| Historical concept | 2026 concept | Source |
|---|---|---|
| The 2011 program (DHS, JAB, PMO and agency roles) | Rescinded entirely on July 25, 2024; "Do not follow" | `authority/rescinded-2011-fedramp-memo.md:16-21`, `:79` |
| JAB P-ATO | Joint agency authorizations, which "can be issued by any group of agencies". Existing P-ATOs are "re-designated as determined by the FedRAMP PMO in collaboration with the CSP". Inference: under `FRD-CPH` an agency-sourced certification is a Rev5-only path. | `authority/m-24-15/process.md:270-277` |
| FedRAMP authorization | **FedRAMP Certification / FedRAMP Certified**. The goal is to avoid confusion with an agency ATO. A certification is not a "blanket risk acceptance". | `providers/updating/changes.md:22`, `:31`; `FRD-FCT` |
| Impact Levels (Low/Moderate/High) | **Certification Class A–D**. FIPS 199 categories survive as "Security Category" (FRD-SCT). | `providers/updating/changes.md:32`; `definitions.md:1232` |
| System Security Plan and appendices | **Certification Package Overview + Security Decision Record** | `providers/updating/changes.md:33`; `definitions.md:1260` |
| Continuous Monitoring (provider side) | **Ongoing Certification**. "Continuous monitoring" now refers to Collaborative Continuous Monitoring with agencies. | `providers/updating/changes.md:34` |
| "Continuous" | **"Persistently"**, which "aligns generally with historical misuse of 'continuous'" | `definitions.md:1069` |
| 3PAO | **Independent assessment service / FedRAMP Recognized assessor**. FedRAMP is "the final assessor". | `definitions.md:196`; `assessors/updating/index.md:20-37` |
| POA&Ms | Eliminated. Replaced by accepted weaknesses (see FRD-ACV). | `providers/updating/changes.md:66-69` |
| FedRAMP Ready | Legacy. No submissions after July 28, 2026; seek 20x Class A instead. | `timeline.md:23` |
| Agency path as the default | The agency path is "a legacy path that is only available for FedRAMP Rev5" and still needs FedRAMP approval | `FRD-CPH` (`definitions.md:277`) |
| Advisor selling "FedRAMP Authorization" or impact levels | An "immediate warning" sign | `providers/start/advisor.md:85` |

## 6. The 30 definitions that matter most

The text below is verbatim from `rules.py define`. Line numbers point to each term's heading in `definitions.md`. "Why" notes are ours unless quoted.

| Term (ID) | Verbatim definition | Why it matters |
|---|---|---|
| FedRAMP Certified (FRD-FCT) `:470` | "The status of a cloud service offering that has received FedRAMP Certification and meets the legal requirement to be FedRAMP authorized." | Aliases include "authorized" and "FedRAMP authorized". Note: "current program term for ... the statutory concept of FedRAMP authorization." |
| Certification Class (FRD-CCL) `:201` | "The category of assurance that a cloud service offering supplies to federal government customers following FedRAMP Practices, increasing from minimal assurance at Class A to significant assurance at Class D; currently available categories are Class A, B, C, or D." | Replaces impact level for certification purposes. |
| Certification Type (FRD-CTY) `:311` | "The form of assurance that a cloud service offering supplies to federal government customers following FedRAMP Practices, either Rev5 or 20x. Rev5 follows a legacy approach based primarily on documented plans while 20x follows a modern approach based primarily on measured outcomes." | Rev5 is called "legacy" in the definition itself. |
| Certification Path (FRD-CPH) `:277` | "The underlying source of the FedRAMP Certification, either from a federal agency sponsored authorization to operate or directly from FedRAMP itself. The agency path is a legacy path that is only available for FedRAMP Rev5 and still requires review and approval from FedRAMP." | 20x has no agency path. |
| Certification Profile (FRD-CPF) `:294` | "The combination of a FedRAMP Certification Type (Rev5 or 20x), FedRAMP Certification Path (Program or Agency), and FedRAMP Certification Class (A, B, C, or D) for a cloud service offering." | Always state all three dimensions. |
| Certification Data (FRD-CRD) `:235` | "The collective information required by FedRAMP for initial and ongoing FedRAMP Certification of a cloud service offering, including the FedRAMP Certification Package." | Broader than the package. |
| Certification Package (FRD-CRP) `:255` | "Has meaning from 44 USC § 3607 (b)(8) given to "authorization package", which is "the essential information that can be used by an agency to determine whether to authorize the operation of an information system or the use of a designated set of common controls for all cloud computing products and services [certified] by FedRAMP."" | This is the statutory "authorization package", renamed. |
| Cloud Service Offering (FRD-CSO) `:328` | "A specific, packaged cloud computing product or service supplied by a cloud service provider for use by customers, that is the subject of a FedRAMP Certification." | Note: the Minimum Assessment Scope (MAS) defines its full scope. Since 2026-10-31 that term has its own definition, FRD-MAS (`:891`): "The boundary of the assessment and FedRAMP Certification for the cloud service offering". |
| Federal Customer Data (FRD-FCD) `:435` | "All electronic information, content, and materials that an agency or its authorized users upload, store, or otherwise supply to a cloud service for processing or storage. This does NOT include account information, service metadata, analytics, telemetry, or other similar metadata generated by the cloud service provider." | Note: "ONLY ever refers to data owned by federal agency customers". Contracts may widen it, so consult counsel. |
| Information Resource (FRD-IRS) `:638` | "Has the meaning from 44 USC § 3502 (6): "information and related resources, such as personnel, equipment, funds, and information technology." This includes any aspect of the cloud service offering, both technical and managerial, including everything that makes up the business of the offering from non-machine-based information resources like organizational policies, procedures, employees, etc. to machine-based information resources like hardware, software, cloud services, code, etc." | Includes people and policies. Untyped references cover both kinds. |
| Machine-Based (Information Resources) (FRD-MBI) `:793` | "Any information technology information resource—including systems, processes, software, hardware, services, cloud-native capabilities, and any other such capability, component, or resource—that relies primarily on mechanical or electronic devices (i.e. computers) for operation." | Splits the rules for machine-based and non-machine-based resources, e.g. VDR cadences. |
| Third-Party Information Resource (FRD-TPR) `:1322` | "Any information resource that is not entirely included in the Minimum Assessment Scope for the cloud service offering obtaining FedRAMP Certification." | Defined by MAS, not by who owns the resource. |
| Agency (FRD-AGY) `:94` | "Has the meaning given in 44 U.S. Code § 3502 (1), which is "any executive department, military department, Government corporation, Government controlled corporation, or other establishment in the executive branch of the Government (including the Executive Office of the President), or any independent regulatory agency, but does not include—(A) the Government Accountability Office; (B) Federal Election Commission; (C) the governments of the District of Columbia and of the territories and possessions of the United States, and their various subdivisions; or (D) Government-owned contractor-operated facilities, including laboratories engaged in national defense research and production activities."" | Excludes GAO, FEC, DC and territories, and GOCOs. Inference: state governments fall outside it. |
| Provider (FRD-PRV) `:1128` | "The cloud service provider responsible for a cloud service offering in the context of FedRAMP Certification." | "Providers" in a rule means CSPs. |
| Assessor (FRD-ASR) `:181` | "An assessor that performs assessment, verification, or validation activities for a cloud service offering seeking to obtain or maintain FedRAMP Certification; FedRAMP is the final assessor for FedRAMP Certification, but FedRAMP Recognized independent assessment services are typically also utilized." | Replaces "3PAO" (note at `:196`). |
| Advisor (FRD-ADV) `:77` | "An entity that helps a provider understand, prepare for, or maintain FedRAMP Certification without replacing the provider's responsibility or the assessor's independence." | Bounds our role. Advisors are not assessors (`advisors/index.md:22-26`). |
| FedRAMP Recognized (FRD-FRA) `:520` | "The status of independent assessment services that are recognized by FedRAMP to perform assessment activities on behalf of FedRAMP for cloud service offerings seeking to obtain or maintain FedRAMP Certification." | Assessors are "Recognized"; offerings are "Certified". |
| All Necessary Parties (FRD-ANP) `:147` | "All entities whose interests are affected directly by activity related to a specific cloud service offering in the context of FedRAMP Certifications. This always includes FedRAMP and any agency customer who is using the cloud service offering, but may include additional parties depending on agreements made by the cloud service provider (such as consultants or independent assessors). Potential agency customers or third-party cloud service providers should also be included in most cases but this is not a mandatory requirement under FedRAMP because the cloud service provider may choose who they wish to do business with." | Sets the recipients for data-sharing rules. |
| All Affected Parties (FRD-AAP) `:113` | "All federal entities whose interests are affected directly or are likely to be affected directly in the event of a vulnerability or incident related to federal customer data. This always includes FedRAMP and directly impacted federal customer agencies." | Federal entities only. Contrast with ANP. |
| FedRAMP Practices (FRD-FPR) `:505` | "The security measures, safeguards, precautions, procedures, activities, policies, capabilities, mechanisms, etc. that are expected to be in place by FedRAMP to demonstrate that information resources are properly protected, expressed in FedRAMP 20x Key Security Indicators or FedRAMP Rev5 Controls and supplemented by FedRAMP rules." | KSIs for 20x and controls for Rev5, plus the rules in both cases. |
| Security Decision Record (SDR) (FRD-SDR) `:1249` | "A persistently maintained, verified, and validated record of the security decisions made by a provider over the lifecycle of a cloud service offering. The Security Decision Record replaces the traditional System Security Plan and documents how applicable FedRAMP Practices are addressed, including implementation rationale, resulting customer risk, assessment findings, and supporting artifacts." | Replaces the SSP. |
| Verification (FRD-VRF) `:1415` | "Confirmation through objective evidence that specified FedRAMP Practices have been fulfilled for a cloud service offering." | Its note says it "adapts the ISO conformity assessment concept of verification"; the reference to ISO/IEC 27001:2022 was dropped in the 2026.11.02.01 rules. Asks whether the practice is fulfilled. |
| Validation (FRD-VLN) `:1397` | "Confirmation through objective evidence that implemented security capabilities and related certification data are suitable for their intended FedRAMP Certification use and support the expected security outcomes for a cloud service offering." | Asks whether the practice is suitable and effective. Do not merge it with verification. |
| Persistently (FRD-PER) `:1054` | "Occurring in a firm, steady way that is repeated over a long period of time in spite of obstacles or difficulties. Persistent activities may vary between actors, may occur irregularly, and may include interruptions or waiting periods between cycles. These attributes of persistent activities should be intentional, understood, and documented; the status of persistent activities will always be known." | Not "continuous". Document the cycle. |
| Regularly (FRD-RGL) `:1165` | "Performing the activity on a consistent, predictable, and repeated basis, at set intervals, automatically if possible, following a documented plan. These intervals may vary as appropriate between different activities." | Requires set intervals and a documented plan. |
| Promptly (FRD-PRO) `:1110` | "Without unnecessary delay." | Note: urgency, and the timeframe "will vary by circumstance". |
| Likely (FRD-LKY) `:756` | "A reasonable degree of probability based on context." | Governs many "likely to affect" triggers. |
| Vulnerability (FRD-VUL) `:1433` | "Has the meaning given to "security vulnerability" in 6 USC § 650 (25), which is "any attribute of hardware, software, process, or procedure that could enable or facilitate the defeat of [...] management, operational, and technical controls used to protect against an unauthorized effort to adversely affect the confidentiality, integrity, and availability of an information system or its information." This includes gaps in Rev5 Controls and 20x Key Security Indicators, software vulnerabilities, misconfigurations, exposures, weak credentials, insecure services, and all other such potential weaknesses in protection (intentional or unintentional)." | Covers control and KSI gaps, not just CVEs. |
| Significant Change (FRD-SGC) `:1303` | "Has the meaning given in NIST SP 800-37 Rev. 2 which is "a change that is likely to substantively affect the security or privacy posture of a system."" | Parent of the Adaptive, Routine Recurring, Transformative and Class Change types. |
| Security Category (FRD-SCT) `:1232` | "Has the meaning from NIST FIPS 199, which is "The characterization of information or an information system based on an assessment of the potential impact that a loss of confidentiality, integrity, or availability of such information or information system would have on organizational operations, organizational assets, or individuals." Security categories are often referred to as "impact levels" and include Low, Moderate, and High." | Impact levels survive here as a per-service attribute (e.g. the `CDS-CSO-PUB` service list), not as a certification level. |

**Also check before quoting.** Run `rules.py define "<term>"` for each of these.

| Term | ID | Line |
|---|---|---|
| Trust Center | FRD-TRC | `:1379` |
| Handle | FRD-HAN | `:604` |
| Deterministic Telemetry | FRD-DTM | `:363` |
| FedRAMP Reportable Incident | FRD-FRI | `:535` |
| Ongoing Certification | FRD-ONC | `:951` |
| FedRAMP Independent Assessment | FRD-FIN | `:490` |
| Accepted Vulnerability | FRD-ACV | `:40` |
| Responsibly | FRD-RSP | `:1197` |
| Machine-Readable | FRD-MRD | `:828` |
| All Necessary Assessors | FRD-ANA | `:130` |
| Privileged Account | FRD-PAC | `:1090` |
| Top-Level Administrative Account | FRD-TLA | `:1339` |
| Potential Agency Impact | FRD-PAI | `:1072` |
| Initial Incident Report | FRD-IIR | `:694` |

Two of these carry notes that change their meaning:
- **FRD-DTM:** generative-AI output "must not be used to generate deterministic telemetry".
- **FRD-HAN:** "Handle" covers any action taken with information.

FRD-IIR is the only definition CR26.v33 changed, and only to fix a typo: the rendered page still reads "FedRAMP FedRAMP Incident Evaluation and Communication rules" (`:708`), where the JSON now has one "FedRAMP". Quote it from `rules.py define IIR`. The release kept all 81 definitions.

## 7. Support channels and what FedRAMP won't do

FedRAMP must give "the same information in the same way to all" stakeholders. Its capacity is limited by appropriations, and it was restructured in 2025 to keep only highly technical staff (`support.md:17-25`). The corpus notes that providers who use trusted advisory services "frequently outperform" those who go alone (`support.md:27-33`).

| Channel | Use | Where |
|---|---|---|
| Documentation (the Consolidated Rules) | "Primary mechanism" and first line of support. Point AI tools only at the source data. | `support.md:37-56` |
| GitHub Discussions (fedramp.gov/community) | Public Q&A, usually "the fastest way to get a high level response" | `support.md:60-62`, `:74-77` |
| Monthly Community Updates (Rev5 and 20x) | Webinars with Q&A | `support.md:83-87` |
| FedRAMP.gov changelog (with RSS), blog, public notices, RFCs | Track changes. RFCs exist because FedRAMP "is required by law to seek public comment", matching § 3609(a)(6). | `support.md:93-131`; `authority/law/gsa.md:47` |
| info@fedramp.gov | Direct help, routed to senior staff. **No SLA.** Inappropriate or already-answered requests may be ignored. | `support.md:137-140`, `:160-162` |
| Web forms (planned) | Support is moving off info@fedramp.gov for private entities "in the near term" | `support.md:166-173` |
| Rule-specific help.fedramp.gov forms | The notification targets named in rules, e.g. `AGU-AGC-NAA`, `MKT-CAS-LRQ` | `rules.py rule <ID>` (`notification` field) |
| Agencies only | info@fedramp.gov for anything, including "schedule a conversation". Help desk routing beats emailing leadership directly. Other routes: Liaison Program, support groups, concern reporting, CISA directive handling. | `agencies/support/index.md:18-29`, `:35-65` |

**Things FedRAMP Won't Do** (`support.md:187-203`):
1. **Meet with individual companies or their representatives** about FedRAMP. Exceptions exist only in "strictly limited mission-critical scenarios" vetted by GSA OGC (`:189-192`).
2. **Give advice or recommendations**, or anything that could be read as either. Messages seeking advice on critical business decisions may be ignored (`:194-198`).
3. **Mediate disagreements between private stakeholders**, including a provider and its assessor or advisor. FedRAMP "will only provide information" (`:200-203`).

**Other limits.**
- **Direct contact only.** When a different party asks for help on behalf of a specific provider, FedRAMP "will typically advise that party that they should tell the provider to contact us directly" (`support.md:142-146`).
- **Federal records.** Every communication is a federal record, "subject to disclosure", with "no right to privacy" (`support.md:148-152`).
- **No government-wide ATOs.** FedRAMP "does not determine if a cloud service provider is 'secure enough'" and "does not issue government-wide authorizations to operate" (`responsibilities/fedramp.md:26-28`).
- **No contracts or enforcement.** FedRAMP has no contracts with CSPs and "no legal enforcement authority". It can request corrective action and revoke certification, but "no other punitive action is available" (`responsibilities/fedramp.md:30-32`).
- **Agency-specific requirements** fall outside FedRAMP's authority and go through agency procurement (`agencies/support/concerns.md:23-25`).
- **Advisor listings.** FedRAMP does not "review or endorse advisory services" (`advisors/index.md:36`). Listed advisors MUST reply within 5 business days to all requests from @fedramp.gov or @gsa.gov addresses sent to their listing contact; after a missed follow-up, FedRAMP removes the listing, with at least 6 months before relisting unless circumstances are extenuating (`MKT-CAS-RFR` and its corrective actions; `changelog.md:117`).

Inference for an advisory team:
- Have the client send FedRAMP questions from its own account, and write them so they seek information, not advice.
- Post general questions publicly.
- Assume anything you send can be published.
- Never tell a client that FedRAMP "approved" your approach.

## 8. Inconsistencies to handle carefully

| Issue | Evidence | How to handle |
|---|---|---|
| Wrong M-24-15 year | `authority/law/agencies.md:59` says M-24-15 was released "July 25, 2025". Everywhere else says July 25, 2024 (`authority/law/index.md:18`; `authority/m-24-15/index.md:15`). | Use 2024. |
| Example rule ID does not exist | `rules.md:167` uses `VDR-RPT-VDT` | The real ID is `VER-RPT-VDT` |
| Wrong statute name | A `MAS-CSO-IIR` note says "FedRAMP Certification Act" (`reference/minimum-assessment-scope.md:71`). The `FRD-FCT` and `FRD-FCR` reference fields said "FedRAMP Certification Act (44 USC § 3608)" and linked to fedramp.gov/docs until the 2026.11.02.01 rules removed them | The statute is the FedRAMP Authorization Act (`authority/law/index.md:31`) |
| Class applicability | "universal by default" (`rules.md:63`) vs B–D-only subsets in the JSON. FRC-CCL was narrowed to B–D while its notes still mention Class A (`changelog.md:114`); CR26.v33 widened it to classes A–D, both types and both paths, with `FRC-CCL-DCC` and `FRC-CCL-DNP` excluding Class A by their own flags. | Trust the subset's `classes` field together with each rule's class flags (`rules.py rule <ID>` resolves both) |
| Same review duty, different force | `AGU-USE-ROR` is SHOULD for classes A–D (effective 2026-07-04); `CCM-AGM-ROR` is MUST for classes B–D, with near-identical text and later dates (20x maintain 2027-01-01; Rev5 obtain 2027-01-01) | Inference: treat it as a MUST for classes B–D once CCM dates apply |
| Is "impact level" still used? | `providers/start/advisor.md:85` says FedRAMP "no longer uses that terminology". Yet FRD-SCT defines impact levels, `CDS-CSO-PUB` requires security categories, and `scope.md:205` says "FedRAMP authorized" (an `FRD-FCT` alias). | Use "impact level" only for FIPS 199 categories, never as a certification level |
| OSCAL vs JSON | M-24-15 says agencies "must use OSCAL" (`authority/m-24-15/automation.md:100-102`). `providers/updating/changes.md:56-58` moves providers to "simplified JSON ... or (in some cases) optional OSCAL". `AGU-AGC-GRC` requires agency tools to handle both; it is the only rule that names OSCAL, in its list items (`rules.py search OSCAL` finds it). No provider-facing rule names OSCAL. | State both positions and cite them |
| "multiple" agencies | `providers/index.md:21` requires "multiple federal agency customers" for direct use; `MKT-IIP-AGU` says only "agency customers" | Cite the rule, and note that the narrative is stricter |
| Web forms | `support.md:166-170` says web forms are not yet available, while rules already name help.fedramp.gov forms | Use the form a rule names; otherwise use info@fedramp.gov |
| AGU status | JSON status of AGU is "placeholder", yet `effective.is` is "required" | Treat AGU as binding, and flag possible revision |
| Missing files | `AGENTS.md:66` points to `certification.md` and `shared-responsibilities.md`, which are not in the snapshot | Use `responsibilities/` and `providers/start/` instead |

## 9. Where to look

| Question type | Files | Command |
|---|---|---|
| Is this agency use case in scope? | `scope.md` (indicators `:81-102`, categories `:104-490`); `authority/m-24-15/scope.md` | `rules.py rule MKT-FRP-SOF MKT-IIP-AGU` |
| Can this product be listed or certified at all? CMMC or "equivalency"? | `providers/index.md:19-30`; `providers/implement/marketplace/index.md` | `rules.py rule MKT-IIP-AGU` |
| What does the statute say or require? | `authority/law/*.md` (section table in §1) | none; statute text is not in the JSON |
| What did M-24-15 direct? Presumption of adequacy? Paths? | `authority/m-24-15/process.md`, `roles.md`, `automation.md`, `monitoring.md`, `implementation.md` | `rules.py family AGU`; `rules.py party Agencies` |
| Can an agency demand extra artifacts or a specific track or path? | `authority/law/agencies.md:43-57`; `authority/m-24-15/process.md:52-67` | `rules.py rule AGU-AGC-NAR AGU-AGC-TPP AGU-AGC-NAI` |
| What does a force word oblige? | `rules.md:105-151`; `definitions.md:845-1300` | `rules.py define MUST` (and `SHOULD`, `MAY`, `"MUST NOT"`, `"SHOULD NOT"`) |
| Which class, track, path or party does this rule bind? | `rules.md:53-80`; `reference/20x/<a|b|c>/`, `reference/rev5/<b|c|d>/` | `rules.py rule <ID>`; `rules.py profile <type> <class>` (FedRAMP's provider profile, e.g. `20x A`); `rules.py search "<regex>" --class B --track rev5 --affects Providers` |
| What does this term mean? Where else is it used? | `definitions.md` | `rules.py define "<term>"`; `rules.py define "<word>" --anywhere` |
| How do I interpret or "address" a rule? What if data is unavailable? | `providers/implement/rules.md`; `rules.md:179-198` | `rules.py rule <ID>` (the rule's own artifacts; CR26.v33 removed the default list) |
| Old term mapping (ATO, 3PAO, SSP, POA&M, JAB, Ready) | `providers/updating/changes.md:29-34`; `assessors/updating/index.md:20-37`; `authority/m-24-15/process.md:270-277` | `rules.py define Assessor`; `rules.py define "Security Decision Record"` |
| Effective or grace dates for a rule | `providers/updating/deadlines/index.md:35-50`; `timeline.md` | `rules.py dates --family <X>`; `rules.py rule <ID>` |
| How do we (or a client) get help from FedRAMP? What will FedRAMP refuse? | `support.md`; `agencies/support/index.md`; `responsibilities/fedramp.md` | `rules.py party Advisors` |
| What changed recently in definitions or rules? | `changelog.md:19-67` (to release 2026.11.02.01); `rules/CHANGELOG.yml` (CR26.v33) | `rules.py changed --since 2026-10-01` (a removed rule leaves no change record) |
| Which source is authoritative? | `sources.md`; `AGENTS.md:23-58`; `rules.md:25-35` | `rules.py info` |
| Certification model, provider journey, assessor or advisor duties | sibling guides `references/certification-model.md`, `provider-playbook.md`, `assessors-advisors-marketplace.md` | `rules.py family FRC`; `rules.py family MKT` |
