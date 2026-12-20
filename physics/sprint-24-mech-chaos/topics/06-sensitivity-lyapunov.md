# 6. Sensitivity to Initial Conditions and Lyapunov Exponents

Edward Lorenz, rerunning a weather model in 1961, typed in initial values rounded from six decimals to three — a difference of about one part in a thousand — and watched the forecast diverge completely within weeks. The model was deterministic; the equations never changed. What changed was his understanding of what determinism buys you when nearby trajectories separate exponentially. This topic makes that separation quantitative: the **Lyapunov exponent** is the average exponential rate at which infinitesimally close trajectories diverge, and it converts "sensitive dependence" from a slogan into a predictability budget you can compute.

## Separation dynamics

Take a reference trajectory and a nearby one, initial separation δ₀ small. While separation remains small compared with the system's size, it evolves approximately as

$$δ(t) ≈ δ₀ e^(λt)$$

where λ is the (largest) Lyapunov exponent, in inverse time units. λ > 0: exponential divergence, the signature of chaos (given also boundedness and determinism). λ < 0: convergence, as near a stable fixed point or limit cycle (transverse direction). λ = 0: neutral, as along a limit cycle's phase direction, where a timing offset neither grows nor shrinks. A system has as many exponents as dimensions; the largest dominates separation and is usually the one reported. For a stable fixed point, exponents are the real parts of eigenvalues (Topic 2) — Lyapunov theory generalizes eigenvalue stability from fixed points to whole trajectories, including chaotic ones where no fixed point is nearby.

Two qualifiers keep the formula honest. First, δ(t) cannot exceed the attractor's size: exponential growth saturates once separation is comparable to the system scale, after which the two trajectories are simply uncorrelated points on the same attractor. The exponential law describes the small-δ regime only. Second, λ is a long-time average along a typical trajectory; local stretching rates fluctuate, sometimes contracting even in chaotic systems. Short-term divergence can be faster or slower than λ suggests.

## Worked check 1: predictability horizon

Rearrange δ(t) = δ₀ e^(λt) for the time to reach a tolerable error Δ: t_horizon ≈ (1/λ) ln(Δ/δ₀). The logarithm is the whole story: improving initial accuracy buys time only logarithmically.

Weather-like numbers: λ = 0.5 per day (error doubling time ln2/0.5 ≈ 1.4 days). Initial error δ₀ = 10⁻⁶ (relative), tolerance Δ = 0.1. Horizon = (1/0.5) × ln(10⁵) = 2 × 11.5 = 23 days. Improve measurements a thousandfold, δ₀ = 10⁻⁹: horizon = 2 × ln(10⁸) = 2 × 18.4 = 37 days. A thousandfold better instruments bought two weeks. That logarithmic stinginess is why weather forecasts improved through better models and data assimilation, yet a hard horizon near two weeks persists: it is set by λ, not by effort. Any vendor promising arbitrarily long deterministic forecasts of a chaotic system is selling something the exponent forbids; what improves instead is probabilistic forecasting — distributions, not trajectories.

Second check: λ = 0.9 per second (a strongly chaotic driven pendulum, Topic 8), δ₀ = 10⁻⁶ rad, Δ = 0.1 rad. Horizon = (1/0.9) ln(10⁵) ≈ 12.8 s. After that, knowing the equations exactly does not tell you where the bob is. But it does tell you the set it lives on (the attractor), its statistics, and short-term behaviour — prediction changes kind, not to nothing.

## Worked check 2: exponent for a map, computed by hand

For a one-dimensional map x_{n+1} = f(x_n), separation multiplies by |f'(x_n)| each step, so

$$λ = limit of (1/N) Σ ln|f'(x_n)|$$

averaged along the trajectory (per iteration). For the logistic map at r = 4 (Topic 7), this average equals ln 2 ≈ 0.693 per iteration: errors double each step on average. Start δ₀ = 10⁻⁶: after 10 steps δ ≈ 10⁻⁶ × 2¹⁰ ≈ 10⁻³; after 20 steps δ ≈ 10⁻⁶ × 2²⁰ ≈ 1.0, the whole interval. Twenty iterations of predictability from six-decimal initial data — you can verify the divergence numerically in Topic 7's exercises. For r = 3.9, numerical averaging gives λ ≈ 0.49 per iteration. For a stable fixed point of a map, |f'| < 1 and λ = ln|f'| < 0: at r = 2.5, fixed point x* = 0.6, f' = −0.5, λ = ln 0.5 ≈ −0.69 per iteration, errors halving each step. Same formula, both regimes: the exponent is the trajectory-averaged log-stretching.

## Measuring λ in practice, and its traps

From a model: integrate two nearby trajectories, periodically renormalize the separation back to δ₀ (recording growth factors) to stay in the linear regime, average log-growth per unit time. From data alone it is harder: reconstruct state space by time-delay embedding, find near neighbours, track their divergence. Traps: noise mimics divergence and inflates λ; short data sets give unstable estimates; nonstationarity (parameters drifting) violates assumptions. A reported positive λ from a short noisy series is a claim to interrogate, not a fact. Ask: how much data, what embedding, what noise level, does the estimate converge as data grows? The same scepticism applies to "chaos" claims in markets, brains, and ecosystems generally.

Also distinguish **sensitivity** from **instability of everything**: a chaotic attractor is stable as a set — trajectories stay on it, statistics are reproducible — while individual trajectories are unstable. Climate (statistics) can be predictable where weather (trajectory) is not, precisely because the attractor's shape is robust even though position on it is not. Confusing these two levels is the most common error in public discussion of chaos.

> **Misconception:** "Positive Lyapunov exponent means the system is random and nothing can be predicted." No: short-term prediction is excellent (that is how weather forecasts work at all), the attractor and its statistics are predictable indefinitely, and control is sometimes possible *because* of sensitivity — small, well-timed nudges have large effects (chaos control). What dies is only long-term point prediction from finite-precision initial data. Equally wrong: "with a perfect model and perfect measurements, prediction is unlimited" as practical advice — measurements have finite precision and λ > 0 converts any finite precision into a finite horizon, logarithmically.

## Exercises

1. λ = 0.3 per hour, δ₀ = 10⁻⁴, Δ = 0.05. Compute error doubling time and predictability horizon.
2. A system has λ = 1.2 per second. Initial separation 10⁻⁹. Separation after 5 s? After 15 s, and why is the second number not to be taken literally if the attractor size is order 1?
3. How much must δ₀ improve to extend the horizon by exactly one doubling time? By 10/λ time units?
4. Logistic map r = 2.8: fixed point, f' there, λ per iteration. Errors shrink or grow, by what factor per step?
5. A map has f'(x) = 2 everywhere (doubling map x → 2x mod 1). Compute λ. Starting δ₀ = 10⁻⁶, after how many iterations is δ ≈ 0.1?
6. Stable spiral eigenvalues −0.2 ± 3i: Lyapunov exponents? Limit cycle in 2D: signs of the two exponents? Explain the zero.
7. Weather λ = 0.5/day. Forecast error today is 1 unit; tolerance 16 units. Horizon? If initial error halves through better observations, new horizon?
8. Two trajectories on a chaotic attractor separate to attractor size and then sometimes come close again. Does that contradict λ > 0? Explain using saturation and folding.

## Solutions

1. Doubling time ln2/0.3 ≈ 2.31 h. Horizon = (1/0.3) ln(0.05/10⁻⁴) = 3.33 × ln 500 = 3.33 × 6.21 ≈ 20.7 h.
2. δ(5) = 10⁻⁹ e⁶ ≈ 10⁻⁹ × 403 ≈ 4.0×10⁻⁷. δ(15) = 10⁻⁹ e¹⁸ ≈ 0.066 — still below order 1, so roughly literal; a bit later the exponential would exceed attractor size and must saturate. The formula's domain ends there.
3. One doubling time of extra horizon needs δ₀ halved (factor 2). Extra 10/λ needs ln(Δ/δ₀) larger by 10, so δ₀ smaller by e¹⁰ ≈ 22,000. Logarithmic cost, stated plainly.
4. x* = 1 − 1/2.8 ≈ 0.643. f' = r(1 − 2x*) = 2 − r = −0.8. λ = ln 0.8 ≈ −0.223 per iteration. Errors shrink, ×0.8 per step (with sign alternation).
5. λ = ln 2 ≈ 0.693 per iteration. Need 2ⁿ = 10⁵, n = log₂(10⁵) ≈ 16.6, so about 17 iterations.
6. Exponents −0.2, −0.2 (real parts). Limit cycle: one exponent 0 (phase direction, offset persists), one negative (transverse, returns to cycle). No positive exponent, so no chaos — consistent with Poincaré–Bendixson.
7. Horizon = (1/0.5) ln 16 = 2 × 2.77 = 5.5 days. Halving initial error adds one doubling time, 1.39 days: about 6.9 days.
8. No contradiction. λ describes average growth of *infinitesimal* separations. Once separation reaches attractor size it saturates; folding brings distant points near each other again, but the nearby pair then separates anew. Sensitive dependence is about arbitrarily close starts diverging, not about trajectories never revisiting a neighbourhood.

## Essay prompts

1. Explain to a shopkeeper why the weather forecast is good for 3 days, shaky at 10, and why buying a bigger computer does not fix day 30. Use doubling and one number; avoid the word "chaos" until the last sentence.
2. "Climate is just long-term weather, so if weather is unpredictable beyond two weeks, climate projections are worthless." Dismantle using attractor-versus-trajectory distinction, and state what would actually falsify a climate projection.
3. A startup claims its algorithm predicts a chaotic market months ahead because its model is exact. Write the questions you would ask, using λ, δ₀, and horizon arithmetic, to evaluate the claim without seeing the code.

## Summary

Nearby trajectories separate as δ(t) ≈ δ₀ e^(λt) while δ stays small; λ > 0 with boundedness is chaos. Predictability horizon (1/λ) ln(Δ/δ₀) grows only logarithmically with measurement precision. For maps λ is the average of ln|f'| along the trajectory (ln 2 for logistic r = 4); for fixed points it reduces to eigenvalue real parts. The attractor and its statistics remain predictable even when trajectories do not.

What you can now do: compute doubling times and horizons, estimate map exponents, interpret exponent signs for fixed points and limit cycles, and interrogate chaos/prediction claims quantitatively.

Forward link: Topic 7 computes all of this explicitly in the logistic map; Topic 8 finds positive λ in a mechanical system, the driven pendulum.
