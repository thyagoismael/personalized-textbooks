# Topic 8 — Electric Dipole in a Field: Torque and Energy

A compass needle turns to align with Earth's magnetic field. An electric dipole in an electric field does the same kind of thing: it twists until its positive end points along the field. That twist orients water molecules near ions, aligns liquid-crystal molecules in a display when voltage is applied, and lets a microwave oven heat food by shaking water dipoles billions of times per second. This topic derives torque and potential energy for a dipole in a uniform field, then states what changes when the field is non-uniform.

## Torque on a dipole

Uniform field E, dipole charges ±q separated by d, dipole moment p = qd directed from − to +, angle θ between p and E. Forces: +q feels F = qE along E; −q feels F = −qE opposite E. In a uniform field these are equal and opposite, so net force is zero. But they act at different points, forming a **couple** that rotates the dipole. Lever arm geometry gives torque magnitude

$$ τ = pE sin θ $$

directed so as to rotate p toward E, decreasing θ. In vector form,

$$ τ = p × E $$

Check extremes. θ = 0, p aligned with E: torque zero, stable equilibrium; positive end already downstream. θ = 180 degrees, p anti-aligned: torque also zero, but unstable; any nudge grows and flips the dipole. θ = 90 degrees: torque maximum, τ = pE. Units: (C·m)(N/C) = N·m, correct for torque. Compare magnetic dipole μ in field B: τ = μ × B, same structure, which is why compass intuition transfers.

Net force zero in uniform field surprises people who expect the field to pull the dipole along. It pulls both ends oppositely. Translation requires non-uniformity, below. Rotation is the uniform-field effect.

> **Misconception:** "A dipole in a uniform field accelerates along E like a positive charge." Net charge is zero, so net force qE − qE = 0. The centre of mass does not accelerate. Only torque acts. A free dipole released in uniform field rotates, oscillates about alignment if undamped, and stays in place.

## Potential energy

Work must be done by an external agent to rotate a dipole away from alignment against the torque. Potential energy, defined zero at θ = 90 degrees by convention, is

$$ U = −pE cos θ = −p · E $$

Minimum U = −pE at θ = 0, aligned, stable. Maximum U = +pE at θ = 180 degrees, anti-aligned. Energy difference between anti-aligned and aligned is 2pE, the work needed to flip a dipole against the field, or the energy released when it flips with the field. Derivative check: torque magnitude is −dU/dθ with sign conventions giving rotation toward decreasing U; systems move toward lower potential energy, here toward alignment. The convention U = 0 at 90 degrees is arbitrary; only differences matter, as always with potential energy.

Thermal comparison decides whether alignment survives in matter. At room temperature, thermal energy scale k_B T, with Boltzmann constant k_B = 1.381 × 10⁻²³ J/K, is about 4.1 × 10⁻²¹ J at 300 K. Water dipole p = 6.17 × 10⁻³⁰ C·m in a strong laboratory field E = 10⁵ N/C has pE = 6.2 × 10⁻²⁵ J, about ten thousand times smaller than k_B T. Thermal agitation wins; only a slight statistical alignment results. That slight alignment, summed over enormous numbers of molecules, is nevertheless dielectric polarisation, and it is why water's permittivity is large. Near an ion, fields reach 10⁸ to 10¹⁰ N/C, pE rivals or exceeds k_B T, and water molecules orient strongly: hydration shells around ions are this physics.

## Non-uniform field: net force

If E varies with position, forces on the two ends differ and net force is nonzero. For a dipole aligned with the field gradient, roughly F ≈ p × (dE/dx) along the direction of increasing field for a dipole aligned with E. A neutral polarisable object is drawn toward stronger field, whichever sign creates it, because induced dipole aligns with local E and then is pulled toward larger E. This explains the charged rod attracting paper and bending a thin stream of water, dielectrophoresis in microfluidics, and dust collection. Formula for induced dipole needs polarisability, later material; the direction rule, toward stronger |E|, is the keeper.

Oscillation completes the mechanics. A dipole with moment of inertia I, displaced slightly from alignment, obeys I θ'' = −pE θ for small θ, simple harmonic motion with angular frequency ω = √(pE/I). Same mathematics as pendulum and torsion balance, earlier sprints. Large oscillations are nonlinear, like a pendulum at large angle.

> **Misconception:** "U = −pE cos θ means aligned dipole has negative energy, so something is wrong." Zero of potential energy is a choice. Set U = 0 at alignment instead and U = pE(1 − cos θ), always positive, same differences, same torque. Physics lives in differences. Negative U values are bookkeeping, not a crisis.

## Worked checks

**Check 1 — torque and energy, laboratory dipole.** p = 2.0 × 10⁻¹² C·m, E = 500 N/C, θ = 30 degrees. Torque τ = pE sin θ = 2.0 × 10⁻¹² × 500 × 0.50 = 5.0 × 10⁻¹⁰ N·m, rotating p toward E. Energy U = −pE cos θ = −2.0 × 10⁻¹² × 500 × 0.866 = −8.7 × 10⁻¹⁰ J. At θ = 60 degrees, U = −5.0 × 10⁻¹⁰ J. Rotating from 30 to 60 degrees against torque costs ΔU = 3.7 × 10⁻¹⁰ J. Units: C·m × N/C = N·m = J. Small energies, because p is small; scale is honest.

**Check 2 — water molecule versus thermal energy.** p = 6.17 × 10⁻³⁰ C·m, E = 1.0 × 10⁵ N/C. Maximum torque τ = pE = 6.2 × 10⁻²⁵ N·m. Flip energy 2pE = 1.2 × 10⁻²⁴ J. Thermal k_B T at 300 K = 4.14 × 10⁻²¹ J, about 3400 times the flip energy. Conclusion: laboratory fields barely bias molecular orientation; dielectric response is statistical. Near an ion at distance 0.30 nm, E ≈ ke/r² = 8.99 × 10⁹ × 1.602 × 10⁻¹⁹/(9.0 × 10⁻²⁰) ≈ 1.6 × 10¹⁰ N/C, pE ≈ 9.9 × 10⁻²⁰ J, about 24 k_B T. Orientation is strong. Same formula, different regime; always compare pE with k_B T in matter.

**Check 3 — oscillation frequency.** Dipole p = 1.0 × 10⁻¹² C·m in E = 1000 N/C, moment of inertia I = 1.0 × 10⁻¹⁸ kg·m². ω = √(pE/I) = √(10⁻⁹/10⁻¹⁸) = √(10⁹) ≈ 3.2 × 10⁴ rad/s, frequency f = ω/(2π) ≈ 5.0 × 10³ Hz. Check units inside root: (N·m)/(kg·m²) = 1/s². Correct. Stronger field stiffens the angular spring, frequency rises as √E.

## Calculation exercises

1. Dipole p = 4.0 × 10⁻¹² C·m in E = 2000 N/C. Find torque at θ = 0, 30, 90, 180 degrees, and U at each angle.
2. Work needed to rotate the dipole of exercise 1 from aligned to anti-aligned, slowly. Where does the energy go if released from anti-aligned with slight nudge and no damping? With damping?
3. A dipole p = 1.0 × 10⁻²⁹ C·m sits in E = 5.0 × 10⁶ N/C. Compare pE with k_B T at 300 K. Is orientation strong or weak?
4. Two charges ±3.0 nC separated by 2.0 mm form a dipole in E = 400 N/C at θ = 45 degrees. Find p, torque, and U.
5. A dipole oscillates with I = 2.0 × 10⁻¹⁸ kg·m², p = 3.0 × 10⁻¹² C·m, E = 1500 N/C. Find small-oscillation frequency. What E doubles the frequency?
6. Estimate field near a sodium ion, charge +e, at r = 0.25 nm. For water dipole there, compute pE/(k_B T) at 300 K.
7. A dipole p = 2.0 × 10⁻¹² C·m aligned with x sits in non-uniform field E_x = 1000 + 5000x, SI units, x in metres, dipole centre at x = 0, separation d = 1.0 mm along x. Estimate net force by evaluating force on each end. Compare p dE/dx.
8. Liquid-crystal molecule effective p = 1.0 × 10⁻²⁹ C·m, display field E = 1.0 × 10⁶ N/C. Find flip energy 2pE and compare with k_B T. Why does the display still switch if thermal energy is larger? Hint: collective alignment, many molecules, elastic coupling.

## Essay prompts

1. Uniform field gives torque but no net force; non-uniform field gives both. Explain from forces on the two charges, and use it to explain a charged rod attracting neutral paper of either sign.
2. Compare pE with k_B T in three settings: water in laboratory field, water near an ion, microwave oven heating. Why does the oven work if alignment is weak? Include alternating field and lag.
3. Torque τ = p × E and energy U = −p·E mirror magnetic dipole formulas. State the analogy precisely and one place it breaks: sources of E versus B, or behaviour of monopoles.

## Solutions

1. pE = 4.0 × 10⁻¹² × 2000 = 8.0 × 10⁻⁹ J. Torque: θ = 0, 0; 30 degrees, 8.0 × 10⁻⁹ × 0.50 = 4.0 × 10⁻⁹ N·m; 90 degrees, 8.0 × 10⁻⁹ N·m; 180 degrees, 0 unstable. U = −pE cos θ: −8.0 × 10⁻⁹, −6.9 × 10⁻⁹, 0, +8.0 × 10⁻⁹ J.
2. Work = ΔU = 2pE = 1.6 × 10⁻⁸ J. Released with nudge, no damping: potential converts to rotational kinetic, dipole oscillates about alignment, energy conserved. With damping: oscillation decays, 1.6 × 10⁻⁸ J ends as thermal energy in surroundings, dipole settles aligned.
3. pE = 10⁻²⁹ × 5.0 × 10⁶ = 5.0 × 10⁻²³ J. k_B T = 4.14 × 10⁻²¹ J. Ratio 0.012. Weak orientation, slight statistical bias only.
4. p = qd = 3.0 × 10⁻⁹ × 2.0 × 10⁻³ = 6.0 × 10⁻¹² C·m. τ = pE sin 45° = 6.0 × 10⁻¹² × 400 × 0.707 = 1.7 × 10⁻⁹ N·m. U = −pE cos 45° = −1.7 × 10⁻⁹ J.
5. ω = √(pE/I) = √(3.0 × 10⁻¹² × 1500/2.0 × 10⁻¹⁸) = √(2.25 × 10⁹) = 4.74 × 10⁴ rad/s. f = 7.5 × 10³ Hz. Frequency scales √E, so doubling f needs four times E: 6000 N/C.
6. E = ke/r² = 8.99 × 10⁹ × 1.602 × 10⁻¹⁹/(6.25 × 10⁻²⁰) ≈ 2.3 × 10¹⁰ N/C. pE = 6.17 × 10⁻³⁰ × 2.3 × 10¹⁰ = 1.42 × 10⁻¹⁹ J. Ratio to k_B T: 1.42 × 10⁻¹⁹/4.14 × 10⁻²¹ ≈ 34. Strong orientation; hydration shell justified.
7. Ends at x = ±0.50 mm. Positive end, +q with q = p/d = 2.0 × 10⁻⁹ C, at x = +0.0005: E = 1002.5 N/C, force +2.005 × 10⁻⁶ N. Negative end at x = −0.0005: E = 997.5 N/C, force −1.995 × 10⁻⁶ N. Net F = +1.0 × 10⁻⁸ N toward increasing field. p dE/dx = 2.0 × 10⁻¹² × 5000 = 1.0 × 10⁻⁸ N. Agreement.
8. 2pE = 2 × 10⁻²⁹ × 10⁶ = 2.0 × 10⁻²³ J, about 0.005 k_B T per molecule. Switching is collective: elastic coupling aligns domains of many molecules, so effective energy scales with domain size, and field biases the collective state. Single-molecule comparison alone misleads in condensed matter.

## Summary

A dipole in uniform E feels no net force but torque τ = p × E, magnitude pE sin θ, rotating p toward E. Potential energy U = −p·E is minimum aligned, maximum anti-aligned, difference 2pE. Compare pE with k_B T to judge orientation in matter. Non-uniform fields exert net force toward stronger field for aligned or induced dipoles. You can now compute torque, energy, flip work, and oscillation frequency, and explain neutral-object attraction. Forward: the next node, em-electric-potential, turns field into voltage and energy per charge; Gauss's law then makes sheet and sphere results systematic.
