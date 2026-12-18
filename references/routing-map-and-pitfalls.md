# Question routing, pitfalls, and freshness

_Verified against rules CR26.v33 and the 2026-11-03 markdown snapshot._

Conventions:
- **Paths.** Bare paths are relative to `corpus/2026-markdown/`. Paths starting `rules/` are relative to `corpus/`, meaning the FedRAMP/rules checkout.
- **`R`** means `python3 ~/.claude/skills/fedramp-specialist/scripts/rules.py`.
- **"Inference:"** marks reasoning the corpus does not state outright.
- **Status wording.** "Open" and "available" describe the state on 2026-12-18, based on dates in the corpus.

## Answer first

- **Only the corpus counts as a source.** Use the 2026 markdown and the rules JSON as the sources of truth. Do not treat `fedramp.gov/docs`, older FedRAMP pages, blogs or third-party summaries as authority (`AGENTS.md:25-29`; `support.md:49-53`).
- **Use the JSON for exact rule details and the markdown for explanation.** Rule text, force, affected party, class variants and dates come from the JSON through `R`. Explanation and context come from the markdown. Say which one you used (`AGENTS.md:39-58`, `AGENTS.md:128`; `rules.md:32-35`).
- **The markdown predates CR26.v33.** It was built from release 2026.11.02.01 (`_sources.json`; `changelog.md:19`). Its pages still show FRC-CLA-MFR, -RFR, -OFR, -IVV and CDS-UTC-AAD, lack FRC-CLA-KSI, CDS-TRC-NAA and CDS-TRC-NDA, and keep class labels the JSON dropped (`rules/CHANGELOG.yml:6`). For anything CR26.v33 changed, take the text from `R` and cite the rule ID or a `rules/` file line, not the rendered page.
- **Route before you search.** Pin down five things first:
  - the party (Providers, Agencies, Assessors, Advisors, FedRAMP)
  - the track (20x or Rev5)
  - the path (Program or Agency)
  - the class (A–D)
  - whether you need rule text or narrative

  Rules differ along each of these (`rules.md:55-63`; `AGENTS.md:126`).
- **Translate old vocabulary before answering.**

  | Old term | 2026 term |
  |---|---|
  | FedRAMP authorization | FedRAMP Certification |
  | Low / Moderate / High | Certification Class A–D (not a one-to-one match) |
  | SSP | Certification Package Overview + Security Decision Record |
  | Continuous Monitoring | Ongoing Certification |

  Source: `providers/updating/changes.md:29-34`.
- **Class A.** It exists only on the 20x Program path. It MUST rest on one of the following, completed within the past 12 months (FRC-CLA-ASF):
  - SOC 2 Type II
  - GovRAMP "at any Impact Level"
  - FedRAMP Rev5 (including FedRAMP Ready) "at any historical Impact Level"

  Since CR26.v33, Class A obligations sit in the rules themselves; the FRC-CLA-MFR, -RFR and -OFR lists are gone (`rules/CHANGELOG.yml:7`). FedRAMP's 20x Class A provider profile holds 71 rules (`R profile 20x A`), and the Security Decision Record addresses the 3 required KSIs plus any 5 optional ones (FRC-CLA-KSI; `rules/CHANGELOG.yml:8`). No FedRAMP independent assessment is expected for Class A: FRC-APP-FIA and IVV-CSO-FIA do not apply to it, FRC-CLA-IVV is gone, and IVV-CSX-AIA has the provider meet its alternative framework's expectations instead (`rules/CHANGELOG.yml:11`). An independent assessment is MUST for Classes B–D (FRC-APP-FIA; `providers/implement/assessor.md:21`).
- **Listing before certification is allowed, and required.** Providers MUST be listed on the Marketplace before they apply (FRC-APP-MLF). An Initial Implementation Phase listing carries these obligations:
  - progress documented in a trust center or website and updated at least quarterly (MKT-IIP-DCP)
  - advancing within 2 years of listing, by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment; at listing, only an acknowledgement of the limit is needed (MKT-IIP-DLA and its note, reworded in CR26.v33; see gap G3)
- **Vulnerability and incident clocks.** They depend on the PAIN rating (Potential Agency Impact N-rating) and on the class. There is no "critical" severity tier.
  - Remediation timeframes are SHOULD for every class (VDR-TFR-PVR). Since CR26.v33 the Class A text says only "within appropriate timeframes" and sets no PAIN table (`rules/CHANGELOG.yml:16`).
  - Initial incident reports are MUST for Classes B–D and SHOULD for Class A (IEC-CSO-IIR). Final incident reports are MUST for all four classes (IEC-CSO-FIR).
  - VDR and VER must be followed to obtain or maintain certification from 2026-12-07; grace ends 2027-03-07 (`R dates --family VDR`; `R dates --family VER`).
- **Advisors have three MUST rules:**
  - a public human- and machine-readable website (MKT-CAS-WEB)
  - the listing form (MKT-CAS-LRQ)
  - replies to @fedramp.gov or @gsa.gov emails within 5 business days (MKT-CAS-RFR)

  FedRAMP does not vet or endorse advisors (`responsibilities/advisors.md:15-23`).
- **Re-sync before date-sensitive answers.** For questions about dates, "current" rules or what changed, run `sync.sh --force` first. Then read both `changelog.md` and `R changed`. They do not list the same items (`changelog.md:108-124` against `R changed --since 2026-09-01`). For CR26.v33 also read `rules/CHANGELOG.yml:1-45`: the markdown changelog stops at release 2026.11.02.01 (`changelog.md:19`).
- **Scope depends on the use case, not the product.** Only an agency can decide whether its use falls within FedRAMP scope (`scope.md:29-33`). FedRAMP MUST NOT list or certify out-of-scope offerings (MKT-FRP-SOF).

## Contents

1. [Tool caveats](#tool-caveats-read-before-running-r)
2. [Routing map](#routing-map)
3. [Pitfalls: pre-2026 assumptions the corpus corrects](#pitfalls-pre-2026-assumptions-the-corpus-corrects)
4. [Freshness: when to re-sync and which upstream to trust](#freshness-when-to-re-sync-and-which-upstream-to-trust)
5. [Known gaps and internal inconsistencies](#known-gaps-and-internal-inconsistencies)
6. [Where to look](#where-to-look)

## Tool caveats (read before running `R`)

- **`R search` matches every string in a rule**, including `following_information` lists, notes, artifacts and class variants (fixed 2026-09-16; it previously missed list items).
  - `R search GovRAMP` returns FRC-CLA-ASF and FRC-CLA-EAM, which name GovRAMP only in list items.
  - When a question names a framework, form or list item, use `R rule <ID>` or grep the corpus.
- **`R search --class X` reads classes as FedRAMP defines them.** A rule applies to the classes its subset lists, plus any class whose `varies_by_class` entry sets `applicable` true, minus any set false (`rules/AGENTS.md:26`). Two flags mark the exceptions:
  - `[!] Class X by this rule; subset lists ...`: the rule adds a class its subset does not list (nine rules for Class A, among them CCM-OCR-AVL, CPO-CSO-OVR and IVV-CSX-AIA).
  - `[!] subset lists no class`: REC-IAS, REC-FRP, MKT-IAS and MKT-CAS are not scoped by class and match every class.

  With `--force F`, the filter reads the force of class X.
- **For "which rules apply to a provider in class X", run `R profile <20x|rev5> <A-D>`, not search.** It is FedRAMP's provider profile: the provider rules for that type that apply to that class, grouped by force (`rules/CHANGELOG.yml:39-40`). It does not filter by path. `R search . --class A --brief` returns 122 rules: the profile's 71, plus 22 unscoped assessor and advisor rules, 19 agency rules and 10 FedRAMP rules. `R ksi --class X` gives each KSI's force for one class.
- **Pick the page that matches the question's scope:**
  - `reference/<family>.md`: the whole family
  - `reference/<20x|rev5>/<class>/<family>.md`: when a class is named. These pages predate CR26.v33, so take a class's rule set from `R profile` and `R rule`.
  - `providers/`, `agencies/`, `assessors/`, `advisors/`: for the audience view
- **Sibling guides.** These go deeper, and the corpus wins if one of them disagrees with it:
  - `certification-model.md`
  - `provider-playbook.md`
  - `agency-and-fedramp-roles.md`
  - `assessors-advisors-marketplace.md`
  - `scope-authority-definitions.md`
  - `timeline-and-changes.md`

## Routing map

Each row gives the page to open, the command to run, and the shape a good answer takes. Line numbers point to the section that holds the answer.

### Cloud service providers

| # | Question | Open | Run | Answer shape |
|---|---|---|---|---|
| P1 | Is our SaaS even in scope? | `scope.md:27-102`; `providers/index.md:19-23`; `authority/m-24-15/scope.md:25-40` | `R rule MKT-FRP-SOF MKT-IIP-AGU` | "Depends on the agency use case." Walk the four scope indicators (`scope.md:81-102`) and the six exclusion categories (`scope.md:44-68`). Name the use case the offering must serve: "Direct Use" or "Indirect Use" (MKT-IIP-AGU); the narrative calls these "government-wide" uses by "multiple federal agency customers" (`providers/index.md:19-23`). Only the agency decides whether its use is in scope (`scope.md:29-33`); FedRAMP MUST NOT list or certify an offering it determines is out of scope (MKT-FRP-SOF). |
| P2 | Can a SOC 2 Type II get us to Class A? | `providers/20x/rules/fedramp-certification.md:184-228`; `providers/start/class.md:38-41` | `R rule FRC-CLA-ASF FRC-CLA-EAM FRC-CLA-KSI`; `R profile 20x A` | "Yes, as the entry condition." It must be completed within the past 12 months (MUST). List the hand-over materials (FRC-CLA-EAM). Then give the Class A rules by force (`R profile 20x A`, 71 rules) and the KSIs: the 3 required plus any 5 optional (FRC-CLA-KSI). The mandatory and recommended lists (FRC-CLA-MFR, FRC-CLA-RFR) were removed in CR26.v33 (`rules/CHANGELOG.yml:7-8`). A Type I report is not on the list. |
| P3 | Can we be listed on the Marketplace before certification? | `providers/implement/marketplace/index.md:21-57`; `providers/implement/marketplace/marketplace-listing.md:34-176`; `timeline.md:22` | `R family MKT`; `R rule FRC-APP-MLF CDS-CSO-PUB` | "Yes, and you must be." List the obligations (`providers/implement/marketplace/index.md:33-45`): public offering information in human-readable and JSON form (CDS-CSO-PUB), the use-case proof (MKT-IIP-AGU), a basic FedRAMP-compatible trust center, progress updated at least quarterly (MKT-IIP-DCP), advancing within 2 years by applying for certification or scheduling an initial assessment, acknowledged at listing (MKT-IIP-DLA; gap G3), and the listing form, not email (MKT-CSO-PML note). |
| P4 | 20x or Rev5? Program or Agency? | `providers/start/type.md:21-54`; `providers/start/path.md:21-63` | `R rule FRC-CSO-FCP FRC-CSO-POP`; `R define "Certification Profile"` | A profile matrix (`providers/start/path.md:39-53`). 20x is Program-only and needs no sponsor. Rev5 is legacy and usually runs on the Agency path. You MUST NOT seek both Program types for the same offering. |
| P5 | Which class should we target? | `providers/start/class.md:21-65`; `providers/start/index.md:35`; `agencies/use/classes.md:50-59` | `R define "Certification Class"` | Walk the decision workflow. Start with Class A. Warn against going straight to C or D. A class measures assurance, not security. |
| P6 | How do we apply, and how long does review take? | `providers/implement/get-certified.md:32-90`; `providers/20x/rules/fedramp-certification.md:375-523` | `R rule FRC-APP-MLF FRC-APP-AFC FRC-APP-FCP FRC-APP-FIA FRC-APP-NTP FRC-APP-USA FRC-CSO-PKG` | Give an ordered checklist, including a package verified and validated within the previous 7 days (FRC-APP-FCP). Note the 30-day internal goal: there is no SLA, and the clock stops while FedRAMP waits on the provider (`providers/implement/get-certified.md:47-52`, `providers/implement/get-certified.md:72-78`). FRC-APP-FIA and FRC-APP-USA do not apply to Class A since CR26.v33 (`rules/CHANGELOG.yml:11`), although the rendered page still shows Class A text for them. |
| P7 | Do we need an independent assessor? | `providers/implement/assessor.md:21`; `providers/implement/index.md:52` | `R rule FRC-APP-FIA IVV-CSO-FIA IVV-CSX-AIA` | Answer by class. Classes B–D: MUST, with an assessment completed within 3 months before applying and then one at least yearly. Class A: none is expected. FRC-APP-FIA and IVV-CSO-FIA do not apply, and IVV-CSX-AIA says "a separate FedRAMP independent assessment is not necessary". This changed in CR26.v33, which also removed FRC-CLA-IVV (`rules/CHANGELOG.yml:7`, `rules/CHANGELOG.yml:11`). |
| P8 | What do we owe FedRAMP after a significant change? | `reference/significant-change-notification.md:77-604`; `providers/20x/rules/significant-change-notification.md` | `R family SCN`; `R define "significant change"`; `R define "All Necessary Parties"` | Classify the change first (SCN-CSO-EVA). Notifications go to all necessary parties, which always includes FedRAMP (FRD-ANP), as updates to Certification Data. Give the clock for each change type (see note below the table). Applicability is Classes B–D. |
| P9 | How fast must we fix a critical vulnerability? | `reference/vulnerability-detection-and-response.md:286-527`; `reference/vulnerability-evaluation-and-reporting.md:139-331` | `R rule VDR-TFR-PVR VDR-TFR-KEV VER-EVA-EPA VER-EVA-ELX VER-EVA-EIR VER-TFR-EVU`; `R dates --family VDR` | Restate the question: there is no "critical" tier. Rate the vulnerability N0–N5 (N0 was added on 2026-10-05) and check exploitability and internet reachability. Then give the SHOULD timeframe for the class (see note below the table). KEVs SHOULD be fixed by their CISA due dates (VDR-TFR-KEV). Effective 2026-12-07; grace ends 2027-03-07. |
| P10 | What are our incident-reporting clocks? | `reference/incident-evaluation-and-communication.md:36-567` | `R rule IEC-CSO-EFR IEC-CSO-DPR IEC-CSO-IIR IEC-CSO-OIR IEC-CSO-FIR` | Give a class-by-PAIN table (see note below the table). The recipients are fedramp_security@fedramp.gov, the agency's own procedures, and an update in the trust center or USDA Connect, which the JSON has marked optional since release 2026.11.02.01 (`changelog.md:30-32`). |
| P11 | What recurring reports and meetings do we owe? | `reference/collaborative-continuous-monitoring.md:94-510`; `reference/vulnerability-evaluation-and-reporting.md:501-593` | `R family CCM`; `R rule VER-TFR-MHR CDS-CSO-AVR` | A cadence table:<br>• Ongoing Certification Report every 3 months (MUST, all classes; Class A by the rule's own flag, with a list that omits accepted vulnerabilities and transformative changes; CCM-OCR-AVL; `rules/CHANGELOG.yml:14`)<br>• Quarterly Review: B SHOULD, C and D MUST; Class A dropped in CR26.v33 (CCM-QTR-MTG; `rules/CHANGELOG.yml:7`)<br>• vulnerability activity report at least monthly (MUST, Classes B–D; not in the Class A profile; VER-TFR-MHR)<br>• availability page: A SHOULD, B–D MUST (CDS-CSO-AVR) |
| P12 | What goes in the package? Do we still need an SSP? | `providers/updating/changes.md:33`; `reference/certification-package-overview.md:40-247`; `reference/security-decision-record.md:40-218` | `R rule FRC-CSO-PKG FRC-CSO-JSN CPO-CSO-OVR SDR-CSO-FRR` | The package is a Certification Package Overview, a Security Decision Record, and a real or example Ongoing Certification Report. The overview and the record come in human-readable and JSON forms. Since CR26.v33 the record covers every applicable FedRAMP Practice under the SDR rules (FRC-CSO-PKG, changed 2026-12-03); for Class A, SDR-CSO-FRR asks per rule only how it is implemented, or why not and the risk, with links to supporting documents (`rules/CHANGELOG.yml:10`). JSON must be valid against a FedRAMP schema wherever a rule names one, and since 2026-10-05 public JSON data must be supplied in a manner compatible with modern web frameworks (FRC-CSO-JSN). For Rev5, the overview replaces the base SSP (CPO-CSO-OVR note). |
| P13 | Do we need FIPS-validated cryptography? | `reference/cryptographic-module-use.md:34-133`; `providers/updating/changes.md:63-65` | `R family CMU` | Documenting cryptographic modules is MUST (CMU-CSO-CMD); its subset lists Classes B–D. Using validated modules to protect federal customer data is class-dependent: A and B MAY, C SHOULD, D MUST (CMU-CSO-UVM). Update streams of validated modules count too, but not for algorithms the stream adds that were never validated (note added 2026-10-05). CMU-CSO-UVM reaches Class A through its own flag; CMU-CSO-CMD does not apply to Class A (`R profile 20x A`; `rules/CHANGELOG.yml:12`). |
| P14 | Where do we host the package? What about USDA Connect? | `reference/certification-data-sharing.md:216-628`; `agencies/use/packages/index.md:13-41` | `R family CDS`; `R dates --family CDS` | Using a FedRAMP-compatible trust center is MUST for Classes B–D and MAY for Class A (CDS-CSO-UTC). The Class A note says some sort of trust center is still necessary, and FedRAMP's changelog says providers "need a trust center" (`rules/CHANGELOG.yml:13`; gap G23). Give the trust-center rules (CDS-TRC-*, Classes B–D; CR26.v33 added CDS-TRC-NDA and CDS-TRC-NAA on access agreements). For Rev5 CDS, maintain from 2027-08-01; grace ends 2028-02-01. Migration notice: CDS-CSF-TCM. |
| P15 | We are FedRAMP Ready. What now? | `timeline.md:23`; `providers/start/path.md:56-97`; `providers/rev5/rules/fedramp-certification.md:1469-1495` | `R rule FRC-CSF-RDY FRC-CLA-ASF FRC-CLA-EAM` | FedRAMP stopped accepting Ready submissions after 2026-07-28. Convert by the later of the annual assessment expiry or 2026-11-17. The rule notes that 20x Class A is the simplest conversion in most cases, and the Ready status is removed entirely on 2027-12-31 (FRC-CSF-RDY). The Lost Sponsor/Ready Conversion pipeline (Rev5 Program, Classes B and C) opened 2026-08-10, closes 2027-06-11, and requires eligibility between January 2025 and March 2026 (`providers/start/path.md:73-97`). Flag the date conflict (gap G7). |
| P16 | We already hold a Rev5 authorization. What changes, and by when? | `providers/updating/index.md:13-20`; `providers/updating/changes.md:36-86`; `providers/updating/deadlines/index.md:21-66`; `providers/updating/deadlines/rev5.md:12-39` | `R dates` | Give per-family obtain, maintain and grace dates. Existing Rev5 certifications stay active until at least 2028-12-31 (`providers/updating/changes.md:40`). All grace periods expire by 2028-02-01 (`providers/updating/deadlines/index.md:33`), many earlier, and there are no extensions past the default grace period (`providers/updating/deadlines/index.md:48-57`). |
| P17 | Can we move from Class A up, or downgrade? | `providers/rev5/rules/fedramp-certification.md:354-445`; `providers/start/path.md:35` | `R rule FRC-CCL-UCC FRC-CCL-DCC FRC-CCL-DNP SCN-CSO-EVA` | Since CR26.v33 the FRC-CCL rules cover both types and both paths (`rules/CHANGELOG.yml:17`). Upgrading, from Class A included, requires applying for a new certification, and the requirements to obtain it MUST be met in advance (FRC-CCL-UCC, reworded 2026-10-31). Downgrading also requires a new application (FRC-CCL-DCC), and all necessary parties SHOULD get 120 days' notice before a downgrade or cancellation (FRC-CCL-DNP); both apply to Classes B–D only (`rules/CHANGELOG.yml:18`). For Classes B–D, SCN-CSO-EVA says a class change "requires a new assessment". The narrative allows 20x Class A followed by Rev5 Class B, C or D via Agency Certification (`providers/start/path.md:35`). The rendered rule page predates CR26.v33 (gap G6). |
| P18 | What is the Security Inbox, and how fast must we react? | `reference/addressing-fedramp-communication.md:32-408` | `R family AFC` | Maintaining an inbox is MUST (AFC-CSO-INB). Treat @fedramp.gov and @gsa.gov as FedRAMP (AFC-CSO-TFG). Complete required actions in Emergency messages within the timeframe the message states (AFC-CSO-CRA). AFC-FRP-ERT binds FedRAMP, not the provider: FedRAMP MUST state the timeframe in the message, and its defaults for providing an estimated resolution time on Emergency and Emergency Test messages are:<br>• D: within 12 hours<br>• C: 3 p.m. ET on the 2nd business day<br>• B: 3 p.m. ET on the 3rd business day<br>• A: 3 p.m. ET on the 5th business day |
| P19 | Which KSIs apply, and how much automation is needed? | `providers/20x/key-security-indicators/index.md:12-81`; `reference/20x/<a\|b\|c>/key-security-indicators.md` (these pages predate CR26.v33 and show no force by class) | `R ksi --class <X>`; `R rule FRC-CLA-KSI FRC-CSX-VVK SDR-CSX-KSI IVV-CSX-AIA` | KSIs are 20x only: 10 themes, 46 indicators (`R ksi`; `R info`). Since CR26.v33 each KSI has a force per class (`rules/CHANGELOG.yml:8`, `rules/CHANGELOG.yml:28`):<br>• A: 3 MUST (KSI-CMT-LMC, KSI-CNA-RNT, KSI-SVC-SIN) and 43 MAY; the record addresses the 3 plus any 5 optional (FRC-CLA-KSI)<br>• B: 40 MUST, 6 MAY<br>• C and D: all 46 MUST<br><br>Automated verification and validation methods per KSI (FRC-CSX-VVK; Class A excluded since CR26.v33, `rules/CHANGELOG.yml:12`):<br>• B: SHOULD, at least 1<br>• C: MUST, at least 2<br>• D: MUST, at least 4 |
| P20 | Can an agency contract override the FedRAMP rules? | `responsibilities/providers.md:29-31` | `R rule AGU-USE-AFR AGU-AGC-NAR AGU-AGC-NAI` | The narrative says agencies may require additional materials or capabilities by contract, and providers must avoid terms that stop them following FedRAMP rules (`responsibilities/providers.md:29-31`). The rules are stricter: agencies MUST NOT require additional information or materials unless the agency head or a delegate finds a demonstrable need and notifies FedRAMP (AGU-AGC-NAR), and MUST allow providers to follow FedRAMP rules (AGU-USE-AFR). See gap G20. |
| P21 | We already hold a Rev5 certification. What binds us today, before our 2026 dates? | `providers/updating/deadlines/index.md:16-27`; `providers/updating/index.md:14-20`; secondary: `corpus/secondary/notices/NTC-0014.md` | `R dates`; `R family VDR` | Split the answer by date. Each ruleset binds from its Rev5 obtain and maintain dates and has a hard grace end (`R dates`). VDR and VER apply to every track from 2026-12-07, with grace to 2027-03-07. IEC applies to Rev5 from 2027-01-01, with grace to 2027-06-01. NTC-0014 (official FedRAMP notice, 2026-06-16; secondary) explains the VDR/VER date: it is FedRAMP's response to CISA BOD 26-04. It also says the legacy monthly scanning that most Rev5 services "currently follow is insufficient". Before those dates, the corpus does not say what applies. *Inference, label it:* the client's ATO terms and legacy ConMon still govern. Legacy ConMon is historical material in `corpus/legacy/content/playbook/csp/continuous-monitoring/`. The client confirms this against its ATO letter and agency agreements. |
| P22 | Which rules apply to a provider in our class? | `rules/AGENTS.md:26-28`; `rules/CHANGELOG.yml:39-40` | `R profile <20x\|rev5> <A-D>`; `R rule <ID>`; `R ksi --class <X>` | FedRAMP's provider profile for the type and class, grouped by force: 20x A 71 rules, 20x B and C 161, Rev5 B, C and D 166 (`R profile`). It does not filter by path, so check a rule's paths for a Rev5 offering. Read each rule's class text with `R rule <ID>`: a class entry replaces the common field it supplies (`rules/AGENTS.md:28`). Do not answer from the removed FRC-CLA lists or the `reference/20x/a/` pages, which predate CR26.v33. |
| P23 | What does FedRAMP require for control X in our class (for example identity, authenticator or federation assurance levels)? | `reference/controls/<family>.md` (IA-05 at `reference/controls/identification-and-authentication.md:419`); `rules/AGENTS.md:30` | `R control <ID> --class <B-D>` | Only the guidance and parameter values filed under that control or enhancement, for that class, and only the part that bears on that control. Do not carry them to a related control, another enhancement or class, or a KSI whose mapping lists the control. IA-05's sentence on "IAL, AAL, FAL level" is IA-05 guidance only and sets the level for authenticators. IA-02, IA-02(01) and IA-02(02) ask for phishing-resistant MFA with no level. IA-02(06) part (b), IA-08(02) and IA-12 (Identity Proofing) have no FedRAMP values. The corpus does not settle how the IAL and FAL parts apply inside IA-05 (known-gaps S25). |

**Notes to the provider table**

- **P8, significant-change clocks:**
  - routine recurring: SHOULD NOT notify
  - adaptive: within 10 business days after finishing the change
  - transformative: 30 business days before starting (initial plans), 10 business days before (final plans), 5 business days after finishing, 5 business days after verification
  - class change: needs a new assessment
  - emergency: may go ahead (MAY), then MUST notify, supply the materials retroactively and complete an assessment afterwards (SCN-CSO-EMG)
- **P9, remediation timeframes:** PAIN-5, likely exploitable and internet-reachable: B 4 days, C 2 days, D 12 hours. Since CR26.v33 Class A has no table, only "within appropriate timeframes" (VDR-TFR-PVR).
- **P10, incident-report clocks:**
  - Initial report at PAIN N3–N5: A 6 h (SHOULD), B 6 h, C 1 h, D 0.25 h.
  - Final report (MUST, all classes, IEC-CSO-FIR): A and B 3 business days at every PAIN level; C 6 h (N3–N5) or 1 business day (N1–N2); D 3 h (N3–N5), 6 h (N2), 24 h (N1).

### Agencies

| # | Question | Open | Run | Answer shape |
|---|---|---|---|---|
| A1 | Does our use of service X require FedRAMP? | `scope.md:72-490`; `authority/m-24-15/scope.md` | `R rule MKT-FRP-SOF` | The agency decides. Apply the four indicators, then match the closest in-scope or out-of-scope example. |
| A2 | Do we still issue an ATO if the service is FedRAMP Certified? | `agencies/use/index.md:13-43`; `agencies/use/initial/index.md:13-82` | `R rule AGU-USE-ABU AGU-AGC-NAA` | Yes: the ATO covers the agency system that uses the service, not the service itself (`agencies/use/index.md:19-21`). Afterwards, send FedRAMP the ATO letter (MUST). |
| A3 | How do Classes relate to Low, Moderate and High? | `agencies/use/classes.md:22-59` | `R define "Certification Class"`; `R define "impact level"` | A two-concept table: classes measure assurance; security categories describe the agency system. There is no one-to-one mapping. Give the presumption-of-adequacy row for each class. |
| A4 | Can we authorize a Class A service? | `agencies/use/initial/index.md:62-66`; `agencies/rules/agency-use.md:450` | `R rule AGU-USE-CLA` | Agencies SHOULD NOT authorize it for more than 12 months unless the provider is actively seeking Class B, C or D. |
| A5 | Can we demand extra documents, or insist on Rev5? | `agencies/rules/agency-use.md:107-180` | `R rule AGU-AGC-NAR AGU-AGC-NAI AGU-AGC-TPP` | MUST NOT, unless the agency head or a delegate finds a demonstrable need and notifies FedRAMP. Clarifying questions are allowed. |
| A6 | Should we sponsor a Rev5 Agency Certification? | `agencies/sponsoring/index.md:12-58`; `agencies/sponsoring/ongoing.md:14-18` | `R rule FRC-APS-ATO AGU-SPN-MRC` | Usually not for new efforts: finish only if already far along, before the 2027-06-11 cutoff. Sponsor duties end at certification. |
| A7 | What must we do while using the service? | `agencies/use/ongoing/index.md:11-61`; `agencies/rules/collaborative-continuous-monitoring.md:36-84` | `R party Agencies` | Reviewing each Ongoing Certification Report is MUST under CCM-AGM-ROR (subset lists B–D) but SHOULD under AGU-USE-ROR (all classes); see gap G19. Reviewing vulnerability reports is SHOULD (VER-AGM-RVR). Notifying FedRAMP of monitoring concerns is MUST (AGU-USE-NFC). |
| A8 | Do we copy provider vulnerabilities into our POA&M? | `agencies/use/ongoing/poams.md:11-51`; `agencies/rules/vulnerability-evaluation-and-reporting.md:63` | `R rule VER-AGM-MAP` | No. Agency POA&Ms cover agency-owned actions and risk acceptance only. VER-AGM-MAP is SHOULD, "when relevant". |
| A9 | How do we get access to a package? | `agencies/use/packages/index.md:13-41`; `agencies/use/packages/20x.md`; `agencies/use/packages/rev5.md` | `R rule CDS-UTC-AGA CDS-TRC-NAA` | The Marketplace listing shows the access method: a trust center, a contact, or the USDA Connect request form (`agencies/use/packages/index.md:21`). Providers SHOULD supply access on request (CDS-UTC-AGA, all classes). A provider may deny access (`agencies/use/packages/index.md:27`). Since CR26.v33 it no longer notifies FedRAMP of a denial, because CDS-UTC-AAD was removed (`rules/CHANGELOG.yml:23`). A trust center SHOULD NOT require agency representatives to accept an agreement on behalf of their agency (CDS-TRC-NAA, Classes B–D). |
| A10 | A provider is not meeting FedRAMP requirements. What do we do? | `agencies/support/concerns.md:11-25` | `R rule AGU-USE-NFC AGU-USE-NPC` | Escalate in this order: the provider, then the contracting officer, then info@fedramp.gov (`agencies/support/concerns.md:17-21`). FedRAMP cannot help with agency-specific requirements. Separately, notifying FedRAMP of concerns likely to lead to ATO rescission is MUST, via the form (AGU-USE-NFC), and notifying the provider is SHOULD (AGU-USE-NPC). |
| A11 | How are CISA directives handled for cloud services? | `agencies/support/cisa-directives.md:11-29` | none | FedRAMP collects responses for certified services. Agencies SHOULD NOT contact those providers directly about the directive. Agencies chase non-certified services themselves. |

### Assessors

| # | Question | Open | Run | Answer shape |
|---|---|---|---|---|
| S1 | What keeps our FedRAMP Recognition? | `assessors/rules/fedramp-recognition.md:29-328` | `R family REC` | A checklist:<br>• A2LA accreditation (REC-IAS-ACC)<br>• at least 2 Class B/C/D assessments every 2 years (REC-IAS-ADA)<br>• foreign-interest reports<br>• performance standards |
| S2 | Can we advise and assess the same offering? | `assessors/rules/fedramp-recognition.md:305`; `advisors/index.md:22-26` | `R rule REC-IAS-SEP IVV-IAS-SHA IVV-CSO-RAA` | Not within 2 years of advising it (MUST NOT), unless FedRAMP publishes a specific exception for a limited pilot or scoped process (REC-IAS-SEP). Advice during an assessment is MAY, unless it is likely to compromise objectivity (IVV-IAS-SHA, IVV-CSO-RAA; subsets list B–D). |
| S3 | Do we still write a SAP and SAR, and recommend certification? | `assessors/updating/changes.md:37-59`; `assessors/fedramp-assessments/index.md:50-52`; `assessors/fedramp-assessments/rev5.md:34-64` | `R family IVV` | Split by path. Program: no SAP or SAR, and no overall recommendation. Legacy agency-sponsored: the agency may require both, and the modern assessment is still required. |
| S4 | What must a 20x assessment examine? | `assessors/fedramp-assessments/20x.md:11-57` | `R rule IVV-CSX-AIA IVV-IAS-VIM IVV-IAS-VEF IVV-IAS-SUM`; `R ksi` | Test both the security capability and the measurement pipeline behind each KSI. Every KSI is in scope yearly for Classes B–D. |
| S5 | What must a Rev5 annual assessment cover? | `reference/independent-verification-and-validation.md:464-829` | `R rule IVV-CSF-AIA IVV-CSF-MCA IVV-CSF-ACF IVV-CSF-PCA` | Per class: the listed controls every year, plus all applicable controls at least once every 3 years. |
| S6 | Can we submit the application for our client? | `providers/20x/rules/fedramp-certification.md:483-505` | `R rule FRC-APP-NTP` | No. MUST NOT, and the rule names assessors explicitly. |
| S7 | How do we get listed? | `assessors/rules/marketplace-listing.md:29-100` | `R rule MKT-IAS-OFR MKT-IAS-WEB MKT-IAS-LRQ` | Recognition, a website in human-readable and JSON form, and the assessor listing form, which has been separate from the advisor form since 2026-10-05. |
| S8 | Can we enforce a requirement that is not written down? | `assessors/updating/changes.md:75-77`; `rules.md:179-198` | none | No. There are "no more ghost rules". |
| S9 | Must every rule be assessed? | `assessors/updating/changes.md:71-73`; `assessors/fedramp-assessments/index.md:32-38` | `R rule <ID>` (the rule's own artifacts) | Yes. Each applicable rule is verified and validated in every assessment. CR26.v33 removed the shared default artifact list; a rule that needs artifacts lists its own (`rules/CHANGELOG.yml:35`). |

### Advisors and consultants

| # | Question | Open | Run | Answer shape |
|---|---|---|---|---|
| V1 | What must an advisor's website publish? | `advisors/rules/marketplace-listing.md:37-61` | `R rule MKT-CAS-WEB` | Required, in consistent human- and machine-readable form:<br>• a service description<br>• contact information<br>• the types of services offered<br><br>Customer attestations are optional. Artifacts: the two URLs. Schema: the advisor-information JSON schema (gap G13). |
| V2 | What happens if we miss a FedRAMP email? | `advisors/rules/marketplace-listing.md:86-107` | `R rule MKT-CAS-RFR` | Reply within 5 business days. If not, FedRAMP sends a follow-up. After another 5 business days without a reply, the listing is removed, and the advisor is ineligible for at least 6 months "unless there are extenuating circumstances" (MKT-CAS-RFR corrective actions). |
| V3 | What is the full rule set for a listed advisor? | `advisors/index.md:15-41`; `marketplace.md:57`; `definitions.md:77-91` | `R party Advisors`; `R define Advisor` | Three MUST rules (MKT-CAS-*). FRD-ADV adds the boundaries: help the provider without replacing its responsibility or the assessor's independence. |
| V4 | Can we say FedRAMP approved or certified us? | `responsibilities/advisors.md:15-23`; `providers/start/advisor.md:25-27` | none | No. FedRAMP does not review, endorse or recognize advisors, and presenting a listing as a badge is a "red flag". |
| V5 | Can we write the artifacts or run ongoing work for a client? | `providers/start/advisor.md:46-48` | `R rule FRC-CSO-MRA FRC-APP-NTP IVV-CSO-SEI IVV-CSO-SEE` | Helping prepare is fine (FRC-APP-NTP note). Claiming to produce artifacts and meet ongoing requirements on the client's behalf is misrepresentation. The provider stays accountable. |
| V6 | Can we contact FedRAMP or apply on a client's behalf? | `support.md:142-146`; `support.md:187-203` | `R rule FRC-APP-NTP` | You cannot apply for the client. FedRAMP tells intermediaries to have the provider contact it directly. It will not meet with companies or give advice. |
| V7 | Can we also be the client's assessor? | `advisors/index.md:22-26`; `assessors/rules/fedramp-recognition.md:305` | `R rule REC-IAS-SEP` | Only if you are a Recognized assessor, and not for 2 years after advising that offering. State which role you are acting in at all times. |
| V8 | How do we run a rule-by-rule gap assessment? | `providers/implement/rules.md:29-71`; `rules.md:105-151` | `R profile <20x\|rev5> <A-D>`; `R rule <ID>` | For each rule: force, applicability, how it is addressed, verification, validation, and artifacts (`R rule <ID>` shows the rule's own; CR26.v33 removed the shared default list, `rules/CHANGELOG.yml:35`). SHOULD and SHOULD NOT rules MUST be addressed with an explained decision; MAY rules SHOULD be (`rules.md:134`, `rules.md:143`, `rules.md:151`). |
| V9 | What marks an advisor as out of date? | `providers/start/advisor.md:75-85` | none | Selling a "FedRAMP Authorization", or using Low, Moderate and High as FedRAMP terms, is an "immediate warning". |

### Sales and business development

| # | Question | Open | Run | Answer shape |
|---|---|---|---|---|
| B1 | How do we explain FedRAMP to a SaaS prospect in two minutes? | `providers/index.md:15-30`; `providers/start/index.md:26-37` | `R define "Certification Profile"` | Profile = type + path + class. For cloud-native SaaS, start at 20x Class A. Call it a security framework, not paperwork. |
| B2 | The prospect has only a SOC 2 Type I. Can they start Class A? | `providers/20x/rules/fedramp-certification.md:184-228` | `R rule FRC-CLA-ASF FRC-CLA-EAM` | Not on that basis. The list names SOC 2 Type II. Say what to gather once the Type II is complete. |
| B3 | The prospect has GovRAMP, or FedRAMP Ready. | `providers/20x/rules/fedramp-certification.md:184-228`; `providers/start/path.md:73-97` | `R rule FRC-CLA-ASF FRC-CLA-EAM FRC-CSF-RDY` | Both qualify for Class A: GovRAMP at any impact level, FedRAMP Rev5 including Ready. Give the material list for each. |
| B4 | A defense contractor wants "FedRAMP equivalency" for CMMC. | `providers/index.md:25-30` | `R rule MKT-IIP-AGU` | FedRAMP does not provide equivalency. A use case that exists only for CMMC is out of scope. Refer the question to the Department of War. |
| B5 | How long until the prospect is certified? | `providers/implement/index.md:27-33`; `providers/implement/get-certified.md:47-52` | none | FedRAMP aims to review in 30 days, with no SLA. The implementation time "varies wildly"; list the factors. Give no promised date. |
| B6 | Which pipelines are open right now? | `timeline.md:19-28`; `providers/start/path.md:37-59` | `bash ~/.claude/skills/fedramp-specialist/scripts/sync.sh --force` | A dated table as of today, taken from the freshly synced timeline. |
| B7 | Does a Marketplace-listed advisor mean "FedRAMP approved"? | `responsibilities/advisors.md:15-23` | none | No, and saying so is a red flag. |
| B8 | Will FedRAMP help the prospect directly? | `support.md:17-33`; `providers/implement/work.md:30-32` | none | Only through public documentation and forums. FedRAMP points to advisory services. |

### Internal team

| # | Question | Open | Run | Answer shape |
|---|---|---|---|---|
| T1 | What changed in the latest release? | `rules/CHANGELOG.yml:1-45` (CR26.v33); `changelog.md:19-34` (2026.11.02.01, the markdown's last entry) | `R changed --since 2026-11-03`; `bash ~/.claude/skills/fedramp-specialist/scripts/sync.sh --status` | List the release items by rule ID. For CR26.v33 the tool returns 62 records, 41 of them KSI force records. It cannot show a removed rule (FRC-CLA-MFR, -RFR, -OFR, -IVV and CDS-UTC-AAD in CR26.v33; FRC-CSX-MOT, 2026-10-08) or a subset or metadata change, so read the changelog as well and diff the JSON when it matters (gap G14). Some CR26.v33 changelog items were already in release 2026.11.02.01, such as issue #47 (`rules/CHANGELOG.yml:25`; `changelog.md:30-32`). |
| T2 | Is our snapshot current? | `_sources.json`; `sources.md:18-25` | `bash ~/.claude/skills/fedramp-specialist/scripts/sync.sh --status`; `R info` | Report the snapshot age, both commits, whether the markdown and JSON are in sync, and the rules version. |
| T3 | What does a force word oblige exactly? | `rules.md:105-151`; `definitions.md:845-934`; `definitions.md:1264-1302` | `R define MUST`; `R define SHOULD` | Quote the FRD definition. SHOULD and SHOULD NOT: parties MUST explain their decision in security documentation. MAY: parties SHOULD explain it (`rules.md:134`, `rules.md:143`, `rules.md:151`). |
| T4 | Which rules bind a listed advisor? | `advisors/rules/marketplace-listing.md` | `R party Advisors --full` | The three MKT-CAS rules, with their corrective actions. |
| T5 | Which date applies: obtain, maintain, or grace? | `providers/updating/deadlines/index.md:35-57` | `R dates`; `R dates --family <X>` | Define the terms, then give the family's dates for the track. Some grace periods end "until next assessment". |
| T6 | Where does a rule render, so we can cite it? | `references/file-index.md` | `R rule <ID>` | Cite the `rendered at:` path and line. The rendered text is release 2026.11.02.01: for a rule CR26.v33 changed, cite the rule ID. Rules new in CR26.v33 (FRC-CLA-KSI, CDS-TRC-NAA, CDS-TRC-NDA) have no rendered page. |
| T7 | Is a rule family final? | `rules/AGENTS.md:27` | `R family AGU` | Check the family status. AGU is "placeholder" (gap G10). |
| T8 | What is the legal basis for a requirement? | `authority/law/index.md:11-40`; `authority/law/agencies.md:17-50`; `authority/m-24-15/index.md:11-40` | none | Cite the statute section, then the M-24-15 section. Label anything from `authority/rescinded-2011-fedramp-memo.md` as historical. |
| T9 | What does a three-letter code in a rule ID stand for? | `trigrams.md:18-74` | `R family <RULESET>`; `R ksi KSI-<THEME>` | Look the code up on the trigrams page, added 2026-10-08: it names every ruleset, ruleset subset and KSI theme. The last part of an ID is the rule's own name and is not listed (`changelog.md:48`). |

## Pitfalls: pre-2026 assumptions the corpus corrects

| Old assumption | What the corpus says now | Citation |
|---|---|---|
| "Get a FedRAMP authorization / ATO." | The program term is FedRAMP Certification, and a certified offering is "FedRAMP Certified", which meets the legal requirement to be FedRAMP authorized. FedRAMP does not issue government-wide ATOs. | `providers/updating/changes.md:22`, `providers/updating/changes.md:31`; FRD-FCT `definitions.md:481-489`; `responsibilities/fedramp.md:26` |
| FedRAMP has Low, Moderate and High baselines, or impact levels. | Certification Classes A–D describe assurance, not security. They do not map one-to-one to impact levels. An impact level is a Security Category of the agency system. Advisors who use L/M/H as FedRAMP terms are a red flag. | `providers/updating/changes.md:32`; `providers/start/class.md:66-104`; `agencies/use/classes.md:22-48`; FRD-SCT `definitions.md:1243`; `providers/start/advisor.md:85` |
| Pursue a JAB P-ATO. | JAB appears only in an M-24-15 footnote and in the rescinded 2011 memo. That footnote says existing JAB P-ATOs "will be re-designated" by the FedRAMP PMO; the corpus does not say what they became. The 2026 paths are Program and Agency. | `authority/m-24-15/process.md:271-277`; `authority/rescinded-2011-fedramp-memo.md:14-21`; `providers/start/path.md:21-24`; FRD-CPH `definitions.md:288` |
| Hire a 3PAO. | The term is independent assessment service. The assessor must be FedRAMP Recognized, which requires A2LA accreditation. FedRAMP is the final assessor. | `assessors/index.md:17-23`; `assessors/updating/index.md:20-37`; `definitions.md:192-196`; REC-IAS-ACC; REC-FRP-RAO |
| FedRAMP Ready is a status worth pursuing. | Ready went legacy on 2026-07-28. Holders must convert by the later of their annual assessment expiry or 2026-11-17, and the status is removed entirely on 2027-12-31. FedRAMP points to 20x Class A instead. | `timeline.md:23`; FRC-CSF-RDY `providers/rev5/rules/fedramp-certification.md:1487`; `changelog.md:201` |
| Write an SSP with appendices. | The package is a Certification Package Overview plus a Security Decision Record, a record of decisions rather than plans. | `providers/updating/changes.md:33`; CPO-CSO-OVR (note); FRD-SDR `definitions.md:1260` |
| Continuous monitoring means monthly scans. | The provider side is now "Ongoing Certification", and its requirements go well beyond scanning. "Continuous monitoring" now refers to Collaborative Continuous Monitoring with agencies. | `providers/updating/changes.md:34`; `providers/updating/changes.md:66-69` |
| Providers keep POA&Ms. | For Rev5, POA&Ms "have been eliminated entirely and replaced with a list of Accepted Weaknesses"; the rules call these accepted vulnerabilities. Agencies keep POA&Ms only for agency-owned actions and should not copy every provider vulnerability into them. | `providers/updating/changes.md:67-69`; FRD-ACV; VER-RPT-AVI; `agencies/use/ongoing/poams.md:13`, `agencies/use/ongoing/poams.md:35`, `agencies/use/ongoing/poams.md:51`; VER-AGM-MAP (SHOULD) |
| You need an agency sponsor. | 20x is Program-only, with no sponsor. Sponsorship is the legacy Rev5 path and closes to new applications on 2027-06-11. | `providers/start/type.md:28-35`; `providers/start/path.md:23-33`; `agencies/sponsoring/index.md:14-20` |
| The sponsor accepts risk for everyone and oversees ConMon. | The sponsor accepts risk only for its own use, and its duties end at certification. | `agencies/sponsoring/index.md:30-38`; `agencies/sponsoring/ongoing.md:14-18` |
| The agency ATOs the cloud service. | The agency ATOs its own system that uses the service, and never issues a standalone ATO for the offering. | `agencies/use/index.md:19-21`; AGU-USE-ABU |
| The 3PAO submits the package and recommends authorization. | Providers MUST NOT use any third party, assessors included, to apply. Program-path assessors no longer make overall recommendations. | FRC-APP-NTP (note: FedRAMP "previously allowed" it); `assessors/updating/changes.md:50-56` |
| A SAP and SAR are always required. | They are not required for Program Certification. A legacy agency-sponsored assessment may still need them. | `assessors/fedramp-assessments/index.md:52`; `assessors/updating/changes.md:49`; `assessors/fedramp-assessments/rev5.md:36-48` |
| Use the FedRAMP Word and Excel templates. | FedRAMP no longer provides templates, only minimal JSON schemas and required information. | `providers/rev5/index.md:55-58`; `assessors/updating/changes.md:66-69`; `providers/updating/changes.md:56-59`; FRC-CSO-JSN |
| All federal data needs FIPS 140 encryption. | "FIPS-140 encryption is only expected to protect sensitive data", and providers document their use of it. Using validated modules to protect federal customer data is MUST only for Class D (C SHOULD, A and B MAY). | `providers/updating/changes.md:63-65`; CMU-CSO-UVM |
| Many parameters are FedRAMP-defined, so pick the maximum. | Most FedRAMP-defined organizational parameters were removed. Providers set their own. | `providers/updating/changes.md:60-62`; FRC-CSF-ACP |
| PMO review takes a year. | The internal goal is a decision within 30 days. There is no SLA, and the clock stops while FedRAMP waits on the provider. | `providers/implement/get-certified.md:47-52`, `providers/implement/get-certified.md:72-78` |
| FedRAMP will meet with us, advise us, or grant exceptions. | FedRAMP declines meetings, advice, mediation, prioritization and exemptions. | `support.md:187-203`; `providers/implement/get-certified.md:80-90` |
| Reviewers expect one specific implementation, so play it safe. | "It's not a trap": FedRAMP expects innovative implementations, and assessors must not enforce unwritten "ghost rules". | `rules.md:179-198`; `providers/implement/rules.md:25-27`; `assessors/updating/changes.md:75-77` |
| FedRAMP can give CMMC "equivalency". | FedRAMP does not provide equivalency. Services used only for CMMC are out of scope. | `providers/index.md:25-30`; MKT-IIP-AGU (note) |
| fedramp.gov/docs and blogs state the current rules. | Agents must not use them as authority. The HTML site is for humans; agents use the source data. | `AGENTS.md:27`; `sources.md:14-20`; `support.md:49-53` |
| Rev5 is the long-term path. | Rev5 is legacy. No new Rev5 certifications are accepted after 2027-06-11. Existing ones stay active until at least 2028-12-31. | `providers/updating/changes.md:36-42`; `providers/rev5/index.md:14`; `providers/start/type.md:52-54` |
| The rules are "FedRAMP Security Inbox" requirements. | The ruleset was renamed Addressing FedRAMP Communication (AFC), and "Response" became "Communication" in the incident rules. | `responsibilities/rules.md:22`; `changelog.md:155` |
| The 2011 OMB memo governs FedRAMP. | It was rescinded on 2024-07-25 by M-24-15, and "No aspect of this memo is applicable". | `authority/rescinded-2011-fedramp-memo.md:14-21`; `authority/m-24-15/index.md:13-17` |
| Class A means FRC-CLA-MFR's mandatory list, plus the recommended and optional lists. | CR26.v33 removed FRC-CLA-MFR, -RFR, -OFR and -IVV. Class A responsibilities now sit in each rule, and FedRAMP publishes a 20x Class A provider profile. The rendered pages still show the old lists. | `rules/CHANGELOG.yml:7`; `rules/CHANGELOG.yml:39`; `R profile 20x A` |
| Class D needs level 3 of IAL, AAL and FAL across the IA family: for IA-02 multi-factor authentication, IA-08 external authenticators and IA-12 identity proofing. | FedRAMP files guidance and parameter values per control or enhancement and per class. Each applies only there, and only in the part that bears on that control. The level 3 sentence is IA-05's (Authenticator Management) and sets level 3 for authenticators. IA-02, IA-02(01) and IA-02(02) ask for phishing-resistant MFA with no level. IA-02(06) part (b), IA-08(02) and IA-12 have no FedRAMP value, and the provider assigns any parameter FedRAMP leaves open. | `rules/AGENTS.md:30`; `reference/controls/identification-and-authentication.md:452`, `:59`, `:81`, `:103`, `:140`, `:149-150`, `:814`, `:933`; FRC-CSF-ACP; `R control <ID> --class D` |

## Freshness: when to re-sync and which upstream to trust

**Snapshot in this skill, as of 2026-12-18.** Check it with `bash ~/.claude/skills/fedramp-specialist/scripts/sync.sh --status` and `R info`.

| Item | Value |
|---|---|
| Rules version | CR26.v33 (`info.version` "33"), last updated 2026-12-03 (243 rules, 81 definitions, 46 KSIs, 409 Rev5 control entries; six provider profiles). The release name is `info.meta.baseline` + ".v" + `info.version` (`rules/AGENTS.md:5`). |
| Markdown build | 2026-11-03T00:38:35Z, from `fedramp/2026@00e49a54` and `fedramp/rules@64fa7695` (`_sources.json`) |
| Rules checkout | `43e916b` (2026-12-03). `_sources.json` pins `64fa769`, release 2026.11.02.01, so the markdown predates CR26.v33: prefer the JSON for rule text. |
| Last sync | 2026-12-17. `sync.sh` pulls when the snapshot is more than 7 days old (`FEDRAMP_MAX_AGE_DAYS`), or always with `--force`. |

**Upstream repositories.**

| Repo | Local copy | Authoritative for | Pulled by `sync.sh` |
|---|---|---|---|
| FedRAMP/rules | `corpus/rules/` | Structured rules: IDs, statements, force, affected parties, class variants, effective dates, definitions (FRD), KSIs, control guidance (CTL), and the dataset schema. It is "the source of truth for structured FedRAMP rules" (`sources.md:24`; `rules/AGENTS.md:5`; `rules.md:32-35`). | Yes |
| FedRAMP/2026-markdown | `corpus/2026-markdown/` | "The source of truth for unstructured FedRAMP documentation": the hand-written narrative plus generated rule pages (`sources.md:25`; `AGENTS.md:14-21`). | Yes |
| FedRAMP/2026 | Not cloned; its commit is recorded as `site` in `_sources.json` | The hand-written narrative and the site project behind the markdown (`AGENTS.md:7`, `AGENTS.md:17`; `rules/AGENTS.md:36`). The markdown repo mirrors it. | No (it arrives through 2026-markdown) |

**What `_sources.json` tells you.** It gives the exact `fedramp/2026` and `fedramp/rules` commits the markdown was built from, plus `generated_at` (`AGENTS.md:12`, `AGENTS.md:19`).
- If `sync.sh` reports that the rules checkout differs from that pinned SHA, the JSON is newer than the rendered pages. Prefer the JSON for rule text and say so; the narrative may lag. This has been the case since CR26.v33.
- `AGENTS.md:46-50` says to use the JSON on `main` unless `_sources.json` points to a specific commit.

**Prefer the JSON when** the answer needs any of the following (`AGENTS.md:39-44`):
- exact rule text, force, affected party or class variants
- effective, obtain, maintain or grace dates, and timeframe metadata
- filtering across many rules
- version comparison

Also:
- When implementing, rely on the machine-readable rules, not the website (`rules.md:32-35`).
- Validate the JSON against its schema before automated analysis (`rules/AGENTS.md:7`).
- Record the release name, `info.last_updated` and the commit (`rules/AGENTS.md:5`). Check the family status (`stable`, `placeholder` or `empty`; `rules/schemas/fedramp-consolidated-rules.schema.json:277`) and its effective metadata, and tell required, optional and future adoption apart (`rules/AGENTS.md:27`).

**Prefer the markdown when** the answer needs any of the following (`AGENTS.md:31-37`, `AGENTS.md:58`):
- narrative, rationale or audience guidance
- quotable explanations
- how a rule is presented to a given party

The JSON "does not contain all of the narrative guidance".

**Rules for both sources.**
- Never treat something missing from one as absent from the other (`AGENTS.md:118-119`).
- State whether you checked the JSON as well as the markdown (`AGENTS.md:128`).
- Community discussions and help.fedramp.gov "provide support and context"; check their revision and date against the dataset (`rules/README.md:141`). Label them, and keep the 2026 sources authoritative (`AGENTS.md:29`).

**Run `sync.sh --force` first for these question types:**

| Question type | Why it goes stale | Also check |
|---|---|---|
| Deadlines, grace periods, "by when" | Dates move between releases. For example, the Rev5 CPO grace date moved from Jan 1 to Jul 1, 2027 (`changelog.md:112`). | `R dates`; `providers/updating/deadlines/*.md` |
| "Is pipeline X open?" / "Can we apply for 20x Class D?" | Pipelines open and close on dated milestones, and 20x Class D is "Coming In 2027" (`timeline.md:21-28`; `providers/start/path.md:44`). | `timeline.md` |
| "What changed?" / "Is this still current?" | Eleven releases appeared between 2026-06-25 and 2026-11-02, and FedRAMP plans one a month from now on (`changelog.md:19-179`). CR26.v33 followed on 2026-12-03 (`rules/CHANGELOG.yml:2-3`). | `changelog.md`; `rules/CHANGELOG.yml`; `R changed --since <date>` |
| Class A rule set (before CR26.v33, the mandatory and recommended lists) | The mandatory list (FRC-CLA-MFR) was edited on 2026-07-01, 2026-07-14 and 2026-10-31, and the recommended list (FRC-CLA-RFR) on 2026-10-31 (`changelog.md:26-27`, `changelog.md:135`, `changelog.md:170`, `changelog.md:172`). CR26.v33 removed both; Class A content now changes with each rule's class entries and flags (`rules/CHANGELOG.yml:7`, `rules/CHANGELOG.yml:33`). | `R profile 20x A`; `R rule <ID>` (history) |
| Applicability of a rule or subset to a class | Subset classes were narrowed on 2026-09-13 (`changelog.md:113-114`). CR26.v33 widened 13 subsets to Classes A–D and let a rule include or exclude a class itself (`rules/CHANGELOG.yml:33`). | `R rule <ID>` ("applies to" and "classes:"); `R profile` |
| Agency rules (AGU) | The family status is "placeholder". | `R family AGU` |
| VDR/VER, KEV and CISA-driven items | The JSON `current_status` reads "Mandated by CISA BOD 26-04" (the family status is `stable`), and those rules took effect on 2026-12-07, with grace to 2027-03-07. | `R family VDR`; `agencies/support/cisa-directives.md:23-29` |
| Form URLs, contact addresses, support channels | URLs were fixed on 2026-09-13 (`changelog.md:108-109`), and FedRAMP plans to stop supporting private entities through info@fedramp.gov (`support.md:166-173`). | `R rule <ID>` (notification targets) |
| Schema names and versions | Schema files were renamed on 2026-07-01 (`changelog.md:164-166`). | The rule's `schema:` line |
| Anything a client will act on this week | The rules expire by 2028-12-31, and the program updates yearly (`providers/updating/deadlines/index.md:62-66`; `providers/updating/index.md:53-57`). | State the version you used. |

**After a sync that pulled changes:**
1. Run `R changed --since <previous sync date>`.
2. Read the new entries in `changelog.md` and `rules/CHANGELOG.yml`; the markdown can lag the rules, as it does for CR26.v33. They include subset, info-level and metadata changes that per-rule history omits.
3. Re-check any guide in `references/` that quotes a changed rule.
4. If the network is unavailable, answer from the snapshot and state the release name `R info` prints (CR26.v33 on 2026-12-18).

## Known gaps and internal inconsistencies

- **G1: a rule ID that does not exist.** `providers/implement/get-certified.md:38` cites "IFP-APP-AFC", which is not in the rules JSON. The rule is FRC-APP-AFC.
- **G2: Class A and assessors.** `providers/start/advisor.md:21` says "All cloud service providers work with an independent assessor", and `responsibilities/providers.md:26` and `providers/implement/index.md:24` list partnering with one as a step or responsibility. Since CR26.v33 the rules expect none for Class A. FRC-CLA-IVV, which made one optional, is gone; FRC-APP-FIA and IVV-CSO-FIA do not apply; and IVV-CSX-AIA says a separate FedRAMP independent assessment is not necessary (`rules/CHANGELOG.yml:11`). `providers/implement/index.md:52` says Class A can skip it.
- **G3: the listing deadline differs.**
  - Narrative (`providers/implement/marketplace/index.md:43-45`): "beginning an assessment ... of some kind within 2 years".
  - Rule (MKT-IIP-DLA, reworded in CR26.v33): providers MUST advance from the Initial Implementation Phase within 2 years of initial listing, by applying for a FedRAMP Certification or scheduling an Initial FedRAMP Assessment. Its note says implementation only requires an acknowledgement of the limit (`rules/CHANGELOG.yml:19`). Before CR26.v33 it required an assessment for Class B, C or D "scheduled" within 2 years.
  - Its corrective action still delists a provider that fails to schedule an assessment for Class B, C or D within 2 years, while the statement names no class. So the corpus still does not say whether a Class A-certified provider can lose its listing under it.
- **G4 (resolved in CR26.v33): subset classes versus Class A variants.** Until CR26.v33, subsets such as IEC-CSO, VDR-TFR, IVV-CSO and CCM-QTR listed Classes B–D while rules in them carried their own Class A statement (full list in `known-gaps.md` A1), and FRC-CLA-MFR pulled other B–D rules into Class A; `R search --class A` missed 12 of the 17 rules on that list. Now a rule's classes are its subset's, plus or minus its own `applicable` flag (`rules/AGENTS.md:26`). CR26.v33 widened 13 subsets to Classes A–D, set a Class A flag on 23 rules and removed the FRC-CLA lists (`rules/CHANGELOG.yml:7`). `R search . --class A --brief` returns 122 rules, among them CCM-OCR-AVL, VDR-CSO-DET and IEC-CSO-EFR, and flags the nine that add Class A themselves (checked against rules CR26.v33). The SCN subsets still list B–D and no SCN rule adds Class A, so SCN does not apply to Class A.
- **G5 (resolved 2026-10-31): a removed Class A item was still recommended.** FRC-CLA-RFR listed CPO-CSF-CPM (Rev5) for Class A after `changelog.md:113` and `changelog.md:134` had removed its Class A variant and narrowed it to Classes B–D. Release 2026.11.02.01 took it off the list (`changelog.md:27`). CR26.v33 then removed FRC-CLA-RFR itself (`rules/CHANGELOG.yml:7`).
- **G6 (resolved in CR26.v33): class-change notes versus scope.** Until CR26.v33 the FRC-CCL rules' notes described moves to and from Class A while their subset listed Classes B–D (`changelog.md:114`) on the Rev5 Agency path only. The subset now covers both types, both paths and Classes A–D (`rules/CHANGELOG.yml:17`): FRC-CCL-UCC covers an upgrade from Class A, and FRC-CCL-DCC and FRC-CCL-DNP exclude Class A (`rules/CHANGELOG.yml:18`). SCN-CSO-EVA (Classes B–D) still says a class change needs a new assessment. The rendered pages show the old scope.
- **G7: FedRAMP Ready dates conflict.** FRC-CSF-RDY takes effect (obtain and maintain) on 2027-01-01, yet sets a conversion deadline of 2026-11-17. `timeline.md:23` separately ends Ready submissions on 2026-07-28.
- **G8: Class A suitability is described differently.**
  - Provider page (`providers/start/class.md:101`): "most non-sensitive use cases and some Low, Moderate, or High".
  - Agency page (`agencies/use/classes.md:56`): "pilots ... or extremely low or negligible risk".
- **G9: SAR expectations conflict.** SCN-TRF-NAV asks for a "copy of the security assessment report (if applicable)", while Program Certification has no separate SAR (`assessors/fedramp-assessments/index.md:52`; `assessors/updating/changes.md:49`).
- **G10: agency rules are not final.** The AGU family is "required" from 2026-07-04, but its JSON status is "placeholder". Agency rules may still change.
- **G11: a rule note uses the wrong law name.** A MAS-CSO-IIR note says "FedRAMP Certification Act" (`reference/minimum-assessment-scope.md:71`). The law is the FedRAMP Authorization Act (`authority/law/index.md:31`). Until the 2026.11.02.01 rules, FRD-FCT and FRD-FCR cited a "FedRAMP Certification Act (44 USC § 3608)" and linked to `fedramp.gov/docs`, which `AGENTS.md:27` rules out as authority; those reference fields are gone, and no `fedramp.gov/docs` link remains in the rules JSON.
- **G12: referenced notices are not in the corpus.**
  - `support.md:46` says "If it is not written down in these rules or on fedramp.gov then it is not real", and `support.md:93-95` places the latest updates on FedRAMP.gov.
  - Public notices the corpus relies on are not bundled: NTC-0008 (`providers/start/path.md:75`), NTC-0014 and NTC-0006 (`agencies/support/cisa-directives.md:27-29`), as well as RFCs and the fedramp.gov changelog.
  - The legacy Rev5 playbook lives at fedramp.gov/legacy (`agencies/sponsoring/initial.md:26`; `assessors/fedramp-assessments/rev5.md:42`).
  - **Now bundled as a labelled secondary tier:** every public notice (`corpus/secondary/notices/`), the CISA and OMB documents the corpus links (`corpus/secondary/directives/`), and the legacy playbook pages (`corpus/legacy/`, historical). See `secondary-index.md` and the SKILL.md section "When the corpus points outside itself". The RFCs, blog and fedramp.gov changelog are still not bundled.
- **G13: the JSON schemas live outside both repositories.** The ten schemas the rules reference (plus the common-definitions schema they `$ref`) are published on fedramp.gov, not in the snapshot. The skill now fetches them into `corpus/schemas/` on every sync, with URL, sha256 and citing rules in `MANIFEST.json`; see `known-gaps.md` S23 on versioning.
- **G14: per-rule history is incomplete.** The history holds 8 records dated 2026-09-13. `changelog.md:108-124` lists more rule changes for the same release, including the CPO grace date, the CCL/CPO applicability changes, timeframe metadata, and AGU-USE-ABU. Later releases repeat the pattern: FRC-CSX-MOT was removed on 2026-10-08 and so has no history left, and the changelog says of an incident-notification change that the `updated` array "was not updated for this change" (`changelog.md:30-32`, `changelog.md:50`). CR26.v33 repeats it: FRC-CLA-MFR, -RFR, -OFR, -IVV and CDS-UTC-AAD left no record, the subset changes have none, VDR-TFR-PVR's new Class A text has none, and of the 23 rules that set a class flag only FRC-APP-FIA and IVV-CSX-AIA record the class change (VDR-TFR-NMV's record contradicts its data; G22).
- **G15: impact levels versus classes, and a missing joint path.** M-24-15 ties the presumption of adequacy to a "FIPS 199 impact level" (`authority/m-24-15/process.md:40-43`), but classes do not map to impact levels (`providers/start/class.md:76-78`). M-24-15 also describes joint multi-agency authorizations (`authority/m-24-15/process.md:109-119`), and the 2026 paths offer no counterpart.
- **G16: 20x Class D rules exist before the class does.** Rules carry 20x Class D variants (FRC-CSX-VVK, IVV-CSX-AIA), yet 20x Class D is "Coming In 2027" (`providers/start/path.md:44`), and there is no `reference/20x/d/` page set. CR26.v33 added a Class D placeholder to VDR-TFR-MVX (`rules/CHANGELOG.yml:28`), while FedRAMP's provider profiles cover 20x Classes A–C only (`rules/CHANGELOG.yml:39`).
- **G17: pre-2026 wording persists.** `scope.md:205`, `scope.md:289` still say "FedRAMP authorized" and "FedRAMP authorization". `assessors/fedramp-assessments/rev5.md:31` says a sponsor-less Program assessment supports "an initial ATO", although FRC-APS-ATO applies only to the Agency path.
- **G18: no "critical" severity tier.** The corpus rates vulnerabilities only by PAIN, exploitability and internet reachability. Inference: a client's "critical/high" labels must be re-evaluated under VER-EVA before any timeframe applies.
- **G19: agency OCR review force conflicts.** CCM-AGM-ROR says agencies MUST review each Ongoing Certification Report (subset lists Classes B–D), while AGU-USE-ROR, with nearly identical text, says SHOULD (all classes). The corpus does not reconcile them.
- **G20: agency extra requirements.** `responsibilities/providers.md:31` says agencies requiring additional materials or capabilities "is expected and acceptable", but AGU-AGC-NAR says agencies MUST NOT require additional information or materials without a head-of-agency demonstrable-need finding and notice to FedRAMP, and AGU-AGC-NAI requires notifying FedRAMP after any such request.
- **G21 (resolved in CR26.v33): FedRAMP rules with Class A timeframes but a B–D subset.** AFC-FRP-ERT lists a Class A default timeframe although its subset listed Classes B–D; the same pattern as G4. Both AFC subsets list Classes A–D since CR26.v33.
- **G22: VDR-TFR-NMV's change record contradicts its data.** Its 2026-12-01 record says "Changed Class A to SHOULD", but the rule sets Class A `applicable` false, so it applies to Classes B–D only, and `rules/CHANGELOG.yml:16` lists non-machine verification among the rules excluded from Class A.
- **G23: whether Class A needs a trust center.** CDS-CSO-UTC is MAY for Class A, yet its Class A note says "Some sort of trust center is still necessary", and FedRAMP's changelog says providers "need a trust center" (`rules/CHANGELOG.yml:13`). Among the Class A MUST rules, CDS-CSO-PUB lists a trust center landing page link among information that is "available and applicable", and MKT-IIP-DCP accepts a trust center or a website. The listing narrative asks for "a basic FedRAMP-compatible Trust Center" (`providers/implement/marketplace/index.md:38`), while the rule's note lets a provider keep a basic one that is not FedRAMP-compatible. The corpus does not settle it.

## Where to look

| Question type | Open first | Command |
|---|---|---|
| Scope and eligibility | `scope.md`; `providers/index.md`; `authority/m-24-15/scope.md` | `R rule MKT-FRP-SOF MKT-IIP-AGU` |
| Type, path or class choice | `providers/start/{type,path,class}.md`; `agencies/use/classes.md` | `R rule FRC-CSO-FCP FRC-CSO-POP` |
| Class A entry (SOC 2, GovRAMP, Ready) and Class A rules | `providers/20x/rules/fedramp-certification.md:184-228`; `rules/CHANGELOG.yml:7-19` (the `reference/20x/a/` pages predate CR26.v33) | `R rule FRC-CLA-ASF FRC-CLA-EAM FRC-CLA-KSI`; `R profile 20x A`; `R ksi --class A` |
| Applying and review | `providers/implement/get-certified.md`; `providers/20x/rules/fedramp-certification.md:375-523` | `R rule FRC-APP-MLF FRC-APP-AFC FRC-APP-FCP FRC-APP-FIA FRC-APP-NTP` |
| Marketplace listing (any party) | `marketplace.md`; `providers/implement/marketplace/`; `assessors/rules/marketplace-listing.md`; `advisors/rules/marketplace-listing.md` | `R family MKT` |
| Advisor obligations | `advisors/`; `responsibilities/advisors.md`; `providers/start/advisor.md` | `R party Advisors --full`; `R define Advisor` |
| Assessor recognition and independence | `assessors/rules/fedramp-recognition.md`; `assessors/updating/changes.md` | `R family REC`; `R rule REC-IAS-SEP` |
| Assessment method | `assessors/fedramp-assessments/{index,20x,rev5}.md`; `reference/independent-verification-and-validation.md` | `R family IVV` |
| Package contents | `reference/certification-package-overview.md`; `reference/security-decision-record.md`; `agencies/use/packages/` | `R rule FRC-CSO-PKG CPO-CSO-OVR SDR-CSO-FRR` |
| Vulnerability clocks | `reference/vulnerability-detection-and-response.md`; `reference/vulnerability-evaluation-and-reporting.md`; secondary: `corpus/secondary/notices/NTC-0014.md`, `corpus/secondary/directives/bod-26-04-*` | `R family VDR`; `R family VER` |
| What applies before a Rev5 provider's 2026 dates | `providers/updating/deadlines/index.md`; secondary notices; historical `corpus/legacy/content/playbook/csp/continuous-monitoring/` | `R dates` |
| Incident clocks | `reference/incident-evaluation-and-communication.md` | `R family IEC` |
| Significant change | `reference/significant-change-notification.md` | `R family SCN`; `R define "significant change"` |
| Ongoing reports and meetings | `reference/collaborative-continuous-monitoring.md` | `R family CCM` |
| Trust centers and data sharing | `reference/certification-data-sharing.md`; `agencies/use/packages/index.md` | `R family CDS` |
| Agency duties | `agencies/use/`; `agencies/rules/agency-use.md`; `responsibilities/agencies.md` | `R party Agencies`; `R family AGU` |
| KSIs (20x) | `providers/20x/key-security-indicators/`; `reference/20x/<class>/key-security-indicators.md` | `R ksi`; `R ksi KSI-IAM`; `R ksi --class <X>` |
| Rev5 controls | `providers/rev5/controls/`; `reference/controls/`; `providers/rev5/rules/fedramp-certification.md:458` | `R control <ID>`; `R rule FRC-CSF-BSL` |
| Dates and deadlines | `timeline.md`; `providers/updating/deadlines/` | Run `sync.sh --force` first, then `R dates` |
| Release changes | `changelog.md`; `rules/CHANGELOG.yml` (CR26.v33) | `R changed --since <date>` |
| Definitions and force words | `definitions.md`; `rules.md:105-151` | `R define "<term>"` |
| Legal and policy authority | `authority/law/`; `authority/m-24-15/` | none (narrative only) |
| Provenance and freshness | `AGENTS.md`; `sources.md`; `_sources.json`; `rules/AGENTS.md` | `bash ~/.claude/skills/fedramp-specialist/scripts/sync.sh --status`; `R info` |
| FedRAMP's own duties and limits | `responsibilities/fedramp.md`; `responsibilities/rules.md`; `support.md:175-203` | `R party FedRAMP` |
| A provider's rules for one type and class | `rules/AGENTS.md:26-28`; `rules/CHANGELOG.yml:39-40` | `R profile <20x\|rev5> <A-D>`; `R rule <ID>` |
