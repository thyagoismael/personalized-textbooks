# Topic 8 — Dose, Risk, and Radiation Protection

Absorbed dose in grays measures energy per kilogram, but equal grays of different radiations do not carry equal risk, and equal doses to different organs do not matter equally. Radiation protection therefore builds two weighted quantities on top of absorbed dose: equivalent dose, weighting by radiation type, and effective dose, weighting by tissue sensitivity, both measured in sieverts. With those, exposures from background, medicine, work, and accidents can be compared on one scale, limits can be set, and the guiding principle — keep doses as low as reasonably achievable — can be applied with numbers rather than slogans. This closing topic assembles the sprint: decay physics becomes dose, and dose becomes decisions.

## Equivalent and effective dose

Equivalent dose to an organ multiplies absorbed dose by a radiation weighting factor reflecting biological effectiveness per gray. Photons and electrons have weight 1. Protons have weight 2. Alpha particles have weight 20, reflecting dense, hard-to-repair tracks. Neutrons have weights between about 2.5 and 20 depending on energy, peaking for neutrons around 1 MeV. Thus 1 mGy of alpha dose to lung counts as 20 mSv equivalent dose, while 1 mGy of gamma dose counts as 1 mSv.

Effective dose further weights each organ's equivalent dose by a tissue weighting factor representing that tissue's contribution to overall stochastic risk, and sums over organs:

$$ E = Σ wT × HT $$

where HT is the equivalent dose to tissue T and wT its tissue weighting factor. The weights sum to 1: red bone marrow, colon, lung, stomach, and breast carry the largest weights, 0.12 each in current recommendations; gonads 0.08; bladder, liver, oesophagus, and thyroid 0.04 each; skin, bone surface, brain, and salivary glands 0.01 each; the remainder tissues share 0.12. A uniform whole-body gamma dose of 1 mGy gives effective dose 1 mSv. A dose confined to the thyroid must be much larger to produce the same effective dose, because the thyroid weight is only 0.04 — though organ dose still matters for deterministic effects and for the individual organ's cancer risk. Effective dose is a protection quantity for comparing and limiting stochastic risk across exposure patterns, not a precise predictor for a named individual.

## Background radiation

Everyone is exposed continuously. The global average natural background is about 2.4 mSv per year effective dose. Roughly half, about 1.3 mSv per year, comes from inhaled radon and its progeny, varying strongly with geology, building construction, and ventilation. Cosmic rays contribute about 0.4 mSv per year at sea level, more at altitude. Gamma rays from rocks and soil add about 0.5 mSv per year. Ingested natural radionuclides, including potassium-40 in food and in the body itself, add about 0.3 mSv per year. The body itself is a source: about 140 g of potassium includes enough potassium-40 for roughly 4,400 decays per second, an inescapable internal exposure. Background varies by factors of several between locations and homes, mostly through radon; a few regions have natural backgrounds many times the average.

Against that baseline, familiar exposures are modest. A chest X-ray is of order 0.02 to 0.1 mSv. A mammogram is around 0.4 mSv. A long-haul flight adds roughly 0.05 to 0.1 mSv from cosmic rays. A chest CT scan is around 7 mSv, a few years of background delivered in seconds for diagnostic benefit. Medical exposure is the largest artificial source for the average person in countries with advanced healthcare, and it is justified case by case by benefit to the patient, unlike occupational and public limits.

## Limits, justification, and ALARA

Protection rests on three principles. Justification: no practice involving exposure should be adopted unless its benefit outweighs the radiation detriment. Optimization, summarized as ALARA — as low as reasonably achievable, taking economic and social factors into account: even below limits, doses should be pushed down where reasonably possible. Dose limitation: individual doses from regulated practices must not exceed limits, commonly 20 mSv per year averaged over five years for occupational exposure, with no more than 50 mSv in any single year, and 1 mSv per year for members of the public from regulated sources, excluding background and medical exposure. Limits are not boundaries between safe and dangerous; they are administrative lines set well below deterministic thresholds and at stochastic risk levels judged tolerable for the benefit received.

Risk numbers give scale. Protection models use a nominal stochastic risk coefficient of roughly 5 percent per sievert for a general population: an effective dose of 100 mSv corresponds, in the model, to about 0.5 percent additional lifetime cancer risk, against a baseline lifetime cancer incidence of several tens of percent. At 10 mSv the modelled increment is about 0.05 percent, one in two thousand. These figures extrapolate from higher-dose epidemiology under the linear no-threshold assumption; direct evidence at a few millisieverts is statistically out of reach, and honest discussion says so. The model is used because protection needs a consistent, prudent rule, not because the risk at background-level doses has been measured.

## Protection in practice

The physics of earlier topics becomes engineering. Time: minimize duration near sources, rehearse tasks, use remote handling. Distance: inverse-square law rewards tongs, manipulators, and layout; doubling distance quarters dose rate. Shielding: match material to radiation — plastic for beta particles to avoid bremsstrahlung, lead or concrete for gamma rays sized by half-value layers, hydrogen-rich material plus absorber for neutrons, containment and ventilation for alpha emitters and radon, where the goal is preventing intake rather than blocking external rays. Monitoring: personal dosimeters, area monitors, contamination checks, and records that close the loop between predicted and actual dose. Sealed sources are leak-tested; unsealed work uses fume hoods, gloves, and waste routes matched to half-life, including decay storage for short-lived waste until activity falls to clearance levels.

Emergencies invert priorities: avert deterministic injury and large stochastic risk first, then resume optimization. Evacuation, sheltering, food restrictions, and stable iodine against iodine-131 are timed against decay; its eight-day half-life makes early action decisive. Caesium-137, half-life 30 years, drives long-term land decisions.

## Weighing benefit and risk

Radiation is a quantifiable hazard among others. The same physics that demands shielding enables radiotherapy, imaging, sterilization, gauging, and carbon dating. Sound judgement compares numbers: dose against background, modelled risk against baseline and benefit. Detectability far below plausible harm distorts decisions both ways — complacency about radon at home, panic about trivial exposures. The remedy is this sprint's arithmetic, applied calmly.

> **Misconception:** There is a dose below which radiation is completely safe and above which it is dangerous, and limits mark that line. Deterministic effects do have thresholds, but protection treats stochastic risk as proportional to dose without a threshold, and limits are set by tolerability and benefit, not by a discovered safety boundary. Background alone, about 2.4 mSv per year, exceeds the 1 mSv public limit for regulated sources, which shows limits govern additional, controllable exposure, not total dose or absolute safety.

## Worked examples

**Example 1 — Effective dose from organ dose.** A procedure delivers 10 mGy of gamma dose to the thyroid only. Equivalent dose to thyroid is 10 mSv (weight 1). Effective dose contribution is 0.04 × 10 = 0.40 mSv. If instead 10 mGy of alpha dose were delivered to lung, equivalent dose would be 20 × 10 = 200 mSv and effective dose 0.12 × 200 = 24 mSv, sixty times larger. Radiation type and tissue both matter.

**Example 2 — Comparing exposures.** A worker receives 5 mSv in a year of occupational exposure. That is about twice average annual background, one quarter of the 20 mSv occupational limit, and under the nominal model an added lifetime cancer risk near 5 × 0.05 percent = 0.25 percent. The same 5 mSv could come from roughly one chest CT, or about fifty to a hundred long-haul flights, or a few years in a high-radon house. Context converts a bare number into a decision.

**Example 3 — Shielding design.** A caesium-137 gauge gives 4.0 mSv per hour at an operator position. The design goal is 0.025 mSv per hour, a factor of 160. Half-value layers needed: log₂(160) ≈ 7.3, so about 7.3 × 0.65 cm ≈ 4.8 cm of lead, before buildup and safety margin; a designer would round up and verify by measurement. Alternatively relocating the position to four times the distance gives a factor of 16, leaving a factor of 10, about 3.3 half-value layers or 2.2 cm of lead. Distance is often the cheapest shielding.

## Exercises

1. Compute effective dose for: (a) uniform whole-body gamma dose 2.0 mGy; (b) alpha dose 0.50 mGy to lung only; (c) gamma dose 25 mGy to skin only. Use weights from the text.
2. A home has radon levels giving an estimated 6 mSv per year, plus other background 1.1 mSv per year. Compare total background with the global average and with the occupational limit. What single measure most reduces the dose?
3. Using the nominal risk coefficient 5 percent per sievert, estimate modelled added lifetime cancer risk for effective doses of 1 mSv, 20 mSv, and 100 mSv. State the key caveat.
4. A beta source is shielded with lead and dose rate outside falls less than expected, with a penetrating component appearing. Explain and prescribe better shielding.
5. Short-lived waste has half-life 6.0 hours and initial activity 80 GBq. After how long does it fall below 80 MBq? What protection principle does decay storage illustrate?
6. Explain why medical exposure is excluded from public dose limits yet still requires justification and optimization for each patient.

### Solutions

1. (a) 2.0 mSv. (b) Equivalent dose 20 × 0.50 = 10 mSv to lung; effective 0.12 × 10 = 1.2 mSv. (c) Equivalent 25 mSv to skin; effective 0.01 × 25 = 0.25 mSv. Organ-confined doses give effective doses far below the organ equivalent dose.
2. Total about 7.1 mSv per year, roughly three times the global average, about one third of the occupational limit, but received continuously by all occupants including children. Ventilation and sealing radon entry routes from the ground most reduce it; radon dominates the total.
3. Risks: 1 mSv gives about 0.005 percent, one in twenty thousand; 20 mSv about 0.1 percent, one in a thousand; 100 mSv about 0.5 percent, one in two hundred. Caveat: these are linear no-threshold model extrapolations, not measured risks at low dose.
4. Fast electrons braking in high-Z lead emit bremsstrahlung X-rays, which penetrate. Use low-Z plastic thick enough to stop the betas first, adding lead outside only if the residual X-ray dose requires it.
5. Factor of 1000 is about ten half-lives, roughly 60 hours. Decay storage applies optimization and time: letting short-lived activity decay before disposal reduces dose and waste burden with no other intervention.
6. The patient receives the benefit directly, so a fixed limit could block needed diagnosis or therapy. Instead each exposure must be justified by clinical benefit and optimized — dose as low as consistent with the diagnostic or therapeutic goal — which protects without rationing care by a generic cap.

## Essay prompts

1. Effective dose compresses radiation type, organ distribution, and stochastic risk into one number in sieverts. Explain the construction, what it is good for, and what it hides, especially for individual risk and deterministic effects.
2. Design a protection plan for a facility using a strong caesium-137 gamma source and unsealed alpha-emitting material. Apply justification, ALARA, and limits, and specify time, distance, shielding, containment, and monitoring for each hazard separately.
