# 4. Energy in Harmonic Motion

Pull a spring, let go, and watch: at the extremes the mass is momentarily still but the spring is stretched; at equilibrium the spring is relaxed (relative to equilibrium) but the mass moves fastest. Energy is being handed back and forth between stored elastic potential energy and kinetic energy, twice per cycle, with the total constant if there is no friction. This topic makes that accounting exact. Energy methods are often faster than force methods: one conservation equation replaces pages of dynamics, and it generalises to pendulums, circuits, and waves where forces are awkward to write down.

## Potential energy of a spring

The work needed to stretch a spring slowly from 0 to x against force kx' is the integral of kx' dx' from 0 to x, giving the **elastic potential energy**:

$$ U = (1/2) k x^2 $$

with U = 0 chosen at equilibrium (x measured from equilibrium; for the vertical spring this U already includes the gravitational contribution, because gravity cancelled in Topic 1 — the combined potential about equilibrium is (1/2)kx², a point worth verifying once and then using freely). U depends on x², so it is the same at +x and −x, maximum at both extremes, zero at equilibrium. The parabola U(x) = (1/2)kx² is the energy landscape the mass rolls in; Topic 8 generalises this picture to any potential with a minimum.

Kinetic energy is K = (1/2)mv². Total mechanical energy:

$$ E = (1/2) m v^2 + (1/2) k x^2 = \text{constant} $$

At the extremes, v = 0 and x = ±A, so E = (1/2)kA². At equilibrium, x = 0 and v = v_max, so E = (1/2)m v_max². Equating: v_max = A√(k/m) = Aω, recovering Topic 2 without differentiating. That is the power of the method: results you already have, derived in two lines, plus new ones below.

## Speed at any position, and the energy ellipse

From conservation, (1/2)mv² = (1/2)k(A² − x²), so:

$$ v = \pm \omega \sqrt{A^2 - x^2} $$

The ± is direction of travel; energy gives speed, not sign. This formula answers "how fast at this position" without asking "at what time", which is usually the engineering question: impact speed, maximum stress (set by maximum force kA), whether the mass reaches a certain point at all. Note the shape: v as a function of x traces an ellipse, (x/A)² + (v/(Aω))² = 1. Plotting v against x (phase space) gives a closed ellipse for SHM — the geometric signature of a conservative oscillator. Friction spirals the ellipse inward; driving pushes it out. Later sprints use this picture heavily.

Where is the energy half kinetic, half potential? Set (1/2)kx² = E/2 = (1/4)kA², giving x = ±A/√2 ≈ ±0.707A. At those points speed is v_max/√2. Not at half amplitude: at x = A/2, U = (1/2)k(A/2)² = E/4, so K = 3E/4. The square in U punishes linear intuition again. Similarly, average energies over a full cycle: average of cos² and sin² are each 1/2, so average K equals average U equals E/2. An oscillator spends its energy budget evenly between motion and storage, on average — a result (equipartition, in embryo) that returns in thermal physics, where each quadratic energy term carries (1/2)k_B T on average.

## Worked examples

Example 1. m = 0.50 kg, k = 200 N/m, A = 0.10 m (the running example). E = (1/2)(200)(0.01) = 1.0 J. v_max = √(2E/m) = √4 = 2.0 m/s, matching Topic 2. At x = 0.06 m: U = (1/2)(200)(0.0036) = 0.36 J, K = 0.64 J, v = √(2 × 0.64/0.50) = √2.56 = 1.6 m/s. These are the same numbers as the mixed initial condition in Topic 2 — not a coincidence; that example was built from this energy. Maximum force: kA = 20 N. If the spring's elastic limit is 25 N, the margin is thin; energy tells you amplitude, amplitude tells you peak force, peak force tells you whether it breaks. That chain is design.

Example 2, using energy to find amplitude from a push. Same system at equilibrium is struck so v₀ = 3.0 m/s. E = (1/2)(0.50)(9) = 2.25 J. A = √(2E/k) = √(4.5/200) = √0.0225 = 0.15 m. No differential equation solved. If instead the mass falls from a height h onto the spring (a drop test, like packaging design), mgh converts to (1/2)kA² plus the static-sag correction; the method is identical, only the energy source changes. Engineers size cushioning foam and shock mounts exactly this way: given drop energy, choose k (foam stiffness) so that peak deceleration a_max = ω²A stays below what the contents survive.

Example 3, scaling. Double the amplitude: E quadruples, v_max and a_max double, period unchanged. Double k at fixed A: E doubles, ω rises by √2. Double m at fixed A and k: E unchanged (E = (1/2)kA² has no m), v_max falls by √2, period rises by √2. Scaling arguments like these check calculations and guide design trades before any numbers are crunched.

## Energy and the vertical spring, carefully

For the vertical spring, total potential is (1/2)k y² − mgy with y from natural length. Completing the square about y₀ = mg/k gives (1/2)k(y − y₀)² plus a constant. Constants do not affect motion, so about equilibrium everything above holds with x = y − y₀. The trap is mixing references: using U = (1/2)ky² with y from natural length while forgetting gravity, or adding gravity twice. Pick one reference, write both terms, complete the square, then use the clean form. Topic 8 turns this into the general method.

> **Misconception:** "At equilibrium the spring is unstretched, so potential energy is zero and the mass should stop there; it keeps going because of momentum as a separate thing." Two errors. First, for a vertical spring, equilibrium is stretched by y₀; U = (1/2)kx² with x from equilibrium is the combined elastic-plus-gravitational potential, zero by our choice of reference at equilibrium, not because the spring is relaxed. Second, momentum is not a rival explanation: at equilibrium K is maximum, exactly E, and the mass must overshoot because stopping would destroy energy with nowhere for it to go. Energy conservation *requires* the overshoot. Oscillation is what energy conservation looks like in a potential well.

## Exercises

1. k = 300 N/m, A = 0.04 m, m = 0.75 kg. Find E, v_max, ω, and maximum force.
2. For the system in Exercise 1, find U, K, and speed at x = 0.02 m. At what x is K = U?
3. A 1.0 kg mass on a spring of k = 400 N/m passes equilibrium at 4.0 m/s. Find A, E, a_max.
4. An oscillator has E = 2.0 J and k = 100 N/m. Find A. If m = 0.50 kg, find v_max and the speed at x = A/2.
5. Show from E = (1/2)kA² and ω = √(k/m) that E = (1/2)mω²A². Use it to find E for m = 2.0 kg, ω = 10 rad/s, A = 0.03 m.
6. A 0.20 kg mass is dropped from rest 0.50 m above the top of a vertical spring (k = 500 N/m) and sticks to it. Ignoring the small static sag during compression (state whether that is justified), estimate maximum compression from energy. Then include gravity during compression and recompute.
7. Amplitude is tripled. By what factors do E, v_max, a_max, and T change?
8. At some instant U = 3K for an oscillator of amplitude A. Find |x| in terms of A and |v| in terms of v_max.

## Solutions

1. E = (1/2)(300)(0.0016) = 0.24 J. ω = √(300/0.75) = 20 rad/s. v_max = Aω = 0.80 m/s. F_max = kA = 12 N.
2. U = (1/2)(300)(0.0004) = 0.060 J. K = 0.24 − 0.06 = 0.18 J. v = √(2 × 0.18/0.75) = √0.48 ≈ 0.69 m/s. K = U at x = A/√2 ≈ 0.028 m.
3. ω = √400 = 20 rad/s. A = v_max/ω = 4.0/20 = 0.20 m. E = (1/2)(1.0)(16) = 8.0 J. a_max = Aω² = 0.20 × 400 = 80 m/s². Check F_max = kA = 80 N, a = 80/1.0 = 80 m/s². Consistent.
4. A = √(2E/k) = √(4/100) = 0.20 m. v_max = √(2E/m) = √8 ≈ 2.83 m/s. At x = A/2, U = E/4, K = 3E/4 = 1.5 J, v = √(2 × 1.5/0.50) = √6 ≈ 2.45 m/s.
5. k = mω², so E = (1/2)mω²A². Numerically E = 0.5 × 2.0 × 100 × 0.0009 = 0.090 J.
6. Ignoring gravity during compression: mgh = (1/2)kA² gives A = √(2 × 0.20 × 9.81 × 0.50/500) = √(1.962/500) ≈ 0.063 m. Including gravity: mg(h + A) = (1/2)kA², i.e. 250A² − 1.962A − 0.981 = 0, A = [1.962 + √(3.85 + 981)]/500 ≈ [1.962 + 31.4]/500 ≈ 0.067 m. Correction about 6%: static sag mg/k ≈ 0.0039 m is small next to A, so ignoring it was roughly justified, but including it is easy and safer.
7. E ×9, v_max ×3, a_max ×3, T unchanged. Energy is quadratic in amplitude; that is why small amplitude increases cost large energy.
8. U = 3K and U + K = E give U = 3E/4, so (1/2)kx² = (3/4)(1/2)kA², |x| = (√3/2)A ≈ 0.866A. K = E/4 gives |v| = v_max/2.

## Essay prompts

1. Explain to a shopkeeper why the mass overshoots equilibrium, using energy only, no mention of momentum. Then explain what friction does to the energy account and where the energy goes.
2. "Energy methods are just force methods in disguise." Discuss: what does each method make easy, what does each hide (signs, times, directions), and give one problem of each type where you would choose it first.
3. A packaging engineer must protect an instrument in a drop. Using E, k, A, and a_max, explain the trade-off between soft cushioning (small k, large travel) and hard cushioning, and what fails in each extreme.

## Summary

Elastic potential energy is U = (1/2)kx² about equilibrium; total energy E = (1/2)mv² + (1/2)kx² = (1/2)kA² = (1/2)mω²A² is constant without friction. Speed at position x is ω√(A² − x²); K and U are equal at x = ±A/√2 and on cycle average. Energy methods give amplitudes, speeds, and peak forces without solving for x(t), at the cost of signs and times.

What you can now do: compute E, U, K, speeds, and peak force for any oscillator state, convert between push, drop, and amplitude, and use scaling in A, k, m to check designs.

Forward link: Topic 5 applies energy and torque to the pendulum; energy in waves (wave-energy-momentum) and equipartition in thermal physics build directly on this accounting.
