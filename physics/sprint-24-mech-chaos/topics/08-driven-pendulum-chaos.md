# 8. The Driven Pendulum and Deterministic Chaos

Push a playground swing at a steady rhythm, harder and harder. At first it answers with a steady rhythm of its own. Push harder still, at the wrong frequency, and the motion turns wild: loops, reversals, never repeating, yet never escaping — and a second swing started almost identically diverges from the first within seconds. Nothing random entered. The **driven, damped pendulum** is the mechanical proof that determinism and predictability are different properties, and it assembles every tool of this sprint: fixed points become periodic orbits, phase portraits gain a dimension, bifurcations cascade, and the Lyapunov exponent turns positive.

## The equation and its state space

$$θ'' + c θ' + (g/L) sin θ = A cos(ω_d t)$$

Damping c, drive amplitude A, drive frequency ω_d. Rescale time so g/L = 1 and take ω_d = 2/3, c = 0.5, the classic parameter set: θ'' + 0.5θ' + sin θ = A cos(2t/3). The state is (θ, ω, φ) where φ = ω_d t mod 2π is the drive phase — three dimensions, so Poincaré–Bendixson (Topic 5) no longer forbids chaos. That extra dimension is not a trick: the drive is a physical clock, part of the system's state, and energy flows in from it. Without drive (A = 0) everything spirals to hanging. Without damping, energy grows unboundedly or the motion is quasiperiodic/chaotic in a different, conservative way. Damping plus driving is the recipe for a **strange attractor**: a bounded attracting set with fractal structure, on which trajectories diverge exponentially (λ > 0) while never leaving.

As A increases at these parameters: small A gives a periodic response at the drive frequency (period 3π ≈ 9.42 time units). Around A ≈ 1.07 the response period-doubles; further doublings cascade, and by A ≈ 1.2–1.5 the motion is chaotic, with periodic windows interleaved — the logistic map's story (Topic 7) replayed in a mechanical system, Feigenbaum ratio included. Exact thresholds depend on parameters; the sequence of regimes does not. This is the period-doubling route to chaos in the wild.

## Poincaré sections: flow becomes map

Sample the state once per drive period, always at the same drive phase φ. The continuous trajectory becomes a sequence of points (θ_n, ω_n) — a **Poincaré section**, and the step from point to point is a two-dimensional map (the stroboscopic map). Now classification is visual and sharp. Periodic response: finite set of points (1 point for period-1, 2 for period-doubled, 4, 8…). Quasiperiodic: points fill a closed curve. Chaos: points fill a fractal set — layered, filamented, self-similar under magnification, the strange attractor's cross-section. Fixed points of the map are periodic orbits of the flow; their stability is set by the map's Jacobian eigenvalues (multipliers), exactly as cycle stability was set by derivative products in Topic 7. The section also contracts area: damping c makes phase volumes shrink by factor e^(−c T_d) per period; with c = 0.5, T_d = 3π, factor e^(−4.71) ≈ 0.009. Strong contraction plus stretching along the attractor plus folding to stay bounded gives the layered fractal: a sheet stretched, folded, compressed, repeated. Stretch, fold, contract — the logistic map's mechanism, now in continuous time.

Worked check: volume contraction rate is the divergence of the flow, ∂ω'/∂ω + ∂θ'/∂θ = −c = −0.5, so volumes decay as e^(−0.5t); over one drive period 3π ≈ 9.42, e^(−4.71) ≈ 0.0090. Sum of all three Lyapunov exponents equals the average divergence, −0.5. If the largest exponent is λ₁ ≈ +0.1 (typical for these parameters in chaos), and one exponent is 0 (along the trajectory), then λ₃ = −0.5 − 0.1 − 0 = −0.6. Strong contraction in one direction, mild stretching in another, neutral along flow: that exponent signature (+, 0, −) with negative sum is the fingerprint of a dissipative strange attractor. Check consistency: λ₁ > 0 gives sensitivity; negative sum gives an attractor of zero volume, hence fractal, not space-filling.

## Worked check: predictability of the chaotic pendulum

Take λ₁ = 0.15 per time unit (order of magnitude for strongly driven cases; exact value depends on A). Release angle known to δ₀ = 10⁻⁶ rad, tolerance Δ = 0.1 rad. Horizon = (1/0.15) ln(10⁵) ≈ 6.67 × 11.5 ≈ 77 time units, about 8 drive periods. Improve release precision to 10⁻⁹: horizon ≈ 6.67 × ln(10⁸) ≈ 123 time units, 13 periods. A thousandfold precision bought five extra periods — Topic 6's logarithm, in hardware. Beyond the horizon the motion is still confined to the attractor: θ and ω ranges, average energy, rotation statistics remain predictable and reproducible between runs. What is lost is the individual itinerary.

## Deterministic chaos, defined and delimited

Working definition: **chaos** is bounded, deterministic, aperiodic motion with sensitive dependence on initial conditions (λ₁ > 0) on an attracting set (for dissipative systems). Each clause excludes an impostor. Unbounded exponential growth is instability, not chaos. Random noise is not chaos, however irregular — no deterministic rule, no attractor structure, and noise-driven systems do not show clean Poincaré fractals. Quasiperiodic motion (two incommensurate frequencies) is aperiodic but not sensitive: λ₁ = 0, prediction holds. Transient chaos — long chaotic-looking wandering before settling to a periodic orbit — occurs near basin boundaries and crises; finite observation can mistake it for sustained chaos, one more reason to demand exponent estimates and long runs before claiming chaos in data.

Routes to chaos, for orientation: period-doubling cascade (Topics 7–8), quasiperiodic torus breakdown, intermittency (long laminar phases interrupted by bursts, near saddle-node thresholds), and crisis (attractor collides with basin boundary and expands or vanishes). Different systems take different routes; the destination's exponent signature is the same.

Control note: sensitivity cuts both ways. Because unstable periodic orbits are dense in a strange attractor, tiny, precisely timed perturbations can stabilize one of them — chaos control (Ott–Grebogi–Yorke) — turning irregular motion periodic with minimal energy. The same sensitivity that defeats prediction enables cheap control, if your measurements and actuation are fast compared with 1/λ₁. If they are not, design margins must keep you out of the chaotic regime entirely, as with flutter (Topic 4) and power-system oscillations.

> **Misconception:** "Chaotic means the equations are unknown or the system is random; with better science it will become predictable." For the driven pendulum the equations are exact, parameters measurable, and long-term point prediction still fails — the obstruction is exponential amplification of unavoidable finite precision, not ignorance of law. Better science buys horizon only logarithmically. What better science does deliver: attractor geometry, statistics, bifurcation thresholds, and control strategies. Demand those; do not demand the itinerary.

## Exercises

1. For θ'' + 0.5θ' + sin θ = A cos(2t/3): drive period, volume contraction per period, and sum of Lyapunov exponents.
2. Poincaré section shows 4 points. What is the motion's period relative to drive period? Section shows points on a closed curve; points in a fractal filament. Classify each.
3. λ₁ = 0.2 per time unit, δ₀ = 10⁻⁵, Δ = 0.05. Horizon in time units and drive periods (T_d = 3π).
4. Given exponents (+0.12, 0, −0.62): check consistency with c = 0.5. Is the attractor strange? Why zero volume?
5. Explain why A = 0 (no drive) cannot give chaos here, citing dimension and energy. Why can c = 0, A > 0 not give a strange *attractor*?
6. A response period-doubles at A = 1.07, again at 1.16, again at 1.18 (illustrative values). Estimate the accumulation A∞ using Feigenbaum δ = 4.669 and state the assumption.
7. Distinguish, with λ₁ and Poincaré section for each: periodic, quasiperiodic, chaotic, noisy-periodic motion.
8. Chaos control: λ₁ = 0.15, so e-folding time is about 6.7 units. Your sensor/actuator loop delay is 20 units. Can OGY-style control work? What design alternative follows?

## Solutions

1. T_d = 2π/(2/3) = 3π ≈ 9.42. Contraction e^(−0.5×9.42) = e^(−4.71) ≈ 0.0090 per period. Exponent sum = divergence = −0.5.
2. Four points: period-4 response, period 4T_d, after two doublings. Closed curve: quasiperiodic. Fractal filament: chaotic, strange attractor section.
3. Horizon = (1/0.2) ln(0.05/10⁻⁵) = 5 × ln 5000 = 5 × 8.52 ≈ 42.6 time units ≈ 42.6/9.42 ≈ 4.5 drive periods.
4. Sum = 0.12 + 0 − 0.62 = −0.50, matches −c. Yes: λ₁ > 0 with bounded attraction. Volumes contract as e^(−0.5t) to zero, so the attractor has zero volume yet contains infinitely stretched/folded trajectories: fractal.
5. A = 0: autonomous plane system (θ, ω); Poincaré–Bendixson forbids chaos, and damping drains energy to the hanging fixed point. c = 0: volume preserved (divergence 0, exponent sum 0), so no attracting set of zero volume; chaotic regions may exist (conservative chaos) but nothing attracts neighbouring trajectories onto them.
6. Intervals: 0.09, 0.02. A∞ ≈ 1.18 + 0.02/(4.669 − 1) ≈ 1.18 + 0.0055 ≈ 1.186. Assumption: period-doubling cascade in the universal regime, same δ as logistic map. (Values illustrative; method is the point.)
7. Periodic: λ₁ = 0 (flow direction; map multipliers inside unit circle), finite section points. Quasiperiodic: λ₁ = 0, section a closed curve. Chaotic: λ₁ > 0, fractal section. Noisy-periodic: section a fuzzy blob around finite points, no clean fractal, apparent λ inflated by noise; determinism absent.
8. No: delay 20 units is about 3 e-folding times; perturbations grow by e³ ≈ 20 before your correction lands, and state estimate is stale. Alternative: avoid the chaotic regime by design margin (limit A, add damping, detune), or accept chaotic operation and design for statistics/loads rather than trajectory.

## Essay prompts

1. Explain to a shopkeeper how a swing pushed perfectly regularly can move irregularly forever without anything random happening, and why starting it "the same way" twice does not repeat. Use sensitivity and one number.
2. "Deterministic" and "predictable" were synonyms before chaos theory. Write the corrected relationship, with the horizon formula, and one consequence each for weather, engineering design margins, and philosophy-of-science claims about Laplace's demon.
3. You must certify a driven mechanical system that operates near a period-doubling cascade. What do you measure, what thresholds do you map, what margin do you require, and why is a single long simulation at nominal parameters insufficient evidence of safety?

## Summary

The driven damped pendulum lives in three-dimensional state space (θ, ω, drive phase), escapes Poincaré–Bendixson, and follows a period-doubling cascade into chaos as drive amplitude grows. Poincaré sections turn flow into a map: finite points, closed curve, or fractal filament diagnose periodic, quasiperiodic, or chaotic motion. Exponent signature (+, 0, −) with sum −c marks a dissipative strange attractor built by stretch, fold, and contraction; predictability horizon follows Topic 6's logarithm.

What you can now do: compute drive period, contraction, and exponent sums; classify motion from sections and exponents; estimate horizons and cascade accumulation; and state what chaos is and is not.

Forward link: this closes mech-chaos. The same tools reappear in wave and oscillation sprints ahead, in statistical mechanics (where chaos underwrites ergodicity), and in any engineering system with feedback, forcing, and saturation.
