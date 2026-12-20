# Topic 5 — Ethics of Dual-Use Technology: Principles

Much of physics is dual-use: the same knowledge, instruments, and materials serve beneficial and harmful purposes. Lasers heal, measure, manufacture, and can be weaponised. Nuclear physics powers cities and destroys them. Cryptography protects privacy and conceals wrongdoing. Satellite imaging forecasts storms and guides weapons. The physicist therefore cannot treat ethics as an external add-on; the decision to pursue, publish, sell, or withhold a capability is part of the work. This topic sets out principles for reasoning about dual-use choices; the next topic turns to governance — laws, institutions, and professional practice that implement those principles.

## Foreseeable harm and the duty of reasonable care

The central standard is reasonable care against foreseeable harm. A researcher is not responsible for every misuse anyone might invent, but is responsible for misuses that a competent person in the field could anticipate, weighted by their probability and severity. Foreseeability grows with specificity: general principles of thermodynamics are remote from harm; a detailed procedure that lowers the barrier to a dangerous capability is close to it. The relevant question is marginal contribution — how much does this work, publication, or sale increase a harmful actor's capability beyond what is already publicly available?

Expected harm, probability multiplied by severity, organises the analysis without settling it. A tiny probability of catastrophic harm may warrant strong precautions; a high probability of modest harm may warrant redesign rather than abandonment. Uncertainty cuts both ways: unknown probabilities argue for humility, staged release, and monitoring, not automatically for either prohibition or unrestricted openness. Where numbers are used, their assumptions must be stated, because a precise-looking expectation built on guessed probabilities is rhetoric, not analysis.

$$ Expected harm = Σ p_i × severity_i $$

The sum runs over scenarios i, each with probability p_i and a severity measure. Its value lies in forcing scenarios to be named and compared, not in the final digit.

## Beneficence, autonomy, and justice

Three further principles structure judgement. Beneficence asks what good the work does, for whom, and how reliably: a technology that prevents disease, reduces emissions, or expands access to knowledge carries real moral weight against hypothetical misuse. Autonomy asks whether people affected can understand, consent to, or refuse the technology; covert surveillance and manipulative design fail this test even when their stated purpose is benign. Justice asks how benefits and burdens are distributed: a system whose gains flow to the wealthy while its risks fall on the poor, or on future generations, needs justification beyond aggregate net benefit.

These principles conflict in practice, which is why ethics is reasoning rather than arithmetic. Open publication serves beneficence and justice — knowledge for all — while potentially enabling harm. Restriction serves safety while concentrating capability in few hands, itself a justice and autonomy concern. A defensible decision states which principles were weighed, what evidence was used, who was consulted, and what would change the conclusion. Process matters because reasonable people will disagree about outcomes.

## The information hazard threshold

A useful distinction separates ordinary dual-use knowledge from information hazards: material whose broad dissemination would foreseeably lead to net harm because it materially enables harmful actions beyond what a person of ordinary ability could achieve with publicly accessible educational materials, or because it further enables highly skilled actors to create novel weapons. Below that threshold, the default in science is openness, with its enormous benefits for verification, education, and cumulative progress. Above it, the default reverses: do not publish, do not disseminate, and seek institutional and legal guidance.

Judging the threshold requires asking concrete questions. Does the material provide operational detail, or only principle? Does it remove a bottleneck — a purification step, a stability trick, a targeting method — that previously limited harmful use? Is the same capability already trivially available? How large is the affected population if misuse occurs? Physics examples at the principle level — conservation laws, Maxwell's equations, the existence of fission — sit far below the threshold and belong to humanity's common knowledge. Detailed weaponisation procedures sit above it. The contested middle, where most real decisions live, is governed by the care standard and by review processes, not by slogans.

## Responsibility across the chain

Responsibility is distributed but not diluted to zero. Funders choose portfolios; researchers choose questions and methods; institutions set review and safety culture; publishers decide dissemination; companies decide products, customers, and safeguards; users decide applications; governments set law. Each link can truthfully say others also bear responsibility, and each remains answerable for its own decision. "I only did the basic research" and "I only sold a general-purpose tool" are claims to be examined against foreseeability and marginal contribution, not automatic exemptions.

History supplies the cautionary pattern. Twentieth-century physics produced radar, antibiotics production, nuclear power, and also weapons of mass destruction, with individual scientists arguing — sometimes publicly and courageously — about where their responsibility ended. Professional codes in physics and engineering encode versions of this duty: hold paramount the safety, health, and welfare of the public.

## Whistleblowing and conscientious refusal

When internal channels fail and serious harm is foreseeable, disclosure outside the organisation — to regulators, professional bodies, or the press — may become a duty despite personal cost. The threshold should be high: strong evidence, serious harm, exhausted reasonable internal routes, and disclosure proportionate to the risk. Conscientious refusal is the quieter sibling: declining a project, a customer, or a publication step that crosses one's reasoned line, and stating the reason plainly. Both acts protect the profession's trustworthiness; a field that punishes them reliably will hear about its failures from disasters instead.

> **Misconception:** Ethics in physics means either unrestricted openness in the name of science or prohibition in the name of safety. Both absolutes fail. Openness is the default because verification and shared benefit depend on it, but it yields at the information-hazard threshold and under reasonable-care analysis. Prohibition is sometimes right for specific capabilities, but blanket bans drive work underground, concentrate power, and forfeit benefits. Mature practice is graded: publish principles, review sensitive detail, control specific materials and customers, monitor use, and revisit decisions as capabilities diffuse.

## Worked examples

**Example 1 — Marginal contribution.** A general textbook chapter explains laser principles; a detailed design enables a high-power device from commodity parts. Suppose, purely illustratively, that misuse probability over five years is 0.001 for the chapter and 0.02 for the design, with equal severity. The design's expected harm is twenty times the chapter's, and its marginal contribution over existing public knowledge is large. The care standard supports publishing the chapter freely and subjecting the design to review, customer controls, or withholding operational detail. The numbers are illustrative; the structure — compare marginal probabilities at equal severity — is the method.

**Example 2 — Distribution of benefit and burden.** A monitoring technology reduces industrial accidents by an expected 100 serious injuries per year in adopting firms, while creating a data set that, if breached, exposes 1,000,000 workers' location histories. Beneficence favours adoption; autonomy and justice ask who consents, who owns the data, how long it is retained, and whether safety can be achieved with aggregated, anonymised measurements. A redesign that keeps the accident reduction while discarding individual tracking dominates the original on every principle, which is why ethical analysis often improves engineering rather than merely vetoing it.

**Example 3 — Staged release under uncertainty.** A new analytical method has clear research value and uncertain misuse potential. Options: immediate open release, permanent restriction, or staged release to vetted laboratories with monitoring and a review date. If the benefit of openness is large and the hazard uncertain, staging buys information: misuse signals, defensive countermeasures, and diffusion rates can be observed before general release. The cost is delay and administrative burden. Staging is the expected-harm-minimising choice when uncertainty is high and reversibility matters, because open release cannot be recalled.

## Exercises

1. Two publications have illustrative misuse probabilities 0.0005 and 0.01 over a decade, with severity 10,000 harm units each. Compute expected harms and their ratio, and state what else besides the numbers a reviewer should examine.
2. A tool's benefit is preventing an expected 50 serious injuries per year; its misuse risk is an expected 5 serious injuries per year. A redesign keeps 45 prevented and cuts misuse to 1. Compare net expectations and discuss why net benefit alone does not settle the decision.
3. Classify as principle-level knowledge or potential information hazard, with reasons: (a) the equation E = mc²; (b) a step-by-step procedure for a dangerous device using household materials; (c) a general review of isotope separation methods at textbook level.
4. A researcher discovers a safety flaw that an employer wishes to conceal. List the conditions under which external disclosure becomes defensible and the order in which channels should normally be tried.
5. An open data set would accelerate research by many groups and also enable harmful optimisation. Propose a graded-access scheme and state its costs and failure modes.
6. "The customer, not the maker, is responsible for misuse." Evaluate using foreseeability and marginal contribution, with one example where the claim holds and one where it fails.

### Solutions

1. Expected harms: 0.0005 × 10,000 = 5 units and 0.01 × 10,000 = 100 units, a ratio of 20. A reviewer should also examine marginal contribution over existing public knowledge, who benefits, whether detail can be redacted without destroying scientific value, and how reversible release would be.
2. Original net: 50 − 5 = 45 injuries prevented per year in expectation. Redesign net: 45 − 1 = 44. The original wins narrowly on expectation, but distribution, consent, worst-case severity, and uncertainty in the estimates may favour the redesign; expectation compresses a distribution into one number and hides who bears the risk.
3. (a) Principle-level: a universal relation, part of common knowledge, no operational detail. (b) Potential information hazard: operational procedure lowering the barrier to harm beyond ordinary ability. (c) Contested middle: textbook-level principle is generally publishable, but detail that removes bottlenecks for harmful production requires review under the care standard and applicable law.
4. Conditions: strong evidence, serious foreseeable harm, internal channels tried or demonstrably futile, disclosure proportionate and factual. Normal order: supervisor and safety office, institutional ethics or compliance, regulator or professional body, then public disclosure if harm is imminent or authorities fail to act. Documentation at each step protects both the public and the discloser.
5. Example scheme: public metadata and aggregated data; detailed data under application, identity verification, and use agreement; logging and audit; periodic review and revocation. Costs: administration, delay, exclusion of legitimate users without institutional affiliation. Failure modes: credential sharing, insider misuse, and gradual loosening under convenience pressure. The scheme trades some openness for reduced marginal enablement.
6. The claim holds for general-purpose tools with remote, unforeseeable misuse — a maker of ordinary screws is not answerable for every use. It fails when misuse is foreseeable, the product is tailored to it, or the maker knowingly supplies a harmful actor: then marginal contribution and foreseeability assign shared responsibility. Responsibility is distributed across the chain, not transferred entirely to its end.

## Essay prompts

1. "Scientists are responsible for the foreseeable uses of their work." Defend, qualify, or refute, using the care standard, marginal contribution, and one historical and one contemporary example.
2. Openness is science's default and sometimes its danger. Develop a graded framework for publication decisions about dual-use physics, specifying thresholds, decision-makers, and appeal or review mechanisms.
