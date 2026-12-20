# Topic 8 — The Classical Limit: When Quantum Statistics Matters

Air in the room where you are sitting is, for almost every practical purpose, a classical gas. The electrons in the copper wire in the wall are not, and never will be at any temperature the wire survives. Both are made of fermions and bosons obeying Topics 2 and 5. The difference is not the particle; it is the regime. This closing topic gives you the criterion that decides, in one number, whether Maxwell-Boltzmann statistics is an excellent approximation or a qualitatively wrong model — the judgement you will actually use when facing a new system.

Recall the three occupations at x = (ε−μ)/k_B T. Fermi-Dirac: 1/(e^x+1). Bose-Einstein: 1/(e^x−1). Boltzmann: e^(−x). They agree when e^x is much larger than 1, i.e. occupation much smaller than 1 for every state that matters. **Classical limit** means sparsely occupied states: ⟨n⟩ much less than 1 everywhere, so double occupancy is rare, exclusion and bunching both become negligible, and the ±1 in the denominator can be dropped. Equivalently, the **fugacity** z = exp(μ/k_B T) is much smaller than 1: μ is negative and large in magnitude compared with k_B T (taking ground-state energy as zero). For fermions in a metal μ ≈ +E_F, positive and huge: maximally non-classical. For air molecules μ is large and negative: classical. For photons μ = 0 exactly, z = 1: never classical as a whole, though high-energy modes individually have small occupation and Boltzmann tails.

## The degeneracy parameter n λ_th³

Translate "sparse occupation" into density and temperature. The thermal de Broglie wavelength λ_th = h/√(2π m k_B T) measures the quantum wave-packet size of a particle at temperature T. The mean spacing between particles is d = n^(−1/3). If λ_th is much smaller than d, wave packets do not overlap, particles are effectively distinguishable by position, and classical statistics holds. If λ_th is comparable to or larger than d, overlap forces quantum counting. The dimensionless **degeneracy parameter** is:

$$ D = n λ_th³ $$

Classical: D much smaller than 1. Quantum degenerate: D of order 1 or larger. Topic 7's condensation condition was D = 2.612. Topic 3's Fermi sea corresponds to D in the thousands. One parameter, all regimes. Compute it before choosing a model; that habit is worth more than any single formula in this sprint.

Air at 300 K, mostly nitrogen, m = 28 u = 4.65 × 10⁻²⁶ kg, n ≈ 2.5 × 10²⁵ m⁻³. λ_th = 6.626 × 10⁻³⁴/√(2π × 4.65 × 10⁻²⁶ × 1.381 × 10⁻²³ × 300) = 6.626 × 10⁻³⁴/3.48 × 10⁻²³ = 1.9 × 10⁻¹¹ m. D = 2.5 × 10²⁵ × (1.9 × 10⁻¹¹)³ = 2.5 × 10²⁵ × 6.9 × 10⁻³³ = 1.7 × 10⁻⁷. Deeply classical, by seven orders of magnitude. That is why kinetic theory (PHYS-032) worked for gases: Maxwell-Boltzmann was not an approximation under strain; it was exact for all practical purposes.

Electrons in copper at 300 K: m = 9.11 × 10⁻³¹ kg, n = 8.47 × 10²⁸ m⁻³. λ_th = 6.626 × 10⁻³⁴/√(2π × 9.11 × 10⁻³¹ × 1.381 × 10⁻²³ × 300) = 6.626 × 10⁻³⁴/1.54 × 10⁻²⁵ = 4.3 × 10⁻⁹ m. D = 8.47 × 10²⁸ × (4.3 × 10⁻⁹)³ = 8.47 × 10²⁸ × 8.0 × 10⁻²⁶ = 6800. Massively degenerate. Note the two reasons: electrons are light, so λ_th is large, and dense, so n is large. To make copper's electrons classical you would need D near 1, i.e. T higher by a factor D^(2/3) ≈ 360, about 108,000 K, of order T_F as it must be. No solid survives; the classical electron gas in a metal is not a regime that exists. Drude's classical model of conduction still got Ohm's law's form right, which is why it survived, and got heat capacity and thermopower wrong, which is why it fell.

## A regime map you can reuse

Compute D, then read off the physics. D much less than 1: Maxwell-Boltzmann, equipartition, ideal-gas law, Sackur-Tetrode entropy with the N! correction. D near 1: crossover, quantum corrections of order unity, full Fermi-Dirac or Bose-Einstein integrals needed. D much greater than 1, fermions: degenerate Fermi gas, E_F and T_F set scales, properties governed by T/T_F. D above 2.612, bosons with conserved number: condensation. Photons and phonons: μ = 0 always, Planck spectrum, classical Rayleigh-Jeans only mode-by-mode at ε much smaller than k_B T.

Worked placements sharpen the map. Helium-4 gas at 300 K and atmospheric density, n = 2.5 × 10²⁵ m⁻³, m = 6.64 × 10⁻²⁷ kg: λ_th = 5.0 × 10⁻¹¹ m, D = 3.2 × 10⁻⁶, classical. Liquid helium at 2 K, n = 2.18 × 10²⁸ m⁻³: λ_th = h/√(2π m k_B T) = 6.2 × 10⁻¹⁰ m, D = 2.18 × 10²⁸ × 2.4 × 10⁻²⁸ = 5.2, degenerate and condensed, consistent with Topic 7. Conduction electrons in a semiconductor, n = 10²² m⁻³ at 300 K with effective mass 0.1 m_e: λ_th scales as 1/√m, so λ_th = 4.3 × 10⁻⁹ × √10 = 1.36 × 10⁻⁸ m, D = 10²² × 2.5 × 10⁻²⁴ = 0.025, classical — which is why Boltzmann statistics works for non-degenerate semiconductors and fails for heavily doped, degenerate ones, where μ enters the band. Same electrons, different density, different statistics in practice. The particle does not decide; D decides.

Temperature and density move D in opposite directions: D ∝ n T^(−3/2). Cooling at fixed density drives any conserved gas toward degeneracy, which is why quantum statistics is low-temperature physics for atoms and why astrophysical objects, dense even when hot, are degenerate: white dwarf electrons have D astronomically large. Heating or diluting restores classical behaviour. When a problem states T and n, your first computation is D. When it states μ, your first check is z = exp(μ/k_B T) against 1. These two checks, ten seconds each, prevent the standard category errors: applying equipartition to degenerate electrons, applying Fermi-Dirac machinery to air, or expecting condensation in a hot dilute gas.

Established facts versus interpretation, one last time. The distributions, the measured heat capacities, spectra, condensation temperatures, and degeneracy pressures are established, quantitative, and cross-checked. The picture language — seas, shells, bunching, overlap — is interpretation scaffolding: useful, memorable, and not to be mistaken for mechanism. Wave-packet overlap is a criterion that works; no experiment photographs packets overlapping. Keep the formulas for answers and the pictures for intuition, and say which you are using. That discipline, more than any formula, is what this sprint was training.

> **Misconception:** "Quantum statistics matters only at low temperature." It matters when D is of order 1 or more, and density can compensate for temperature. Electrons in copper at 300 K, and even at 3000 K, are degenerate; white dwarf matter at 10⁷ K is degenerate. Conversely, a sufficiently dilute gas stays classical to very low temperature. Temperature alone decides nothing; n λ_th³ decides.

> **Misconception:** "Classical statistics is wrong and quantum statistics replaces it everywhere." Maxwell-Boltzmann is the D-much-less-than-1 limit of both quantum distributions, with corrections of order D. For air, D ≈ 10⁻⁷, the correction is unmeasurable and classical kinetic theory is the right tool. Using full Fermi-Dirac integrals for room air is not rigour; it is wasted effort. Match the model to the regime.

## Worked checks

**Check 1 — fugacity for air.** D much less than 1 corresponds to z ≈ D/g_s, order 10⁻⁷, so μ = k_B T ln z ≈ 0.0259 eV × ln(10⁻⁷) = 0.0259 × (−16.1) = −0.42 eV. Chemical potential of air molecules is negative by many k_B T: adding a molecule to room air at fixed T, V lowers free energy in the ideal-gas accounting, and states are sparsely occupied. Sign and magnitude both pass the classical test. For copper electrons μ = +7.0 eV, z = exp(270), absurdly non-classical. The contrast is the whole topic in two numbers.

**Check 2 — crossover temperature for a gas.** At what T does nitrogen at n = 2.5 × 10²⁵ m⁻³ reach D = 1? D ∝ T^(−3/2), D(300 K) = 1.7 × 10⁻⁷, so T = 300 × (1.7 × 10⁻⁷)^(2/3) = 300 × 3.1 × 10⁻⁵ = 0.0093 K. Nitrogen would need cooling to about 9 millikelvin at atmospheric density to become degenerate — but it liquefies at 77 K and freezes at 63 K, long before. Real gases leave the ideal-gas regime by condensing chemically before quantum degeneracy arrives, unless they are helium or trapped dilute atoms. That is why Bose-Einstein condensation needed traps and nanokelvin, not just a cold bottle.

**Check 3 — semiconductor boundary.** Degenerate doping begins when D approaches 1. With λ_th = 1.36 × 10⁻⁸ m (effective mass 0.1 m_e, 300 K), n at D = 1 is 1/λ_th³ = 4.0 × 10²³ m⁻³ = 4.0 × 10¹⁷ cm⁻³. Doping above roughly 10¹⁸ cm⁻³ is indeed called degenerate in silicon device physics, where μ enters the conduction band and Boltzmann approximations fail. The criterion predicts the engineering boundary to order of magnitude with no fitting. That is a model earning its keep.

**Check 4 — photons again.** For photons μ = 0, z = 1, D is not the right diagnostic because n adjusts with T. Instead compare ε with k_B T mode by mode: ε much smaller than k_B T, classical Rayleigh-Jeans; ε much larger, Wien tail. At 300 K the boundary ε = k_B T corresponds to λ = hc/k_B T = 48 μm. Radio and microwave modes are classical; infrared and visible modes are not. One spectrum, both regimes, decided per mode.

Forward look: the next sprint, stat-phase-transitions, takes up how macroscopic phases change — including condensation and superfluidity as phase transitions with order parameters. After that, electromagnetism and later solid-state topics will reuse Fermi-Dirac occupation in band theory. Keep the three distributions, the density-of-states multiplication, and the D criterion; they are permanent tools, not sprint-local facts.

## Calculation exercises

1. Compute D = n λ_th³ for hydrogen gas (H₂, m = 2 u) at 300 K, n = 2.5 × 10²⁵ m⁻³. Classical or degenerate?
2. Compute D for electrons in sodium (n = 2.65 × 10²⁸ m⁻³) at 300 K. Compare with copper's 6800 and explain the difference.
3. A rubidium gas has n = 10²⁰ m⁻³. At what temperature does D = 2.612? (Use Topic 7's T_c = 400 nK as a check, or compute λ_th and solve.)
4. Estimate the temperature at which electrons in copper would reach D = 1, using D ∝ T^(−3/2) and D(300 K) = 6800. Compare with T_F = 81,000 K.
5. A semiconductor has electron density n = 10²⁴ m⁻³, effective mass 0.1 m_e, T = 300 K, λ_th = 1.36 × 10⁻⁸ m. Compute D and state whether Boltzmann statistics is safe.
6. Compute μ in eV for a classical gas with z = 10⁻⁵ at 300 K. Then compute z for μ = +0.10 eV at 300 K and state the regime.
7. Helium-3 atoms are fermions. Liquid helium-3 has n ≈ 1.6 × 10²⁸ m⁻³, m = 5.0 × 10⁻²⁷ kg. Estimate E_F and T_F. (It becomes superfluid only near 0.002 K, by pairing; the Fermi sea is the normal state.)
8. For thermal radiation at T = 1000 K, find the wavelength where ε = k_B T, and state which side is Rayleigh-Jeans and which is Wien. Where is λ_max?

## Essay prompts

1. Explain to a shopkeeper why the air in his shop obeys classical statistics while the electrons in his copper wiring do not, using wave-packet size versus spacing. Give the two D values and say what they mean in plain words.
2. "Quantum statistics is low-temperature physics." Attack this claim with two counterexamples, one from metals and one from astrophysics, and state the correct criterion.
3. You are handed a new system: particles of mass m, density n, temperature T, spin known, number conserved or not. Write the decision procedure you would follow to choose Boltzmann, Fermi-Dirac, or Bose-Einstein treatment, including the two quick checks and what each outcome implies.

## Solutions

1. m = 3.32 × 10⁻²⁷ kg. λ_th = 6.626 × 10⁻³⁴/√(2π × 3.32 × 10⁻²⁷ × 1.381 × 10⁻²³ × 300) = 6.626 × 10⁻³⁴/9.29 × 10⁻²⁴ = 7.1 × 10⁻¹¹ m. D = 2.5 × 10²⁵ × 3.6 × 10⁻³¹ = 9.0 × 10⁻⁶. Classical by five orders of magnitude.
2. λ_th same as copper at 300 K, 4.3 × 10⁻⁹ m, since mass and T match. D = 2.65 × 10²⁸ × 8.0 × 10⁻²⁶ = 2100. Smaller than copper only because n is smaller; still massively degenerate. Density is the difference, not chemistry.
3. D = 2.612 is exactly the condensation condition, so T = T_c = 400 nK. Direct check: λ_th at 400 nK is 3.0 × 10⁻⁷ m (Topic 7), D = 10²⁰ × 2.7 × 10⁻²⁰ = 2.7, matching 2.612 within rounding.
4. T = 300 × 6800^(2/3) = 300 × 360 = 108,000 K. Same order as T_F = 81,000 K; the two criteria differ by factors of order unity from definitions of λ_th. Either way, classical electrons in copper require temperatures no solid survives.
5. D = 10²⁴ × (1.36 × 10⁻⁸)³ = 10²⁴ × 2.5 × 10⁻²⁴ = 2.5. Degenerate; Boltzmann statistics is not safe. This is heavily doped material; use Fermi-Dirac integrals and expect μ near or inside the band.
6. μ = k_B T ln z = 0.0259 × ln(10⁻⁵) = 0.0259 × (−11.5) = −0.298 eV. Classical, z much less than 1. For μ = +0.10 eV: z = exp(0.10/0.0259) = exp(3.86) = 47.5, far above 1: degenerate fermions (or impossible for bosons with ground energy 0). Sign of μ is a regime alarm.
7. E_F = (ħ²/2m)(3π²n)^(2/3): ħ²/2m = 1.113 × 10⁻⁶⁸/(1.0 × 10⁻²⁶) = 1.11 × 10⁻⁴² J·m². (3π²n)^(2/3) = (4.74 × 10²⁹)^(2/3) = 6.1 × 10¹⁹ m⁻². E_F = 6.8 × 10⁻²³ J = 4.2 × 10⁻⁴ eV. T_F = E_F/k_B = 4.9 K. Liquid helium-3 is a Fermi liquid with T_F of a few kelvin, degenerate at millikelvin temperatures where it superfluids by pairing.
8. λ = hc/(k_B T): hc = 1240 eV·nm, k_B T = 0.0862 eV, λ = 14,400 nm = 14.4 μm. Longer wavelengths (smaller ε) are Rayleigh-Jeans; shorter are Wien tail. λ_max = 2.898 × 10⁻³/1000 = 2.90 μm, on the Wien side of the ε = k_B T boundary, as expected since the peak sits at ε ≈ 2.82 k_B T in energy form.

## Summary

Quantum statistics matters when occupation per state is of order 1, equivalently when the degeneracy parameter D = n λ_th³ is of order 1 or larger, or fugacity z = exp(μ/k_B T) is not much smaller than 1. Air has D ≈ 10⁻⁷ and is classical; copper electrons have D ≈ 6800 and are degenerate at any survivable temperature; semiconductors cross over near n ≈ 10²³–10²⁴ m⁻³; photons are judged mode by mode against k_B T. You can now compute D, place a system on the regime map, and choose Boltzmann, Fermi-Dirac, or Bose-Einstein treatment with reasons. Forward: stat-phase-transitions builds on condensation and degeneracy to treat phase changes generally, and later solid-state work reuses Fermi-Dirac occupation inside band structure.
