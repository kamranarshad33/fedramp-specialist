# FedRAMP 2026 corpus: known gaps, contradictions and errata

_Re-checked on 2026-12-18 against rules CR26.v33 (released 2026-12-03), the 2026-11-03 markdown snapshot and the 11 schemas in `corpus/schemas/` (fetched 2026-12-17). The markdown snapshot was built from rules@64fa7695, release 2026.11.02.01, so it predates CR26.v33 (A10). Every item was read against the CR26.v33 JSON, and every entry that touches a rule, definition or schema changed since 2026.11.02.01 was revised. Items CR26.v33 settled are marked resolved and keep their IDs. Earlier passes: rules 2026.11.02.01 on 2026-11-21, and the full list on 2026-09-16. It starts from the research team's 125 gap reports and 43 verifier concerns: items the corpus answers, tooling-only items and duplicates were removed._

## How to use this list

This file shows where the corpus runs out, contradicts itself, or is unclear. It never supplies the missing rule. If a question lands on one of these items, do not fill the gap from memory or from how FedRAMP worked before 2026.

**Default way to answer**
1. Quote both sources, or say plainly that the corpus is silent.
2. Give the stricter reading and label it as the stricter reading.
3. Say that FedRAMP has not resolved the point in the corpus. Where a FedRAMP decision is needed, the provider should ask FedRAMP directly; FedRAMP usually turns intermediaries away (`support.md:142-146`).

**Conventions**
- Bare paths are relative to `corpus/2026-markdown/`. `schemas/` means `corpus/schemas/`.
- `R` means `python3 ~/.claude/skills/fedramp-specialist/scripts/rules.py`.
- A rule ID cites the JSON record (`R rule <ID>`).
- `rules/<path>` means `corpus/rules/<path>`, FedRAMP's rules repository. The CR26.v33 release notes are in `rules/CHANGELOG.yml`; `changelog.md` stops at release 2026.11.02.01 (A10).
- "Inference:" marks reasoning the corpus does not state.

**Categories**

| Category | Meaning |
|---|---|
| CONTRADICTION | Two corpus sources disagree. |
| APPLICABILITY-MISMATCH | JSON metadata (subset classes, paths, status) disagrees with rule-level statements or rendered pages. |
| DATE-CONFLICT | Effective dates or deadlines disagree or cannot all be true. |
| NARRATIVE-VS-RULE | Guidance prose says something different from the rule text. |
| SILENT | The corpus does not address a question practitioners will ask. |
| ERRATUM | A typo, a wrong name or a broken pointer in the corpus itself. |

Within each category, the items a CSP advisor is most likely to hit come first.

**Keeping the list current.** FedRAMP can fix any of these items upstream. After `sync.sh --force`, check `rules/CHANGELOG.yml`, `changelog.md` and `R changed --since 2026-12-04` before presenting an item as still open; the per-rule histories miss many changes (C8). When the corpus resolves an item, mark it resolved and say how. Keep its ID: other guides cite items by ID.

### Reported gaps that the corpus does answer

Do not present these as gaps:
- **OSCAL.** A rule does name OSCAL: AGU-AGC-GRC lists "Open Security Controls Assessment Language (OSCAL)" and "JSON".
- **Agency sponsor.** There is a narrative definition: "the agency that completes the first agency authorization used to support a FedRAMP Rev5 Agency Certification request" (`agencies/sponsoring/index.md:30`).
- **Program path.** FRD-CPH defines Certification Path, including certification "directly from FedRAMP itself", so the Program path has a definition.
- **Key Security Indicator.** The term has no FRD entry. The FRD purpose statement (JSON `FRD.info.purpose`) says plain-language meaning applies where no definition exists, and `providers/20x/key-security-indicators/index.md:14-23` explains the term.
- **"FedRAMP authorized".** Where `scope.md` uses this phrase, it is an accepted alternate form: FRD-FCT lists "FedRAMP authorized" among the alts for FedRAMP Certified.
- **Official JSON schemas.** They are bundled, including the advisor and assessor information schemas (`schemas/MANIFEST.json`).
- **Board-designated scope exclusions.** The sixth M-24-15 out-of-scope category is restated at `scope.md:67-68`. What the corpus lacks is any list of designated categories (S19).
- **Class A Ongoing Certification Reports.** CCM-OCR-AVL applies to Class A (MUST). Its subset lists Classes B–D, but since CR26.v33 the rule sets Class A `applicable: true` and has its own Class A list (A7). Before CR26.v33 it reached Class A through FRC-CLA-MFR.
- **Removed agency rules.** CCM-AGM-NAR, CCM-AGM-NFA, VER-AGM-DRE and VER-AGM-NFR were removed on 2026-06-25 as duplicates of AGU-AGC-NAI and AGU-AGC-NAR (`changelog.md:195`). Cite the AGU rules.
- **Reported JSON quirks.** The quirks reported for FRC-APS-ATO (20x dates) and VER-FRP-ARP/ADV (affected party) are not present in the JSON.
- **Force words in Class A lists.** No longer arises. CR26.v33 removed FRC-CLA-MFR, FRC-CLA-RFR and FRC-CLA-OFR (`rules/CHANGELOG.yml:7`), so each rule now carries its own Class A force (`R profile 20x A`). While the lists existed, every listed rule with a Class A statement had the list's force. CPO-CSF-CPM, which had none, left FRC-CLA-RFR on 2026-10-31 (A6).
- **Tool defects.** The rules.py problems (search coverage, the `party --full` subset label, control-ID matching) are fixed, and they were never corpus gaps. Since CR26.v33, `R search --class` reads classes FedRAMP's way (A1). For what a Class A provider must meet, use `R profile 20x A` (71 rules). `R search . --class A --brief` returns 122, because it also lists the rules for agencies (19), FedRAMP (13), assessors (16) and advisors (3).

## Contents

- [CONTRADICTION](#contradiction) — 9 items
  - [C1. Class A suitability is described two ways](#c1-class-a-suitability-is-described-two-ways)
  - [C2. "FedRAMP no longer uses impact levels", yet the corpus uses them](#c2-fedramp-no-longer-uses-impact-levels-yet-the-corpus-uses-them)
  - [C3. Class A now, Rev5 Program Certification later?](#c3-class-a-now-rev5-program-certification-later)
  - [C4. June 11, 2027 ends new applications or new certifications?](#c4-june-11-2027-ends-new-applications-or-new-certifications)
  - [C5. Advisor website data: the rule's list and the schema's required fields differ](#c5-advisor-website-data-the-rules-list-and-the-schemas-required-fields-differ)
  - [C6. Where to send notices: email or form](#c6-where-to-send-notices-email-or-form)
  - [C7. Agency review of Ongoing Certification Reports: SHOULD or MUST](#c7-agency-review-of-ongoing-certification-reports-should-or-must)
  - [C8. The changelog and the per-rule history disagree](#c8-the-changelog-and-the-per-rule-history-disagree)
  - [C9. VDR-TFR-NMV: the change record says Class A SHOULD, the data excludes Class A](#c9-vdr-tfr-nmv-the-change-record-says-class-a-should-the-data-excludes-class-a)
- [APPLICABILITY-MISMATCH](#applicability-mismatch) — 10 items
  - [A1. Resolved in CR26.v33: Class A obligations sat inside subsets tagged Classes B–D](#a1-resolved-in-cr26v33-class-a-obligations-sat-inside-subsets-tagged-classes-bd)
  - [A2. Resolved in CR26.v33: What a Class A certification package must contain](#a2-resolved-in-cr26v33-what-a-class-a-certification-package-must-contain)
  - [A3. Leaving the Initial Implementation Phase: the statement and the corrective action differ](#a3-leaving-the-initial-implementation-phase-the-statement-and-the-corrective-action-differ)
  - [A4. Resolved in CR26.v33: Moving between classes, especially on 20x](#a4-resolved-in-cr26v33-moving-between-classes-especially-on-20x)
  - [A5. 20x Class D appears in rules but is not yet offered](#a5-20x-class-d-appears-in-rules-but-is-not-yet-offered)
  - [A6. Resolved: FRC-CLA-RFR recommended a Rev5 rule to Class A](#a6-resolved-frc-cla-rfr-recommended-a-rev5-rule-to-class-a)
  - [A7. OCR contents: "(if applicable)" versus required schema keys](#a7-ocr-contents-if-applicable-versus-required-schema-keys)
  - [A8. The AGU (agency) family is marked "placeholder"](#a8-the-agu-agency-family-is-marked-placeholder)
  - [A9. Generated 20x pages show an Agency path](#a9-generated-20x-pages-show-an-agency-path)
  - [A10. The markdown pages predate CR26.v33](#a10-the-markdown-pages-predate-cr26v33)
- [DATE-CONFLICT](#date-conflict) — 9 items
  - [D1. When "until next assessment" grace periods end](#d1-when-until-next-assessment-grace-periods-end)
  - [D2. Resolved in CR26.v33: FRC-CLA-MFR required VDR-CSO-DET before the VDR rules took effect](#d2-resolved-in-cr26v33-frc-cla-mfr-required-vdr-cso-det-before-the-vdr-rules-took-effect)
  - [D3. The listing rule requires a rule that is not yet effective for Rev5](#d3-the-listing-rule-requires-a-rule-that-is-not-yet-effective-for-rev5)
  - [D4. FedRAMP Ready conversion dates and criteria](#d4-fedramp-ready-conversion-dates-and-criteria)
  - [D5. Lost Sponsor/Ready Conversion pipeline dates](#d5-lost-sponsorready-conversion-pipeline-dates)
  - [D6. The Important Dates page conflicts with the ruleset dates](#d6-the-important-dates-page-conflicts-with-the-ruleset-dates)
  - [D7. AFC and SCG dates predate the rules](#d7-afc-and-scg-dates-predate-the-rules)
  - [D8. M-24-15 release year](#d8-m-24-15-release-year)
  - [D9. The definitions grace date is earlier than their obtain date](#d9-the-definitions-grace-date-is-earlier-than-their-obtain-date)
- [NARRATIVE-VS-RULE](#narrative-vs-rule) — 8 items
  - [N1. "Every provider works with an independent assessor"](#n1-every-provider-works-with-an-independent-assessor)
  - [N2. Listing obligations: the narrative asks for more, or different, than the rules](#n2-listing-obligations-the-narrative-asks-for-more-or-different-than-the-rules)
  - [N3. "Multiple federal agency customers" versus "agency customers"](#n3-multiple-federal-agency-customers-versus-agency-customers)
  - [N4. Agency add-on requirements: "expected and acceptable" versus AGU-AGC-NAR](#n4-agency-add-on-requirements-expected-and-acceptable-versus-agu-agc-nar)
  - [N5. "Optional OSCAL" has no rule behind it](#n5-optional-oscal-has-no-rule-behind-it)
  - [N6. "Every rule, every assessment" versus 3-year control rotation](#n6-every-rule-every-assessment-versus-3-year-control-rotation)
  - [N7. A security assessment report in transformative-change notices](#n7-a-security-assessment-report-in-transformative-change-notices)
  - [N8. Class A trust center: MAY in the rule, necessary in its note](#n8-class-a-trust-center-may-in-the-rule-necessary-in-its-note)
- [SILENT](#silent) — 25 items
  - [S1. How long a Class A certification lasts](#s1-how-long-a-class-a-certification-lasts)
  - [S2. New certification for providers that run their own infrastructure after June 11, 2027](#s2-new-certification-for-providers-that-run-their-own-infrastructure-after-june-11-2027)
  - [S3. How a provider finds an agency sponsor](#s3-how-a-provider-finds-an-agency-sponsor)
  - [S4. FedRAMP review time, fees, appeals and total duration](#s4-fedramp-review-time-fees-appeals-and-total-duration)
  - [S5. Mapping scanner severity to PAIN](#s5-mapping-scanner-severity-to-pain)
  - [S6. What happens when SHOULD timeframes are missed](#s6-what-happens-when-should-timeframes-are-missed)
  - [S7. Incident report clocks](#s7-incident-report-clocks)
  - [S8. Who decides that a trust center is "FedRAMP-compatible"](#s8-who-decides-that-a-trust-center-is-fedramp-compatible)
  - [S9. Existing Rev5 authorizations: class, transition and end date](#s9-existing-rev5-authorizations-class-transition-and-end-date)
  - [S10. M-24-15 mechanisms with no mapping in the 2026 rules](#s10-m-24-15-mechanisms-with-no-mapping-in-the-2026-rules)
  - [S11. Class A materials for a provider with a full Rev5 certification](#s11-class-a-materials-for-a-provider-with-a-full-rev5-certification)
  - [S12. Advisor independence and disclosure](#s12-advisor-independence-and-disclosure)
  - [S13. Whether an advisor may contact FedRAMP](#s13-whether-an-advisor-may-contact-fedramp)
  - [S14. Keeping an advisor listing current, and where advisors appear](#s14-keeping-an-advisor-listing-current-and-where-advisors-appear)
  - [S15. Advisors at Quarterly Reviews](#s15-advisors-at-quarterly-reviews)
  - [S16. Assessor independence details and Recognition intake](#s16-assessor-independence-details-and-recognition-intake)
  - [S17. Resolved in CR26.v33: Which assessor rules govern an optional Class A assessment](#s17-resolved-in-cr26v33-which-assessor-rules-govern-an-optional-class-a-assessment)
  - [S18. How force words and provider-style dates bind agencies](#s18-how-force-words-and-provider-style-dates-bind-agencies)
  - [S19. Statutory and M-24-15 duties that have no rule, and unlisted scope exclusions](#s19-statutory-and-m-24-15-duties-that-have-no-rule-and-unlisted-scope-exclusions)
  - [S20. Sunset of the FedRAMP Authorization Act](#s20-sunset-of-the-fedramp-authorization-act)
  - [S21. Documents the corpus relies on but does not contain](#s21-documents-the-corpus-relies-on-but-does-not-contain)
  - [S22. Undated future milestones](#s22-undated-future-milestones)
  - [S23. Schema versioning](#s23-schema-versioning)
  - [S24. KEV due dates versus BOD 26-04 Table 1](#s24-kev-due-dates-versus-bod-26-04-table-1)
  - [S25. How far a control's FedRAMP guidance reaches (IA-05 and assurance levels)](#s25-how-far-a-controls-fedramp-guidance-reaches-ia-05-and-assurance-levels)
- [ERRATUM](#erratum) — 11 items
  - [E1. Nonexistent rule ID "IFP-APP-AFC"](#e1-nonexistent-rule-id-ifp-app-afc)
  - [E2. "FedRAMP Certification Act"](#e2-fedramp-certification-act)
  - [E3. Example rule ID "VDR-RPT-VDT"](#e3-example-rule-id-vdr-rpt-vdt)
  - [E4. The accepted-vulnerability definition points to the wrong family](#e4-the-accepted-vulnerability-definition-points-to-the-wrong-family)
  - [E5. "Accepted Weaknesses" versus Accepted Vulnerability](#e5-accepted-weaknesses-versus-accepted-vulnerability)
  - [E6. Resolved: FRC-CCL-DCC note said "with" where "without" was meant](#e6-resolved-frc-ccl-dcc-note-said-with-where-without-was-meant)
  - [E7. Listing form names differ between rule text and link](#e7-listing-form-names-differ-between-rule-text-and-link)
  - [E8. Legacy or wrong names in narrative and guidance](#e8-legacy-or-wrong-names-in-narrative-and-guidance)
  - [E9. Typos in rule and definition text](#e9-typos-in-rule-and-definition-text)
  - [E10. Navigation text points to files and subsets that do not exist](#e10-navigation-text-points-to-files-and-subsets-that-do-not-exist)
  - [E11. KSI change records name a field the data does not use](#e11-ksi-change-records-name-a-field-the-data-does-not-use)

## CONTRADICTION

### C1. Class A suitability is described two ways
- **Evidence.**
  - Provider guidance says Class A Certifications "include adequate information for most non-sensitive use cases and some Low, Moderate, or High security objectives" (`providers/start/class.md:101`).
  - Agency guidance says Class A is "Adequate for use in pilots, during configuration and testing, or for extremely low or negligible risk use cases" (`agencies/use/classes.md:56`).
  - Neither table is a rule. The only rule on agency use of Class A is AGU-USE-CLA: agencies SHOULD NOT authorize Class A use for more than 12 months unless the offering is "actively seeking" Class B, C, or D.
- **Consequence.** A provider told that Class A covers some Moderate or High use may meet agency buyers who have been told it covers pilots and negligible-risk use only.
- **How to answer meanwhile.** Quote both tables and AGU-USE-CLA. For sales planning, use the agency table, which is the narrower reading. The authorizing official makes the call (`providers/start/class.md:95-97`). FedRAMP has not reconciled the two tables.

### C2. "FedRAMP no longer uses impact levels", yet the corpus uses them
- **Evidence.**
  - `providers/start/advisor.md:85` calls an advisor who talks about impact levels (Low, Moderate, High) "an immediate warning", "because FedRAMP no longer uses that terminology".
  - The rest of the corpus still uses the terms:
    - FRD-SCT defines Security Category and lists "impact level" and "impact levels" as alternate forms (`definitions.md:1243`, `:1248`).
    - CDS-CSO-PUB requires a service list with security categories.
    - FRC-CLA-ASF accepts FedRAMP Rev5 "at any historical Impact Level" and GovRAMP "at any Impact Level".
    - Both class tables are written in Low/Moderate/High terms (`providers/start/class.md:95-104`; `agencies/use/classes.md:54-59`).
    - `providers/updating/changes.md:32` maps Impact Levels to Certification Classes and says agencies must still set impact levels under FIPS 200.
- **Consequence.**
  - Advisory copy that leads with impact levels trips the red-flag warning.
  - Copy that avoids the terms entirely cannot explain security categories or FRC-CLA-ASF.
- **How to answer meanwhile.**
  - Use "Certification Class" for the FedRAMP certification level.
  - Use "security category" (FRD-SCT) for categorizing data and services, and "impact level" only for the agency's own system.
  - Never describe a FedRAMP Certification as being "at" an impact level. Classes do not map one-to-one to impact levels (`providers/start/class.md:76-78`).

### C3. Class A now, Rev5 Program Certification later?
- **Evidence.**
  - Until CR26.v33, FRC-CLA-MFR's note said the Key Security Indicators were required for Class A "even if the provider intends to pursue a Rev 5 Program Certification path in the future" (`reference/20x/a/fedramp-certification.md:289`). The note was added on 2026-07-14 (`changelog.md:135`). CR26.v33 removed FRC-CLA-MFR (`rules/CHANGELOG.yml:7`). FRC-CLA-KSI, which now sets the Class A KSIs, has no such note, but the pages still show the old one (A10).
  - FRC-CSO-POP says Providers MUST NOT seek both a Rev5 Program Certification and a 20x Program Certification for the same offering. Its note permits a Rev5 Agency Certification alongside a 20x Program Certification, though it is "strongly discouraged".
  - `providers/start/path.md:35` names the Agency path as the route from 20x Class A to Rev5 Class B, C, or D.
  - Rev5 Program pipelines are limited to Lost Sponsor/Ready Conversion cases and close on June 11, 2027 (`providers/start/path.md:58-59`, `:73-91`).
- **Consequence.** A client planning "20x Class A, then Rev5 Program Class B" may be planning something FRC-CSO-POP forbids. Inference: this depends on whether "seek both" also covers seeking one while holding the other.
- **How to answer meanwhile.** Stricter reading: do not plan a Rev5 Program Certification for an offering that holds or is seeking a 20x Program Certification. Move to Rev5 by the Agency path (`providers/start/path.md:35`), or stay on 20x and upgrade under FRC-CCL-UCC (A4). FRC-CSO-POP does not say whether holding one certification while seeking the other counts as seeking both.

### C4. June 11, 2027 ends new applications or new certifications?
- **Evidence.**
  - "Stop accepting any new FedRAMP Rev5 Certifications on June 11, 2027" (`providers/updating/changes.md:38`).
  - Other pages speak of applications:
    - "stop accepting applications for new FedRAMP Rev5 Certifications" (`providers/rev5/index.md:14`)
    - "no longer accept applications" (`timeline.md:28`)
    - "No new applications ... will be accepted" (`providers/updating/deadlines/index.md:32`)
  - Agencies are told to reach "the FedRAMP submission stage before the Rev5 application cutoff" (`agencies/sponsoring/index.md:26`).
- **Consequence.** The corpus does not say what happens to a Rev5 application that is submitted before June 11, 2027 but not yet decided on that date.
- **How to answer meanwhile.** Most sources say the cutoff applies to applications, so a Rev5 application must be submitted before June 11, 2027. The stricter plan is to have the certification decided by that date. FedRAMP offers only a 30-day goal for an initial decision, with no SLA (`providers/implement/get-certified.md:47-52`), so leave margin.

### C5. Advisor website data: the rule's list and the schema's required fields differ
- **Evidence.**
  - MKT-CAS-WEB (MUST, Advisors) requires a website that publicly supplies, "in consistent machine-readable and human-readable formats":
    - a general description of the service
    - contact information
    - the types of services offered
    - optionally, customer attestations or references
  - The rule names the schema `fedramp-advisor-information-schema-2026-06-24.json`. That schema requires `advisorName`, `logo`, `serviceDescription`, `contactInformation` and `servicesOffered` (`schemas/fedramp-advisor-information-schema-2026-06-24.json`). Name and logo are not on the rule's list.
  - FRC-CSO-JSN, the rule that requires JSON to validate against its schema, binds only Providers. No advisor rule says the advisor JSON must validate.
- **Consequence.** An advisor file that covers everything on the rule's list can still fail the official schema.
- **How to answer meanwhile.** Stricter reading, and our practice: publish advisor JSON that validates against the bundled schema, so it includes name and logo, plus a human-readable page with the same facts. The duty to validate is an inference, not rule text.

### C6. Where to send notices: email or form
- **Evidence.**
  - **General support.** `support.md:166-173` says web forms are not yet available on that page, tells readers to use info@fedramp.gov "in the interim", and says email support for private entities will end "in the near term", with no date.
  - **Rules that name forms.** Many rules name help.fedramp.gov forms: AFC-CSO-NOC, FRC-APP-AFC, MKT-CSO-PML, MKT-CAS-LRQ, MKT-IAS-LRQ, REC-IAS-AFI, REC-IAS-CFI, AGU-AGC-NAA, AGU-AGC-NAI and AGU-USE-NFC. MKT-CSO-PML's note says FedRAMP "does not accept applications for a FedRAMP Marketplace Listing via email!" CDS-UTC-AAD also named a form until CR26.v33 removed it (`rules/CHANGELOG.yml:23`).
  - **Two channels in one rule.** Since CR26.v33, AFC-CSO-NOC gives two methods for a security inbox change: update the public information (CDS-CSO-PUB) if the inbox is listed there, otherwise use the form (`rules/CHANGELOG.yml:24`).
  - **Agency concerns.** `agencies/support/concerns.md:21` tells agencies to email info@fedramp.gov about compliance concerns, but AGU-USE-NFC names the "Report Concerns on Ongoing Certifications" form.
  - **Agency additional requirements.** AGU-AGC-NAR and AGU-AGC-TPP name info@fedramp.gov for the demonstrable-need notice. AGU-AGC-NAI names a form whose title covers "Additional Information, Security Requirements, or Certification Change". CDS-CSF-TCM names info@fedramp.gov.
- **Consequence.** A notice sent through the wrong channel may not count, for example a listing request sent by email.
- **How to answer meanwhile.**
  - Use the channel in the specific rule's notification field (`R rule <ID>` prints it). Where a rule names a form, use the form. Where it names two, its notes say which one applies.
  - For help that no rule covers, info@fedramp.gov is the only channel the corpus currently gives. Mention that FedRAMP is moving away from email.

### C7. Agency review of Ongoing Certification Reports: SHOULD or MUST
- **Evidence.**
  - AGU-USE-ROR: Agencies SHOULD review each Ongoing Certification Report. It covers Classes A–D and is effective 2026-07-04.
  - CCM-AGM-ROR: Agencies MUST review each Ongoing Certification Report, in nearly identical words. It covers Classes B–D only, with these dates:
    - 20x: obtain 2026-07-04, maintain 2027-01-01
    - Rev5: obtain 2027-01-01, maintain 2027-04-02, grace 2027-10-01
  - The 2026-06-25 release removed other duplicate CCM and VER agency rules but kept this pair (`changelog.md:195`).
- **Consequence.** Agencies, and providers planning Quarterly Reviews, cannot tell whether OCR review is mandatory.
- **How to answer meanwhile.** For Class B–D offerings, the stricter reading is CCM-AGM-ROR (MUST) from its track's dates. For Class A, only AGU-USE-ROR (SHOULD) applies. Quote both rules and say FedRAMP has not reconciled them.

### C8. The changelog and the per-rule history disagree
- **Evidence.**
  - **Release 2026.09.13.02** (`changelog.md:106-124`) lists these changes:
    - AGU-USE-ABU
    - CCM-QTR-SAR timeframe metadata
    - the Rev5 grace move to 2027-07-01 for CPO-CSO-OVR, CPO-CSO-MTD, CPO-CSO-OSA and CPO-CSF-CPM
    - class narrowing for CPO-CSF-CPM and FRC-CCL-UCC/DCC/DNP
    - timeframe metadata for IVV-CSF-MCA, MKT-CAS-RFR, MKT-IIP-DLA and VDR-TFR-NMV

    None of these appears in the rules' `updated` history. The records dated 2026-09-13 cover only IEC-CSO-OIR, CCM-OCR-AVL, AGU-AGC-LIA and five FRD force definitions.
  - **Release 2026.07.14.01** lists edits to FRD-PAI and FRC-CSO-PKG (`changelog.md:132-133`) that their histories lack.
  - **Launch.** The changelog says it covers releases "after June 23, 2026" (`changelog.md:12`), but it has no entry for the 2026-06-24 launch.
  - **Releases after 2026.09.13.02.**
    - FRC-CSX-MOT was removed on 2026-10-08 (`changelog.md:50`). A removed rule takes its history with it, so `R changed` shows nothing.
    - Release 2026.11.02.01 marked one notification of IEC-CSO-IIR, IEC-CSO-OIR and IEC-CSO-FIR optional. The changelog itself says the `updated` array "was not updated for this change" (`changelog.md:30-32`).
    - The rules JSON carried a version 2026.10.13.01 with 75 records that read "Updated control mappings" (repo history of `corpus/rules`). The changelog has no entry for it; its next entry, 2026.10.14.01, says "No rules were harmed" (`changelog.md:37-39`).
    - The 2026.11.02.01 rules dropped the `reference` fields of FRD-FCT, FRD-FCR, FRD-VRF and FRD-VLN. Neither source mentions it (JSON diff against 2026.10.13.01).
  - **Release CR26.v33.** Its notes are in `rules/CHANGELOG.yml`, not in `changelog.md` (A10). That file holds only the latest release: the CR26.v33 entry replaced the 2026.11.02.01 one (repo history of `corpus/rules`).
    - Most of its class changes left no history entry. CCM-OCR-AVL, CPO-CSO-OVR and VDR-CSO-DET now cover Class A in their own data, and CCM-QTR-MTG and IVV-CSO-FIA no longer do, with no record of either change (`R rule <ID>`). VDR-TFR-PVR lost its Class A timeframe table with no record either (`rules/CHANGELOG.yml:16`).
    - Five rules were removed, so they left no record: FRC-CLA-MFR, FRC-CLA-RFR, FRC-CLA-OFR and FRC-CLA-IVV (`rules/CHANGELOG.yml:7`), and CDS-UTC-AAD (`rules/CHANGELOG.yml:23`).
    - Its notes also list changes that release 2026.11.02.01 already carried: FRD-MAS (`rules/CHANGELOG.yml:21`; `changelog.md:25`), the optional incident-report notification (`rules/CHANGELOG.yml:25`; `changelog.md:30-32`), and the MKT-CSO-PML and KSI-SCR-MIT wording (`rules/CHANGELOG.yml:30`; `changelog.md:33-34`).
    - One record contradicts the data (C9), and 41 KSI records name a field the data does not use (E11).
- **Consequence.** Relying on `R changed` alone understates what moved. A date or class change, or the removal of a rule, can be missed.
- **How to answer meanwhile.** For "what changed" questions, read the release notes (`changelog.md` up to 2026.11.02.01, `rules/CHANGELOG.yml` for CR26.v33) and the per-rule history, and treat a change listed in either one as real. Where it matters, also diff the JSON between two versions; `corpus/rules` keeps the history. For the current state, read the dates and applicability directly (`R dates`, `R rule`, `R profile`) instead of relying on the histories.

### C9. VDR-TFR-NMV: the change record says Class A SHOULD, the data excludes Class A
- **Evidence.**
  - VDR-TFR-NMV's change record of 2026-12-01 reads "Changed Class A to SHOULD." (`R rule VDR-TFR-NMV`).
  - Its data sets Class A `applicable: false` and has no Class A statement. The rule applies to Classes B–D only: MUST verify and validate non-machine-based information resources at least once every 3 months.
  - FedRAMP's release notes list non-machine verification among the rules "excluded from the Class A rules" (`rules/CHANGELOG.yml:16`).
  - The rule is not in the 20x Class A provider profile (`R profile 20x A`).
- **Consequence.** A reader of the rule's history, or of `R changed`, expects a Class A SHOULD that the data does not contain.
- **How to answer meanwhile.** Go by the data and the release notes: VDR-TFR-NMV does not apply to Class A. Mention the change record only if a client cites it, and say FedRAMP has not corrected it.

## APPLICABILITY-MISMATCH

### A1. Resolved in CR26.v33: Class A obligations sat inside subsets tagged Classes B–D
- **What it was.** Until CR26.v33, Class A applicability had two layers that disagreed.
  - `rules.md:63` says class applicability "is universal by default". In the JSON, however, 33 of the 45 family-level subsets listed Classes B–D only.
  - **Class A statements in B–D subsets.** These 21 rules carried Class A statements although their subsets listed B–D (22 until FRC-CSX-MOT was removed on 2026-10-08):
    - CCM-QTR-MTG
    - CDS-CSO-AVR, CDS-CSO-PSM
    - CMU-CSO-UVM
    - CPO-CSO-OSA
    - FRC-CSX-VVK, FRC-CSX-VVR
    - IEC-CSO-IIR, IEC-CSO-OIR, IEC-CSO-FIR
    - IVV-CSO-FIA, IVV-CSX-AIA
    - SDR-CSX-KMT
    - VDR-TFR-PDD, VDR-TFR-PCD, VDR-TFR-PVR, VDR-TFR-PSD
    - VER-TFR-MRH, VER-TFR-EVU, VER-TFR-IRI, VER-TFR-NRI

    VDR-TFR-MVX (20x) had the same pattern.
  - **AFC-FRP-ERT.** This FedRAMP obligation sat in a B–D subset yet set a Class A default timeframe (5th business day).
  - **FRC-CLA-MFR's list.** Every non-FRC rule that FRC-CLA-MFR made mandatory for Class A sat in a subset tagged B–D:
    - MAS-CSO-IIR
    - CDS-CSO-PUB, CDS-CSO-UTC, CDS-UTC-AAD
    - AFC-CSO-INB, AFC-CSO-RCV, AFC-CSO-CRA
    - IEC-CSO-EFR, IEC-CSO-FIR
    - VDR-CSO-DET
    - CCM-OCR-AVL, CCM-OCR-NRD
    - IVV-CSX-AIA
    - SDR-CSX-KSI (on the list from 2026-10-31)

  Filtering by subset applicability dropped real Class A duties, such as IEC-CSO-FIR (MUST for Class A).
- **Resolution.** CR26.v33 puts the Class A responsibilities in the rules themselves (`rules/CHANGELOG.yml:7`).
  - A rule applies to the classes its subset lists. A class entry with `applicable: true` adds that class, and `applicable: false` removes it (`rules/CHANGELOG.yml:33`). Statements no longer carry class labels (`rules/CHANGELOG.yml:6`).
  - 13 subset declarations now list Classes A–D: 12 were widened from B–D, and the IIP subset had listed no class (A3). 23 rules set such a flag. 23 of the 45 family-level subsets still list B–D only.
  - The FRC-CLA lists are gone. No rule keeps class content for a class it does not apply to (JSON check of every `varies_by_class` entry). AFC-FRP-ERT's subset now lists Classes A–D.
  - Of the 21 rules above, ten no longer apply to Class A: CCM-QTR-MTG, CDS-CSO-PSM, CPO-CSO-OSA, FRC-CSX-VVK, FRC-CSX-VVR, IVV-CSO-FIA and the four VER-TFR rules. The other eleven, and VDR-TFR-MVX, still do.
  - Every rule on FRC-CLA-MFR's list still applies to Class A, except CDS-UTC-AAD, which was removed. CDS-CSO-UTC now applies as MAY (N8).
- **How to answer.** Take the Class A set from the rules. `R profile 20x A` lists the 71 provider rules by force, and `R rule <ID>` prints a `classes:` line where a flag adds or removes a class. Quote the resolved Class A statement. The pages still show the old model (A10).

### A2. Resolved in CR26.v33: What a Class A certification package must contain
- **What it was.**
  - FRC-CSO-PKG (MUST, Classes A–D, on the FRC-CLA-MFR list) required a package with three parts:
    - offering information "following CPO-CSO-OVR"
    - implementation, validation and assessment information "as defined in SDR-CSO-FRR"
    - a real or example OCR "following CCM-OCR-AVL"
  - CPO-CSO-OVR and SDR-CSO-FRR sat in subsets tagged B–D, and neither was on the FRC-CLA-MFR list. From 2026-10-31 the list did name SDR-CSX-KSI, added "because folks need a rule that explains how to document the key security indicators!" (`changelog.md:26`).
  - FRC-CLA-MFR asked for "the appropriate artifacts or information mapping for all rules", and the corpus did not say what "address" required for the FRC-CLA-RFR (SHOULD) and FRC-CLA-OFR (MAY) items.

  So it was unclear whether a Class A package needed a full, schema-valid Certification Package Overview and Security Decision Record, or a lighter mapping document.
- **Resolution.** CR26.v33 sets out the Class A package in the rules.
  - FRC-CSO-PKG's second part now reads "A Security Decision Record (SDR) that includes all required information for each applicable FedRAMP Practice, following the applicable rules in the SDR Ruleset" (change record of 2026-12-03). The release notes say the same (`rules/CHANGELOG.yml:20`).
  - CPO-CSO-OVR applies to Class A by its own flag (MUST): a Certification Package Overview in both human-readable and JSON formats, with the information CPO-CSO-MTD, CDS-CSO-PUB, CDS-CSO-SVC, CDS-CSO-IRP and MAS-CSO-IIR require (`rules/CHANGELOG.yml:9`).
  - SDR-CSO-FRR has a Class A statement (MUST): a Security Decision Record in both formats that says, for each applicable rule, how it is implemented, or why not and the resulting risk, and links each supporting document by a fully resolvable URI (`rules/CHANGELOG.yml:10`). Its notes still ask for "a sufficiently detailed summary", not "see SOC 2 report".
  - FRC-CLA-KSI (MUST) replaces the seven KSIs FRC-CLA-MFR named: the 3 required KSIs (KSI-CMT-LMC, KSI-CNA-RNT, KSI-SVC-SIN) and any 5 of the 43 optional ones (`rules/CHANGELOG.yml:8`). SDR-CSX-KSI (MUST) sets the per-KSI summaries.
  - FRC-CSO-JSN (MUST) applies to Class A, so the JSON must validate against the schema each rule names. The SDR schema still requires `fedRampRequirements`.
- **How to answer.** Supply the three parts of FRC-CSO-PKG as the Class A statements above describe, with a decision recorded for every rule in `R profile 20x A`. FRD-SHD says SHOULD decisions MUST be explained; FRD-MAY says MAY decisions SHOULD be explained. For the OCR's schema keys, see A7.

### A3. Leaving the Initial Implementation Phase: the statement and the corrective action differ
- **Evidence.**
  - **Before CR26.v33** this item read "Initial Implementation listing rules have no class scope and no exit". The IIP subset (MKT-IIP-AGU, MKT-IIP-DCP, MKT-IIP-DLA) listed no class. MKT-IIP-DLA required Providers to show that an assessment for Class B, C, or D "has been scheduled within 2 years of initial listing" (`reference/marketplace-listing.md:360`), and nothing said whether a Class A Certification ended the phase.
  - **Class scope: resolved.** CR26.v33 widened the IIP subset to Classes A–D on both types and both paths (`rules/CHANGELOG.yml:19`).
  - **The new statement.** MKT-IIP-DLA now reads "Providers MUST advance from the Initial Implementation Phase within 2 years of initial listing, either by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment." Its new note says that at listing the rule "only requires an acknowledgement" of the 2-year limit (`R rule MKT-IIP-DLA`).
  - **The old corrective action.** CR26.v33 did not change it. FedRAMP still removes the listing if a provider "fails to schedule an assessment for a FedRAMP Certification Class B, C, or D within 2 years of initial listing" (`reference/marketplace-listing.md:365`).
  - FRD-IFA defines an Initial FedRAMP Assessment as "The first full assessment of a cloud service offering obtaining FedRAMP Certification".
  - FRC-APP-MLF requires MKT-IIP-AGU and MKT-IIP-DCP before applying, but does not list MKT-IIP-DLA.
- **Consequence.** The statement names no class, so on its words a Class A application ends the phase. The corrective action names only a Class B, C, or D assessment. A Class A client cannot tell which text FedRAMP will apply at the 2-year mark.
- **How to answer meanwhile.** Quote both texts. Stricter reading: within 2 years of the initial listing, schedule a Class B–D assessment, even when a Class A application has been filed. This meets the corrective action as well as the statement, and matches AGU-USE-CLA's "actively seeking" condition (S1). Say FedRAMP has not reconciled the two texts.

### A4. Resolved in CR26.v33: Moving between classes, especially on 20x
- **What it was.**
  - **The class-change rules were narrowly scoped.** FRC-CCL-UCC (MUST apply for a new Certification to upgrade), FRC-CCL-DCC (MUST apply to downgrade) and FRC-CCL-DNP (SHOULD give 120 days' notice) applied only to Rev5, Agency path, Classes B–D (`changelog.md:114`).
  - **Their notes described Class A moves**, such as "from A to B, C, or D" and moves down to A, though Class A exists only on the 20x Program path (FRC-CLA subset).
  - **The narrative recommends upgrading.** It suggests starting at Class A and upgrading later (`providers/start/class.md:38-41`; `providers/start/index.md:35`), and moving from 20x Class C to 20x Class D (`providers/start/type.md:39-42`).
  - No rule covered a 20x class change, so this list gave an inference by analogy to FRC-CCL.
- **Resolution.** CR26.v33 extended the FRC-CCL subset to both types and both paths, Classes A–D (`rules/CHANGELOG.yml:17`).
  - FRC-CCL-UCC (MUST, every class): to upgrade, apply for a new FedRAMP Certification, with "all applicable requirements to obtain the new FedRAMP Certification" met in advance. Its notes list upgrades from A to B, C, or D, and say the obtain deadlines apply even to an upgrade.
  - FRC-CCL-DCC (MUST) and FRC-CCL-DNP (SHOULD, 120 days' notice) apply to Classes B–D and exclude Class A (`rules/CHANGELOG.yml:18`). DCC's note lists downgrades to A.
  - **SCN-CSO-EVA** (Classes B–D) still says a class change "requires a new assessment and cannot be done under the Significant Change Notification rules".
- **How to answer.** Cite FRC-CCL-UCC for any upgrade, including 20x Class A to Class B. It is a new application that meets every target-class rule in advance, such as a fresh independent assessment within 3 months (FRC-APP-FIA, Classes B–D) and the Marketplace listing (FRC-APP-MLF). For a downgrade from Class B, C, or D, cite FRC-CCL-DCC and FRC-CCL-DNP. 20x Class D is not yet offered (A5).

### A5. 20x Class D appears in rules but is not yet offered
- **Evidence.**
  - The narrative says 20x Class D is "Coming In 2027" (`providers/start/path.md:44`), with a pilot in late 2026 and availability in early 2027 (`providers/start/type.md:37-42`). `reference/20x/` has folders `a`, `b` and `c` only.
  - The CR26.v33 provider profiles cover 20x Classes A–C and Rev5 Classes B–D, with no 20x Class D (JSON `info.meta.profiles`; `rules/CHANGELOG.yml:39`).
  - Several 20x rules already carry Class D statements:
    - FRC-CSX-VVK: at least 4 automated methods per KSI
    - FRC-CSX-VVR
    - CPO-CSX-CPM and IVV-CSX-AIA
    - SDR-CSX-KMT: specifics "to be set during the 20x Phase 4 Pilot"
    - VDR-TFR-MVX, the 20x machine verification cadence. Until CR26.v33 it had Class A, B and C statements only. CR26.v33 added a Class D variant that FedRAMP calls a placeholder: MUST at least once every 3 days, the same as Class C (change record of 2026-12-01; `rules/CHANGELOG.yml:28`).
- **Consequence.** A 20x Class D plan built from rule text rests on placeholders (SDR-CSX-KMT, VDR-TFR-MVX).
- **How to answer meanwhile.** 20x Class D is not available as of CR26.v33. Present its statements as published direction, not a usable profile, and call the VDR-TFR-MVX value a placeholder, as FedRAMP does.

### A6. Resolved: FRC-CLA-RFR recommended a Rev5 rule to Class A
- **What it was.** Until release 2026.11.02.01, FRC-CLA-RFR listed CPO-CSF-CPM ("Certification Package Maintenance for Rev5"), although the corpus had moved that rule away from Class A:
  - 2026-07-01: "All class a packages will use the 20x rules" (`changelog.md:170`).
  - 2026-07-14: the rule's Class A variant was removed because "Class A certifications are now handled under 20x" (`changelog.md:134`).
  - 2026-09-13: its subset was narrowed to Classes B–D (`changelog.md:113`).
- **Resolution.** FRC-CLA-RFR's record of 2026-10-31 reads "CPO-CSF-CPM (Certification Package Maintenance for Rev5) was removed" (`changelog.md:27`). The list then had 10 rules.
- **How to answer.** For Class A package maintenance, cite CPO-CSX-CPM (Class A: SHOULD; in `R profile 20x A`). CR26.v33 then removed FRC-CLA-RFR itself (`rules/CHANGELOG.yml:7`). A document written before November 2026 may still show CPO-CSF-CPM on that list.

### A7. OCR contents: "(if applicable)" versus required schema keys
- **Evidence.**
  - Since 2026-09-13, CCM-OCR-AVL (MUST for every class) requires its listed summaries "(if applicable)". Its history says this depends "on the FedRAMP Certification Type or Class".
  - Since CR26.v33 the rule has its own Class A list. It omits accepted vulnerabilities and transformative changes (`rules/CHANGELOG.yml:14`). For Classes B–D, no rule says which items apply to which type or class.
  - The OCR schema, which the rule names for every class, requires a key for each topic: `certificationDataChanges`, `plannedCertificationDataChanges`, `acceptedVulnerabilities`, `transformativeChanges`, `updatedRecommendations`, `activeAgencies` and `reportableIncidents`. An empty incidents array attests that no incidents occurred (`schemas/fedramp-ongoing-certification-report-schema-2026-06-24.json`). FRC-CSO-JSN (MUST, Classes A–D) requires JSON that validates against it.
  - The accepted-vulnerability rule (VER-TFR-MAV) and the transformative-change rules (SCN-TRF) apply to Classes B–D only.
- **Consequence.** A Class A provider must supply two schema keys for topics its rule leaves out, and no rule says what goes in them. Classes B–D still cannot tell which items "(if applicable)" excuses.
- **How to answer meanwhile.** Stricter reading (inference): include every schema key. Where a topic does not apply, as with the two Class A omissions, give an empty value and a one-line explanation in the human-readable report.

### A8. The AGU (agency) family is marked "placeholder"
- **Evidence.** In the JSON, `FRR.AGU.info.status` is `placeholder`, while `effective.is` is `required` with every date set to 2026-07-04 (`R family AGU`). Every other family is `stable`. The rendered page shows AGU as Required, with no caveat (`agencies/rules/agency-use.md:23-28`).
- **Consequence.** The agency rules may change more than the other families.
- **How to answer meanwhile.** Treat the AGU rules as in force, since their effective status is required. Mention the placeholder flag when an agency or provider will build a process on them, and re-check after each sync.

### A9. Generated 20x pages show an Agency path
- **Evidence.**
  - Some FRC subset headers on the generated 20x pages read "Path: Program, Agency": `reference/20x/a/fedramp-certification.md:40`, `:380` and `reference/20x/b/fedramp-certification.md:40`, `:178`. These subsets carry shared metadata for both tracks.
  - FRD-CPH says the Agency path "is only available for FedRAMP Rev5", and `providers/start/path.md:41-44` marks the 20x Agency path "Unavailable".
- **Consequence.** Readers of the class-filtered 20x pages may think a 20x Agency path exists.
- **How to answer meanwhile.** 20x is Program path only. Cite FRD-CPH and `providers/start/path.md:41-44`.

### A10. The markdown pages predate CR26.v33
- **Evidence.**
  - The markdown snapshot was generated on 2026-11-03 from rules commit 64fa769 (`_sources.json:10`, `:12`), which is release 2026.11.02.01. The JSON is CR26.v33 of 2026-12-03 (`R info`).
  - So the pages still show the model CR26.v33 replaced:
    - the removed rules FRC-CLA-MFR, FRC-CLA-RFR, FRC-CLA-OFR, FRC-CLA-IVV and CDS-UTC-AAD (for example `reference/20x/a/fedramp-certification.md:231`, `:357`);
    - the old class wording in statements, such as "Providers seeking a FedRAMP Class A Certification" (`reference/20x/a/fedramp-certification.md:197`) and "Providers with Class B Certifications" (`reference/collaborative-continuous-monitoring.md:309`);
    - the six `reference/20x/a/*.md` pages, which describe the Class A set as it was before CR26.v33. The 20x pages do not show rules that reach 20x only since CR26.v33, such as FRC-CCL-UCC;
    - the old text of rules CR26.v33 changed, such as MKT-IIP-DLA (A3) and VDR-TFR-PVR (S5).
  - The new rules FRC-CLA-KSI, CDS-TRC-NAA and CDS-TRC-NDA appear on no page.
  - The latest entry in `changelog.md` is release 2026.11.02.01 (`changelog.md:19`). The CR26.v33 notes are only in `rules/CHANGELOG.yml`.
- **Consequence.** A page citation can show a rule, a force or a list that CR26.v33 changed or removed.
- **How to answer meanwhile.** For anything CR26.v33 changed, the JSON governs. Cite the rule ID (`R rule <ID>`, `R profile`) or `rules/CHANGELOG.yml`, and cite a page only for text CR26.v33 did not change. After each sync, check `_sources.json` to see whether FedRAMP has rebuilt the markdown.

## DATE-CONFLICT

### D1. When "until next assessment" grace periods end
- **Evidence.**
  - **Hard cap versus assessment-based graces.**
    - `providers/updating/deadlines/index.md:33` says all grace periods expire on February 1, 2028.
    - Many graces instead end "On the first FedRAMP independent assessment started after" a date:
      - 20x: CCM, CDS, CMU, CPO, FRC, IEC, IVV, MAS, SCN and SDR, after 2027-01-01 (`providers/updating/deadlines/20x.md:30-39`)
      - Rev5: FRC, IVV and MAS after 2027-01-01, CPO after 2027-07-01, and SDR after 2027-08-01 (`providers/updating/deadlines/rev5.md:31-39`)
    - An annual cycle can put that first assessment after 2028-02-01.
  - **"Completed" versus "started".** The same page says these graces "coincide with the next completed FedRAMP independent assessment" (`providers/updating/deadlines/index.md:46`). Release 2026.06.25.01 changed "completed" to "started" (`changelog.md:186`), and the generated tables say "started".
  - **Timing within the assessment.** Nothing says whether the rules must be followed when that assessment starts or only verified by its end.
  - **No extensions.** The page says there are no extensions past the default grace period (`providers/updating/deadlines/index.md:48-57`).
- **Consequence.** A provider whose next assessment starts in late 2027 or later cannot tell whether its grace runs past February 1, 2028.
- **How to answer meanwhile.** Stricter reading: grace ends at the earlier of two dates:
  - the start of the first independent assessment after the listed date
  - February 1, 2028

  The provider should already follow the rules when that assessment starts. "Started" is the current text; the changelog says the change keeps the rules from shifting mid-assessment. Say FedRAMP has not addressed the interaction.

### D2. Resolved in CR26.v33: FRC-CLA-MFR required VDR-CSO-DET before the VDR rules took effect
- **What it was.**
  - FRC-CLA-MFR (20x obtain date 2026-07-04) made VDR-CSO-DET mandatory for Class A applicants.
  - The VDR family's obtain and maintain dates are 2026-12-07, with grace to 2027-03-07, on both tracks (`R dates --family VDR`; `providers/updating/deadlines/20x.md:28`).
  - The Class A pipeline opened on August 3, 2026 (`timeline.md:24`), so Class A applicants between August 3 and December 7, 2026 could not tell whether vulnerability detection was already required. This list gave FRC-CLA-MFR's MUST as the stricter reading.
- **Resolution.** CR26.v33 removed FRC-CLA-MFR (`rules/CHANGELOG.yml:7`). VDR-CSO-DET (MUST) now reaches Class A through its own subset, which lists Classes A–D, so it follows the VDR dates above.
- **How to answer.** VDR-CSO-DET binds Class A on the VDR dates. As of 2026-12-18 the obtain and maintain dates have passed, and the grace runs to 2027-03-07.

### D3. The listing rule requires a rule that is not yet effective for Rev5
- **Evidence.**
  - MKT-CSO-MLR is MUST for Classes A–D, effective 2026-07-04 with no grace. It requires CDS-CSO-PUB before a provider applies for, or updates, a Marketplace listing.
  - CDS-CSO-PUB's Rev5 obtain date is 2027-01-01 (maintain 2027-08-01, grace 2028-02-01).
  - FRC-APP-MLF makes the listing a precondition of applying.
  - **Resolved in CR26.v33 for Class A.** Until then this item read "... or tagged for Class A": CDS-CSO-PUB's subset listed Classes B–D only. The subset now lists Classes A–D, and the rule has a Class A list that omits the independent assessment service and the link to Secure Configuration Guidance (`rules/CHANGELOG.yml:13`).
- **Consequence.** Rev5 listing applicants before 2027 face a MUST that points to a rule not yet in force for them.
- **How to answer meanwhile.** Stricter reading: meet CDS-CSO-PUB's public-information list for the offering's class, in human-readable and JSON form, before any listing request, whatever the track.

### D4. FedRAMP Ready conversion dates and criteria
- **Evidence.**
  - FRC-CSF-RDY (MUST) says Ready holders must convert "by whichever of the following dates is later": the expiration of their annual assessment or November 17, 2026. Legacy Ready status is removed on December 31, 2027.
  - The rule sits in the Rev5-specific subset (Rev5, Classes B–D), whose obtain and maintain dates are 2027-01-01, after its own deadline.
  - Its note recommends converting to 20x Class A, which that subset does not cover.
  - Its note says offerings that "do not meet conversion criteria" become Legacy FedRAMP Ready. No conversion criteria are defined, apart from the pipeline eligibility list at `providers/start/path.md:81-89`.
  - `timeline.md:23` says no Ready submissions are accepted after July 28, 2026.
- **Consequence.** Ready holders cannot tell whether November 17, 2026 binds before the rule is effective, or what counts as converting.
- **How to answer meanwhile.**
  - Stricter reading: the later of November 17, 2026 and the annual-assessment expiration binds now, and converting means obtaining a FedRAMP Certification (the rule's words).
  - For the Class A route, cite FRC-CLA-ASF (accepts FedRAMP Ready "at any historical Impact Level" within 12 months) and FRC-CLA-EAM (Readiness Assessment Report and Security Assessment Plan).

### D5. Lost Sponsor/Ready Conversion pipeline dates
- **Evidence.**
  - **What the page says.** `providers/start/path.md:73-97` describes the pipeline:
    - opens August 10, 2026
    - "CR26 Grace Period Ends: February 19, 2027"
    - eligibility window January 2025 to March 2026
    - applicants agree "to follow all updated rules for FedRAMP Rev5 by February 19, 2027" (`:91`)
  - **A second date on the same page.** `providers/start/path.md:66-70` says all rules become mandatory on January 1, 2027 for any pipeline applicant "that did not apply prior to that date".
  - **Mismatch with the rulesets.** Neither date matches any Rev5 ruleset grace date, which are fixed dates from 2026-07-01 to 2028-02-01 or the next assessment (`providers/updating/deadlines/rev5.md:25-39`).
  - **Missing source.** No rule codifies the pipeline. It rests on public notice NTC-0008 (`providers/start/path.md:75`). The corpus does not contain that notice; it is now bundled as a secondary source at `corpus/secondary/notices/NTC-0008.md`.
  - **Stale wording.** The page still opens with "Two extremely limited ... pipelines" (`:58`), although release 2026.07.06.01 merged them into one (`changelog.md:145-146`).
- **Consequence.** Pipeline applicants cannot reconcile February 19, 2027 with the ruleset grace dates.
- **How to answer meanwhile.**
  - For pipeline applicants, the more specific and stricter date is February 19, 2027 for full Rev5 rule compliance. Those applying on or after January 1, 2027 must comply at application.
  - Treat it as one pipeline with two eligibility forms (`providers/start/path.md:93-97`).
  - FedRAMP confirms eligibility. The underlying notice, NTC-0008, is outside the corpus. Quote the bundled copy, labelled secondary, if the client needs its wording.

### D6. The Important Dates page conflicts with the ruleset dates
- **Evidence.**
  - **July 4, 2026.** `timeline.md:21` calls this date "Optional Early Adoption". Yet most 20x families have an obtain date of 2026-07-04, and new 20x applications "MUST follow all applicable" rules from then (`providers/updating/deadlines/index.md:29`). MKT, REC and AGU are fully in force from 2026-07-04 with no grace.
  - **January 1, 2027.** `timeline.md:27` says providers must follow the rules "Over the next year", but Rev5 graces run to 2028-02-01 (`providers/updating/deadlines/rev5.md:38`).
  - **Missing dates.** The page omits:
    - 2026-11-17 (FRC-CSF-RDY)
    - 2026-12-07 and 2027-03-07 (VDR/VER)
    - 2027-12-31 (Ready status removed)
    - 2028-02-01 (all graces expire)
    - 2028-12-31: CR26 practices expire (`providers/updating/deadlines/index.md:62`), and existing Rev5 Certifications stay active "until at least" this date (`providers/updating/changes.md:40`)
- **Consequence.** A plan built from `timeline.md` alone misses binding dates.
- **How to answer meanwhile.** Take dates from `R dates` and `providers/updating/deadlines/{20x,rev5}.md`. Use `timeline.md` only for pipeline openings.

### D7. AFC and SCG dates predate the rules
- **Evidence.**
  - AFC (obtain and maintain 2026-01-05) and SCG (2026-03-01) both have grace ending 2026-07-01 and no optional-adoption date (`providers/updating/deadlines/20x.md:25-26`).
  - These dates precede the 2026-06-24 launch recorded in every rule history.
  - The corpus does not explain how they applied before publication, or whether any 20x certifications existed before launch.
- **Consequence.** Minor: both families are past grace today.
- **How to answer meanwhile.**
  - AFC and SCG are fully in force now. Since CR26.v33 both AFC subsets list Classes A–D, so every AFC rule applies to Class A too; before that, only AFC-CSO-INB, AFC-CSO-RCV and AFC-CSO-CRA reached Class A, through FRC-CLA-MFR. SCG covers Classes B–D only.
  - Do not speculate about enforcement before launch.

### D8. M-24-15 release year
- **Evidence.**
  - One footnote says M-24-15 "was released on July 25, 2025" (`authority/law/agencies.md:59`).
  - Every other source says July 25, 2024: `authority/m-24-15/index.md:15` and `:25`, `authority/law/index.md:18`, `authority/rescinded-2011-fedramp-memo.md:16` and `providers/updating/index.md:28`.
  - The same footnote's own deadline, January 21, 2025, is 180 days after July 25, 2024 (inference).
- **Consequence.** Minor. A reader may misdate the memo.
- **How to answer meanwhile.** July 25, 2024. The 2025 date is a typo.

### D9. The definitions grace date is earlier than their obtain date
- **Evidence.** `FRD.info.effective.date.grace.default` is 2026-05-04, before the FRD obtain and maintain date of 2026-07-04 (rules JSON, `FRD.info`).
- **Consequence.** Negligible.
- **How to answer meanwhile.** Definitions bind whenever a rule that uses them applies. Ignore the grace value.

## NARRATIVE-VS-RULE

### N1. "Every provider works with an independent assessor"
- **Evidence.**
  - **Narrative.**
    - "All cloud service providers work with an independent assessor" (`providers/start/advisor.md:21`).
    - Provider responsibilities include "Partnering with an independent assessment service for initial and ongoing assessment" (`responsibilities/providers.md:26`).
  - **Rules.**
    - For Class A, no FedRAMP independent assessment is needed. Since CR26.v33, IVV-CSX-AIA's Class A statement ends "a separate FedRAMP independent assessment is not necessary", and FRC-APP-FIA, FRC-APP-USA and IVV-CSO-FIA do not apply to Class A (`rules/CHANGELOG.yml:11`).
    - Before CR26.v33 such an assessment was optional for Class A: FRC-CLA-IVV (MAY, now removed), FRC-APP-FIA Class A (MAY) and IVV-CSO-FIA Class A (MAY).
    - `providers/implement/index.md:52` also says "You can skip this for a Class A".
    - Class A still rests on an outside assessment:
      - FRC-CLA-ASF requires the alternative framework certification "including an independent assessment if applicable".
      - IVV-CSX-AIA Class A requires meeting "the expectations of their underlying alternative security framework".
- **Consequence.** Class A clients may budget for a FedRAMP Recognized assessor they do not need.
- **How to answer meanwhile.**
  - The rules govern. Class A needs no FedRAMP Recognized assessor (IVV-CSX-AIA); Classes B–D do (FRC-APP-FIA, IVV-CSO-FIA).
  - Class A still depends on the SOC 2 Type II, GovRAMP or Rev5 assessment behind it.

### N2. Listing obligations: the narrative asks for more, or different, than the rules
- **Evidence.**
  - **Narrative** (`providers/implement/marketplace/index.md`):
    - "You will need a basic FedRAMP-compatible Trust Center" (`:38`)
    - "beginning an assessment to receive a FedRAMP Certification of some kind within 2 years" (`:43-45`)
  - **Rules.**
    - MKT-CSO-MLR requires only CDS-CSO-PUB (public information). The CDS-CSO-PUB note says that information "generally" goes on a public webpage or in a trust center. Its list, for every class, includes a link to a trust center landing page.
    - MKT-IIP-DCP requires progress updates in "their Trust Center or website".
    - MKT-IIP-DLA used to require an assessment for Class B, C, or D to be "scheduled" within 2 years. Since CR26.v33 its statement asks Providers to advance within 2 years by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment, while its corrective action still names a Class B, C, or D assessment (A3).
- **Consequence.** "Some kind" of certification now matches the statement of MKT-IIP-DLA, but not its corrective action. A FedRAMP-compatible trust center goes beyond what the rules ask of Class A (N8).
- **How to answer meanwhile.**
  - For the 2-year deadline, see A3.
  - Treat a trust center as expected at listing. This is the stricter reading. For Class A, see N8.

### N3. "Multiple federal agency customers" versus "agency customers"
- **Evidence.**
  - **Narrative.** `providers/index.md:19-23` requires "government-wide use cases": direct use "by multiple federal agency customers".
  - **Rule.** MKT-IIP-AGU requires direct use "by agency customers" or indirect use. Its note excludes services used only to meet other compliance requirements, such as CMMC, that do not also meet one of these use cases.
  - **Scope.** Separately, systems used only for a single agency's operations are out of scope (`scope.md:50-52`).
- **Consequence.** An offering with one agency customer may be told it is ineligible, or told it is fine, depending on the page.
- **How to answer meanwhile.**
  - The rule text controls eligibility for a listing.
  - A single-agency, non-shared system is still a scope risk under `scope.md:50-52`.
  - FedRAMP decides scope for listing (MKT-FRP-SOF); only the agency decides whether its own use case is in scope (`scope.md:29-33`).

### N4. Agency add-on requirements: "expected and acceptable" versus AGU-AGC-NAR
- **Evidence.**
  - **Narrative.** `responsibilities/agencies.md:29` and `responsibilities/providers.md:31` call contract-based additional materials or capabilities "expected and acceptable". The example is monthly reports instead of quarterly (`responsibilities/agencies.md:33`).
  - **Rules.**
    - AGU-AGC-NAR (MUST NOT): agencies may not require information or materials "beyond those required by FedRAMP UNLESS the head of the agency or an authorized delegate determines there is a demonstrable need and notifies FedRAMP".
    - AGU-AGC-NAI (MUST): agencies must notify FedRAMP after requesting additional information.
- **Consequence.** It is unclear whether a contract clause for monthly OCRs needs a head-of-agency finding.
- **How to answer meanwhile.**
  - Stricter reading: contract-based requests for extra materials fall under AGU-AGC-NAR and AGU-AGC-NAI. These are the agency's obligations, not the provider's.
  - Providers must still avoid contract terms that stop them following FedRAMP rules (`responsibilities/providers.md:31`).

### N5. "Optional OSCAL" has no rule behind it
- **Evidence.**
  - **Narrative.** `providers/updating/changes.md:56-58` says Rev5 packages move to "simplified JSON documents or (in some cases) optional OSCAL".
  - **Provider rule.** FRC-CSO-JSN requires JSON that validates against the schema whenever a rule names one, "UNLESS otherwise specified in the rule". No provider rule names OSCAL.
  - **Agency rule.** AGU-AGC-GRC requires agency tools to handle OSCAL and JSON.
  - **M-24-15 wording differs.**
    - Agency tools use "OSCAL or any succeeding formats as identified by FedRAMP" (`authority/m-24-15/roles.md:119`), or "OSCAL, or any succeeding protocol as identified by FedRAMP" (`authority/m-24-15/implementation.md:26`).
    - A footnote says "OSCAL until such time as NIST formally designates a successor" (`authority/m-24-15/automation.md:100-102`).
- **Consequence.** A provider cannot tell when, if ever, OSCAL may stand in for the schema-valid JSON.
- **How to answer meanwhile.** Deliver schema-valid JSON for every rule that names a schema. Offer OSCAL only in addition, unless FedRAMP specifies otherwise. The "in some cases" is undefined.

### N6. "Every rule, every assessment" versus 3-year control rotation
- **Evidence.**
  - **Assessor narrative.**
    - "Every single rule must be verified and validated during each FedRAMP independent assessment" (`assessors/updating/changes.md:71-73`).
    - "each applicable FedRAMP rule must be assessed" (`assessors/fedramp-assessments/index.md:32-38`).
  - **Annual assessment.** IVV-CSO-FIA requires an assessment of all applicable rules at least yearly (MUST for Classes B–D).
  - **Rev5 controls.** IVV-CSF-MCA requires all applicable Rev5 Controls to be assessed every 3 years, but not all in the same assessment. Its note calls this "a ceiling and not a floor".
  - **Controls come from a rule.** The Rev5 control baseline itself comes from a rule (FRC-CSF-BSL).
- **Consequence.** Rev5 planners conflate rules and controls, and assessment scope is argued both ways.
- **How to answer meanwhile.** Inference: every applicable rule is assessed every year, while Rev5 controls may rotate over 3 years under IVV-CSF-MCA. FedRAMP prefers broader coverage (IVV-CSF-PCA). Present this as a reading, not a ruling.

### N7. A security assessment report in transformative-change notices
- **Evidence.**
  - SCN-TRF-NAV asks for a "Copy of the security assessment report (if applicable)".
  - FedRAMP requires no separate SAP or SAR "for FedRAMP 20x or FedRAMP Rev5 Certifications" (IVV-IAS-SUM note). See also `assessors/updating/changes.md:49` and `assessors/fedramp-assessments/index.md:52`.
  - A sponsoring agency may still require the legacy SAP/SAR (`assessors/fedramp-assessments/rev5.md:36-38`).
- **Consequence.** Minor. Program-path providers may think they need to produce a SAR.
- **How to answer meanwhile.** Inference: "if applicable" means send a SAR only where one exists, such as when an agency requires it. Otherwise send the updated assessment summaries that belong in the Security Decision Record (IVV-IAS-SUM).

### N8. Class A trust center: MAY in the rule, necessary in its note
- **Evidence.**
  - CDS-CSO-UTC at Class A (MAY since CR26.v33): "Providers MAY use a FedRAMP-compatible trust center to store and share FedRAMP Certification Data with all necessary parties." For Classes B–D it is MUST.
  - Its Class A note: "Some sort of trust center is still necessary, please don't expect to just email security materials back and forth!"
  - FedRAMP's release notes: "Providers need a trust center and may use one that is FedRAMP-compatible" (`rules/CHANGELOG.yml:13`).
  - CDS-CSO-PUB's Class A list (MUST) includes a "Link to Trust Center landing page that includes instructions on accessing information in the trust center", among the information "that is available and applicable".
  - No Class A statement with MUST force requires a trust center by itself. The CDS-TRC rules for FedRAMP-compatible trust centers, including the new CDS-TRC-NDA and CDS-TRC-NAA, apply to Classes B–D only, and CDS-CSO-HAD (historical snapshots) is MAY at Class A.
- **Consequence.** A Class A provider cannot tell from the force words whether it must run a trust center at all, or only may run a FedRAMP-compatible one.
- **How to answer meanwhile.** Stricter reading: run a trust center that holds the FedRAMP Certification Data, and link its landing page in the public information (CDS-CSO-PUB). At Class A it need not be FedRAMP-compatible (CDS-CSO-UTC, MAY). Quote the rule, its note and the release notes, and say that only the note and the release notes state the need.

## SILENT

### S1. How long a Class A certification lasts
- **Evidence.**
  - **No term in the rules.** No rule sets a Class A term.
  - **The agency limit is unclear.** AGU-USE-CLA says agencies SHOULD NOT authorize Class A use beyond 12 months unless the offering is "actively seeking" Class B, C, or D. The rule does not say when the 12 months start or what "actively seeking" means. `agencies/use/initial/index.md:66` paraphrases it as "seeking".
  - **Narrative hints only.** `providers/implement/index.md:52` says a Recognized assessor is needed "when it's time to move up to a permanent Certification Class". Inference: Class A is not one.
  - **The 12-month look-back.** FRC-CLA-ASF requires the alternative framework certification "within the past 12 months". Until CR26.v33 the rule was framed for applicants ("Providers seeking a FedRAMP Class A Certification", `reference/20x/a/fedramp-certification.md:197`). CR26.v33 dropped those words with the other class labels (`rules/CHANGELOG.yml:6`), and the rule does not say when the 12 months are counted. After certification, IVV-CSX-AIA Class A requires meeting "the expectations of their underlying alternative security framework" and says a separate FedRAMP independent assessment is not necessary.
  - **The M-24-15 analogue is not linked.** M-24-15 describes a temporary authorization of up to 12 months, pending FedRAMP procedures (`authority/m-24-15/process.md:218-230`). The corpus never links Class A to it.
- **Consequence.** Clients ask whether Class A expires, and the corpus gives no rule-based answer.
- **How to answer meanwhile.**
  - The rules set no expiry. Agencies SHOULD NOT use Class A beyond 12 months unless the provider is actively seeking Class B–D.
  - Stricter plan:
    - keep the underlying SOC 2 Type II, GovRAMP or Rev5 assessment current each year
    - keep a documented, scheduled path to Class B–D (see A3)
  - Do not call Class A a "temporary authorization"; the corpus does not.

### S2. New certification for providers that run their own infrastructure after June 11, 2027
- **Evidence.**
  - Rev5 is "currently the only option for cloud services that run their own infrastructure or require a FedRAMP Class D Certification" (`providers/start/type.md:33-35`; see also `providers/start/index.md:36`).
  - 20x is aimed at offerings built on FedRAMP Certified infrastructure (`providers/start/type.md:28-31`).
  - New Rev5 applications stop on June 11, 2027 (`providers/updating/deadlines/index.md:32`).
  - Nothing says what path such providers use after that date.
- **Consequence.** Self-hosted providers cannot plan beyond the cutoff.
- **How to answer meanwhile.** Say the corpus is silent. Time any Rev5 application before the cutoff (C4). 20x Class D is expected in 2027 (`providers/start/type.md:37-42`), but the corpus does not say 20x will accept self-hosted infrastructure.

### S3. How a provider finds an agency sponsor
- **Evidence.**
  - Sponsorship is defined (`agencies/sponsoring/index.md:30`), but agencies starting a new sponsorship are sent to an external legacy playbook (`agencies/sponsoring/initial.md:26`) and are encouraged to steer providers to 20x (`agencies/sponsoring/initial.md:16`).
  - Agency Liaisons answer general questions and "clarification on the status of cloud vendors within their own federal agencies" (`agencies/support/liaisons.md:26`).
  - Agency Support Groups are "only open to federal agency personnel" (`agencies/support/groups.md:15`).
  - FedRAMP will not meet with companies (`support.md:189-193`).
  - "FedRAMP itself can be your sponsor for FedRAMP 20x" (`providers/start/index.md:34`).
- **Consequence.** The corpus gives no sponsor-matching channel.
- **How to answer meanwhile.**
  - Do not invent a channel.
  - The Rev5 Agency path needs a completed ATO and a signed ATO letter sent to FedRAMP (FRC-APS-ATO).
  - Where the offering is eligible, 20x needs no sponsor.

### S4. FedRAMP review time, fees, appeals and total duration
- **Evidence.**
  - FedRAMP has an internal goal of an initial decision within 30 days. There is no SLA, and the clock pauses while FedRAMP waits on the provider (`providers/implement/get-certified.md:47-52`, `:72-78`).
  - FedRAMP grants no prioritized or delayed reviews and no exemptions (`providers/implement/get-certified.md:80-90`).
  - Help requests have no SLA (`support.md:139`).
  - Implementation time "varies wildly" (`providers/implement/index.md:27-33`).
  - Providers bear all costs, including the assessor (`responsibilities/providers.md:15`).
  - The corpus is silent on:
    - FedRAMP fees
    - review time after the initial decision
    - appeal of a rejection
    - any end-to-end timeline
- **Consequence.** Clients want dates and budgets that the corpus cannot give.
- **How to answer meanwhile.** Quote the 30-day goal as a goal. Label any schedule or cost estimate as ours, not FedRAMP's.

### S5. Mapping scanner severity to PAIN
- **Evidence.**
  - Remediation and evaluation timeframes key on the Potential Agency Impact N-rating (PAIN), likely exploitability and internet reachability (VDR-TFR-PVR; VER-EVA-EPA).
  - FRD-PAI's note says the PAIN levels are defined in VER-EVA-EPA (`changelog.md:132`).
  - VER-EVA-EPA has listed six ratings, N0 to N5, since 2026-10-05; N0 means exploitation "is extremely unlikely to have any adverse effects on agencies" (`reference/vulnerability-evaluation-and-reporting.md:226`; announced at `changelog.md:61`). The timeframe tables of VDR-TFR-PVR (Classes B–D) and the incident-report rules have rows for PAIN 1 to 5 only (`R rule VDR-TFR-PVR`).
  - **Class A.** Since CR26.v33, VDR-TFR-PVR's Class A statement has no table: providers SHOULD act "within appropriate timeframes" (`rules/CHANGELOG.yml:16`). The statement still speaks of a "lower potential agency impact", but VER-EVA-EPA, where the PAIN levels are defined, applies to Classes B–D only.
  - The corpus has no "critical/high/medium" scale and no mapping from CVSS or scanner severities.
- **Consequence.** Clients try to reuse scanner severity as PAIN.
- **How to answer meanwhile.** Inference: evaluate each finding under the VER-EVA rules before any VDR-TFR-PVR timeframe applies. Do not map CVSS scores mechanically, and do not supply a timeframe for N0: the rules give none. For Class A the rules give no timeframe at any level.

### S6. What happens when SHOULD timeframes are missed
- **Evidence.**
  - VDR-TFR-PVR is SHOULD for every class. Since CR26.v33 its Class A statement sets no timeframes (S5).
  - FRD-SHD requires the decision to be explained in security documentation.
  - FRD-ODV defines an overdue vulnerability against timeframes "recommended or required by FedRAMP".
  - VER-TFR-MAV (MUST, Classes B–D) requires anything not fully fixed within 192 days of evaluation to be treated as an accepted vulnerability.
  - FRD-MST ties corrective action to MUST failures. Nothing says when repeated SHOULD misses lead to corrective action.
- **Consequence.** Providers cannot gauge the risk of routinely missing recommended timeframes.
- **How to answer meanwhile.** Document every departure (FRD-SHD) and treat 192 days after evaluation as the point where an unremediated vulnerability MUST be categorized as accepted (VER-TFR-MAV, Classes B–D). At Class A there are no timeframes to miss, and VER-TFR-MAV does not apply. Do not claim penalties that the corpus does not state.

### S7. Incident report clocks
- **Evidence.**
  - The IEC flow says the "Reporting clock starts" once reportability is evaluated (`providers/20x/rules/incident-evaluation-and-communication.md:43-44`).
  - IEC-CSO-OIR requires updates "as new information becomes available" and gives per-PAIN timeframes (for example, Class D PAIN-5: 3 hours). It does not say whether that is the maximum interval between updates.
  - IEC-CSO-FIR requires the final report "once the incident has been resolved and recovery is complete" (Class A and B: 3 business days) without naming the start event.
- **Consequence.** Incident runbooks cannot be built from rule text alone.
- **How to answer meanwhile.** Stricter reading (inference):
  - The OIR timeframe is the longest allowed gap between updates while the incident is open.
  - The FIR clock starts when resolution and recovery are complete.

### S8. Who decides that a trust center is "FedRAMP-compatible"
- **Evidence.**
  - Trust centers "must follow the FedRAMP Certification Data Sharing rules to be FedRAMP-compatible" (FRD-TRC, `definitions.md:1379`).
  - Existing self-managed Rev5 Class D repositories must move to a FedRAMP-compatible trust center by August 1, 2027 (`agencies/use/packages/index.md:41`).
  - The corpus has no approval, listing or attestation process for trust centers.
- **Consequence.** Clients ask whether a vendor's trust center is "approved".
- **How to answer meanwhile.** Compatibility means following the CDS rules. Inference: the provider shows this through its package and assessment. The corpus names no FedRAMP approval step, so do not describe any tool as FedRAMP-approved.

### S9. Existing Rev5 authorizations: class, transition and end date
- **Evidence.**
  - **End date.** Existing Rev5 Certifications stay active "until at least December 31, 2028, unless FedRAMP is otherwise directed", and providers should plan to move to 20x (`providers/updating/changes.md:40-41`).
  - **Class mapping.** The only mappings are a generic table (`providers/updating/changes.md:32`) and the phrase "legacy Rev5 Class D (High)" (`agencies/use/packages/index.md:37-39`). Legacy Low and Moderate packages have no stated class.
  - **JAB P-ATOs.** They "will be re-designated as determined by the FedRAMP PMO" (`authority/m-24-15/process.md:270-277`). The corpus gives no outcome.
  - **Agency guidance.** There is none on transitioning services already in use, and no firm end date for Rev5.
- **Consequence.** Buyers ask what class a legacy Moderate authorization equals.
- **How to answer meanwhile.**
  - Do not assign a class to a legacy Low or Moderate authorization. The corpus names only legacy High packages as Class D.
  - Rev5 Certifications stay active through at least December 31, 2028.

### S10. M-24-15 mechanisms with no mapping in the 2026 rules
- **Evidence.**
  - **Presumption of adequacy.**
    - M-24-15 ties it to a FIPS 199 impact level (`authority/m-24-15/process.md:37-43`).
    - Classes only "loosely align" with baselines, with "not a direct correlation" (`providers/start/class.md:72-78`).
    - The only class-to-impact table is non-rule guidance headed "Presumption of Adequacy" (`agencies/use/classes.md:54-59`).
  - **Joint multi-agency authorizations.** M-24-15 describes them (`authority/m-24-15/process.md:109-119`), but the 2026 paths are only Program and Agency (FRD-CPH).
  - **External frameworks.** M-24-15 promises criteria for external frameworks, including certifications that "can serve as a full FedRAMP authorization" and recognition at higher impact levels (`authority/m-24-15/automation.md:60-74`). The corpus uses external frameworks only for Class A: as its prerequisite (FRC-CLA-ASF) and as the ongoing assessment, with no separate FedRAMP independent assessment since CR26.v33 (IVV-CSX-AIA).
- **Consequence.** Clients ask whether SOC 2 or GovRAMP "counts" beyond Class A, and how the presumption applies to a class.
- **How to answer meanwhile.**
  - The notes on AGU-AGC-NAR and AGU-AGC-TPP relate those rules to the Presumption of Adequacy; no rule restates the presumption itself.
  - Quote the class-to-impact table as guidance only.
  - SOC 2 Type II and GovRAMP count only toward Class A. "FedRAMP does not support or provide 'equivalency.'" (`providers/index.md:25`).

### S11. Class A materials for a provider with a full Rev5 certification
- **Evidence.**
  - FRC-CLA-ASF accepts "FedRAMP Rev5 (including FedRAMP Ready) at any historical Impact Level".
  - FRC-CLA-EAM lists required materials for SOC 2 Type II, FedRAMP Ready and GovRAMP only. Nothing is listed for a full Rev5 certification.
- **Consequence.** A Rev5-certified provider moving to Class A has no materials list.
- **How to answer meanwhile.** Stricter reading (inference): supply the Rev5 assessment materials (SAP, SAR or equivalent) plus anything FedRAMP requests. Say the rule is silent.

### S12. Advisor independence and disclosure
- **Evidence.**
  - The only rule separating advisory work from assessment is REC-IAS-SEP, and it binds Assessors.
  - No rule sets advisor conflict-of-interest or disclosure duties.
  - The narrative says a company that both advises and assesses "must take care to clearly specify which capacity they are acting under at all times" (`advisors/index.md:24`).
  - FedRAMP does not vet or endorse advisors, and the page calls it a red flag when an advisor presents a listing as "any special badge or certification from FedRAMP" (`responsibilities/advisors.md:15-23`).
- **Consequence.** Advisors have no rule-based independence standard to point clients to.
- **How to answer meanwhile.** For our own practice:
  - State the capacity we act in.
  - Never present advice as an assessment result.
  - Never describe the listing as an endorsement.
  - Remind clients that REC-IAS-SEP disqualifies an assessor that advised the same offering within 2 years.

### S13. Whether an advisor may contact FedRAMP
- **Evidence.**
  - `advisors/index.md:20` says the section "explains how advisory services can get support from FedRAMP", but the section contains only the listing rules.
  - FedRAMP typically tells third parties to have the provider contact FedRAMP directly (`support.md:142-146`).
  - FedRAMP will not meet companies "or their representatives", give advice, or mediate provider-advisor disputes (`support.md:189-203`).
  - MKT-CAS-RFR requires advisors to reply within 5 business days to @fedramp.gov or @gsa.gov requests.
  - The corpus is silent on whether a listed advisor may ask FedRAMP about its own listing or about the rules.
- **Consequence.** Advisors do not know whether they may raise client questions with FedRAMP.
- **How to answer meanwhile.**
  - Have clients contact FedRAMP themselves.
  - Keep our own contact with FedRAMP to the listing form and to MKT-CAS-RFR replies.
  - Never ask FedRAMP for advice.

### S14. Keeping an advisor listing current, and where advisors appear
- **Evidence.**
  - MKT-CAS-WEB, MKT-CAS-LRQ and MKT-CAS-RFR set no update cadence, no renewal and no consequence for stale website data.
  - The only removal trigger is MKT-CAS-RFR: if a FedRAMP or GSA request and FedRAMP's follow-up both go unanswered for 5 business days each, the listing is removed, with at least 6 months of ineligibility "unless there are extenuating circumstances".
  - `marketplace.md:19` says the Marketplace catalogs advisors, but its browse cards (`:21-45`) cover only Products, Agencies and Assessors, and the corpus gives no advisor listing URL.
  - `advisors/index.md:17-18` says FedRAMP "will start listing advisory services ... in 2026".
- **Consequence.** Advisors cannot tell how often to update their listing data, or where buyers will find them.
- **How to answer meanwhile.** Stricter practice:
  - Keep the website and JSON current and consistent with each other (MKT-CAS-WEB).
  - Watch the listing contact inbox against the 5-business-day clock.

### S15. Advisors at Quarterly Reviews
- **Evidence.**
  - CCM-QTR-RTP: Providers SHOULD NOT invite third parties to Quarterly Reviews unless they have "specific relevance". The provider's assessor "should be considered relevant by default".
  - Advisors are not mentioned.
- **Consequence.** Providers do not know whether to bring their advisor.
- **How to answer meanwhile.** Inference: an advisor attends only with specific relevance, and the provider documents why (FRD-SNT).

### S16. Assessor independence details and Recognition intake
- **Evidence.**
  - **REC-IAS-SEP.** Assessors MUST NOT assess the same offering within 2 years after supplying "advisory or consulting services" for it, unless FedRAMP publishes an exception. The rule leaves these open:
    - what counts as advisory or consulting services
    - when the 2 years start
    - whether affiliates, subcontractors or staff moving between firms are covered
    - whether advising one offering bars assessing another offering from the same provider
    - which exceptions exist (the corpus lists none)
  - **Related objectivity rules.** REC-IAS-PST (performance standards) and IVV-IAS-SHA (sharing advice) also address assessor objectivity.
  - **Recognition intake.** The REC conditions are listed (`reference/fedramp-recognition.md`), and REC-IAS-ACC makes A2LA accreditation a condition, but the corpus gives no FedRAMP application form or intake procedure for Recognition (`responsibilities/assessors.md:24-26`).
- **Consequence.** Firms cannot confirm eligibility for an engagement, and new assessors cannot find the process.
- **How to answer meanwhile.**
  - Stricter reading: any advisory work on the same offering by the assessor firm, or on its behalf, in the prior 2 years disqualifies it.
  - Say that the corpus has no Recognition intake procedure.

### S17. Resolved in CR26.v33: Which assessor rules govern an optional Class A assessment
- **What it was.** FRC-CLA-IVV let a FedRAMP Recognized assessor verify and validate a Class A package (MAY), but the assessor rules in IVV (IAS subset) list Classes B–D only. An assessor taking a Class A engagement had no stated rule set, and this list advised applying the IVV assessor rules as for Class B.
- **Resolution.** CR26.v33 removed FRC-CLA-IVV (`rules/CHANGELOG.yml:7`). IVV-CSX-AIA's Class A statement now says a separate FedRAMP independent assessment is not necessary, and FRC-APP-FIA, FRC-APP-USA and IVV-CSO-FIA do not apply to Class A (N1). No rule now provides for a FedRAMP independent assessment at Class A, and the IAS subset still lists Classes B–D.
- **How to answer.** A Class A provider needs no FedRAMP Recognized assessor. If one is engaged anyway, the IVV assessor rules do not cover the work; say so in the engagement terms.

### S18. How force words and provider-style dates bind agencies
- **Evidence.**
  - **Force words.** FRD-MST and FRD-SHD are framed around "security documentation", FRD-MST also names the denial of certification, and agencies hold no certification. The consequence the corpus names for agencies is audit by OMB, Inspectors General and GAO (`agencies/index.md:29-32`).
  - **Dates.** The CCM and VER agency rules carry obtain, maintain and grace dates, including "the first FedRAMP independent assessment started after 2027-01-01" (`agencies/rules/collaborative-continuous-monitoring.md:17-29`). The corpus does not say what those dates mean for an agency.
- **Consequence.** Agencies cannot tell when the agency-facing CCM and VER rules start to bind them.
- **How to answer meanwhile.** Inference:
  - For agencies, read MUST as binding and SHOULD as a decision that must be documented.
  - Stricter reading on dates: an agency rule applies from the obtain date on the track of the offering being used.

### S19. Statutory and M-24-15 duties that have no rule, and unlisted scope exclusions
- **Evidence.**
  - **Duties with no specific AGU rule.** Apart from AGU-AGC-AIP's general duty to keep agency-wide policy aligned with M-24-15, none of these has an AGU rule:
    - the Act's duty to document "wholly or substantially deficient" findings (`authority/law/agencies.md:33`)
    - M-24-15's step of informing the PMO of a deficiency (`authority/m-24-15/process.md:62-64`)
    - the §VII.d duties on artifact quality for reuse, metrics, cost reporting and contract language (`authority/m-24-15/roles.md:111-125`)
  - **The rules do not replace the law.** Agency rules "do not replace" the Act or M-24-15 (`agencies/rules/index.md:17-21`).
  - **Scope exclusions.** The corpus lists no categories designated by the FedRAMP Board (`scope.md:67-68`) and no exceptions made by the FedRAMP Director (`scope.md:46-48`).
- **Consequence.** Agencies may assume that the AGU rules cover every duty they have.
- **How to answer meanwhile.**
  - Cite those duties from the authority pages, not from an AGU rule.
  - For scope, apply the five named exclusion categories and state that no Board designations appear in the corpus.

### S20. Sunset of the FedRAMP Authorization Act
- **Evidence.**
  - The Act strikes §§ 3607–3616 "5 years after the date of enactment" (`authority/law/index.md:87-99`).
  - The corpus dates the Act's establishment of FedRAMP to December 23, 2022 (`authority/m-24-15/index.md:15`). Inference: the sunset date is December 23, 2027.
  - The corpus does not state that date or say what would happen to FedRAMP, the rules or existing certifications.
- **Consequence.** Long-range planning questions have no corpus answer.
- **How to answer meanwhile.** Quote the sunset clause and give the date as an inference. Do not predict the outcome.

### S21. Documents the corpus relies on but does not contain
- **Evidence.**
  - **Referenced but not bundled.**
    - public notice NTC-0008 (`providers/start/path.md:75`)
    - public notices NTC-0006, NTC-0010 and NTC-0014 (`agencies/support/cisa-directives.md:27-29`)
    - the fedramp.gov changelog, blog, notices and RFCs (`support.md:91-133`)
    - the legacy playbook (`agencies/sponsoring/initial.md:26`; `assessors/fedramp-assessments/rev5.md:42`)
  - **CISA status.** VDR and VER both carry the status "Mandated by CISA BOD 26-04" (`reference/vulnerability-detection-and-response.md:21`; JSON `FRR.VDR.info.effective.current_status`). The directive itself is not in the corpus. It is bundled as a secondary source at `corpus/secondary/directives/bod-26-04-prioritizing-security-updates-based-risk.md`, with its Table 1 as `-fig1.png`.
  - **FedRAMP's own standard.** `support.md:46` says: "If it is not written down in these rules or on fedramp.gov then it is not real."
- **Consequence.** Some answers depend on text outside the snapshot.
- **Resolved in part (2026-09-16).** `sync.sh` now fetches every FedRAMP public notice and the CISA and OMB documents the corpus links into `corpus/secondary/`. It also keeps the legacy playbook pages in `corpus/legacy/`. `references/secondary-index.md` lists them all. The blog, the RFCs and the fedramp.gov changelog page remain outside.
- **How to answer meanwhile.**
  - Answer from the corpus first. Then quote the bundled notice or directive, labelled as secondary, with its number or title, date and URL.
  - Treat legacy playbook text as historical. Use it only to describe the pre-2026 process, and always pair it with the dated 2026 rule that replaces it.
  - For anything still unbundled, say the content is outside the corpus, and do not reconstruct it.

### S22. Undated future milestones
- **Evidence.**
  - 20x Class D has only "late 2026" (pilot) and "early 2027" (availability) (`providers/start/type.md:39-40`).
  - CR26 practices expire "no later than December 31, 2028", and providers must move to "the Consolidated Rules for 2027 or 2028" before then (`providers/updating/deadlines/index.md:60-64`). No release date is given for either.
  - Rev5 Certifications have no end date beyond "until at least December 31, 2028" (`providers/updating/changes.md:40`).
- **Consequence.** Multi-year roadmaps rest on dates FedRAMP has not set.
- **How to answer meanwhile.** Present these as FedRAMP's stated intentions with no fixed dates. Re-sync before any date-sensitive answer.

### S23. Schema versioning
- **Evidence.**
  - Release 2026.07.02.01 made "Many updates to key names in schema files" (`changelog.md:156`), and release 2026.07.01.01 renamed schema files (`changelog.md:164-165`). Yet every schema URL still ends in `2026-06-24`.
  - Each schema carries its own `$schemaVersion`, and it changes while the URL stays the same. The Certification Package Overview schema was version 0.2.0 when this skill fetched it on 2026-11-20, and 0.5.0 on 2026-12-17. The Security Decision Record schema went from 1.1.1 to 1.1.2 the same way. The advisor schema is 2.0.0. The rules cite only the URL.
  - The corpus has no schema version policy. Every sync fetches the schemas again and records each copy's fetch date and sha256 in `schemas/MANIFEST.json`.
- **Consequence.** A document that validated against an earlier copy of the same URL can fail today.
- **How to answer meanwhile.** Validate against the bundled copy and record its `$schemaVersion` and sha256 from `MANIFEST.json`. Re-fetch the schema before any submission.

### S24. KEV due dates versus BOD 26-04 Table 1
- **Evidence.**
  - VDR-TFR-KEV (SHOULD; Classes A–D since CR26.v33) tells providers to remediate KEVs "according to the due dates in the CISA Known Exploited Vulnerabilities Catalog ... as required by CISA Binding Operational Directive (BOD) 26-04" (`reference/vulnerability-detection-and-response.md:508`).
  - BOD 26-04 itself (secondary, `corpus/secondary/directives/bod-26-04-prioritizing-security-updates-based-risk.md`) sets agency timelines in Table 1 (`-fig1.png`), using public exposure, KEV status, automatability and technical impact. For example, a publicly exposed KEV gets 3 days, plus forensic triage where the exploit gives total control. The directive does not describe a per-entry catalog due date.
  - NTC-0014 (secondary) says VDR-TFR-KEV "requires the remediation of KEVs according to the timelines in BOD 26-04". The rule text says SHOULD and refers to catalog due dates.
  - BOD 26-04 binds agencies. It reaches contractors only through their contracts, and it tells agencies to work through FedRAMP for FedRAMP-certified offerings.
- **Consequence.** A provider cannot tell from the corpus which date VDR-TFR-KEV points to, and the notice overstates the force of the rule.
- **How to answer meanwhile.** Quote the rule text and its force (SHOULD). Give the matching Table 1 timeline as a secondary reference, and plan to whichever date is shorter (label this as inference). Do not repeat the notice's "requires".

### S25. How far a control's FedRAMP guidance reaches (IA-05 and assurance levels)
- **Evidence.**
  - FedRAMP files control guidance and parameter values under one control or enhancement, common to all classes or set per class, and its agent guide says to keep the common and class-specific values (`rules/AGENTS.md:30`; `R control <ID> --class <B-D>`).
  - IA-05 (Authenticator Management, `reference/controls/identification-and-authentication.md:419`) carries one sentence per class. For Class D: "Authenticators must be compliant with the most recent NIST Digital Identity Guidelines IAL, AAL, FAL level 3." (`reference/controls/identification-and-authentication.md:452`). Class C has level 2 (`:447`) and Class B level 1 (`:442`). The sentence names identity, authenticator and federation assurance levels inside a control about authenticators.
  - IA-12 (Identity Proofing) asks for identity proofing "based on appropriate identity assurance level requirements as specified in applicable standards and guidelines" (`reference/controls/identification-and-authentication.md:927`), and "does not have additional FedRAMP guidance or FedRAMP-assigned parameter values" (`reference/controls/identification-and-authentication.md:933`). IA-08 (non-organizational users) has none either (`:775`).
  - IA-02, IA-02(01) and IA-02(02) carry their own guidance for every class: multi-factor authentication "must be phishing-resistant" (`reference/controls/identification-and-authentication.md:59`, `:81`, `:103`), with no assurance level. IA-02(06) has FedRAMP values for its access types and accounts (`reference/controls/identification-and-authentication.md:149-150`) but none for part (b), the device's "organization-defined strength of mechanism requirements" (`:140`). IA-08(02) has none (`:814`). A parameter FedRAMP leaves open is the provider's to assign (FRC-CSF-ACP).
  - The IA-05 entry changed on 2026-07-14 to "direct users to the latest NIST Digital Identity Guidelines and remove references to specific instances of SP 800-63" (`R control IA-5`). The Digital Identity Guidelines themselves are not in the corpus.
- **Consequence.** Read across controls, the IA-05 sentence turns into an identity-proofing requirement ("IAL 3 for Class D") under IA-12, a level for IA-02's multi-factor authentication or IA-08's external authenticators, or a requirement of the KSIs whose mapping lists IA-5, although FedRAMP filed it under IA-05 only. The corpus does not say how the IAL and FAL parts of the sentence apply inside IA-05.
- **How to answer meanwhile.** Quote IA-05's sentence for the client's class, attribute it to IA-05, and apply it to authenticators. Say that FedRAMP sets no identity assurance level under IA-12 and adds nothing to IA-08, that IA-02 and its multi-factor enhancements ask for phishing-resistant MFA with no level, and that the corpus leaves open how the IAL and FAL parts apply within IA-05. Do not present "IAL 3 identity proofing" as a FedRAMP requirement, and do not put IA-05's level into IA-02, IA-02(06) or IA-08(02). Apply every control's guidance and parameter values only to the control or enhancement, and the class, they are filed under, and only the part that bears on that control.

## ERRATUM

### E1. Nonexistent rule ID "IFP-APP-AFC"
- **Evidence.** `providers/implement/get-certified.md:38` cites "IFP-APP-AFC (Applying for FedRAMP Certification)". The rule is FRC-APP-AFC, and no IFP family exists in the JSON.
- **Consequence.** Lookups fail.
- **How to answer meanwhile.** Cite FRC-APP-AFC.

### E2. "FedRAMP Certification Act"
- **Evidence.**
  - One place still says "FedRAMP Certification Act": a note on MAS-CSO-IIR (`reference/minimum-assessment-scope.md:71`).
  - Until the 2026.11.02.01 rules, the FRD-FCT and FRD-FCR reference fields also cited "FedRAMP Certification Act (44 USC § 3608)" and linked to fedramp.gov/docs. Those fields were removed, and no fedramp.gov/docs link remains in the rules JSON.
  - The statute's short title is the FedRAMP Authorization Act (`authority/law/index.md:31`).
- **Consequence.** Client documents may repeat the wrong statute name.
- **How to answer meanwhile.** Say "FedRAMP Authorization Act (44 USC chapter 36)" and cite `authority/law/`.

### E3. Example rule ID "VDR-RPT-VDT"
- **Evidence.** `rules.md:167` uses "VDR-RPT-VDT" as an example ID. The rule is VER-RPT-VDT (Vulnerability Evaluation and Reporting).
- **Consequence.** Lookups fail.
- **How to answer meanwhile.** Cite VER-RPT-VDT.

### E4. The accepted-vulnerability definition points to the wrong family
- **Evidence.**
  - FRD-ACV (`definitions.md:40`) ties "accepted vulnerability" to "the maximum overdue period in FedRAMP Vulnerability Detection and Response rules".
  - No rule defines a "maximum overdue period". The explicit 192-day threshold is VER-TFR-MAV, a Vulnerability Evaluation and Reporting rule.
  - VDR-TFR-PVR's longest timeframe for Classes B–D is also 192 days. Since CR26.v33 its Class A statement sets none.
- **Consequence.** Readers search the VDR rules for a threshold that lives in VER.
- **How to answer meanwhile.** Cite VER-TFR-MAV (MUST, Classes B–D) for the 192-day line, alongside FRD-ACV.

### E5. "Accepted Weaknesses" versus Accepted Vulnerability
- **Evidence.**
  - `providers/updating/changes.md:67-69` says POA&Ms were replaced "with a list of Accepted Weaknesses".
  - The defined term is Accepted Vulnerability (FRD-ACV, `definitions.md:40`). "Accepted weakness" is not defined.
- **Consequence.** Mixed terminology in client documents.
- **How to answer meanwhile.** Use "accepted vulnerability". Mention the narrative's term only to connect the two.

### E6. Resolved: FRC-CCL-DCC note said "with" where "without" was meant
- **What it was.** The note read "with providing advance notification", the opposite of what was meant.
- **Resolution.** Since 2026-11-02 it reads "please DO NOT downgrade Certification Class without providing advance notification to all necessary parties!" (`providers/rev5/rules/fedramp-certification.md:421`; `reference/fedramp-certification.md:631`). The rule it cites, FRC-CCL-DNP, asks for 120 days' notice (SHOULD).

### E7. Listing form names differ between rule text and link
- **Evidence.**
  - MKT-CAS-LRQ names an "Advisor Listing Request Form" and MKT-IAS-LRQ an "Assessor Listing Request Form". Their links are labelled "[For Advisors] Marketplace Listing Request Form" and "[For Assessors] Marketplace Listing Request Form" (`reference/marketplace-listing.md:254`, `:197`).
  - Resolved on 2026-10-05: both rules used to link to one form, "[For Assessors/Advisors] Marketplace Listing Form". The assessor form now has its own URL (ticket_form_id=54220455254427); the advisor form keeps ticket_form_id=52060327520795 (`R rule MKT-IAS-LRQ MKT-CAS-LRQ`).
  - Resolved on 2026-10-31: MKT-CSO-PML's text said "Providing Listing Request Form". It now says "FedRAMP Marketplace Provider Listing Request Form", as its link does (`reference/marketplace-listing.md:123`, `:119`).
- **Consequence.** Clients may look for a form under the name in the rule text and not find it.
- **How to answer meanwhile.** Name the form exactly as the rule's notification link names it.

### E8. Legacy or wrong names in narrative and guidance
- **Evidence.**
  - "Ongoing Authorization Reports reports" (`responsibilities/agencies.md:33`) and "Ongoing Authorization Reports" (`:39`) should be Ongoing Certification Report (`definitions.md:968`).
  - "Continuous Collaborative Monitoring" in the Rev5 control guidance, for example CA-07 at `reference/rev5-control-guidance.md:308`, should be Collaborative Continuous Monitoring (CCM).
  - `assessors/fedramp-assessments/rev5.md:31` says a sponsor-less Program assessment supports "an initial ATO". FRC-APS-ATO, the ATO rule, applies only to the Agency path.
- **Consequence.** Legacy terms leak into client documents.
- **How to answer meanwhile.** Use the defined 2026 terms. Program Certification comes directly from FedRAMP (FRD-CPH).

### E9. Typos in rule and definition text
- **Evidence.**
  - Fixed on 2026-10-08: FRD-SNT and `rules.md` said "must be understand". Both now say "understood" (`definitions.md:1296`; `rules.md:141`; `changelog.md:49`).
  - Fixed on 2026-10-05: FRC-CSF-RDY said "whichever of the follow dates". It now says "following dates" (`reference/fedramp-certification.md:1803`; `changelog.md:67`).
  - Still present: the deadline pages say "if it is not adopted by this data", where "date" is meant (`providers/updating/deadlines/20x.md:18`; `providers/updating/deadlines/rev5.md:18`).
  - Still present: the changelog renames "Maintain" to "Maintaining Initial Certification" (`changelog.md:84`), but the pages show "Maintaining Ongoing Certification" (`providers/updating/deadlines/20x.md:18`).
  - Fixed in CR26.v33, in the JSON only (`rules/CHANGELOG.yml:30`). The pages still show the old text (A10):
    - FRD-IIR: "following FedRAMP FedRAMP Incident Evaluation" (`definitions.md:708`), now "following FedRAMP Incident Evaluation"
    - SCN-CSO-EVA: "is it an FedRAMP Certification class change" (`providers/20x/rules/significant-change-notification.md:69`), now "a FedRAMP"
    - SCN-FRP-CAP's note: "Correcive Action Plan" (`reference/20x/b/significant-change-notification.md:67`), now "Corrective"

    The same release fixed "prefered" in an SCN-CSO-EVA artifact and "assesment" in an SCN-TRF-TPR artifact.
- **Consequence.** None beyond quotation. A document quoted from the September text, or from the pre-CR26.v33 pages, may still carry fixed typos.
- **How to answer meanwhile.** Quote the current text, from the JSON for anything CR26.v33 changed. Where a typo is still present and you quote it verbatim, keep it and add [sic].

### E10. Navigation text points to files and subsets that do not exist
- **Evidence.**
  - `AGENTS.md:66` points to `certification.md` and `shared-responsibilities.md`. Neither is in the snapshot.
  - `AGENTS.md:82-83` points to `assessors/20x/rules/` and `assessors/rev5/rules/`. Only `assessors/rules/` exists.
  - `rules.md:77-78` describes "20x-Specific" and "Rev5-Specific Independent Assessor Responsibilities" subsets. The IVV family has only the general assessor subset (IAS).
- **Consequence.** Searches following these pointers come back empty.
- **How to answer meanwhile.** Use these instead:
  - `providers/start/{type,path,class}.md`
  - `reference/fedramp-certification.md`
  - `responsibilities/*.md`
  - `assessors/rules/`

### E11. KSI change records name a field the data does not use
- **Evidence.**
  - CR26.v33 gave every KSI an explicit force: "Indicators now express their requirements in the force field instead of relying on labels in the statement" (`rules/CHANGELOG.yml:32`). The force is in `varies_by_class.<class>.force`, or in the top-level `force` where it is the same for every class (`R ksi --class A`).
  - 41 KSIs carry a change record of 2026-12-01 that reads "Added force_by_class attributes." (`R changed --since 2026-11-03`). The data has no `force_by_class` field.
  - The record is also on the three KSIs whose force does not vary (KSI-CMT-LMC, KSI-CNA-RNT, KSI-SVC-SIN). Five KSIs whose force does vary have no record: KSI-CNA-EIS, KSI-MLA-ALA, KSI-SVC-PRR, KSI-SVC-RUD and KSI-SVC-VCM.
  - FedRAMP's README says the current schema rejects `force_by_class`, and that historical `updated` comments "may still mention former field names; those comments are not the current contract" (`rules/README.md:124-128`).
- **Consequence.** A reader or tool that looks for `force_by_class`, or uses the records to find which KSIs changed, misses data.
- **How to answer meanwhile.** Read each KSI's force per class as `R ksi --class <X>` prints it: Class A 3 MUST and 43 MAY, Class B 40 MUST and 6 MAY, Classes C and D all 46 MUST. Treat the record's field name as an old name, as the README does.
