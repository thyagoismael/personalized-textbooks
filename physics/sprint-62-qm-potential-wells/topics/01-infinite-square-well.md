# Topic 1 — The Infinite Square Well

Trap an electron between two impenetrable walls 1 nm apart, about four silicon atoms side by side. Classically it could sit still, or bounce at any speed. Quantum mechanics allows neither. The electron has a minimum energy of about 0.38 eV, and only a ladder of higher energies: 0.38, 1.5, 3.4, 6.0 eV, in the ratio 1 : 4 : 9 : 16. Confinement alone, with no spring and no attraction, creates discrete energies. This is the cleanest model of why atoms, quantum dots, and thin semiconductor layers have energy levels at all.

## The model

A **potential well** is a region where a particle's potential energy V(x) is lower than outside, so it tends to stay inside. The **infinite square well**, also called the particle in a box, is the extreme idealisation: V = 0 between x = 0 and x = L, and V is infinite outside. Infinite potential means the particle can never be found outside, so its wavefunction ψ(x) must be zero at and beyond the walls. Inside, the particle is completely free: no forces act. All the physics comes from the boundary conditions.

Recall the time-independent Schrödinger equation from the previous sprint. Inside the well, V = 0, so it reads:

$$ −(h/(2π))²/(2m) × d²ψ/dx² = E ψ $$

Here h = 6.626 × 10⁻³⁴ J·s, m is the particle mass, and E is its total energy, all kinetic inside the well. We write h/(2π) out in full throughout this sprint; many books abbreviate it with a crossed h. Its value is 1.055 × 10⁻³⁴ J·s.

## Solving inside the well

The equation says the second derivative of ψ is proportional to −ψ. Sines and cosines have exactly that property. The general solution is:

$$ ψ(x) = A sin(kx) + B cos(kx), with k = √(2mE)/(h/(2π)) $$

The quantity k is the **wave number**, k = 2π/λ, where λ is the de Broglie wavelength. Now apply the walls. At x = 0, ψ = 0 forces B = 0, because cos(0) = 1 while sin(0) = 0. At x = L, ψ = A sin(kL) = 0, and A cannot be zero or there is no particle. So sin(kL) = 0, which requires:

$$ kL = nπ, n = 1, 2, 3, ... $$

This is a standing-wave condition, identical in form to a guitar string fixed at both ends: an integer number of half-wavelengths fits in L, so λ = 2L/n. The integer n is the **quantum number** of the state. Note n = 0 is excluded: it gives ψ = 0 everywhere, no particle. Negative n gives the same states with a sign flip, which changes nothing physical.

## The energy ladder

Insert k = nπ/L into E = (h/(2π))²k²/(2m):

$$ Eₙ = n²h²/(8mL²), n = 1, 2, 3, ... $$

Read the formula as an engineer. Energy rises with n², so levels spread apart as n grows. Energy falls as 1/L²: double the box width, quarter every energy. Energy falls as 1/m: heavy particles in the same box have closely spaced levels, one reason macroscopic objects show no visible quantisation. The lowest state, n = 1, is the **ground state**, with **zero-point energy** E₁ = h²/(8mL²). It is not zero. A confined particle cannot have exactly zero kinetic energy, because a wavefunction squeezed into L must curve, and curvature in ψ means kinetic energy. This is the uncertainty principle in concrete form: position confined to about L forces momentum spread of order h/L, hence kinetic energy of order h²/(mL²).

Check the numbers. For an electron, m = 9.11 × 10⁻³¹ kg, in L = 1.0 nm: E₁ = 0.376 eV, where 1 eV = 1.602 × 10⁻¹⁹ J. Memorise the scaling form:

$$ E₁(electron) ≈ 0.376 eV × (1 nm/L)² $$

At L = 0.10 nm, atomic size, E₁ = 37.6 eV, the right order for atomic binding energies. At L = 10 nm, E₁ = 0.00376 eV, far below thermal energy kT ≈ 0.026 eV at room temperature, so many levels are thermally populated and behaviour looks almost classical. The crossover where E₁ ≈ kT, near L ≈ 4 nm for electrons, is roughly where quantum confinement stops dominating device behaviour at room temperature. Quantum dots are made a few nanometres across precisely to stay on the quantum side of that line.

## Wavefunctions and normalisation

Each state has wavefunction ψₙ(x) = A sin(nπx/L). The constant A is fixed by **normalisation**: total probability of finding the particle somewhere must be 1, so the integral of |ψ|² from 0 to L equals 1. The average of sin² over whole half-cycles is 1/2, so A²L/2 = 1 and A = √(2/L):

$$ ψₙ(x) = √(2/L) sin(nπx/L) $$

Units check: |ψ|² is probability per unit length, so ψ has units of 1/√(length). √(2/L) has exactly those units. Topic 2 extracts probabilities from these functions. For now note the shape: n = 1 is one arch, maximum at the centre. n = 2 has two arches and a zero, a **node**, at the centre. In general ψₙ has n − 1 interior nodes and n arches. Higher energy means more wiggles, shorter wavelength, larger momentum. That link, curvature and wiggliness equal kinetic energy, is worth keeping permanently.

## Transitions and photons

A particle in the well changes state by absorbing or emitting a photon whose energy equals the level difference, hf = |Eₙ − Eₘ|. For the 1 nm electron well, the n = 2 to n = 1 transition releases E₂ − E₁ = 3 × 0.376 = 1.13 eV, a photon of wavelength λ = hc/E ≈ 1240 eV·nm / 1.13 eV ≈ 1100 nm, near infrared. Shrink the well to 0.5 nm and E₁ quadruples to 1.50 eV; the same transition gives 4.5 eV, ultraviolet. This size-tunes-colour effect is real technology: semiconductor quantum dots fluoresce blue when small, red when larger, with identical chemistry. Display makers buy that tunability.

> **Misconception:** "The ground-state energy is just a mathematical offset; the particle is really at rest." Wrong. Zero-point energy is measurable kinetic energy. It contributes to pressure, to chemical bond lengths, and to why helium stays liquid near absolute zero. A particle truly at rest at a known position would violate the uncertainty principle. Confinement costs energy, always.

## Where the model fails

Infinite walls do not exist. Real wells have finite depth, wavefunctions leak out, and energies sit lower than this formula predicts (Topic 3). The model also ignores interactions between particles and treats one dimension only. A three-dimensional box separates into three independent ladders, E proportional to nₓ²/Lₓ² + n_y²/L_y² + n_z²/L_z², which matters for quantum dots confined in all directions. Despite the idealisations, the infinite well gives correct scaling and order-of-magnitude energies for atoms, nuclei, dots, and thin films. A proton in a 10 fm box, nuclear size, has E₁ ≈ 2.0 MeV, the right scale for nuclear level spacings. One formula, atomic to nuclear, because the physics is only confinement.

## Worked examples

**Example 1 — electron in a 2.0 nm well.** E₁ = 0.376 × (1/2)² = 0.094 eV. E₂ = 4 × 0.094 = 0.376 eV. E₃ = 9 × 0.094 = 0.846 eV. Photon from n = 3 to n = 2: ΔE = 0.47 eV, λ = 1240/0.47 ≈ 2640 nm, mid-infrared. Check: wider box, smaller spacings, longer wavelengths. Consistent.

**Example 2 — designing a dot.** You want the n = 2 to n = 1 photon at 620 nm, red light, so ΔE = 1240/620 = 2.0 eV. ΔE = 3E₁, so E₁ = 0.67 eV. From E₁ = 0.376 × (1 nm/L)², (1 nm/L)² = 1.78, so L = 0.75 nm. Real dots emitting red are larger, a few nm, because effective mass in a semiconductor is smaller than free electron mass and walls are finite. The estimate is the right order and shows which knobs to turn.

**Example 3 — a macroscopic box.** A 1 g ball in a 10 cm box: E₁ = h²/(8mL²) = (6.626 × 10⁻³⁴)²/(8 × 10⁻³ × 0.01) ≈ 5.5 × 10⁻⁶³ J. Level spacing near any realistic energy is utterly negligible; the ladder is a continuum for all practical purposes. Quantisation is universal but invisible at large mL². Check the scaling: it is the mL² in the denominator that kills it.

## Calculation exercises

1. An electron sits in a well of width 0.50 nm. Find E₁, E₂, E₃ in eV.
2. A proton (mass 1836 electron masses) sits in a 1.0 nm well. Find E₁ in eV and compare with the electron value.
3. An electron well has E₁ = 1.0 eV. Find L.
4. Find the wavelength of the photon emitted in the n = 4 to n = 2 transition for an electron in a 1.0 nm well.
5. A well is widened from 1.0 nm to 3.0 nm. By what factor does E₃ change? What is the new E₃ for an electron?
6. For L = 2.0 nm, write ψ₂(x) with its numerical amplitude in nm⁻¹/², and state where its node is.
7. Estimate E₁ for an electron confined to 0.20 nm, and compare with the ionisation energy of hydrogen, 13.6 eV. Comment in one sentence.
8. A neutron (mass ≈ proton mass) is confined in a nucleus-sized box, L = 8 fm. Estimate E₁ in MeV. (1 fm = 10⁻¹⁵ m; scale from the proton result in the text.)

## Essay prompts

1. Explain, without equations first and then with them, why confinement forces a minimum energy. Connect standing waves, curvature of ψ, and the uncertainty principle.
2. A manufacturer wants quantum-dot displays emitting deeper blue. Using this topic, state two design changes that shift emission blue and one physical effect that limits how far the simple model can be trusted.
3. The infinite well has no forces inside, yet discrete energies. What, exactly, does the quantising: the walls, the wave nature, or the boundary conditions? Argue with the guitar-string analogy and state where the analogy breaks.

## Solutions

1. E₁ = 0.376 × (1/0.5)² = 1.50 eV. E₂ = 6.0 eV. E₃ = 13.5 eV.
2. E₁ = 0.376/1836 ≈ 2.05 × 10⁻⁴ eV, about 2000 times smaller. Heavy particle, dense ladder.
3. (1 nm/L)² = 1.0/0.376 = 2.66, so 1 nm/L = 1.63 and L = 0.61 nm.
4. E₄ − E₂ = (16 − 4) × 0.376 = 4.51 eV. λ = 1240/4.51 ≈ 275 nm, ultraviolet.
5. Factor (1/3)² = 1/9. E₃ was 9 × 0.376 = 3.38 eV, now 0.376 eV. Note E₃ at 3 nm equals E₁ at 1 nm; the n/L combination is what matters.
6. ψ₂(x) = √(2/2.0) sin(2πx/2.0) = 1.0 sin(πx) with x in nm, amplitude 1.0 nm⁻¹/². Node at x = 1.0 nm, the centre, plus the walls.
7. E₁ = 0.376 × 25 = 9.4 eV. Same order as 13.6 eV: atomic binding is largely the kinetic cost of confining an electron to atomic size, balanced against Coulomb attraction in the real atom.
8. Scale from proton, 10 fm, E₁ = 2.05 MeV: E₁ = 2.05 × (10/8)² ≈ 3.2 MeV. Nuclear level spacings are MeV-scale, as observed.

## Summary

The infinite square well confines a particle between impenetrable walls distance L apart. Boundary conditions ψ = 0 at both walls force standing waves, kL = nπ, giving energies Eₙ = n²h²/(8mL²) and wavefunctions ψₙ = √(2/L) sin(nπx/L) with n − 1 interior nodes. Ground-state energy is nonzero. For electrons E₁ ≈ 0.376 eV × (1 nm/L)². Transitions emit photons hf = ΔE; smaller wells emit bluer light.

**What you can now do:** compute level energies and transition wavelengths for any box, scale between particles and sizes, and estimate when confinement matters against kT.

Forward link: Topic 2 asks where the particle actually is inside the well, turning ψ into probabilities, averages, and uncertainty.
