# Provider Playbook: the cloud service provider's FedRAMP journey and obligations

_Verified against rules CR26.v33 and the 2026-11-03 markdown snapshot._

Paths are relative to `corpus/2026-markdown/`. Unless a row says otherwise, a rule sits on the same line in `providers/20x/rules/<page>` and `providers/rev5/rules/<page>`. Two pages break that pattern: in `certification-data-sharing.md` the Rev5 line is the 20x line plus one, and in `fedramp-certification.md` the lines differ entirely, so both are given. "All classes" means the rule applies to Classes A–D with one statement. Force words are quoted exactly as they appear in the JSON. The markdown snapshot was built from rules 2026.11.02.01, before CR26.v33 (`rules.py info` names the commit). For a rule CR26.v33 changed, the rule ID (`rules.py rule <ID>`) and FedRAMP's changelog, `rules/CHANGELOG.yml`, are the sources; a page line cited beside it shows the older text.

## Answer first

- **The profile is three choices, and choosing one is mandatory.** Type (20x/Rev5) + Path (Program/Agency) + Class (A–D) (`definitions.md:294`); providers MUST identify a target (FRC-CSO-FCP). 20x is Program-only with Classes A–C now and D "Coming In 2027"; Rev5 is B–D, normally Agency path, with Program open only via the Lost Sponsor/Ready Conversion pipeline (`providers/start/path.md:41-53`, `:73-91`).
- **Rev5 has a closing date.** FedRAMP stops accepting new Rev5 Certifications on June 11, 2027; existing Rev5 Certifications stay active until at least December 31, 2028 (`providers/updating/changes.md:38-40`).
- **Get listed before you apply** (FRC-APP-MLF). Listing needs CDS-CSO-PUB public info (MKT-CSO-MLR), the listing request form (MKT-CSO-PML), a direct or indirect use case (MKT-IIP-AGU; `providers/index.md:19-23` calls these "government-wide"), and progress updates at least quarterly (MKT-IIP-DCP). Since CR26.v33 the Initial Implementation Phase rules cover Classes A–D, and a listed provider MUST "advance from the Initial Implementation Phase within 2 years of initial listing" by applying for certification or scheduling an Initial FedRAMP Assessment; at listing it only acknowledges the limit (MKT-IIP-DLA and its note). The rule's corrective action still reads as before: FedRAMP removes the listing if no Class B, C or D assessment is scheduled within 2 years.
- **Class A (20x only) builds on an existing assessment.** SOC 2 Type II, GovRAMP, or FedRAMP Rev5/Ready completed within the past 12 months (FRC-CLA-ASF); "a separate FedRAMP independent assessment is not necessary" (IVV-CSX-AIA). Since CR26.v33 each rule says whether it applies to Class A: FedRAMP's 20x Class A provider profile holds 71 rules (`rules.py profile 20x A`), and the SDR addresses 3 required KSIs plus any 5 optional ones (FRC-CLA-KSI). The former lists of mandatory, recommended and optional rules (FRC-CLA-MFR/RFR/OFR) and the optional Recognized-assessor review (FRC-CLA-IVV) are gone; Class A responsibilities "now appear in the rules themselves" (`rules/CHANGELOG.yml:7`). Classes B/C/D MUST supply a FedRAMP Recognized independent assessment completed within the previous 3 months (FRC-APP-FIA, which excludes Class A).
- **CPO + SDR replace the "System Security Plan & Appendices"** (`providers/updating/changes.md:33`). Both MUST be human-readable and JSON for every class (CPO-CSO-OVR, SDR-CSO-FRR; CR26.v33 added their Class A versions, which ask for less content than B–D); JSON MUST validate against the FedRAMP schema and, since 2026-10-05, public JSON data MUST be supplied in a manner compatible with modern web frameworks (FRC-CSO-JSN); at application the package MUST reflect provider V&V from the previous 7 days (FRC-APP-FCP).
- **Recurring clocks after certification.** OCR every 3 months (CCM-OCR-AVL, MUST for every class since CR26.v33, with a shorter list for Class A). For B–D only: vulnerability activity report at least monthly (VER-TFR-MHR, MUST); anything not fully mitigated/remediated within 192 days of evaluation MUST be marked accepted (VER-TFR-MAV); annual independent assessment (IVV-CSO-FIA, MUST; it was MAY for Class A and no longer applies to it).
- **Significant change types.** Routine recurring: SHOULD NOT notify (SCN-RTR-NNR). Adaptive: within 10 business days after finishing (SCN-ADP-NTF). Transformative: 30 and 10 business days before, 5 after finishing, 5 after verification, docs within 30 (SCN-TRF-NIP/NFP/NAF/NAV/UPD). A class change is not an SCN; it needs a new assessment (SCN-CSO-EVA).
- **Incident clocks default to the worst case.** Evaluate reportability (IEC-CSO-EFR, MUST); unrated incidents are PAIN 5 (IEC-CSO-DPR). Initial reports range from 15 minutes (Class D, PAIN 3–5) to 1 business day, MUST for B–D and SHOULD for A (IEC-CSO-IIR); the Final report is MUST for every class (IEC-CSO-FIR).
- **Most VDR/VER timeframes are SHOULD** (VDR-TFR-PVR/PDD/PCD/PSD, VER-TFR-EVU). The MUST clocks: non-machine V&V every 3 months (VDR-TFR-NMV, Classes B–D); machine V&V every 7 days (20x B), 3 days (20x C, and a Class D placeholder added in CR26.v33), or monthly (Rev5 C/D) (VDR-TFR-MVX, VDR-TFR-MVF). Class A has no MUST clock in VDR, and no VER rule applies to it (`rules.py profile 20x A`).
- **The provider owns the package, whoever produced it.** Accountability stays with the provider even when an assessor, advisor or tool supplied content (FRC-CSO-MRA); no third party, including the assessor, may apply on its behalf (FRC-APP-NTP).

## Contents

1. [What replaced the old model](#1-what-replaced-the-old-model)
2. [Choosing the profile](#2-choosing-the-profile)
3. [Journey: 20x](#3-journey-20x-program-path)
4. [Journey: Rev5](#4-journey-rev5)
5. [Boundary and Minimum Assessment Scope](#5-boundary-and-minimum-assessment-scope)
6. [The Certification Package](#6-the-certification-package)
7. [Ongoing obligations with clocks](#7-ongoing-obligations-with-clocks)
8. [KSIs in 20x](#8-key-security-indicators-in-20x)
9. [Rev5 controls](#9-rev5-controls)
10. [What to publish or share, and with whom](#10-what-to-publish-or-share-and-with-whom)
11. [Third parties and accountability](#11-third-parties-and-accountability)
12. [Effective dates by track](#12-effective-dates-by-track)
13. [15 common ways providers fall out of compliance](#13-15-common-ways-providers-fall-out-of-compliance)
14. [Where to look](#where-to-look)

## 1. What replaced the old model

| Old concept practitioners carry | 2026 corpus position | Cite |
|---|---|---|
| "FedRAMP authorization" | Now called **FedRAMP Certification**, so it is not confused with an agency ATO | `providers/updating/changes.md:31` |
| Low / Moderate / High | **Certification Class A/B/C/D**. The corpus says there is "not a direct correlation" between class and impact level | `providers/updating/changes.md:32`; `providers/start/class.md:76-82` |
| SSP & appendices | **CPO + SDR** | `providers/updating/changes.md:33`; CPO-CSO-OVR note |
| Continuous monitoring (as scans) | **Ongoing Certification**. "Continuous monitoring" now refers only to Collaborative Continuous Monitoring with agencies | `providers/updating/changes.md:34` |
| POA&Ms | "eliminated entirely" and replaced by accepted weaknesses/vulnerabilities | `providers/updating/changes.md:66-69`; VER-TFR-MAV |
| Word/Excel templates | JSON documents or, in some cases, optional OSCAL. FedRAMP no longer supplies traditional templates for Rev5 | `providers/updating/changes.md:56-59`; `providers/rev5/index.md:55-58` |
| FIPS-140 everywhere | Expected only where sensitive data is protected; providers document their module use | `providers/updating/changes.md:63-65`; CMU-CSO-CMD |
| 3PAO | **Independent assessment service** | `definitions.md:196` |
| FedRAMP Ready | Became legacy on July 28, 2026; Ready holders MUST convert (FRC-CSF-RDY) | `timeline.md:23` |
| Security inbox | **AFC** family (formerly FedRAMP Security Inbox) | `providers/20x/rules/addressing-fedramp-communication.md:14` |
| Advisors who talk about Low/Moderate/High or "Authorization" | Described as an "immediate warning" sign | `providers/start/advisor.md:83-85` |
| CMMC "equivalency" | FedRAMP does not support it | `providers/index.md:25-30` |

## 2. Choosing the profile

| Decision | Corpus position | Cite |
|---|---|---|
| Eligibility | The service needs direct or indirect government-wide use | `providers/index.md:19-23`; MKT-IIP-AGU |
| Type | 20x fits services built on FedRAMP Certified infrastructure or platforms, needs no agency sponsor, and is processed directly by FedRAMP. Rev5 is currently the only option for providers running their own infrastructure or needing Class D | `providers/start/type.md:28-35` |
| Path | "Choice is a Misnomer": 20x always takes the Program path, an existing Rev5 sponsor means the Agency path, and Rev5 Program is limited | `providers/start/path.md:27-33` |
| One Program type | Providers MUST NOT seek both a Rev5 Program and a 20x Program Certification for the same offering. Rev5 Agency plus 20x Program is allowed but "strongly discouraged" | FRC-CSO-POP |
| Class | Start with Class A, which is designed for products that already hold SOC 2 Type II and have a mature security program. Providers "generally should not" go straight to C or D unless an existing agency contract requires it | `providers/start/class.md:38-47` |
| 20x Class D | Pilot planned for late 2026, formal availability planned for early 2027. Going 20x C and then D is expected to be faster than Rev5 D | `providers/start/type.md:37-42` |
| A → Rev5 | The corpus notes a provider may obtain 20x Class A and then move to Rev5 Class B/C/D through Agency Certification | `providers/start/path.md:35` |
| Class A at agencies | Agencies SHOULD NOT authorize use of a Class A offering for more than 12 months unless the provider is actively seeking B/C/D. This binds **agencies**, not providers | AGU-USE-CLA (`reference/agency-use.md:450`) |

## 3. Journey: 20x (Program path)

| # | Phase | What binds the provider | Cite |
|---|---|---|---|
| 1 | Prepare | Confirm the use case. Engaging an advisor is recommended, not required | MKT-IIP-AGU; `providers/start/index.md:33`; `providers/start/advisor.md:23` |
| 2 | Prepare | Pick the target profile. Picking 20x means the Program path automatically | FRC-CSO-FCP; FRC-CSO-POP; `providers/start/path.md:31` |
| 3 | Scope | Define the cloud service offering using MAS (see §5); of the MAS rules only MAS-CSO-IIR applies to Class A. Providers of Classes B–D SHOULD apply all KSIs to everything in MAS; the rule excludes Class A | MAS-CSO-IIR/FLO/TPR/MDI; FRC-CSX-MAS (`providers/20x/rules/fedramp-certification.md:614`) |
| 4 | List | Initial Implementation ("Implementing") listing: public info (CDS-CSO-PUB), request form (MKT-CSO-PML), use case, quarterly progress, and within 2 years an application or a scheduled Initial FedRAMP Assessment (MKT-IIP-DLA as reworded in CR26.v33; the page shows the earlier wording). These listings opened July 6, 2026 | MKT-CSO-MLR; MKT-IIP-DCP; MKT-IIP-DLA (`providers/20x/rules/marketplace-listing.md:46-155`); `timeline.md:22` |
| 5 | Implement | "Address" every applicable rule: implement it or document why not, and record it in the SDR. The recommended order is CPO (boundary rulesets) first, then SDR, then assurance rulesets | `providers/implement/rules.md:31-36`; `providers/implement/work.md:61-74` |
| 6 | Implement | Build the ongoing machinery **before** applying. You "will need to prove you are ready to meet all Ongoing FedRAMP Certification requirements" | `providers/implement/work.md:69-74`; FRC-CSO-PKG item 3 (real or example OCR) |
| 7 | Implement | KSIs in the SDR with automation and metrics, scaled by class (§8). Class A addresses 3 required and any 5 optional KSIs, and the automation rule excludes it | SDR-CSX-KSI; SDR-CSX-KMT; FRC-CSX-VVK; FRC-CLA-KSI |
| 8a | Assess (Class A) | Alternative-framework assessment within the past 12 months; its materials supplied to all necessary parties. The provider MUST meet that framework's expectations in its persistent independent verification and validation; "a separate FedRAMP independent assessment is not necessary" (IVV-CSX-AIA). The fresh and stale assessment rules exclude Class A (FRC-APP-FIA, FRC-APP-USA). CR26.v33 removed the optional Recognized-assessor review, FRC-CLA-IVV, which the page still shows | FRC-CLA-ASF (`providers/20x/rules/fedramp-certification.md:186`); FRC-CLA-EAM (`:209`); IVV-CSX-AIA; FRC-CLA-IVV (`:358`, removed) |
| 8b | Assess (Class B/C) | Fresh FedRAMP Recognized independent assessment within 3 months (MUST). Evidence of implementation and effectiveness MUST be supplied. Results go into the package without inappropriate modification. The assessor's overall summary goes into the CPO | FRC-APP-FIA (`:448`); IVV-CSO-SEI/SEE/ICP; CPO-CSO-OSA |
| 8c | Assess (stale) | A stale assessment MAY be refreshed by an assessor's change review instead of a full reassessment, unless it is more than 9 months old. Since CR26.v33 the rule excludes Class A | FRC-APP-USA (`:508`) |
| 9 | Apply | Complete the application form in full; submit a fresh package (V&V within 7 days); valid JSON; no third-party applicant. The Class A pipeline opened Aug 3, 2026 and the B/C pipeline opened Aug 31, 2026 | FRC-APP-AFC (`:410`); FRC-APP-FCP (`:429`); FRC-CSO-JSN; FRC-APP-NTP (`:485`); `timeline.md:24-26` |
| 10 | FedRAMP review | Target is an initial decision within 30 days, with no SLA. The clock stops while FedRAMP waits on the provider. For 20x, expect a "Deep Dive" on the CPO and SDR. FedRAMP will not grant special considerations | `providers/implement/get-certified.md:47-52`, `:57-70`, `:72-78`, `:80-86` |
| 11 | Certified | Post FedRAMP Certification Reports within 2 weeks of receiving them; include the FedRAMP ID in all certification data | CDS-CSO-FRC (`providers/20x/rules/certification-data-sharing.md:141`); CDS-CSO-FID (`:116`) |
| 12 | Maintain | Everything in §7. Most 20x families reach "maintain" on 2027-01-01; AFC (2026-01-05), SCG (2026-03-01), MKT (2026-07-04) and VDR/VER (2026-12-07) are earlier | `providers/updating/deadlines/20x.md:25-39` |

## 4. Journey: Rev5

| # | Phase | What binds the provider | Cite |
|---|---|---|---|
| 1 | Prepare | Rev5 is a legacy type, and FedRAMP is "actively working to replace and retire" it. New applications end June 11, 2027. Rev5 offers Classes B–D only; Class A is unavailable | `providers/start/type.md:52-54`; `providers/rev5/index.md:14`; `providers/start/path.md:48-53` |
| 2a | Path: Agency | The sponsor MUST have completed its ATO, ending with a formal signed ATO letter sent to FedRAMP over official government channels. A sponsor accepts risk only for its own use | FRC-APS-ATO (`providers/rev5/rules/fedramp-certification.md:337`); `agencies/sponsoring/index.md:30-32` |
| 2b | Path: Program (limited) | Lost Sponsor/Ready Conversion pipeline. Opened Aug 10, 2026; Class B or C only; the qualifying event must fall between Jan 2025 and Mar 2026; FedRAMP must confirm eligibility first. The pipeline's "CR26 Grace Period" ends Feb 19, 2027 | `providers/start/path.md:73-97` |
| 2c | FedRAMP Ready holders | MUST convert by the later of their annual assessment's expiration or Nov 17, 2026. Legacy Ready status is removed Dec 31, 2027. The rule notes that 20x Class A is the simplest conversion | FRC-CSF-RDY (`providers/rev5/rules/fedramp-certification.md:1471`) |
| 3 | Scope | Same MAS rules as 20x | MAS-CSO-* (`providers/rev5/rules/minimum-assessment-scope.md:41-156`) |
| 4 | List | Same MKT rules; listing still comes first | FRC-APP-MLF (`providers/rev5/rules/fedramp-certification.md:187`) |
| 5 | Implement | SDR carries per-control summaries; all organization-defined parameters MUST be assigned; FedRAMP Rev5 Controls Guidance MUST be followed; baseline per class (§9) | SDR-CSF-CTF; FRC-CSF-ACP (`:1435`); FRC-CSF-FFG (`:1454`); FRC-CSF-BSL (`:460`) |
| 6 | Assess | Fresh independent assessment within 3 months (Classes B–D, MUST). Agency path: the agency may still require the legacy SAP/SAR, **plus** a modern IVV/CPO/SDR assessment. Program path: the legacy SAP/SAR "is not necessary" | FRC-APP-FIA (`providers/rev5/rules/fedramp-certification.md:247`); `assessors/fedramp-assessments/rev5.md:36-56` |
| 7 | Apply | Same application rules (FRC-APP-AFC/FCP/NTP). From Jan 1, 2027, every new Rev5 application MUST follow the 2026 rules | `providers/rev5/rules/fedramp-certification.md:209-284`; `providers/updating/deadlines/index.md:30` |
| 8 | Maintain | §7 obligations on Rev5 effective dates (§12). Migrating to a trust center MUST be announced to all necessary parties, with instructions left in the USDA Connect folders | CDS-CSF-TCM (`providers/rev5/rules/certification-data-sharing.md:608`) |
| 9 | Change class | Upgrading or downgrading MUST go through a new application. For an upgrade, the requirements to obtain the new certification MUST be met in advance, and a note added on 2026-10-31 bases them on each CR26 ruleset's obtain deadline. Providers SHOULD give all necessary parties at least 120 days' notice of a downgrade or cancellation. Since CR26.v33 the three rules cover both types and both paths: UCC applies to Classes A–D (its note lists upgrades from A to B, C or D), and DCC and DNP exclude Class A. Before, all three were Rev5, Agency path, Classes B–D (`changelog.md:114`) | FRC-CCL-UCC/DCC/DNP (`providers/rev5/rules/fedramp-certification.md:367-426`) |
| 10 | Exit | All providers with Rev5 Certifications "should begin planning now to transition to FedRAMP 20x" | `providers/updating/changes.md:40-42` |

## 5. Boundary and Minimum Assessment Scope

**What "boundary" means in the corpus.** The provider pages use it to name a *grouping of rulesets*. On 20x the "Boundary Rulesets" are CDS, CMU (3), MAS (5) and VDR (17). The page counts CDS as 20 and the group as 45 (`providers/20x/boundary/index.md:12-19`); CR26.v33 removed CDS-UTC-AAD and added CDS-TRC-NDA and CDS-TRC-NAA, so CDS now has 21 rules and the group 46 (`rules.py family CDS`). Rev5 uses the same four rulesets and adds CDS-CSF-TCM, for 22 CDS rules and 47 in all; its page, also older, says 21 and 46 (`providers/rev5/boundary/index.md:12-16`). According to `providers/20x/index.md:24`, these rulesets "tell you how to establish, maintain, and protect the information resources" in scope.

**Scope is set by MAS for both tracks:**

| Rule | Force | Requirement (short quote or summary) |
|---|---|---|
| MAS-CSO-IIR | MUST | Identify every information resource "likely to handle federal customer data or likely to impact the confidentiality, integrity, or availability" of it. That set "is the cloud service offering". |
| MAS-CSO-IIR notes | — | Out of scope: categories OMB excludes, and separately delivered software not run under shared responsibility (agents, clients, mobile apps). |
| MAS-CSO-FLO | MUST | Document information flows and security categories for **all** resources. Categories may vary by resource (FRC-CSO-FCP note). |
| MAS-CSO-TPR | MUST | For each third-party information resource, document usage/configuration, justification, mitigations and compensating controls, but only where MAS-CSO-IIR applies. |
| MAS-CSO-MDI | MUST | Include metadata, including metadata about federal customer data, but only where MAS-CSO-IIR applies. |
| MAS-CSO-SUP | MAY | Put non-offering materials in a package supplement. Such materials "will not be FedRAMP Certified" and MUST be clearly marked and separated. |
| CDS-CSO-SVC | MUST | Publish a service list complete enough for a customer to tell what is in and out of MAS without asking for access. |

- **Class A:** MAS-CSO-IIR and CDS-CSO-SVC apply to every class; the other MAS rules list Classes B–D only (`rules.py profile 20x A`).
- **Artifacts FedRAMP expects for each MAS rule:** a machine-readable output and a human-readable explanation of how it was derived (MAS-CSO-IIR/FLO/TPR/MDI artifacts in the JSON). CR26.v33 dropped a third artifact, "the code for the automated process" that generated the output; each rule's change record of 2026-12-01 reads "Removed unnecessary artifact specification."
- **Definitions that shape scope:** *Minimum Assessment Scope* has been a defined term since 2026-10-31: "The boundary of the assessment and FedRAMP Certification for the cloud service offering, which effectively defines the cloud service offering itself for the purposes of a FedRAMP Certification Package" (FRD-MAS, `definitions.md:891`). A *third-party information resource* is anything "not entirely included in the Minimum Assessment Scope" (`definitions.md:1322`); *federal customer data* excludes provider-generated metadata and telemetry (`definitions.md:435`).
- **Crypto (CMU) is in the boundary group:** document modules and CMVP status (CMU-CSO-CMD, MUST, Classes B–D); validated modules are MAY for A/B, SHOULD for C, MUST for D (CMU-CSO-UVM, the only CMU rule that applies to Class A). The rule also accepts "update streams" of validated modules, but a note added on 2026-10-05 says algorithms that an update stream adds and that were not previously validated "can not be considered within the scope of update stream usage under these rules"; agency tenants SHOULD default to validated modules (CMU-CSO-CAT, Classes B–D).
- **Rev5 guidance routes CM-12 and CM-12(01) to MAS** (`reference/rev5-control-guidance.md:430`, `:450`).

## 6. The Certification Package

**Minimum contents (FRC-CSO-PKG, MUST, all classes):** (1) offering information following CPO-CSO-OVR; (2) "A Security Decision Record (SDR) that includes all required information for each applicable FedRAMP Practice, following the applicable rules in the SDR Ruleset" (CR26.v33 wording; the item used to name SDR-CSO-FRR alone); (3) a real or example OCR following CCM-OCR-AVL.

| Component | Rule / force | Must contain | Format |
|---|---|---|---|
| Certification Package Overview | CPO-CSO-OVR, MUST (all classes; Class A since CR26.v33) | B–D: information required by CPO-CSO-MTD, CDS-CSO-PUB, CDS-CSO-SVC, CDS-CSO-IRP, MAS-CSO-IIR/FLO/TPR, CMU-CSO-CMD and IVV-CSO-ICP. Class A: CPO-CSO-MTD, CDS-CSO-PUB, CDS-CSO-SVC, CDS-CSO-IRP and MAS-CSO-IIR. For Rev5 it replaces the SSP (excluding appendices) (`providers/rev5/rules/certification-package-overview.md:77`) | Human-readable **and** JSON |
| CPO metadata | CPO-CSO-MTD, MUST (all classes) | Name, title and contact of the accountable official; version; date/time of last update; source of update | — |
| Assessment summary | CPO-CSO-OSA | B/C/D: MUST include the assessor's overall summary (per IVV-IAS-OSA). Class A: no longer applies (it was MAY before CR26.v33) | — |
| Security Decision Record | SDR-CSO-FRR, MUST (all classes; Class A since CR26.v33) | For each applicable rule: how it is implemented, or why not and the resulting risk to customers (a partial implementation needs both). B–D add verification; validation; independent verification; independent validation; responses to IVV comments; rule-specific artifacts. Class A adds a fully resolvable link to any supporting document it references | Human-readable **and** JSON |
| SDR metadata | SDR-CSO-MTD, MUST | Version; date/time of last update; source of update | — |
| 20x additions | SDR-CSX-KSI, SDR-CSX-KMT | KSI summaries and metrics (§8) | JSON schema |
| Rev5 additions | SDR-CSF-CTF, MUST | Per control: ODP values; status (Implemented / Partially Implemented / Planned / Alternative Implementation / Not Applicable); mechanisms, including inheritance; verification; validation; independent V&V; responses; artifacts | — |
| Policies index | CDS-CSO-IRP, MUST | Name, file, summary, word count, version, last update and related practices for each policy/procedure | Human- **and** machine-readable reference |
| Secure Configuration Guide pointer | SCG-CSO-AUP, MUST (B–D) | How to obtain and use the SCG | — |
| Class A | FRC-CLA-KSI, MUST | The SDR covers each rule that applies to Class A (FedRAMP's 20x Class A provider profile lists 71: `rules.py profile 20x A`), plus 3 required and any 5 optional KSIs. It replaces FRC-CLA-MFR (removed in CR26.v33), which asked for artifacts or an information mapping for each rule and each of the 7 KSIs it listed. MFR's warning that "just saying 'see SOC 2 report' is not particularly helpful" is now a Class A note on SDR-CSO-FRR | — |

**FedRAMP JSON schemas that providers use** (FRC-CSO-JSN makes validation a MUST whenever a rule carries a schema; a note calls them "lightweight and flexible". Since 2026-10-05 the rule also says "public JSON data MUST be supplied in a manner compatible with modern web frameworks", listing CORS that lets other domains read the data and headers that set `Content-Type` to `application/json` and `X-Content-Type-Options: nosniff`):

| Schema file (`https://fedramp.gov/schemas/…`) | Attached to |
|---|---|
| `fedramp-certification-package-overview-schema-2026-06-24.json` | FRC-CSO-PKG, CPO-CSO-OVR, CDS-CSO-PUB, CDS-CSO-SVC, CDS-CSO-UTC, MAS-CSO-TPR, SCG-CSO-RSC |
| `fedramp-security-decision-record-schema-2026-06-24.json` | SDR-CSO-FRR, SDR-CSX-KSI, SDR-CSX-KMT |
| `fedramp-ongoing-certification-report-schema-2026-06-24.json` | CCM-OCR-AVL |
| `fedramp-significant-change-notifications-schema-2026-06-24.json` | SCN-CSO-EVA, SCN-CSO-INF, SCN-CSO-HRM |
| `fedramp-incident-report-schema-2026-06-24.json` | IEC-CSO-IIR, IEC-CSO-OIR, IEC-CSO-FIR, IEC-CSO-EFI |
| `fedramp-vulnerability-detail-report-schema-2026-06-24.json` | VER-RPT-PER, VER-RPT-VDT |
| `fedramp-accepted-vulnerability-info-schema-2026-06-24.json` | VER-RPT-AVI |
| `fedramp-historical-ver-activity-schema-2026-06-24.json` | VER-TFR-MRH (SHOULD for B–D; it was MAY for A until CR26.v33) |

**Other machine-readability rules:** automation MUST keep human- and machine-readable formats consistent (CDS-CSO-CBF); FedRAMP-compatible trust centers MUST give documented programmatic access to all data, human-readable materials included (CDS-TRC-PAC; the CDS-TRC rules list Classes B–D); SCNs and audit records MUST be human-readable and JSON (SCN-CSO-HRM); the availability service MUST be human- and machine-readable for B–D and SHOULD be for A (CDS-CSO-AVR).

**Keeping the package current:**

| Track | Rule | Class A | Class B | Class C | Class D |
|---|---|---|---|---|---|
| 20x | CPO-CSX-CPM | SHOULD, every 3 months | MUST, monthly | MUST, every 2 weeks | MUST, weekly |
| Rev5 | CPO-CSF-CPM | n/a | MUST, yearly | MUST, yearly | MUST, every six months |

The CPO-CSF-CPM note calls the yearly Rev5 cadence the "poorest worst case".

## 7. Ongoing obligations with clocks

Class A keeps only part of this section. Each subsection says which rules apply to it; no SCN, VER or Quarterly Review rule does (`rules.py profile 20x A`).

### 7a. Collaborative Continuous Monitoring (CCM)

| Rule | Force | Obligation | Clock |
|---|---|---|---|
| CCM-OCR-AVL | MUST (all classes; Class A by the rule's own flag since CR26.v33) | OCR to all necessary parties covering changes to certification data, planned changes, accepted vulnerabilities, transformative changes, updated recommendations, agencies directly using the offering, reportable incidents (or an attestation of none) and lessons learned. Items apply "if applicable". The Class A list leaves out accepted vulnerabilities and transformative changes | every 3 months |
| CCM-OCR-NRD | MUST | Publish the next OCR target date with the public data | ongoing |
| CCM-OCR-FBM / CCM-OCR-AFS | MUST | Asynchronous feedback channel, plus an anonymized feedback summary as an addendum or in the next OCR | per OCR |
| CCM-OCR-SOR | SHOULD | Spread the 3-month cycle away from quarter boundaries | — |
| CCM-QTR-MTG | B SHOULD · C/D MUST (Class A, MAY until CR26.v33, is no longer covered) | Synchronous Quarterly Review open to all necessary parties | every 3 months |
| CCM-QTR-REG / CCM-QTR-NRD | MUST | Registration link or calendar file; publish the next review date | — |
| CCM-QTR-SAR | SHOULD | Hold the review 3–10 business days after the OCR | 3–10 bizdays |
| CCM-OCR-LSI / CCM-QTR-NID | MUST NOT | No irresponsible disclosure of sensitive information | — |

The OCR and Quarterly Review subsets list Classes B–D. For Class A, four OCR rules apply by their own flags: CCM-OCR-AVL and CCM-OCR-NRD (MUST), CCM-OCR-LSI (MUST NOT) and CCM-OCR-RPS (MAY). The other CCM rules above do not apply to Class A.

Rev5 CCM maintain date: 2027-04-02; grace ends 2027-10-01 (`providers/updating/deadlines/rev5.md:36`).

### 7b. Significant Change Notification (SCN)

**Decision order** (SCN-CSO-EVA, MUST): significant change? → class change ("requires a new assessment and cannot be done under" SCN) → routine recurring? → transformative? → otherwise adaptive. Its artifact asks for at least one example per change type; fictitious examples are acceptable.

| Change type (definition) | Rule | Force | Clock |
|---|---|---|---|
| Routine recurring (`definitions.md:1215`) | SCN-RTR-NNR | SHOULD NOT notify | exempt |
| Adaptive (`definitions.md:57`) | SCN-ADP-NTF | MUST | within **10 business days after finishing**, including a summary of new risks |
| Transformative (`definitions.md:1359`): initial plans | SCN-TRF-NIP (`providers/{20x,rev5}/rules/significant-change-notification.md:436`) | MUST | **≥30 business days before** starting |
| Transformative: final plans | SCN-TRF-NFP (`:459`) | MUST | **≥10 business days before** starting |
| Transformative: after finishing | SCN-TRF-NAF (`:482`) | MUST | within **5 business days** |
| Transformative: after verification | SCN-TRF-NAV (`:505`) | MUST | within **5 business days** after completing verification, assessment and/or validation; include the security assessment report if applicable |
| Transformative: documentation | SCN-TRF-UPD (`:532`) | MUST | within **30 business days** after finishing. Covers service docs and Marketplace info, not the package |
| Transformative: third-party review | SCN-TRF-TPR (`:557`) | SHOULD | before starting, if human validation is needed |
| Emergency | SCN-CSO-EMG | MAY skip advance notice | Providers MUST follow relevant procedures, notify all necessary parties, retroactively supply SCN materials, and complete appropriate assessment after the incident |

**Supporting obligations (all MUST):** SCN-CSO-INF sets the required fields (FedRAMP ID, assessor, related vulnerability, type and rationale, description, reason, customer impact, plan and timeline, impact analysis, approver); SCN-CSO-MAR requires auditable evaluation records available to FedRAMP on request; SCN-CSO-HIS requires **12 months** of history. FedRAMP MAY impose delays or advance approval under a Corrective Action Plan (SCN-FRP-CAP, `reference/significant-change-notification.md:56`).

### 7c. Vulnerability Detection and Response (VDR) and Vulnerability Evaluation and Reporting (VER)

**Scope of VDR:** "An out-of-date control statement in the Security Decision Record is a vulnerability" (VDR-CSO-DET danger text), and VDR process failures MUST be treated as vulnerabilities (VDR-CSO-FAV). On Classes B–D, every detected vulnerability MUST be evaluated for likely exploitability (VER-EVA-ELX), internet-reachability (VER-EVA-EIR) and a PAIN rating N0–N5 for the likely potential agency impact (VER-EVA-EPA; N0, "extremely unlikely to have any adverse effects on agencies", was added on 2026-10-05); exploitation MUST be assumed automatable absent contrary evidence (VER-EVA-AIA).

| Rule | Force | Clock |
|---|---|---|
| VER-TFR-MHR | MUST | Human-readable activity report to all necessary parties **at least monthly** |
| VER-RPT-PER / VER-RPT-VDT / VER-RPT-AVI | MUST | Persistent reporting of all activity, with the listed per-vulnerability fields and separate accepted-vulnerability fields. Since CR26.v33, VER-RPT-PER says providers "MUST responsibly report" |
| VER-TFR-MAV | MUST | Anything not fully mitigated or remediated **within 192 days of evaluation** becomes an accepted vulnerability |
| VDR-TFR-NMV | MUST (B–D) | Verify and validate non-machine resources **every 3 months**. The rule excludes Class A, although its 2026-12-01 change record reads "Changed Class A to SHOULD" |
| VDR-TFR-MVX (20x) | A SHOULD monthly · **B MUST 7 days · C MUST 3 days · D MUST 3 days** | Machine-resource verification and validation. CR26.v33 added the Class D variant as a placeholder |
| VDR-TFR-MVF (Rev5) | B SHOULD monthly · **C/D MUST monthly** | Machine-resource verification and validation |
| VER-TFR-EVU | SHOULD | Evaluate within 7 days (B), 5 (C), 2 (D). CR26.v33 dropped the 14-day Class A variant |
| VDR-TFR-PDD | SHOULD | Scan drift-prone resources every 3 months (A), monthly (B), 14 days (C), 7 days (D) |
| VDR-TFR-PCD | SHOULD | Scan resources not prone to drift every 6 months (A/B) or monthly (C/D) |
| VDR-TFR-PSD | SHOULD | Scan representative samples every 14 days (A), 7 (B), 3 (C), 1 (D) |
| VDR-TFR-KEV | SHOULD | Remediate KEVs by the CISA catalog due dates (BOD 26-04) |
| VER-TFR-MRH | B–D SHOULD (A MAY until CR26.v33) | JSON history, updated monthly (B), every 14 days (C), every 7 days (D) |
| VER-TFR-IRI | B MAY · C/D SHOULD (A MAY until CR26.v33) | Treat internet-reachable LEV with PAIN above 3 as a reportable incident |
| VER-TFR-NRI | B/C MAY · D SHOULD (A MAY until CR26.v33) | Treat non-internet-reachable LEV with PAIN 5 as a reportable incident |

**Class A:** VDR-CSO-DET, VDR-CSO-RES and VDR-CSO-FAV are MUST, VDR-CSO-MSP and VDR-CSO-AKE SHOULD NOT, VDR-CSO-SIR MAY, and VDR-TFR-PDD/PCD/PSD/PVR/RMN/KEV/MVX SHOULD. VDR-CSO-DFR, VDR-CSO-ADT, VDR-CSO-DAC and VDR-TFR-NMV exclude Class A, and no VER rule applies to it (`rules.py profile 20x A`).

**VDR-TFR-PVR mitigation targets.** These are **SHOULD** for every class. Days are counted from evaluation. Each cell gives IRV+LEV / non-IRV+LEV / not-LEV. PAIN N1 has no timeframe, and the tables have no row for N0. Since CR26.v33 the Class A statement has no table: Class A SHOULD act "within appropriate timeframes" (VDR-TFR-PVR). Class A shared the Class B column until then.

| PAIN | Class B | Class C | Class D |
|---|---|---|---|
| N5 | 4 / 8 / 32 | 2 / 4 / 16 | 12 hours / 1 / 8 |
| N4 | 8 / 32 / 64 | 4 / 8 / 64 | 2 / 8 / 32 |
| N3 | 32 / 64 / 192 | 16 / 32 / 128 | 8 / 16 / 64 |
| N2 | 96 / 160 / 192 | 48 / 128 / 192 | 24 / 96 / 192 |

### 7d. Incident Evaluation and Communication (IEC)

**How the clock starts:** incident identified → reportability evaluated (IEC-CSO-EFR, MUST; "reportable" = affects or is likely to affect confidentiality or integrity of federal customer data) → PAIN estimated (IEC-CSO-EFI, SHOULD) or defaulted to 5 (IEC-CSO-DPR, MUST) → reporting clock starts (`providers/20x/rules/incident-evaluation-and-communication.md:41-44`).

**Where reports go** (notification blocks): FedRAMP at `fedramp_security@fedramp.gov`; agency customers via each agency's procedure; all necessary parties via a trust center or USDA Connect update. Since release 2026.11.02.01 the JSON marks that third notification `optional` for the Initial, Ongoing and Final reports (`changelog.md:30-32`); the rendered pages do not show the flag.

| Report | Class A | Class B | Class C | Class D |
|---|---|---|---|---|
| Initial (IEC-CSO-IIR) | **SHOULD**: N3–5 6 h; N1–2 1 bizday | **MUST**: N3–5 6 h; N1–2 1 bizday | **MUST**: N3–5 1 h; N2 24 h; N1 1 bizday | **MUST**: N3–5 15 min; N1–2 1 h |
| Ongoing (IEC-CSO-OIR) | **SHOULD**: 1 bizday | **MUST**: 1 bizday | **MUST**: N3–5 6 h; N2 24 h; N1 1 bizday | **MUST**: N3–5 3 h; N2 6 h; N1 24 h |
| Final (IEC-CSO-FIR), once resolved | **MUST**: 3 bizdays | **MUST**: 3 bizdays | **MUST**: N3–5 6 h; N1–2 1 bizday | **MUST**: N3–5 3 h; N2 6 h; N1 24 h |

- Automated reporting is SHOULD for Classes B–D (IEC-CSO-AIR); the rule excludes Class A.
- Class A: IEC-CSO-EFR, IEC-CSO-DPR and IEC-CSO-FIR are MUST; IEC-CSO-IIR, IEC-CSO-OIR and IEC-CSO-EFI are SHOULD (`rules.py profile 20x A`). Since CR26.v33 the IEC provider subset lists Classes A–D, so DPR and EFI now apply to Class A as well.
- FedRAMP MUST periodically review how providers are implementing IEC. Where a provider is unaware of the rules or lacks proper procedures, FedRAMP requests a Corrective Action Plan and allows a 3-month grace period (IEC-FRP-ORV, `reference/incident-evaluation-and-communication.md:85`).
- Rev5 IEC grace ends 2027-06-01 (`providers/updating/deadlines/rev5.md:32`).

### 7e. Other clocks

| Family | Rule | Force | Obligation / clock |
|---|---|---|---|
| CDS | CDS-UTC-AAD | removed in CR26.v33 | Was: notify FedRAMP (via form) **within 5 business days** of denying an agency access request. FedRAMP's changelog: "Providers no longer have to notify FedRAMP when they deny an agency access request" (`rules/CHANGELOG.yml:23`) |
| CDS | CDS-CSO-FRC | MUST | Publish FedRAMP Certification Reports **within 2 weeks** of receipt |
| CDS | CDS-TRC-ACL | MUST (B–D) | Log access and keep access summaries **≥6 months** |
| CDS | CDS-CSO-AVR | A SHOULD · B–D MUST | Availability history covering **≥30 days**, reachable even when the offering is down |
| CDS | CDS-CSO-HAD | A MAY · B–D MUST | Snapshots aligned to each OCR, kept for the life of the certification. A note says snapshots need not be reconstructed for periods before the first OCR. Class A was added as MAY in CR26.v33 |
| CDS | CDS-TRC-USH | MUST (B–D) | Share with all necessary parties "without interruption" (no manual approval each time) |
| IVV | IVV-CSO-FIA | B–D MUST (A MAY until CR26.v33, now not covered) | FedRAMP independent assessment **at least once per year** |
| IVV | IVV-CSX-AIA (20x) | A MUST meet the alternative framework's expectations, with no separate FedRAMP independent assessment · B–D MUST include all KSIs yearly | yearly |
| IVV | IVV-CSF-AIA / MCA / ACF (Rev5) | MUST | Named controls yearly; **all** controls within 3 years; prior negative findings in the next assessment |
| AFC | AFC-CSO-CRA | MUST | Complete required actions in Emergency and Emergency Test messages within the timeframe the message gives. AFC-FRP-ERT (a FedRAMP obligation) gives default timeframes "to provide an estimated resolution time": D within 12 h; C by 3 p.m. ET on the 2nd business day; B the 3rd; A the 5th (`reference/addressing-fedramp-communication.md:156`) |
| AFC | AFC-CSO-NOC | MUST | Notify FedRAMP **immediately** of any change to the FedRAMP Security Inbox address. Since CR26.v33, if the inbox is publicly listed in the CDS-CSO-PUB information, updating that information is enough and FedRAMP updates its record automatically; otherwise use the form "[CSPs] Security Inbox Email Change - Significant Change Notification" (it was the form "[CSP] Notification of Changes") |
| AFC | AFC-CSO-INB/TFG/RCV/EMR | MUST | Keep the inbox; treat @fedramp.gov and @gsa.gov mail as FedRAMP; no CAPTCHA or portal barriers; route Emergency messages to a senior security official |
| AFC | AFC-CSO-IMA / AFC-CSO-ACK | SHOULD | Act on Important messages; acknowledge receipt automatically |
| SCG | SCG-CSO-RSC | MUST (B–D) | Maintain an SCG covering top-level admin account access and security settings. Privileged-account settings are "Recommended" |
| SCG | SCG-CSO-PUB, SCG-CSO-SDF, SCG-ENH-* | SHOULD (B–D) | Public guide, secure defaults, compare/export/API, machine-readable guidance, version history |
| MKT (pre-cert) | MKT-IIP-DCP / MKT-IIP-DLA | MUST | Progress updated **at least quarterly**; **within 2 years** of initial listing, apply for certification or schedule an Initial FedRAMP Assessment (DLA's CR26.v33 wording). DLA's corrective action still says the listing is removed if no Class B, C or D assessment is scheduled within 2 years |

The AFC provider subset lists Classes A–D since CR26.v33, so every AFC row above applies to Class A as well; the CDS-TRC and SCG rows do not.

## 8. Key Security Indicators in 20x

- **What they are for.** The KSI overview says 20x asks providers "to demonstrate desired security capabilities instead of telling them to meet specific security requirements" (`providers/20x/key-security-indicators/index.md:14-15`). A minimum set of information for each KSI belongs in the SDR (`:39-41`).
- **How to approach them.** KSIs are not to be treated as traditional compliance (`:43-47`). FedRAMP does "not mandate specific numbers or implementations in most cases" (`:67-72`).
- **10 themes, 46 indicators** (`rules.py ksi`; `reference/key-security-indicators.md`): CED 1, CMT 4, CNA 8, IAM 6, INR 3, MLA 5, PIY 5, RPL 4, SCR 2, SVC 8. Each KSI record maps to SP 800-53 controls.
- **Class A MUST address the 3 required KSIs and any 5 optional KSIs of its choice in its SDR** (FRC-CLA-KSI, new in CR26.v33). The 3 required are KSI-CMT-LMC, KSI-CNA-RNT and KSI-SVC-SIN, the only KSIs that are MUST for every class; the other 43 are MAY at Class A (`rules.py ksi --class A`). FedRAMP's changelog names them "Logging Changes, Restricting Network Traffic, and Securing Information" (`rules/CHANGELOG.yml:8`). This replaces the 7 KSIs that FRC-CLA-MFR named (KSI-CMT-LMC, KSI-CNA-RNT, KSI-CED-RAT, KSI-IAM-AAM, KSI-IAM-APM, KSI-INR-RIR, KSI-SVC-SIN), which the Class A reference still lists (`reference/20x/a/key-security-indicators.md:21-183`). MFR's 2026-07-14 note (the KSIs are required even if the provider later plans Rev5 Program Certification) and its 2026-10-31 addition of SDR-CSX-KSI (`changelog.md:26`) went with it; SDR-CSX-KSI now applies to Class A in its own right.
- **Classes B, C and D:** CR26.v33 records each KSI's force by class. Class B has 40 MUST and 6 MAY (KSI-CNA-EIS, KSI-MLA-ALA, KSI-MLA-EVC, KSI-SVC-PRR, KSI-SVC-RUD, KSI-SVC-VCM); Classes C and D have all 46 as MUST (`rules.py ksi --class B`). The B and C reference pages list all 46 (`reference/20x/b/key-security-indicators.md`, `reference/20x/c/key-security-indicators.md`).

| Expectation | Class A | Class B | Class C | Class D |
|---|---|---|---|---|
| KSIs to address (FRC-CLA-KSI; KSI force by class) | 3 required + any 5 optional | 40 MUST, 6 MAY | all 46 MUST | all 46 MUST |
| Automated verification and validation per KSI (FRC-CSX-VVK) | not covered since CR26.v33 (was MAY) | SHOULD, ≥1 method per KSI | **MUST, ≥2 methods** | **MUST, ≥4 methods** |
| Historical metrics in the SDR (SDR-CSX-KMT) | MAY | SHOULD (MUST until 2026-10-08): 30-day summary, plus up to 1 year where available | **MUST**: same, plus all daily data, including the status of persistent validation, up to 1 year (where available) | **MUST** "significantly supersede" lower classes; specifics to be set during the 20x Phase 4 Pilot |
| Automated verification and validation of the SDR for rules (FRC-CSX-VVR) | not covered since CR26.v33 (was MAY) | SHOULD | SHOULD | SHOULD |
| KSI summaries in the SDR (SDR-CSX-KSI) | MUST (the 20x SDR subset lists Classes A–D since CR26.v33) | MUST | MUST | MUST |
| Annual assessment of all KSIs (IVV-CSX-AIA) | alternative framework; no separate FedRAMP independent assessment | MUST | MUST | MUST |

- **Metrics history at initial certification.** If the service has not been running long enough to have the required history, SDR-CSX-KMT's note says providers "will need to have mechanisms in place and agree to meet this requirement".
- **FRC-CSX-MOT is gone.** That rule asked Class C and D for at least 6 and 18 months of historical KSI metrics. FedRAMP removed it on 2026-10-08 "as duplicative with" SDR-CSX-KMT (`changelog.md:50`). SDR-CSX-KMT does not repeat those periods.
- **Scope of KSIs.** Providers of Classes B–D SHOULD apply every KSI across the whole MAS (FRC-CSX-MAS). The rule excludes Class A.

## 9. Rev5 controls

- **Baselines.** FRC-CSF-BSL (MUST) names the minimum SP 800-53 Rev. 5 controls each class's SDR must include (`providers/rev5/rules/fedramp-certification.md:460`): B = 155, C = 322, D = 409 controls and enhancements, each across 18 families. These counts were an inference from the JSON `rev5_controls_list` until CR26.v33; since then each CTL entry records, per class, whether the control is in that baseline (`rules.py control <ID>`).
- **Parameters and guidance.** Providers MUST assign every organization-defined parameter and record it in the SDR (FRC-CSF-ACP) and MUST follow the Rev5 Controls Guidance (FRC-CSF-FFG). FedRAMP "has removed most of the FedRAMP-defined 'organizational requirements'" (`providers/updating/changes.md:60-62`).
- **Where the guidance lives.** Since CR26.v33, CTL has an entry for each of the 409 baseline controls and enhancements (`rules.py info`); 79 of them carry FedRAMP guidance or parameters, the same 79 entries CTL held before. FedRAMP's changelog says the entries "expanded from 79 to 409" (`rules/CHANGELOG.yml:29`). Those 79 are rendered in `reference/rev5-control-guidance.md` and the 14 family pages under `providers/rev5/controls/`. `reference/controls/` holds the full NIST catalog of 1,014 active controls and enhancements in 20 families (`reference/controls/index.md:13`).
- **Many controls point straight to rule families:**

| Control(s) | Guidance says follow | Cite |
|---|---|---|
| CA-07, CM-08 | CCM, SCN, VDR, VER | `reference/rev5-control-guidance.md:308`, `:384` |
| CM-12, CM-12(01) | MAS | `:430`, `:450` |
| IR-01 through IR-09 and their listed enhancements; SR-08 | IEC | `:739`–`:1229`, `:1849` |
| RA-05 (and enhancements), RA-07, SI-02, SI-02(02), SI-04 enhancements | VDR + VER | `:1332`–`:1472`, `:1628`–`:1759` |
| SA-05 | SCG | `:1503` |
| SC-13 | CMU | `:1603` |
| SI-05 | AFC | `:1782` |

- **Annual assessment scope (Rev5).** IVV-CSF-AIA (MUST) names the controls to assess yearly (B = 35, C = 80, D = 101; each CTL entry has carried this flag per class since CR26.v33); IVV-CSF-MCA (MUST) covers every applicable control within 3 years; IVV-CSF-ACF (MUST) puts negative findings in the next assessment; IVV-CSF-PCA (SHOULD) recommends all controls every time.
- **Approach.** Controls are "not meant to be approached as paperwork" (`providers/rev5/controls/index.md:27`). FedRAMP expects "current evidence" over time (`:49-52`).

## 10. What to publish or share, and with whom

"All necessary parties" always includes FedRAMP and every agency customer using the offering (`definitions.md:147`). "All affected parties" always includes FedRAMP and directly impacted agencies (`definitions.md:113`).

| Audience | What | Rule (force) |
|---|---|---|
| **Public** | Public info in human-readable **and** JSON form: FedRAMP ID, service/deployment model, business category, UEI, sales and security contacts, product site and logo (since 2026-10-05 the logo link must display as an image in a browser), description, service list, documentation overview, trust-center landing page, next OCR date; for Classes B–D also the SCG link and the current Recognized assessor. CR26.v33 added a Class A list without those two items and moved them to the end of the B–D list, so shared items keep the same numbers in both | CDS-CSO-PUB (MUST) |
| Public | Service list with security categories | CDS-CSO-SVC (MUST) |
| Public | Next Quarterly Review date | CCM-QTR-NRD (MUST; B–D) |
| Public | Updated service documentation after a transformative change | SCN-TRF-UPD (MUST; B–D) |
| Public | Secure Configuration Guide | SCG-CSO-PUB (SHOULD; B–D) |
| Trust center or website (pre-cert) | Progress against documented goals and milestones, updated at least quarterly | MKT-IIP-DCP (MUST) |
| Public (optional) | Package content, OCR content, QR recordings (with agency information removed), QR content, vulnerabilities, each where disclosure is unlikely to cause harm | CDS-CSO-RPS, CCM-OCR-RPS, CCM-QTR-SRR, CCM-QTR-SCR, VER-RPT-RPD (MAY) |
| **All necessary parties** | Certification data (stored and shared through a FedRAMP-compatible trust center: CDS-CSO-UTC is MUST for B–D and MAY for Class A); OCRs; Quarterly Reviews (a synchronous meeting); historical snapshots; availability service ("may be separate from the trust center"); SCNs (as a Certification Data update); vulnerability reports (which VER-RPT-PER makes Certification Data); Class A external-assessment materials | CDS-CSO-UTC, CCM-OCR-AVL, CCM-QTR-MTG, CDS-CSO-HAD, CDS-CSO-AVR, SCN-ADP-NTF/SCN-TRF-*, VER-TFR-MHR, VER-RPT-PER, FRC-CLA-EAM |
| All necessary parties | Advance notice of a downgrade or cancellation | FRC-CCL-DNP (SHOULD, 120 days; B–D) |
| **All affected parties** | Incident reports | IEC-CSO-IIR/OIR (MUST for B–D) / FIR (MUST for all) |
| **FedRAMP directly** | Application form; listing form; inbox change form (only when the inbox is not publicly listed under CDS-CSO-PUB); initial package; SCN audit records on request; trust-center access inventory on request. The agency-access denial form went with CDS-UTC-AAD, which CR26.v33 removed | FRC-APP-AFC, MKT-CSO-PML, AFC-CSO-NOC, FRC-CSO-PKG, SCN-CSO-MAR, CDS-TRC-AAI (all MUST) |
| All necessary parties (Rev5) | Trust-center migration notice (FedRAMP at info@fedramp.gov; agencies through their security contacts), plus instructions in the existing USDA Connect folders | CDS-CSF-TCM (MUST) |
| **Agencies on request** | Access to the Certification Package | CDS-UTC-AGA (SHOULD) |
| Agencies on request | Their own access-log information | CDS-TRC-ACL (SHOULD; B–D) |
| **Assessors** | Evidence of implementation and effectiveness | IVV-CSO-SEI/SEE (MUST) |
| Assessors | Technical explanations | IVV-CSO-STE (SHOULD) |

**Guardrails and discretion:**
- Certification data MUST be sufficient for agency decisions but SHOULD NOT include exploit-enabling detail (CDS-CSO-RIS).
- A provider may deny an agency's access request as a business decision (`agencies/use/packages/index.md:27`). That page adds that the provider must notify FedRAMP, which was CDS-UTC-AAD. CR26.v33 removed the rule: "Providers no longer have to notify FedRAMP when they deny an agency access request" (`rules/CHANGELOG.yml:23`).
- Trust centers MUST NOT require FedRAMP to accept an agreement on behalf of GSA to access Certification Data, "this includes non-disclosure agreements, terms of service, license agreements, or any other agreement" (CDS-TRC-NDA). They SHOULD NOT require agency representatives to accept one on behalf of their agency (CDS-TRC-NAA); its note says an agreement may sometimes be legally required or appropriate. Both rules are new in CR26.v33 and list Classes B–D.
- Class A: CDS-CSO-UTC is MAY, but its note says "Some sort of trust center is still necessary", and the Class A public information includes a link to a trust center landing page (CDS-CSO-PUB). The CDS-TRC rules, which define a FedRAMP-compatible trust center, list Classes B–D. CDS-CSO-HAD is MAY at Class A and CDS-CSO-PSM excludes it.
- The CDS-UTC rules do not apply to providers still using USDA Connect (`providers/20x/rules/certification-data-sharing.md:543`).
- Existing self-managed Rev5 Class D repositories must move to a trust center by Aug 1, 2027 (`agencies/use/packages/index.md:41`).

## 11. Third parties and accountability

- **The core rule.** FRC-CSO-MRA (MUST), verbatim: "Providers MUST maintain responsibility and accountability for the accuracy and completeness of all information in the FedRAMP Certification Package, especially when they engage a third party (such as an independent assessor, advisory service, or external tools) to supply information on their behalf." (`providers/20x/rules/fedramp-certification.md:133`)
- **Applications.** Providers MUST NOT use any third party, including an independent assessment service, to apply on their behalf. Third parties MAY help prepare the materials (FRC-APP-NTP notes).
- **Legal exposure.** Providers are "***entirely*** responsible" for the accuracy of information they give FedRAMP and agencies. Indications of false claims are referred to the Department of Justice (`responsibilities/providers.md:17-19`). Providers also bear all costs, including assessors (`:15`).
- **Advisors.** An advisor claiming it can "produce artifacts and meet ongoing requirements on your behalf" is "misrepresenting" FedRAMP (`providers/start/advisor.md:46-48`). FedRAMP lists advisors without quality review (`:25-27`).
- **Assessor independence.** Assessors MUST NOT perform a FedRAMP independent assessment of an offering within 2 years after supplying advisory or consulting services for it, unless FedRAMP publishes a specific exception for a limited pilot or other explicitly scoped process (REC-IAS-SEP, `reference/fedramp-recognition.md:376`); the obligation is the assessor's, and _inference:_ providers should not plan to use their advisor as their assessor. FedRAMP MUST NOT accept attestations from assessors that are not FedRAMP Recognized (REC-FRP-RAO). Providers MAY take assessor advice unless it is likely to compromise objectivity (IVV-CSO-RAA).
- **Third-party resources inside the service.** MAS-CSO-TPR (MUST) covers documentation and mitigation. Reliance on third-party infrastructure or platform services that are not FedRAMP Certified is one of the listed factors in how long Initial Implementation takes (`providers/implement/index.md:26-32`).
- **Quarterly Reviews.** Providers SHOULD NOT invite third parties unless they are relevant; the provider's assessor counts as relevant by default (CCM-QTR-RTP).
- **Contracts.** Providers must avoid any agency contract term that prevents them from following FedRAMP rules, "unless they are willing to lose their FedRAMP Certification" (`responsibilities/providers.md:31`).

## 12. Effective dates by track

| Family | 20x obtain / maintain / grace ends | Rev5 obtain / maintain / grace ends |
|---|---|---|
| AFC | 2026-01-05 / 2026-01-05 / 2026-07-01 | same |
| SCG | 2026-03-01 / 2026-03-01 / 2026-07-01 | same |
| MKT | 2026-07-04 (all dates) | same |
| VDR, VER | 2026-12-07 / 2026-12-07 / 2027-03-07 | same |
| CCM | 2026-07-04 / 2027-01-01 / next assessment after 2027-01-01 | 2027-01-01 / 2027-04-02 / 2027-10-01 |
| CDS | 2026-07-04 / 2027-01-01 / next assessment | 2027-01-01 / 2027-08-01 / 2028-02-01 |
| CPO | same pattern as CDS | 2027-01-01 / 2027-07-01 / next assessment after 2027-07-01 |
| SDR | same pattern as CDS | 2027-01-01 / 2027-08-01 / next assessment after 2027-08-01 |
| CMU, IEC, SCN | same pattern as CDS | 2027-01-01 / 2027-01-01 / 2027-06-01 |
| FRC, IVV, MAS | same pattern as CDS | 2027-01-01 / 2027-01-01 / next assessment after 2027-01-01 |

Sources: `providers/updating/deadlines/20x.md:25-39`, `providers/updating/deadlines/rev5.md:25-39`.

**Program-wide milestones:**
- **Jan 1, 2027:** 20x certified offerings MUST follow all applicable 2026 rules, or FedRAMP requests corrective action (`providers/updating/deadlines/index.md:31`).
- **Feb 1, 2028:** all grace periods end. Offerings not fully following the rules "will lose their FedRAMP Certification" (`:33`). There are "no extensions" past a grace period (`:48-53`).
- **Dec 31, 2028:** all 2026 Practices expire (`:62`).

## 13. 15 common ways providers fall out of compliance

_Inference:_ each item below is derived from a MUST rule with a clock or a standing condition. The rule text is authoritative.

1. **Missed OCR.** No Ongoing Certification Report within 3 months, or one missing required items (CCM-OCR-AVL).
2. **Stale public dates.** Next OCR or Quarterly Review date not published or out of date (CCM-OCR-NRD, CCM-QTR-NRD).
3. **Class C/D skipping the Quarterly Review** (CCM-QTR-MTG).
4. **No monthly vulnerability activity report** (VER-TFR-MHR).
5. **Old vulnerabilities not reclassified.** Not (or not going to be) fully mitigated or remediated within 192 days of evaluation, yet not categorized and reported as accepted (VER-TFR-MAV, VER-RPT-AVI).
6. **Late machine-resource verification and validation.** 7 days for 20x B, 3 days for 20x C, monthly for Rev5 C/D (VDR-TFR-MVX/MVF). Or non-machine resources not checked every 3 months (VDR-TFR-NMV).
7. **Stale SDR entries left undetected.** The rules treat an out-of-date SDR statement as a vulnerability (VDR-CSO-DET), and failures of the VDR process itself as vulnerabilities too (VDR-CSO-FAV).
8. **Late or missing incident reports.** Initial or ongoing reports missed on B–D offerings, with the PAIN 5 clock applying when no rating was made (IEC-CSO-IIR/OIR/DPR); or, for any class, no Final Incident Report (IEC-CSO-FIR).
9. **Transformative change without 30- and 10-business-day advance notice,** or missing the 5-, 5- and 30-business-day follow-ups (SCN-TRF-NIP/NFP/NAF/NAV/UPD).
10. **Adaptive change reported more than 10 business days after finishing,** or with no auditable evaluation record (SCN-ADP-NTF, SCN-CSO-MAR). The rules also require 12 months of notification history (SCN-CSO-HIS).
11. **Package not maintained on schedule** (monthly, 2-weekly or weekly for 20x B/C/D; yearly or 6-monthly for Rev5) (CPO-CSX-CPM, CPO-CSF-CPM).
12. **Annual independent assessment lapses for B–D** (IVV-CSO-FIA). This includes 20x assessments that leave out any KSI, and Rev5 assessments that miss required or previously failing controls (IVV-CSX-AIA, IVV-CSF-AIA/MCA/ACF). _Inference:_ for 20x Class A, the alternative-framework assessment (e.g., SOC 2 Type II) must stay current (FRC-CLA-ASF, IVV-CSX-AIA).
13. **Emergency or Emergency Test message not actioned in time,** or inbox address changed without telling FedRAMP immediately (AFC-CSO-CRA, AFC-CSO-NOC).
14. **Trust-center failures:** access logs kept under 6 months; manual gating that interrupts access; no programmatic access; FedRAMP asked to accept an agreement, such as an NDA, before it can see Certification Data (CDS-TRC-ACL/USH/PAC, CDS-TRC-NDA; Classes B–D). Until CR26.v33 this item also covered denying an agency access without notifying FedRAMP within 5 business days (CDS-UTC-AAD, now removed).
15. **Public-information drift.** CDS-CSO-PUB data stale, or human and JSON versions disagree (CDS-CSO-PUB, CDS-CSO-CBF); FedRAMP ID missing from reports and notifications (CDS-CSO-FID); Certification Reports not posted within 2 weeks (CDS-CSO-FRC).

**Consequences named in the corpus:**
- Corrective action is requested during the grace period, and certification is revoked with public notice once the grace period ends (`providers/updating/deadlines/index.md:45-53`).
- Failing a MUST is "a vulnerability likely requiring corrective action and/or the denial of initial or ongoing FedRAMP Certification" (`definitions.md:898`).
- An Implementation-phase listing is removed if no assessment is scheduled within 2 years (MKT-IIP-DLA's corrective action). Since CR26.v33 the rule itself also accepts an application for certification within those 2 years; the corrective action was not reworded.

## Where to look

| Question type | File(s) | Command |
|---|---|---|
| Which profile, type, path or class? | `providers/start/{type,path,class}.md`; `definitions.md:277-311` | `rules.py rule FRC-CSO-FCP FRC-CSO-POP` |
| Class A entry criteria and rules | `providers/20x/rules/fedramp-certification.md:186-358`; `reference/20x/a/` (both predate CR26.v33 and still show FRC-CLA-MFR/RFR/OFR/IVV) | `rules.py profile 20x A`; `rules.py rule FRC-CLA-ASF FRC-CLA-EAM FRC-CLA-KSI`; `rules.py ksi --class A` |
| Applying and FedRAMP review | `providers/implement/get-certified.md`; `providers/{20x,rev5}/rules/fedramp-certification.md` | `rules.py search "^" --family FRC --brief` |
| Lost Sponsor / Ready conversion | `providers/start/path.md:56-97` | `rules.py rule FRC-CSF-RDY` |
| Marketplace listing | `providers/implement/marketplace/`; `providers/20x/rules/marketplace-listing.md` | `rules.py search "" --family MKT --affects Providers` |
| Scope, boundary, third-party resources | `providers/{20x,rev5}/boundary/index.md`; `providers/{20x,rev5}/rules/minimum-assessment-scope.md` | `rules.py family MAS` |
| Package contents and schemas | `providers/{20x,rev5}/rules/certification-package-overview.md`; `providers/{20x,rev5}/rules/security-decision-record.md` | `rules.py rule FRC-CSO-PKG CPO-CSO-OVR SDR-CSO-FRR FRC-CSO-JSN` |
| OCR and Quarterly Review cadence | `providers/{20x,rev5}/rules/collaborative-continuous-monitoring.md` | `rules.py family CCM` |
| Significant change type and clocks | `providers/{20x,rev5}/rules/significant-change-notification.md`; `definitions.md:57`, `:1215`, `:1359` | `rules.py family SCN`; `rules.py define "adaptive change"` |
| Vulnerability timeframes and PAIN | `providers/{20x,rev5}/rules/vulnerability-detection-and-response.md:300-568`; `providers/{20x,rev5}/rules/vulnerability-evaluation-and-reporting.md` | `rules.py rule VDR-TFR-PVR VER-TFR-MAV` (prints the per-class PAIN timeframe tables) |
| Incident reporting clocks | `providers/{20x,rev5}/rules/incident-evaluation-and-communication.md:122-499` | `rules.py family IEC` |
| Trust center and data sharing | `providers/20x/rules/certification-data-sharing.md:412-577`; `providers/rev5/rules/certification-data-sharing.md:413-608`; `agencies/use/packages/index.md` (the pages predate CR26.v33: they still show CDS-UTC-AAD and lack CDS-TRC-NDA and CDS-TRC-NAA) | `rules.py family CDS` |
| KSIs | `providers/20x/key-security-indicators/`; `reference/key-security-indicators.md` | `rules.py ksi [KSI-XXX]`; `rules.py ksi --class <A-D>`; `rules.py rule FRC-CLA-KSI FRC-CSX-VVK SDR-CSX-KMT` |
| Rev5 controls and parameters | `providers/rev5/controls/`; `reference/rev5-control-guidance.md`; `reference/controls/` | `rules.py control <ID>`; `rules.py rule FRC-CSF-BSL IVV-CSF-AIA` |
| Annual assessment scope | `providers/{20x,rev5}/rules/independent-verification-and-validation.md` | `rules.py family IVV` |
| FedRAMP inbox and emergency messages | `providers/{20x,rev5}/rules/addressing-fedramp-communication.md`; `reference/addressing-fedramp-communication.md:156` | `rules.py family AFC` |
| Deadlines and grace periods | `providers/updating/deadlines/{index,20x,rev5}.md`; `timeline.md` | `rules.py dates [--family X]` |
| Old term → new term | `providers/updating/changes.md:29-34`; `definitions.md` | `rules.py define "<term>" --anywhere` |
| Everything a provider owes | `providers/{20x,rev5}/rules/` | `rules.py profile <type> <class>` (FedRAMP's provider profile, e.g. `20x A`, `rev5 D`); `rules.py party Providers [--full]`; `rules.py search "" --affects Providers --force MUST --track 20x --class B` |
| What changed recently | `changelog.md` (to release 2026.11.02.01); `rules/CHANGELOG.yml` (CR26.v33) | `rules.py changed --since 2026-08-01` (a removed rule leaves no change record) |
