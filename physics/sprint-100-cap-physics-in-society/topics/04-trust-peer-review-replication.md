# Topic 4 — Trust, Peer Review, and Replication

Science earns trust not by being infallible but by being corrigible: errors are found, published, and repaired in the open. Peer review, replication, pre-registration, and open data are the machinery of that corrigibility. They are imperfect, sometimes slow, and occasionally gamed, yet they remain the reason a scientific consensus deserves more weight than an opinion. This topic examines how the machinery works, where it fails quantitatively, and how a physicist should read — and contribute to — a literature whose individual papers are weaker than its collective conclusions.

## What peer review does and does not do

Peer review is expert scrutiny before publication: referees check whether methods suit the question, whether analysis supports conclusions, whether prior work is fairly represented, and whether the result is interesting enough for the venue. It catches errors, improves clarity, and filters some fraud. It does not certify truth. Referees rarely re-analyse raw data or repeat experiments; they assess plausibility and rigour from the manuscript. A published paper is therefore best read as "passed expert inspection and entered the record for testing", not as "proven".

The system's known weaknesses follow from its incentives. Referees are unpaid and busy; authors are rewarded for novelty and positive results; journals compete for citations. Publication bias — positive, surprising results appearing more readily than null ones — distorts the record even when every individual actor behaves decently. The quantitative consequence appeared in Topic 3: selection on significance manufactures apparent effects from noise.

## Statistical power and the meaning of a null result

A study's power is its probability of detecting an effect of a given size if that effect is real. Low-powered studies are doubly harmful: they often miss real effects, and the effects they do detect are inflated, because only lucky overestimates cross the significance threshold — the winner's curse. A null result from a low-power study is nearly uninformative; a null result from a high-power study is strong evidence that any effect is smaller than the design could detect.

Power grows with sample size, effect size, and measurement precision. For comparing two means, the standard error of the difference falls as 1/√n, so detecting an effect half as large needs roughly four times the sample. Physicists meet the same law in counting experiments: relative uncertainty falls as 1/√N, so improving precision by a factor of ten costs a factor of one hundred in events. Designing for adequate power before collecting data is an ethical matter, not only a statistical one, when participants, animals, funds, or beam time are consumed.

$$ σ_mean = σ/√n,   relative counting error = 1/√N $$

## Multiple comparisons and researcher degrees of freedom

Test twenty independent hypotheses at the 5 percent level and the probability of at least one false positive is 1 − 0.95²⁰ ≈ 64 percent. Flexibility multiplies the problem: choosing among outcomes, subgroups, covariates, and stopping points after seeing data — p-hacking, often unconscious — can manufacture significance from noise. The repairs are standard and effective: pre-register hypotheses and analysis plans, correct for multiple comparisons (the Bonferroni correction divides the threshold by the number of tests), report all measures collected, and treat exploratory findings as hypotheses for confirmatory studies rather than conclusions.

Pre-registration deserves emphasis because it changes what a p-value means. A prediction registered before data collection, then confirmed, is far stronger evidence than the same pattern noticed afterwards among many possible patterns. Physics has long practised a version of this through blind analysis: cuts and procedures fixed while the signal region is hidden, so that hope cannot tune the analysis. Other fields adopted registration after replication failures showed the cost of its absence.

## Replication: direct, conceptual, and meta-analysis

Replication comes in kinds. Direct replication repeats the procedure as closely as possible; conceptual replication tests the same claim by different methods; meta-analysis combines many studies statistically, weighting by precision. A mature field relies on all three. Single failures to replicate do not automatically refute a claim — the replication may be underpowered or subtly different — just as single successes do not establish it. The evidential unit is the body of work, assessed for consistency, effect size stability, and freedom from shared biases.

Meta-analysis has its own traps. If publication bias hides null results, the combined estimate inherits the bias with impressive-looking precision. Funnel plots, selection models, and registries of conducted studies help diagnose the missing evidence. Heterogeneity — real variation in effect across settings — should be reported, not averaged away, because it tells practitioners where a result does and does not travel.

## Open science and research integrity

Open data, open code, and open materials make checking possible rather than rhetorical. A result whose data and analysis scripts are available can be re-run, extended, and taught from; a result locked behind "available on request" often cannot. Openness also protects authors: a timestamped record of data and decisions answers later disputes. Costs are real — curation time, privacy constraints, competitive risk — and should be funded and credited rather than demanded as unpaid virtue.

Integrity failures range from fabrication and falsification through plagiarism to the grey zone of selective reporting. The grey zone does the most aggregate damage because it is common and deniable. Institutions shape behaviour through what they reward: if hiring and promotion count only novel positive results in glamorous venues, selective reporting is the rational response. Reform therefore targets incentives — valuing replication, null results, data sets, software, and careful measurement — alongside rules and sanctions. A physicist's personal integrity rule is simple to state and demanding to keep: report the analysis that was planned, label the analysis that was improvised, and show the data that complicate the story.

> **Misconception:** If peer review and replication are flawed, scientific consensus is just opinion and all views deserve equal weight. The conclusion does not follow. A flawed filter still filters; a literature with bias still contains signal, especially where independent methods converge and predictions succeed. The correct response to imperfection is calibrated trust — weight by replication, power, openness, and predictive record — not the abandonment of weighting altogether. Equal weight for unequal evidence is itself a strong, and usually false, claim.

## Worked examples

**Example 1 — Multiple comparisons.** A team tests 20 independent materials for an effect, each at α = 0.05, and finds one significant result. The probability of at least one false positive among 20 null tests is 1 − 0.95²⁰. Since 0.95²⁰ ≈ 0.358, the probability is about 64 percent. The Bonferroni-corrected threshold is 0.05/20 = 0.0025. Unless the single result passes that stricter threshold or replicates in a fresh sample, the honest report is "one of twenty tests reached nominal significance, consistent with chance".

**Example 2 — Power and sample size.** A measurement has single-observation standard deviation σ = 10 units, and an effect of 2 units is to be detected. The standard error of the mean is 10/√n. Requiring the effect to be about 2.8 standard errors — roughly the combination for 5 percent significance with 80 percent power — gives 2 = 2.8 × 10/√n, so √n = 14 and n ≈ 196. Halving the target effect to 1 unit quadruples the requirement to about 784. Underpowered designs are not cheaper science; they are science that cannot answer its question.

**Example 3 — Winner's curse.** Suppose the true effect is 1 unit, the standard error is 1 unit, and significance requires an estimate above about 2 units. Only estimates that luck upward past 2 get published as discoveries, so published estimates average well above the true 1 — perhaps 2.5 or more. Later, larger studies find effects near 1, and the literature appears to "shrink". No fraud occurred; selection on significance inflated the first reports. Pre-registration and publishing regardless of outcome remove the selection.

## Exercises

1. Forty independent tests are run at α = 0.05 under null hypotheses. How many false positives are expected, what is the probability of at least one, and what is the Bonferroni threshold?
2. A counting experiment records N = 400 events. What is the relative statistical uncertainty? How many events are needed for 1 percent precision?
3. A study with power 30 percent finds a significant effect. Explain why the published effect size is probably inflated and what a replication should expect.
4. Two studies estimate the same quantity: 10.0 ± 1.0 and 13.0 ± 3.0. Which deserves more weight in a combined estimate, and roughly by what factor, using inverse-variance weighting?
5. A paper reports p = 0.04 for a hypothesis chosen after inspecting ten outcomes. Why is the stated p-value misleading, and what design would make a future p = 0.04 meaningful?
6. A meta-analysis of published studies finds a precise positive effect, but a registry shows many completed unpublished studies. Explain the bias mechanism and two diagnostics or repairs.

### Solutions

1. Expected false positives: 40 × 0.05 = 2. Probability of at least one: 1 − 0.95⁴⁰ ≈ 1 − 0.129 = 87 percent. Bonferroni threshold: 0.05/40 = 0.00125.
2. Relative uncertainty 1/√400 = 1/20 = 5 percent. For 1 percent, 1/√N = 0.01 gives N = 10,000 events, twenty-five times more data for five times better precision.
3. With low power, only estimates that fluctuate upward cross the significance threshold, so conditional on significance the estimate is biased upward — the winner's curse. A replication, especially a larger one, should expect a smaller effect, possibly null, and should be powered for the plausible true size rather than the inflated published one.
4. Inverse-variance weights are 1/1.0² = 1 and 1/3.0² ≈ 0.111, so the first study deserves about nine times the weight of the second. The combined estimate lies much closer to 10.0 than to 13.0.
5. Selecting the most favourable of ten outcomes after seeing data invalidates the nominal error rate: the chance that at least one of ten null tests reaches p ≤ 0.04 is about 1 − 0.96¹⁰ ≈ 33 percent. A pre-registered hypothesis and analysis, or a fresh confirmatory sample testing that one hypothesis, restores the meaning of the p-value.
6. Publication bias hides null results, so the published subset overstates the effect; combining biased inputs yields a precise but biased estimate. Diagnostics include funnel-plot asymmetry and comparing registered with published studies; repairs include including unpublished results, selection models, and prospective registration so the full set of studies is known.

## Essay prompts

1. Peer review is described as science's quality filter and as a conservative bottleneck. Assess both claims, and propose reforms that preserve error-catching while reducing bias toward novelty and positive results.
2. A field discovers that many celebrated results do not replicate. Analyse the causes — statistical, institutional, and cultural — and argue which single reform would do most to restore trust, for specialists and for the public.
