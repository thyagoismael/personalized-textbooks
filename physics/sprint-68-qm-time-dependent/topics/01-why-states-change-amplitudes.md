# Topic 1 — Why States Change: Amplitudes in a Changing World

A sodium lamp in a worklocal shop glows yellow. Sodium atoms sit mostly in their ground state. Collisions and light lift some electrons to an excited state. Moments later each atom drops back and emits a yellow photon near 589 nm. Nothing in a stationary-state calculation explains the jump itself. Stationary states have fixed energy and unchanging probability density. Real devices — lamps, lasers, solar cells, qubit gates — live on the jumps. This sprint builds the machinery that predicts when jumps happen, how fast, and which ones are forbidden.

## The unperturbed problem you already own

Split the Hamiltonian into two parts. **H₀** is the part you can solve exactly: a hydrogen atom alone, a particle in a box, a harmonic oscillator. Its **eigenstates** ψₙ have definite energies Eₙ, and each evolves in time only by a phase factor exp(−iEₙt/(h/(2π))). A single eigenstate never changes its measurable properties. **H′(t)** is the **perturbation**: the extra, usually smaller, time-dependent influence — an incoming light wave, a switched electric field, a collision. The full Hamiltonian is H = H₀ + H′(t). **Time-dependent perturbation theory** is the method for computing how H′ moves probability between the eigenstates of H₀, assuming H′ is small enough that first-order results are useful.

Write the true state as a superposition of unperturbed states with time-dependent coefficients:

$$ Ψ(t) = Σₙ cₙ(t) ψₙ exp(−iEₙt/(h/(2π))) $$

The **amplitude** cₙ(t) is a complex number. Its squared modulus, |cₙ(t)|², is the probability that an energy measurement at time t finds Eₙ. The phase factors are written explicitly so that cₙ(t) carries only the change caused by H′. If H′ = 0, every cₙ is constant. That is the check the formalism must pass, and it does.

## The coupled equations for the amplitudes

Substituting the expansion into the Schrödinger equation and projecting onto one state ψₘ gives an exact set of coupled equations:

$$ i(h/(2π)) dcₘ/dt = Σₙ cₙ(t) H′ₘₙ(t) exp(iωₘₙt) $$

Here **H′ₘₙ(t)** is the **matrix element** ∫ ψₘ* H′(t) ψₙ d³r, the overlap of states m and n through the perturbation, and **ωₘₙ = (Eₘ − Eₙ)/(h/(2π))** is the **transition angular frequency** (also called the Bohr frequency). Read the equation as bookkeeping. The amplitude of state m changes only through couplings H′ₘₙ to other states n, weighted by how much of state n is currently occupied, cₙ, and by a phase that rotates at the energy-difference frequency.

Three consequences follow immediately. First, if H′ₘₙ = 0, no direct transition m ← n occurs at first order, however strong the field. That single fact generates all selection rules (Topic 6). Second, the rotating phase means contributions add constructively only when H′(t) itself oscillates near ωₘₙ. That is resonance, and it is why a radio receiver picks one station. Third, probability is conserved: Σₙ |cₙ|² = 1 at all times, so probability gained by one state is lost by others. Any approximation that violates this badly has been pushed too far.

## First order: the working approximation

Suppose the system starts in state i at t = 0, so cᵢ(0) = 1 and all other amplitudes vanish. **First-order perturbation theory** assumes cᵢ stays near 1 during the interval of interest and computes the small amplitudes that grow in other states f ≠ i:

$$ c_f(t) ≈ (1/(i(h/(2π)))) ∫_{0}^{t} H′_fi(t′) exp(iω_fi t′) dt′ $$

The **transition probability** is P(i → f) = |c_f(t)|². This one integral is the engine of the whole sprint. Every later result — Fermi's golden rule, Einstein coefficients, Rabi flopping in its weak-field limit — is this integral evaluated for a specific H′(t) and a specific set of final states. Learn to read it: matrix element sets the strength, the exponential sets the resonance condition, the time integral accumulates the effect.

The approximation is honest only while P(i → f) stays much smaller than 1 for every f, and while the total probability leaving i stays small. If the computed probability approaches 1, the assumption cᵢ ≈ 1 has failed and you must solve the coupled equations more completely, as Topic 3 does for a driven two-level system. A probability above 1 is not a bold prediction. It is a diagnostic that the approximation broke.

## Energy, time, and what "small" means

A perturbation is small in a practical sense when its matrix elements are much less than the relevant level spacings, |H′ₘₙ| much smaller than |Eₘ − Eₙ| for non-degenerate levels. Near degeneracy this fails: two nearly equal levels mix strongly under even a weak coupling, which is exactly the physics of molecular bonds and qubit avoided crossings. Smallness is therefore relative, not absolute. A field that barely perturbs a ground state can completely reorganize two near-degenerate excited states.

Time matters as much as strength. A weak perturbation acting for a long time at resonance produces a large transition probability, because the integral accumulates in phase. The same perturbation off resonance produces only small oscillations of probability that never grow. Duration and detuning, not just intensity, decide outcomes. This is why a low-power laser tuned exactly to an atomic line can saturate the transition, while a brighter lamp spread over all frequencies does comparatively little to any one line.

> **Misconception:** The electron physically travels through intermediate energies during a transition, like a lift passing floors. No. The state is a superposition of the two eigenstates with changing weights; an energy measurement finds one energy or the other, never a value in between. What changes continuously is probability, not a classical trajectory.

## A concrete two-level picture

Strip the problem to two levels, lower and upper, and watch the amplitudes as coordinates. The pair (c_lower, c_upper) with |c_lower|² + |c_upper|² = 1 can be drawn as a point on a sphere, the **Bloch sphere**: north pole is certainly lower, south pole certainly upper, equator is equal superposition with a phase deciding longitude. A perturbation rotates the point. A resonant drive rotates it pole to pole; a detuned drive rotates it around a tilted axis and never reaches the far pole. This picture is exact for any two-level system, from an ammonia molecule to a superconducting qubit, and it turns amplitude algebra into geometry you can reason with. When many levels participate, the sphere picture fails and the full amplitude vector returns, but device physics deliberately engineers two-level behaviour by isolating one transition from all others.

The phase of the superposition deserves respect. Two states with identical populations but different relative phase respond differently to the next pulse: one absorbs, the other emits. Population measurements alone cannot distinguish them. Interference experiments — Ramsey fringes, echo sequences — exist to read phase. Whenever a problem asks only for populations, phases may be irrelevant; whenever a second interaction follows the first, phases are the whole game. Keep both in view from the start and later topics will not surprise you.

## Check yourself

Before the exercises, confirm three things in words. Why does cₙ stay constant when H′ = 0? What does H′ₘₙ = 0 forbid, and at what order? When does first-order theory stop being trustworthy? If any answer is vague, reread the section above it. These three answers are the load-bearing ideas of the sprint.

## Worked examples

**Example 1 — Reading a probability.** A calculation gives c_f = 0.10 + 0.20i after a pulse. The transition probability is |c_f|² = 0.10² + 0.20² = 0.050. Five percent of identically prepared systems are found in state f. The phase of c_f does not affect this probability, but it would affect interference if a second path to f existed.

**Example 2 — Bohr frequency of the sodium line.** For λ = 589 nm, the photon energy is E = hc/λ = (6.626×10⁻³⁴ J·s)(3.00×10⁸ m/s)/(589×10⁻⁹ m) ≈ 3.37×10⁻¹⁹ J ≈ 2.11 eV. The angular frequency is ω = E/(h/(2π)) ≈ 3.37×10⁻¹⁹/1.055×10⁻³⁴ ≈ 3.20×10¹⁵ rad/s. A perturbation oscillating near this ω couples the two sodium levels resonantly.

**Example 3 — Is first order allowed?** A perturbation has matrix element 10⁻⁶ eV between levels split by 2.0 eV. The ratio is 5×10⁻⁷, so mixing is tiny and first order is excellent for short times. If instead the levels were split by 10⁻⁶ eV, the same perturbation would mix them completely and first order would fail. Same field, opposite verdict: smallness is relative to level spacing.

## Calculation exercises

1. A state has amplitudes c₁ = 0.6, c₂ = 0.8i, all others zero. Find the probability of each energy and check normalization.
2. Compute the Bohr angular frequency for a transition of energy 1.50 eV. Give also the ordinary frequency and wavelength.
3. Hydrogen's 3 → 2 transition emits 656 nm. Compute the energy difference in eV and in joules.
4. A perturbation matrix element is 2.0×10⁻⁵ eV; level spacing is 0.50 eV. Is first order reasonable? What if spacing is 1.0×10⁻⁵ eV?
5. After a pulse, c_f = 0.30 exp(iπ/3). Find P(i → f). What is the largest |c_f| first-order theory should be trusted to produce, roughly?
6. A system starts in state i. First-order theory gives P = 0.04 to state a and P = 0.01 to state b. Estimate |cᵢ|² remaining, and state the assumption.
7. Two levels differ by 4.14×10⁻¹⁵ eV (a hyperfine-scale splitting). Find the transition frequency in Hz. Which band of the electromagnetic spectrum is this?
8. Show from Σₙ |cₙ|² = 1 that if one state gains probability 0.20, the rest together lose 0.20. Why can first-order theory appear to violate this?

## Essay prompts

1. Explain why stationary states alone cannot describe a lamp emitting light, and what the perturbation adds physically.
2. A colleague says a stronger field always causes more transitions. Use resonance and matrix elements to correct the claim with two counterexamples.
3. Describe what changes continuously during a transition and what does not, addressing the "electron travelling between levels" picture.

## Solutions

1. P₁ = 0.36, P₂ = 0.64; sum = 1.00, normalized.
2. ω = E/(h/(2π)) = (1.50 × 1.602×10⁻¹⁹)/1.055×10⁻³⁴ ≈ 2.28×10¹⁵ rad/s; f = ω/(2π) ≈ 3.63×10¹⁴ Hz; λ = c/f ≈ 826 nm, near infrared.
3. E = hc/λ ≈ 1.89 eV ≈ 3.03×10⁻¹⁹ J.
4. Ratio 4×10⁻⁵: first order excellent. Ratio 2: levels mix strongly; first order invalid.
5. P = 0.090. Trust requires P much less than 1; |c_f| up to roughly 0.3 is already borderline.
6. |cᵢ|² ≈ 1 − 0.05 = 0.95, assuming no other final states and that second-order corrections are small.
7. f = E/h = 4.14×10⁻¹⁵ eV / 4.136×10⁻¹⁵ eV·s ≈ 1.0 Hz, far below the radio band. Real hyperfine splittings near 10⁻⁶ eV give gigahertz frequencies. The lesson: always divide by h in matching units, and sanity-check the band you land in.
8. Conservation is exact for the true amplitudes. First order keeps cᵢ fixed at 1 while growing other amplitudes, so the sum exceeds 1 by the total transition probability — the size of the error you accept.

Essay guidance: (1) Eigenstates have static probability density and definite energy; emission needs H′ coupling to the electromagnetic field or collisions, moving amplitude between levels. (2) Off-resonance strong fields average out; zero matrix element forbids the transition at any strength in first order. (3) Amplitudes and probabilities change continuously; measured energy is always an eigenvalue.

## Summary

Split H into solvable H₀ plus perturbation H′(t). Expand the state in eigenstates of H₀ with amplitudes cₙ(t); |cₙ|² is the probability of energy Eₙ. Amplitudes couple through matrix elements H′ₘₙ and phases rotating at Bohr frequencies. First order assumes the initial state barely depletes and gives c_f as one time integral — the formula the rest of the sprint evaluates.

**What you can now do:** set up any transition problem by identifying H₀, H′, initial state, and matrix elements; compute Bohr frequencies; judge whether first-order theory is trustworthy. Next, Topic 2 evaluates the integral for a constant perturbation and finds the resonance peak hiding inside it.
