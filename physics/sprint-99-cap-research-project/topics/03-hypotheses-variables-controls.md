# Topic 3 — Hypotheses, Variables, and Controls

A question asks; a hypothesis predicts. The hypothesis is the project's stake in the ground: a specific, falsifiable statement of what the data should show if a particular model or mechanism is correct. Around it sits the experimental logic of variables and controls — what will be changed, what will be measured, what will be held fixed or monitored, and what alternative explanations must be excluded before the hypothesis can claim support.

## Hypotheses that can lose

A hypothesis earns its place by being able to lose. "Period depends on length" can hardly lose; almost any data are compatible with some dependence. "T² is proportional to L with slope 4π²/g, within 2 percent, for release angles below 10 degrees" can lose in several informative ways: the graph might curve, miss the origin, or give the wrong slope. Each failure mode points at a different physical cause — amplitude effects, a length offset, or a wrong model — which is exactly what makes the hypothesis useful.

The null hypothesis is the formal rival: no effect, no dependence, no difference beyond noise. Statistical tests are usually framed as asking how surprising the data would be if the null were true. This framing disciplines interpretation. A measured difference between two conditions means little until it is compared with the scatter expected from noise alone. If two groups each have standard deviation σ = 1.2 units with n = 18 measurements per group, the standard error of the difference of means is

$$ σ_diff = σ√(2/n) = 1.2 × √(2/18) = 0.40 units $$

so an observed difference of 0.5 units is only 1.25 standard errors — well within what noise produces — while a difference of 1.2 units is three standard errors and deserves attention. The hypothesis, the null, and the noise estimate together decide in advance what size of result would count as evidence.

Hypotheses should also state direction and magnitude where theory provides them. A prediction of sign alone ("friction increases with load") is weaker than a prediction of proportion ("friction force is proportional to normal load, ratio constant within 10 percent"), and both are weaker than a numerical prediction with uncertainty. Stronger predictions are riskier and therefore more informative when they survive. Where theory is silent about magnitude, an exploratory study is honest work if labelled as such.

## Variables: independent, dependent, controlled, confounding

The independent variable is what the researcher sets: pendulum length, applied voltage, release height, a parameter in a simulation. The dependent variable is what is measured in response: period, current, stopping distance. Controlled variables are held fixed by design: bob mass, release angle, surface material. Confounding variables are the dangerous ones: quantities that vary along with the independent variable and also affect the dependent variable, offering a rival explanation for any observed pattern.

Confounding is subtle because it often enters through procedure rather than physics. Suppose longer pendulums are always measured later in the session, and the timing method drifts as the operator tires; length and fatigue then vary together, and a spurious trend can appear or a real one can be masked. Suppose hot liquids are always tested in a different container from cold ones; container and temperature are confounded. The defence is to think, for every planned comparison, "what else differs between these conditions?" and to eliminate, balance, or measure each answer.

Some variables cannot be held fixed and must instead be monitored: room temperature during a cooling experiment, supply voltage during a long run, humidity for friction measurements. Monitoring converts a potential confound into data that can be checked for correlation with the results. A variable that is neither controlled nor monitored is a hole in the design through which alternative explanations will later walk.

Operational definitions pin variables to procedures. "Length" for a pendulum means distance from pivot to bob centre of mass, measured with the string under load, not the nominal string length from a packet. "Temperature of the liquid" means the reading of a specified sensor at a specified depth after stirring, not a vague bulk property.

## Controls, randomisation, and blocking

A control condition provides the comparison that isolates the effect of interest: the same setup with the treatment absent, the same liquid without insulation, the same circuit with the component replaced by a wire. Controls answer the question "compared with what?" Every claim of an effect is implicitly a comparison, and an explicit control makes the comparison fair by holding everything else as equal as possible.

Randomisation breaks the link between condition and nuisance variables that cannot be controlled. Running conditions in random order means drift, fatigue, and warming equipment are spread across conditions rather than aligned with them. Randomisation does not remove drift; it converts a potential systematic bias into additional random scatter, which statistics can handle honestly. Where a known nuisance factor has levels — different days, different operators, different benches — blocking runs every condition within each level, so comparisons are made inside blocks where the nuisance is constant.

Replication is the repetition of measurements under nominally identical conditions, and it is what makes noise estimable. Without replication there is no scatter, no standard error, and no way to distinguish effect from luck. Replication must be genuine: re-reading the same display five times is one measurement copied, not five measurements. Genuine replicates reset the system — re-release the pendulum, re-mix the liquid, re-seat the component — so that the full procedure's variability is sampled.

Factorial designs vary two or more independent variables together in a grid. Three lengths crossed with four masses give 12 conditions; five replicates each give 60 runs. The factorial structure reveals interactions — whether the effect of length depends on mass — that one-variable-at-a-time designs cannot see, and it uses runs efficiently because every run informs both variables. The grid must be completed as planned, or the analysis inherits holes where comparisons were needed.

## Calibration and the chain of trust

Every measurement rests on calibration: comparison against a reference whose value is trusted. A ruler is checked against a standard length, a balance against known masses, a timer against a known frequency. Calibration typically reveals an offset, a scale error, or both, summarised by a correction relation such as

$$ x_true = a + b x_read $$

If a thermometer reads 0.8 °C in melting ice and 100.6 °C in boiling water at standard pressure, then a = −0.8 and b = 100/(100.6 − 0.8) ≈ 1.002, so a reading of 50.0 °C corrects to −0.8 + 1.002 × 50.0 ≈ 49.3 °C. Corrections of this size matter when the effect under study is a few degrees. Calibration before and after a run also bounds drift during the run, turning an unknown into a stated uncertainty.

The chain of trust extends to software: a simulation needs test cases with known answers, conservation checks, and convergence studies, as Topic 4 develops. Trust is a property of checks performed and recorded, not of the instrument itself.

> **Misconception:** Controlling variables means listing them in a table headed "controlled variables", after which they can be forgotten. A variable is controlled only by a procedure that actually holds it fixed or by monitoring that proves it stayed fixed. A second error is treating replication as copying: repeated readings of an unchanged system underestimate noise and inflate confidence. A third is believing randomisation is unnecessary when the researcher is careful. Care does not remove drift or expectation effects; random order and, where feasible, blinded measurement do.

## Worked examples

**Example 1 — Is the difference real?** Two insulation materials are compared by cooling rate. Each group has n = 25 trials with σ = 0.50 °C/min. The standard error of the difference is 0.50 × √(2/25) = 0.50 × 0.283 ≈ 0.14 °C/min. The observed difference in means is 0.35 °C/min, which is 0.35/0.14 = 2.5 standard errors. That is suggestive evidence of a real difference, though a careful report also checks for confounding, such as one material always being tested with hotter starting liquid.

**Example 2 — Designing a factorial grid.** A rolling-ball project varies release height at 4 levels and surface at 3 levels, with 6 replicates per condition. Total runs: 4 × 3 × 6 = 72. At 90 seconds per run including reset, bench time is 72 × 1.5 = 108 minutes, plus setup. If that exceeds the session, the honest options are fewer levels, fewer replicates with a stated loss of precision, or two sessions with blocking by day — not quietly dropping inconvenient conditions mid-run.

**Example 3 — Calibration correction.** A balance reads 0.3 g with nothing on it and 100.9 g for a 100.0 g reference mass. The correction is m_true = (m_read − 0.3) × 100.0/(100.9 − 0.3) = (m_read − 0.3) × 0.994. A reading of 50.3 g corrects to 50.0 × 0.994 = 49.7 g. Ignoring calibration would bias every mass high by roughly 0.6 g at this level, a 1.2 percent error that no amount of replication would remove.

## Exercises

1. State a falsifiable hypothesis, with magnitude and domain, for a project on how a ball's bounce height depends on drop height.
2. Two groups have σ = 2.0 units and n = 32 each. Compute σ_diff. An observed difference is 0.9 units: how many standard errors is that?
3. A project varies liquid volume at 5 levels and container material at 2 levels, 4 replicates each. How many runs in total?
4. Identify a likely confound in testing whether plant growth depends on light colour when each colour is tested in a different room, and propose a fix.
5. A sensor reads 2.0 units at a true value of 0 and 52.0 units at a true value of 50.0. Find the correction relation and correct a reading of 27.0.
6. Explain why re-reading the same thermometer display five times is not five replicates, and what a genuine replicate would involve.

### Solutions

1. Example: "For drop heights between 0.20 m and 1.50 m onto a fixed hard surface, bounce height is proportional to drop height with ratio 0.65 ± 0.05, independent of height within that range." It can fail by curvature, wrong ratio, or height-dependent ratio.
2. σ_diff = 2.0 × √(2/32) = 2.0 × 0.25 = 0.50 units. The difference is 0.9/0.50 = 1.8 standard errors: weak evidence, compatible with noise at roughly the few-percent level of surprise.
3. 5 × 2 × 4 = 40 runs.
4. Room is confounded with colour: temperature, humidity, and ambient light differ between rooms. Fix by testing all colours in one room with separated enclosures, or by rotating colours among rooms across blocks so colour and room are no longer aligned.
5. Offset a = −2.0 in reading terms; scale b = 50.0/(52.0 − 2.0) = 1.00. Correction: x_true = x_read − 2.0. A reading of 27.0 corrects to 25.0 units. This sensor has a pure offset error.
6. The system state is unchanged, so the readings share every error source and their scatter reflects only display rounding. A genuine replicate resets the system: remove and reinsert the thermometer, re-stir, allow re-equilibration, then read again, sampling the full procedure's variability.

## Essay prompts

1. "A hypothesis that cannot lose cannot win either." Discuss with examples of weak and strong hypotheses for the same system.
2. Randomisation converts systematic bias into random scatter. Explain the mechanism, and discuss when blocking is preferable to pure randomisation.
