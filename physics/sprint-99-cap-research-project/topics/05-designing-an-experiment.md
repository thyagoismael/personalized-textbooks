# Topic 5 — Designing an Experiment

Experiment design translates a question, hypothesis, and model into physical operations that produce interpretable data. The design decisions — which levels of the independent variable, how many repetitions, in what order, measured how, with what checks — determine the quality of everything that follows. Analysis cannot create information the design failed to collect.

## Choosing levels and ranges

The independent variable should span a range wide enough that the predicted effect changes by much more than the noise, yet narrow enough that the apparatus and model remain valid. Levels are usually spaced evenly when the expected relation is linear, and geometrically — doubling each time — when the variable spans orders of magnitude or the relation is a power law. Masses of 50, 100, 200, and 400 g are geometrically spaced; on a logarithmic axis they are evenly spaced, which suits testing whether an effect scales as a power of mass.

The number of levels trades shape information against repetitions. Two levels can establish a difference but cannot detect curvature. Three levels can hint at curvature. Five or more levels trace a shape but divide the run budget. For a fixed total of, say, 60 runs, the choice between 6 levels × 10 replicates and 12 levels × 5 replicates depends on the question: testing a predicted straight line favours more levels to expose curvature, while estimating a mean precisely at each of a few conditions favours replicates. There is no universal optimum; there is only a stated reasoning that matches the hypothesis.

Extreme levels deserve suspicion. The largest angle, highest temperature, or fastest speed is where apparatus saturates, models break, and safety margins shrink. Including one deliberately extreme condition can be valuable precisely to map the breakdown, but it should be a decision, not an accident, and the analysis plan should say in advance whether extreme points are part of the main fit or reported separately. Quietly deleting an extreme point after seeing that it spoils a fit is not design; it is editing.

## Repetitions, order, and session structure

Repetition count follows from the noise and the required precision, as in Topic 1: n = (σ/σ_target)² for a mean. Pilot data supply σ. If the required n is impractical, the levers are reducing σ by better technique, increasing the effect by widening the range, or relaxing the precision target with the consequence stated. Pretending the precision is adequate with too few repetitions is the one option that is not available to an honest design.

Order of runs should be randomised or systematically balanced, for the confounding reasons of Topic 3. A simple robust pattern is to randomise within blocks: each block contains every condition once, in random order, and blocks repeat until the replication target is met. Blocking also creates natural checkpoints — after each block, the data can be inspected for apparatus problems while there is still time to fix them, without the inspection biasing which conditions get measured.

Sessions impose structure. Warm-up effects are real: electronics drift until they reach thermal equilibrium, liquids stratify, operators improve with practice. A protocol that discards or separately labels warm-up runs, allows equilibration time after each change of condition, and schedules calibration checks at the start, middle, and end of a session converts these nuisances into bounded uncertainties. The time budget must include them. A design requiring 72 runs at 90 seconds each is 108 minutes of runs; with equilibration, calibration, and failures, a realistic session plan is closer to three hours.

## Measurement choices

Every measured quantity needs an instrument whose range, resolution, and accuracy match the job. Resolution is the smallest displayed step; accuracy is closeness to the true value after calibration; precision is repeatability. A digital display with many digits advertises resolution only. The design question is which error dominates: if timing a pendulum by hand carries 0.15 s of reaction uncertainty, a stopwatch resolving 0.01 s is not the limiting factor, and timing 20 cycles — dividing the reaction error by 20 — improves the period estimate far more than a fancier stopwatch.

Indirect measurement often beats direct measurement. Period from total time over many cycles, density from mass and volume, speed from distance and time, and g from the slope of T² against L all average or combine quantities in ways that suppress particular errors. The slope method is especially powerful: a constant offset error in length shifts the intercept of the T²–L graph but leaves the slope, and therefore g, nearly untouched. Designing the analysis into the measurement — choosing the plot before collecting data, as Topic 1 urged — is a hallmark of strong experimental design.

Sensor placement and sampling deserve explicit decisions. A temperature sensor near a container wall reads a different liquid from one at the centre; a light sensor saturates at high intensity and reports a clipped, falsely constant value. Sampling rate must resolve the phenomenon: recording a 2 Hz oscillation at 3 samples per second aliases it into a fictitious slower pattern. As a rule, sample at least ten times faster than the fastest variation of interest, and check raw traces, not only summary statistics, for clipping and dropouts.

## The pilot and the protocol

The pilot study, introduced in Topic 1 as a question-sharpener, is also where the protocol is debugged. A protocol is the written, step-by-step procedure: setup, calibration, condition sequence, what is recorded, in what units, with what file naming, and what constitutes a failed run that must be repeated or flagged. Writing it before final data collection, and revising it during the pilot with changes logged, ensures that the final dataset was produced by one consistent method. If two people, or the same person on two days, follow the protocol, they should produce comparable data.

Failure criteria belong in the protocol: a run is invalid if the bob strikes the stand, if the sensor saturates, if the liquid is spilled. Deciding these criteria in advance, in physical terms rather than by whether the result looks odd, prevents outcome-based exclusion. Flagged runs stay in the record with their flags; analysis may exclude them by the pre-stated rule, and the report states how many were excluded and why.

Safety is a design constraint, not an afterthought. Electrical work in an independent project should use battery-powered, low-voltage circuits; mains electricity, high pressures, intense light sources, and projectile energies beyond trivial levels have no place in an unsupervised design. Masses that swing or fall need secure attachment and a clear zone. Hot liquids need handling procedures and containers rated for the temperature. A design that cannot be made safe at the available scale must be rescaled or replaced, however interesting the question.

> **Misconception:** Good design means measuring everything as precisely as possible. In reality, precision beyond the point where another error dominates is wasted effort, and effort is a finite budget. The skill is identifying the dominant uncertainty and attacking that. A second error is treating the pilot as wasted time because its data are excluded. The pilot is where the design earns its quality; excluding its data protects the final dataset from a changing procedure. A third error is believing a protocol constrains creativity. It constrains inconsistency, which is what allows creative interpretation to rest on trustworthy data.

## Worked examples

**Example 1 — Timing strategy.** A pendulum period is near 1.00 s. Hand timing has reaction uncertainty about 0.15 s at start and stop combined. Timing one cycle gives period uncertainty near 0.15 s, or 15 percent: useless. Timing 20 cycles takes about 20.0 s with the same 0.15 s uncertainty, giving period uncertainty 0.15/20 ≈ 0.008 s, under 1 percent. Timing 50 cycles improves this to 0.003 s, but amplitude decay and counting errors grow; 20 cycles is a reasoned compromise, and the reasoning belongs in the report.

**Example 2 — Levels versus replicates.** A budget of 60 runs must test whether stopping distance is proportional to release height. Option A: 6 heights × 10 replicates. Option B: 12 heights × 5 replicates. If single-run scatter is σ = 4 cm, the standard error of each mean is 4/√10 ≈ 1.3 cm under A and 4/√5 ≈ 1.8 cm under B. Option B traces shape and curvature better; option A pins each height more precisely. Since the hypothesis concerns proportionality — a shape claim — B is the better match, provided 1.8 cm precision still resolves the predicted changes between adjacent heights.

**Example 3 — Slope method robustness.** Periods are measured at lengths 0.30, 0.50, 0.70, and 0.90 m, but every length is overestimated by 0.01 m because the bob radius was double-counted. Plotting T² against recorded length gives a line whose intercept shifts, but whose slope remains 4π²/g ≈ 4.024 s²/m, so g from the slope is essentially unaffected. A single-length calculation g = 4π²L/T² would inherit the full length error: at L = 0.30 m, a 0.01 m error is 3.3 percent in g. Design choices decide which errors matter.

## Exercises

1. Choose levels for testing whether cooling rate depends on liquid volume between 50 mL and 800 mL, using geometric spacing with 5 levels.
2. Pilot scatter is σ = 0.60 units and the target standard error per condition is 0.15 units. How many replicates per condition? If there are 8 conditions at 2 minutes per run, estimate run time.
3. A sensor saturates at 1000 units and readings at the brightest condition cluster at exactly 1000. What is happening and what design change fixes it?
4. An oscillation has frequency 5 Hz. What minimum sampling rate follows the ten-times rule, and what goes wrong at 8 samples per second?
5. State failure criteria, in physical terms, for a rolling-ball stopping-distance experiment.
6. Why does timing many cycles improve period precision but eventually stop helping? Name two growing error sources.

### Solutions

1. Geometric spacing with ratio (800/50)^(1/4) = 16^(1/4) = 2 gives 50, 100, 200, 400, 800 mL. Equal ratios suit power-law scaling and cover the range evenly on a log axis.
2. n = (0.60/0.15)² = 16 replicates per condition. Total runs 8 × 16 = 128, at 2 minutes each 256 minutes, over four hours of runs alone. The design likely needs a wider effect, better technique, or a relaxed target.
3. The sensor is clipping: true values above 1000 are reported as 1000, biasing the mean low and destroying scatter information. Fixes include reducing intensity, increasing sensor distance, adding attenuation, or choosing a sensor with a higher range, verified in the pilot.
4. At least 50 samples per second. At 8 samples per second the 5 Hz signal aliases, appearing as a fictitious lower-frequency pattern, because sampling is below twice the signal frequency.
5. Examples: the ball leaves the track or strikes an obstacle; the release mechanism imparts a visible push; the distance marker is disturbed before reading. Criteria refer to physical events, not to the measured value being surprising.
6. Reaction-time error is fixed while total time grows, so its relative effect falls as 1/(number of cycles). Eventually amplitude decay changes the period slightly through the amplitude correction, and counting errors or drift in conditions accumulate. The optimum balances the two.

## Essay prompts

1. "Analysis cannot create information the design failed to collect." Discuss with reference to levels, replicates, and confounding.
2. Compare direct and indirect measurement strategies for one quantity, analysing which errors each strategy suppresses and which it amplifies.
