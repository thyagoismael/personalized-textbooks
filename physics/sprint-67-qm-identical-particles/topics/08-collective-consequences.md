# Topic 8 — Collective Consequences: Fermi Seas, Condensates, and Stars

Cool helium-4 below 2.17 K and it flows through capillaries with no viscosity, climbs walls, and conducts heat better than copper. Cool a metal's electrons and they refuse to freeze into rest, keeping Fermi velocities near 10^6 m/s at absolute zero. Compress a dead star and electron degeneracy pressure holds it up for billions of years. These are not separate curiosities. They are exchange symmetry at large N, the same sign choice from Topic 2 acting on 10^23 particles at once.

## The Fermi sea in bulk matter

Topic 4 filled states in a box and found copper's Fermi energy, 7.0 eV, Fermi temperature 81,000 K. Consequences follow by counting. Only electrons within about k_B T of E_F can absorb thermal energy, because deeper electrons have no empty states nearby to move into. Fraction active at 300 K: roughly T/T_F = 300/81,000 = 0.0037, under half a percent. Electronic heat capacity is therefore tiny, about 100 times smaller than classical equipartition predicts. Classical physics failed this measurement badly in the 1900s. Fermi-Dirac statistics fixed it. When a model fails by a factor of 100 and a statistics sign fixes it, the sign is real.

Electrical conduction uses the same surface electrons. An applied field shifts the Fermi sea slightly in momentum. Deep electrons remain blocked. Surface electrons carry current. Metals conduct well not because all electrons move, but because the sea's surface is sharp and mobile. Semiconductors engineer the filling: a filled valence band cannot conduct, because every state is occupied and exclusion blocks net motion. Promote a few electrons across a band gap, 1.12 eV in silicon, into an empty conduction band, and those few carry current, controllable by doping at parts-per-million levels. Every transistor is exclusion management. The appendix develops the engineering numbers.

Degeneracy pressure, P = (2/5)n_e E_F for a non-relativistic electron gas, supports white dwarfs. A typical white dwarf packs about 0.6 solar masses, 1.2 × 10^30 kg, into Earth-sized volume, radius near 6,000 km. Mean density is then about 10^9 kg/m^3, a tonne per cubic centimetre. Electron density is near 3 × 10^35 m^-3. Fermi energy scales as n_e^(2/3): relative to copper, density ratio 3 × 10^35/8.5 × 10^28 = 3.5 × 10^6, raised to 2/3 gives about 2.3 × 10^4. So E_F ≈ 7.0 × 2.3 × 10^4 eV ≈ 160 keV, approaching the electron rest energy 511 keV. Relativistic corrections matter. As density rises and electrons turn relativistic, pressure softens from P ∝ n^(5/3) toward P ∝ n^(4/3). Gravity, which strengthens with mass, eventually wins. The balance fails at the Chandrasekhar mass, 1.4 solar masses. Above it, collapse continues to a neutron star, supported by neutron degeneracy pressure and nuclear forces, radius near 12 km, or to a black hole. A star's fate is decided by an exchange sign.

## Boson condensation

Bosons do the opposite of filling upward. Below a critical temperature, a macroscopic fraction occupies the single lowest state. This is **Bose-Einstein condensation**. For an ideal gas of N bosons in volume V, critical temperature is:

$$ T_c = (2π [h/(2π)]^2/(m k_B)) (n/2.612)^(2/3) $$

where n = N/V is density and 2.612 is a numerical constant from the Bose integral. For rubidium-87 atoms at density 10^20 m^-3, T_c is near 400 nK, matching laboratory condensates first made in 1995. The condensate fraction below T_c grows as 1 − (T/T_c)^(3/2). At T = T_c/2, fraction = 1 − (0.5)^(3/2) = 1 − 0.354 = 0.646. Nearly two thirds of atoms share one quantum state. Interference between two condensates shows fringes, proving macroscopic phase coherence. Matter waves, engineered.

Liquid helium-4 is the strongly interacting version. Below the lambda point, 2.17 K, a superfluid component appears with zero viscosity. Flow through fine capillaries persists without pressure head. Quantised vortices circulate in units of h/m, where m is the helium-4 atom mass: circulation quantum = 6.626 × 10^-34/6.64 × 10^-27 ≈ 1.0 × 10^-7 m^2/s. Rotating superfluid helium forms a lattice of such vortices, photographed and counted. The quantisation unit is a direct measurement of h/m. Statistics, made mechanical.

Superconductors are boson condensation of Cooper pairs. Electrons near the Fermi surface pair through lattice vibrations, binding energy of order 10^-3 eV, forming spin-0 bosons that condense. Result: zero resistance below a critical temperature, 9.2 K for niobium, 92 K for the ceramic YBCO, and expulsion of magnetic fields, the Meissner effect. MRI magnets, maglev trains, and particle accelerators run on condensed electron pairs. Fermions, paired into bosons, change their collective behaviour completely. Classification by composite fermion count, Topic 3, is not bookkeeping. It is technology selection.

Lasers complete the pattern with photons. Stimulated emission, factor (N + 1), drives photons into one mode. A modest laser diode emits milliwatts with perhaps 10^10 photons in the lasing mode. Coherence length can reach metres or more, against micrometres for an LED. Same particles, different occupation, different device. Statistics is a design variable.

## Identical-particle scattering

Exchange also appears when identical particles collide. In scattering of two identical spin-0 bosons, the amplitude for scattering at angle θ and at π − θ interfere, because the detector cannot tell which outgoing particle is which. At θ = 90 degrees, the cross-section is twice the distinguishable-particle value for bosons and zero for spin-polarised fermions in the same state, in the idealised case. Measurements on helium atom scattering and nuclear scattering confirmed this decades ago. It is the bunching and avoidance of Topic 2, measured with detectors instead of bound states. If a future instrument claimed to label electrons, this interference would vanish. It does not.

The through-line of this sprint is now visible. One postulate, wavefunction symmetry fixed by spin, yields exclusion, shell structure, exchange splitting, screening systematics, Fermi seas, degeneracy pressure, condensation, superfluidity, superconductivity, and laser coherence. Few postulates in physics pay rent in so many places. When you meet a new material or device, ask first: what are the particles, what is their spin, and how are their states filled? That question, answered with numbers, usually decides the behaviour before detailed modelling begins.

> **Misconception:** "Quantum statistics matters only at low temperature in exotic laboratories." Wrong. Electrons in a copper wire at 300 K in an equatorial town are a degenerate Fermi system because T_F is 81,000 K. The periodic table, solidity, semiconductor devices, and laser pointers are room-temperature statistics. Low temperature is needed only when the relevant energy scale is small, as in helium superfluidity.

## Worked examples

**Example 1 — active electron fraction.** Copper, T_F = 81,000 K, at T = 300 K. Estimate the fraction of electrons thermally active and the electronic heat capacity per mole, order of magnitude. Fraction ≈ T/T_F = 0.0037. Classical value would be (3/2)R ≈ 12.5 J/(mol·K) for one mole of electrons. Quantum estimate: order (π^2/2)R(T/T_F) = 4.93 × 8.31 × 0.0037 ≈ 0.15 J/(mol·K). Measured electronic coefficient for copper gives about 0.21 J/(mol·K) at 300 K, from γ = 0.695 mJ/(mol·K^2) times T. Agreement within tens of percent from a one-line argument. Classical theory overshoots by a factor near 60.

**Example 2 — white dwarf Fermi energy.** Electron density 3 × 10^35 m^-3. Scale from copper, E_F = 7.0 eV at 8.5 × 10^28 m^-3. Density ratio = 3.53 × 10^6. Cube root: (3.53)^(1/3) × 10^2 = 1.52 × 100 = 152. Squared: 23,100. E_F = 7.0 × 23,100 ≈ 162,000 eV = 162 keV. Compare electron rest energy 511 keV. Electrons are mildly relativistic. Push density up by 100 and E_F rises by 100^(2/3) = 21.5, to 3.5 MeV, fully relativistic, pressure softening toward the Chandrasekhar instability. The calculation shows why a mass limit must exist.

**Example 3 — condensate fraction.** A rubidium condensate has T_c = 400 nK. At T = 200 nK, find condensed fraction. Fraction = 1 − (T/T_c)^(3/2) = 1 − (0.5)^(1.5) = 1 − 0.354 = 0.646. At T = 100 nK: 1 − (0.25)^(1.5) = 1 − 0.125 = 0.875. Cooling by a factor 4 from T_c condenses seven eighths of the atoms. Check limits: T = T_c gives 0, T = 0 gives 1. Correct behaviour.

## Calculation exercises

1. Sodium has E_F = 3.2 eV. Compute T_F and the active fraction T/T_F at 300 K.
2. Estimate electronic heat capacity per mole for sodium at 300 K using (π^2/2)R(T/T_F), R = 8.31 J/(mol·K). Compare with the classical 12.5 J/(mol·K).
3. A white dwarf's electron density doubles. By what factor does non-relativistic E_F change? What happens to the pressure exponent as electrons become relativistic?
4. Condensate with T_c = 600 nK. Find condensed fraction at 300 nK and at 150 nK.
5. Circulation quantum for helium-4 is h/m with m = 6.64 × 10^-27 kg. Compute it in m^2/s. Repeat conceptually for helium-3 pairs, mass 2 × 5.01 × 10^-27 kg, and state why pairing is needed there.
6. Silicon band gap is 1.12 eV. Compute the Boltzmann factor exp(−E_g/(2k_B T)) at 300 K, k_B T = 0.0259 eV, as a rough intrinsic carrier indicator. Comment on why doping dominates.
7. A laser mode holds 10^10 photons. State the stimulated-to-spontaneous ratio for emission into that mode versus an empty mode.
8. Two identical spin-0 bosons scatter. At 90 degrees, compare measured cross-section with the distinguishable-particle prediction, and state the corresponding result for identical spin-polarised fermions.

## Essay prompts

1. One postulate, many technologies. Trace exchange symmetry through at least four of: periodic table, metals, semiconductors, lasers, superconductors, superfluids, white dwarfs. For each, name the filling or occupation fact that does the work.
2. Electrons in copper are degenerate at room temperature, helium atoms are classical at room temperature. Explain using Fermi temperature and thermal wavelength criteria, with numbers for both.
3. Cooper pairing turns fermions into bosons and changes everything. Explain the pairing, the condensation, zero resistance, and why critical temperatures are kelvin-scale rather than room-temperature in known materials.

## Solutions

1. T_F = 3.2/(8.62 × 10^-5) ≈ 37,100 K. Active fraction = 300/37,100 = 0.0081, under 1 percent.
2. (π^2/2) × 8.31 × 0.0081 = 4.93 × 8.31 × 0.0081 ≈ 0.33 J/(mol·K). Classical value 12.5 is about 38 times larger. Statistics removes the discrepancy.
3. E_F factor 2^(2/3) = 1.59. Pressure exponent falls from 5/3 toward 4/3 as electrons become relativistic, softening support and enabling the Chandrasekhar limit.
4. At 300 nK: 1 − (0.5)^(3/2) = 0.646. At 150 nK: 1 − (0.25)^(3/2) = 0.875. Same fractions as Example 3; only the ratio T/T_c matters.
5. h/m = 6.626 × 10^-34/6.64 × 10^-27 = 9.98 × 10^-8 m^2/s. Helium-3 atoms are fermions and cannot condense singly; pairs of mass about 1.00 × 10^-26 kg condense, circulation quantum h/(2m_3) ≈ 6.6 × 10^-8 m^2/s. Pairing is required by statistics, exactly as in superconductors.
6. Exponent: −1.12/(2 × 0.0259) = −21.6. Factor exp(−21.6) ≈ 4.1 × 10^-10. Intrinsic carriers are rare; parts-per-million doping, factor 10^-6, overwhelms the intrinsic population and sets conductivity by design.
7. Ratio ≈ N + 1 ≈ 10^10. Emission into the occupied mode dominates completely. Coherence follows.
8. Bosons at 90 degrees: cross-section twice the distinguishable value, constructive exchange interference. Spin-polarised identical fermions: zero in the ideal case, destructive interference. Detector indistinguishability is measurable.

## Summary

Large numbers of identical particles amplify the exchange sign into bulk behaviour. Fermions fill a Fermi sea: copper electrons have E_F = 7.0 eV, T_F = 81,000 K, tiny electronic heat capacity, surface-only conduction, and degeneracy pressure that supports white dwarfs up to the Chandrasekhar mass of 1.4 solar masses. Bosons condense: helium-4 superfluidity below 2.17 K, atomic condensates near 400 nK, Cooper-pair superconductivity, and laser coherence all exploit unlimited occupancy. Identical-particle scattering shows exchange interference directly. Statistics is not a correction. It is the operating system of matter.

**What you can now do:** estimate Fermi temperatures, active fractions, and electronic heat capacities; scale degeneracy pressure to stellar densities; compute condensate fractions; and classify a material or device by particle spin and state filling before detailed modelling.

Forward link: the evaluation tests the whole chain from labels to stars. The appendix then prices these ideas in engineering systems: periodic-table materials, lasers, superconductors, and white dwarfs.
