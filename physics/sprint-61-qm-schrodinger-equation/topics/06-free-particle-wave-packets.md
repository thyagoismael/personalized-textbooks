# Topic 6 — The Free Particle and Wave Packets

An electron beam in a vacuum tube crosses 10 cm in about a microsecond and hits a small spot. It behaves almost like a classical particle with a trajectory. Yet the same electron diffracts from crystal planes. The reconciliation is the wave packet: many plane waves superposed to localize the particle, moving at the classical velocity, spreading slowly. This topic solves V = 0 exactly and learns what "particle-like" means in wave language.

## Plane waves are building blocks, not states

With V = 0, time-independent equation: d²φ/dx² = −(2mE/(h/(2π))²) φ. Solutions φ = e^(±ikx) with:

$$ E = (h/(2π))² k²/(2m),    p = ±(h/(2π)) k $$

Full solution ψ = A e^(i(kx − ωt)), ω = (h/(2π))k²/(2m). This is a momentum eigenfunction, Δp = 0, and |ψ|² = |A|² constant over all space: Δx infinite. It cannot be normalized. It is an idealization, like a perfect sine wave lasting forever in signal processing. Real signals are packets of finite duration. Real particles are packets of finite extent.

Negative E has no acceptable free solutions except trivial zero: φ would be real exponentials, diverging at one infinity or the other. Free particle spectrum is E ≥ 0 continuum. No bound states without a potential well. Makes sense: nothing holds it.

## Building a packet

Superpose plane waves with amplitudes A(k) peaked near k₀ with spread Δk:

$$ ψ(x, t) = ∫_{−∞}^{∞} A(k) e^(i(kx − ω(k)t)) dk $$

with ω(k) = (h/(2π))k²/(2m). This is a **wave packet**. At t = 0, phases align near x = 0 if A(k) is smooth and real, giving a localized bump of width Δx ~ 1/Δk. Away from centre phases scramble and cancel. Fourier mathematics: narrow in x requires wide in k. Since p = (h/(2π))k, Δx Δp ~ (h/(2π)), the uncertainty principle again, now as Fourier reciprocity. Gaussian packets achieve the minimum ΔxΔp = h/(4π).

The packet centre moves at **group velocity**:

$$ v_g = dω/dk at k₀ = (h/(2π))k₀/m = p₀/m $$

Classical velocity. Individual crests move at **phase velocity** v_p = ω/k = (h/(2π))k/(2m) = v_g/2. Crests slide backward through the packet. Do not confuse the two. Energy and probability travel at v_g. Phase velocity carries no signal here. In optics with other dispersion relations the numbers differ, but the distinction is permanent engineering knowledge: group delay is what pulses experience in fibres and filters.

## Spreading

Different k components have different group velocities, spread Δv = (h/(2π))Δk/m. The packet therefore widens. For a Gaussian with initial Δx₀, free spreading gives:

$$ Δx(t) = Δx₀ √(1 + ((h/(2π))t/(2m(Δx₀)²))²) $$

Check limits: t = 0 gives Δx₀. Large t, Δx grows linearly with t at rate set by Δp/m. Mass in denominator: heavy packets spread slowly. Electron packet Δx₀ = 1.0 nm: characteristic time 2m(Δx₀)²/(h/(2π)) = 2 × 9.11 × 10⁻³¹ × 10⁻¹⁸/1.055 × 10⁻³⁴ ≈ 1.7 × 10⁻¹⁴ s. It doubles width in femtoseconds. Atomic-scale localization is fleeting unless a potential holds it, which is why bound states need wells. A proton packet same width: 1836 times slower. A dust grain, m = 10⁻⁹ kg, Δx₀ = 1 μm: time scale near 2 × 10⁻⁹ × 10⁻¹²/10⁻³⁴ = 2 × 10¹³ s, hundreds of thousands of years. Macroscopic packets do not spread. Classical trajectories are safe.

Spreading is not dissipation. Total probability conserved, ⟨p⟩ constant, ⟨E⟩ constant. The packet flattens and widens, peak |ψ|² falls. Reverse time and it would refocus; the equation is reversible. Practical irreversibility comes from interactions with environments, decoherence, later material.

## Expectation values for packets

For free packet: ⟨p⟩ constant, d⟨x⟩/dt = ⟨p⟩/m, so centre moves uniformly, Ehrenfest with V = 0. ⟨E⟩ = ⟨p²⟩/(2m) = (⟨p⟩² + (Δp)²)/(2m). Spread contributes kinetic energy. A packet at rest on average, ⟨p⟩ = 0, still has ⟨E⟩ = (Δp)²/(2m) > 0. Again: average zero is not value zero.

In a crystal, electron packets move with effective mass m* replacing m, set by band curvature. Silicon conduction electrons m* ≈ 0.26m to 1.08m depending direction. Device speeds, mobility, and transistor currents descend from packet dynamics in periodic V. The free packet is the template; the crystal modifies parameters.

> **Misconception:** "Phase velocity v/2 means the electron really moves at half its classical speed." Wrong. Detectors register packet arrival, group velocity p/m. Crests are phase features, not particles. Time-of-flight measurements of electron beams confirm v = p/m, not v/2. Always ask which velocity a measurement actually registers.

## Packets in beams and instruments

Electron microscopes accelerate electrons to 100–300 keV, wavelength 3.7–2.0 pm, far below atomic spacing, enabling sub-angstrom imaging with lenses correcting aberrations. Those electrons are relativistic enough that Schrödinger equation needs correction, yet packet ideas survive: coherence length, energy spread ΔE, and angular spread limit resolution. Energy spread 0.3 eV at 200 keV gives longitudinal coherence and chromatic blur. Instrument specifications are packet specifications in disguise.

Neutron and atom interferometers use slow packets, velocities metres to hundreds of metres per second, wavelengths nanometres to tenths of nanometres, to measure gravity, rotation, and fundamental constants. Packet spreading and phase accumulation along paths are signal, not nuisance. Same equations, opposite design goal from microscopy: there localisation and small wavelength, here controlled delocalisation and phase sensitivity. Recognising which packet property a device exploits tells you which approximation will fail first.

## Worked examples

**Example 1 — electron beam packet.** Electron accelerated through 100 V: E = 100 eV, p = √(2mE) = √(2 × 9.11 × 10⁻³¹ × 1.602 × 10⁻¹⁷) ≈ 5.4 × 10⁻²⁴ kg·m/s. v = p/m ≈ 5.9 × 10⁶ m/s. k = p/(h/(2π)) ≈ 5.1 × 10¹⁰ m⁻¹, wavelength 2π/k ≈ 0.123 nm. Check de Broglie: λ = h/p = 6.626 × 10⁻³⁴/5.4 × 10⁻²⁴ ≈ 0.123 nm. Matches. Crystal plane spacings are this size, hence diffraction.

**Example 2 — packet width from Δk.** Packet built from k spread Δk = 1.0 × 10⁹ m⁻¹ around k₀ above. Δx ~ 1/Δk = 1.0 nm, order of magnitude. Δp = (h/(2π))Δk ≈ 1.06 × 10⁻²⁵ kg·m/s, about 2 percent of p₀. Velocity spread Δv ≈ 1.2 × 10⁵ m/s. Crossing 10 cm at 5.9 × 10⁶ m/s takes 17 ns; spread grows by Δv × t ≈ 2.0 mm. Beam spot growth from quantum spread alone. Real beams have thermal and lens aberrations larger, but this floor exists.

**Example 3 — spreading time.** Electron packet Δx₀ = 10 nm. Time scale τ = 2m(Δx₀)²/(h/(2π)) ≈ 1.7 × 10⁻¹² s. After 1 ns free flight, Δx ≈ Δx₀ × t/τ ≈ 10 nm × 590 ≈ 5.9 μm. Check with Δp: minimum Δp = h/(4πΔx₀) ≈ 5.3 × 10⁻²⁷, Δv ≈ 5.8 × 10³ m/s, times 1 ns gives 5.8 μm. Two methods agree.

## Calculation exercises

1. Free electron E = 10 eV. Find p, v, k, λ.
2. Proton E = 10 eV. Find λ and compare with electron at same E. Explain mass dependence.
3. Packet Δx₀ = 0.10 nm, electron. Find minimum Δp, Δv, spreading time scale τ = 2m(Δx₀)²/(h/(2π)).
4. Same Δx₀ for proton. Compare τ.
5. Plane wave k = 2.0 × 10¹⁰ m⁻¹ electron. Phase and group velocities.
6. Packet ⟨p⟩ = 0, Δp = 1.0 × 10⁻²⁴ kg·m/s, electron. Find ⟨E⟩ in eV.
7. Neutron thermal E = 0.025 eV, mass 1.67 × 10⁻²⁷ kg. Wavelength? Compare atomic spacing 0.2 nm.
8. Packet centre moves 1.0 m at v_g = 1.0 × 10⁶ m/s, Δv = 1.0 × 10⁴ m/s. Added spread on arrival?

## Essay prompts

1. Why is a single plane wave not a physical particle state, and why do physicists use it constantly anyway?
2. Phase versus group velocity: give the free-particle values, state what a detector measures, and name one engineering context where confusing them costs money.
3. Packet spreading is reversible in principle but never observed to reverse for macroscopic objects. Reconcile, mentioning mass scaling and environment.

## Solutions

1. p = √(2m × 10 × 1.602 × 10⁻¹⁹) ≈ 1.71 × 10⁻²⁴ kg·m/s. v ≈ 1.88 × 10⁶ m/s. k ≈ 1.62 × 10¹⁰ m⁻¹. λ ≈ 0.39 nm.
2. λ = h/√(2mE), larger mass gives smaller λ by √(m_p/m_e) ≈ 43. λ ≈ 0.0090 nm. Same energy, heavier means more momentum, shorter wavelength.
3. Δp ≥ h/(4π × 10⁻¹⁰) ≈ 5.3 × 10⁻²⁵ kg·m/s. Δv ≈ 5.8 × 10⁵ m/s. τ ≈ 2 × 9.11 × 10⁻³¹ × 10⁻²⁰/1.055 × 10⁻³⁴ ≈ 1.7 × 10⁻¹⁶ s.
4. τ scales with m: 1836 times larger, ≈ 3.2 × 10⁻¹³ s. Still fast at atomic width.
5. v_g = (h/(2π))k/m ≈ 2.3 × 10⁶ m/s. v_p = v_g/2 ≈ 1.16 × 10⁶ m/s.
6. ⟨E⟩ = (Δp)²/(2m) = 10⁻⁴⁸/(1.82 × 10⁻³⁰) ≈ 5.5 × 10⁻¹⁹ J ≈ 3.4 eV.
7. p = √(2 × 1.67 × 10⁻²⁷ × 0.025 × 1.602 × 10⁻¹⁹) ≈ 3.66 × 10⁻²⁴. λ = h/p ≈ 0.18 nm. Comparable to atomic spacing, hence neutron diffraction works.
8. Time 1.0 μs. Added spread Δv × t = 1.0 cm.

Coherence length connects packet width to interference visibility. Path differences well below coherence length interfere strongly. Path differences well above it wash out fringes because packet components no longer overlap with stable phase. Lasers have long coherence, metres to kilometres in stabilised systems. Thermal light coherence is micrometres. Electron beams sit between, set by energy spread. Interferometer design starts by matching path difference to coherence, a packet-width budget. Formula Δx ~ 1/Δk is therefore an instrument specification, not only theory.

## Summary

Free solutions are plane waves E = (h/(2π))²k²/(2m), p = (h/(2π))k, non-normalizable idealizations with Δp = 0, Δx infinite. Physical states are packets superposing k near k₀, width Δx ~ 1/Δk, centre moving at group velocity p₀/m, crests at half that. Packets spread at rate Δp/m, fast for electrons at nanometre width, negligible macroscopically. ⟨E⟩ includes spread energy (Δp)²/(2m).

**What you can now do:** compute de Broglie wavelengths, build packet estimates from Δk, separate phase and group velocity, and estimate spreading times across mass scales.

Forward link: Topic 7 confines the particle between infinite walls, where boundary conditions quantize energy exactly and every earlier concept becomes calculable.
