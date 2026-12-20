# Topic 5 — The Time-Independent Equation and Stationary States

A hydrogen atom in its ground state does not radiate, does not change, and gives the same measurement statistics today and tomorrow. An excited atom radiates and falls to a lower state. The difference is stationarity. Most practical quantum problems — atoms, molecules, crystal electrons, bound states in devices — have potentials that do not depend on time. For those, the Schrödinger equation separates, and the hard part becomes a time-free eigenvalue problem. This topic is the workhorse of the sprint.

## Separation of variables

Assume V = V(x), no explicit time dependence. Seek solutions of product form ψ(x, t) = φ(x) f(t), where φ is the **spatial wavefunction** and f carries all time dependence. Substitute into i(h/(2π)) ∂ψ/∂t = H_op ψ:

i(h/(2π)) φ df/dt = f H_op φ, where H_op now acts only on x. Divide by φf:

$$ i (h/(2π)) (1/f) df/dt = (1/φ) H_op φ $$

Left side depends only on t, right side only on x. Both must equal one constant, call it E. It has units of energy: left side is (h/(2π)) times 1/time. So:

$$ i (h/(2π)) df/dt = E f,    H_op φ = E φ $$

First equation solves immediately: f(t) = e^(−iEt/(h/(2π))), taking f(0) = 1. Second is the **time-independent Schrödinger equation**:

$$ −((h/(2π))²/(2m)) d²φ/dx² + V(x) φ = E φ $$

or rearranged, d²φ/dx² = −(2m/(h/(2π))²)(E − V(x)) φ. This is an eigenvalue equation: H_op φ = Eφ. Only certain E values admit acceptable φ — finite, single-valued, normalizable for bound states. Those E are the allowed energies. Quantization is not an extra rule pasted on. It falls out of boundary conditions on a differential equation, like allowed notes on a guitar string.

In three dimensions: −((h/(2π))²/(2m)) ∇²φ + V φ = Eφ. Hydrogen, molecules, and solids all start here.

## Stationary states

A solution ψ(x, t) = φ(x) e^(−iEt/(h/(2π))) is a **stationary state**. Its probability density |ψ|² = |φ|² is independent of time, because the phase factor has modulus 1. Expectation values of time-independent observables are constant. ⟨x⟩, ⟨p⟩, Δx do not change. The state is not motionless in a classical sense — ⟨p²⟩ is generally non-zero, kinetic energy is real — but all statistics are frozen.

Each stationary state has definite energy E, ΔE = 0. Measuring energy always returns E. That is why atomic spectral lines are sharp: atoms in stationary states have exact energies, and photons carry differences E₂ − E₁ = hf.

General solutions are superpositions of stationary states:

$$ ψ(x, t) = Σ_n c_n φ_n(x) e^(−iE_n t/(h/(2π))) $$

Each component rotates at its own rate. Relative phases change, so |ψ|² generally oscillates at frequencies (E_n − E_m)/(h/(2π)). Those beat frequencies are observable: they are the radiation frequencies. A superposition of ground and excited hydrogen states has oscillating charge distribution and radiates. A pure stationary state does not. The mathematics and the spectroscopy agree.

Coefficients c_n are fixed by initial condition ψ(x, 0): c_n = ∫ φ_n* ψ(x, 0) dx, using orthogonality of eigenfunctions. Probabilities |c_n|² of measuring each E_n are constant in time, because each term only gains phase. Energy distribution is conserved when V is time-independent, as energy conservation demands.

## Bound and unbound spectra

If E is below the potential at infinity, φ must decay far away to be normalizable. Only discrete E work: **bound states**, discrete spectrum. Hydrogen E_n = −13.6 eV/n². Particle in a box, Topic 7. Harmonic oscillator E_n = (n + 1/2)hf₀. If E exceeds the asymptotic potential, φ oscillates to infinity, not normalizable in the strict sense, and E forms a continuum: **unbound** or scattering states. A free electron can have any E ≥ 0. Real scattering states are wave packets built from continuum eigenfunctions.

The ground state, lowest E, deserves respect. Its energy is generally above the potential minimum. Zero-point energy: confinement kinetic energy cannot vanish, Topic 4. Harmonic oscillator ground energy (1/2)hf₀, box ground energy h²/(8mL²), hydrogen −13.6 eV rather than −∞ at the nucleus. Zero-point motion is measurable: liquid helium does not freeze at atmospheric pressure even near absolute zero, partly for this reason.

Nodes count: for one-dimensional bound states ordered by energy, φ_n has n − 1 interior nodes, zeros where φ crosses zero, with n = 1, 2, 3, ... Ground state has no nodes. More nodes mean more curvature, more kinetic energy, higher E. You can often order states by counting wiggles before solving anything.

## Reading the equation as curvature

Rearrange: d²φ/dx² = (2m/(h/(2π))²)(V − E) φ. Where E > V, classically allowed region, right side has opposite sign to φ: φ curves back toward zero, oscillatory. Where E < V, classically forbidden region, φ curves away from zero: exponential growth or decay. Normalizability selects decaying exponential in forbidden regions extending to infinity. In finite forbidden regions, decaying-but-nonzero φ means tunnelling probability, later sprints. Sketching curvature sign is the fastest sanity check on any claimed solution. If your φ oscillates where E < V over a wide region, it is wrong.

Classical turning points, where E = V(x), separate the regions. Near them wavelength stretches and amplitude grows; the particle spends more time there classically, and |φ|² is larger there quantum mechanically for high states. Correspondence again.

> **Misconception:** "Stationary means the particle sits still, so ⟨p²⟩ = 0 and kinetic energy is zero." Wrong. Stationary means statistics are time-independent. A box ground state has ⟨p⟩ = 0 but Δp = π(h/(2π))/L and kinetic energy h²/(8mL²) > 0. Standing wave, not rest. Confusing ⟨p⟩ = 0 with p = 0 repeats the expectation-versus-outcome error of Topic 4.

## Solving eigenvalue problems in practice

Analytic solution is pattern recognition: constant V gives sines, exponentials, or plane waves; quadratic V gives oscillator functions; Coulomb V gives hydrogen functions. Numerical solution is matrix diagonalisation after discretisation, practical project method. Variational and perturbation methods sit between. Choosing method starts with V shape, domain, and required accuracy. One percent energy accuracy for device design may need numerical solution with realistic potentials and effective masses. Order-of-magnitude feasibility needs box estimate in thirty seconds. Matching method to decision is engineering judgement, not mathematical taste.

Eigenvalue solvers return many states. Physical relevance filters them: occupied states, thermally accessible states within few kT, states coupled by applied fields or photons. A silicon device at 300 K, kT = 0.026 eV, ignores levels 2 eV away unless optical excitation supplies energy. Listing eigenvalues without occupation and coupling is incomplete physics. Always ask: populated how, measured how, coupled to what.

## Worked examples

**Example 1 — separation constant check.** Suppose E = 5.0 eV. Time factor e^(−iEt/(h/(2π))) rotates at ω = E/(h/(2π)) ≈ 7.6 × 10¹⁵ rad/s. |ψ|² = |φ|² constant. If instead ψ superposes E₁ = 1 eV and E₂ = 3 eV equally, |ψ|² oscillates at ΔE/(h/(2π)) = 2 eV/(h/(2π)) ≈ 3.0 × 10¹⁵ rad/s, frequency ΔE/h ≈ 4.8 × 10¹⁴ Hz. That is visible light frequency. Check: 2 eV photon, red. Consistent.

**Example 2 — curvature sketch.** Electron with E = 2 eV in region V = 5 eV, width large. V − E = 3 eV > 0, φ exponential with decay constant κ = √(2m(V − E))/(h/(2π)). Compute: 2m × 3 × 1.602 × 10⁻¹⁹ = 8.76 × 10⁻⁴⁹, square root 9.36 × 10⁻²⁵, divide by 1.055 × 10⁻³⁴ gives κ ≈ 8.9 × 10⁹ m⁻¹. Decay length 1/κ ≈ 0.11 nm. Tunnelling through barriers thicker than a few tenths of a nanometre is strongly suppressed at eV scale. That number governs flash-memory oxide thickness and STM sensitivity.

**Example 3 — node ordering.** Three candidate φ sketches in a well: no nodes, one node, two nodes. Energies increase in that order. If measured energies are 1, 4, 9 units, ratios match box E_n ∝ n² with n = 1, 2, 3. Node count plus ratio identifies the system before detailed fitting.

## Calculation exercises

1. Write ψ(x, t) for stationary state φ(x), E = −3.4 eV. State |ψ|² and ⟨E⟩, ΔE.
2. Superposition c₁ = 1/√2, c₂ = 1/√2, E₁ = 0, E₂ = 4.0 eV. Find energy outcomes, probabilities, ⟨E⟩, and oscillation frequency of |ψ|² in Hz.
3. Electron E = 1 eV, region V = 0. Find k = √(2mE)/(h/(2π)) and wavelength 2π/k.
4. Electron E = 1 eV, barrier V = 4 eV. Find κ and decay length.
5. Harmonic oscillator frequency f₀ = 1.0 × 10¹³ Hz. Ground and first excited energies in eV.
6. Hydrogen E₃ = −13.6/9 eV. Photon energy and wavelength for transition E₃ → E₂, E₂ = −3.4 eV. Use hc = 1240 eV·nm.
7. State ψ(x, 0) = (φ₁ + 2φ₂)/√5, orthonormal φ. Find c₁, c₂, probabilities, ⟨E⟩ if E₁ = 1 eV, E₂ = 4 eV.
8. In a region E > V, φ = sin(kx). Relate k to E − V. What changes if V rises closer to E?

## Essay prompts

1. Explain quantization as boundary conditions, using a guitar string analogy and stating where the analogy breaks.
2. Why does a stationary state not radiate while a superposition does? Answer with |ψ|² and beat frequencies, not slogans.
3. Bound versus unbound spectra: what decides discrete versus continuous E, and how does that show up in a semiconductor or atom?

## Solutions

1. ψ = φ(x) e^(−i(−3.4 eV)t/(h/(2π))) = φ(x) e^(+i|E|t/(h/(2π))). |ψ|² = |φ|². ⟨E⟩ = −3.4 eV, ΔE = 0.
2. Outcomes 0 and 4.0 eV, probability 1/2 each, ⟨E⟩ = 2.0 eV. Frequency ΔE/h = 4.0 × 1.602 × 10⁻¹⁹/6.626 × 10⁻³⁴ ≈ 9.7 × 10¹⁴ Hz.
3. k = √(2 × 9.11 × 10⁻³¹ × 1.602 × 10⁻¹⁹)/1.055 × 10⁻³⁴ ≈ 5.1 × 10⁹ m⁻¹. Wavelength ≈ 1.23 nm.
4. V − E = 3 eV, same as Example 2: κ ≈ 8.9 × 10⁹ m⁻¹, decay length ≈ 0.11 nm.
5. hf₀ = 6.626 × 10⁻³⁴ × 10¹³ = 6.626 × 10⁻²¹ J ≈ 0.041 eV. Ground 0.021 eV, first excited 0.062 eV.
6. ΔE = −1.51 + 3.4 = 1.89 eV. Wavelength 1240/1.89 ≈ 656 nm, red Balmer line.
7. c₁ = 1/√5, c₂ = 2/√5. Probabilities 0.20 and 0.80. ⟨E⟩ = 0.20 × 1 + 0.80 × 4 = 3.4 eV.
8. k = √(2m(E − V))/(h/(2π)). As V → E, k → 0, wavelength grows without bound at turning point.

Energy zero choice shifts E and V together, leaves φ, gaps, and physics unchanged. Hydrogen zero at separated proton and electron gives negative bound energies. Box zero at floor gives positive energies. Comparing absolute E across conventions without stating zero creates fake disagreements. Gaps, transition frequencies, and E relative to continuum threshold are invariant content. State zero, threshold, and whether E lies below or above it. That classification, bound or unbound, carries more physics than sign alone.

## Summary

For time-independent V, ψ = φ(x)e^(−iEt/(h/(2π))) and H_op φ = Eφ, the time-independent Schrödinger equation. Acceptable φ exist only for allowed E, discrete for bound states, continuous for unbound. Stationary states have constant |ψ|² and definite energy. Superpositions beat at ΔE/h, matching radiation frequencies. Curvature sign, set by V − E, distinguishes oscillatory from exponential regions. Nodes count upward with energy.

**What you can now do:** separate variables, write stationary states, compute beat frequencies and decay lengths, classify bound versus unbound, and sanity-check φ by curvature and nodes.

Forward link: Topic 6 solves the simplest case, V = 0, building wave packets from plane waves and watching them move and spread.
