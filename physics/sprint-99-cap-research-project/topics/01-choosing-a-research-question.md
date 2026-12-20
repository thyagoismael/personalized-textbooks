# Topic 1 — Choosing a Research Question

A research project begins before any apparatus is switched on or any code is written. It begins when a vague curiosity is converted into a question that evidence can answer. "How do pendulums behave?" is a theme, not a research question. "For a pendulum of fixed mass and small release angle, how does the period depend on length between 0.20 m and 1.00 m, and does the dependence match T ∝ √L within 2 percent?" is a research question. It names the system, the variable that changes, the quantity measured, the range explored, and a criterion by which an answer can be judged. A weakness here propagates through every later stage, because data collected for an ill-posed question rarely rescue it.

## From theme to testable question

A useful question has five parts. First, a defined system: a pendulum, a cooling liquid, a rolling sphere, a simulated orbit. Second, an independent variable that can be set or selected, such as length, mass, temperature difference, or a parameter in a model. Third, a dependent variable that can be measured or computed, such as period, cooling rate, stopping distance, or final energy. Fourth, stated conditions and ranges, because almost every physical law is an approximation with a domain: small angles, low speeds, dilute gases, weak fields. Fifth, a comparison: a theoretical prediction, a rival model, a previous measurement, or a null hypothesis of no effect.

The comparison is what makes the question scientific rather than merely descriptive. Measuring a period once produces a number. Measuring periods at several lengths and testing whether T² is proportional to L produces evidence for or against a model. The idealised prediction for a simple pendulum is

$$ T = 2π√(L/g) $$

where T is the period, L is the length to the centre of mass of the bob, and g is the local gravitational acceleration. Squaring both sides gives T² = (4π²/g)L, a straight line through the origin. That rearrangement tells the researcher what to plot, what slope to expect, and what deviation would count as interesting.

Scope is the other half of formulation: a testable question can still be too broad for the available time, equipment, and skill. "Measure g accurately" invites uncontrolled systematics. "Determine g from pendulum periods to within 3 percent and identify the largest uncertainty source" sets a finish line. Precision targets should be ambitious enough to require care and modest enough to be reachable.

## Feasibility: signal, noise, and resources

Before committing, estimate the size of the effect and the size of the noise. Suppose a change in conditions is expected to shift a measured quantity by Δ = 0.30 units, while single measurements scatter with standard deviation σ = 0.60 units. One measurement cannot resolve the shift. Averaging n independent measurements reduces the standard error of the mean to

$$ σ_mean = σ/√n $$

With n = 36, σ_mean = 0.60/6 = 0.10 units, so the expected shift is three standard errors: detectable, though not luxuriously so. This estimate, made before any data exist, can decide whether a project needs more repetitions, a better instrument, a larger effect, or a different question.

Resources constrain questions in three currencies: time, equipment, and prior knowledge. Time includes setup, calibration, failed trials, analysis, and writing, not only data collection. A common planning error is to budget for the successful run and forget the pilot runs that make success possible. Equipment constraints include range and resolution: a thermometer resolving 1 °C cannot support a claim about 0.2 °C differences, however many readings are averaged, if its readings are also biased by calibration error. Prior knowledge matters because a question whose analysis requires mathematics the researcher cannot yet check is a question whose conclusions cannot be trusted. Naming them early converts them from surprises into design parameters.

A feasibility check lists, for each candidate: the predicted effect size, the expected noise, the repetitions required, the equipment needed, the main systematic risk, and the total time including writing. Candidate questions can then be compared on evidence rather than enthusiasm alone.

## Novelty, replication, and the value of a known answer

Independent research does not require a question nobody has ever asked. Replication — repeating a known measurement or calculation with independent method or data — is genuine research, because it tests whether a result survives a change of hands, apparatus, and assumptions. A student-scale project that measures g to 1 percent and honestly budgets its uncertainties has done real science, even though the value of g is not news. What matters is that the method could, in principle, have produced a surprising result.

Novelty can also be local and modest: a new combination of variables, an extended range, a cheaper method, a model tested where its approximations begin to fail. Testing a pendulum at large release angles, where the small-angle formula underpredicts the period, is more original than confirming the formula at 5 degrees, and it is still feasible. The frontier of a project is wherever prediction and measurement might disagree by more than the uncertainties. Choosing a question near such a frontier, at a scale the resources support, is the central art of topic selection.

The opposite failure is a question whose answer is guaranteed by definition or by construction. Simulating a model and then "discovering" that the output obeys the equations that were programmed is not a finding; it is a check of the code. Such checks are necessary, but they belong in validation, not in conclusions. A research question must leave room for nature, or for a more complete model, to say no.

## Sharpening the question: pilots and pre-commitment

A short pilot study is the cheapest way to sharpen a question. One afternoon of trial measurements reveals whether the effect is visible, whether the apparatus drifts, whether timing by hand is hopeless, and whether the planned range is sensible. Pilots also produce the first realistic noise estimate, replacing guesses in the feasibility arithmetic. Data from a pilot should be labelled as such and normally excluded from the final dataset, because the procedure usually changes afterwards; mixing pilot and final data quietly breaks the consistency that the analysis assumes.

Pre-commitment protects the project from its own researcher. Before collecting final data, write down the question, the variables, the planned number of trials, the analysis method, and the criterion for success or for rejecting a model. This need not be bureaucratic; half a page suffices. Its purpose is to prevent the slow drift in which the question is quietly edited after the data arrive so that whatever happened becomes the intended result. Exploratory analysis remains legitimate, but it should be labelled as exploration, and confirmatory claims should rest on data not used to invent the claim.

Finally, a question should be revisable for stated reasons. If the pilot shows the effect is far smaller than expected, narrowing the range or changing the question is good judgement, not failure, and the reason belongs in the final report.

> **Misconception:** A good research question must be completely original, and a project that confirms a known law has failed. In practice, most sound projects extend, replicate, or stress-test known results in a new range or with a new method. The scientific content lies in whether the method could have disagreed with expectation and whether uncertainties are honestly quantified. A second error is treating a broad theme ("energy", "waves", "climate") as a question. Without a named variable, range, measured quantity, and comparison, no dataset can answer it, and the project drifts until the deadline chooses a question by default.

## Worked examples

**Example 1 — Predicting the effect size.** A pendulum length changes from L = 0.25 m to L = 1.00 m. With g = 9.81 m/s², the periods are T = 2π√(0.25/9.81) ≈ 1.00 s and T = 2π√(1.00/9.81) ≈ 2.01 s. The effect, about 1.01 s, dwarfs a hand-timing uncertainty of roughly 0.15 s over a single cycle, and timing 20 cycles reduces the per-period timing error to about 0.15/20 ≈ 0.008 s. The question is easily feasible; the interesting challenge is systematic error in measuring L to the bob's centre of mass.

**Example 2 — Repetitions for a target precision.** Single cooling-rate measurements scatter with σ = 0.80 °C/min, and the mean must be known to a standard error of 0.20 °C/min. From σ_mean = σ/√n, n = (σ/σ_mean)² = (0.80/0.20)² = 16 measurements. If each measurement takes 4 minutes including setup, the data collection alone needs about 64 minutes, before calibration and analysis. That time estimate belongs in the proposal, not in a later excuse.

**Example 3 — Scoring candidate questions.** Three candidate projects are scored out of 5 for effect size relative to noise, equipment availability, and analysis readiness. Project A scores 5, 2, 3 (total 10); project B scores 3, 5, 5 (total 13); project C scores 4, 4, 2 (total 10). Project B is the rational choice despite the smallest effect, because it can actually be completed and analysed. Scores are judgement aids, not measurements; their value is forcing the trade-offs into the open where they can be argued with.

## Exercises

1. Rewrite "Investigate friction" as a testable question naming system, variables, range, and comparison.
2. A pendulum has L = 0.36 m. Compute its small-angle period and frequency with g = 9.81 m/s².
3. An effect is Δ = 0.45 units and single-measurement scatter is σ = 0.90 units. How many repetitions give σ_mean = 0.15 units? What is Δ/σ_mean?
4. A thermometer resolves 0.5 °C and has a calibration bias of +0.8 °C. Which problem does averaging many readings fix, and which does it not?
5. A project needs 12 conditions with 5 repetitions each, at 3 minutes per run plus 30 minutes of setup and calibration. Estimate total bench time.
6. State one way to make a pendulum project more original without new equipment, and identify where model and measurement might disagree.

### Solutions

1. Example: "For a wooden block sliding on a horizontal surface at speeds between 0.2 m/s and 1.0 m/s, how does kinetic friction force depend on normal load between 2 N and 10 N, and is the ratio F/N constant within 10 percent?" System, variables, ranges, and comparison are all explicit.
2. T = 2π√(0.36/9.81) = 2π × 0.1916 ≈ 1.20 s. Frequency f = 1/T ≈ 0.83 Hz.
3. n = (0.90/0.15)² = 36 repetitions. Δ/σ_mean = 0.45/0.15 = 3, a three-standard-error effect.
4. Averaging reduces random scatter, including rounding noise from limited resolution, roughly as 1/√n. It does nothing to the +0.8 °C calibration bias, which shifts every reading and therefore the mean by the same amount. Bias requires calibration against a reference.
5. Runs: 12 × 5 = 60 runs × 3 min = 180 min, plus 30 min setup gives 210 min, or 3.5 hours of bench time, excluding analysis and writing.
6. Extend to large release angles, for example 10° to 60°, where the small-angle formula increasingly underpredicts the period. The disagreement grows with amplitude, so the project tests the model's domain rather than merely confirming it where it is exact.

## Essay prompts

1. "A research question is a contract between curiosity and evidence." Discuss what each side of the contract must supply, using one feasible and one infeasible example question.
2. Replication is sometimes dismissed as unoriginal. Argue for or against its value in independent research, distinguishing replication of a result from repetition of a procedure.
