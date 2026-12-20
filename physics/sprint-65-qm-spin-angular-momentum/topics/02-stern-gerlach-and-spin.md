# Topic 2 — The Stern-Gerlach Experiment and the Discovery of Spin

Send a beam of silver atoms through a magnet shaped so the field is stronger at the top than at the bottom. Classically, atomic magnets pointing in random directions should smear into a continuous band on a detector screen. In 1922, Otto Stern and Walther Gerlach saw two separate spots, with nothing in between. That split is direct evidence that angular momentum is quantised, and it later forced a new idea: electrons carry intrinsic angular momentum, called spin.

## What the apparatus does

A **Stern-Gerlach apparatus** has three parts: an oven producing a beam of neutral atoms, a magnet with a strongly non-uniform field, and a detector plate. Neutral atoms are used so the Lorentz force on a charge does not swamp the effect. Silver was chosen because each atom has one outer electron in an s state, l = 0, so orbital angular momentum is zero. Whatever magnetism remains cannot be orbital.

A magnetic moment μ in a field B has energy U = −μ·B. If B varies with position, there is a force toward stronger or weaker field depending on orientation. For field mainly along z, varying along z:

$$ F_z = μ_z × dB_z/dz $$

The quantity dB_z/dz is the **field gradient**, in T/m. A moment aligned with the field, μ_z positive, is pulled toward stronger field. Anti-aligned is pushed toward weaker field. Zero μ_z feels no force.

Classical prediction: μ_z = μ cos θ, with θ random, so μ_z takes every value between −μ and +μ. Deflection should be a continuous smear, widest at the centre where most orientations project small. Quantum prediction from Topic 1: μ_z takes only discrete values, so the beam splits into discrete spots, 2l+1 of them.

## What was seen, and why two spots matter

Silver gave two spots, equal intensity, symmetric about the undeflected position. Two spots means two allowed μ_z values, equal and opposite, neither zero. But the outer electron has l = 0, so orbital theory predicts one spot, undeflected. Something else carries angular momentum and magnetic moment.

That something is **spin**: intrinsic angular momentum of a particle, present even at rest, not from motion through space. The electron has spin quantum number s = 1/2. By the same pattern as orbital angular momentum:

$$ |S| = √(s(s+1)) × h/(2π) = √(3)/2 × h/(2π) $$

$$ S_z = m_s × h/(2π), with m_s = +1/2 or −1/2 $$

Only two components, hence two spots. The states are called **spin up** and **spin down** relative to the chosen axis. Up does not mean pointing straight up: |S| = 0.866 h/(2π), while S_z = 0.5 h/(2π), so the angle obeys cos θ = 0.5/0.866 = 0.577, θ = 54.7°. The cone picture from Topic 1 applies again.

Spin is not a tiny ball rotating. A classical electron-sized ball spinning fast enough to give this angular momentum would need surface speed far above light speed. Estimate: L near h/(2π) = 1.055 × 10⁻³⁴ J·s, radius at most about 10⁻¹⁸ m from scattering experiments, mass 9.11 × 10⁻³¹ kg. For a solid sphere, L = (2/5)mrv_surface, so v = 5L/(2mr) = 5 × 1.055 × 10⁻³⁴ / (2 × 9.11 × 10⁻³¹ × 10⁻¹⁸) ≈ 2.9 × 10¹⁴ m/s, about a million times light speed. Impossible. Spin is a quantum property, like charge, not a rotation you could film.

## The spin magnetic moment and the g-factor

Spin also carries magnetic moment, but with a different proportionality:

$$ μ_s = −g_s (e/(2m_e)) S, with g_s ≈ 2.0023 $$

The **g-factor** g_s is almost exactly 2, twice the orbital value of 1. Dirac's relativistic quantum theory predicts exactly 2; the small excess, 0.0023, comes from quantum electrodynamics and is one of the most precisely tested numbers in physics. For practical work, use g_s = 2.

Then μ_z for spin up, m_s = +1/2: μ_z = −2 × (e/(2m_e)) × (h/(4π)) = −μ_B. Wait, check signs carefully. S_z = +h/(4π). μ_z = −g_s(e/(2m_e))S_z = −μ_B. So spin up has magnetic moment pointing down, because the electron charge is negative. In the Stern-Gerlach magnet, spin-up silver atoms are deflected toward weaker field. Many textbooks ignore this sign and just say two spots. For engineering, signs decide which way a device switches, so keep them.

Magnitude check: |μ_z| = μ_B = 9.27 × 10⁻²⁴ J/T, exactly the size Stern and Gerlach measured. Orbital motion with l = 1, m_l = 1 would also give μ_B, but silver's outer electron has l = 0. The measured moment had to be spin.

## Sequential Stern-Gerlach: measurement changes the state

Block one spot, pass only spin-up atoms (relative to z) into a second magnet oriented along x. Result: two spots again, equal intensity. Atoms definitely up along z are half up, half down along x. Then take the x-up output into a third magnet along z: again half up, half down. The original z information is gone.

This shows **incompatible observables**: S_z and S_x cannot both be definite. Measuring one randomises the other. It is not clumsiness. No hidden label carried by the atom reproduces all sequential results together with other quantum tests, such as Bell experiments. The state is the full description; measurement prepares a new state.

For a spin prepared up along z, probability of up along an axis at angle θ to z is:

$$ P(up along new axis) = cos²(θ/2) $$

Check limits: θ = 0 gives cos²0 = 1, certain. θ = 180° gives cos²90° = 0, certain to be down, as it must. θ = 90° gives cos²45° = 0.50, matching the x-magnet result. This half-angle formula is a fingerprint of spin-1/2 and returns in Topic 3.

Engineering link: this is the physics of a **spin valve** and magnetic read heads. A layer magnetised one way passes electrons of one spin easily and blocks the other. Rotating relative magnetisation changes resistance, the giant magnetoresistance effect used in hard-disk heads since the late 1990s. Two outcomes, angle-dependent probability: Stern-Gerlach turned into a sensor.

> **Misconception:** "The two spots just show magnets aligning with the field, like compass needles." Compass needles align continuously and would fill the middle. The empty middle is the point: no atom had μ_z near zero. Allowed values are discrete, and measurement along a new axis gives fresh randomness, not a revealed pre-existing direction.

## Worked examples

**Example 1 — deflection force.** A silver atom, mass 1.79 × 10⁻²⁵ kg, crosses a magnet 0.10 m long with gradient dB_z/dz = 100 T/m at speed 500 m/s. Find force, acceleration, and deflection inside the magnet. F = μ_B × 100 = 9.27 × 10⁻²² N. a = F/m = 9.27 × 10⁻²² / 1.79 × 10⁻²⁵ = 5.2 × 10³ m/s². Time inside: t = 0.10/500 = 2.0 × 10⁻⁴ s. Deflection: (1/2)at² = 0.5 × 5.2 × 10³ × 4.0 × 10⁻⁸ = 1.0 × 10⁻⁴ m = 0.10 mm. Small, then magnified by free flight to the plate. Real apparatus used strong gradients and long flight paths for exactly this reason.

**Example 2 — probabilities at an angle.** Spin-up along z enters a magnet at θ = 60° to z. P(up) = cos²30° = 0.75. P(down) = sin²30° = 0.25. From 10,000 atoms, expect about 7,500 and 2,500, with statistical fluctuation near √7500 ≈ 87. Check θ = 120°: cos²60° = 0.25. Symmetric, as expected.

**Example 3 — spin magnitude and angle.** Compute |S| and the cone angle for spin up. |S| = (√3/2) × 1.055 × 10⁻³⁴ = 9.14 × 10⁻³⁵ J·s. S_z = 0.5 × 1.055 × 10⁻³⁴ = 5.27 × 10⁻³⁵ J·s. cos θ = 5.27/9.14 = 0.577, θ = 54.7°. The transverse component magnitude is √(|S|² − S_z²) = √(0.75 − 0.25) h/(2π) = √0.5 h/(2π), indefinite in direction around the cone.

## Calculation exercises

1. An atom with l = 2 and no spin enters a Stern-Gerlach magnet. How many spots, and what μ_z values?
2. Repeat for a spin-1/2 particle alone. How many spots, and what μ_z values including sign?
3. Using Example 1, double the gradient to 200 T/m. What happens to deflection? Halve the speed instead; what happens?
4. Spin up along z is measured along an axis at 45°. Find P(up) and P(down).
5. At what angle θ is P(up) = 0.90 for a z-up spin? Give θ in degrees.
6. Compute |S| for s = 1/2 in J·s, and S_z for both states.
7. A proton has spin 1/2 and magnetic moment magnitude 1.41 × 10⁻²⁶ J/T. In gradient 100 T/m, find the force. Compare with the electron value.
8. Sequential test: z-up beam, then x magnet keeping x-up, then z magnet. From 8,000 initial atoms, how many emerge in each final spot, ignoring losses?

## Essay prompts

1. Why was silver, with an l = 0 outer electron, the right atom to expose spin? What would l = 1 have hidden?
2. Explain why spin cannot be a literal rotating ball, with the surface-speed estimate, and what spin is instead.
3. Sequential Stern-Gerlach results versus a hidden-label model: state what the label model predicts for z, then x, then z, and where it fails.

## Solutions

1. Five spots, m_l = −2 to +2, μ_z = −m_l μ_B: +2μ_B, +μ_B, 0, −μ_B, −2μ_B. Central spot undeflected.
2. Two spots. Spin up: μ_z = −μ_B. Spin down: μ_z = +μ_B. No central spot.
3. Force doubles, deflection doubles to 0.20 mm. Halving speed doubles time, deflection scales as t², so it quadruples to 0.40 mm. Slow atoms deflect more; oven temperature is an experimental knob.
4. P(up) = cos²22.5° = 0.854. P(down) = 0.146.
5. cos²(θ/2) = 0.90, cos(θ/2) = 0.949, θ/2 = 18.4°, θ = 36.9°.
6. |S| = 9.14 × 10⁻³⁵ J·s. S_z = ±5.27 × 10⁻³⁵ J·s.
7. F = 1.41 × 10⁻²⁶ × 100 = 1.41 × 10⁻²⁴ N, about 660 times smaller than the electron moment force 9.27 × 10⁻²² N. Nuclear moments are roughly a thousand times smaller than electronic ones; that ratio returns in MRI and NMR.
8. x magnet keeps half: 4,000 x-up. Final z magnet splits evenly: 2,000 up, 2,000 down. Original z-up certainty is destroyed by the x measurement.

## Summary

Stern-Gerlach splits a beam by μ_z through a field gradient, F_z = μ_z dB_z/dz. Silver gave two spots despite l = 0, proving intrinsic spin s = 1/2 with S_z = ±h/(4π), |S| = (√3/2)h/(2π), cone angle 54.7°, and magnetic moment magnitude μ_B with g-factor near 2. Measurement along a new axis at angle θ gives up with probability cos²(θ/2) and erases previous component information.

**What you can now do:** predict spot counts, deflections, signs, and sequential-measurement probabilities for spin-1/2 beams.

Forward link: Topic 3 writes spin states as two-component objects, spinors, and turns these probabilities into algebra you can compute with.
