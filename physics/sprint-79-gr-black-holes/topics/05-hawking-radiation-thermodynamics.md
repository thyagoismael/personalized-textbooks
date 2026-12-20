# Topic 5 — Hawking Radiation and Black Hole Thermodynamics

Classically, a black hole can only grow: matter and light fall in, nothing comes out, and the horizon area never decreases. In 1974 Stephen Hawking showed that quantum mechanics changes this conclusion. A black hole emits radiation with a thermal spectrum, as if it were a hot body with a definite temperature inversely proportional to its mass. The temperature of an astrophysical black hole is absurdly low — far below the cosmic microwave background — so real black holes today absorb more than they emit. But the discovery rewired the theory: black holes have temperature and entropy, thermodynamics extends to gravitation, and the eventual evaporation of black holes raises the information paradox, one of the deepest open problems in physics.

## Temperature from quantum fields at a horizon

Hawking's calculation treats quantum fields on the curved spacetime of a collapsing star. The key point is that the notion of a particle depends on the observer's motion and on the global structure of spacetime. Quantum fluctuations near the horizon, stretched by the extreme redshift of Topic 2, emerge at infinity as a steady flux of real particles. The spectrum is thermal, with temperature

$$ T_H = ħc³/(8πGMk_B) $$

where ħ is the reduced Planck constant and k_B is Boltzmann's constant. Numerically, T_H ≈ 6.2 × 10⁻⁸ K for a solar-mass black hole, scaling as 1/M: about 6 × 10⁻⁹ K for 10 M_sun, and 1.4 × 10⁻¹⁴ K for Sagittarius A∗. The cosmic microwave background is 2.725 K, so every known black hole is far colder than its environment and gains mass on balance. Only a black hole lighter than about 4.5 × 10²² kg — roughly the mass of the Moon's smaller cousins, with r_s under 0.1 mm — would be hotter than the microwave background and net-evaporate today. No such object is known; it would have to be a primordial black hole, formed in the early universe.

The popular picture of particle–antiparticle pairs appearing at the horizon, one falling in and one escaping, is a heuristic cartoon of the calculation, not the calculation itself. It captures the energy bookkeeping — the escaping particle carries positive energy away, the hole's mass decreases — but should not be taken literally as pairs materialising at a point on the horizon. The radiation is a global effect of quantum fields in curved spacetime, and its spectrum is modified in detail by the geometry acting as a filter (greybody factors), without changing the temperature.

## Entropy and the area law

Before Hawking, Jacob Bekenstein argued that a black hole must carry entropy proportional to its horizon area; otherwise dropping entropy-bearing matter into a hole would violate the second law of thermodynamics. Hawking's temperature fixed the coefficient:

$$ S_BH = k_Bc³A/(4Għ) $$

the Bekenstein–Hawking entropy, where A = 4πr_s² is the horizon area. For a solar-mass black hole, S/k_B ≈ 1.0 × 10⁷⁷, an enormous number: the entropy of the Sun itself is around 10⁵⁷ k_B, so collapsing it into a black hole increases entropy by twenty orders of magnitude. Black holes are, by this measure, the highest-entropy objects of a given mass, which is consistent with collapse being an irreversible, entropy-producing process. The formula's structure is suggestive: entropy proportional to area, not volume, with the Planck length √(Għ/c³) ≈ 1.6 × 10⁻³⁵ m setting the area per unit of entropy — roughly one bit per few Planck areas. This area scaling underlies the holographic idea that the information content of a region is bounded by its boundary area.

The classical result that horizon area never decreases (Hawking's area theorem) then reads as a second law: area, hence entropy, grows in mergers and accretion. When two black holes merge, the final area exceeds the sum of the initial areas. For GW150914, the initial masses 36 and 29 M_sun give areas proportional to 36² + 29² = 2137 (in solar units, ignoring spin), while the 62 M_sun remnant, even reduced by its spin, has a larger area — a quantitative check the gravitational-wave data pass.

## Evaporation and lifetimes

A black hole radiating thermally loses mass. Combining the Stefan–Boltzmann law with T_H ∝ 1/M gives a power P ∝ 1/M² and a lifetime

$$ τ_evap ≈ 5120πG²M³/(ħc⁴) $$

proportional to M³. For a solar-mass hole, τ ≈ 2.1 × 10⁶⁷ years, vastly longer than the current age of the universe, 1.38 × 10¹⁰ years. A 10 M_sun hole lasts a thousand times longer still. Working backwards, a primordial black hole that finishes evaporating today started with a mass of about 1.7 × 10¹¹ kg — a mountain's mass in a horizon of radius about 2.6 × 10⁻¹⁶ m, smaller than an atomic nucleus — and would end in a burst of high-energy particles as its temperature climbs through billions of kelvin in its final stages. Searches for such terminal bursts, and for other signatures of primordial holes, have found none so far, which constrains their abundance. As evaporation proceeds the hole gets hotter and radiates faster, a runaway opposite to ordinary cooling, because smaller means hotter. The final stage, when the mass approaches the Planck mass √(ħc/G) ≈ 2.2 × 10⁻⁸ kg, lies beyond the reach of the semiclassical calculation; whether evaporation ends in complete disappearance, a remnant, or something else is unknown.

## The information paradox

Thermal radiation, by definition, carries no information about what formed the hole beyond its temperature: a black hole made from encyclopaedias and one made from an equal mass of gravel radiate identically. If evaporation is complete and the radiation exactly thermal, the information distinguishing those initial states is destroyed. Quantum mechanics, however, evolves states unitarily and does not destroy information. This clash — Hawking's semiclassical result against unitarity — is the black hole information paradox. Proposed resolutions include information escaping in subtle correlations among the radiation (supported by calculations of the radiation's entropy following the Page curve in simplified models), remnants storing the information, and firewalls modifying the horizon. There is broad theoretical consensus that unitarity survives and the semiclassical picture breaks down in a subtle way, but no experimentally tested resolution. The paradox is valuable precisely because it forces general relativity, quantum theory, and thermodynamics to confront each other in one calculable setting.

> **Misconception:** Hawking radiation means black holes glow visibly and are evaporating away around us, or that the radiation is light leaking from inside the horizon. Neither is true. Astrophysical holes are colder than the microwave background and net-absorb; their Hawking power, about 10⁻²⁸ W for a solar-mass hole, is undetectable. And the radiation does not come from inside: it is generated by quantum fields in the region outside and around the horizon, at the expense of the hole's mass-energy. Nothing crosses from interior to exterior, so the causal structure of Topic 1 is respected.

## Worked examples

**Example 1 — Temperature of Sagittarius A∗.** T_H scales as 1/M from 6.2 × 10⁻⁸ K at 1 M_sun. For 4.3 × 10⁶ M_sun, T_H ≈ 6.2 × 10⁻⁸/4.3 × 10⁶ ≈ 1.4 × 10⁻¹⁴ K. To be in equilibrium with the 2.725 K microwave background, a hole would need M ≈ 6.2 × 10⁻⁸/2.725 M_sun ≈ 2.3 × 10⁻⁸ M_sun ≈ 4.5 × 10²² kg. Our galactic black hole is colder than deep space by fourteen orders of magnitude in temperature terms.

**Example 2 — Entropy comparison.** A 10 M_sun black hole has S/k_B ≈ 10⁷⁹ (scaling the solar value 10⁷⁷ by M²). The entropy of all the radiation in the observable universe is of order 10⁸⁸ k_B, dominated by the microwave background; a single supermassive black hole of 10⁹ M_sun has S/k_B ≈ 10⁹⁵, exceeding that. This is why cosmologists counting the universe's entropy budget find black holes dominate it.

**Example 3 — A primordial hole ending today.** A hole evaporating in 1.38 × 10¹⁰ years has initial mass about 1.7 × 10¹¹ kg, from τ ∝ M³ anchored at 2.1 × 10⁶⁷ years for 1.99 × 10³⁰ kg: M = 1.99 × 10³⁰ × (1.38 × 10¹⁰/2.1 × 10⁶⁷)^(1/3) ≈ 1.7 × 10¹¹ kg. Its initial temperature was T_H ≈ 1.23 × 10²³ K·kg/1.7 × 10¹¹ kg ≈ 7 × 10¹¹ K, corresponding to particles of tens of MeV, rising without bound in the semiclassical formula as the end approaches. Such objects, if they existed in numbers, would be detectable through their final bursts; none have been seen.

## Exercises

1. Compute T_H for black holes of 30 M_sun and 10⁹ M_sun, scaling from 6.2 × 10⁻⁸ K at 1 M_sun.
2. A primordial black hole has mass 10¹² kg. Estimate its temperature and evaporation lifetime, using T_H ≈ 1.23 × 10²³/M(kg) K and τ ≈ 2.1 × 10⁶⁷ years × (M/M_sun)³.
3. Show from S_BH ∝ A and A ∝ M² that doubling a black hole's mass quadruples its entropy. What happens to its temperature and lifetime?
4. Two non-spinning black holes of 10 M_sun each merge into a 19 M_sun hole (1 M_sun radiated). Verify the area law: compare initial total area (proportional to 10² + 10²) with final area (19²).
5. Why does a black hole heat up as it evaporates, while a hot stone cools down? What feedback does this create?
6. State the information paradox in two or three sentences, naming the two principles in conflict.

### Solutions

1. T_H(30 M_sun) ≈ 6.2 × 10⁻⁸/30 ≈ 2.1 × 10⁻⁹ K. T_H(10⁹ M_sun) ≈ 6.2 × 10⁻¹⁷ K. Both are far below the 2.725 K background.
2. T_H ≈ 1.23 × 10²³/10¹² = 1.23 × 10¹¹ K. Lifetime: (10¹²/1.99 × 10³⁰)³ × 2.1 × 10⁶⁷ ≈ (5.0 × 10⁻¹⁹)³ × 2.1 × 10⁶⁷ ≈ 2.7 × 10¹² years, about two hundred times the current age of the universe. A trillion-kilogram hole is in no hurry.
3. A = 4πr_s² and r_s ∝ M, so S ∝ M²: doubling M quadruples S. Temperature halves (T_H ∝ 1/M) and lifetime grows eightfold (τ ∝ M³). Bigger holes are colder, higher-entropy, and longer-lived.
4. Initial area ∝ 100 + 100 = 200. Final area ∝ 361. The final area is larger despite 1 M_sun being radiated away, satisfying the area theorem and the second law.
5. T_H ∝ 1/M, so losing mass raises the temperature; radiated power ∝ 1/M² then increases, accelerating the loss. This positive feedback makes evaporation a runaway ending in a burst, unlike a stone whose cooling slows as it approaches ambient temperature. (In today's universe, astrophysical holes instead absorb microwave background photons faster than they emit.)
6. Hawking's semiclassical calculation gives exactly thermal radiation, which carries no information about the matter that formed the hole, so complete evaporation would destroy information. Quantum mechanics requires unitary evolution, in which information is preserved. The paradox is the conflict between these two well-tested frameworks at the horizon.

## Essay prompts

1. Black hole entropy is proportional to area, not volume. Explain why this was surprising, how Bekenstein and Hawking arrived at it, and what it suggests about the information content of a region of space.
2. Hawking radiation has never been directly observed from an astrophysical black hole, yet most physicists accept it. Assess the strength of the theoretical case, and describe what an observation — direct or analogue — would need to show.
