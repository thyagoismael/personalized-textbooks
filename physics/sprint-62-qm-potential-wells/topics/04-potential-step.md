# Topic 4 — The Potential Step: Reflection Without a Wall

Send an electron toward a region where potential energy jumps upward by V₀, like a ball rolling toward a raised plateau. If the ball has more energy than the step, it rolls up, slows, and continues; it never bounces back. The electron sometimes bounces back. Even with energy well above the step, a fraction of identical electrons reflect. Conversely, an electron with energy below the step always reflects, yet its wavefunction penetrates into the forbidden region before dying away. Both facts contradict classical mechanics and both are routine in electron optics and semiconductor junctions. The step is where wave behaviour stops being optional.

## Setup and wave numbers

Potential V = 0 for x < 0, V = V₀ for x > 0. An electron arrives from the left with energy E. Left of the step, wave number k₁ = √(2mE)/(h/(2π)). Right of the step, if E > V₀, wave number k₂ = √(2m(E − V₀))/(h/(2π)), smaller because the particle moves slower on the plateau: shorter momentum, longer wavelength. The wavefunction is incident plus reflected waves on the left, transmitted wave only on the right (nothing arrives from +infinity):

$$ ψ left = e^(ik₁x) + r e^(−ik₁x), ψ right = t e^(ik₂x) $$

Here r and t are **reflection and transmission amplitudes**, complex numbers whose squared magnitudes, suitably weighted, give probabilities. Matching ψ and dψ/dx at x = 0 gives two equations. Solving:

$$ r = (k₁ − k₂)/(k₁ + k₂), t = 2k₁/(k₁ + k₂) $$

This is the same algebra as waves on a string hitting a change in density, or light at a refractive boundary. Impedance mismatch reflects waves. The particle picture has no such effect; the wave picture demands it.

## Reflection and transmission probabilities

Probability current, the flow of probability per second, is proportional to k|amplitude|², because faster particles carry probability faster. The **reflection coefficient** R, fraction of incident probability current reflected, and **transmission coefficient** T, fraction transmitted, are:

$$ R = |r|² = ((k₁ − k₂)/(k₁ + k₂))², T = (k₂/k₁)|t|² = 4k₁k₂/(k₁ + k₂)² $$

Check: R + T = 1, as probability conservation requires. Note the k₂/k₁ factor in T. Forgetting it is the standard error; |t|² alone can exceed 1 and is not a probability. Limiting cases verify the formulas. If V₀ = 0, k₂ = k₁, R = 0: no step, no reflection. If E is just above V₀, k₂ → 0, R → 1: the particle barely creeps on the plateau and almost always reflects. If E >> V₀, k₂ ≈ k₁ and R ≈ (V₀/(4E))², small: fast particles ignore small steps, recovering classical behaviour.

Numbers: E = 2V₀ gives k₂/k₁ = √(1/2) = 0.707, R = ((1 − 0.707)/(1 + 0.707))² = 0.029. About 3% reflect, 97% transmit. E = 1.01V₀ gives k₂/k₁ = 0.1, R = (0.9/1.1)² = 0.67. Two-thirds reflect despite having enough energy. Near threshold, quantum reflection dominates. Electron microscopes and low-energy electron diffraction live in this regime; the reflection is signal, carrying surface-structure information.

## Below the step: total reflection with penetration

If E < V₀, k₂ becomes imaginary: k₂ = iκ with κ = √(2m(V₀ − E))/(h/(2π)), the same κ as Topic 3. The right-side wavefunction decays as e^(−κx), an evanescent tail with penetration depth 1/κ. Reflection is total, R = 1, T = 0: no probability current flows to infinity, matching classical expectation of bounce-back. But the wavefunction is nonzero beyond the step, and the reflected wave carries a phase shift depending on κ. Consequences are measurable: the tail can be probed by bringing a second material close, which is frustrated total internal reflection for electrons, and the entry point to tunnelling (Topic 5). Also, a wave packet reflects as if from a plane slightly beyond x = 0, delayed by the penetration. Precision electron optics accounts for this; naive ray tracing does not.

Direction matters. Arriving from the high side toward a downward step, E > V₀ always, reflection still occurs by the same formulas with k₁ and k₂ swapped; R is identical either way, since ((k₁−k₂)/(k₁+k₂))² is symmetric. A cliff reflects waves just as a wall does. Classically, rolling off a cliff never bounces you back. Quantum mechanically, some amplitude returns. Cold-atom and neutron experiments confirm step reflection directly; it is not a theorist's decoration.

## Steps in real devices

A semiconductor heterojunction is a potential step for electrons: conduction band edge jumps by a few tenths of an eV between materials. Hot electrons crossing it partially reflect, affecting transistor currents. A metal surface is a step of height equal to the **work function**, typically 4–5 eV: electrons inside with less energy reflect totally, tails leaking about 0.1 nm into vacuum. That leaked tail is what a scanning tunnelling microscope detects (Topic 7). Photoemission ejects electrons over the step with photons. Field emission thins the step into a triangular barrier with strong electric fields until tunnelling through it becomes large. One model, three technologies.

Real steps are smoothed over atomic distances, not mathematically sharp. Smoothing over a distance comparable to the wavelength reduces reflection below the sharp-step formula. The sharp step is therefore an upper bound on R, useful for estimates, dangerous as a precise prediction for graded junctions.

> **Misconception:** "Reflection above the step happens because some electrons are slower than average." No. Every electron in the beam has the same energy E > V₀, and still a fixed fraction R reflects. It is wave impedance mismatch, identical in structure to light reflecting from glass where every photon has enough energy to enter. Energy sufficiency does not guarantee transmission for waves.

## Worked examples

**Example 1 — moderate step.** Electron E = 5 eV, V₀ = 4 eV, like approaching a metal surface from inside in reverse. k₂/k₁ = √((5−4)/5) = 0.447. R = ((1 − 0.447)/(1 + 0.447))² = (0.382)² = 0.146. About 15% reflect, 85% transmit, even though the electron clears the step by 1 eV.

**Example 2 — penetration below step.** Electron E = 1 eV hits V₀ = 5 eV step. V₀ − E = 4 eV, κ = 5.12 × 2 = 10.2 nm⁻¹, depth 0.098 nm. Total reflection, tail reaching about one atomic radius beyond the surface. Bring another electrode within 0.5 nm and the tail overlaps it: tunnelling current flows (Topics 5 and 7).

**Example 3 — high-energy limit.** E = 100 eV, V₀ = 1 eV. R ≈ (V₀/(4E))² = (1/400)² = 6.3 × 10⁻⁶. Negligible. Fast electrons treat small steps classically, which is why electron-beam lithography ray tracing works.

## Calculation exercises

1. Electron E = 4 eV, step V₀ = 3 eV. Find k₂/k₁, R, T.
2. Electron E = 10 eV, step V₀ = 9.9 eV. Find R. Comment on threshold behaviour.
3. A step reflects 25% of incident electrons. Find k₂/k₁ (two possible values) and the corresponding V₀/E for each.
4. Electron E = 2 eV, step V₀ = 6 eV. Find κ, penetration depth, R, T.
5. Verify R + T = 1 algebraically from the formulas, or numerically for k₂/k₁ = 0.3.
6. Neutron (mass 1839 electron masses) with E below a step by 0.01 eV. Scale κ and find penetration depth. Compare with electron at same energy deficit.
7. An electron approaches a downward step: E = 5 eV total, drop of 4 eV. Compute R using swapped wave numbers and compare with Example 1.
8. Estimate R for E = 50 eV, V₀ = 2 eV using the high-energy approximation, then check with the exact formula.

## Essay prompts

1. Light reflecting from glass and electrons reflecting from a step: develop the analogy precisely, including what plays the role of refractive index, and state one place the analogy fails.
2. Why does R approach 1 as E approaches V₀ from above, in physical terms involving wavelength and speed on the plateau? Connect to the evanescent tail just below threshold.
3. A device engineer grades a heterojunction smoothly over 5 nm instead of abruptly. Predict the effect on electron reflection for 0.1 eV electrons (wavelength about 3.9 nm) and justify with wavelength-versus-grading comparison.

## Solutions

1. k₂/k₁ = √(1/4) = 0.5. R = (0.5/1.5)² = 0.111. T = 0.889.
2. k₂/k₁ = √(0.1/10) = 0.1. R = (0.9/1.1)² = 0.67. Barely above threshold, most electrons reflect despite sufficient energy.
3. √R = 0.5 = |1 − q|/(1 + q) where q = k₂/k₁. Solutions q = 1/3 or q = 3. q = 1/3: (E−V₀)/E = 1/9, V₀/E = 8/9, upward step near threshold. q = 3: downward step, kinetic energy quadruples... precisely (E + drop)/E = 9, drop = 8E.
4. V₀ − E = 4 eV, κ = 10.2 nm⁻¹, depth 0.098 nm. R = 1, T = 0.
5. q = 0.3: R = (0.7/1.3)² = 0.290. T = 4 × 0.3/(1.3)² = 1.2/1.69 = 0.710. Sum 1.000. Algebra: (k₁−k₂)² + 4k₁k₂ = (k₁+k₂)².
6. κ scales as √m: √1839 ≈ 42.9. Electron κ at 0.01 eV: 5.12 × 0.1 = 0.512 nm⁻¹. Neutron κ ≈ 22 nm⁻¹, depth ≈ 0.046 nm. Heavy particles penetrate far less at equal energy deficit; neutron mirrors exploit total reflection with tiny tails.
7. Incident side kinetic 5 eV... careful: arriving from high side with total E such that kinetic before drop is 1 eV and after is 5 eV gives q = √5 = 2.236, R = ((1−2.236)/(1+2.236))² = 0.146, identical to Example 1. R is direction-symmetric.
8. Approximation: (2/(4 × 50))² = (0.01)² = 1.0 × 10⁻⁴. Exact: q = √(48/50) = 0.98, R = (0.02/1.98)² ≈ 1.02 × 10⁻⁴. Agreement excellent.

## Summary

At a potential step, wave impedance mismatch reflects part of the probability current even when E > V₀: R = ((k₁−k₂)/(k₁+k₂))², T = 4k₁k₂/(k₁+k₂)², R + T = 1. Near threshold R → 1; far above, R ≈ (V₀/4E)². Below the step reflection is total but the wavefunction penetrates a depth 1/κ into the forbidden region. That tail is the seed of tunnelling.

**What you can now do:** compute R and T for any step, handle the below-threshold evanescent case, and recognise step physics in junctions and metal surfaces.

Forward link: Topic 5 puts a second step after the first, making a barrier of finite width. The tail reaches the far side, and transmission through the classically forbidden region becomes nonzero.
