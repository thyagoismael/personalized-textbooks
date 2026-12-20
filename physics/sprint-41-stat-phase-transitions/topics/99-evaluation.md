# Evaluation — PHYS-041 Phase Transitions and Critical Phenomena

Answer all questions. Show your working: setup, formula, substitution, result with units, and one check (units, magnitude, or limiting case). A correct number with no working earns partial credit at most. Constants: k_B = 1.381 × 10⁻²³ J/K. Reduced temperature t = (T − T_c)/T_c. 3D Ising exponents where needed: α = 0.110, β = 0.326, γ = 1.237, δ = 4.79, ν = 0.630, η = 0.036. This evaluation is the only part fed back into the system; it is a measurement, not a verdict. Partial mastery is normal data.

## Calculation questions

1. A magnet sample of 8000 moments has 5600 up. Find m, and the fraction pointing down. How many moments must flip to make m = 0.10?
2. Nickel has T_c = 627 K. Compute t at T = 600 K and T = 640 K. A fluid with T_c = 304.1 K is at the same t as the 600 K nickel case; find its temperature.
3. Landau free energy F = F_0 + A t m² + B m⁴ with A = 4, B = 1. Find equilibrium m at t = −0.02 and t = +0.02, and state which solution is stable in each case and why.
4. Melting 1.5 kg of ice at 273 K takes L = 334,000 J/kg. Find heat absorbed and entropy increase. A heater supplies 800 W; how long does melting take if all power goes into latent heat?
5. For a liquid boiling at T = 350 K with L = 8.0 × 10⁵ J/kg and Δv = 1.2 m³/kg, use Clausius–Clapeyron to find dp/dT. Estimate the pressure increase needed to raise the boiling point by 5 K.
6. A cubic-lattice Ising model has J = 2.5 × 10⁻²¹ J. Find ground-state energy per spin, single-spin flip cost in an aligned background, and T_c using k_B T_c = 4.51 J. Compare with the mean-field T_c.
7. Two-spin Ising system, h = 0, K = J/(k_B T) = 1.5. Find the probability the pair is aligned. What happens to this probability as T → 0 and T → infinity?
8. Mean-field equation m = tanh(1.25 m) at T = 0.8 T_c. Iterate three steps starting from m = 0.40 and state the converged value approximately. Then use m² ≈ 3|t| to estimate m and comment on the difference.
9. Above T_c, mean-field gives m = h/(k_B (T − T_c)). With T_c = 627 K and h = 0.003 k_B T_c, find m at T = 640 K. Why is this estimate suspect close to T_c in a real 3D magnet?
10. Correlation length ξ = ξ_0 |t|^(−ν) with ξ_0 = 0.3 nm, ν = 0.630. Find ξ at |t| = 10⁻³ and |t| = 10⁻⁵. By what factor does ξ grow between them?
11. A 3D Ising-class system has measured β = 0.326 and ν = 0.630, η = 0.036. Use scaling relations to predict γ, α, and δ. Show each relation used.
12. Renormalisation with block factor b = 2, ν = 0.630: t grows by factor 2^(1/ν) per step. Starting at t = 5 × 10⁻⁴, find t after three steps. An irrelevant coupling u = 0.8 with ω = 0.83 shrinks by 2^(−ω) per step; find u after three steps.

## Essay questions

1. Distinguish first-order and continuous transitions using order parameter, latent heat, coexistence, and hysteresis. Give one example of each, and explain how a first-order line can end at a continuous critical point (liquid–gas).
2. "Mean-field theory predicts a transition, so fluctuations must be a small correction." Refute using T_c errors in 1D, 2D, and 3D, the exponents, and the correlation length. Where is mean-field nevertheless useful?
3. Explain universality: what determines a universality class, what is shared within a class, and what is not. Why is the liquid–gas critical point in the Ising class despite having no spins and no exact up/down symmetry?
4. Explain the renormalisation idea — coarse-graining, rescaling, flow, fixed point, relevant and irrelevant directions — and how it explains both universality and the need to tune t to zero. State one thing it does not do.

## Self-report

Answer briefly and honestly; this guides the next sprint and is not graded for correctness.

- Which topic (1–8) was hardest, and what exactly was hard: the concept, the algebra, the signs, or knowing which formula applies?
- Which calculation question took longest, and where did you get stuck, if anywhere?
- Rate your confidence from 1 (guessing) to 5 (could teach it) for: order parameters and symmetry breaking; Ising model energies; mean-field self-consistency; exponents and scaling; universality and renormalisation.
- Did any misconception box describe an error you actually held at the start? Which one?
- How long did the sprint take you, roughly, and were the topic sizes right for one sitting each?
