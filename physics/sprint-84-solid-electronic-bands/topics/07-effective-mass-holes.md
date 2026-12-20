# Topic 7 — Effective Mass, Holes, and Semiclassical Dynamics

An electron in a crystal is pushed by external fields, but it also feels the periodic potential of the lattice, which is enormous on atomic scales. Remarkably, the combined effect can be summarised by Newton's second law with a renormalised mass: the **effective mass** m*, extracted from the curvature of the band. Near the top of a band the curvature is negative, the effective mass is negative, and it becomes cleaner to describe the empty states as **holes**: positively charged carriers with positive mass. These two ideas — effective mass and holes — are the working language of semiconductor devices and of metal dynamics in magnetic fields.

## Semiclassical equations of motion

Build a wavepacket from Bloch states near a centre wavevector **k** in one band. If external fields vary slowly over many unit cells, the packet moves with the group velocity and its centre **k** evolves according to

$$ v = (1/ħ) ∇_k E(k), \quad ħ dk/dt = F_ext $$

where **F**_ext is the external force, for example −e(**E** + **v** × **B**) with e the positive elementary charge. The lattice forces are already built into E(**k**); only external forces appear explicitly. This is the **semiclassical model**. It is valid when fields are weak enough not to cause transitions between bands (no Zener tunnelling) and when the packet is large compared with a unit cell yet small compared with field variations. Within those limits it is quantitatively powerful: cyclotron orbits, Hall effect, magnetoresistance, and Bloch oscillations all follow from it.

Differentiate the velocity: dv/dt = (1/ħ) Σ_j (∂²E/∂k_i∂k_j)(dk_j/dt). In one dimension this gives acceleration a = (1/ħ²)(d²E/dk²)F, so comparing with a = F/m* defines

$$ 1/m* = (1/ħ²) d²E/dk² $$

In three dimensions the inverse effective mass is a tensor, (1/m*)_ij = (1/ħ²)∂²E/∂k_i∂k_j, because curvature differs along different directions. Silicon's conduction band minima are ellipsoids with longitudinal mass about 0.98m along the valley axis and transverse mass about 0.19m perpendicular to it. Gallium arsenide has a single spherical minimum with m* ≈ 0.067m, one reason its electron mobility is high. A band with E = E₀ + 2.0 eV·Å² × k² (k in Å⁻¹) has m*/m = 3.81/2.0 ≈ 1.9, since the free-electron parabola is 3.81 eV·Å² × k².

## Negative mass and the hole picture

Near a band maximum, d²E/dk² is negative: the electron accelerates opposite to the applied force, because Bragg reflection dominates — pushing k toward the zone boundary slows the wavepacket down. Rather than track a nearly full band of negative-mass electrons, describe the few empty states. A **hole** is defined with wavevector opposite to the missing electron's, energy measured downward from the band top, charge +e, and positive effective mass m*_h = −m*_electron at the band top. The current of a nearly full band equals the current of the holes alone; the filled background contributes nothing, as shown in Topic 6. Holes obey the semiclassical equations with charge +e, drift with the electric field, and give positive Hall coefficients. In p-type silicon, hole masses are around 0.49m for heavy holes and 0.16m for light holes, two valence bands with different curvatures meeting at the zone centre.

## Mobility, conductivity, and cyclotron resonance

With scattering time τ, the drift velocity under a field is v_d = eτ**E**/m* in magnitude, defining **mobility** μ = eτ/m* and conductivity σ = neμ = ne²τ/m*. Light effective mass and long scattering time give high mobility. Room-temperature electron mobilities: silicon about 0.135 m²/V·s, GaAs about 0.85 m²/V·s, and high-purity GaAs heterostructures at low temperature exceed 100 m²/V·s. Copper's mobility, from Topic 1, is only about 0.0044 m²/V·s (44 cm²/V·s), but its carrier density is so large that its conductivity dwarfs any semiconductor's. Conductivity is density times mobility; metals win on density, semiconductors are engineered through both.

In a magnetic field, the semiclassical equations give circular motion in k-space and real space at the **cyclotron frequency**

$$ ω_c = eB/m*, \quad f_c = eB/(2πm*) $$

For m* = m and B = 1 T, f_c ≈ 28 GHz. For GaAs electrons, m* = 0.067m, f_c ≈ 418 GHz at 1 T, and ħω_c ≈ 1.73 meV. Cyclotron resonance — absorption of radiation at ω_c — measures effective masses directly and historically confirmed band theory's predictions in silicon and germanium, including the ellipsoidal constant-energy surfaces, by rotating the field and watching the resonance split into branches for differently oriented valleys. The condition to observe it, ω_cτ much greater than 1, requires pure samples and often low temperature, the same conditions as quantum oscillations.

## Bloch oscillations and their limits

A steady field drives k uniformly across the zone, ħdk/dt = −eE. The velocity rises, falls to zero at the zone boundary, then reverses as k wraps around: **Bloch oscillations** at frequency f_B = eEa/h. For a = 0.30 nm and E = 10⁶ V/m, f_B ≈ 7.2 × 10¹⁰ Hz, period about 14 ps, but scattering (τ ≈ 10⁻¹³ s) interrupts bulk crystals long before one period. In superlattices of period 10 nm, f_B at E = 10⁵ V/m is about 2.4 × 10¹¹ Hz and oscillations are observed; the same physics gives negative differential resistance in superlattice devices.

## Where the semiclassical picture fails

Three failures bound the model. Strong electric fields cause **Zener tunnelling** across small gaps: the electron tunnels from valence to conduction band, and the single-band assumption collapses; this is the breakdown mechanism of narrow-gap junctions. Strong magnetic fields quantise orbits into Landau levels, replacing continuous k-space motion with discrete levels spaced ħω_c; when ħω_c exceeds k_BT and the level broadening, quantum Hall physics appears in two-dimensional systems. And when bands are nearly degenerate, as in spin-orbit coupled or topological materials, the wavepacket acquires extra velocity terms from Berry curvature, giving anomalous Hall effects. The semiclassical model with Berry-phase corrections remains the framework; the corrections are now a research frontier rather than a footnote.

> **Misconception:** Effective mass means the electron's actual mass changes inside the crystal, perhaps because it drags ions along. The electron mass is unchanged; m* encodes how the lattice potential makes a wavepacket accelerate. It can be smaller than m, larger, anisotropic, or negative, none of which a true inertial mass can be. A related error is to treat holes as protons or as missing atoms. A hole is an empty electronic state in a nearly full band, with charge +e relative to the neutral filled band; no nucleus moves when a hole drifts.

## Worked examples

**Example 1 — Mass from curvature.** Near a conduction band minimum, E(k) = E_c + 5.0 eV·Å² × k². Comparing with ħ²k²/2m* = 3.81 (m/m*) eV·Å² × k² gives m/m* = 5.0/3.81, so m* ≈ 0.76m. If instead the coefficient were 30 eV·Å², m* ≈ 0.13m: steep curvature, light carrier.

**Example 2 — Mobility and scattering time.** GaAs electrons have μ = 0.85 m²/V·s and m* = 0.067m. The scattering time is τ = μm*/e = 0.85 × 0.067 × 9.11 × 10⁻³¹/1.602 × 10⁻¹⁹ ≈ 3.2 × 10⁻¹³ s. At a thermal speed of order √(3k_BT/m*) ≈ 4.5 × 10⁵ m/s at 300 K, the mean free path is about 150 nm. In silicon, μ = 0.135 m²/V·s and conductivity mass about 0.26m give τ ≈ 2.0 × 10⁻¹³ s.

**Example 3 — Hall sign and density.** A semiconductor sample shows Hall coefficient R_H = +6.24 × 10⁻⁴ m³/C. The positive sign indicates hole conduction. With R_H = 1/(pe) for a single hole band, p = 1/(6.24 × 10⁻⁴ × 1.602 × 10⁻¹⁹) ≈ 1.0 × 10²² m⁻³ = 10¹⁶ cm⁻³, a typical p-type doping level. The same magnitude with negative sign would indicate electrons at the same density.

## Exercises

1. A band near its minimum is E = E_c + ħ²k²/(2 × 0.20m). Compute the group velocity at k = 1.0 × 10⁹ m⁻¹ and the energy above E_c in meV.
2. In a tight-binding band E = E_s − 2t cos(ka), find m* at k = 0 and at k = π/a, including signs. Where does m* diverge, and what is the velocity there?
3. Compute the cyclotron frequency at B = 0.50 T for carriers with m* = 0.19m and m* = 0.98m (silicon transverse and longitudinal). Why does rotating B in a cyclotron resonance experiment reveal valley shape?
4. An electron in a superlattice of period 8.0 nm experiences E = 2.0 × 10⁵ V/m. Compute the Bloch frequency and period. What scattering time is needed to see at least one full oscillation?
5. A p-type sample has p = 5.0 × 10²¹ m⁻³ and hole mobility 0.045 m²/V·s. Compute conductivity and resistivity. Compare with copper's 5.96 × 10⁷ S/m.
6. Explain, using the semiclassical equations, why a completely filled band carries no current even in an applied field, and why the hole description gives the same current as summing over all electrons in a nearly full band.

### Solutions

1. v = ħk/m* = 1.055 × 10⁻³⁴ × 10⁹/(0.20 × 9.11 × 10⁻³¹) ≈ 5.8 × 10⁵ m/s. Energy = (1/2)m*v² = 0.5 × 0.20 × 9.11 × 10⁻³¹ × (5.8 × 10⁵)² ≈ 3.06 × 10⁻²⁰ J ≈ 191 meV. Equivalently E = 3.81 × (0.10)²/0.20 eV with k = 0.10 Å⁻¹, giving 0.19 eV.
2. d²E/dk² = 2ta²cos(ka). At k = 0: 1/m* = 2ta²/ħ², so m* = ħ²/(2ta²), positive. At k = π/a: cos = −1, so m* = −ħ²/(2ta²), negative, corresponding to holes of mass ħ²/(2ta²). m* diverges where cos(ka) = 0, at ka = π/2, the inflection point; there the velocity v = (2ta/ħ)sin(ka) is maximal and the acceleration under a force is instantaneously zero.
3. f_c = eB/(2πm*). For m* = 0.19m: f ≈ 28 GHz × 0.50/0.19 ≈ 74 GHz. For m* = 0.98m: f ≈ 28 × 0.50/0.98 ≈ 14 GHz. Valleys oriented differently to B present different combinations of longitudinal and transverse mass, so resonances split into branches whose angular dependence maps the ellipsoid axes.
4. f_B = eEa/h = 1.602 × 10⁻¹⁹ × 2.0 × 10⁵ × 8.0 × 10⁻⁹/6.626 × 10⁻³⁴ ≈ 3.9 × 10¹¹ Hz. Period ≈ 2.6 ps. Scattering time must exceed roughly the period, τ of at least about 3 ps, far longer than room-temperature bulk values near 0.1–0.3 ps, hence the need for superlattices and often low temperature.
5. σ = peμ = 5.0 × 10²¹ × 1.602 × 10⁻¹⁹ × 0.045 ≈ 36 S/m. Resistivity ≈ 0.028 Ω·m. Copper conducts about 1.7 × 10⁶ times better, almost entirely because its carrier density is about 10⁷ times larger, partly offset by lower mobility.
6. In a filled band, states **k** and −**k** are both occupied with opposite velocities, so total current vanishes. A field shifts all k uniformly, but the set of occupied states is unchanged modulo reciprocal lattice vectors — states leaving one side of the zone re-enter the other — so the current remains zero. For a nearly full band, total current equals the filled-band current (zero) minus the current the missing electrons would have carried; defining hole charge and velocity appropriately turns that subtraction into a positive-charge carrier current.

## Essay prompts

1. Effective mass can be negative, anisotropic, and much smaller than the free electron mass. Explain what m* actually measures, how it is extracted from E(k), and how cyclotron resonance measures it experimentally.
2. Holes are described as quasiparticles. Argue for and against calling them real, using their charge, mass, mobility, recombination, and the filled-band current argument.
