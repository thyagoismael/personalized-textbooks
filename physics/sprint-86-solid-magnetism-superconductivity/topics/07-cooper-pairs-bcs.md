# Topic 7 — Cooper Pairs and BCS Theory

Electrons repel each other. Two electrons in a metal, both negatively charged, surrounded by other electrons, ought to have nothing to do with one another beyond avoiding close approach. Yet flux quantization says the superconducting carriers have charge 2e, and the whole phenomenon of superconductivity rests on electrons forming bound pairs. The resolution, given by Bardeen, Cooper, and Schrieffer in 1957, is that the lattice itself mediates an attraction: an electron distorts the positively charged ion lattice as it passes, and a second electron is drawn to the distortion. The attraction is weak, retarded, and easily overwhelmed by repulsion at short range, but Cooper showed that in a metal, with a filled Fermi sea, any net attraction at the Fermi surface, however feeble, makes the normal state unstable to pair formation.

## The Cooper instability

In a metal at low temperature, electrons fill states up to the Fermi energy and the states just above are empty. Consider two electrons added just above the Fermi surface with opposite momenta and opposite spins. Because the states below are blocked by the exclusion principle, the pair's scattering is restricted to a thin shell near the Fermi surface, and in that restricted space even a weak attractive interaction produces a bound state. This is the **Cooper pair**. Its binding is not like a molecule: the pair is huge, extending over a coherence length ξ that is about a micrometre in aluminium and tens of nanometres in niobium, encompassing millions of other pairs. All pairs share the same quantum state, described by a single macroscopic wavefunction whose phase coherence across the sample is what allows current to flow without resistance: scattering one pair would require breaking the collective state, and at low temperature there is not enough thermal energy to do it.

The pairing interaction in conventional superconductors is the electron-phonon coupling, attraction via lattice vibrations. Evidence came from the isotope effect: replacing an element by a heavier isotope lowers phonon frequencies and lowers T_c roughly as T_c proportional to M^(-1/2). A ten percent increase in isotopic mass lowers T_c by about 4.7 percent in the ideal scaling. The lattice is not a passive stage; it is the glue.

## The energy gap

BCS theory predicts that breaking a pair costs a minimum energy 2Δ, where Δ is the **superconducting gap**. The single-particle excitation spectrum has no states between −Δ and +Δ around the Fermi level. At zero temperature the universal BCS ratio is

$$ 2Δ = 3.53 k_B T_c $$

For aluminium, T_c = 1.2 K, so Δ ≈ 0.18 meV and 2Δ ≈ 0.36 meV. For niobium, T_c = 9.3 K gives Δ ≈ 1.4 meV. These are tiny energies — a photon of frequency 2Δ/h, about 88 GHz for aluminium, can break pairs — which is why superconductors are used as sensitive detectors of microwave and far-infrared radiation, and why thermal energy at a few kelvin destroys the state. The gap shrinks with temperature and closes at T_c, following a universal curve in the weak-coupling limit. Tunnelling experiments, in which electrons tunnel through a thin insulator into a superconductor, measure the gap directly as the voltage at which current begins to flow, and they confirmed BCS quantitatively.

The coherence length follows from the gap: ξ is of order ħv_F/(πΔ), with v_F the Fermi velocity, about 10^6 m/s. For aluminium, ħv_F/(πΔ) with Δ = 0.18 meV gives roughly 1.1 μm. Small gap, large pairs, long coherence: conventional superconductors are gentle, overlapping condensates. The ratio κ = λ/ξ, penetration depth over coherence length, decides type-I versus type-II behaviour: κ below 1/√2 is type-I, above it type-II. Aluminium has λ ≈ 50 nm and ξ ≈ 1000 nm, so κ is far below the boundary; dirty alloys have short ξ and large λ, hence type-II behaviour and high critical fields, since H_c2 is set by ξ through H_c2 = Φ_0/(2πξ^2).

## Beyond conventional BCS

The cuprate superconductors discovered in 1986, with T_c up to about 92 K in YBa_2Cu_3O_7 and above 130 K in some mercury compounds at ambient pressure, broke the BCS mould. Their gap is larger, anisotropic, with nodes where it vanishes in certain directions; their coherence length is only about 1.5 nm, so pairs are compact and fluctuations are strong; and the pairing glue is widely believed to be magnetic rather than phononic, though the full theory remains unsettled. If the BCS ratio held at T_c = 92 K, Δ would be about 14 meV; measured maximum gaps are larger, of order 20 to 30 meV, consistent with strong coupling. Iron-based superconductors, found in 2008, form another unconventional family. The pairing concept survives everywhere; what changes is the glue, the gap symmetry, and the energy scale. Room-temperature superconductivity at ambient pressure remains an open goal: claims require extraordinary verification, and confirmed records under extreme pressure, above 200 K in hydrides at pressures of order a million atmospheres, show that high T_c is possible in principle while remaining impractical for everyday use.

## What the condensate explains at once

The BCS condensate accounts, from one microscopic picture, for the whole phenomenology of the previous topics. Zero resistance follows because the condensate carries current as a single quantum state and dissipation requires breaking pairs across the gap. The Meissner effect follows because the condensate's phase stiffness makes screening currents energetically favourable: the free energy is minimized by expelling field, not merely by opposing its change. Flux quantization in units of h/(2e) follows because the condensate wavefunction is built from pairs of charge 2e, and its phase must wind by a whole number of turns around a ring. The critical field follows from the condensation energy, the free-energy gain of pairing, which the field's energy density B^2/(2μ_0) must overcome to destroy the state. Even the isotope effect and the exponential fall of electronic specific heat at low temperature, reflecting the gap, come out of the same theory. This unity — one mechanism, many quantitative predictions — is why BCS is regarded as one of the complete successes of twentieth-century physics, and why the cuprates, where the mechanism is still debated, remain such an active frontier.

> **Misconception:** Cooper pairs are little molecules, two electrons bound tightly together travelling through the lattice like a dumbbell. In conventional superconductors a pair extends over a micrometre and overlaps with millions of others; the pairing is a correlation in momentum space, a shared quantum state, not a localized bond. A second error is that BCS theory explains all superconductivity. It explains conventional, phonon-mediated superconductors quantitatively, but cuprates and other unconventional families need additional or different physics, even though pairing itself remains central.

## Worked examples

**Example 1 — Gap of niobium.** T_c = 9.3 K, so Δ = 1.764k_BT_c = 1.764 × 1.38×10^-23 × 9.3 ≈ 2.26×10^-22 J. Converting with e = 1.602×10^-19, Δ ≈ 1.4×10^-3 eV = 1.4 meV. A tunnelling junction into niobium at low temperature should show current onset near a bias of Δ/e ≈ 1.4 mV, as observed.

**Example 2 — Coherence length and H_c2.** A dirty alloy has ξ = 5 nm. Then H_c2 = Φ_0/(2πξ^2) = 2.07×10^-15/(2π × 2.5×10^-17) ≈ 13 T, comparable to NbTi. Halving ξ to 2.5 nm would quadruple H_c2 to about 53 T, showing why short coherence length, achieved by disorder, is the route to high-field materials, even though disorder would ruin an ordinary conductor.

**Example 3 — Isotope effect.** A superconductor has T_c = 4.00 K with isotopic mass M. Substituting an isotope ten percent heavier, ideal BCS scaling gives T_c' = 4.00 × (1.10)^(-1/2) ≈ 4.00 × 0.953 ≈ 3.81 K, a drop of 0.19 K. Measuring such shifts was historically decisive evidence that lattice vibrations mediate the pairing.

## Exercises

1. Lead has T_c = 7.2 K. Estimate Δ and 2Δ in meV using the BCS ratio, and the frequency of a photon with energy 2Δ.
2. A superconductor has measured gap Δ = 2.0 meV. Assuming the BCS ratio, estimate its T_c. If its actual T_c is 16 K, is it weak- or strong-coupled relative to BCS?
3. Estimate ξ for a material with v_F = 8×10^5 m/s and Δ = 1.0 meV, using ξ ≈ ħv_F/(πΔ). Then estimate H_c2 from Φ_0/(2πξ^2).
4. Aluminium has λ ≈ 50 nm and ξ ≈ 1000 nm; a cuprate has λ ≈ 150 nm and ξ ≈ 1.5 nm. Compute κ = λ/ξ for each and classify as type-I or type-II, given the boundary κ = 1/√2 ≈ 0.71.
5. An isotope substitution increases atomic mass by 21 percent. By what factor does T_c change in ideal BCS scaling? If T_c was 5.00 K, what is the new T_c?
6. Explain why a Cooper pair in aluminium, with ξ of order a micrometre, cannot be pictured as an isolated bound molecule, and what the macroscopic phase coherence of the pairs has to do with zero resistance.

### Solutions

1. Δ = 1.764k_BT_c = 1.764 × 8.62×10^-5 eV/K × 7.2 K ≈ 1.09×10^-3 eV = 1.09 meV, so 2Δ ≈ 2.19 meV. Photon frequency f = 2Δ/h = 2.19×10^-3 × 1.602×10^-19/6.626×10^-34 ≈ 5.3×10^11 Hz, in the far infrared.
2. T_c = Δ/(1.764k_B) = 2.0×10^-3 eV/(1.764 × 8.62×10^-5 eV/K) ≈ 13 K. The actual T_c of 16 K is higher than the weak-coupling estimate for that gap, meaning 2Δ/(k_BT_c) is smaller than 3.53; equivalently, if T_c is taken as given, the gap is smaller than strong coupling would produce. Careful reading: strong coupling raises 2Δ/(k_BT_c) above 3.53, so this material, with ratio 2 × 2.0 meV/(8.62×10^-5 × 16 eV) ≈ 2.9, is weaker-coupled than BCS, or the gap measured is not the maximum gap.
3. Δ = 1.0 meV = 1.602×10^-22 J. ξ ≈ 1.055×10^-34 × 8×10^5/(π × 1.602×10^-22) ≈ 1.7×10^-7 m = 170 nm. Then H_c2 = 2.07×10^-15/(2π × (1.7×10^-7)^2) ≈ 0.011 T, a type-I-like low critical field, consistent with the long coherence length.
4. Aluminium: κ = 50/1000 = 0.05, well below 0.71, type-I. Cuprate: κ = 150/1.5 = 100, far above, strongly type-II. This is why cuprates tolerate huge fields in the vortex state while aluminium expels field only up to a small critical field.
5. Factor (1.21)^(-1/2) = 1/1.1 ≈ 0.909. New T_c ≈ 5.00 × 0.909 ≈ 4.55 K.
6. A sphere of radius 1 μm contains of order (10^-6)^3 × 10^28 = 10^10 electrons, so any one pair overlaps with an enormous number of others; pairs are not separate objects but correlations within a single condensate. All pairs share one macroscopic wavefunction with a definite phase, and a current corresponds to a uniform phase gradient. Resistance would require scattering that changes the condensate's momentum, which costs at least the gap energy to break pairs, so at low temperature the current persists without dissipation.

## Essay prompts

1. Explain the Cooper instability: why a filled Fermi sea makes even weak attraction produce bound pairs, how the lattice mediates that attraction, and what evidence points to phonons as the glue in conventional superconductors.
2. BCS theory makes quantitative predictions — the gap ratio, the coherence length, the isotope effect. Discuss how these were tested, and what changes, and what survives, in unconventional superconductors such as the cuprates.
