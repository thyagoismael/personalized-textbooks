# Topic 6 — Gravitational Waves: Ripples in Spacetime

Accelerating electric charges radiate electromagnetic waves; accelerating masses radiate gravitational waves, ripples in spacetime geometry that travel at the speed of light and alternately stretch and squeeze distances as they pass. Einstein predicted them in 1916, doubted them, and the effect is so feeble that a century passed before direct detection. Yet the energy carried can be enormous: two merging black holes can radiate several solar masses of energy in a fraction of a second, briefly outshining the electromagnetic universe, while the distortion produced at Earth is smaller than a proton's width. This topic explains what gravitational waves are, how binaries generate them, and how the waveform encodes the masses and spins of the source.

## What a gravitational wave does

A gravitational wave is a travelling distortion of geometry. For a wave passing through a ring of free test masses, distances along one axis grow while distances along the perpendicular axis shrink, then the pattern reverses, oscillating at the wave frequency. The size of the effect is the **strain** h, the fractional change in length:

$$ h = ΔL/L $$

Astrophysical strains at Earth are of order 10⁻²¹ for the strongest detected mergers: across a 4 km interferometer arm, a displacement of about 4 × 10⁻¹⁸ m, a thousandth of a proton's diameter. There are two polarisations, called plus and cross, rotated 45 degrees from each other — a signature of gravity's spin-2 character, in contrast to the 90-degree rotation between electromagnetic polarisations.

Unlike electromagnetic radiation, gravitational waves cannot be produced by a spherically symmetric pulsation (no monopole radiation, because total mass-energy is conserved) nor by a simple oscillating dipole (because momentum conservation forbids the required change). The leading emission is quadrupolar: a changing quadrupole moment, such as two masses orbiting each other, is needed. This is why binaries are the dominant sources and why a perfectly spherical collapsing star emits none.

## Binaries: inspiral, chirp, merger, ringdown

Two compact objects in orbit lose energy to gravitational waves, so the orbit shrinks and the orbital frequency rises. The wave frequency is twice the orbital frequency, because the quadrupole pattern repeats after half an orbit. As the binary tightens, both frequency and amplitude sweep upward — the **chirp** — until the objects merge. After merger, the single distorted remnant settles to a Kerr black hole by emitting damped oscillations, the **ringdown**, whose frequencies and decay times depend only on the final mass and spin (no-hair, Topic 4). The three phases — inspiral, merger, ringdown — form one continuous waveform that numerical relativity can now compute, and matching observed waveforms against banks of templates is how detections are made and parameters measured.

For a circular binary, the rate at which the frequency sweeps upward depends on a single combination of the masses, the **chirp mass**:

$$ M_chirp = (m₁m₂)^(3/5)/(m₁ + m₂)^(1/5) $$

Measuring the frequency and its rate of change during inspiral therefore determines M_chirp precisely, which is how the first detection immediately revealed two black holes of tens of solar masses. The remaining mass ratio and spins are extracted from subtler features of the waveform. The inspiral ends around the ISCO frequency of the total mass; for a 65 M_sun system the gravitational-wave frequency at ISCO is roughly 68 Hz, and the observed signal continued to about 150 Hz through merger, where the simple orbital picture breaks down.

## How much energy, how strong a signal

The power radiated by a circular binary grows steeply as the separation r shrinks, scaling as 1/r⁵. In the final orbits of a black hole merger, the luminosity reaches of order 10⁴⁹ W — for GW150914, a peak around 3.6 × 10⁴⁹ W, exceeding the combined electromagnetic luminosity of all stars in the observable universe, sustained for milliseconds. The total radiated energy was about 3 M_sun c² ≈ 5.4 × 10⁴⁷ J. Yet the strain at Earth was only about 10⁻²¹, because spacetime is stiff: the coupling constant G/c⁴ is tiny, so even astronomical energies produce minuscule distortions at hundreds of megaparsecs. The same stiffness is why gravitational waves pass through matter almost unabsorbed — they carry information out of regions opaque to light, including the merger itself — and why detecting them demands measuring relative length changes of one part in 10²¹.

A useful order-of-magnitude strain estimate for a merger is h ∼ (G/c⁴)(E_kin/D), with E_kin the kinetic energy of the source and D the distance. It captures the essential scalings: heavier, faster systems at smaller distances give larger strain, and the signal falls as 1/D, like light amplitude, so the detectable volume grows as the cube of the sensitivity improvement.

## Sources and frequency bands

Different detectors hear different pitches. Ground-based interferometers (LIGO, Virgo, KAGRA) cover roughly 10 Hz to a few kilohertz, matching stellar-mass black hole and neutron star mergers in their final seconds to minutes. A neutron star binary chirps through this band for about a minute from 30 Hz, while a heavy black hole binary is audible for a fraction of a second. The planned space interferometer LISA, with arms millions of kilometres long, will cover millihertz frequencies: mergers of supermassive black holes, and compact binaries in our galaxy. Pulsar timing arrays, watching the arrival times of radio pulses over decades, are sensitive to nanohertz waves from pairs of supermassive black holes in merging galaxies, and in 2023 several arrays reported evidence for such a background hum. The cosmic microwave background may retain imprints of primordial waves from inflation. Together these open gravitational-wave astronomy across the spectrum, each band probing different masses because the characteristic frequency scales as 1/M.

The field's division of labour is worth stating plainly: ground-based detectors hear stellar-mass mergers, pulsar timing hears supermassive pairs, and a space interferometer will hear the mergers that built today's giant black holes. Mass selects frequency, and frequency selects the instrument.

> **Misconception:** Gravitational waves are a kind of gravity force travelling outward, or sound-like waves in a medium, and a passing wave would noticeably shake objects. In fact the wave is geometry itself oscillating; freely falling test masses keep their coordinates and the proper distances between them change. The shaking is real but fantastically small — 10⁻²¹ fractional — which is why detection took a century. A related error is that the waves must travel slower than light because gravity is "weak": they travel at exactly c in general relativity, a prediction confirmed to one part in 10¹⁵ by the neutron star merger GW170817, whose gamma rays arrived 1.7 s after the waves from 40 Mpc away.

## Worked examples

**Example 1 — Chirp mass of GW150914.** With m₁ = 36 M_sun and m₂ = 29 M_sun, M_chirp = (36 × 29)^(3/5)/(65)^(1/5). Computing: (1044)^0.6 ≈ 64.6 and 65^0.2 ≈ 2.30, so M_chirp ≈ 28 M_sun. This single number, read off the frequency sweep, already proved the source was two black holes: no neutron star system has a chirp mass anywhere near 28 M_sun (a double neutron star has about 1.22 M_sun).

**Example 2 — Time to merger.** The time remaining before merger from gravitational-wave frequency f is τ ≈ (5/256)(GM_chirp/c³)^(−5/3)(πf)^(−8/3). For M_chirp = 28 M_sun at f = 35 Hz, τ ≈ 0.19 s: the famous signal swept from 35 Hz to merger in about a fifth of a second. For a double neutron star with M_chirp = 1.22 M_sun at 30 Hz, the same formula gives about 53 s, which is why neutron star inspirals give early warning while heavy black holes do not.

**Example 3 — Strain and displacement.** GW150914 peaked at h ≈ 10⁻²¹. In a 4 km LIGO arm, ΔL = hL ≈ 10⁻²¹ × 4000 m = 4 × 10⁻¹⁸ m. The two arms change oppositely, so the differential signal is of this order. Measuring it required laser interferometry with sensitivity below the quantum shot noise of the light used, achieved with squeezed light in current detectors — a direct application of quantum optics from earlier sprints.

## Exercises

1. Compute the chirp mass for a binary of 10 M_sun and 10 M_sun, and for 1.4 M_sun with 1.4 M_sun.
2. A binary's gravitational-wave frequency is 100 Hz. What is the orbital frequency and orbital period? If the total mass is 20 M_sun, estimate the separation from Kepler's law, r = (GM/(πf)²)^(1/3).
3. Estimate the displacement produced in a 3 km interferometer arm by a wave of strain 10⁻²².
4. Using τ ∝ M_chirp^(−5/3) f^(−8/3), how long before merger is a M_chirp = 28 M_sun binary when its frequency is 20 Hz, given 0.19 s at 35 Hz?
5. Why can a spherically pulsating star not emit gravitational waves, while two orbiting stars can? Name the multipole order of the leading emission.
6. A merger radiates 3 M_sun c². Compute this energy in joules and compare with the Sun's total electromagnetic output over its 10¹⁰-year life (L_sun ≈ 3.8 × 10²⁶ W).

### Solutions

1. Equal masses: M_chirp = m/2^(1/5) ≈ 0.87m. For 10 + 10 M_sun, M_chirp ≈ 8.7 M_sun. For 1.4 + 1.4 M_sun, M_chirp ≈ 1.22 M_sun.
2. Orbital frequency is half the wave frequency: 50 Hz, period 20 ms. Separation: r = (6.67 × 10⁻¹¹ × 20 × 1.99 × 10³⁰/(π × 100)²)^(1/3) = (2.65 × 10²¹/9.87 × 10⁴)^(1/3) ≈ (2.7 × 10¹⁶)^(1/3) ≈ 3.0 × 10⁵ m, about 300 km — only a few times the total Schwarzschild radius of 59 km, so relativistic corrections matter.
3. ΔL = 10⁻²² × 3000 m = 3 × 10⁻¹⁹ m, roughly a three-thousandth of a proton diameter.
4. τ scales as f^(−8/3): τ(20 Hz) = 0.19 × (35/20)^(8/3) ≈ 0.19 × 4.4 ≈ 0.85 s. Lower-frequency sensitivity buys warning time steeply.
5. Monopole radiation would require the total mass-energy to oscillate, violating conservation; dipole radiation would require the mass dipole (centre of mass) to accelerate without external force, violating momentum conservation. The leading allowed emission is quadrupole radiation, from a time-varying quadrupole moment such as an orbiting pair.
6. E = 3 × 1.99 × 10³⁰ × 9.00 × 10¹⁶ ≈ 5.4 × 10⁴⁷ J. The Sun radiates 3.8 × 10²⁶ W × 3.16 × 10¹⁷ s ≈ 1.2 × 10⁴⁴ J over its life. The merger radiated roughly 4500 times the Sun's lifetime electromagnetic output, in a fraction of a second, almost entirely as gravitational waves.

## Essay prompts

1. Gravitational waves are simultaneously among the most energetic and the hardest-to-detect phenomena in astronomy. Explain this apparent paradox quantitatively, using the stiffness of spacetime and the 1/D falloff of strain.
2. The waveform of a merging binary encodes chirp mass, mass ratio, spins, distance, and final mass and spin. Explain which phase of the signal carries which information, and why the ringdown is a test of the no-hair theorem.
