# Topic 7 — Wave Packets: Localising a Particle

A short clap of the hands contains many frequencies; a pure sustained tone contains one frequency but has no definite start time. Sound engineers know this trade-off as time-bandwidth product. A quantum particle faces the spatial version. A single wavelength, perfectly definite momentum, extends over all space. A localised particle, definite position, is built by superposing many wavelengths. That superposition is a **wave packet**, and it is the honest replacement for the classical picture of a particle at a point moving on a trajectory.

## Building a packet

Superpose plane waves with wavenumbers k = 2π/λ clustered around a central k₀, with amplitudes following, for the cleanest case, a Gaussian profile. The result is a packet: an envelope of width Δx, inside which the wave oscillates at about λ₀ = 2π/k₀. Outside the envelope, contributions cancel. The packet is normalisable, unlike a single plane wave, so it can represent a real particle state with |ψ|² giving position probabilities concentrated near the envelope centre.

The widths obey a Fourier trade-off. Narrow in position requires wide spread in wavenumber:

$$ Δx Δk ≥ 1/2 $$

with Δ denoting standard deviations and equality for a Gaussian packet. This is mathematics, true for any wave, sound, light, or matter. Since p = h/λ = (h/2π) k, the same relation becomes the uncertainty principle of Topic 8. Nothing quantum-specific has been added yet except p = h/λ; the trade-off itself is Fourier.

Concrete numbers: an electron packet with Δx = 1.0 nm needs Δk at least 1/(2 Δx) = 5.0 × 10⁸ per metre. Central k for λ = 0.123 nm is 5.1 × 10¹⁰ per metre, so the fractional spread Δk/k is about 1 percent. Momentum is still fairly definite. Squeeze Δx to 0.010 nm and Δk/k reaches 100 percent: momentum is essentially undefined. Localisation is bought with momentum spread, at an exchange rate set by Fourier and h.

## Phase velocity and group velocity

Each component wave has frequency f = E/h. For a free non-relativistic particle E = p²/(2m), so f grows as k²: the packet is **dispersive**, different k components travel at different speeds. Two velocities must be distinguished. **Phase velocity** v_p = f λ = E/p is the speed of a single crest. **Group velocity** v_g = dω/dk, with ω = 2πf, is the speed of the envelope, and it equals the particle velocity:

$$ v_g = dω/dk = p/m = v $$

The envelope, where the probability is, moves as the classical particle would. Phase crests move at v_p = E/p = (1/2) m v²/(m v) = v/2 in the non-relativistic accounting that excludes rest energy. Include rest energy mc² in E and v_p exceeds c. Neither result is a problem: phase velocity carries no energy, no signal, and no probability; the envelope does. Detectors respond to the packet, not to individual crests. Confusing the two velocities is a standard error; the check is always "what carries the probability?"

For light in vacuum, E = pc, v_p = v_g = c, no dispersion, packets hold shape. In glass, dispersion spreads optical pulses, the limiting factor in long fibre links: a short pulse in, a smeared pulse out, bits merging. Matter packets in vacuum disperse unavoidably because E = p²/(2m) is curved. The mathematics is the same; only the dispersion relation changes.

## Packet spreading

Because components have different group velocities, a free packet spreads with time. An electron packet starting at Δx = 1.0 nm has velocity spread at least Δv = Δp/m, with Δp = (h/2π) Δk ≥ h/(4π Δx) = 5.3 × 10⁻²⁶ kg·m/s, so Δv ≥ 58,000 m/s. The packet doubles its width in roughly Δx/Δv = 1.7 × 10⁻¹⁴ s. Free electron packets spread fast. Bound states do not spread, because the potential continuously reshapes them; the hydrogen ground state is stationary, its |ψ|² constant in time. Spreading is a free-particle phenomenon, and in beams it is managed by lenses that refocus the packet, exactly as optics refocuses a diverging beam.

A macroscopic packet never visibly spreads. For a 1 g object localised to Δx = 1 µm, Δv ≥ h/(4π m Δx) = 5 × 10⁻²⁶ m/s. Over the age of the universe the extra spread is negligible. Quantum spreading, like diffraction, is a scale phenomenon: present in the equations always, relevant only when h is not negligible against the action involved.

## Packets and trajectories

A narrow packet in a slowly varying potential follows a trajectory close to the classical one, its centre obeying Newton's laws on average. This is Ehrenfest's theorem, and it is why quantum mechanics contains classical mechanics as a limiting case rather than contradicting it in daily life. The packet picture also disciplines language: "the electron is here, moving at v" is shorthand for "a packet centred here, envelope moving at v, with spreads Δx and Δp." In atomic physics the spreads are the story. In ballistics they are rounding errors. Knowing which regime you are in is the skill.

> **Misconception:** "The wave packet is the electron smeared out, and it physically collapses to a point when detected." The packet is the amplitude distribution for detection outcomes. Detection finds a whole electron at one place, with probability density |ψ|². Whether something physical collapses, or the state merely updates with new information, is interpretation. The spreading of free packets and the statistics of detection are demonstrated; the collapse story is not directly observed.

## Worked examples

**Example 1 — packet widths.** Electron packet, Δx = 0.10 nm, atomic scale. Minimum Δk = 1/(2 × 1.0 × 10⁻¹⁰) = 5.0 × 10⁹ per metre. Δp = (h/2π) Δk = 1.055 × 10⁻³⁴ × 5.0 × 10⁹ = 5.3 × 10⁻²⁵ kg·m/s. Δv = Δp/m = 5.8 × 10⁵ m/s, comparable to atomic electron speeds. An electron confined to an atom cannot have a well-defined velocity. That is not a measurement failure; the state itself has that spread.

**Example 2 — group versus phase.** Electron at v = 1.0 × 10⁶ m/s. λ = 0.73 nm, E = 2.84 eV, f = E/h = 6.9 × 10¹⁴ Hz. Phase velocity fλ = 5.0 × 10⁵ m/s = v/2. Group velocity = v = 1.0 × 10⁶ m/s. A detector downstream registers the packet arriving at the group speed. Timing experiments measure v_g; nobody has timed a phase crest carrying an electron.

**Example 3 — optical comparison.** A light pulse in fibre, centre λ = 1550 nm, spectral width Δλ = 1.0 nm. Coherence length ≈ λ²/Δλ = 2.4 mm. Pulses shorter than this in path terms interfere cleanly; longer path differences wash out. The same λ²/Δλ estimate appeared for electron coherence in Topic 3. One Fourier trade-off, two technologies.

## Calculation exercises

1. A packet has Δx = 10 nm. Find minimum Δk and, for an electron, minimum Δp and Δv.
2. An electron packet has Δp/p = 0.0010 with p corresponding to λ = 0.123 nm. Find Δk/k and minimum Δx.
3. A neutron packet, λ = 0.18 nm, v = 2200 m/s. State its group velocity and compute its phase velocity excluding rest energy.
4. How long does a free electron packet with initial Δx = 10 nm take to spread by roughly its own width? Use Δv from exercise 1.
5. A 70 kg person is localised to Δx = 1.0 mm. Find minimum Δv and the spread added over 80 years.
6. A Gaussian packet saturates Δx Δk = 1/2. If Δx is halved, what happens to Δk and to the minimum kinetic-energy spread scale (Δp)²/(2m) for an electron?
7. Light pulse, λ = 800 nm, duration such that Δx (pulse length in vacuum) = 30 µm. Estimate Δk and Δλ.
8. A packet centre moves at 2.0 × 10⁶ m/s (electron). Its phase crests move at what speed, non-relativistically? A student claims the electron "really" moves at the crest speed. Refute with a detector argument.

## Essay prompts

1. Explain wave-packet spreading to a fibre-optics technician using pulse dispersion as the analogy, then state where the analogy breaks for matter in vacuum.
2. "A particle is a wave packet" — assess this slogan. What does the packet capture correctly, and what about detection does it not explain?
3. Ehrenfest's theorem lets packets follow classical trajectories on average. State the conditions, and give one atomic-scale case where trajectory language fails badly.

## Solutions

1. Δk ≥ 1/(2 × 1.0 × 10⁻⁸) = 5.0 × 10⁷ per metre. Δp = (h/2π) Δk = 5.3 × 10⁻²⁷ kg·m/s. Δv = 5800 m/s.
2. Δk/k = Δp/p = 0.0010. k = 2π/λ = 5.1 × 10¹⁰ per metre, Δk = 5.1 × 10⁷ per metre. Δx ≥ 1/(2 Δk) = 9.8 nm. Sharp momentum, fuzzy position, as expected.
3. Group velocity = particle velocity = 2200 m/s. Phase velocity = v/2 = 1100 m/s in non-relativistic accounting. The packet, and neutron counts, travel at 2200 m/s.
4. Δv ≈ 5800 m/s, Δx = 10 nm, time ≈ 1.0 × 10⁻⁸/5800 = 1.7 × 10⁻¹² s. Still fast; free packets are ephemeral unless refocused or bound.
5. Δp ≥ h/(4π Δx) = 5.3 × 10⁻³² kg·m/s. Δv = 7.5 × 10⁻³⁴ m/s. Over 80 years, 2.5 × 10⁹ s, added spread ≈ 1.9 × 10⁻²⁴ m. Utterly negligible; classical trajectories are safe.
6. Δk doubles. Δp doubles, so (Δp)²/(2m) quadruples. Squeezing position costs energy quadratically, the same 1/L² confinement law as the box in Topic 5.
7. Δk ≥ 1/(2 × 3.0 × 10⁻⁵) = 1.7 × 10⁴ per metre. k = 2π/8.0 × 10⁻⁷ = 7.85 × 10⁶ per metre. Δλ/λ = Δk/k = 0.0021, Δλ ≈ 1.7 nm. Short pulses are spectrally broad, a daily fact in laser engineering.
8. Crests move at v/2 = 1.0 × 10⁶ m/s. Detectors register arrivals timed by the envelope at 2.0 × 10⁶ m/s; time-of-flight measurements of electron beams confirm the group speed. Crest speed carries no charge, mass, or counts.

## Summary

A wave packet superposes wavelengths to localise a particle, with Fourier trade-off Δx Δk ≥ 1/2. The envelope moves at group velocity equal to particle velocity; phase velocity carries nothing detectable. Free packets spread, bound states do not, and macroscopic packets never spread measurably. Trajectory language is packet-centre shorthand, valid when spreads are negligible.

**What you can now do:** build packets conceptually from superposition, convert between Δx, Δk, Δp, Δv, distinguish phase and group velocity, and estimate spreading times.

Forward link: Topic 8 states the uncertainty principle in full, with its consequences for atoms, measurement, and engineering limits.
