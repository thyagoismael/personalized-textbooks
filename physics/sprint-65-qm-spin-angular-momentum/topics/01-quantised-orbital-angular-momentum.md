# Topic 1 — Quantised Orbital Angular Momentum

A bicycle wheel in an equatorial town can spin at 10, 11, or 10.37 revolutions per second. Nothing forbids the values in between. An electron in a hydrogen atom is different. Its orbital angular momentum comes only in fixed steps, and one component of it takes only a short list of values. That restriction explains spectral lines, chemical bonds, and why atoms do not collapse into featureless balls.

## Angular momentum in classical physics

**Angular momentum** measures rotational motion. For a particle of mass m moving with velocity v at position r from a chosen origin, its magnitude for circular motion is L = mvr, or L = rp when momentum p is perpendicular to r. Its direction is perpendicular to the plane of motion, given by the right-hand rule: curl fingers with the motion, thumb gives L. Units are kg·m²/s, the same as J·s.

A spinning disc has L = Iω, where I is moment of inertia and ω is angular speed in rad/s. Torque changes angular momentum: torque = dL/dt. With no external torque, L is conserved. That is why a figure skater spins faster when pulling arms in: I falls, ω rises, product stays fixed.

Check the scale. A 0.50 kg rim of radius 0.35 m moving at 5.0 m/s has L = 0.50 × 5.0 × 0.35 = 0.875 kg·m²/s. Atomic angular momentum is near 10⁻³⁴ J·s, about 10³⁴ times smaller. The classical formulas still define the quantity. Quantum mechanics restricts its allowed values.

## The quantum rules for orbital angular momentum

**Orbital angular momentum** is angular momentum from motion through space, as opposed to spin, Topic 2. For an electron in an atom it is labelled by the **orbital quantum number** l, a non-negative integer: l = 0, 1, 2, 3, and so on. Chemists call these s, p, d, f states.

The magnitude is not l × h/(2π). It is:

$$ |L| = √(l(l+1)) × h/(2π) $$

Here h = 6.626 × 10⁻³⁴ J·s, so h/(2π) = 1.055 × 10⁻³⁴ J·s. For l = 0, |L| = 0. For l = 1, |L| = √2 × h/(2π) = 1.49 × 10⁻³⁴ J·s. For l = 2, |L| = √6 × h/(2π) = 2.58 × 10⁻³⁴ J·s.

Only one component can be sharp at a time. Choose the z-axis, usually set by an external magnetic field. The **magnetic quantum number** m_l gives that component:

$$ L_z = m_l × h/(2π), with m_l = −l, −l+1, …, +l $$

There are 2l+1 allowed values. For l = 1: m_l = −1, 0, +1, so L_z = −h/(2π), 0, or +h/(2π). For l = 2: five values, m_l = −2 to +2. This discreteness of direction is called **space quantisation**. The vector L is never fully aligned with z unless l = 0, because |L| = √(l(l+1)) h/(2π) exceeds the largest component l h/(2π). The angle θ between L and z obeys cos θ = m_l / √(l(l+1)). For l = 1, m_l = 1: cos θ = 1/√2, θ = 45°. For l = 1, m_l = 0: θ = 90°.

This is not ignorance. If L_z is definite, L_x and L_y are indefinite, spread around a cone. Measuring L_x would give −h/(2π), 0, or +h/(2π) for l = 1, with probabilities set by the state. Uncertainty is built into the geometry.

## Why these rules arise

In the Schrödinger picture, the angular part of the wavefunction must be single-valued. Going around a full circle, angle φ increasing by 2π, must return the same wavefunction. That forces m_l to be an integer. Requiring well-behaved solutions at the poles of a sphere forces l to be an integer with |m_l| ≤ l. The derivation uses spherical coordinates and is deferred; the rules above are the usable result.

For hydrogen, the principal quantum number n limits l: l can be 0 up to n−1. The ground state, n = 1, has only l = 0. Its orbital angular momentum is zero. That already breaks the old Bohr picture of an electron circling like a planet: a circling charge would have angular momentum and would radiate. The real ground state is spherically symmetric, with no orbital circulation.

Check: n = 2 allows l = 0 and l = 1. So 2s has |L| = 0, and 2p has |L| = √2 h/(2π) with three m_l values. Total states for n = 2, ignoring spin: 1 + 3 = 4 = n². In general, summing 2l+1 for l = 0 to n−1 gives n². Spin will double this in Topic 3.

## Magnetic moment of orbital motion

A moving charge is a current loop, and a current loop is a magnet. The **orbital magnetic moment** μ has magnitude proportional to L. For an electron, charge −e:

$$ μ = −(e/(2m_e)) L $$

The minus sign matters: magnetic moment points opposite angular momentum for a negative charge. The natural unit is the **Bohr magneton**:

$$ μ_B = e h/(4π m_e) = 9.27 × 10⁻²⁴ J/T $$

Then μ_z = −m_l μ_B. For l = 1, m_l = 1: μ_z = −9.27 × 10⁻²⁴ J/T. In a magnetic field B along z, energy is U = −μ·B, so U = +m_l μ_B B. At B = 1.0 T, the shift for m_l = 1 is 9.27 × 10⁻²⁴ J = 5.79 × 10⁻⁵ eV, using 1 eV = 1.602 × 10⁻¹⁹ J. Small beside hydrogen level spacings of order 10 eV, but easily seen in spectroscopy. This splitting is the **Zeeman effect**, developed in Topic 5.

Engineering link: magnetic moment per atom, times number of atoms aligned, is what a permanent magnet, a motor, and an MRI scanner all exploit. The atomic unit μ_B sets the scale. A gram of iron contains about 10²² atoms; if each contributed about 2 μ_B aligned, total moment is near 10²² × 2 × 9.27 × 10⁻²⁴ ≈ 0.19 J/T. Real magnets are this arithmetic made solid.

> **Misconception:** "l = 1 means angular momentum equals exactly h/(2π), pointing along z." Wrong on both parts. The magnitude is √2 h/(2π). Only the z-component can equal h/(2π), and then the vector sits at 45° to z, with indefinite x and y components. Confusing magnitude with component is the most common error in this topic.

## Worked examples

**Example 1 — listing states.** For l = 3 (an f state), find |L|, allowed m_l, and angles for m_l = 3 and m_l = 0. |L| = √(3×4) h/(2π) = √12 × 1.055 × 10⁻³⁴ = 3.65 × 10⁻³⁴ J·s. m_l = −3, −2, −1, 0, 1, 2, 3: seven values. For m_l = 3, cos θ = 3/√12 = 0.866, θ = 30°. For m_l = 0, θ = 90°. Check: larger l allows closer alignment, 30° here versus 45° for l = 1. In the classical limit l large, θ can approach 0. Correspondence holds.

**Example 2 — Zeeman shift.** A p electron, l = 1, sits in B = 0.50 T. Find the three energies relative to zero field. U = m_l μ_B B. m_l = −1, 0, +1 gives U = −4.64 × 10⁻²⁴ J, 0, +4.64 × 10⁻²⁴ J. In eV: divide by 1.602 × 10⁻¹⁹, giving −2.9 × 10⁻⁵ eV, 0, +2.9 × 10⁻⁵ eV. Adjacent splitting is 2.9 × 10⁻⁵ eV. A photon of that energy has frequency f = E/h = 4.64 × 10⁻²⁴ / 6.626 × 10⁻³⁴ = 7.0 × 10⁹ Hz, microwave range. That is why magnetic resonance uses radio and microwaves, not visible light.

**Example 3 — counting hydrogen states.** For n = 3, list l values and count orbital states. l = 0, 1, 2. Counts: 1, 3, 5. Total 9 = 3². With spin, Topic 3, each doubles: 18 electron states. Check against the periodic table: the third shell holds 18 electrons. The counting here is the reason.

## Calculation exercises

1. Compute |L| for l = 0, 1, 2, 4 in units of h/(2π) and in J·s.
2. For l = 2, list all m_l and L_z values. How many states is that?
3. For l = 2, m_l = 2, find the angle between L and the z-axis.
4. For l = 10, m_l = 10, find that angle. Compare with l = 1 and comment on the classical limit.
5. Compute μ_z for l = 1, m_l = −1, in J/T, and its energy in B = 2.0 T along z.
6. Hydrogen n = 4: list allowed l, count orbital states, then count including a factor of two for spin.
7. A classical electron circles at radius 5.3 × 10⁻¹¹ m with speed 2.2 × 10⁶ m/s. Compute L = mvr and compare with h/(2π).
8. Estimate total magnetic moment if 10²⁰ atoms each contribute 1 μ_B aligned. Give the answer in J/T.

## Essay prompts

1. The hydrogen ground state has l = 0. Explain why this kills the planet-like orbit picture, and what replaces it.
2. Space quantisation says direction is restricted. Explain to a mechanic why L can never point exactly along z for l = 1, using the magnitude and component formulas.
3. Why does counting 2l+1 states matter for chemistry? Connect n = 3, 18 electrons with spin, and the structure of the periodic table.

## Solutions

1. l = 0: 0. l = 1: √2 = 1.414, so 1.49 × 10⁻³⁴ J·s. l = 2: √6 = 2.449, so 2.58 × 10⁻³⁴ J·s. l = 4: √20 = 4.472, so 4.72 × 10⁻³⁴ J·s.
2. m_l = −2, −1, 0, 1, 2. L_z = m_l × 1.055 × 10⁻³⁴ J·s: −2.11, −1.06, 0, +1.06, +2.11, all × 10⁻³⁴ J·s. Five states.
3. cos θ = 2/√6 = 0.816, θ = 35.3°.
4. cos θ = 10/√110 = 0.953, θ = 17.5°. Larger l aligns closer to z, approaching classical behaviour, but never reaching 0° at finite l.
5. μ_z = −m_l μ_B = +9.27 × 10⁻²⁴ J/T. U = −μ_z B = −9.27 × 10⁻²⁴ × 2.0 = −1.85 × 10⁻²³ J.
6. l = 0, 1, 2, 3. Counts 1+3+5+7 = 16 = 4². With spin: 32.
7. L = 9.11 × 10⁻³¹ × 2.2 × 10⁶ × 5.3 × 10⁻¹¹ = 1.06 × 10⁻³⁴ J·s, essentially h/(2π) = 1.055 × 10⁻³⁴ J·s. That coincidence is the old Bohr condition; the real ground state has l = 0, so the match is historical, not physical.
8. 10²⁰ × 9.27 × 10⁻²⁴ = 9.27 × 10⁻⁴ J/T.

## Summary

Orbital angular momentum is quantised: magnitude √(l(l+1)) h/(2π) for integer l, z-component m_l h/(2π) with m_l from −l to +l, giving 2l+1 states. The vector never fully aligns with z. Orbital motion carries magnetic moment μ = −(e/(2m_e))L, with unit μ_B = 9.27 × 10⁻²⁴ J/T, and field energy U = m_l μ_B B. Hydrogen allows l up to n−1, totalling n² orbital states.

**What you can now do:** compute magnitudes, components, cone angles, magnetic moments, and Zeeman shifts for any l, and count states in a shell.

Forward link: Topic 2 shows an experiment that orbital rules alone cannot explain, forcing a second kind of angular momentum: spin.
