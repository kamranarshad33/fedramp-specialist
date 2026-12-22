# Agency and FedRAMP Program Roles

_Verified against rules CR26.v33 and the 2026-12-18 markdown snapshot._

Paths are relative to `corpus/2026-markdown/`, except `rules/CHANGELOG.yml`, which is under `corpus/` and holds FedRAMP's notes for rules release CR26.v33 (2026-12-03). Rule IDs resolve with `scripts/rules.py rule <ID>`. The markdown snapshot was built from the same release (`rules.py info`); if a page and the rules JSON ever differ, the JSON governs. "Inference:" marks reasoning that goes beyond the corpus text.

## Answer first

- **Agencies authorize their own systems, not the cloud service.** FedRAMP certifies the cloud service offering. The agency authorizing official accepts risk for the agency's own use, and "should never create a standalone authorization to operate for a cloud service offering" (`agencies/use/index.md:15`, `agencies/use/index.md:21`, `AGU-USE-ABU`).
- **Presumption of adequacy is law.** A FedRAMP package "**shall** be presumed adequate" for an agency ATO (`authority/law/agencies.md:47`). Agencies MUST NOT require extra information or materials beyond FedRAMP's requirements, or require a specific Certification Type or Path, UNLESS the head of the agency (or an authorized delegate) finds a demonstrable need and notifies FedRAMP (`AGU-AGC-NAR`, `AGU-AGC-TPP`). Clarifying questions are exempt (`AGU-AGC-NAR`).
- **Three agency notifications are mandatory:** after authorizing use, send the ATO letter (`AGU-AGC-NAA`). After requesting anything beyond FedRAMP requirements, notify FedRAMP (`AGU-AGC-NAI`). If certification data would likely lead to rescinding the ATO, notify FedRAMP (`AGU-USE-NFC`). Notifying the provider in that last case is only a SHOULD (`AGU-USE-NPC`).
- **Two rules on reviewing Ongoing Certification Reports (OCRs) carry different force.** `CCM-AGM-ROR` is a MUST, scoped to Classes B/C/D, with CCM dates (20x obtain 2026-07-04, maintain 2027-01-01; Rev5 obtain 2027-01-01, maintain 2027-04-02; `agencies/rules/collaborative-continuous-monitoring.md:17-29`). `AGU-USE-ROR` is a SHOULD for Classes A–D, effective 2026-07-04. Always cite both (see Gaps).
- **Agency vulnerability review is SHOULD-level and scoped to Classes B/C/D.** Agencies SHOULD review vulnerability reports at intervals that match the ATO's risk (`VER-AGM-RVR`; obtain/maintain 2026-12-07, grace 2027-03-07). FedRAMP recommends reviewing only overdue and accepted vulnerabilities with PAIN > 2, unless the provider recommends mitigations or the service sits in a higher-risk federal information system (`agencies/rules/vulnerability-evaluation-and-reporting.md:59`). Agency POA&Ms (Plans of Action and Milestones) are only for actions the agency owns or risks it accepts (`VER-AGM-MAP`, `agencies/use/ongoing/poams.md:13`).
- **Package access is the provider's decision, with new limits on trust-center agreements.** A provider may refuse an agency access to its package (`agencies/use/packages/index.md:27`). Since CR26.v33 it no longer notifies FedRAMP when it does, because `CDS-UTC-AAD` was removed (`rules/CHANGELOG.yml:23`). The same release added two trust-center rules for Classes B/C/D. A trust center SHOULD NOT require agency representatives to accept an agreement, such as an NDA or terms of service, on behalf of their agency (`CDS-TRC-NAA`). It MUST NOT require FedRAMP to accept one on behalf of GSA (`CDS-TRC-NDA`). See 2.3.
- **Sponsorship is legacy, Rev5-only, and ends at certification.** Sponsorship exists only on the Rev5 Agency path. FedRAMP stops accepting sponsored Agency Certification applications, and all new Rev5 applications, on June 11, 2027 (`agencies/sponsoring/index.md:14`, `agencies/sponsoring/index.md:18`, `timeline.md:25`). The sponsor accepts risk only for its own use (`agencies/sponsoring/index.md:32`), and its duties end when FedRAMP grants certification (`agencies/sponsoring/ongoing.md:14`). 20x needs no agency sponsor and uses the Program path only (`providers/start/path.md:31`, `providers/start/type.md:30-31`); the provider start page puts it as "FedRAMP itself can be your sponsor" (`providers/start/index.md:34`).
- **Class A has a 12-month soft limit.** Agencies SHOULD NOT authorize a Class A service for more than 12 months UNLESS it is actively seeking Class B, C, or D (`AGU-USE-CLA`). This is a SHOULD NOT, not a prohibition.
- **FedRAMP issues no government-wide ATO and cannot enforce.** It does not decide whether a service is "secure enough." It has no contracts with providers and no legal enforcement authority. It can request corrective action and revoke certification, but "no other punitive action is available" (`responsibilities/fedramp.md:26`, `responsibilities/fedramp.md:30-32`).
- **FedRAMP gives no private advice or meetings.** It will not meet individual companies or their representatives (except in "strictly limited mission-critical scenarios" under GSA counsel-vetted procedures), give advice, or mediate provider–assessor or provider–advisor disputes (`support.md:189-192`, `support.md:194`, `support.md:200-203`). It will tell a third party to have the provider contact FedRAMP directly (`support.md:144`).
- **The Agency Liaison Program** is a voluntary community reached through info@fedramp.gov (`agencies/support/liaisons.md:13`, `agencies/support/liaisons.md:32`). Agencies SHOULD assign at least one federal employee to it (`AGU-AGC-LIA`).

## Contents

1. [Old model vs 2026 terms](#1-old-model-vs-2026-terms)
2. [How an agency uses a certified service](#2-how-an-agency-uses-a-certified-service)
3. [Every agency obligation](#3-every-agency-obligation)
4. [Handling provider vulnerability, incident and ongoing reports](#4-handling-provider-vulnerability-incident-and-ongoing-reports)
5. [Agency sponsorship](#5-agency-sponsorship-rev5-agency-path)
6. [Agency Liaison Program and support](#6-agency-liaison-program-and-support-resources)
7. [FedRAMP's own responsibilities](#7-fedramps-own-responsibilities)
8. [Advisor playbook: agency sponsors and agency customers](#8-advisor-playbook-agency-sponsors-and-agency-customers)
9. [Gaps and inconsistencies](#9-gaps-and-inconsistencies)

## 1. Old model vs 2026 terms

| Old concept practitioners still use | 2026 position | Citation |
| :-- | :-- | :-- |
| 2011 FedRAMP memo | Rescinded entirely on July 25, 2024; "No aspect of this memo is applicable" | `authority/rescinded-2011-fedramp-memo.md:15-18` |
| JAB P-ATO | Multi-agency (joint) authorizations are "similar in concept," but any group of agencies can issue them. Existing JAB P-ATOs are re-designated "as determined by the FedRAMP PMO in collaboration with the CSP" | `authority/m-24-15/process.md:270-277` |
| "FedRAMP authorization" | "FedRAMP Certification", to avoid confusion with an agency ATO. The corpus says many wrongly believed a FedRAMP authorization "was a blanket risk acceptance ... (it is not)" | `providers/updating/changes.md:22`, `providers/updating/changes.md:31`; `definitions.md:470` (FedRAMP Certified) |
| Low/Moderate/High baselines for the service | Certification Class A–D. Agencies still categorize their own system under FIPS 199/200 | `providers/updating/changes.md:32`, `agencies/use/classes.md:33-44` |
| Continuous monitoring (provider side) | "Ongoing Certification". Agencies still perform A-130 continuous monitoring | `providers/updating/changes.md:34` |
| Provider SSP copied into agency SSP | Provider supplies a Certification Package Overview and Security Decision Record. The agency SSP covers only what the agency does | `providers/updating/changes.md:33`, `agencies/use/initial/ssp.md:15-19` |
| Provider POA&Ms tracked by agencies | Provider POA&Ms "eliminated entirely" (replaced by accepted weaknesses). Agency POA&Ms only for agency-owned actions | `providers/updating/changes.md:68`, `agencies/use/ongoing/poams.md:17-23` |
| Sponsor = government-wide authorizing official | "A sponsor is not a government-wide authorizing official" | `agencies/sponsoring/index.md:34-38` |
| FedRAMP Ready | Legacy after July 28, 2026. Seek 20x Class A instead | `timeline.md:21` |
| OMB MAX / USDA Connect package repository | Providers move to FedRAMP-compatible trust centers by August 2027. Self-managed Rev5 Class D repositories must move by August 1, 2027 | `agencies/use/packages/index.md:15`, `agencies/use/packages/index.md:41` |
| Agency approves each provider change | Agencies monitor the change process and do not approve individual changes | `agencies/use/ongoing/index.md:49`, `authority/m-24-15/monitoring.md:34-39` |

## 2. How an agency uses a certified service

### 2.1 Reuse and the presumption of adequacy

- **The law.** Agencies must confirm whether a FedRAMP authorization exists before starting their own process. To the extent practicable, they must use the existing assessments (`authority/law/agencies.md:25-27`). The package "**shall** be presumed adequate" (`authority/law/agencies.md:47`). The presumption does not change FISMA duties or the agency head's authority to find a "demonstrable need" (`authority/law/agencies.md:51-56`).
- **If the package is deficient.** When an agency finds the reviewed package "wholly or substantially deficient," the agency head **shall** document the reasons in the resulting package (`authority/law/agencies.md:33`).
- **M-24-15.** The presumption applies while the certification is actively maintained (`authority/m-24-15/process.md:45-47`). An agency that does extra work must document why the prior package was deficient and inform the PMO. The FedRAMP Director decides whether that work merits more FedRAMP effort (`authority/m-24-15/process.md:60-67`). A "demonstrable need" example is additional controls for specific legal requirements (`authority/m-24-15/process.md:262-265`).
- **Agency policy.** Agency policy "should not assume that particular paths or sponsors of FedRAMP authorizations are unacceptable" (`authority/m-24-15/implementation.md:18`). `AGU-AGC-TPP` turns this into a rule.
- **Operational rules.** `AGU-AGC-NAR` (MUST NOT) is noted as "related to the Presumption of Adequacy" (`agencies/rules/agency-use.md:153`). The package is "presumptively adequate evidence for the provider's work" (`agencies/use/initial/index.md:46`).
- **Contracting.** Agencies may require FedRAMP authorization as a condition of contract award only if enough vendors exist for competition, or a competition exception applies (`authority/m-24-15/process.md:202-205`).

### 2.2 Initial agency authorization (five steps)

| Step | What the agency does | Citation |
| :-- | :-- | :-- |
| 1. Define use and protections | Set the system boundary. Confirm the use is in scope and that the agency uses the certified version. Categorize under FIPS 199/200, tailor SP 800-53B, and list needed capabilities | `agencies/use/initial/index.md:23-33` |
| 2. Compare certified services | Check boundary, KSIs or Rev5 controls, agency-side duties, and ongoing data. Class does not replace categorization | `agencies/use/initial/index.md:35-46` |
| 3. Confirm usable capabilities | Read the Secure Configuration Guide *before* choosing (IdP, SIEM export, admin protection, data options, IR data) | `agencies/use/initial/index.md:48-60` |
| 4. Configure and assess | Configure per the design and SCG, test agency controls, reuse the package for provider evidence | `agencies/use/initial/index.md:68-74` |
| 5. Authorize | Issue the ATO, then notify FedRAMP through the ATO-letter form and start ongoing authorization | `agencies/use/initial/index.md:76-82`, `AGU-AGC-NAA` |

- **Pilots.** A pilot "does not waive authorization, privacy, acquisition, or records requirements" (`agencies/use/initial/index.md:64`).
- **ATO or ATU.** Agencies issue their own ATO or ATU even when they rely on a FedRAMP Certification (`agencies/use/index.md:37`, `authority/m-24-15/process.md:237-238`).
- **One SSP per agency system.** Do not write a separate SSP per cloud service (`agencies/use/initial/ssp.md:15`). Account for every selected control, and reference the package rather than copying it (`agencies/use/initial/ssp.md:17-19`, `agencies/use/initial/ssp.md:38-44`).
- **Other obligations still apply.** FedRAMP does not replace privacy, records, or other compliance duties (`authority/m-24-15/process.md:239-243`).

### 2.3 Accessing and reading packages

- **Finding access.** The Marketplace listing shows how to request access, in the upper-right corner. It links to a trust center, a contact, or, for USDA Connect packages, a request form signed by the authorizing official (`agencies/use/packages/index.md:21`).
- **Trust centers.** The provider controls access. A provider "may deny an access request if it does not want to do business with an agency" (`agencies/use/packages/index.md:27`). The same page says the provider must notify FedRAMP. That was `CDS-UTC-AAD` (Classes B/C/D, within 5 business days, through the "[CSP] Agency Access Denial" form), and CR26.v33 removed it: "Providers no longer have to notify FedRAMP when they deny an agency access request" (`rules/CHANGELOG.yml:23`). Sharing the package with agencies on request is only a SHOULD (`CDS-UTC-AGA`; Classes A–D since CR26.v33, B/C/D before). For Classes B/C/D the provider MUST use a FedRAMP-compatible trust center (`CDS-CSO-UTC`), and the trust-center rules (`CDS-TRC-*`, Classes B/C/D) say:
  - Trust centers MUST keep an inventory and history of agency users or systems with access and give it to FedRAMP on request (`CDS-TRC-AAI`).
  - Trust centers SHOULD NOT require federal agency representatives to accept an agreement on behalf of their agency to access FedRAMP Certification Data, including non-disclosure agreements, terms of service and license agreements (`CDS-TRC-NAA`, new in CR26.v33). Its note says this is not a MUST NOT because an agreement may sometimes be legally required or appropriate.
  - Trust centers MUST NOT require FedRAMP to accept such an agreement on behalf of GSA (`CDS-TRC-NDA`, new in CR26.v33).
  - The notes to both rules say federal personnel may not sign agreements for the government unless counsel has reviewed and approved them, point to the Trade Secrets Act (18 U.S. Code § 1905), and say they are not legal advice.
- **Class A trust centers.** Since CR26.v33 a Class A provider MAY use a FedRAMP-compatible trust center (`CDS-CSO-UTC`), and the `CDS-TRC-*` rules, NAA and NDA included, list only Classes B/C/D. The rule's Class A note says "Some sort of trust center is still necessary", and FedRAMP's notes for the release say providers need one (`rules/CHANGELOG.yml:13`). No Class A rule with MUST force requires one by itself (see Gaps).
- **USDA Connect (legacy Rev5 Low/Moderate).** Requires a .gov or .mil email, an OMB MAX account, and the Package Access Request Form. The PMO grants time-limited and folder-limited access (`agencies/use/packages/index.md:33-35`).
- **20x package contents.** Certification Package Overview, Security Decision Record, KSIs, Secure Configuration Guide, and Ongoing Certification Data, in human-readable and machine-readable form (`agencies/use/packages/20x.md:15-29`). Do not expect Rev5 artifacts from a 20x package (`agencies/use/packages/20x.md:31-33`). For Class A, CR26.v33 has the Security Decision Record address the 3 required KSIs (`KSI-CMT-LMC`, `KSI-CNA-RNT`, `KSI-SVC-SIN`) and any 5 optional ones (`FRC-CLA-KSI`). No Secure Configuration Guide (SCG) rule applies to Class A.
- **Rev5 package contents.** The same set, plus Rev5 Controls and Independent Assessment materials. Do not paste provider controls into the agency SSP (`agencies/use/packages/rev5.md:17-21`, `agencies/use/packages/rev5.md:29-39`).
- **Asking for more.** Clarifying questions are fine. Additional requirements need a demonstrable need and the AGU notification process (`agencies/use/packages/20x.md:37-39`, `agencies/use/packages/rev5.md:63-65`).

### 2.4 Certification Class vs impact level

A class states how much assurance information the provider commits to supply, not how secure the service is (`agencies/use/classes.md:22-28`, `definitions.md:201`). Classes are not one-for-one replacements for Low/Moderate/High (`agencies/use/classes.md:44`). The corpus gives a guidance table titled "Presumption of Adequacy" (`agencies/use/classes.md:54-59`):

| Class | Presumed adequate for (guidance, not a rule) |
| :-- | :-- |
| A | Pilots, configuration and testing, or negligible-risk uses such as public information or very few users |
| B | Most Low systems. Some Moderate/High systems with compensating controls |
| C | Most Low/Moderate systems. Some High systems with compensating controls |
| D | Most agency systems regardless of impact level, especially with compensating controls |

### 2.5 Ongoing agency authorization

- **Monitoring stays with the agency.** FedRAMP certification does not replace the agency ISCM program (`agencies/use/ongoing/index.md:13`). "Do not expect FedRAMP or other agencies to monitor these systems for you" (`agencies/use/ongoing/index.md:19-23`).
- **Inherited packages.** If the service inherits from another FedRAMP package, the agency also monitors that package where it affects the agency's use (`agencies/use/ongoing/index.md:17`).
- **Practice list.** Review OCRs, review vulnerabilities, keep POA&Ms for agency-owned items only, keep settings aligned with the SCG, notify the provider and FedRAMP on significant concerns, and avoid adding requirements without the notification process (`agencies/use/ongoing/index.md:29-39`).
- **FedRAMP's baseline monitoring.** FedRAMP's standard continuous monitoring is a minimum and "not a complete substitute for agency monitoring" (`agencies/use/ongoing/index.md:59`, `authority/m-24-15/monitoring.md:58-68`).
- **M-24-15 goals.** Do not push providers toward government-only instances (`agencies/use/ongoing/index.md:51`, `authority/m-24-15/monitoring.md:44-47`).
- **Agency POA&Ms make sense when** the agency changes its configuration, improves an agency control, accepts continued use despite provider vulnerabilities, tracks a compensating or contract action, or the AO identifies an agency action (`agencies/use/ongoing/poams.md:39-51`). "Do not ask cloud service providers to create agency POA&Ms" (`agencies/use/ongoing/poams.md:19-23`).

### 2.6 Scope is the agency's call

- **Who decides.** "Only a federal agency can determine if their use case ... falls within the scope of FedRAMP" (`scope.md:29-33`). One service can be in or out of scope depending on the use case (`scope.md:74-79`).
- **Four indicators.** Scope turns on four indicators: 44 USC § 3506 responsibilities, an agency-specific tenant, integration with enterprise security services, and multi-agency availability. All yes means in scope, all no means out, and a mix is "complicated" (`scope.md:81-102`).
- **FedRAMP's own limit.** FedRAMP MUST NOT list a service or perform certification activities "unless it determines" the service is in scope (`MKT-FRP-SOF`).

## 3. Every agency obligation

`rules.py party Agencies` returns 24 rules: 20 AGU, 2 CCM, 2 VER. No IEC, SCN, CDS or other family rule lists Agencies as the affected party. `CDS-TRC-NAA`, new in CR26.v33, concerns agency representatives but binds providers' trust centers (see 2.3).

### 3.1 AGU — Agency Use (effective for all tracks: obtain/maintain/grace 2026-07-04; `agencies/rules/agency-use.md:23-28`)

General subset: 20x and Rev5, Program and Agency paths, Classes A–D (`agencies/rules/agency-use.md:35-44`).

| Rule | Force | Requirement (verbatim where quoted) | Channel / timing | Line |
| :-- | :-- | :-- | :-- | :-- |
| `AGU-AGC-AIP` | MUST | "maintain agency-wide policy that aligns with the requirements in OMB Memorandum M-24-15" | M-24-15 set 180 days (Jan 21, 2025) | `agencies/rules/agency-use.md:48`; `authority/m-24-15/implementation.md:18` |
| `AGU-AGC-NAA` | MUST | "notify FedRAMP upon authorizing the use of a cloud service within the scope of FedRAMP", with the ATO letter and any other information the form requests | "Submit an ATO Letter" form | `agencies/rules/agency-use.md:65` |
| `AGU-AGC-GRC` | MUST | GRC, risk, compliance and inventory tools "can produce and ingest machine-readable artifacts" in at least OSCAL and JSON | M-24-15 set 24 months (July 25, 2026), naming OSCAL "or any succeeding protocol" | `agencies/rules/agency-use.md:87`; `authority/m-24-15/implementation.md:26`, `:32` |
| `AGU-AGC-NAI` | MUST | "notify FedRAMP after requesting any additional information or materials ... beyond those required by FedRAMP" | "[For Agencies] Additional Information, Security Requirements, or Certification Change, or After Request Form" | `agencies/rules/agency-use.md:109` |
| `AGU-AGC-NAR` | MUST NOT | Require information or materials beyond FedRAMP's UNLESS the agency head or delegate finds demonstrable need and notifies FedRAMP. Clarifications and general questions are exempt | info@fedramp.gov | `agencies/rules/agency-use.md:134` |
| `AGU-AGC-TPP` | MUST NOT | "require cloud service offerings to obtain or maintain a specific FedRAMP Certification Type or FedRAMP Certification Path", with the same UNLESS clause | info@fedramp.gov | `agencies/rules/agency-use.md:159` |
| `AGU-AGC-WKG` | SHOULD | Participate in FedRAMP working groups, communities of practice, and stakeholder engagements | — | `agencies/rules/agency-use.md:184` |
| `AGU-AGC-LIA` | SHOULD | Assign at least 1 federal employee to the Agency Liaison program | — | `agencies/rules/agency-use.md:201` |
| `AGU-AGC-SIN` | SHOULD | Keep a dedicated shared FedRAMP agency inbox (e.g. agency-fedramp@agency.gov) | — | `agencies/rules/agency-use.md:225` |
| `AGU-USE-ABU` | MUST | "complete the Authorization to Operate process for federal information systems that use FedRAMP Certified cloud service offerings" | FedRAMP gives technical assistance | `agencies/rules/agency-use.md:257` |
| `AGU-USE-RCF` | MUST | "collaborate with FedRAMP when discrepancies or conflicts arise between agency-specific security determinations and the FedRAMP Certification Package" | — | `agencies/rules/agency-use.md:283` |
| `AGU-USE-RSG` | MUST | "review the Secure Configuration Guides supplied by Providers and configure relevant security settings" | — | `agencies/rules/agency-use.md:302` |
| `AGU-USE-AFR` | MUST | "allow FedRAMP Certified cloud service offerings to follow FedRAMP rules" | — | `agencies/rules/agency-use.md:326` |
| `AGU-USE-NFC` | MUST | Notify FedRAMP if an OCR, Quarterly Review, or other certification data causes significant AO concerns "that would likely result in rescission" of the ATO | "Report Concerns on Ongoing Certifications" form | `agencies/rules/agency-use.md:345` |
| `AGU-USE-ROR` | SHOULD | Review each OCR for impact on the risk tolerance in the ATO | — | `agencies/rules/agency-use.md:370` |
| `AGU-USE-DSO` | SHOULD | Designate a federal senior information security official to review OCRs and attend Quarterly Reviews | — | `agencies/rules/agency-use.md:393` |
| `AGU-USE-NPC` | SHOULD | Formally notify the provider of the same significant concerns as `AGU-USE-NFC` | Provider's security contact | `agencies/rules/agency-use.md:412` |
| `AGU-USE-RIR` | SHOULD | Consider third-party information resources during initial and ongoing authorization | — | `agencies/rules/agency-use.md:433` |
| `AGU-USE-CLA` | SHOULD NOT | Authorize a Class A service for more than 12 months UNLESS it is actively seeking Class B, C, or D | — | `agencies/rules/agency-use.md:452` |
| `AGU-SPN-MRC` | MUST | "follow the most recent FedRAMP Consolidated Rules when initiating agency-sponsored FedRAMP Certification". Rev5 only, Agency path only, Classes B/C/D | — | `agencies/rules/agency-use.md:469-494` |

### 3.2 CCM and VER agency rules (Classes B/C/D only)

| Rule | Force | Requirement | Effective dates | Line |
| :-- | :-- | :-- | :-- | :-- |
| `CCM-AGM-ROR` | MUST | Review each OCR to understand how changes may affect "the previously agreed-upon risk tolerance" in the ATO. The rule's note says this is required by 44 USC § 35, A-130, FIPS-200 and M-24-15 | 20x: obtain 2026-07-04, maintain 2027-01-01. Rev5: obtain 2027-01-01, maintain 2027-04-02, grace 2027-10-01 | `agencies/rules/collaborative-continuous-monitoring.md:49`, dates `:17-29` |
| `CCM-AGM-CSC` | SHOULD | Consider the ATO's Security Category and assign matching resources for OCRs, Quarterly Reviews, and other data | Same as above | `agencies/rules/collaborative-continuous-monitoring.md:72` |
| `VER-AGM-RVR` | SHOULD (x2) | Review vulnerability reports at intervals that match the ATO, AND use automated processing and filtering of machine-readable data | obtain/maintain 2026-12-07, grace 2027-03-07. "Mandated by CISA BOD 26-04" | `agencies/rules/vulnerability-evaluation-and-reporting.md:42`, `:18-22` |
| `VER-AGM-MAP` | SHOULD | Use provider vulnerability data to keep agency POA&Ms "when relevant", e.g. an agency mitigation or authorized continued use despite accepted vulnerabilities | Same as above | `agencies/rules/vulnerability-evaluation-and-reporting.md:65` |

The June 25, 2026 release removed four agency rules (`CCM-AGM-NAR`, `CCM-AGM-NFA`, `VER-AGM-DRE`, `VER-AGM-NFR`) as duplicates of `AGU-AGC-NAI` and `AGU-AGC-NAR` (`changelog.md:215`). Do not cite them.

### 3.3 Statutory and M-24-15 agency duties with no matching AGU rule

M-24-15 §VII.d lists ten agency duties (`authority/m-24-15/roles.md:107-127`). These have no dedicated rule:

- Ensure artifacts are good enough for other agencies to reuse (`:111`).
- Reuse other agencies' materials in the FedRAMP repository "to the greatest extent possible" (`:115`).
- Continuously diagnose and mitigate threats (`:117`).
- Provide security-metrics data (`:121`).
- Report FedRAMP-related costs (`:123`).
- Put FedRAMP requirements into contracts (`:125`).
- Submit all cloud authorization policies to OMB (`authority/law/agencies.md:41`).
- Document "wholly or substantially deficient" findings (`authority/law/agencies.md:33`).

Inference: these still bind agencies through law and policy even without a rule ID. `agencies/rules/index.md:17-21` says the rules "do not replace" the Act or M-24-15.

### 3.4 Contract-based additional requirements

- **Allowed.** Agencies may add requirements by contract, such as more frequent reports (`responsibilities/agencies.md:29-35`).
- **Not allowed.** A contract term that stops the provider from meeting FedRAMP rules is unacceptable. The example is exclusive receipt of continuous-monitoring data. In that case FedRAMP "would be forced to revoke" the certification and refer the matter to the agency Inspector General (`responsibilities/agencies.md:37-41`).
- **Related guidance.** `agencies/use/index.md:41` gives the same warning, and `AGU-USE-AFR` requires agencies to let providers follow FedRAMP rules.

## 4. Handling provider vulnerability, incident and ongoing reports

**What agencies receive (provider obligations; Classes B/C/D unless noted):**

| Provider rule | What arrives | Cadence / trigger |
| :-- | :-- | :-- |
| `CCM-OCR-AVL` (MUST; Classes A–D since CR26.v33) | OCR covering changes, planned changes, accepted vulnerabilities, reportable incidents, "A list of all agencies that are directly using the product", and more. The Class A list has 6 items and omits accepted vulnerabilities and transformative changes (`rules/CHANGELOG.yml:14`) | Every 3 months |
| `CCM-OCR-FBM` / `CCM-OCR-AFS` (MUST) | An async channel for agency questions, plus an anonymized summary of the Q&A | Per OCR |
| `CCM-QTR-MTG` | Quarterly Review: MUST for C/D, SHOULD for B. CR26.v33 dropped the Class A MAY (`rules/CHANGELOG.yml:7`) | Every 3 months |
| `VER-TFR-MHR` (MUST) | Human-readable vulnerability detection and response report | At least monthly |
| `VER-RPT-VDT` / `VER-RPT-AVI` (MUST) | Per-vulnerability details or accepted-vulnerability details, including PAIN (Potential Agency Impact N-rating, N0–N5 per `VER-EVA-EPA`; N0 was added on 2026-10-05) | With each report |
| `VER-TFR-MAV` (MUST) | Vulnerabilities not fully fixed within 192 days of evaluation, marked as accepted | 192 days |
| `IEC-CSO-IIR` (MUST for B/C/D; SHOULD for Class A. Since CR26.v33 the IEC provider subset lists A–D. Of the initial, ongoing and final reports, only the final one is a MUST for Class A, `IEC-CSO-FIR`) | Initial Incident Report to "all affected parties", including a list of likely affected agencies. Agency channel: "Follow agency-specific incident reporting procedures"; FedRAMP channel: fedramp_security@fedramp.gov | By PAIN: PAIN 3–5 within 6 h (A/B), 1 h (C), 0.25 h (D); PAIN 1–2 within 1 business day (A/B), 24 h or 1 business day (C), 1 h (D) |
| `IEC-CSO-DPR` (MUST; Classes A–D since CR26.v33) | Reportable incidents treated as PAIN 5 unless promptly estimated | Per incident |

**What the agency does:**

1. **Filter.** Review at risk-appropriate intervals, preferably with automation (`VER-AGM-RVR`). FedRAMP recommends focusing on overdue and accepted vulnerabilities with PAIN > 2, unless the provider recommends mitigations or the system is higher risk. Review accepted vulnerabilities when they are added or when the agency's use changes (`agencies/rules/vulnerability-evaluation-and-reporting.md:59`).
2. **Decide on POA&Ms.** Create an agency POA&M only when the agency has an action or accepts a risk (`VER-AGM-MAP`, `agencies/use/ongoing/poams.md:51`). Provider vulnerabilities "should not be blindly copied" (`agencies/use/packages/rev5.md:57`).
3. **Assess OCR impact** against the ATO's risk tolerance (`CCM-AGM-ROR` MUST for B/C/D; `AGU-USE-ROR` SHOULD, the only one of the two that covers Class A).
4. **Escalate when rescission is likely.** Formally notify the provider (`AGU-USE-NPC`, SHOULD) and notify FedRAMP (`AGU-USE-NFC`, MUST).
5. **Compliance failures.** Escalate within the provider first, then to the Contracting Officer, then to FedRAMP at info@fedramp.gov. FedRAMP may request corrective action and notify other agencies (`agencies/support/concerns.md:15-21`). FedRAMP cannot help with agency-specific requirements, which go to procurement (`agencies/support/concerns.md:23-25`).
6. **CISA BODs and EDs.** For certified services, FedRAMP collects provider responses and passes them to agencies. Agencies SHOULD NOT contact certified providers individually. (This SHOULD NOT is narrative guidance, not a rule ID.) For services that are not FedRAMP Certified, agencies collect responses themselves (`agencies/support/cisa-directives.md:13-17`).

## 5. Agency sponsorship (Rev5 Agency path)

- **What it is.** The legacy path for a Rev5 Agency Certification. The agency authorizes its own system, and the provider then uses that ATO to request FedRAMP Certification (`agencies/sponsoring/index.md:14`). The Certification Path definition calls the agency path "a legacy path that is only available for FedRAMP Rev5 and still requires review and approval from FedRAMP" (`definitions.md:288`).
- **What the sponsor commits to.** Completing "the first agency authorization" (`agencies/sponsoring/index.md:30`), including a signed ATO letter sent "over official government channels to FedRAMP" (`FRC-APS-ATO`, a provider MUST on the Rev5 Agency path for Classes B/C/D). It must follow the most recent Consolidated Rules (`AGU-SPN-MRC`). Risk acceptance covers only its own use (`agencies/sponsoring/index.md:32`).
- **What ends at certification.** "Federal agency sponsorship responsibilities end when the cloud service offering receives a FedRAMP Certification". The sponsor then has no special duties (`agencies/sponsoring/ongoing.md:14-18`) and monitors like any other customer (`agencies/sponsoring/index.md:38`).
- **Deadline.** FedRAMP stops accepting sponsored Agency Certification applications on June 11, 2027 (`agencies/sponsoring/index.md:18`). The timeline states the cutoff for all new Rev5 certifications (`timeline.md:25`). Existing Rev5 certifications stay active until at least December 31, 2028 (`providers/updating/changes.md:40`).
- **When it still makes sense (all four must hold).** An urgent mission need, a provider far enough along, the ability to produce Rev5 materials quickly, and a credible submission before June 11, 2027 (`agencies/sponsoring/index.md:42-52`). If an effort is already well underway, finish it (`agencies/sponsoring/index.md:24-26`). If the provider is just starting, point it to 20x Program Certification (`agencies/sponsoring/index.md:52`).
- **Class D.** Sponsor only if the provider is close to final assessment. Otherwise pursue 20x Class C now and 20x Class D later (`agencies/sponsoring/index.md:56-58`). 20x Class D is "Coming In 2027" (`providers/start/path.md:44`).
- **Paths by profile.** 20x A/B/C use the Program path only (required). Rev5 B/C: Agency path "Generally Required", Program path "Limited". Rev5 D: Agency path required. Rev5 A: unavailable (`providers/start/path.md:39-53`). A provider may hold 20x Class A and then move to Rev5 B/C/D through Agency Certification (`providers/start/path.md:35`).
- **Starting a sponsorship.** The corpus refers agencies to the external Legacy FedRAMP Documentation Reference (`agencies/sponsoring/initial.md:26`). It warns that providers and assessors may be "confused" by agency requests for legacy materials (`agencies/sponsoring/initial.md:21-24`).
- **Assessor side.** Sponsored assessments serve the sponsoring agency as the primary audience (`assessors/fedramp-assessments/rev5.md:27-31`). The agency may want a legacy SAP/SAR and a recommendation, and a modern IV&V assessment is still required (`assessors/fedramp-assessments/rev5.md:36-48`). "In the event of a conflict, both expectations must be met" (`assessors/updating/changes.md:28-35`). Assessors provide materials and a recommendation to the sponsor (`responsibilities/assessors.md:22`).
- **Program authorization in M-24-15.** It exists for services "for which an agency sponsor has not been identified" but broad use is expected (`authority/m-24-15/process.md:123-130`).

## 6. Agency Liaison Program and support resources

| Resource | What the corpus says | Citation |
| :-- | :-- | :-- |
| Agency Liaison Program | Voluntary community of trained agency points of contact who act as "the bridge". Goals: faster, more efficient authorizations and training within agencies | `agencies/support/liaisons.md:13-15` |
| Liaison role | Answers questions on reuse, initial authorization and continuous monitoring. Attends FedRAMP meetings. Can clarify vendor status within their own agency | `agencies/support/liaisons.md:26` |
| Joining or finding a liaison | Email info@fedramp.gov from an agency address. FedRAMP can help designate one | `agencies/support/liaisons.md:28-32` |
| Program components | Mailing list, monthly briefings, support groups, quarterly FedRAMP Days | `agencies/support/index.md:39` |
| Agency Support Groups | FedRAMP leadership, 20x and BIR reviewers, and agency teams. **Federal personnel only**. Registration on the Events page | `agencies/support/groups.md:13-19` |
| Help desk | info@fedramp.gov is "the fastest way to get a response". Routing to leadership through the help desk beats emailing them directly | `agencies/support/index.md:18-29` |
| Technical assistance | FedRAMP helps agencies with the ATO process | `AGU-USE-ABU` note, `agencies/rules/agency-use.md:274` |
| Legal questions | Rules do not replace agency counsel. Consult lawyers, privacy, security, procurement and OMB | `agencies/rules/index.md:17-21` |
| M-24-15 questions | OMB OFCIO, ofcio@omb.eop.gov | `authority/m-24-15/assistance.md:13` |
| Oversight reality | FedRAMP is "not an oversight or enforcement body", but OMB, IGs and GAO audit agencies | `agencies/index.md:26-38` |

## 7. FedRAMP's own responsibilities

### 7.1 What FedRAMP says it does

FedRAMP's narrative list of its own duties (`responsibilities/fedramp.md:13-22`):

- Sets the rules for providers, assessors and agencies.
- Instructs agencies on using certification materials.
- Ensures secure sharing mechanisms exist.
- Grants certifications and keeps a public record.
- Provides minimum continuous monitoring and requests corrective action.
- Recognizes independent assessors.
- Gathers public feedback.
- Owns government-wide outreach and information gathering from cloud services.

The underlying statutory list is 44 USC § 3609 (`authority/law/gsa.md:35-67`). The M-24-15 GSA list is at `authority/m-24-15/roles.md:25-59`. M-24-15 also provides for special reviews of existing certifications with Board approval (`authority/m-24-15/monitoring.md:72-83`). When significant vulnerabilities go unaddressed, the PMO escalates and may note them on the Marketplace (`authority/m-24-15/monitoring.md:87-94`).

Additional operational roles for agencies:

- Collects CISA BOD/ED responses for all agencies (`agencies/support/cisa-directives.md:15`).
- Follows up on agency-reported concerns and notifies other agencies (`agencies/support/concerns.md:21`).
- Runs the PMO review of USDA Connect access (`agencies/use/packages/index.md:35`).

### 7.2 Rules where the affected party is FedRAMP (16; `rules.py party FedRAMP`)

All rules below are rendered in `responsibilities/rules.md` at the line shown. Class tags on that page: the AFC and IEC FedRAMP subsets and `MKT-FRP-SOF` are tagged Classes A–D (`responsibilities/rules.md:29`, `:215`, `:255`); the SCN and VER subsets are tagged B/C/D (`:357`, `:393`); the REC rules carry no type, path or class tags (`rules.py rule REC-FRP-FOC`).

| Family | Rule | Force | FedRAMP commits to | Effective | Line |
| :-- | :-- | :-- | :-- | :-- | :-- |
| AFC | `AFC-FRP-VRE` | MUST | Send to providers from @fedramp.gov or @gsa.gov with SPF, DKIM and DMARC. The note says anyone at GSA can send from those domains, and "FedRAMP"/"F20B" name markers are "not universal or enforceable" | obtain 2026-01-05, grace 2026-07-01 | `:35` |
| AFC | `AFC-FRP-CDS` | MUST | Put a subject-line designator on elevated messages: Emergency, Emergency Test, Important. Messages without one are general | same | `:56` |
| AFC | `AFC-FRP-UFS` | MUST | Send Emergency and Emergency Test messages from fedramp_security@gsa.gov or @fedramp.gov | same | `:83` |
| AFC | `AFC-FRP-PNT` | MUST | Post public notice ≥10 business days before an Emergency Test, with expected actions and timeframes | same | `:100` |
| AFC | `AFC-FRP-RQA` | MUST | State required actions in the message body | same | `:129` |
| AFC | `AFC-FRP-ERT` | MUST | State timeframes. Emergency defaults: D within 12 hours; C by 3 p.m. ET on business day 2; B on day 3; A on day 5 | same | `:146`, `:160-163` |
| AFC | `AFC-FRP-COR` | MUST | State the corrective action for non-completion, ranging from negative Marketplace ratings to suspension | same | `:174` |
| AFC | `AFC-FRP-RPM` | MAY | Track and publish provider reaction times | same | `:191` |
| IEC | `IEC-FRP-ORV` | MUST | Periodically review providers' IEC implementation. Corrective actions: request a CAP, with a 3-month grace period pending remediation and possible revocation | 20x obtain 2026-07-04; Rev5 obtain 2027-01-01, grace 2027-06-01 | `:221` |
| MKT | `MKT-FRP-SOF` | MUST NOT | List or certify a service "unless it determines" the service is in scope | 2026-07-04 | `:261` |
| REC | `REC-FRP-FOC` | MUST | Keep a process to collect assessors' foreign ownership, control or influence declarations | 2026-07-04 | `:293` |
| REC | `REC-FRP-RAO` | MUST NOT | Accept attestations from assessors that are not FedRAMP Recognized | 2026-07-04 | `:312` |
| REC | `REC-FRP-DRD` | MUST NOT | Restore Recognition after 2 revocations | 2026-07-04 | `:331` |
| SCN | `SCN-FRP-CAP` | MAY | Require delayed or pre-approved significant changes as a condition of a CAP or other agreement | 20x obtain 2026-07-04; Rev5 obtain 2027-01-01 | `:363` |
| VER | `VER-FRP-ARP` | MAY | Require extra vulnerability data, other reports, or other frequencies under a CAP "or other agreements with federal agencies" | obtain 2026-12-07, grace 2027-03-07 | `:399` |
| VER | `VER-FRP-ADV` | MAY | Require sensitive vulnerability details for review, response or investigation | same | `:418` |

### 7.3 Limits and "Things FedRAMP Won't Do"

- **No risk decisions for agencies.** FedRAMP does not decide whether a service is "secure enough" and issues no government-wide ATOs (`responsibilities/fedramp.md:26`). M-24-15 adds that "A FedRAMP authorization is not an endorsement" (`authority/m-24-15/process.md:21-22`).
- **No contracts or enforcement.** FedRAMP has no legal agreements with providers and no enforcement authority. It can request corrective action and revoke certification, but "no other punitive action is available" (`responsibilities/fedramp.md:30-32`).
- **The support.md list.** FedRAMP will not:
  - meet individual companies or their representatives (`support.md:189-192`);
  - give advice or anything "that may be construed as such" (`support.md:194-198`);
  - mediate private disputes, including provider–assessor or provider–advisor ones (`support.md:200-203`).
- **Other support limits.**
  - No SLA, and inappropriate requests may be ignored (`support.md:137-140`).
  - Requests made on a provider's behalf are redirected to the provider (`support.md:142-146`).
  - All communications are federal records and may be made public (`support.md:148-152`).
  - Support must be equal for all vendors (`support.md:17-20`).
  - FedRAMP plans to stop supporting private entities through info@fedramp.gov (`support.md:166-173`).
- **Other stated limits.**
  - No help with agency-specific requirements (`agencies/support/concerns.md:23-25`).
  - No endorsement of, or funding for, agency GRC tools, and no intermediary role for trust-center access (`agencies/use/packages/index.md:25-29`).
  - No list of services that are always out of scope (`scope.md:74-77`).
  - No vetting or endorsement of advisors (`responsibilities/advisors.md:15-23`).
  - No "equivalency" (e.g. with CMMC) (`providers/index.md:25-30`).

## 8. Advisor playbook: agency sponsors and agency customers

Only corpus-supported moves are listed. Each item cites its source.

1. **Settle the path first.**
   - 20x has no sponsor. Program Certification is automatic and "do[es] not require an active agency contract or sponsor" (`providers/start/path.md:31`, `providers/start/type.md:30-31`).
   - A sponsor matters only for Rev5, which "typically require[s] an active agency contract or sponsor in advance" (`providers/start/type.md:35`).
   - The provider start page says "FedRAMP itself can be your sponsor for FedRAMP 20x" (`providers/start/index.md:34`).
2. **Test a proposed Rev5 sponsorship against the agency's own criteria.** All four must hold, and submission must be credible before June 11, 2027 (`agencies/sponsoring/index.md:42-52`). If the provider is early, the corpus steers agencies to 20x (`agencies/sponsoring/index.md:52`).
3. **Check the Rev5 Program Closeout routes** for clients that lost a sponsor or hold a FedRAMP Ready result (`providers/start/path.md:55-61`; dates in NTC-0020, secondary). The earlier Lost Sponsor / Ready Conversion pipeline page was removed on 2026-12-01 (`changelog.md:35-37`).
   - Each case is reviewed individually, FedRAMP must confirm eligibility, and full CR26 adoption is mandatory (`providers/start/path.md:59`).
   - Lost Sponsor (Classes B, C, D) and Ready Conversion (B, C) cover events from January 2025 to December 2026 and need an application by March 26, 2027. Lost Sponsor pre-application closes January 26, 2027 (`corpus/secondary/notices/NTC-0020.md:27-43`).
   - Endgame covers a confirmed agency sponsor that may not finish by June 11, 2027: pre-application March 1 to April 26, 2027, application by May 26, 2027 (`corpus/secondary/notices/NTC-0020.md:59-65`).
   - NTC-0020 says its dates may shift, so confirm them on the Phase 4 site first.
4. **When an agency insists on Rev5 or a sponsored path,** cite `AGU-AGC-TPP`. The agency MUST NOT require a type or path without a head-of-agency demonstrable-need finding and notice to FedRAMP. M-24-15 says policies should not treat paths or sponsors as unacceptable (`authority/m-24-15/implementation.md:18`).
5. **When an agency asks for extra artifacts,**
   - clarifications are fine;
   - anything more requires `AGU-AGC-NAR`'s determination plus `AGU-AGC-NAI` notice;
   - the provider must still be able to follow FedRAMP rules (`AGU-USE-AFR`, `responsibilities/providers.md:29`).
6. **Set sponsor expectations correctly.**
   - The sponsor owns only its own ATO risk.
   - Its duties end at certification.
   - It must follow the latest Consolidated Rules (`agencies/sponsoring/index.md:32`, `agencies/sponsoring/ongoing.md:14`, `AGU-SPN-MRC`).
   - The provider needs the signed ATO letter sent by the agency to FedRAMP (`FRC-APS-ATO`).
   - Plan for both legacy agency deliverables and modern FedRAMP materials (`assessors/updating/changes.md:28-35`).
7. **Keep the provider as applicant and contact.**
   - Providers MUST NOT use a third party to apply. Third parties may help prepare materials (`FRC-APP-NTP` and its notes).
   - FedRAMP redirects intermediaries and does not meet representatives (`support.md:142-146`, `support.md:189-192`).
   - The provider stays accountable for anything an advisor supplies (`FRC-CSO-MRA`).
8. **Get Marketplace-listed with a real agency use case.** Listing comes before applying (`FRC-APP-MLF`). The provider must show Direct or Indirect use (`MKT-IIP-AGU`). Only an agency can decide scope for its own use (`scope.md:29-33`).
9. **Prepare the provider for agency customers.**
   - Package access: a provider may refuse an agency (`agencies/use/packages/index.md:27`). Since CR26.v33 it no longer has to notify FedRAMP; `CDS-UTC-AAD`, which required that within 5 business days for Classes B/C/D, was removed (`rules/CHANGELOG.yml:23`). For Classes B/C/D, its trust center SHOULD NOT make agency representatives accept an NDA or other agreement and MUST NOT make FedRAMP accept one (`CDS-TRC-NAA`, `CDS-TRC-NDA`).
   - OCRs must list directly-using agencies (`CCM-OCR-AVL`; Classes A–D since CR26.v33).
   - A 120-day notice before a downgrade or cancellation is a SHOULD (`FRC-CCL-DNP`). Since CR26.v33 it covers Classes B/C/D on both certification types and paths; before, only the Rev5 Agency path (`rules/CHANGELOG.yml:17-18`).
10. **Mind Quarterly Review attendance.** Providers SHOULD NOT invite third parties to agency Quarterly Reviews without specific relevance (`CCM-QTR-RTP`). "All Necessary Parties" may include consultants by provider agreement (`definitions.md:147`).
11. **Point agency-side contacts to their liaison.** Inference: an advisor can suggest that the provider's agency contact ask the agency's FedRAMP liaison, who can clarify vendor status inside that agency (`agencies/support/liaisons.md:26`). The corpus does not describe liaisons as a sponsor-matching channel, and Support Groups are federal-only (`agencies/support/groups.md:15`).

## 9. Gaps and inconsistencies

- **Two OCR-review rules with different force.** `AGU-USE-ROR` (SHOULD, Classes A–D, effective 2026-07-04) and `CCM-AGM-ROR` (MUST, Classes B/C/D, CCM dates) have nearly identical text. Since CR26.v33 Class A providers also supply OCRs (`CCM-OCR-AVL`), so for a Class A service only the SHOULD applies.
- **Class A reports (mostly settled in CR26.v33).** Before CR26.v33 the OCR rules (`CCM-OCR-AVL`) were scoped to B/C/D, while `CCM-QTR-MTG` (MAY) and `IEC-CSO-IIR` (SHOULD) carried Class A statements under B/C/D applicability, so what Class A customers received was unclear. The 2026-09-13 release had added "(if applicable)" to `CCM-OCR-AVL` because some items depend on Type or Class (`rules.py changed --since 2026-09-13`). CR26.v33 sets it out: a quarterly OCR with its own 6-item list (`CCM-OCR-AVL`), no Quarterly Review (`CCM-QTR-MTG` no longer applies to Class A), and initial and ongoing incident reports as a SHOULD with the final report a MUST (`IEC-CSO-IIR`, `IEC-CSO-OIR`, `IEC-CSO-FIR`; `rules/CHANGELOG.yml:14-15`). `AGU-USE-NFC`/`NPC` still name Quarterly Reviews for every class.
- **AGU family status.** It shows `status: placeholder` in the JSON (`rules.py family AGU`) while its effective block says "Required".
- **How force words bind agencies.** MUST and SHOULD are defined in terms of "security documentation" and loss of certification (`definitions.md` FRD-MST/FRD-SHD). The corpus does not say how that binds agencies, which hold no certification. The consequence named is audit by OMB, IGs and GAO (`agencies/index.md:29-34`).
- **Effective-date framing.** CCM and VER agency rules carry provider-style obtain/maintain/grace dates, including "first ... independent assessment started after 2027-01-01" (`agencies/rules/collaborative-continuous-monitoring.md:22`). Their meaning for agencies is not explained.
- **Notification channels overlap.**
  - `AGU-AGC-NAR` and `AGU-AGC-TPP` use info@fedramp.gov. `AGU-AGC-NAI` uses a form whose title also covers "Security Requirements".
  - `agencies/support/concerns.md:21` says email info@fedramp.gov. `AGU-USE-NFC` uses the "Report Concerns on Ongoing Certifications" form.
  - `support.md:166-173` says FedRAMP is moving to forms.
- **Contract requirements vs `AGU-AGC-NAR`.** `responsibilities/agencies.md:29` calls contract-based additional requirements "expected and acceptable". `AGU-AGC-NAR` bars requiring additional materials without a head-of-agency determination and notice. Whether contract terms need that determination is not stated.
- **Presumption of adequacy and impact levels.** The law and M-24-15 tie the presumption to FIPS 199 impact levels (`authority/m-24-15/process.md:40-43`). The 2026 model replaces levels with classes. The only class-to-impact mapping is a guidance table (`agencies/use/classes.md:54-59`), with no rule ID.
- **No deficiency-documentation rule.** The law's "wholly or substantially deficient" documentation duty (`authority/law/agencies.md:33`) and M-24-15's inform-the-PMO step (`authority/m-24-15/process.md:62-64`) have no AGU rule. Several §VII.d duties (costs, metrics, contract clauses) also have none (`authority/m-24-15/roles.md:121-125`).
- **`AGU-USE-CLA` terms undefined.** It does not define when the 12 months start or what "actively seeking" means. The corpus never explicitly links Class A to M-24-15's 12-month temporary authorization (`authority/m-24-15/process.md:218-230`).
- **Date typo.** `authority/law/agencies.md:59` says M-24-15 was released "July 25, 2025". `authority/m-24-15/index.md:15` says July 25, 2024.
- **Legacy report name.** `responsibilities/agencies.md:33` and `:39` use "Ongoing Authorization Reports", which is not a defined term. The defined term is Ongoing Certification Report (`definitions.md:968`).
- **Sponsor guidance missing.** The corpus has no guidance on how a provider finds or approaches an agency sponsor. "Agency sponsor" has no glossary entry in `definitions.md`; the only description is narrative (`agencies/sponsoring/index.md:30`). New sponsorships are sent to an external legacy reference (`agencies/sponsoring/initial.md:26`).
- **Who determines scope.** `scope.md:29-33` says only an agency can determine whether its use case is in scope, while `MKT-FRP-SOF` has FedRAMP list or certify only if "it determines" the offering is in scope. Inference: these are different decisions (agency use vs Marketplace listing), but the corpus does not reconcile them.
- **Rev5 transition for agencies.** Rev5 certifications stay active until at least December 31, 2028 (`providers/updating/changes.md:40`). The corpus gives agencies no guidance on the Rev5→20x transition for services they already use.
- **Use-case wording.** `providers/index.md:21` requires use by "multiple federal agency customers". `MKT-IIP-AGU` says "agency customers" without "multiple".
- **Class-tag quirk (settled in CR26.v33).** Before CR26.v33 the AFC FedRAMP subset was tagged Classes B/C/D, yet `AFC-FRP-ERT` set a Class A default timeframe (`responsibilities/rules.md:163`). The subset now lists Classes A–D (`responsibilities/rules.md:29`).
- **Class A trust centers.** `CDS-CSO-UTC` makes a FedRAMP-compatible trust center a MAY for Class A, and its Class A note says "Some sort of trust center is still necessary". FedRAMP's notes for CR26.v33 say providers "need a trust center" (`rules/CHANGELOG.yml:13`), and `CDS-CSO-PUB`'s Class A list asks for a "Link to Trust Center landing page". No Class A rule with MUST force requires a trust center by itself, and the `CDS-TRC-*` rules, including the limits on required agreements, list only B/C/D. `CDS-UTC-AGA` (sharing the package with agencies on request) is a SHOULD for every class.
- **Secure Configuration Guides at Class A.** `AGU-USE-RSG` (MUST, Classes A–D) has agencies review the Secure Configuration Guides supplied by providers, but no SCG rule applies to Class A, and since CR26.v33 the Class A public information omits the link to Secure Configuration Guidance (`rules/CHANGELOG.yml:13`).

## Where to look

| Question type | Files | Command |
| :-- | :-- | :-- |
| Exact text, force and dates of an agency rule | `agencies/rules/agency-use.md`, `agencies/rules/collaborative-continuous-monitoring.md`, `agencies/rules/vulnerability-evaluation-and-reporting.md` | `python3 scripts/rules.py rule AGU-AGC-NAR` · `rules.py party Agencies --full` |
| Everything in the AGU family | `reference/agency-use.md` | `python3 scripts/rules.py family AGU` |
| How an agency does initial and ongoing ATOs | `agencies/use/index.md`, `agencies/use/initial/index.md`, `agencies/use/initial/ssp.md`, `agencies/use/ongoing/index.md`, `agencies/use/ongoing/poams.md` | `grep -n "" <file>` |
| Package access, trust centers, 20x vs Rev5 contents | `agencies/use/packages/*.md` | `rules.py search "access" --family CDS --brief` · `rules.py rule CDS-CSO-UTC CDS-UTC-AGA CDS-TRC-NAA CDS-TRC-NDA` |
| Presumption of adequacy, demonstrable need | `authority/law/agencies.md`, `authority/m-24-15/process.md`, `agencies/use/classes.md` | `rules.py rule AGU-AGC-NAR AGU-AGC-TPP AGU-AGC-NAI` |
| Class vs impact level | `agencies/use/classes.md`, `providers/updating/changes.md` | `rules.py define "Certification Class"` |
| Sponsorship, Agency path, Rev5 cutoff | `agencies/sponsoring/*.md`, `providers/start/path.md`, `timeline.md` | `rules.py rule FRC-APS-ATO AGU-SPN-MRC` · `rules.py define "Certification Path"` |
| Rev5 Program Closeout (Lost Sponsor, Ready Conversion and other routes) | `providers/start/path.md:55-61`; secondary: `corpus/secondary/notices/NTC-0020.md` | `grep -n "Limited Program" providers/start/path.md` |
| Agency handling of vulnerabilities, incidents, OCRs | `agencies/rules/vulnerability-evaluation-and-reporting.md`, `agencies/use/ongoing/poams.md`, `agencies/support/concerns.md` | `rules.py family VER` · `rules.py family CCM` · `rules.py family IEC` |
| Liaisons, support groups, CISA directives | `agencies/support/*.md` | `rules.py rule AGU-AGC-LIA AGU-AGC-SIN` |
| What FedRAMP must do | `responsibilities/rules.md`, `responsibilities/fedramp.md`, `authority/law/gsa.md`, `authority/m-24-15/roles.md` | `python3 scripts/rules.py party FedRAMP --full` |
| What FedRAMP won't do / support limits | `support.md:135-203`, `responsibilities/fedramp.md:24-32` | `grep -n "Won't Do" support.md` |
| Agency statutory duties | `authority/law/agencies.md`, `authority/m-24-15/roles.md:105-127`, `authority/m-24-15/implementation.md` | — |
| Scope determination | `scope.md` | `rules.py rule MKT-FRP-SOF MKT-IIP-AGU` |
| Recent changes to agency and FedRAMP rules | `changelog.md` (to 2026.11.02.01), `rules/CHANGELOG.yml` (CR26.v33) | `python3 scripts/rules.py changed --since 2026-06-24` |
