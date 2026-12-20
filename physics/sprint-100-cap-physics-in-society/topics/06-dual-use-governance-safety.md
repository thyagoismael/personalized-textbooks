# Topic 6 — Dual-Use Governance, Safety, and Professional Practice

Principles need machinery. Societies govern dual-use physics through law, export controls, institutional review, professional codes, safety engineering, and norms of publication. No single layer suffices: law is blunt and slow, norms are flexible and fragile, and technical safeguards can be circumvented. Defence in depth — several imperfect layers whose failures do not coincide — is the governing idea, borrowed from safety engineering itself. This topic surveys the machinery at a general level and the everyday professional practice that makes it real in laboratories and companies.

## Law and export control

States regulate specific materials, equipment, and information whose transfer could enable weapons or serious harm. Export-control regimes list controlled items, require licences for certain destinations and end users, and penalise evasion. For physicists, the practical duties are to know whether work touches controlled categories, to seek institutional compliance advice before sharing technical data across borders — including by email, cloud storage, or conference presentation, which can count as export — and never to help circumvent controls. The details vary by jurisdiction and change over time; the professional habit is to ask early rather than assume.

Treaties and verification regimes govern the largest hazards. Their physics content is substantial: radiation detection, seismic monitoring, satellite observation, and materials accounting verify compliance without revealing every secret. Verification science is dual-use knowledge turned toward peace, and a career path in its own right. Its existence also teaches a governance lesson: agreements work when cheating is detectable with adequate probability, which is a measurement problem before it is a diplomatic one.

## Institutional review and research security

Universities, laboratories, and companies review sensitive projects through ethics boards, biosafety and radiation safety committees, laser safety officers, and research-security offices. Effective review is proportionate: routine work passes quickly, novel hazards receive deep scrutiny, and decisions are documented with reasons. Review fails when it becomes pure paperwork, when reviewers lack technical competence, or when commercial and prestige pressures override stated criteria. The antidotes are independence, expertise, transparency about criteria, and appeal routes.

Research security balances openness against theft and covert transfer. Proportionate measures include access control for sensitive facilities, visitor and collaboration screening where law requires it, data classification, and training that helps researchers recognise elicitation and social engineering. Disproportionate measures — suspicion based on nationality rather than conduct, blanket bans on collaboration — damage science and justice together, and historically have driven talent away from the institutions imposing them. Conduct-based, evidence-based rules protect both security and openness.

## Safety engineering as applied ethics

Laboratory safety is ethics with numbers. Hazards are identified, risks assessed as probability times severity, and controls chosen by hierarchy: eliminate the hazard, substitute something safer, engineer containment and interlocks, apply administrative procedures, and only lastly rely on personal protective equipment. The hierarchy matters because controls higher up do not depend on a tired human remembering a step. A laser interlock that cuts power when a cover opens protects everyone; a warning sign protects the attentive.

Quantitative safety targets make trade-offs explicit. If a procedure carries a serious-injury probability of 10⁻⁴ per use and is performed 1,000 times a year, the expected rate is 0.1 serious injuries per year — one per decade — which most institutions would judge intolerable for routine work and engineer downward. Reducing probability by a factor of ten through interlocks, or exposure by remote operation, changes the expectation directly. "As low as reasonably practicable" balances further reduction against cost and effort, with the burden of proof on accepting risk, not on reducing it.

$$ Expected events per year = probability per use × uses per year $$

Incident reporting completes the loop. Near misses are free lessons: an event that almost caused harm reveals the same weakness as the disaster, at no one's expense. Organisations that punish reporting stop hearing about weaknesses and meet them later as accidents. Blameless reporting, shared lessons, and visible fixes are therefore safety technology as real as shielding.

## Data integrity and reproducibility as governance

Governance also covers the record itself. Raw data retention, version-controlled analysis, calibration logs, and authorship that reflects actual contribution make results auditable. Authorship disputes and honorary authorship corrupt accountability: when everyone is an author, no one is answerable. Contribution statements, data availability, and correction or retraction when errors surface maintain the chain of responsibility that Topic 4 described. Retraction for honest error, handled promptly, should carry no stigma; the stigma belongs to concealment.

Conflicts of interest — financial, institutional, personal — are managed by disclosure and, where necessary, recusal. Disclosure alone does not remove bias, but it lets readers, reviewers, and decision-makers discount appropriately. Undisclosed conflicts, when discovered, damage trust far beyond the individual case, because they suggest the system cannot police itself.

## Professional codes and the physicist's duties

Professional societies codify duties that law does not reach: honesty in reporting, credit to others, refusal to fabricate, care for public safety, and respect for colleagues and students. Codes matter most as shared reference points in disputes — a standard to cite when pressured to cut a corner. Mentorship is part of the code in practice: senior physicists shape norms by what they reward, overlook, and model under deadline pressure. A laboratory's real safety and integrity culture is whatever its leader does when the grant, the paper, or the launch is at stake.

Everyday practice operationalises all of this. Before starting work: identify hazards, dual-use concerns, data plans, and approval needs. During work: follow procedures, log deviations, report near misses, protect sensitive information. Before dissemination: review for information hazards, controlled content, privacy, and accuracy of public claims. After dissemination: monitor use, correct errors, and revisit decisions as context changes. None of these steps is glamorous; together they are what responsibility looks like from inside a working week.

> **Misconception:** Governance is bureaucracy imposed on science from outside, valuable only for avoiding punishment. In practice the layers exist because individual judgement, however well intentioned, misses hazards that checklists, reviewers, interlocks, and incident systems catch. The same machinery that constrains also protects: documented review defends a researcher who acted reasonably, safety engineering prevents injuries that end careers, and integrity systems preserve the trust on which funding and freedom depend. The legitimate target is disproportionate or incompetent governance, not governance itself.

## Worked examples

**Example 1 — Risk arithmetic and controls.** A high-voltage test is performed 200 times per year with an estimated serious-shock probability of 5 × 10⁻⁴ per test under current procedures. Expected serious shocks: 200 × 5 × 10⁻⁴ = 0.1 per year. An interlocked enclosure and remote energising reduce probability by a factor of 20, to 2.5 × 10⁻⁵ per test, giving 0.005 per year — one expected event per 200 years of operation. The engineering control, high in the hierarchy, outperforms exhortations to be careful, and the arithmetic justifies its cost.

**Example 2 — Verification probability.** A monitoring network detects a prohibited test of a given size with probability 0.9 per event. If a violator conducts three such tests, the probability at least one is detected is 1 − 0.1³ = 0.999. Deterrence rests on that near-certainty, not on catching every event. Conversely, a single-test detection probability of 0.3 gives only 1 − 0.7³ ≈ 0.66 over three tests, a weaker deterrent. Verification design is thus a quantitative discipline: sensor placement and sensitivity buy political stability.

**Example 3 — Proportionate review.** A department handles 300 projects a year. Full committee review of each at 5 hours of expert time costs 1,500 hours. A tiered system — 240 routine projects screened in 0.25 hours each (60 hours), 50 moderate projects reviewed in 2 hours each (100 hours), 10 high-risk projects reviewed in 10 hours each (100 hours) — totals 260 hours while giving the riskiest work twice the scrutiny of the uniform system. Proportionality is not laxity; it concentrates attention where hazard lives.

## Exercises

1. A procedure with serious-injury probability 2 × 10⁻⁵ per use is performed 5,000 times a year. Compute the expected injuries per year and the mean years between events. A control cuts probability by a factor of 5; recompute.
2. A detection system has per-event probability 0.8. Compute the probability of detecting at least one of two events, and at least one of five.
3. Rank these controls by the hierarchy and justify: safety glasses, substituting a lower-power laser, an interlocked enclosure, a training course, eliminating the measurement by using existing data.
4. A collaboration shares controlled technical data by email to a partner abroad without a licence check. Identify the failures and the correct sequence of actions.
5. An institution reviews 100 projects uniformly at 4 hours each. Design a tiered alternative totalling under 200 hours that gives the 10 riskiest projects at least 8 hours each.
6. A near miss occurs and a supervisor discourages reporting it to protect the laboratory's record. Analyse the safety, ethical, and institutional consequences, and state the correct practice.

### Solutions

1. Expected rate: 5,000 × 2 × 10⁻⁵ = 0.1 per year, a mean interval of 10 years. After the control, probability 4 × 10⁻⁶ per use gives 0.02 per year, a mean interval of 50 years.
2. Two events: 1 − 0.2² = 0.96. Five events: 1 − 0.2⁵ = 1 − 0.00032 ≈ 0.9997. Repeated violations become near-certain to be detected even with imperfect sensors.
3. Highest: eliminating the measurement, then substitution with lower power, then the interlocked enclosure as an engineering control, then training as an administrative control, then safety glasses as personal protective equipment. Higher controls protect regardless of momentary human attention.
4. Failures: no classification check, no licence determination, treating email as outside export rules, and no compliance consultation. Correct sequence: pause sharing, classify the data with the compliance office, determine licence requirements for destination and end user, obtain authorisation if needed, document the decision, and train the team. If a violation already occurred, disclose it through institutional channels promptly.
5. Example: 70 routine projects at 0.5 hours = 35 hours; 20 moderate at 3 hours = 60 hours; 10 riskiest at 10 hours = 100 hours. Total 195 hours, under the 400-hour uniform system and under the 200-hour cap, with the riskiest receiving 10 hours each. Screening criteria must reliably sort projects into tiers.
6. Suppressing the report hides a revealed weakness, forfeits the free lesson, teaches staff that records matter more than safety, and increases the chance the next occurrence injures someone. Ethically it breaches the duty of care and professional honesty; institutionally it creates liability and destroys trust when discovered. Correct practice: blameless reporting, investigation of causes, corrective action, and sharing the lesson with other groups.

## Essay prompts

1. Defence in depth is borrowed from safety engineering. Apply it to dual-use governance: identify the layers, their characteristic failures, and why their combination is stronger than any single layer, including law.
2. Research security and scientific openness are both genuine goods. Design a proportionate institutional policy that protects sensitive work without discrimination or blanket restriction, and state how its success would be measured.
