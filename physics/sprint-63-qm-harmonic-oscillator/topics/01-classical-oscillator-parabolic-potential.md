# Topic 1 — The Classical Oscillator and the Parabolic Potential

Pull a mass on a spring 5 cm sideways in a worklocal shop and let go. It does not drift away. It overshoots, returns, overshoots the other way, and repeats with a steady rhythm until friction drains the motion. A guitar string, a bridge deck in wind, a molecule's two atoms, and the electric field inside a laser cavity all do versions of the same thing. The **harmonic oscillator** is the simplest system that oscillates, and quantum mechanics turns it into the most useful model in physics. This topic builds the classical version carefully, because every quantum result in this sprint is a modification of it.

## Restoring force and Hooke's law

Choose x = 0 at the equilibrium position, where the net force is zero. Displace the mass by x. For small displacements, most restoring forces are proportional to displacement and point back toward equilibrium. This is **Hooke's law**:

$$ F = −k x $$

Here k is the **spring constant**, in newtons per metre (N/m). It measures stiffness. A stiff truck suspension spring might have k = 50,000 N/m. A soft laboratory spring might have k = 20 N/m. The minus sign is the physics: force opposes displacement. Remove it and the mass accelerates away forever, which is an unstable equilibrium, not an oscillator.

Newton's second law, F = m a, with a = d²x/dt², gives the **oscillator equation**:

$$ m d²x/dt² = −k x $$

Try a cosine solution, x = A cos(ωt + φ). Differentiating twice brings down a factor −ω². Substituting gives −mω²x = −kx, so the equation holds for any amplitude A and phase φ provided:

$$ ω = √(k/m) $$

The quantity ω is the **angular frequency**, in radians per second (rad/s). The ordinary frequency f, in cycles per second (hertz, Hz), and the period T, in seconds, follow:

$$ f = ω/(2π),   T = 1/f = 2π√(m/k) $$

Unit check: k/m has units (N/m)/kg = (kg·m/s²/m)/kg = 1/s². Its square root is 1/s, correct for ω. Limiting checks: a stiffer spring (larger k) oscillates faster; a heavier mass (larger m) oscillates slower. Both match experience. Amplitude does not appear in ω. Double the pull and the period stays the same, as long as Hooke's law still holds. That amplitude independence is the signature of harmonic motion, and it fails for a pendulum swung through large angles.

## Energy: kinetic, potential, total

The **potential energy** stored in the stretched spring is the work done stretching it:

$$ U(x) = ∫_{0}^{x} k x′ dx′ = (1/2) k x² = (1/2) m ω² x² $$

The second form uses k = mω². It is the form quantum mechanics prefers, because ω survives quantisation while k and m separately often do not. The **kinetic energy** is K = (1/2) m v². With x = A cos(ωt + φ), velocity is v = −Aω sin(ωt + φ), so:

$$ E = K + U = (1/2) m ω² A² $$

Total energy E is constant in the ideal model. It trades back and forth: all potential at the turning points x = ±A, where v = 0; all kinetic at x = 0, where speed is maximal, v_max = Aω. The **turning points** are where the classical particle reverses direction. Classically, the particle can never be found beyond them, because that would require U > E and negative kinetic energy. Remember that statement. Topic 5 breaks it, in a controlled way.

Energy scales as A². Double the amplitude, quadruple the energy. It also scales as ω² at fixed amplitude and mass. A molecule vibrating at 10¹⁴ Hz stores, per nanometre of amplitude, vastly more energy than a bridge deck moving at 1 Hz. Frequency is not a detail; it sets the energy scale of everything in this sprint.

## Why parabolas are everywhere

A real spring is not perfectly Hookean, and a molecule is not a spring at all. So why does this model work so widely? Because of a mathematical fact about smooth potential energy curves. Near any stable minimum at x₀, expand U(x) in powers of the displacement δ = x − x₀:

$$ U(x₀ + δ) ≈ U(x₀) + (1/2) U″(x₀) δ² + (1/6) U‴(x₀) δ³ + … $$

The linear term vanishes because the slope at a minimum is zero. The first surviving term is quadratic. So near equilibrium, *every* smooth potential looks like a parabola, with effective spring constant k_eff = U″(x₀), the curvature at the bottom. The cubic and higher terms are **anharmonic corrections**. They matter at large amplitude and are treated in Topic 7. At small amplitude they are negligible, and the system is a harmonic oscillator whether it is a spring, a pendulum at small angle, a floating buoy, or two atoms bound in a molecule.

This is an engineering pattern worth naming: linearise around the operating point. Control engineers do it to motors and aircraft. Chemists do it to molecular bonds. The quantum harmonic oscillator inherits the same logic. Wherever a system sits near a stable minimum and moves a little, this sprint's results apply.

For a pendulum of length L at small angle θ, the restoring torque gives ω = √(g/L). For a diatomic molecule, the two atoms move relative to each other. The relevant mass is the **reduced mass**:

$$ μ = m₁ m₂/(m₁ + m₂) $$

For hydrogen chloride, m₁ ≈ 1.67 × 10⁻²⁷ kg and m₂ ≈ 5.81 × 10⁻²⁶ kg, giving μ ≈ 1.63 × 10⁻²⁷ kg, close to the hydrogen mass because chlorine is heavy and barely moves. With a bond stiffness near k = 480 N/m, ω = √(480/(1.63 × 10⁻²⁷)) ≈ 5.4 × 10¹⁴ rad/s, so f ≈ 8.6 × 10¹³ Hz. That is infrared light, wavelength near 3.5 μm. Molecules really do vibrate at optical frequencies, which is why infrared spectroscopy works.

## Damping and driving, briefly

Real oscillators lose energy. **Damping** is a friction-like force opposing velocity, −b v. Light damping makes amplitude decay exponentially while barely changing ω. Heavy damping kills oscillation entirely. **Driving** is an external periodic force. Drive near the natural frequency and amplitude grows large: **resonance**. A badly mounted motor in a workshop shakes the bench violently at one speed and mildly at others. That is resonance, and it is why machine foundations are designed to move natural frequencies away from operating speeds.

Quantum oscillators also damp and are driven, by coupling to their environment and to light. The language of Topics 4 and 8, adding and removing quanta of energy, is how damping and driving are described microscopically. Keep the classical picture in mind: natural frequency, energy trading between kinetic and potential, resonance when driven at ω.

> **Misconception:** "The harmonic oscillator is only about springs, so it is a toy model." Wrong on both counts. The parabola is the universal shape of any potential near a stable minimum, so the model covers molecular bonds, crystal vibrations, trapped ions, and electromagnetic field modes. Toy models are discarded after teaching. This one is load-bearing in chemistry, condensed matter, optics, and quantum field theory.

## Worked examples

**Example 1 — bench spring.** A mass m = 0.50 kg hangs on a spring with k = 200 N/m, pulled to amplitude A = 0.050 m. Angular frequency: ω = √(200/0.50) = √400 = 20 rad/s. Frequency f = 20/(2π) ≈ 3.2 Hz, period T ≈ 0.31 s. Total energy E = (1/2)(200)(0.050)² = 0.25 J. Maximum speed v_max = Aω = 1.0 m/s. Check kinetic energy at centre: (1/2)(0.50)(1.0)² = 0.25 J. Consistent. Magnitude check: 0.25 J lifts 0.50 kg by about 5 cm against gravity, mgh = 0.50 × 9.8 × 0.05 ≈ 0.25 J. Sensible.

**Example 2 — molecular bond.** Hydrogen chloride, μ = 1.63 × 10⁻²⁷ kg, k = 480 N/m. ω = √(k/μ) ≈ 5.43 × 10¹⁴ rad/s. f = ω/(2π) ≈ 8.64 × 10¹³ Hz. Period T ≈ 1.16 × 10⁻¹⁴ s, about 12 femtoseconds. If the classical amplitude were A = 1.0 × 10⁻¹¹ m, a tenth of the bond length, E = (1/2)(480)(10⁻¹¹)² = 2.4 × 10⁻²⁰ J ≈ 0.15 eV. That is a chemical energy scale, thousands of times smaller than electronic energies of several eV. Vibration is the low-energy motion of molecules; rotation is lower still.

**Example 3 — pendulum as oscillator.** A pendulum of length L = 1.0 m: ω = √(9.8/1.0) ≈ 3.13 rad/s, T = 2π/ω ≈ 2.0 s. This is the seconds pendulum of old clocks. At amplitude 30° the true period is about 1.7% longer, because the potential is not exactly parabolic. At 5° the error is about 0.05%. The harmonic approximation is a small-amplitude statement, always.

## Calculation exercises

1. A mass of 2.0 kg on a spring with k = 800 N/m. Find ω, f, and T.
2. A spring stretches 0.030 m under a 6.0 N load. Find k. A 0.25 kg mass on it: find f.
3. An oscillator has m = 0.10 kg, ω = 50 rad/s, A = 0.020 m. Find E and v_max.
4. A molecule has μ = 1.14 × 10⁻²⁶ kg (carbon monoxide) and f = 6.4 × 10¹³ Hz. Find k.
5. A pendulum must have period 1.0 s. Find its length. What happens to T if length quadruples?
6. An oscillator's amplitude triples. By what factor do E and v_max change? What happens to T?
7. A car suspension corner carries 300 kg and oscillates at 1.2 Hz. Estimate k. If amplitude is 0.020 m, find E.
8. Two atoms, masses 12 u and 16 u, where 1 u = 1.66 × 10⁻²⁷ kg. Find μ in kg. With k = 1900 N/m (carbon monoxide is stiff), estimate f.

## Essay prompts

1. Explain, using the expansion of U(x) near a minimum, why systems with nothing in common mechanically, a buoy, a bond, a bridge, share the same oscillator mathematics. Where does the shared description break?
2. A workshop motor shakes violently at 1,450 rpm but runs smoothly at 1,200 and 1,700 rpm. Diagnose using resonance, and give two distinct engineering fixes with their trade-offs.
3. Amplitude independence of period is exact for the parabola and approximate for everything else. Explain what physical feature of the parabola causes it, and how you would detect anharmonicity from period measurements alone.

## Solutions

1. ω = √(800/2.0) = 20 rad/s. f = 20/(2π) ≈ 3.2 Hz. T ≈ 0.31 s.
2. k = 6.0/0.030 = 200 N/m. ω = √(200/0.25) ≈ 28 rad/s, f ≈ 4.5 Hz.
3. E = (1/2) m ω² A² = (1/2)(0.10)(2500)(0.0004) = 0.050 J. v_max = Aω = 1.0 m/s.
4. ω = 2πf ≈ 4.02 × 10¹⁴ rad/s. k = μω² = (1.14 × 10⁻²⁶)(1.62 × 10²⁹) ≈ 1,840 N/m.
5. T = 2π√(L/g), so L = g(T/(2π))² ≈ 9.8 × 0.0253 ≈ 0.25 m. Quadrupling L doubles T.
6. E scales as A²: factor 9. v_max scales as A: factor 3. T unchanged, in the harmonic model.
7. ω = 2π × 1.2 ≈ 7.54 rad/s. k = mω² = 300 × 56.9 ≈ 17,000 N/m. E = (1/2)(17,000)(0.020)² ≈ 3.4 J.
8. μ = (12 × 16/28) u ≈ 6.86 u ≈ 1.14 × 10⁻²⁶ kg. ω = √(1900/(1.14 × 10⁻²⁶)) ≈ 4.08 × 10¹⁴ rad/s, f ≈ 6.5 × 10¹³ Hz, matching Exercise 4.

## Summary

A harmonic oscillator has restoring force F = −kx, angular frequency ω = √(k/m), and parabolic potential U = (1/2) m ω² x². Energy E = (1/2) m ω² A² trades between kinetic and potential, with classical turning points at x = ±A. Any smooth potential is parabolic near its minimum, with k_eff equal to the curvature there, which is why the model covers springs, pendulums, molecules, and fields. Damping drains energy; driving at ω produces resonance.

**What you can now do:** compute ω, f, T, E, and v_max from m, k, and A; use reduced mass for a molecular bond; and explain why the parabola is universal near equilibrium.

Forward link: Topic 2 quantises this oscillator. The parabola stays, but the allowed energies become a ladder with equal spacing, and the lowest rung is not zero.
