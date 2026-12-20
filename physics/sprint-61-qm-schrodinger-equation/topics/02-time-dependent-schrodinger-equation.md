# Topic 2 — The Time-Dependent Schrödinger Equation

A neutron beam passes through a crystal and diffracts like a wave with wavelength near 0.1 nm. The same neutrons trigger a detector one by one, like particles. In 1926 Erwin Schrödinger wrote a wave equation whose solutions ψ(x, t) predict the diffraction pattern through |ψ|². It is not Newton's second law in disguise. It is a new law of motion for amplitudes. Everything in non-relativistic quantum mechanics — atoms, molecules, semiconductors, lasers — is built by solving it with different potentials.

## The equation

For one particle of mass m moving in one dimension under potential energy V(x, t), the **time-dependent Schrödinger equation** is:

$$ i (h/(2π)) ∂ψ/∂t = −((h/(2π))²/(2m)) ∂²ψ/∂x² + V(x, t) ψ $$

Read it in pieces. The left side is i times h/(2π) times the rate of change of ψ. The first term on the right is kinetic energy acting on ψ. The second term is potential energy times ψ. The quantity h/(2π) appears so often that physics gives it a name, the **reduced Planck constant**, but this sprint writes it out as h/(2π) ≈ 1.055 × 10⁻³⁴ J·s. Keep the factor straight: h = 6.626 × 10⁻³⁴ J·s, h/(2π) is smaller by 2π.

In three dimensions, ∂²/∂x² becomes the **Laplacian** ∇² = ∂²/∂x² + ∂²/∂y² + ∂²/∂z²:

$$ i (h/(2π)) ∂ψ/∂t = −((h/(2π))²/(2m)) ∇²ψ + V(x, y, z, t) ψ $$

The equation is **linear**: if ψ₁ and ψ₂ are solutions for the same V, so is any superposition c₁ψ₁ + c₂ψ₂. Linearity is why interference survives in time. It is also **first order in time**: knowing ψ at one instant determines ψ at all later times, given V. Unlike Newton's law, you do not also specify a velocity. The initial wavefunction is the complete state.

The i is essential. It makes solutions oscillate in phase rather than grow or decay like heat flow. Remove i and you get a diffusion equation. Keep i and probability is conserved, shown below.

## Where it comes from — honestly

The Schrödinger equation is a **postulate**, motivated but not derived from classical physics. The motivation: a free particle wave ψ = A e^(i(kx − ωt)) should satisfy de Broglie relations p = (h/(2π))k and E = (h/(2π))ω, with E = p²/(2m) for a free non-relativistic particle. Differentiate: i(h/(2π)) ∂ψ/∂t = (h/(2π))ω ψ = Eψ. Also −((h/(2π))²/(2m)) ∂²ψ/∂x² = ((h/(2π))²k²/(2m)) ψ = (p²/(2m)) ψ = Eψ. Both sides agree for a free particle. Adding V(x) ψ extends the energy bookkeeping to E = p²/(2m) + V. That is a plausibility argument, not a proof. The justification is experimental: spectra, scattering, tunnelling, and devices agree with it to high precision in its domain.

Its domain has limits. It is **non-relativistic**: speeds well below c, energies well below mc². It treats particle number as fixed: no creation or annihilation. For electrons in atoms and solids, speeds near 10⁶ m/s, about c/300, so it works extremely well. For particle physics at GeV energies, use relativistic quantum field theory instead.

## The Hamiltonian

The right-hand operator is the **Hamiltonian operator**, written H with a hat in many books; here write H_op to keep plain text clear:

$$ H_op = −((h/(2π))²/(2m)) ∂²/∂x² + V(x, t) $$

Then the equation is compact:

$$ i (h/(2π)) ∂ψ/∂t = H_op ψ $$

H_op is the total-energy operator. Topic 3 develops operators properly. For now: applying H_op to ψ gives the rate at which ψ's phase and shape change. If ψ is an eigenfunction of H_op with energy E, then ψ(t) = ψ(0) e^(−iEt/(h/(2π))), pure phase rotation. That is a stationary state, Topic 5.

## Probability conservation and current

Normalization must survive time evolution, or probabilities would leak. Define probability density P = |ψ|² and **probability current** j:

$$ j(x, t) = ((h/(2π))/m) Im(ψ* ∂ψ/∂x) $$

where Im means imaginary part. From the Schrödinger equation and its conjugate, one derives the **continuity equation**:

$$ ∂P/∂t + ∂j/∂x = 0 $$

Probability lost from a region flows out through its boundaries as current j. Integrate over all space: total probability is constant if j vanishes at infinity. So a normalized ψ stays normalized. Check the logic: this is the same bookkeeping as charge conservation in electromagnetism, ∂ρ/∂t + ∇·J = 0. Probability is neither created nor destroyed by the equation. Measurement is a separate postulate; the equation itself is deterministic and reversible.

For a plane wave ψ = A e^(i(kx − ωt)), j = |A|² (h/(2π))k/m = P × v, density times velocity p/m. That check confirms j means what its name says.

## Potential energy does the engineering

V(x) is where the physical problem enters. V = 0: free particle. V = (1/2)mω²x²: harmonic oscillator, model of molecular vibration. V = −e²/(4πε₀r): hydrogen atom. V periodic in a crystal: electrons in silicon, bands and band gaps. V a step or barrier: tunnelling in flash memory and scanning tunnelling microscopes. Same equation, different V, different technology. When you later design or repair electronics, the device physics under the circuit symbols is this equation solved in a crystal potential.

Units check: (h/(2π)) ∂ψ/∂t has units J·s × ψ/s = J ψ. Kinetic term: (J·s)²/kg × ψ/m². Since J = kg·m²/s², this is kg·m²/s² × ψ = J ψ. Vψ is J ψ. Consistent.

> **Misconception:** "The Schrödinger equation describes a wave of stuff, so ψ must be a physical field like the electric field." Wrong in a specific way. The electric field carries energy and momentum and can be measured at a point. ψ for two particles lives in six-dimensional configuration space, not ordinary space, and only |ψ|² connects to measurement statistics. Treating ψ as a material wave leads to false expectations, such as fractional charge density, which experiments reject.

## Time stepping and stability

Numerical evolution advances ψ in small time steps Δt. Phase rotation per step for energy E is EΔt/(h/(2π)). If that phase exceeds order one radian, a naive explicit scheme becomes inaccurate or unstable, even though exact equation conserves probability. For E = 10 eV, (h/(2π))/E ≈ 6.6 × 10⁻¹⁷ s, so steps must be far below a femtosecond for explicit accuracy. Real solvers use unitary schemes, split-operator or Crank-Nicolson methods, that preserve normalization by construction. Lesson generalises: conservation in exact mathematics does not guarantee conservation in discretised arithmetic. Check norm drift as a solver diagnostic. If total probability drifts from 1 by more than your tolerance, results after that time are not physics, whatever the plots look like.

Boundary conditions in time-dependent problems also matter. Absorbing boundaries simulate open space for scattering packets. Reflecting box boundaries simulate confinement. Choosing wrong boundary creates artificial revivals: packet hits wall, returns, interferes with itself, and an inexperienced analyst reports new physics. State domain and boundary rule with every simulation, same discipline as normalization in Topic 1.

## Worked examples

**Example 1 — free-particle check.** Verify ψ = A e^(i(kx − ωt)) solves the equation with V = 0, and find ω(k). Left: i(h/(2π))(−iω)ψ = (h/(2π))ω ψ. Right: −((h/(2π))²/(2m))(ik)²ψ = ((h/(2π))²k²/(2m)) ψ. Equality requires ω = (h/(2π))k²/(2m). This is the **dispersion relation**. Check with E = (h/(2π))ω and p = (h/(2π))k: E = p²/(2m). Correct.

**Example 2 — phase rotation rate.** An energy eigenstate has E = 2.0 eV = 3.20 × 10⁻¹⁹ J. Its phase rotates at angular frequency ω = E/(h/(2π)) = 3.20 × 10⁻¹⁹ / 1.055 × 10⁻³⁴ ≈ 3.0 × 10¹⁵ rad/s. Period 2π/ω ≈ 2.1 × 10⁻¹⁵ s. That matches visible-light periods, as it should: 2 eV photons are red light. |ψ|² does not change, because phase rotation cancels in ψ*ψ.

**Example 3 — kinetic energy scale.** Estimate kinetic energy from curvature: ψ varies over length L = 0.10 nm, so ∂²ψ/∂x² is order ψ/L². Kinetic energy order (h/(2π))²/(2mL²) for an electron: (1.055 × 10⁻³⁴)²/(2 × 9.11 × 10⁻³¹ × 10⁻²⁰) ≈ 6.1 × 10⁻¹⁹ J ≈ 3.8 eV. Check: atomic energies are eV scale. Confinement to atomic size forces eV kinetic energy. This estimate, confinement costs kinetic energy, drives much of chemistry.

## Calculation exercises

1. Compute h/(2π) from h = 6.626 × 10⁻³⁴ J·s and compare with 1.055 × 10⁻³⁴ J·s.
2. For a free electron with k = 1.0 × 10¹⁰ m⁻¹, find p, E in eV, and ω.
3. Show ψ = A e^(i(kx − ωt)) with V = V₀ constant gives ω = ((h/(2π))k²/(2m)) + V₀/(h/(2π)).
4. An eigenstate has E = −13.6 eV. Find its phase angular frequency magnitude and period. Why does negative E not make |ψ|² decay?
5. Estimate confinement kinetic energy for a proton in L = 1.0 fm = 10⁻¹⁵ m. Compare with MeV scale. 1 eV = 1.602 × 10⁻¹⁹ J.
6. For ψ real at some instant, what is j? What does that say about probability flow at that instant?
7. Check units of j: ψ units m^(−1/2), ∂ψ/∂x units m^(−3/2), (h/(2π))/m units. Confirm j is probability per second crossing a point in one dimension.
8. If V doubles everywhere by adding constant C, how do solutions change? What happens to |ψ|² and to energy differences?

## Essay prompts

1. The Schrödinger equation is motivated, not derived. Explain what that means, and what kind of evidence justifies using it in semiconductor engineering.
2. Why does first order in time matter? Compare the information needed to predict a classical particle and a quantum particle.
3. Probability conservation follows from the equation. Explain the continuity equation in words, with the charge-conservation analogy and one place the analogy stops.

## Solutions

1. 6.626 × 10⁻³⁴/6.283 = 1.055 × 10⁻³⁴ J·s. Matches.
2. p = 1.055 × 10⁻³⁴ × 10¹⁰ = 1.055 × 10⁻²⁴ kg·m/s. E = p²/(2m) ≈ 6.1 × 10⁻¹⁹ J ≈ 3.8 eV. ω = E/(h/(2π)) ≈ 5.8 × 10¹⁵ rad/s.
3. Right side: ((h/(2π))²k²/(2m) + V₀) ψ. Left: (h/(2π))ω ψ. Divide by (h/(2π))ψ for the result.
4. |ω| = 13.6 × 1.602 × 10⁻¹⁹/1.055 × 10⁻³⁴ ≈ 2.07 × 10¹⁶ rad/s, period ≈ 3.0 × 10⁻¹⁶ s. Phase factor e^(−iEt/(h/(2π))) has modulus 1 for real E, positive or negative. No decay.
5. (1.055 × 10⁻³⁴)²/(2 × 1.67 × 10⁻²⁷ × 10⁻³⁰) ≈ 3.3 × 10⁻¹² J ≈ 21 MeV. Nuclear energies are MeV scale. Confinement explains the scale.
6. ψ* ∂ψ/∂x is real, imaginary part zero, so j = 0. No net probability flow at that instant, as at a turning point of a standing wave.
7. (h/(2π))/m has units (kg·m²/s)/kg = m²/s. Times ψ* ∂ψ/∂x units m⁻² gives 1/s. Correct for one-dimensional current.
8. Energies shift by C, ψ gains extra phase e^(−iCt/(h/(2π))). |ψ|² unchanged, energy differences unchanged. Choice of energy zero is convention.

Sign discipline: time factor e^(−iEt/(h/(2π))), spatial plane wave e^(i(kx − ωt)) for motion toward +x with p positive. Flip a sign and momentum or energy sign flips with it. Derive signs from operator action each time until automatic: p_op on e^(ikx) gives +(h/(2π))k, H_op eigenfunction evolves with minus i E t over h/(2π). Memorised signs without derivation decay under pressure. Derived signs recover. Also distinguish V(x) potential energy in joules or eV from electric potential in volts. Electron potential energy is −e times electric potential, sign and unit both change. Device physics errors often start exactly there.

## Summary

The time-dependent Schrödinger equation, i(h/(2π)) ∂ψ/∂t = H_op ψ, is the law of motion for amplitudes. It is linear, first order in time, non-relativistic, and conserves total probability through a continuity equation with current j. The Hamiltonian H_op contains kinetic plus potential energy; V(x) defines the physical problem. Plane waves satisfy it with E = p²/(2m). Eigenstates rotate in phase at ω = E/(h/(2π)) with constant |ψ|².

**What you can now do:** write the equation in one and three dimensions, check units and plane-wave solutions, compute phase rates and confinement energy scales, and state its domain of validity.

Forward link: Topic 3 makes operators precise — position, momentum, energy — and states what measurement outcomes are possible.
