# Independent Assessors, Advisors, and the FedRAMP Marketplace

_Verified against rules CR26.v33 and the 2026-12-25 markdown pages._

Citations: `path:line` is relative to `corpus/2026-markdown/`, except `rules/CHANGELOG.yml`, which is under
`corpus/` and holds FedRAMP's notes for rules release CR26.v33 (2026-12-03). For a rule, the path points to the
rule statement or its `??? abstract` anchor. Rule IDs can be checked with `scripts/rules.py rule <ID>`.
The markdown snapshot was built from the same release (`rules.py info`). If a page and the rules JSON ever differ, the JSON governs.
**Inference:** marks reasoning added by this guide. Everything else comes from the corpus or the rules JSON.

## Answer first

- **Only FedRAMP Recognized assessors (or FedRAMP itself) can perform FedRAMP independent assessments.** "FedRAMP MUST NOT accept verification, validation, or other attestations from independent assessors who are not FedRAMP Recognized" (REC-FRP-RAO, `reference/fedramp-recognition.md:75`). The definition is at `definitions.md:502`. The term "3PAO" is retired (`definitions.md:197`, `assessors/index.md:18`).
- **Recognition is built on A2LA accreditation.** An assessor needs A2LA Cybersecurity Inspection Body accreditation and must comply with R311. It needs a favorable A2LA surveillance every year and a full A2LA reassessment every 2 years. It must complete at least 2 Class B/C/D assessments every 2 years. It must report foreign interest every year and within 48 hours of any change (REC-IAS-ACC/PSC/ANR/RAS/ADA/AFI/CFI, `reference/fedramp-recognition.md:121-309`).
- **The only advisory-separation rule is REC-IAS-SEP.** An assessor "MUST NOT perform a FedRAMP independent assessment of the same cloud service offering within 2 years after supplying advisory or consulting services for that offering", unless FedRAMP publishes a pilot exception (`reference/fedramp-recognition.md:389`). The rule binds Assessors, not Advisors. Other objectivity rules (REC-IAS-PST integrity, IVV-IAS-SHA, IVV-CSO-RAA) govern conduct during an assessment, not prior advisory work (section 5).
- **FedRAMP does not vet advisors.** It "does not certify, review, recommend, or officially recognize advisory services" (`responsibilities/advisors.md:16`). An advisor that presents its listing as a badge or certification is showing a "red flag" (`responsibilities/advisors.md:23-24`).
- **Advisors have exactly 3 rule obligations.** All three are MUST, took effect 2026-07-04, and apply regardless of track or class:
  - MKT-CAS-WEB: a public website with 4 items in human-readable and machine-readable form.
  - MKT-CAS-LRQ: a listing request made through the form.
  - MKT-CAS-RFR: a reply to @fedramp.gov or @gsa.gov requests within 5 business days. The penalty is removal and at least 6 months of ineligibility (`reference/marketplace-listing.md:219-295`).
- **The provider stays accountable.**
  - FRC-CSO-MRA: the provider keeps responsibility for its package "especially when they engage a third party (such as an independent assessor, advisory service…)" (`reference/fedramp-certification.md:159`).
  - FRC-APP-NTP: no third party, assessors included, may apply for Certification on the provider's behalf (`reference/fedramp-certification.md:375`).
- **IVV requirements by class.**
  - Classes B, C and D MUST get an IVV assessment of all applicable rules at least once a year (IVV-CSO-FIA).
  - 20x B/C/D must cover all KSIs every year (IVV-CSX-AIA).
  - Rev5 B/C/D must cover a named control list every year and all applicable controls every 3 years (IVV-CSF-AIA/MCA).
  - Since CR26.v33, Class A needs no FedRAMP independent assessment. IVV-CSX-AIA now applies to Class A and says providers MUST "meet the expectations of their underlying alternative security framework as part of their persistent independent verification and validation assessment; a separate FedRAMP independent assessment is not necessary." IVV-CSO-FIA, FRC-APP-FIA and FRC-APP-USA no longer apply to Class A. FRC-CLA-IVV, which made IVV a Class A MAY, was removed (`rules/CHANGELOG.yml:7`). The rules render at `reference/independent-verification-and-validation.md:72-86,431-448`.
- **On the Program path, the assessment record lives in the provider's package.** There is no separate SAP or SAR. The assessor gives per-Practice summaries for the SDR and an overall summary for the CPO (IVV-IAS-SUM/OSA, Classes B-D, `reference/independent-verification-and-validation.md:312-340`). Assessors "no longer make overall recommendations for Certification" (`assessors/updating/changes.md:50-51`).
- **Providers must be listed on the Marketplace before they apply** (FRC-APP-MLF, `reference/fedramp-certification.md:288`). An Initial Implementation Phase listing needs three things (since CR26.v33 these rules list Classes A-D, `rules/CHANGELOG.yml:19`):
  - an in-scope agency use case (MKT-IIP-AGU);
  - progress updates at least quarterly (MKT-IIP-DCP);
  - advancing from the phase within 2 years of initial listing, by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment. At listing, only an acknowledgement of the 2-year limit is needed (MKT-IIP-DLA, reworded in CR26.v33). Its corrective action is unchanged: if no Class B, C or D assessment is scheduled within 2 years, FedRAMP removes the listing (`reference/marketplace-listing.md:383`). The 2026-11-03 page renders the three rules at `reference/marketplace-listing.md:309-391`, with DLA's old wording.
- **Listing requests go through forms, never email.** This applies to providers (MKT-CSO-PML, `reference/marketplace-listing.md:124-129`). Assessors must also be FedRAMP Recognized and publish human-readable and JSON data (MKT-IAS-OFR/WEB/LRQ, `reference/marketplace-listing.md:139-208`).

## Contents

1. Roles, terms, and what replaced the old model
2. Who may perform FedRAMP assessments
3. FedRAMP Recognition (REC)
4. Independent verification and validation (IVV)
5. Independence and conflicts of interest
6. The Advisor role
7. Advisor compliance checklist (for a listed advisor)
8. How providers engage advisors, and provider accountability
9. Marketplace listing: offerings, assessors, advisors
10. Open questions and corpus inconsistencies
11. Where to look

## 1. Roles, terms, and what replaced the old model

| Term | Corpus definition (verbatim or near-verbatim) | Cite |
|---|---|---|
| Advisor | "An entity that helps a provider understand, prepare for, or maintain FedRAMP Certification without replacing the provider's responsibility or the assessor's independence." | FRD-ADV, `definitions.md:89` |
| Assessor | Performs "assessment, verification, or validation activities"; "FedRAMP is the final assessor for FedRAMP Certification, but FedRAMP Recognized independent assessment services are typically also utilized." | FRD-ASR, `definitions.md:193` |
| FedRAMP Recognized | Status of independent assessment services "recognized by FedRAMP to perform assessment activities on behalf of FedRAMP". | FRD-FRA, `definitions.md:532` |
| FedRAMP Independent Assessment | "An independent verification and validation assessment, performed by a FedRAMP Recognized independent assessment service or FedRAMP following FedRAMP rules". Done first for initial Certification, then every year. | FRD-FIN, `definitions.md:502` |
| All Necessary Assessors | "always includes FedRAMP and any FedRAMP Recognized independent assessor contracted by a provider" | FRD-ANA, `definitions.md:142` |
| All Necessary Parties | Always FedRAMP plus agency customers. May include "consultants or independent assessors" depending on the provider's agreements. | FRD-ANP, `definitions.md:159` |
| Independent assessment service (statute) | "a third-party organization accredited by the Administrator to undertake conformity assessments" | `authority/law/definitions.md:86` |
| Verification / Validation | Verification: confirmation that Practices "have been fulfilled". Validation: confirmation that capabilities "support the expected security outcomes". | FRD-VRF/FRD-VLN, `definitions.md:1427`, `:1409` |

**Old concepts the corpus explicitly replaces**

| Practitioner's old model | 2026 corpus position | Cite |
|---|---|---|
| "3PAO" | "Independent assessment service". The term changed partly because of "the confusion caused when the same organizations provide both assessment and advisory services to different customers while being referred to as a 3PAO" | `definitions.md:197`; `assessors/updating/index.md:21-38` |
| FedRAMP relies on third-party assessment by default | The law "no longer expected FedRAMP to rely on third-party assessment by default". FedRAMP *may* use an independent assessment service | `assessors/updating/index.md:32-36`; `authority/law/assessment.md:16` |
| Assessor writes SAP/SAR and recommends authorization | Program path: no SAP or separate SAR, and no overall recommendation. The assessment goes into the provider's SDR. | `assessors/updating/changes.md:46-51`; IVV-IAS-SUM note `reference/independent-verification-and-validation.md:317` |
| Assessor submits the package for the CSP | Prohibited: "FedRAMP previously allowed independent assessment services to submit applications on behalf of providers…" | FRC-APP-NTP, `reference/fedramp-certification.md:375,382` |
| FedRAMP templates | "FedRAMP no longer provides templates"; there are only required information and minimal JSON schemas | `assessors/updating/changes.md:67-70` |
| FedRAMP authorization / Low-Moderate-High | FedRAMP Certification / Classes A-D. Advisors who still use the old terms are an "immediate warning" | `providers/updating/changes.md:32-33`; `providers/start/advisor.md:84-86` |
| Marketplace lists only offerings | The Marketplace catalogs offerings, independent assessment services **and advisors** | `marketplace.md:20`; `advisors/index.md:18-19` |

## 2. Who may perform FedRAMP assessments

- **FedRAMP** is always an assessor and is the "final assessor" (`definitions.md:142`, `:193`). FedRAMP can also do the IVV itself, but that option is limited to explicitly prioritized services and is "_extremely_ rare" (IVV-CSO-FIA note, `reference/independent-verification-and-validation.md:83`).
- **FedRAMP Recognized independent assessment services** are the default IVV performers. Providers contract with them and pay for them (`responsibilities/assessors.md:14`; `responsibilities/providers.md:16`).
- **Unrecognized assessors do not count.** FedRAMP will not accept their attestations (REC-FRP-RAO, `reference/fedramp-recognition.md:75`; `assessors/index.md:22`).
- **Qualified staff are required.** Deliverables prepared, performed or submitted by personnel who lack the required role qualifications are invalid (REC-IAS-INV, `reference/fedramp-recognition.md:372`). Staffing must cover every A2LA R311 role (REC-IAS-RQU, `:266`).
- **When an assessor is needed:** an assessor is "a mandatory step for any cloud provider aiming for FedRAMP Certification Class B, C, or D" (`providers/implement/assessor.md:22`). For Class A the step can be skipped (`providers/implement/index.md:53`). Since CR26.v33 the rule basis is IVV-CSX-AIA's Class A statement ("a separate FedRAMP independent assessment is not necessary") and the exclusion of Class A from FRC-APP-FIA and FRC-APP-USA. FRC-CLA-IVV, the MAY rule cited here before, was removed (`rules/CHANGELOG.yml:7`).
- **Legal basis.**
  - Sec. 3611 lets the Administrator decide whether FedRAMP uses independent assessment services (`authority/law/assessment.md:16`).
  - Sec. 3612 requires annual foreign-interest declarations and updates within 48 hours (`authority/law/assessment.md:22,26`).
  - GSA must regularly review assessor costs and foreign-interest information (`authority/law/gsa.md:56-61`).

**Assessor duties by path**
- **Agency (sponsored Rev5) path.** The assessor gives all materials to the sponsoring agency "along with a recommendation or determination as required" (`responsibilities/assessors.md:23`). The agency may require the legacy SAP/SAR (`assessors/fedramp-assessments/rev5.md:37-39`). A modern IVV assessment is *also* required (`assessors/fedramp-assessments/rev5.md:45-49`). "In the event of a conflict, both expectations must be met!" (`assessors/updating/changes.md:29-36`).
- **Program path.** There are no Certification recommendations. The assessor takes part in FedRAMP's assessment alongside the provider and explains its process and findings (`assessors/updating/changes.md:51,58-60`).
- **End of new Rev5 Certifications.** FedRAMP stops accepting applications for sponsored Agency Certifications on June 11, 2027 (`assessors/fedramp-assessments/rev5.md:18`). The timeline states it more broadly: no applications for new FedRAMP Rev5 Certifications after that date (`timeline.md:26`), which covers the Rev5 Program Closeout (`providers/start/path.md:56-62`) as well.

## 3. FedRAMP Recognition (REC)

All REC rules are MUST or MUST NOT. They are not tied to any track or class, and they took effect for obtain, maintain and grace on **2026-07-04** (`assessors/rules/fedramp-recognition.md:18-23`).

**Assessor obligations (subset IAS, affects Assessors)**

| Rule | Requirement (short verbatim) | Timeframe / consequence | Cite |
|---|---|---|---|
| REC-IAS-ACC | Accreditation through "the American Association for Laboratory Accreditation (A2LA) Cybersecurity Inspection Body Program" | FedRAMP removes Recognition "immediately" when A2LA reports the accreditation has lapsed | `reference/fedramp-recognition.md:121,126` |
| REC-IAS-ADA | Complete "at least 2 initial or ongoing assessments for Class B, C, or D FedRAMP Certifications every 2 years" | FedRAMP warns at 6 months out and asks for a CAP. If the CAP is not accepted, Recognition is lost. For newly Recognized assessors the clock starts at the Recognition date if that is after 2026-06-01 | `:144,149,155` |
| REC-IAS-PSC | Comply with "the latest … A2LA R311 - Specific Requirements - Federal Risk and Authorization Management Program" | — | `:173` |
| REC-IAS-ANR | Favorable A2LA annual surveillance assessment | 75 days to correct nonconformances. After that, A2LA sends FedRAMP a narrative, the assessor is marked "in Remediation" on the Marketplace, and a CAP is due | `:195,200` |
| REC-IAS-RAS | Favorable full A2LA reassessment "at least once every 2 years" | Same 75-day and In Remediation path as ANR | `:219,224` |
| REC-IAS-RAR | Meet all A2LA re-entry conditions before regaining Recognition after revocation | May need "extended time in revoked status" | `:243,248` |
| REC-IAS-RQU | Staff assessments with all R311 roles and qualified personnel, unless FedRAMP publishes a pilot exception | Consultation meeting, CAP, or revocation | `:266,269` |
| REC-IAS-AFI | Report foreign interest, influence or control to FedRAMP every year | FOCI Declaration Form (ticket_form_id=52006681154587) | `:288` |
| REC-IAS-CFI | Report updates "within 48 hours of any change in foreign ownership or control" | Same form | `:309` |
| REC-IAS-PST | Meet 7 performance standards: complete packages on first submission; deliverable quality; format; timeliness; testing accuracy (ISO 17020); **assessment integrity ("not influenced by provider demands")**; chain of custody | — | `:328-336` |
| REC-IAS-CAP | Supply a CAP when FedRAMP requires one "for performance standards deficiencies or organizational risks" | — | `:355` |
| REC-IAS-INV | Treat work by unqualified personnel as invalid | — | `:372` |
| REC-IAS-SEP | Advisory separation (see section 5) | Consultation meeting, CAP, or revocation | `:389,394` |

**FedRAMP obligations (subset FRP, affects FedRAMP)**

| Rule | Force | Requirement | Cite |
|---|---|---|---|
| REC-FRP-FOC | MUST | Keep a process to collect foreign ownership, control or influence declarations and their updates | `reference/fedramp-recognition.md:56` |
| REC-FRP-RAO | MUST NOT | Accept attestations from assessors that are not Recognized | `:75` |
| REC-FRP-DRD | MUST NOT | Restore Recognition after revoking it "2 times" | `:94` |

**Process (what the corpus does and does not say)**
- Recognition requirements were "moved from narrative into a modern FedRAMP rules format with minimal changes". The one significant change is REC-IAS-ADA, the "actually do assessments" requirement (`assessors/updating/changes.md:82-91`).
- Recognition and A2LA are "a minimum bar … focused on administrative capabilities". Neither "reviews expertise and experience in significant depth" (`providers/implement/assessor.md:56-58`).
- FedRAMP can request corrective action from a provider or independent assessor but "cannot force them to do so"; the page names revocation (of FedRAMP Certification, "for some time") as the only remedy (`responsibilities/fedramp.md:31`). For assessors, the REC rules separately allow revocation of Recognition (REC-IAS-RQU/SEP corrective actions, `reference/fedramp-recognition.md:269,394`).
- **Gap:** the corpus does not describe an application form or intake step for getting Recognition. It lists only the conditions. Do not describe an application procedure from memory.

## 4. Independent verification and validation (IVV)

**Effective dates** (`reference/independent-verification-and-validation.md:25-36`):

| Track | Obtain | Maintain | Grace ends |
|---|---|---|---|
| 20x | 2026-07-04 | 2027-01-01 | "On the first FedRAMP independent assessment started after 2027-01-01" |
| Rev5 | 2027-01-01 | 2027-01-01 | Same as 20x |

**Obligations by track and class** (the Paths column shows where each rule applies)

| Rule | Force | 20x A (Program) | 20x B/C (Program; D arrives in 2027) | Rev5 B/C/D (Program limited to B/C; Agency) | Cite |
|---|---|---|---|---|---|
| IVV-CSO-FIA: persistent IVV of all applicable rules by a Recognized assessor or FedRAMP, at least yearly | MUST (B-D) | n/a since CR26.v33 (was MAY, listed as optional in FRC-CLA-OFR) | MUST | MUST | `reference/independent-verification-and-validation.md:72-86` |
| FRC-CLA-IVV: have the package verified and validated by a Recognized assessor before submission | Removed in CR26.v33 (was MAY) | Removed | n/a | n/a | `rules/CHANGELOG.yml:7` |
| FRC-CLA-ASF: alternative framework certification, "including an independent assessment if applicable", within the past 12 months | MUST | MUST (SOC 2 Type II; FedRAMP Rev5 incl. Ready; GovRAMP) | n/a | n/a | `reference/fedramp-certification.md:212` |
| IVV-CSX-AIA | MUST | MUST "meet the expectations of their underlying alternative security framework as part of their persistent independent verification and validation assessment; a separate FedRAMP independent assessment is not necessary" (CR26.v33 wording; the rule itself adds Class A, which its subset does not list. Before, FRC-CLA-MFR made it mandatory for A) | MUST "include all Key Security Indicators … at least once per year" | n/a | `reference/independent-verification-and-validation.md:431-448` |
| IVV-CSF-AIA: named Rev5 controls yearly | MUST | n/a | n/a | B: 35 controls; C: 80; D: 101 (counted from the JSON lists) | `:480-481`, `:534-535`, `:634-635` |
| IVV-CSF-MCA: all applicable controls "every 3 years", not all in one assessment | MUST | n/a | n/a | MUST | `:772` |
| IVV-CSF-ACF: controls with negative findings go into the next assessment | MUST | n/a | n/a | MUST | `:797` |
| IVV-CSF-PCA: include all applicable controls in each assessment | SHOULD | n/a | n/a | SHOULD | `:816` |
| FRC-APP-FIA: fresh initial IVV completed within the previous 3 months | MUST (B-D) | n/a since CR26.v33 (was MAY) | MUST | MUST | `reference/fedramp-certification.md:352-357` |
| FRC-APP-USA: refresh a stale IVV with a change review, "UNLESS the stale assessment is more than 9 months old" | MAY (B-D) | n/a since CR26.v33 (was MAY) | MAY | MAY | `reference/fedramp-certification.md:398` |
| CPO-CSO-OSA: include the assessor's overall summary in the CPO | MUST (B-D) | n/a since CR26.v33 (was MAY) | MUST | MUST | rules.py `rule CPO-CSO-OSA` (`reference/certification-package-overview.md:179`) |

Rev5 Class A is unavailable, and 20x Class D is "Coming In 2027" (`providers/start/path.md:45,51`; `providers/start/type.md:38-43`). Class A packages all follow the 20x rules. IVV-CSF-AIA was removed from Class A on 2026-07-01 (`changelog.md:191`). Since CR26.v33 a rule applies to the classes its subset lists, plus any class the rule marks applicable and minus any it marks not applicable (`rules/CHANGELOG.yml:33`). In IVV, only IVV-CSX-AIA reaches Class A (`python3 scripts/rules.py search . --family IVV --class A`).

**General provider rules (Classes B-D, both tracks):**
- MUST supply evidence of implementation, which is the result of verification (IVV-CSO-SEI, `:104`).
- MUST supply evidence of effectiveness, which is the result of validation (IVV-CSO-SEE, `:127`).
- MUST include IVV results in the package "without inappropriate modification" (IVV-CSO-ICP, `:150`). Changing format is allowed; changing intent is not (`:157`).
- MUST document any use of representative samples (IVV-CSO-DUS, `:175`).
- SHOULD give assessors technical explanations and demonstrations (IVV-CSO-STE, `:194`).
- MAY use representative samples (IVV-CSO-USR, `:213`).
- MAY ask for and accept assessor advice unless that "is likely to compromise the objectivity and integrity of the assessment" (IVV-CSO-RAA, `:236`).

**Assessor rules (subset IAS; applicability lists Classes B-D and both paths; `reference/independent-verification-and-validation.md:241-250`):**
- MUST verify that the implemented measures match the documented ones (IVV-IAS-VIM, `:266`).
- MUST validate that the measures are effective (IVV-IAS-VEF, `:289`). For both rules: "don't simply review documentation or screenshots" (`:271`, `:294`).
- MUST give a per-Practice summary, which the provider puts in the SDR (IVV-IAS-SUM, `:312`).
- MUST give an overall summary "including any resulting failures or areas of dispute", which goes into the CPO. There is no template (IVV-IAS-OSA, `:335`, `:340`).
- MUST verify that the results were included without inappropriate modification (IVV-IAS-VIP, `:358`).
- SHOULD engage provider experts and do independent research (IVV-IAS-EPX, `:381`).
- MAY share advice unless that would likely compromise objectivity (IVV-IAS-SHA, `:398`).

**Narrative expectations**
- **Scope of each assessment.** Every applicable rule must be assessed in each FedRAMP independent assessment (`assessors/fedramp-assessments/index.md:33-39`; `assessors/updating/changes.md:72-74`). Do not enforce "ghost rules" (`assessors/updating/changes.md:76-78`).
- **What to report.** Say what was examined, the evidence, where the implementation worked, where it failed or is disputed, and the risks. The assessor must confirm the provider "did not change their meaning" (`assessors/fedramp-assessments/index.md:43-51`).
- **20x assessments.**
  - A "standard point-in-time audit contract may not fit" (`assessors/fedramp-assessments/20x.md:16`).
  - Examine both the security capability and the measurement machinery behind each KSI result (`:20-32`).
  - Prefer living evidence (`:38-42`).
  - Provider and assessor records "must remain distinct" (`:48`).
  - The decisions stay with others: FedRAMP decides Certification and agencies decide fit (`:58`).
- **Other assessor touchpoints.**
  - Providers SHOULD engage a "third-party assessor" before Transformative changes when human validation is needed (SCN-TRF-TPR, Classes B-D, `reference/significant-change-notification.md:661`).
  - An independent assessor "should be considered relevant by default" for Quarterly Reviews (CCM-QTR-RTP note, `reference/collaborative-continuous-monitoring.md:560`).
  - For Classes B-D, the provider's public information must name its "Current FedRAMP Recognized independent assessment service" (CDS-CSO-PUB, `reference/certification-data-sharing.md:126`). Since CR26.v33 the Class A list omits this item (`rules/CHANGELOG.yml:13`).
  - The Rev5 CA-02(03) external-organization parameter is "any FedRAMP Recognized independent assessment service" (`providers/rev5/c/controls/assessment-authorization-and-monitoring.md:122`).

## 5. Independence and conflicts of interest

**The rule, verbatim.** REC-IAS-SEP (MUST NOT, affects Assessors, all tracks and classes, effective 2026-07-04):

> "Assessors MUST NOT perform a FedRAMP independent assessment of the same cloud service offering within 2 years after supplying advisory or consulting services for that offering, unless FedRAMP publishes a specific exception for a limited pilot or other explicitly scoped process." (`reference/fedramp-recognition.md:389`; `assessors/rules/fedramp-recognition.md:320`)

The consequence for failing to comply is "a consultation meeting, corrective action plan, or revocation" (`reference/fedramp-recognition.md:394`).

**Can an organisation that advised a provider also assess it?**
- **Same offering, within 2 years of the advisory work:** no, unless FedRAMP has published an exception (REC-IAS-SEP).
- **One company in both capacities:** allowed, but it "must take care to clearly specify which capacity they are acting under at all times" (`advisors/index.md:25`).
- **Advice given during an assessment:** permitted. **Inference:** such in-assessment advice is not the "advisory or consulting services" REC-IAS-SEP targets; the corpus does not say so explicitly. An assessor MAY share advice, and a provider MAY accept it, unless doing so "is likely to compromise the objectivity and integrity of the assessment" (IVV-IAS-SHA `reference/independent-verification-and-validation.md:398`; IVV-CSO-RAA `:236`). An assessor cannot say "if you implement it like this then you will pass" (`assessors/updating/changes.md:52-54`). Assessors "should not design the provider's solution and then certify their own work" (`assessors/fedramp-assessments/20x.md:50`).
- **Other integrity anchors:**
  - Assessments must be "not influenced by provider demands" (REC-IAS-PST, `reference/fedramp-recognition.md:335`).
  - Collaboration is fine if assessors "keep enough distance to challenge the provider's claims" (`assessors/fedramp-assessments/index.md:31`).
  - The advisor definition itself preserves "the assessor's independence" (`definitions.md:89`).

**What the corpus does not say** (do not fill these in from memory):
- It does not define "advisory or consulting services".
- It does not say when the 2-year clock starts.
- It does not say whether affiliates, subcontractors, or staff who move between firms are covered.
- It does not say whether advising one offering bars assessing a *different* offering from the same provider.
- It does not list any published exception.
- No rule restricts an advisor-only firm on independence.
- No rule requires advisors to disclose conflicts.
- **Inference:** under the rule text, advising offering X does not by itself bar assessing offering Y. Treat that as unsettled and recommend a written FedRAMP clarification before relying on it.
- **Inference:** REC-IAS-SEP binds Recognized assessors, not advisors, so an advisor-only firm is not bound by it. Its advisory work would bar only a firm that both advised and then assessed the same offering; it does not disqualify a separate assessor the client hires.

## 6. The Advisor role

**What the corpus says advisors do**
- **Help with the whole lifecycle.** Advisors help a provider "understand, prepare for, or maintain FedRAMP Certification" (`definitions.md:89`).
- **Optional but recommended.** Advisory services are optional in the shared responsibility model (`responsibilities/advisors.md:16`). Providers new to FedRAMP "will almost always benefit from using a high quality FedRAMP Advisory Service" (`providers/start/advisor.md:24`). Step 1 of preparation says you'll "probably need an advisory service" (`providers/start/index.md:34`).
- **Implementation phase.** Implementation starts "once you're working with an advisor and have identified a target FedRAMP Certification Profile" (`providers/implement/index.md:22`). Providers should work with their advisory service to tailor the implementation steps (`providers/implement/work.md:49-50`).
- **Listing readiness.** FedRAMP "expects providers to work with advisors or other third-parties" to finish every prerequisite before a Marketplace request, "such as confirming the JSON data is available and valid against the required schema". FedRAMP rejects incomplete applications with minimal explanation (`providers/implement/marketplace.md:48-55`).
- **Business advice.** Advisory services can give "detailed business advice", and companies that use trusted advisors "frequently outperform" those that don't (`support.md:28-33`).
- **Application preparation.** Providers "may use third parties to help them prepare their application and assessment materials" (FRC-APP-NTP note, `reference/fedramp-certification.md:383`).
- **What providers are told to check** (`providers/start/advisor.md:36-82`):
  - reasoned technical recommendations and non-junior staffing;
  - platform and deployment-model expertise;
  - "Ability to perform code review of automated validations";
  - Rev5-vs-20x and class fluency;
  - currency with M-24-15, KSIs and BIRs;
  - participation in community discussions, conferences, 20x pilots or Rev5 betas;
  - willingness to say the system isn't ready (`:45`).

**Rule obligations (MKT subset CAS)**
- All three rules are MUST, apply to Advisors, and have empty type, path and class applicability, so they apply regardless of track or class.
- All three took effect 2026-07-04 for obtain, maintain and grace (`advisors/rules/marketplace-listing.md:18-23`).
- The subset covers "consulting and advisory services seeking a listing" (`reference/marketplace-listing.md:213`).

1. **MKT-CAS-WEB (Website Requirements for Advisors)**
   - Rule text: "Advisors MUST have an appropriate web site that publicly supplies at least the following information in consistent machine-readable and human-readable formats:" (`reference/marketplace-listing.md:235`).
   - Required items (`:237-240`):
     1. General description of the consulting or advisory service
     2. Contact information
     3. Types of consulting or advisory services offered
     4. Optional: Positive attestations from customers or customer references
   - Schema: "FedRAMP Advisory Service Information Schema", `https://fedramp.gov/schemas/fedramp-advisor-information-schema-2026-06-24.json` (`:231`).
   - Artifacts: "URL to the human-readable data." and "URL to the machine-readable data." (rules JSON).
   - "Machine-readable" follows 44 USC 3502(18): processable "without human intervention while ensuring no semantic meaning is lost" (`definitions.md:840`).
   - The schema's field list is **not** in the corpus. Validate against the live schema URL; do not guess field names.
2. **MKT-CAS-LRQ (Listing Requests for Advisors)**
   - Rule text: "Advisors MUST complete the Advisor Listing Request Form to request listing in the FedRAMP Marketplace." (`reference/marketplace-listing.md:271`).
   - Notification target: "[For Advisors] Marketplace Listing Request Form", `https://help.fedramp.gov/hc/en-us/requests/new?ticket_form_id=52060327520795` (`:267`). Until 2026-10-05 this link was named "[For Assessors/Advisors] Marketplace Listing Form" and assessors used it too (`changelog.md:86-87`).
3. **MKT-CAS-RFR (Advisor Responses to FedRAMP)**
   - Rule text: "Advisors MUST reply to all requests from @fedramp.gov or @gsa.gov email addresses sent to the contact information provided in their advisor listing within 5 business days." (`reference/marketplace-listing.md:288`). Timeframe: 5 business days (`:290`).
   - Corrective actions, verbatim (`:293-295`):
     - "If an advisor fails to respond to a request within 5 business days, FedRAMP will send a follow-up email."
     - "If an advisor fails to respond to the follow-up email within 5 business days, FedRAMP will remove their listing from the Marketplace."
     - "Advisors removed from the Marketplace for failure to respond to FedRAMP will not be eligible for listing for at least 6 months unless there are extenuating circumstances."
   - The timeframe metadata was added in 2026.09.13.02 without changing the requirement (`changelog.md:138`).

**What advisors must not claim or do** (guidance unless a rule ID is given)

| Do not | Source |
|---|---|
| Present a Marketplace listing as "any special badge or certification from FedRAMP" | `responsibilities/advisors.md:23-24` |
| Imply FedRAMP reviewed or endorsed you. The listing is "without formal quality review" and exists "for the convenience of the public" | `providers/start/advisor.md:28`; `responsibilities/advisors.md:20-21`; `advisors/index.md:37` |
| Advertise as an independent assessment service without actually performing the required assessments | `advisors/index.md:27` |
| Leave your capacity ambiguous when you are also an assessor | `advisors/index.md:25` |
| Claim you can "produce artifacts and meet ongoing requirements on your behalf". That "is misrepresenting the spirit and intent of a FedRAMP Certification" | `providers/start/advisor.md:47-49` |
| Sell "FedRAMP Authorization" or talk about Low/Moderate/High as current terms | `providers/start/advisor.md:84-86` |
| Imply A2LA accreditation. "Advisors are not A2LA accredited the way FedRAMP independent assessors are" | `providers/start/advisor.md:55` |
| Submit the Certification application for the client (the rule binds the provider) | FRC-APP-NTP, `reference/fedramp-certification.md:375` |
| Ask FedRAMP for help on a client's behalf. FedRAMP "will typically advise that party that they should tell the provider to contact us directly" | `support.md:143-147` |
| Expect FedRAMP to meet with you, give advice, or mediate disputes between provider and advisor | `support.md:190-204` |

## 7. Advisor compliance checklist (for a listed advisor)

**Rule obligations.** Each item is a MUST that applies to Advisors. Evidence is in brackets.
- [ ] **MKT-CAS-WEB.** A public website includes a general description of the consulting or advisory service. [page URL]
- [ ] **MKT-CAS-WEB.** The public website includes contact information. [page URL]
- [ ] **MKT-CAS-WEB.** The public website includes the types of consulting or advisory services offered. [page URL]
- [ ] **MKT-CAS-WEB (optional item).** Positive customer attestations or references are published, if you choose to include them. [page URL]
- [ ] **MKT-CAS-WEB.** The same information is published in a machine-readable format using the rule's related schema, `fedramp-advisor-information-schema-2026-06-24.json`. Validating against it is our practice; the rule names the schema but does not say "validate". [JSON URL + validation output]
- [ ] **MKT-CAS-WEB.** The human-readable and machine-readable data are "consistent", with no drift between page and JSON. [diff check]
- [ ] **MKT-CAS-WEB.** You can produce both artifact URLs: the human-readable data URL and the machine-readable data URL.
- [ ] **MKT-CAS-LRQ.** The listing was requested through the Advisor Listing Request Form (ticket_form_id=52060327520795), not by email. [ticket number]
- [ ] **MKT-CAS-RFR.** The contact address in the listing is monitored and delivers mail from @fedramp.gov and @gsa.gov (not spam-filtered). [mail-flow test]
- [ ] **MKT-CAS-RFR.** Every request from those domains gets a reply within 5 business days. [response log with timestamps]
- [ ] **MKT-CAS-RFR.** A FedRAMP follow-up email is treated as the final notice: miss it and the listing is removed, with at least 6 months of ineligibility. [escalation owner named]

**Guidance-derived hygiene.** These items are not rules; each rests on the cited page.
- [ ] Marketing never presents the listing as a FedRAMP badge, certification, review or endorsement (`responsibilities/advisors.md:23-24`).
- [ ] If the firm also assesses, every engagement states whether it acts as advisor or assessor (`advisors/index.md:25`). REC-IAS-SEP is tracked for any offering you advised.
- [ ] Engagement letters leave package accuracy and completeness with the provider (FRC-CSO-MRA binds the provider) and do not promise to "produce artifacts and meet ongoing requirements" for the client (`providers/start/advisor.md:49`).
- [ ] The client files its own Certification application and Marketplace request (FRC-APP-NTP; MKT-CSO-PML) and contacts FedRAMP directly (`support.md:143-147`).
- [ ] Current terminology is used: Certification, Classes A-D, independent assessment service. Do not present "authorization", "impact levels" or "3PAO" as current (`providers/start/advisor.md:84-86`; `definitions.md:197`).
- [ ] The team can show that it is current: rules version, changelog review, KSIs (`providers/start/advisor.md:78-82`; `changelog.md:15-18`).
- [ ] Before a client's listing request, the client's CDS-CSO-PUB JSON validates against its schema (`providers/implement/marketplace.md:50-52`).
- [ ] Communications with FedRAMP are treated as federal records that may be disclosed (`support.md:149-153`).

## 8. How providers engage advisors, and provider accountability

- **FRC-CSO-MRA** (MUST; Providers; 20x and Rev5; Program and Agency; Classes A-D; 20x obtain 2026-07-04 and maintain 2027-01-01; Rev5 obtain and maintain 2027-01-01): "Providers MUST maintain responsibility and accountability for the accuracy and completeness of all information in the FedRAMP Certification Package, especially when they engage a third party (such as an independent assessor, advisory service, or external tools) to supply information on their behalf." (`reference/fedramp-certification.md:159`)
- **Providers bear full responsibility and cost.** They are "solely and entirely responsible" for following the rules, and they bear all costs, including the assessor (`responsibilities/providers.md:16`). False or fraudulent statements lead to DOJ referral (`responsibilities/providers.md:18-20`).
- **The provider applies and deals with FedRAMP itself.** FRC-APP-NTP (MUST NOT) forbids third-party applicants (`reference/fedramp-certification.md:375`). Providers are "required to be the primary responsible party interacting with FedRAMP" (`assessors/updating/changes.md:55-57`). FedRAMP redirects intermediaries to the provider (`support.md:143-147`).
- **Advisors can be parties, but not by default.** They may be among "All Necessary Parties" if the provider's agreements make them so (`definitions.md:159`). They are not among "All Necessary Assessors" (`definitions.md:142`).
- **Quarterly Reviews.** Providers SHOULD NOT invite third parties "unless they have specific relevance". The assessor is relevant by default; advisors are not mentioned (CCM-QTR-RTP; Classes B-D).
- **Disputes.** FedRAMP will not mediate between a provider and its assessor or advisor (`support.md:201-204`).
- **Inference:** advisor deliverables that end up in the package (CPO, SDR, CDS-CSO-PUB JSON) are the provider's statements under FRC-CSO-MRA. Advisor contracts should require provider review and sign-off.

## 9. Marketplace listing: offerings, assessors, advisors

**What the Marketplace is.**
- It is the government's catalog of cloud service offerings, independent assessment services and advisors, and "the authoritative place to confirm whether a cloud service offering has a FedRAMP designation" (`marketplace.md:20`).
- M-24-15 describes it as showing services "in the process of obtaining or have completed" authorization. The FedRAMP Board may create additional designations (`authority/m-24-15/process.md:195-201`).
- The MKT ruleset took effect on 2026-07-04 for all parties (`reference/marketplace-listing.md:27-32`). Initial Implementation listings opened July 6, 2026 (`timeline.md:21`).

**Cloud service offerings**

| Rule | Force / affects | Requirement | Cite |
|---|---|---|---|
| MKT-FRP-SOF | MUST NOT / FedRAMP | FedRAMP must not list offerings, or perform any Certification activity, unless it determines the offering "is within the scope of FedRAMP" | `reference/marketplace-listing.md:64` |
| MKT-CSO-MLR | MUST / Providers (A-D) | Address at least CDS-CSO-PUB to apply for a new listing "OR to request updates to an existing listing" | `:97` |
| MKT-CSO-PML | MUST / Providers | Use the FedRAMP Marketplace Provider Listing Request Form (ticket_form_id=50939227168027). "FedRAMP does not accept applications for a FedRAMP Marketplace Listing via email!" | `:120-129` |
| MKT-IIP-AGU | MUST / Providers (A-D) | "Direct Use": used directly by agency customers in a system within 44 USC 3506 that "will receive an agency Authorization to Operate". "Indirect Use": included as a third-party information resource in offerings that agencies use directly. Services used only to meet "other compliance requirements (such as CMMC)" are out of scope | `:323-326,333-334` |
| MKT-IIP-DCP | MUST / Providers (A-D) | Show "continuous progress towards a FedRAMP Certification, documented in their Trust Center or website and updated at least quarterly"; progress "is measured by the provider against documented goals and milestones" | `:351` |
| MKT-IIP-DLA | MUST / Providers (A-D) | Reworded in CR26.v33: "advance from the Initial Implementation Phase within 2 years of initial listing, either by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment". Its note says that at listing the rule "only requires an acknowledgement" of the 2-year limit. The corrective action is unchanged: with no Class B, C or D assessment scheduled within 2 years, FedRAMP removes the listing "until they provide evidence of a scheduled assessment" | rules.py `rule MKT-IIP-DLA`; old statement `:378`, corrective action `:383` |
| FRC-APP-MLF | MUST / Providers (A-D) | Be listed before applying, including MKT-CSO-MLR, MKT-CSO-PML, MKT-IIP-AGU and MKT-IIP-DCP | `reference/fedramp-certification.md:288-293` |

- **Initial Implementation Phase.** "All cloud service providers must obtain a Initial Implementation Phase Marketplace Listing before they can apply for FedRAMP Certification" (`reference/marketplace-listing.md:300`). Providers are listed "as Implementing" (`providers/implement/index.md:51`). The plain-language obligations (website plus JSON, eligibility, a basic Trust Center, quarterly updates, assessment within 2 years) are at `providers/implement/marketplace.md:34-46`. That page was not updated for CR26.v33. The 2-year item is now met by applying for a Certification or scheduling an Initial FedRAMP Assessment (MKT-IIP-DLA), and at Class A a FedRAMP-compatible trust center is a MAY (CDS-CSO-UTC; see section 10).
- **CDS-CSO-PUB content** (MUST for Classes A-D). Before CR26.v33 its subset listed only B-D, and MKT-CSO-MLR and FRC-CLA-MFR pulled it in for listings and for Class A. Now the subset lists A-D and the rule has its own Class A list. Information must be public in human-readable **and JSON** format (`reference/certification-data-sharing.md:78`). Since CR26.v33 the list puts shared items first and class-specific items last (`rules/CHANGELOG.yml:22`). The 16 items for Classes B-D, in order:
  - FedRAMP ID;
  - service and deployment model, business category, and UEI;
  - sales and security contacts;
  - product website link, and a logo link that since 2026-10-05 "must be a valid image link, properly named, that will display in a browser without processing - transparent PNG preferred";
  - service description and service list;
  - documentation overview;
  - Trust Center landing page;
  - next OCR date;
  - secure configuration guidance link (B-D only);
  - current Recognized assessor (B-D only).

  The Class A list is the first 14 items; it omits the last two (`rules/CHANGELOG.yml:13`). It renders at `reference/certification-data-sharing.md:76-95`. The schema is the FedRAMP Certification Package Overview schema (rules JSON). Rev5 dates are obtain 2027-01-01 and maintain 2027-08-01.
- **Public JSON has to work for web applications.** Since 2026-10-05, FRC-CSO-JSN says "public JSON data MUST be supplied in a manner compatible with modern web frameworks" (`reference/fedramp-certification.md:130`). It names two things, each worded with a lowercase "should": CORS that lets web applications on another domain read the data, and headers that set at least `Content-Type` to `application/json` and `X-Content-Type-Options: nosniff` (`:132-133`). A CDS-CSO-PUB note adds that FedRAMP and agency GRC tools read this JSON with web-based automation (rules JSON). FRC-CSO-JSN binds Providers; no rule says the same of an assessor's or advisor's own JSON.
- **FedRAMP ID.** FedRAMP assigns it "after a cloud service offering is registered to be listed". Providers use a placeholder until then (CDS-CSO-FID note, `reference/certification-data-sharing.md:256`).
- **After listing:**
  - Classes B-D: updated service documentation and other materials must be published within 30 business days after finishing Transformative changes; the note says this covers "information listed in the marketplace" (SCN-TRF-UPD, `reference/significant-change-notification.md:631`).
  - Classes A-D: FedRAMP corrective actions "may vary from negative ratings in the FedRAMP Marketplace to suspension of FedRAMP Certification" (AFC-FRP-COR, `reference/addressing-fedramp-communication.md:185`). Since CR26.v33 the AFC subsets list A-D (`reference/addressing-fedramp-communication.md:40`).

**Assessors.**
- MKT-IAS-OFR requires Recognition "to be listed" (`reference/marketplace-listing.md:153`).
- MKT-IAS-WEB requires a website in "human-readable and JSON formats". It lists the same 4 items as the advisor rule, with "independent assessment service" and "independent services" wording, under the FedRAMP Assessor Information Schema `fedramp-assessor-information-schema-2026-06-24.json` (`:170-179`).
- MKT-IAS-LRQ requires the "Assessor Listing Request Form". Its link is "[For Assessors] Marketplace Listing Request Form", ticket_form_id=54220455254427, which has been a separate form from the advisors' one since 2026-10-05 (`:204-208`).
- The Marketplace "Assessors" tab can be filtered, and it shows "Remediation" status (`providers/implement/assessor.md:28-30,74`).
- An assessor listing "does NOT represent an endorsement" (`providers/implement/assessor.md:34`). This wording was corrected in 2026.09.13.02 (`changelog.md:115`).

**Advisors.** See section 6. `marketplace.md:58` summarizes the obligations as publish, request, and "respond to FedRAMP or GSA contact requests within the required timeframes."

**Delisting and adverse status**

| Party | Trigger | Result | Cite |
|---|---|---|---|
| Provider | No Class B/C/D assessment scheduled within 2 years of the initial IIP listing (the corrective action's wording; the CR26.v33 statement also accepts an application for Certification, see section 10) | Removed until a scheduled assessment is evidenced | MKT-IIP-DLA |
| Provider | Offering out of scope | Not listed | MKT-FRP-SOF; MKT-IIP-AGU notes |
| Provider | Elevated-reaction failure (A-D since CR26.v33; B-D before) | Possible negative Marketplace ratings, up to suspension | AFC-FRP-COR |
| Assessor | Recognition lost (A2LA lapse, ADA CAP rejected, revocation) | Cannot be listed | MKT-IAS-OFR; REC-IAS-ACC/ADA |
| Assessor | A2LA nonconformance not fixed in 75 days | Marked "In Remediation" on the Marketplace; CAP due | REC-IAS-ANR/RAS |
| Assessor | Revoked twice | Recognition never restored | REC-FRP-DRD |
| Advisor | No reply to FedRAMP's follow-up within 5 business days | Listing removed; at least 6 months ineligible unless extenuating | MKT-CAS-RFR |
| Advisor | Website or JSON non-compliance | **Not specified in corpus** | — |

## 10. Open questions and corpus inconsistencies

**Questions the corpus does not answer**
- **Recognition intake.** No form or intake procedure for obtaining Recognition is documented; only the conditions are (section 3).
- **REC-IAS-SEP scope.** The rule leaves several points open: what "advisory or consulting services" covers, when the clock starts, whether affiliates are covered, whether a different offering from the same provider is covered, and which exceptions have been published (section 5).
- **Advisor schema fields vs the rule.** The schema the rule names (`reference/marketplace-listing.md:231`) is bundled at `corpus/schemas/fedramp-advisor-information-schema-2026-06-24.json`. It requires fields — including `advisorName` and `logo` — that MKT-CAS-WEB's list does not mention, and no rule obliges advisors to validate against it (see `known-gaps.md` C5).
- **Listing upkeep.** No update or renewal cadence and no website-noncompliance consequence is stated for advisor or assessor listings.
- **Trust center at Class A.** Since CR26.v33, CDS-CSO-UTC makes a FedRAMP-compatible trust center a MAY for Class A, and its Class A note says "Some sort of trust center is still necessary". FedRAMP's notes for the release say providers "need a trust center" (`rules/CHANGELOG.yml:13`), and CDS-CSO-PUB's Class A list asks for a "Link to Trust Center landing page". No Class A rule with MUST force requires a trust center by itself, and the CDS-TRC rules list only B-D. The listing narrative asks for "a basic FedRAMP-compatible Trust Center" (`providers/implement/marketplace.md:39`).

**Places the corpus is inconsistent**
- **No Advisors link on the Marketplace page.** `marketplace.md:24-46` has Products, Agencies and Assessors browse cards, even though advisors are part of the catalog (`marketplace.md:20`).
- **Form names differ between rule text and link.** MKT-IAS-LRQ and MKT-CAS-LRQ say "Assessor Listing Request Form" and "Advisor Listing Request Form"; their links are labelled "[For Assessors] Marketplace Listing Request Form" and "[For Advisors] Marketplace Listing Request Form" (`reference/marketplace-listing.md:204,208,267,271`). Two older mismatches are gone: each rule has linked to its own form since 2026-10-05, and MKT-CSO-PML's text, which said "Providing", has said "Provider" like its link since 2026-10-31 (`:120,124`; `changelog.md:54`).
- **Assessment deadline wording differs.** Since CR26.v33, MKT-IIP-DLA's statement lets a provider advance by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment, and names no class. Its unchanged corrective action still applies when a provider fails "to schedule an assessment for a FedRAMP Certification Class B, C, or D" (`reference/marketplace-listing.md:383`). The narrative says "beginning an assessment … of some kind" (`providers/implement/marketplace.md:44-45`). FRC-APP-MLF lists AGU and DCP but not DLA.
- **Direct-use wording differs.** MKT-IIP-AGU says "used directly by agency customers". `providers/index.md:20-22` says "multiple federal agency customers" and "government-wide".
- **Is an assessor always needed?** `providers/start/advisor.md:22` says "All cloud service providers work with an independent assessor". `providers/implement/index.md:53` says Class A can skip one, and since CR26.v33 so does IVV-CSX-AIA ("a separate FedRAMP independent assessment is not necessary"). FRC-CLA-IVV, the MAY rule this point relied on before, was removed (`rules/CHANGELOG.yml:7`).
- **Class A statements sit under B-D applicability (settled in CR26.v33).** Before CR26.v33, IVV-CSX-AIA and IVV-CSO-FIA carried Class A statements although their subset applicability listed only B-D. CR26.v33 reads a rule's classes from its subset plus the rule's own class settings (`rules/CHANGELOG.yml:33`). IVV-CSX-AIA adds Class A that way; IVV-CSO-FIA has no Class A entry, so it no longer applies to Class A. FRC-CLA-IVV is gone, so the rules no longer describe an optional Class A IVV. The assessor IAS rules still list B-D.
- **Missing subsets and paths.** `rules.md:77-79` describes "20x-Specific" and "Rev5-Specific Independent Assessor Responsibilities" subsets, but none exist in IVV. Only `assessors/rules/` exists.
- **CDS-CSO-PUB dates vs listing dates.** MKT-CSO-MLR (effective 2026-07-04) requires CDS-CSO-PUB, whose Rev5 obtain date is 2027-01-01. **Inference:** address it for any listing request anyway.

## 11. Where to look

| Question type | Files | Command |
|---|---|---|
| Exact advisor obligations | `advisors/rules/marketplace-listing.md`; `reference/marketplace-listing.md:219-295` | `python3 scripts/rules.py party Advisors --full` |
| What advisors are and aren't | `advisors/index.md`; `responsibilities/advisors.md`; `providers/start/advisor.md`; `definitions.md:78-92` | `python3 scripts/rules.py define "Advisor"` |
| Assessor Recognition requirements, revocation, FOCI | `assessors/rules/fedramp-recognition.md`; `reference/fedramp-recognition.md`; `authority/law/assessment.md` | `python3 scripts/rules.py family REC` |
| Advisor-then-assessor conflicts | `reference/fedramp-recognition.md:375-394`; `advisors/index.md:23-27` | `python3 scripts/rules.py rule REC-IAS-SEP IVV-IAS-SHA IVV-CSO-RAA` |
| IVV by track or class | `reference/independent-verification-and-validation.md`; provider views `providers/20x/<a,b,c>/independent-verification-and-validation.md`; `providers/rev5/<b,c,d>/independent-verification-and-validation.md` | `python3 scripts/rules.py family IVV`; `python3 scripts/rules.py search "." --family IVV --track rev5 --class D`; `python3 scripts/rules.py search . --family IVV --class A` |
| How to perform or report assessments | `assessors/fedramp-assessments/{index,20x,rev5}.md`; `assessors/updating/changes.md` | `python3 scripts/rules.py party Assessors` |
| Class A and independent assessment | `reference/fedramp-certification.md:187-261`; `providers/implement/index.md:53` | `python3 scripts/rules.py rule FRC-CLA-ASF FRC-CLA-EAM FRC-CLA-KSI IVV-CSX-AIA`; `python3 scripts/rules.py profile 20x A` |
| Provider accountability when using third parties | `reference/fedramp-certification.md:147-164,363-383`; `responsibilities/providers.md` | `python3 scripts/rules.py rule FRC-CSO-MRA FRC-APP-NTP` |
| CSO listing eligibility and mechanics | `providers/implement/marketplace.md`; `providers/20x/b/marketplace-listing.md`; `reference/marketplace-listing.md`; `providers/index.md`; `scope.md` | `python3 scripts/rules.py family MKT`; `python3 scripts/rules.py rule FRC-APP-MLF CDS-CSO-PUB CDS-CSO-FID` |
| Assessor listing | `assessors/rules/marketplace-listing.md`; `providers/implement/assessor.md` | `python3 scripts/rules.py rule MKT-IAS-OFR MKT-IAS-WEB MKT-IAS-LRQ` |
| Dates and recent changes | `timeline.md`; `changelog.md` (to 2026.11.02.01); `rules/CHANGELOG.yml` (CR26.v33); `providers/updating/deadlines/*` | `python3 scripts/rules.py dates --family MKT`; `python3 scripts/rules.py changed --since 2026-07-01` |
| What FedRAMP won't do for advisors or intermediaries | `support.md:136-204`; `responsibilities/fedramp.md` | — |
