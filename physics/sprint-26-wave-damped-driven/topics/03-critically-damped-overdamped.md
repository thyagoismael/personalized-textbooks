# 3. Critically Damped and Overdamped Motion

Release the plunger of a good door closer, or watch a well-made analogue meter needle after you switch ranges. The pointer sweeps to its reading and stops there: no overshoot, no wobble, and no long creep either. That behaviour is engineered, and it sits exactly on a boundary. Add damping past that boundary and return gets slower, not faster — the door takes forever to latch. This topic solves the two non-oscillating regimes, critical damping (ζ = 1) and overdamped (ζ > 1), and shows why the boundary is the fastest possible return without overshoot.

## Critical damping: ζ = 1

When γ = ω₀, the characteristic equation has a repeated root r = −ω₀. The general solution gains a factor of t:

$$x(t) = (C₁ + C₂ t) e^(-ω₀ t)$$

The t factor is the standard repeated-root result from the ODE sprint; without it you could not satisfy two independent initial conditions. Released from rest at x₀: C₁ = x₀, C₂ = ω₀ x₀, so

$$x(t) = x₀ (1 + ω₀ t) e^(-ω₀ t)$$

Check the start: at t = 0, x = x₀; derivative x' = −x₀ ω₀² t e^(−ω₀ t), which is 0 at t = 0 and negative after. The mass moves inward, fastest at t = 1/ω₀, and approaches zero without ever crossing. There is no period, no peaks, no ringing — just a return whose timescale is 1/ω₀.

Numbers, recurring system stiffened in damping only: m = 0.50 kg, k = 200 N/m, so ω₀ = 20 rad/s, and b raised to b_c = 20 N·s/m. Release from x₀ = 0.100 m. At t = 0.10 s: x = 0.100 × (1 + 2) × e⁻² = 0.100 × 3 × 0.135 ≈ 0.0406 m. At t = 0.25 s: 0.100 × 6 × e⁻⁵ ≈ 0.0040 m, 4% remaining. At t = 0.50 s: 0.100 × 11 × e⁻¹⁰ ≈ 0.000050 m. Compare the lightly damped original (b = 0.40), whose envelope at 0.25 s is still 0.100 e^(−0.10) ≈ 0.090 m and which needs about 10 s to settle to 2%. Critical damping settles roughly forty times faster here. That is what the boundary buys.

## Overdamped: ζ > 1

When γ > ω₀, both roots are real, distinct, and negative:

$$r₁, r₂ = -γ ± √(γ² - ω₀²), \qquad x(t) = C₁ e^(r₁ t) + C₂ e^(r₂ t)$$

One root is fast (large magnitude), one is slow. The slow root governs the long-term return, and here is the trap: as γ increases beyond ω₀, the slow root moves toward zero. In the limit of huge damping, r_slow ≈ −ω₀²/(2γ) = −k/b. Physically, the damper is so stiff that motion is a slow creep where spring force barely overcomes damper resistance: b x' ≈ −k x, a first-order decay with time constant b/k. More damping, slower return. The system is strangled by its own damper.

Worked check: same m and k, now b = 40 N·s/m (ζ = 2). Then γ = 40 s⁻¹, roots r = −40 ± √(1600 − 400) = −40 ± 34.6, giving r_slow = −5.36 s⁻¹ and r_fast = −74.6 s⁻¹. Time constants: 0.187 s and 0.0134 s. Released from rest at 0.100 m, solving C₁ + C₂ = 0.100 and r₁C₁ + r₂C₂ = 0 gives C₁ ≈ 0.108 m, C₂ ≈ −0.0077 m. At t = 0.25 s the fast term is long dead and x ≈ 0.108 e^(−5.36 × 0.25) ≈ 0.028 m — seven times larger than the critically damped 0.0040 m at the same instant. Double the damping past critical and the return is far slower. The approximation r_slow ≈ −k/b = −200/40 = −5.0 s⁻¹ is already close to the exact −5.36.

## Why critical is fastest without overshoot

Among all ζ ≥ 1, the slow decay rate is maximised at ζ = 1, where it equals ω₀. For ζ < 1 the envelope decays at γ = ζ ω₀ < ω₀, slower, and it overshoots besides. So critical damping is the optimum for the specification "return as fast as possible, never cross zero." Change the specification and the optimum moves. If small overshoot is allowed, ζ ≈ 0.7 settles into a ±2% band slightly faster than ζ = 1, because it approaches the band edge sooner and its overshoot stays inside the band. Control engineers use this constantly: ζ ≈ 0.7 is a standard design target for servos and instrument movements, giving one small overshoot of about 5% and quick settling. ζ = 0.4 overshoots about 25% and rings visibly; ζ = 0.2 overshoots about 53%. Those percentages, from the step response of exactly this equation, are worth memorising as landmarks.

| ζ | Behaviour | Overshoot | Character |
|---|---|---|---|
| 0.02 | rings ~30 cycles | ~94% | tuning fork, worn shocks |
| 0.2 | few visible cycles | ~53% | bouncy suspension |
| 0.4 | one clear overshoot | ~25% | firm car suspension |
| 0.7 | slight overshoot | ~5% | servo / instrument target |
| 1.0 | fastest no-overshoot | 0% | door closer, meter needle |
| 2.0 | slow creep | 0% | overdamped, strangled |

## Where each regime is chosen

Critical or slightly over: door closers (must latch, must not slam or rebound), analogue meter movements, weighing-scale dashpots, recoil mechanisms that must return to battery without bouncing, some seismometer designs. Slightly under (ζ 0.6–0.9): control systems, camera gimbals, disk-drive head positioning historically, anything where settling into a tolerance band is the metric. Well under: anything meant to oscillate or select frequency (Topic 7). Well over: almost never on purpose, except where creep itself is the function — a slow-release mechanism, a viscous timer, or a safety damper that must resist fast motion while allowing slow adjustment, as in some seismic restraints and pipeline snubbers, which lock under sudden load but permit slow thermal expansion.

A practical warning: ζ drifts. Damper oil thins when hot and thickens when cold; seals wear; a door closer set to critical in winter may slam in summer. Designs that must not overshoot are often set slightly overdamped, ζ ≈ 1.1–1.3, paying a little speed for margin. Knowing the cost curve — how much slower per unit ζ past 1 — is what lets you choose that margin rationally instead of by superstition.

> **Misconception:** "If some damping stops the bouncing, maximum damping gives the fastest, safest return." The calculation above refutes it: at ζ = 2 the mass is still at 28% of its displacement when the critically damped one is at 4%. Past ζ = 1 the damper itself becomes the obstacle; the spring cannot push the mass home through the thick resistance. Fastest return without overshoot is a specific, computable point, not an extreme.

## Exercises

1. m = 1.0 kg, k = 400 N/m. Find b_c. With that b, released from rest at 0.050 m, find x at t = 0.10 s and t = 0.20 s.
2. Same system with b = 80 N·s/m: find ζ, both roots, and the slow time constant. Estimate x at t = 0.20 s after release from 0.050 m (slow term only, C₁ ≈ 0.054 m given).
3. A meter movement has ω₀ = 12 rad/s and is critically damped. How long to fall to 1% of an initial displacement after release from rest? (Solve (1 + ω₀ t) e^(−ω₀ t) = 0.01 numerically by trial; try ω₀ t = 6.6.)
4. Show that for ζ much larger than 1, r_slow ≈ −k/b. Hint: √(γ² − ω₀²) ≈ γ − ω₀²/(2γ), and k/b = ω₀²/(2γ).
5. A door closer is adjusted from ζ = 1.0 to ζ = 1.5 by closing its oil valve. ω₀ = 4.0 rad/s. Find the slow root and compare return timescales.
6. An engineer specifies ζ = 0.7 for a positioning stage with ω₀ = 50 rad/s. Estimate envelope time constant, overshoot, and settling time to 2%.
7. Recurring system with b = 10 N·s/m (ζ = 0.5): is the return oscillatory? Estimate overshoot and envelope τ, and compare settling with the critical case.
8. A scale dashpot must not overshoot but oil viscosity varies ±30% with temperature. Argue for a design ζ and estimate worst-case behaviour at both extremes.

## Solutions

1. ω₀ = 20 rad/s, b_c = 2√(400) = 40 N·s/m. x(t) = 0.050(1 + 20t)e^(−20t). t = 0.10: 0.050 × 3 × e⁻² ≈ 0.0203 m. t = 0.20: 0.050 × 5 × e⁻⁴ ≈ 0.00458 m.
2. ζ = 80/40 = 2.0. γ = 40, roots −40 ± √(1600 − 400) = −5.36 and −74.6 s⁻¹. Slow τ = 0.187 s. x(0.20) ≈ 0.054 e^(−5.36 × 0.20) ≈ 0.054 × 0.342 ≈ 0.0185 m — four times the critical value at the same time.
3. (1 + 6.6)e^(−6.6) = 7.6 × 0.00136 ≈ 0.0103, close. So ω₀ t ≈ 6.6, t ≈ 6.6/12 = 0.55 s. Rule of thumb: critical settling to 1% takes about 6.6/ω₀, to 2% about 5.8/ω₀.
4. r_slow = −γ + √(γ² − ω₀²) ≈ −γ + γ − ω₀²/(2γ) = −ω₀²/(2γ). With ω₀² = k/m and 2γ = b/m, this is −k/b. The mass creeps with time constant b/k, damper-dominated.
5. γ = ζ ω₀ = 6.0. r_slow = −6.0 + √(36 − 16) = −6.0 + 4.47 = −1.53 s⁻¹, τ_slow ≈ 0.65 s versus critical timescale 1/ω₀ = 0.25 s. The door takes roughly two to three times longer to latch. That is the price of over-adjusting the valve.
6. γ = 35 s⁻¹, τ = 0.029 s. Overshoot ≈ 5%. Settling to 2% ≈ 4τ ≈ 0.11 s. Fast, with one small, usually acceptable overshoot.
7. ζ = 0.5 < 1: underdamped, overshoot about 16% (between the 0.4 and 0.7 landmarks). γ = 10 s⁻¹, τ = 0.10 s, envelope to 2% in about 0.39 s. Critical case reached 4% by 0.25 s with no overshoot. Similar speed; the difference is overshoot, which may or may not be acceptable.
8. Choose ζ ≈ 1.3 at nominal viscosity. Cold oil (+30% b): ζ ≈ 1.7, slower return, slow root noticeably smaller, but still no overshoot — acceptable for a scale. Hot oil (−30%): ζ ≈ 0.91, still essentially no overshoot (under 0.1% at ζ = 0.91). Designing exactly at 1.0 would overshoot visibly when hot. Margin buys robustness; the cost is modest speed.

## Essay prompts

1. Explain to a shopkeeper adjusting a door closer why turning the damping valve further and further eventually makes the door close more slowly, and how he can find the best setting by trial.
2. A control engineer chooses ζ = 0.7 and a meter designer chooses ζ = 1.0. Both claim "fastest settling." Reconcile them by stating each one's actual specification.
3. Damper properties drift with temperature and wear. Discuss how that fact should change a design that nominally wants critical damping, with numbers for a ±30% drift in b.

## Summary

At ζ = 1, x(t) = (C₁ + C₂ t)e^(−ω₀ t): fastest return without overshoot, timescale 1/ω₀. For ζ > 1 the solution is two decaying exponentials and the slow root, approaching −k/b, strangles the return — more damping means slower. Slight underdamping near ζ = 0.7 settles into a tolerance band fastest when small overshoot is allowed.

What you can now do: compute critical damping, solve critical and overdamped returns, estimate settling times, and choose ζ from a specification instead of a slogan.

Forward link: Topic 4 accounts for where the energy goes and how to measure damping from peaks; Topics 5–7 add a periodic drive, where ζ reappears as resonance sharpness (wave-damped-driven).
