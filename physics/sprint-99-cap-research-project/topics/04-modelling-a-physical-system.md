# Topic 4 — Modelling a Physical System

A model is a deliberate simplification: a set of equations that keeps the mechanisms believed to matter and discards the rest. Modelling is one of the two great routes in independent research, alongside experiment, and most strong projects use both — a model to predict and interpret, an experiment to test. The aim is not a model true in every detail, which does not exist, but one whose failures are informative.

## Building from principles

Model building starts by naming the system, the state variables, and the mechanisms. For a cooling liquid, the state is its temperature T(t); the mechanism is heat loss proportional to the temperature difference from the surroundings. That single assumption gives Newton's law of cooling,

$$ dT/dt = −k(T − T_env) $$

with solution T(t) = T_env + (T_0 − T_env)e^(−kt). The model has one parameter, k, which bundles surface area, insulation, and stirring into a single rate constant. Its assumptions are visible and therefore criticisable: the liquid is well mixed, the surroundings stay at fixed temperature, k does not itself depend on temperature, and evaporation is neglected. Each assumption suggests both a control for the experiment and a regime where the model should fail.

Conservation laws and force balances are the usual engines. A falling object with quadratic air resistance obeys m dv/dt = mg − cv², balancing weight against drag. A damped oscillator obeys m d²x/dt² + b dx/dt + κx = 0, balancing inertia, damping, and restoring force. Terms are added when a mechanism matters at the scale of interest and omitted, with reasons stated, when it does not; an unmentioned omission becomes a hidden assumption readers cannot challenge.

Parameters divide into those measured independently, those taken from literature, and those fitted to the data under study. The distinction matters for honesty. A model whose every parameter was fitted to the same data it then "predicts" has demonstrated flexibility, not correctness. A model that predicts new data using parameters fixed elsewhere has passed a sterner test. Reports should state, for each parameter, where its value came from.

## Dimensional analysis and scaling

Dimensions are a free consistency check. Every term in an equation must share the same dimensions, and any proposed relation can be tested before numbers are inserted. The pendulum period T must be built from L (length) and g (length/time²); the only combination with dimensions of time is √(L/g), so T = C√(L/g) with C a pure number that theory or experiment must supply — 2π for small angles. Dimensional reasoning of this kind predicts scaling laws: doubling L multiplies T by √2 ≈ 1.41, whatever C is. Scaling predictions are often the most robust output of a model, surviving even when prefactors are uncertain.

Scaling also guides design: if drag scales as v², a speed range spanning a factor of ten spans a factor of one hundred in drag, probably more than the apparatus can handle. Thinking in scaling laws prevents ranges where nothing changes or everything saturates.

Order-of-magnitude estimation belongs in the same toolbox. Before modelling air resistance on a pendulum bob in detail, estimate it: a bob of radius 2 cm moving at 1 m/s experiences drag of roughly (1/2)ρC_dAv² ≈ 0.5 × 1.2 × 0.5 × 0.00126 × 1 ≈ 0.0004 N, against a weight near 1 N for a 100 g bob. Drag is a 0.04 percent effect on force, negligible for a 1 percent period measurement, though it still damps amplitude over many swings. Estimates like this decide which terms enter the model, with numbers rather than taste.

## Analytic and numerical solution

Analytic solutions — formulas — are preferred when available: they show parameter dependence explicitly, evaluate instantly, and make limiting cases transparent. The cooling solution shows at a glance that the temperature approaches T_env exponentially and that the half-life of the temperature excess is ln 2/k. Many real systems, however, have no closed-form solution, and numerical integration takes over: advance the state in small time steps using the differential equation.

The simplest scheme, Euler's method, updates y by y_new = y + dt × f(y). Its error is a modelling choice that must be quantified, not a detail to hide. For decay dy/dt = −0.5y with y(0) = 1, the exact value at t = 1 is e^(−0.5) ≈ 0.607. Euler with dt = 0.5 gives two steps of multiplying by (1 − 0.25) = 0.75, reaching 0.5625, about 7 percent low. Halving to dt = 0.25 gives 0.875⁴ ≈ 0.586, about 3 percent low. The error roughly halves when the step halves, as expected for a first-order method, and a convergence study — repeating with smaller steps until the answer stabilises to the needed precision — is the standard proof that numerical error is under control. Better schemes reach high accuracy with larger steps, but the obligation to demonstrate convergence is unchanged.

Numerical models also need sanity checks that no theorem provides: conservation of energy or momentum where the physics demands it, correct behaviour in limits where analytic answers exist, and insensitivity to irrelevant choices such as step size or grid resolution. A simulation that has not passed such checks is an uncalibrated instrument, in the sense of Topic 3.

## Confronting the model with data

A model meets data through residuals: the differences between measured and predicted values, examined as a pattern, not merely averaged away. Random residuals scattered around zero with size matching the measurement uncertainties indicate an adequate model. Structured residuals — a curve, a trend, a fan shape — indicate missing physics, even if the average residual is small. The root-mean-square residual summarises size; the residual plot reveals structure. Both belong in a report.

Fitting adjusts parameters to minimise disagreement, commonly by least squares: minimise Σ(residual_i)², or the weighted version Σ(residual_i/σ_i)² when uncertainties differ. The weighted sum at the best fit is the chi-square statistic of Topic 2, now judging a model rather than a set of prior results. Chi-square per degree of freedom near 1 means the model fits within the stated uncertainties. Much larger means the model is missing something or uncertainties are underestimated. Much smaller, suspiciously, can mean uncertainties were overestimated or the model has so many parameters that it is tracing noise.

Parameter count is therefore a cost: each added parameter improves fit mechanically, but the question is whether it improves understanding. A two-exponential cooling model with a physical story for the second term is progress; a five-parameter polynomial fitting the same curve proves nothing about mechanism. Prefer the simplest model whose residuals look like noise.

Finally, a model's domain must be stated. The small-angle pendulum formula, the linear cooling law, and the quadratic drag law each hold in a regime and fail outside it. A project that maps where a model breaks, and by how much, has produced knowledge even when the model itself is old. Prediction inside the fitted range is interpolation; prediction outside is extrapolation and should be flagged as the risk it is.

> **Misconception:** A model that fits the data well is therefore correct, and a simulation's output is evidence about nature. Fit alone shows consistency, not uniqueness: different mechanisms can produce similar curves, especially with several fitted parameters. Simulation output is evidence about the equations that were programmed; it becomes evidence about nature only through comparison with measurement. A related error is treating numerical error as negligible by default. An unconverged simulation can manufacture effects — artificial damping, spurious growth — that look exactly like physics until step size is varied.

## Worked examples

**Example 1 — Cooling prediction.** A liquid starts at T_0 = 80 °C in surroundings at T_env = 20 °C, with k = 0.05 per minute. After 20 minutes, T = 20 + 60e^(−0.05×20) = 20 + 60e^(−1) = 20 + 60 × 0.368 ≈ 42.1 °C. The temperature excess halves every ln 2/0.05 ≈ 13.9 minutes. If measurement after 20 minutes gives 48 °C instead, the model overestimates cooling, suggesting k is smaller in reality or the surroundings warmed during the run.

**Example 2 — Amplitude correction.** The pendulum period grows with release angle θ_0 approximately as T ≈ T_0(1 + θ_0²/16), with θ_0 in radians. For θ_0 = 0.40 rad (about 23 degrees), the correction factor is 1 + 0.16/16 = 1.010, a 1.0 percent increase. A pendulum with small-angle period 2.01 s then has period about 2.03 s. A project claiming 0.5 percent precision must either keep angles below about 0.28 rad or apply the correction.

**Example 3 — Residual judgement.** A model predicts stopping distances; residuals for five trials are +0.2, −0.3, +0.1, −0.2, +0.2 metres, with measurement uncertainty 0.25 m. The RMS residual is √((0.04 + 0.09 + 0.01 + 0.04 + 0.04)/5) = √(0.22/5) = √0.044 ≈ 0.21 m, comparable to the uncertainty, and signs alternate without pattern. The model is adequate at this precision. If instead residuals were +0.1, +0.2, +0.3, +0.4, +0.5 in order of increasing speed, the trend would indict the model despite a similar RMS.

## Exercises

1. Use dimensions to find how the period of a mass on a spring scales with mass m and spring constant κ (dimensions mass/time²).
2. A cooling system has k = 0.10 per minute. What is the half-life of the temperature excess? What fraction remains after 30 minutes?
3. Euler integration of dy/dt = −y, y(0) = 1, with dt = 0.5: compute y at t = 1 and compare with the exact e^(−1) ≈ 0.368.
4. Estimate drag on a sphere of radius 3 cm at 2 m/s, using (1/2)ρC_dAv² with ρ = 1.2 kg/m³ and C_d = 0.5. Compare with the weight of a 200 g sphere.
5. Residuals are −0.4, −0.2, 0.0, +0.2, +0.4 across increasing values of the independent variable. Compute the RMS and state what the pattern suggests.
6. A model fits 20 data points with chi-square 38. Compute chi-square per degree of freedom for a 2-parameter model and interpret.

### Solutions

1. T must have dimensions of time; m/κ has dimensions mass/(mass/time²) = time², so T ∝ √(m/κ). Quadrupling mass doubles period. The prefactor is 2π for the ideal spring.
2. Half-life = ln 2/k = 0.693/0.10 ≈ 6.9 minutes. After 30 minutes the fraction is e^(−3) ≈ 0.050, about 5 percent of the original excess.
3. Each step multiplies y by (1 − 0.5) = 0.5; two steps give y = 0.25 at t = 1, against the exact 0.368. Euler with this large step underestimates by about 32 percent, showing why convergence checks matter.
4. Area A = π(0.03)² ≈ 0.00283 m². Drag ≈ 0.5 × 1.2 × 0.5 × 0.00283 × 4 ≈ 0.0034 N. Weight = 0.200 × 9.81 ≈ 1.96 N. Drag is about 0.17 percent of weight: negligible for most purposes at this speed.
5. RMS = √((0.16 + 0.04 + 0 + 0.04 + 0.16)/5) = √(0.40/5) = √0.08 ≈ 0.28. The steady trend from negative to positive indicates systematic model error — for example a wrong slope — not random scatter.
6. Degrees of freedom = 20 − 2 = 18. Chi-square per degree of freedom = 38/18 ≈ 2.1. The model fits worse than the stated uncertainties allow: either physics is missing or uncertainties are underestimated by roughly a factor √2.1 ≈ 1.45.

## Essay prompts

1. "All models are wrong, but some are useful." Discuss what usefulness means operationally, using residuals, domain of validity, and parameter provenance.
2. A simulation reproduces a measured curve after two parameters are fitted to that same curve. What has been demonstrated, what has not, and what further test would strengthen the claim?
