# 1. Coupled Pendulums: When One Oscillator Moves Another

Hang two identical pendulums from the same bar and connect them with a light spring halfway down their strings. Pull the left bob aside and release it. At first only the left pendulum swings. Then its swing shrinks while the right one grows, until the left is almost still and the right swings with nearly the original amplitude. Then the process reverses. Nothing touched the right bob except the spring. That transfer, and the two special motions hidden inside it, are the subject of this sprint. Coupled oscillators are not a curiosity: they are how molecules vibrate, how buildings sway, how a string carries a wave, and why two machines bolted to one floor can shake each other apart.

## Definitions

An **oscillator** is a system that, displaced from equilibrium, is pulled back and overshoots, repeating with a characteristic frequency. A **degree of freedom** is one independent coordinate needed to describe the configuration. One pendulum swinging in a plane has one degree of freedom, its angle. Two pendulums have two, θ₁ and θ₂.

Two oscillators are **coupled** when the force on each depends on the position of the other, so neither can be solved alone. The **coupling** here is the spring between the bobs: it is stretched by the *difference* of their displacements, so it pulls them toward each other when they separate and pushes them apart when they approach. **Weak coupling** means the coupling force is small compared with each oscillator's own restoring force; **strong coupling** means it is comparable or larger. This distinction will control how fast energy swaps between them.

## The equations

For small angles, a pendulum of length L has natural angular frequency ω₀ = √(g/L), from the simple harmonic motion sprint. Write x₁ and x₂ for the horizontal displacements of the two bobs from equilibrium (x ≈ Lθ for small θ). Each bob feels gravity's restoring effect, −mω₀²x for its own displacement, plus the coupling spring. If the spring has stiffness k_c and is unstretched when x₁ = x₂, its extension is x₁ − x₂, so it pulls bob 1 with force −k_c(x₁ − x₂) and bob 2 with the opposite, −k_c(x₂ − x₁). Newton's second law for each bob gives

$$m x_1'' = -m\omega_0^2 x_1 - k_c(x_1 - x_2)$$
$$m x_2'' = -m\omega_0^2 x_2 - k_c(x_2 - x_1)$$

Divide by m and define the **coupling rate** κ = k_c/m, with units s⁻² (it is a squared frequency, not a frequency — check: (N/m)/kg = s⁻²). Then

$$x_1'' + \omega_0^2 x_1 + \kappa(x_1 - x_2) = 0$$
$$x_2'' + \omega_0^2 x_2 + \kappa(x_2 - x_1) = 0$$

Read each line as a budget. The ω₀² term is what the pendulum would do alone. The κ term is the neighbour's influence, and it vanishes exactly when x₁ = x₂: if both bobs move together, keeping a constant separation, the spring is never stretched and might as well not exist. Remember that observation; it is one of the two normal modes of Topic 2.

The same equations describe two masses on springs, which is easier to put numbers on, so this sprint's recurring bench system is: two masses m = 0.50 kg, each held by a wall spring k = 50 N/m, connected to each other by a coupling spring k_c = 5.0 N/m. Then ω₀ = √(k/m) = √(50/0.50) = √100 = 10 rad/s (f₀ ≈ 1.59 Hz), and κ = k_c/m = 5.0/0.50 = 10 s⁻². Note κ/ω₀² = 10/100 = 0.10: coupling is 10% of the main restoring effect, weak-to-moderate. Every topic returns to these numbers.

## Worked check 1: forces at an instant

Displace mass 1 by x₁ = 0.040 m, hold mass 2 at x₂ = 0, and release both from rest. At that instant, the wall spring pulls mass 1 back with k x₁ = 50 × 0.040 = 2.0 N. The coupling spring is stretched 0.040 m, so it pulls mass 1 back with a further k_c × 0.040 = 0.20 N, and pulls mass 2 forward with 0.20 N. Accelerations: a₁ = −2.2/0.50 = −4.4 m/s², a₂ = +0.20/0.50 = +0.40 m/s². Check against the equations: x₁'' = −ω₀²x₁ − κ(x₁−x₂) = −100(0.040) − 10(0.040) = −4.4 m/s². x₂'' = −0 − 10(0 − 0.040) = +0.40 m/s². Agreement, as it must be — the equations are just Newton's law written twice. The useful habit is the reverse: given any proposed motion x₁(t), x₂(t), substitute and verify, instead of trusting memory.

## Worked check 2: the pendulum version

Two pendulums, L = 0.50 m: ω₀ = √(9.81/0.50) = √19.62 ≈ 4.43 rad/s, period T₀ = 2π/4.43 ≈ 1.42 s. Suppose the coupling spring and its attachment point give κ = 0.98 s⁻², so κ/ω₀² = 0.98/19.62 = 0.050. Weaker coupling than the bench system. Topic 4 will show the energy-swap time is about π/(Δω) where Δω ≈ κ/ω₀ for weak coupling: here Δω ≈ 0.98/4.43 ≈ 0.22 rad/s, swap time ≈ π/0.22 ≈ 14 s, roughly ten swings. That matches the classic demonstration: the transfer is slow and graceful precisely because the coupling is weak. Double the spring stiffness and the swap takes half as long; the pendulums' own period barely changes.

> **Misconception:** "The right pendulum starts moving because the left one resonates with it, like a radio." No. There is no external driving force and no resonance in the driven sense. Both pendulums are part of one system with two degrees of freedom; the motion is a sum of two exact, permanent patterns (normal modes), and the apparent transfer is their interference. Resonance language will return legitimately in Topic 6, when an external force drives the system.

## Why identical oscillators matter

The clean energy swap needs the two oscillators to be (nearly) identical. If pendulum 2 is much longer, so its natural frequency differs from pendulum 1 by more than the coupling can bridge, then displacing pendulum 1 barely moves pendulum 2: the spring tugs at a rhythm pendulum 2 cannot follow, and the tugs average out. This is **detuning**: the frequency mismatch Δ = |ω₁ − ω₂| competing with coupling strength. Rule of thumb, made precise in Topic 4: complete transfer needs mismatch small compared with the mode splitting κ/ω₀. Engineers use both sides of this: identical tuning forks exchange energy readily (a hazard between machines on one foundation), while deliberate detuning is a cheap way to stop a neighbouring structure from joining in.

Damping, from the previous sprint, is set aside for now: assume it is small enough that many swaps happen before energy is lost to heat. Where it matters, Topic 6 brings it back, because without damping a driven mode grows without limit, which no real spring survives.

## Exercises

Calculation (solutions at the end of the topic):

1. Bench system: compute ω₀, f₀, κ, and κ/ω₀².
2. x₁ = 0.030 m, x₂ = −0.010 m, both at rest. Find both accelerations.
3. x₁ = x₂ = 0.030 m. Find both accelerations and state the coupling force.
4. A pendulum pair has L = 0.25 m. Find ω₀ and T₀. What κ gives κ/ω₀² = 0.10?
5. Coupling spring stiffened to k_c = 20 N/m in the bench system. Find κ and κ/ω₀²; weak or strong?
6. Mass 2 is clamped fixed (x₂ = 0 always). What is mass 1's oscillation frequency?
7. Estimate the swap time for Exercise 5 using Δω ≈ κ/ω₀, swap ≈ π/Δω.
8. Two pendulums have lengths 0.50 m and 0.55 m, κ = 0.98 s⁻². Compute both ω values, the mismatch, and compare with κ/ω₀. Expect a full swap?

Essay:

1. Explain to a shopkeeper why the untouched pendulum starts swinging, without using the word resonance, and say where its energy came from.
2. What would break if the coupling spring were replaced by a rigid rod? How many degrees of freedom remain, and what motion is possible?
3. Why does detuning stop the energy transfer? Connect it to pushing a swing at the wrong rhythm.

### Solutions

1. ω₀ = 10 rad/s, f₀ = 1.59 Hz, κ = 10 s⁻², ratio 0.10.
2. x₁'' = −100(0.030) − 10(0.040) = −3.4 m/s². x₂'' = −100(−0.010) − 10(−0.040) = 1.0 + 0.4 = +1.4 m/s².
3. Coupling term zero. Both a = −100 × 0.030 = −3.0 m/s². Coupling force 0 N.
4. ω₀ = √(9.81/0.25) = 6.26 rad/s, T₀ = 1.00 s. κ = 0.10 × 39.2 = 3.92 s⁻².
5. κ = 20/0.50 = 40 s⁻², ratio 0.40. No longer weak; coupling is a major part of the dynamics.
6. Equation: x₁'' + (ω₀² + κ)x₁ = 0, so ω = √110 ≈ 10.49 rad/s. Clamping the neighbour stiffens the system.
7. Δω ≈ 40/10 = 4.0 rad/s (rough, coupling not weak), swap ≈ π/4.0 ≈ 0.79 s. Exact value in Topic 3 gives a longer time; the approximation is already straining.
8. ω₁ = 4.43, ω₂ = √(9.81/0.55) = 4.22 rad/s; mismatch 0.21 rad/s. κ/ω₀ ≈ 0.22 rad/s. Comparable, so transfer will be partial, not complete.

## Summary

Two coupled oscillators obey two linked equations; the coupling force depends on the displacement difference and vanishes when both move together. Identical oscillators with weak coupling swap energy slowly and completely; detuning blocks the swap. You can now write the equations for any pair of spring-linked masses or pendulums and compute accelerations at an instant. Forward: Topic 2 finds the two permanent patterns, the normal modes, of which every motion is a sum — the key to the whole sprint and later to waves (wave-equation) and molecular spectra.
