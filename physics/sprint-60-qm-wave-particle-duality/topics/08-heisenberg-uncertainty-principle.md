# Topic 8 — The Heisenberg Uncertainty Principle

Try to pin an electron inside a nucleus, a region about 10 fm across, and the required momentum spread implies kinetic energies far beyond anything nuclei contain. That arithmetic, done in the 1920s, helped kill the idea that nuclei contain pre-formed electrons. The **Heisenberg uncertainty principle** is not a statement about clumsy instruments. It is a property of quantum states themselves, following from the Fourier trade-off of Topic 7, and it sets floors that no engineering can go below.

## The principle stated precisely

For any quantum state, the standard deviations of position and momentum outcomes obey:

$$ Δx Δp ≥ h / (4π) $$

where h/(4π) = 5.27 × 10⁻³⁵ J·s. Δx and Δp are spreads over repeated measurements on identically prepared systems, defined as in Topic 5. The inequality is saturated by Gaussian packets. It does not say a single measurement of position is inaccurate, nor that momentum measurement disturbs position, although disturbance relations exist separately. It says no state exists with both spreads arbitrarily small. A state with Δx = 0 would need Δp infinite; a momentum eigenstate, Δp = 0, has Δx infinite, the non-normalisable plane wave of Topic 5.

Derivation sketch: Δx Δk ≥ 1/2 from Fourier, and p = (h/2π) k gives Δp = (h/2π) Δk. Multiply: Δx Δp ≥ h/(4π). The quantum content is p = h/λ; the rest is wave mathematics. Heisenberg's original microscope argument, locating an electron with short-wavelength light that kicks it, is a heuristic illustration, not the foundation. Modern statements separate state spread, this principle, from measurement disturbance, which obeys its own relations and can behave differently in careful experiments.

## Consequences: atoms, zero-point energy, stability

Confine an electron to Δx = 0.10 nm, atomic size. Then Δp ≥ 5.3 × 10⁻²⁵ kg·m/s, Δv ≥ 5.8 × 10⁵ m/s, and the kinetic-energy scale (Δp)²/(2m) is about 0.95 eV, order of atomic binding energies. Squeeze harder and kinetic energy rises as 1/(Δx)², faster than the Coulomb attraction deepens as 1/Δx. The atom finds a minimum total energy at finite size. That balance is why atoms have sizes and do not collapse: uncertainty is a load-bearing part of matter's stability, not a footnote. The same argument with Δx = 10 fm gives Δp ≥ 5.3 × 10⁻²¹ kg·m/s and relativistic energies near 10 MeV and above, excluding resident electrons in nuclei, as the opening example claimed.

A harmonic oscillator, a mass on a spring, a vibrating molecule, a trapped ion, cannot sit at rest at the bottom of its potential: Δx = 0 and Δp = 0 are forbidden jointly. Its ground state retains **zero-point energy** E₀ = (1/2) h f, where f is the oscillator frequency. For a molecular vibration at f = 10¹⁴ Hz, E₀ = 0.21 eV, chemically significant. Liquid helium does not freeze at atmospheric pressure however cold, because zero-point motion defeats solidification. These are demonstrated consequences, measured spectroscopically and thermodynamically.

## Energy and time

A companion relation links energy spread and time:

$$ ΔE Δt ≥ h / (4π) $$

Its precise meaning differs from position-momentum, because time is not an observable in the same way, but the working consequences are clear. An excited atomic state living Δt = 10 ns has energy spread at least ΔE = 5.3 × 10⁻²⁷ J = 3.3 × 10⁻⁸ eV, a spectral linewidth Δf = ΔE/h ≈ 8.0 MHz. Short-lived states are spectrally broad; long-lived clock transitions, lifetimes of seconds, are narrow, which is why atomic clocks use them. Laser linewidth, resonance widths in particle physics, and lifetime measurements all run on this relation. A particle decaying in 10⁻²³ s has a width of tens of MeV, and indeed the shortest-lived resonances are measured by their width, not by a clock.

Use the relation as an order-of-magnitude tool with the stated constant, and say so. Factors of 2π vary with definitions of Δt and ΔE; the physics, short life means broad line, does not.

## What uncertainty does not forbid

It does not forbid precise measurement of position alone, or momentum alone, on a given system. It does not forbid knowing a macroscopic object's position and velocity to any practical precision: for a 1 g mass localised to 1 µm, Δv need only exceed 5 × 10⁻²⁶ m/s. It does not license claims that "everything is uncertain" in daily life, and it does not make engineering tolerances quantum-limited except in specialised devices: gravitational-wave detectors fighting quantum noise in their mirrors, squeezed-light states trading one quadrature's noise against the other's, and quantum-limited amplifiers near absolute zero. LIGO's use of squeezed light, reducing noise in the measured quadrature below the standard limit at the expense of the other, is uncertainty principle as engineering resource. The principle constrains the product; clever states choose where the noise sits.

Nor is uncertainty a hiding place for ignorance-based interpretations to be settled by assertion. Whether spreads reflect intrinsic state structure or deeper variables is interpretation, constrained by Bell-type experiments treated later. The inequality itself, and the statistics it bounds, are demonstrated.

## A worked scale ladder

It helps to see the bound across scales in one pass. Electron in an atom, Δx = 0.1 nm: Δv at least 5.8 × 10⁵ m/s, chemically decisive. Electron in a quantum dot, Δx = 5 nm: Δv at least 1.2 × 10⁴ m/s, energy scale about 0.4 meV, small against thermal energy at room temperature, about 26 meV, which is why dot levels are set by box quantisation rather than uncertainty alone. Cold atom in a trap, Δx = 1 µm, mass 1.4 × 10⁻²⁵ kg: Δv at least 3.8 × 10⁻⁴ m/s, comparable to the speeds laser cooling achieves, so uncertainty is a live design limit in cold-atom physics. Dust grain, mass 10⁻⁹ kg, Δx = 1 µm: Δv at least 5 × 10⁻²⁰ m/s, irrelevant forever. Same inequality, four regimes. The skill is placing your system on the ladder before arguing about it.

> **Misconception:** "Uncertainty means measurement always disturbs the system, so with gentle enough instruments we could know both exactly." Wrong. The bound applies to the state before any measurement: no preparation produces both spreads below the limit, however gentle the later instruments. Disturbance is a separate, additional issue. Gentleness cannot repeal Fourier.

## Worked examples

**Example 1 — electron in an atom.** Δx = 0.050 nm. Δp ≥ 5.27 × 10⁻³⁵/5.0 × 10⁻¹¹ = 1.05 × 10⁻²⁴ kg·m/s. Δv ≥ 1.2 × 10⁶ m/s. Kinetic scale (Δp)²/(2m) = 6.1 × 10⁻¹⁹ J = 3.8 eV. Atomic energies emerge from atomic sizes with no adjustable parameters. Order-of-magnitude physics at its best.

**Example 2 — spectral linewidth.** Excited state lifetime 16 ns, sodium D line territory. Δf ≥ 1/(4π Δt) = 1/(4π × 1.6 × 10⁻⁸) = 5.0 MHz. Natural linewidths of allowed transitions are indeed megahertz-scale, while Doppler broadening in a hot vapour is far larger, near a gigahertz. Cooling atoms removes Doppler width and reveals the natural floor.

**Example 3 — macroscopic check.** A machinist locates a 0.50 kg part to Δx = 1.0 µm and wants its velocity spread bound. Δp ≥ 5.27 × 10⁻³⁵/1.0 × 10⁻⁶ = 5.3 × 10⁻²⁹ kg·m/s, Δv ≥ 1.1 × 10⁻²⁸ m/s. Thermal vibration exceeds this by enormous factors. Quantum uncertainty is not the machinist's problem; temperature and tool wear are.

## Calculation exercises

1. An electron is confined to Δx = 1.0 nm. Find minimum Δp, Δv, and kinetic-energy scale in eV.
2. Repeat exercise 1 for Δx = 0.010 nm and comment on the energy scale.
3. A proton is confined to a nucleus, Δx = 5.0 fm. Find minimum Δp and estimate kinetic energy non-relativistically; state whether that estimate is trustworthy.
4. An excited state lives 100 ns. Find minimum ΔE in eV and Δf in MHz.
5. A clock transition has linewidth 1.0 Hz. Estimate the minimum state lifetime consistent with ΔE Δt ≥ h/(4π).
6. A molecule vibrates at f = 5.0 × 10¹³ Hz. Find zero-point energy in eV.
7. A neutron packet has Δx = 1.0 µm. Find minimum Δv. Compare with its typical beam speed 2200 m/s.
8. Squeezed light reduces one quadrature spread by a factor 3 below the standard value. By what minimum factor must the conjugate spread grow, if the product bound is saturated?

## Essay prompts

1. Explain atomic stability from uncertainty: why does squeezing the electron raise kinetic energy faster than Coulomb attraction lowers potential energy? Include scaling laws.
2. Separate three claims often merged: state-spread uncertainty, measurement disturbance, and practical unpredictability. Give an example where each applies and the others do not.
3. LIGO uses squeezed light. Explain how that respects the uncertainty principle while beating a naive noise limit, and what is traded away.

## Solutions

1. Δp ≥ 5.27 × 10⁻³⁵/1.0 × 10⁻⁹ = 5.3 × 10⁻²⁶ kg·m/s. Δv = 5.8 × 10⁴ m/s. Energy scale = (5.3 × 10⁻²⁶)²/(2 × 9.11 × 10⁻³¹) = 1.5 × 10⁻²¹ J = 0.0095 eV.
2. Δx one hundred times smaller: Δp = 5.3 × 10⁻²⁴ kg·m/s, Δv = 5.8 × 10⁶ m/s, energy scale 95 eV, ten thousand times larger, the 1/(Δx)² law. Sub-atomic confinement is expensive.
3. Δp ≥ 5.27 × 10⁻³⁵/5.0 × 10⁻¹⁵ = 1.05 × 10⁻²⁰ kg·m/s. Non-relativistic energy = (Δp)²/(2 m_p) = 3.3 × 10⁻¹⁴ J = 0.21 MeV. Δv = Δp/m_p = 6.3 × 10⁶ m/s, about 0.02 c, so the non-relativistic estimate is acceptable for a proton. For an electron in the same box it would not be.
4. ΔE ≥ 5.27 × 10⁻³⁵/1.0 × 10⁻⁷ = 5.3 × 10⁻²⁸ J = 3.3 × 10⁻⁹ eV. Δf = ΔE/h = 0.80 MHz.
5. Δt ≥ 1/(4π Δf) = 1/(4π × 1.0) = 0.080 s. Real clock states live far longer; other broadenings then dominate.
6. E₀ = (1/2) h f = 0.5 × 6.626 × 10⁻³⁴ × 5.0 × 10¹³ = 1.66 × 10⁻²⁰ J = 0.10 eV.
7. Δp ≥ 5.27 × 10⁻³⁵/1.0 × 10⁻⁶ = 5.3 × 10⁻²⁹ kg·m/s. Δv = 3.1 × 10⁻² m/s, negligible against 2200 m/s. Neutron beams have well-defined velocity for practical purposes.
8. Product fixed at the bound: if one spread divides by 3, the other must multiply by at least 3. Noise is relocated, not deleted.

## Summary

Δx Δp ≥ h/(4π) and ΔE Δt ≥ h/(4π) bound state spreads, following from Fourier plus p = h/λ. Consequences include atomic size and stability, zero-point energy, natural linewidths, and quantum noise limits that specialised engineering works around by squeezing. Macroscopic uncertainty is negligible; the principle is a scale law, not a universal fog.

**What you can now do:** apply both uncertainty relations, estimate confinement energies and linewidths, argue atomic stability by scaling, and state precisely what the principle does not forbid.

Forward link: the next sprint builds the Schrödinger equation, the dynamical law that evolves ψ in time and turns this sprint's kinematics into predictions for atoms and devices.
