# Topic 8 — Experimental Design

Instrumentation answers how to measure; experimental design answers what measurement would decide the question. A beautifully instrumented experiment that confounds two variables, lacks a control, or cannot distinguish the hypothesis from its rivals produces precise ambiguity. Design begins before apparatus: with a stated question, rival explanations, and an explicit account of what outcome would support each. The topics of this sprint — sensors, conditioning, noise, acquisition, vacuum, cryogenics — become design choices inside that frame, each with an error budget attached.

## Question, hypothesis, and controls

A testable hypothesis makes a prediction that could fail. "Temperature affects the rate" is a topic; "the rate doubles for each 10 K rise between 300 K and 340 K, following an exponential in inverse temperature" is a hypothesis with quantitative content. Design then asks what else could produce the predicted pattern. **Confounding variables** change together with the variable of interest: heating a sample also expands it, dries it, and drifts the sensor. **Controls** hold confounders fixed, measure them, or vary them independently. A control sample identical except for the treatment, a blank run with the effect absent, and a calibration run with a known effect are the three classic companions of every measurement run. An experiment without a blank does not know its own background; without a known-signal check, it does not know its own sensitivity.

Randomisation and blinding, borrowed from clinical trials, apply wherever human judgement or slow drift can bias results. Randomising the order of conditions converts drift from a systematic trend into added scatter that averaging handles honestly. Blinding the analyst to condition labels until the analysis procedure is frozen prevents unconscious tuning toward the expected answer. In automated physics experiments the equivalents are interleaved measurements — alternating signal and background rapidly so drift affects both equally — and analysis cuts fixed before looking at the signal region. The principle is one: arrange matters so that the ways you could fool yourself are blocked by procedure, not by resolve.

## Uncertainty budget and sensitivity

Every design should carry an **uncertainty budget**: a table of error sources, each estimated, classified as random or systematic, and combined appropriately. Random errors shrink with repetition; systematic errors do not, and usually dominate final accuracy. The budget tells the designer where effort pays. If sensor calibration contributes 2 percent systematic uncertainty, averaging a million readings to 0.01 percent statistical precision is theatre. Conversely, if counting statistics dominate, a better calibration changes nothing until more data exist. Sensitivity analysis — how much the conclusion moves when each input moves within its uncertainty — is the budget in action.

Propagation of uncertainty follows rules worth internalising. For a result that is a sum or difference, absolute uncertainties add in quadrature if independent. For products and quotients, fractional uncertainties add in quadrature. For a power, fractional uncertainty multiplies by the exponent: a quantity depending on length cubed inherits three times the fractional uncertainty of the length. Correlations complicate all of this: errors shared between measurements cancel in ratios and differences, which is why differential and ratiometric designs are powerful. Measuring a sample against a reference in the same apparatus, at the same time, cancels drift, calibration, and environmental terms that would each need separate control.

$$ (Δy/y)² = (Δa/a)² + (Δb/b)² for y = a × b, independent errors $$

Statistical design includes deciding sample size in advance. The standard error of a mean falls as σ/√N, so halving uncertainty quadruples the required data. Detecting an effect of size δ against scatter σ requires roughly N of order (σ/δ)² measurements for marginal significance, and several times that for confidence. Computing this before data taking distinguishes an experiment that can decide its question from one that will end in a shrug. It also disciplines stopping: deciding when to stop based on peeking at significance inflates false positives, a subtle failure that pre-registered plans prevent.

## Systematics, artefacts, and cross-checks

Systematic errors are the historical killers of beautiful results. Their defence is **cross-checks**: measuring the same quantity by an independent method, reversing a field or swapping components to flip the sign of the effect while leaving artefacts unchanged, varying a parameter that should not matter and verifying that it does not. If the result changes when cable routing changes, the result was cable routing. Null tests — configurations where the true effect must vanish — are especially revealing: any signal there is artefact, measured in situ. The shorted-input noise test, the blank run, the rate-of-rise vacuum test, and the blocked-beam background are all null tests wearing different clothes.

Artefacts also enter through analysis. Selection cuts tuned on the data bias results toward fluctuations that pass; fitting flexible models to noise manufactures structure; discarding outliers by eye deletes inconvenient truth. Pre-specifying analysis, testing pipelines on simulated data with known truth, and reporting results with and without contested choices are the standard protections. Reproducibility within the laboratory — a second person, a rebuilt apparatus, a different sensor — catches what introspection misses. The question to ask of any result is not "is it significant?" but "what would make this wrong, and have we tested that?"

## Documentation and the laboratory record

An experiment that cannot be reconstructed cannot be trusted, including by its author six months later. The laboratory record should capture, contemporaneously: apparatus configuration and settings, calibrations and their dates, environmental conditions, raw data locations, anomalies and interventions, and the reasoning behind changes. Modern acquisition systems log settings automatically if configured to; the human contribution is noting what the system cannot know — the bumped table, the swapped cable, the suspicious smell, the reason a run was aborted. Metadata discipline from Topic 5 is design, not clerical work: it determines whether data remain interpretable.

Design also includes safety and failure planning from the start, not as an afterthought: pressure vessels and vacuum chambers, cryogen handling, electrical isolation, interlocks that shut down on fault, and behaviour on power loss. An experiment that fails safely and preserves its data is better designed than a marginally more sensitive one that destroys samples, apparatus, or records on its first fault. Ethical design extends to honest reporting: all runs accounted for, uncertainties stated with their basis, negative results reported with the same care as discoveries. The literature's file drawer of unpublished nulls distorts everyone's priors; a well-designed experiment publishes its answer whichever way it falls.

Finally, design is iterative. Pilot measurements estimate magnitudes, noise, and timescales before committing to full runs. A pilot that reveals the signal is ten times smaller than hoped has saved the experiment, not failed it. Build the smallest version that tests the riskiest assumption first — sensor sensitivity, background level, sample stability — and let each stage earn the next. This ordering, cheapest decisive test first, is the practical core of experimental method, and the thread connecting every topic in this sprint.

> **Misconception:** Good experimental design is mostly statistics applied after data taking, and a significant result validates the design. Design decisions — controls, blanks, randomisation, interleaving, calibration, null tests — determine what data can mean, and no analysis recovers information the design failed to capture or removes a confound built into the procedure. Significance computed on a confounded design measures the confound precisely.

## Worked examples

**Example 1 — Uncertainty budget.** A density measurement divides mass, known to 0.10 percent, by volume from three length measurements each known to 0.20 percent. Fractional volume uncertainty is √3 × 0.20 ≈ 0.35 percent. Density uncertainty is √(0.10² + 0.35²) ≈ 0.36 percent. Improving the balance tenfold changes the total negligibly; improving length measurement is where effort pays.

**Example 2 — Sample size.** Individual measurements scatter with σ = 4.0 units. An effect of 1.0 unit is sought. The standard error reaches 0.50 units, half the effect, at N = (4.0/0.50)² = 64 measurements. Reaching standard error 0.25 units, a four-standard-deviation detection if the effect is real, needs N = 256. Designing for 20 measurements guarantees an inconclusive result.

**Example 3 — Interleaving against drift.** An apparatus drifts by 1.0 percent per hour. Measuring all signal runs for one hour, then all background runs for one hour, biases the difference by about 1.0 percent. Alternating signal and background every minute makes drift nearly common to both; residual bias is of order the drift within one cycle, about 1.0 percent × (2 minutes/60 minutes) ≈ 0.033 percent, thirty times smaller, with no better apparatus.

## Exercises

1. A result y = a²/b, with a known to 1.0 percent and b to 2.0 percent, independent. Find fractional uncertainty in y.
2. Measurements scatter with σ = 6.0. How many are needed for standard error 0.50? For standard error 0.25?
3. A quantity is measured as 10.0 ± 0.30 (random) with an additional calibration systematic of ±0.40. After averaging 100 times more data, what is the total uncertainty, combining in quadrature?
4. Identify the confound: a study finds plants grow faster under a new lamp, but the lamp also warms the growth chamber by 3 K. Design controls that separate light from heat.
5. A detector measures a rate of 120 counts per second with background 100 counts per second, each counted for 100 s. Estimate net rate and its statistical uncertainty, using √N counting errors.
6. Why does swapping two components and checking that the result is unchanged constitute a stronger test than repeating the measurement unchanged?

### Solutions

1. Fractional uncertainty: √((2 × 1.0)² + 2.0²) = √(4 + 4) = √8 ≈ 2.8 percent. The squared term doubles its contribution.
2. N = (σ/standard error)². For 0.50: (6.0/0.50)² = 144. For 0.25: (6.0/0.25)² = 576. Halving the error quadruples the data.
3. Random part falls by √100 = 10, to 0.030. Total = √(0.030² + 0.40²) ≈ 0.40. The systematic floor dominates; more averaging is wasted until calibration improves.
4. Heat is confounded with light. Controls: a comparison lamp matched in heating but differing in spectrum, active temperature regulation of both chambers, or a factorial design varying light and temperature independently. Measure chamber temperature in all arms.
5. Counts: signal-plus-background 12000, background 10000, net 2000 counts in 100 s, net rate 20 per second. Uncertainty in net counts = √(12000 + 10000) = √22000 ≈ 148 counts, so net rate uncertainty ≈ 1.5 counts per second. Background subtraction adds noise even when background is known on average.
6. Repetition unchanged reproduces the same systematic errors and only reduces random scatter. Swapping changes which physical component occupies each role; artefacts tied to a component move or change sign, while a true effect of the arrangement stays. Agreement after swapping therefore tests systematics that repetition cannot touch.

## Essay prompts

1. Design an experiment to test a quantitative hypothesis of your choice, including controls, blanks, randomisation or interleaving, an uncertainty budget, sample-size reasoning, and null tests. State what outcome would falsify the hypothesis.
2. "Systematic errors, not statistics, limit most mature measurements." Discuss with examples from this sprint, explaining how cross-checks, reversals, and independent methods expose systematics that repetition cannot.
