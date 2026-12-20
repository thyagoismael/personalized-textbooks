# Topic 5 — Light in the Elevator: Gravitational Redshift

The elevator of Topic 3 contained a hidden prediction about light. Send a light signal from the floor of an accelerating cabin to its ceiling. By the time the light arrives, the ceiling is moving away faster than when the signal was emitted, so the received frequency is Doppler-shifted downward. If gravity and acceleration are locally indistinguishable, then light climbing upward in a gravitational field must likewise lose frequency: it arrives redshifted. Einstein drew this conclusion in 1907, years before general relativity existed. Light that climbs out of a gravitational field pays an energy toll; light that falls in gains energy and blueshifts. This topic derives the effect two ways, measures its tiny terrestrial size, and follows it to stars where it becomes dramatic.

## Derivation from the accelerating cabin

Consider a cabin of height h accelerating upward at g in deep space. A source on the floor emits light of frequency ν_em toward a receiver on the ceiling. The light takes time Δt ≈ h/c to cross. During that time the cabin's speed increases by Δv = gΔt = gh/c. The receiver is therefore receding from the emission event faster by Δv than the source was, and the non-relativistic Doppler formula gives a fractional frequency shift:

$$ Δν/ν = −Δv/c = −gh/c² $$

The minus sign is a redshift: received frequency lower than emitted. By the equivalence principle, the same shift occurs for light climbing height h in a uniform gravitational field g. Note what entered the derivation: only kinematics, the Doppler effect, and equivalence. No theory of gravity was needed — which is why the result is robust: any theory respecting the equivalence principle must predict it.

For non-uniform fields the formula generalises using the gravitational potential Φ (negative near a mass, Φ = −GM/r): light travelling from potential Φ_em to Φ_rec shifts by

$$ Δν/ν = (Φ_em − Φ_rec)/c² $$

Climbing to a higher (less negative) potential gives Δν negative, a redshift, as required. The dimensionless quantity Φ/c² — potential energy per unit mass divided by c² — is the small parameter controlling all weak-field relativistic gravity.

## Derivation from energy conservation

A second argument treats the photon as carrying effective gravitational mass m_eff = E/c² = hν/c² (using h for Planck's constant here, not height). Climbing a height H in field g, it does work m_eff gH against gravity, losing energy ΔE = −(hν/c²)gH. Since E = hν, the fractional loss is ΔE/E = Δν/ν = −gH/c². Same result. The argument is heuristic — photons have no rest mass — but it shows the consistency of E = mc² with equivalence: energy itself must gravitate and be weighed, or perpetual-motion machines could be built by dropping mass, converting it to light, sending the light up, and reconverting. Einstein used exactly such cycle arguments. The deep content: **all** forms of energy couple to gravity equally, a theme Topic 7 formalises.

## How big is it on Earth?

Insert numbers: gh/c² for h = 1 m is 9.8 × 1/9.0 × 10¹⁶ ≈ 1.1 × 10⁻¹⁶. Light climbing one metre on Earth loses one part in 10¹⁶ of its frequency. For visible light at ν ≈ 5 × 10¹⁴ Hz, that is a shift of about 0.05 Hz per metre — hopeless for ordinary spectroscopy, which is why the effect hid until 1960.

That year Pound and Rebka at Harvard measured it over a 22.5 m tower using the Mössbauer effect: gamma rays of 14.4 keV from iron-57 nuclei, whose resonance is so sharp that frequency shifts of parts in 10¹⁵ are detectable. Predicted shift: Δν/ν = −9.8 × 22.5/9.0 × 10¹⁶ = −2.45 × 10⁻¹⁵. They compensated the shift by moving the source toward the absorber at the Doppler-equivalent speed v = c × 2.45 × 10⁻¹⁵ = 7.4 × 10⁻⁷ m/s — under a micrometre per second — and found the resonance restored at the predicted speed, confirming the redshift to about 10 percent, later improved to about 1 percent. It was the first laboratory confirmation of a general-relativistic prediction on Earth.

## Redshift from stars

Where Φ/c² is larger, the shift is larger. At the Sun's surface, GM/(Rc²) = 1.33 × 10²⁰/(6.96 × 10⁸ × 9.0 × 10¹⁶) ≈ 2.1 × 10⁻⁶. Sunlight arriving at Earth is gravitationally redshifted by about 2 parts per million, equivalent to a Doppler recession of c × 2.1 × 10⁻⁶ ≈ 630 m/s. Measuring it requires disentangling solar surface motions of similar size, but it is confirmed.

A white dwarf packs a solar mass into an Earth-sized radius. For Sirius B (mass about 1.0 solar masses, radius about 0.0084 solar radii), Φ/c² is larger than the Sun's by roughly 1.0/0.0084 ≈ 120, giving Δν/ν ≈ 2.5 × 10⁻⁴, equivalent to about 77 km/s. Observed spectral lines from Sirius B show just such a redshift beyond its orbital Doppler motion — a direct weighing of the star's surface potential.

For a neutron star of 1.4 solar masses and 12 km radius, GM/(Rc²) ≈ 0.17: the weak-field formula itself fails and the exact general-relativistic result, z = (1 − 2GM/Rc²)^(−1/2) − 1, gives z ≈ 0.24. Light climbing off a neutron star loses about a fifth of its frequency. At a black hole horizon, 2GM/Rc² = 1 and the redshift is infinite: light emitted at the horizon never climbs out at all. The elevator's gentle Doppler argument, extrapolated, ends at horizons.

Astronomers must handle this effect routinely: spectral lines from a star's surface carry its gravitational redshift on top of Doppler shifts from motion, and disentangling them is part of measuring stellar masses and radii. For compact objects the gravitational term dominates the error budget, turning spectroscopy into a direct probe of GM/R — the compactness — independent of distance. That independence is precious in astronomy, where distances are usually the hardest quantity to pin down.

> **Misconception:** Gravitational redshift happens because the photon slows down climbing out, like a ball thrown upward. The photon's speed is c everywhere, measured by every local observer. What changes is its frequency and wavelength — its energy — not its speed. The ball analogy gets the energy bookkeeping right and the kinematics wrong. A related error: the shift is not a Doppler shift from the source's motion; source and receiver can both be at rest in the field, and the shift persists, because it is really about clock rates, as Topic 6 shows.

## Worked examples

**Example 1 — Pound–Rebka numbers.** Height 22.5 m, g = 9.8 m/s²: Δν/ν = −9.8 × 22.5/(3.00 × 10⁸)² = −220.5/9.0 × 10¹⁶ = −2.45 × 10⁻¹⁵. For the 14.4 keV gamma ray, ΔE = 14400 eV × 2.45 × 10⁻¹⁵ = 3.5 × 10⁻¹¹ eV. Compensating Doppler speed: v = c|Δν/ν| = 7.4 × 10⁻⁷ m/s. The experiment's art was controlling source motion and temperature (thermal Doppler shifts) at this level.

**Example 2 — Signal from a satellite.** A transmitter at 20,200 km altitude (GPS orbit, r = 26,600 km) sends a signal down to Earth's surface. Potential difference: ΔΦ = GM(1/R − 1/r) = 3.99 × 10¹⁴ × (1/6.37 × 10⁶ − 1/2.66 × 10⁷) = 3.99 × 10¹⁴ × (1.570 × 10⁻⁷ − 0.376 × 10⁻⁷) = 3.99 × 10¹⁴ × 1.194 × 10⁻⁷ = 4.76 × 10⁷ m²/s². Fractional blueshift on arrival: ΔΦ/c² = 4.76 × 10⁷/9.0 × 10¹⁶ = 5.3 × 10⁻¹⁰. A 1.575 GHz GPS carrier arrives shifted up by about 0.83 Hz from this effect alone (orbital Doppler is far larger but averages differently). Topic 6 turns this into clock rates.

**Example 3 — Energy cycle.** Drop a 1 kg mass through H = 100 m: it gains kinetic energy mgH = 980 J. Convert all its energy (rest plus kinetic) to light at the bottom, send the light up 100 m, reconvert to mass at the top. If light did not redshift, you would recover more mass-energy at the top than you started with, and repeat for free energy. Redshift removes fraction gH/c² = 9.8 × 100/9.0 × 10¹⁶ = 1.09 × 10⁻¹⁴ of the photon energy: of the total ≈ 9.0 × 10¹⁶ J, the loss is ≈ 980 J — exactly the kinetic energy gained in the drop. The books balance only because light is weighed by gravity.

## Exercises

1. Compute Δν/ν for light climbing from the bottom to the top of a 300 m tower on Earth, and the equivalent Doppler speed.
2. Light falls from a satellite at 400 km altitude to the ground. Estimate the fractional blueshift, approximating g as constant 9.0 m/s² over the path. Then say why the constant-g approximation is only rough.
3. A white dwarf has M = 0.6 solar masses and R = 0.01 solar radii. Using the Sun's surface value 2.1 × 10⁻⁶, estimate its gravitational redshift as a fraction and as an equivalent velocity.
4. In the accelerating cabin derivation, where exactly was the equivalence principle used, and where was special relativity used? Why does the result not depend on the full Einstein field equations?
5. A photon of wavelength 500 nm climbs 10 km in Earth's field (take g = 9.8 m/s²). Find Δν/ν and the change in wavelength Δλ. (Recall Δλ/λ = −Δν/ν.)
6. The exact redshift from radius R of a spherical mass is z = (1 − 2GM/Rc²)^(−1/2) − 1. Expand for small x = GM/Rc² to show z ≈ x, recovering the weak-field formula. Evaluate z exactly and approximately for x = 0.17.

### Solutions

1. Δν/ν = −9.8 × 300/9.0 × 10¹⁶ = −3.3 × 10⁻¹⁴. Equivalent speed v = c × 3.3 × 10⁻¹⁴ = 9.8 × 10⁻⁶ m/s, about 10 μm/s.
2. Δν/ν ≈ +gH/c² = 9.0 × 4.0 × 10⁵/9.0 × 10¹⁶ = 4.0 × 10⁻¹¹ blueshift. Rough because g falls from 9.8 to 8.7 m/s² over the path; the exact answer uses the potential difference GM(1/R − 1/(R+H))/c² ≈ 4.1 × 10⁻¹¹.
3. Scale factor (0.6/0.01) = 60 relative to the Sun: Δν/ν ≈ 60 × 2.1 × 10⁻⁶ = 1.3 × 10⁻⁴, equivalent velocity c × 1.3 × 10⁻⁴ ≈ 38 km/s.
4. Special relativity supplied the Doppler shift in the accelerating cabin. Equivalence licensed transferring the result to a gravitational field. The field equations determine what field a given mass produces; the redshift given the potential difference follows from equivalence alone, so it tests equivalence, not the full dynamics of general relativity.
5. Δν/ν = −9.8 × 10⁴/9.0 × 10¹⁶ = −1.09 × 10⁻¹². Δλ = −λ Δν/ν = 500 nm × 1.09 × 10⁻¹² = 5.4 × 10⁻¹⁰ nm — far below any direct wavelength measurement; frequency-comparison techniques are needed.
6. (1 − 2x)^(−1/2) ≈ 1 + x + (3/2)x² + …, so z ≈ x for small x. For x = 0.17: exact z = (1 − 0.34)^(−1/2) − 1 = (0.66)^(−1/2) − 1 = 1.231 − 1 = 0.231. Weak-field estimate 0.17 underestimates by about 26 percent — higher-order terms matter for neutron stars.

## Essay prompts

1. Derive gravitational redshift from the elevator and from energy conservation. What assumptions does each derivation make, and why is their agreement significant?
2. Pound and Rebka measured a shift of 2.45 parts in 10¹⁵ in a university tower. Explain the experimental strategy (resonance, compensation by motion) and why this counted as a test of the equivalence principle rather than of the full general theory.
