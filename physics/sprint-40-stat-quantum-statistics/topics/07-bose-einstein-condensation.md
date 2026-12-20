# Topic 7 — Bose-Einstein Condensation

Cool a gas of rubidium atoms to a few hundred nanokelvin and something with no classical analogue happens: a macroscopic fraction of the atoms — millions of them — occupies a single quantum state, the ground state, and the cloud behaves as one coherent matter wave. It was predicted in 1924–25 by Bose and Einstein from the counting rules of Topic 5, observed in dilute atomic gases in 1995, and awarded the Nobel Prize in 2001. Liquid helium-4's superfluidity below 2.17 K is the older, strongly interacting cousin. This topic explains why condensation must happen, computes when, and separates what is established from what is analogy.

The argument is a capacity argument. For a conserved boson gas, μ rises toward the ground-state energy ε_0 as T falls (Topic 5, exercise 6), because the particles must go somewhere. Take ε_0 = 0. The number that excited states (ε > 0) can hold is N_ex = ∫ g(ε) ⟨n(ε)⟩ dε with g(ε) ∝ √ε and μ at its maximum allowed value, 0. That integral is finite and proportional to T^(3/2): N_ex,max = 2.612 V / λ_th³, where λ_th = h/√(2π m k_B T) is the **thermal de Broglie wavelength** and 2.612 is the number ζ(3/2) from the integral, which we quote rather than derive. If the actual particle number N exceeds what excited states can hold at that T, the surplus has exactly one place to go: the ground state, whose occupation then becomes macroscopic, N_0 = N − N_ex. That macroscopic ground-state occupation is **Bose-Einstein condensation**. It is not atoms attracting each other into a droplet; in the ideal gas there are no interactions at all. It is saturation of the excited states, forced by counting.

The threshold defines the **critical temperature** T_c, where N = N_ex,max:

$$ T_c = (2π ħ²/(m k_B)) (n/2.612)^(2/3) $$

with n = N/V the number density and m the atomic mass. Below T_c, the condensed fraction is:

$$ N_0/N = 1 − (T/T_c)^(3/2) $$

At T = 0.5 T_c, N_0/N = 1 − 0.354 = 0.646: about 65% condensed. At T = 0.8 T_c, 1 − 0.716 = 0.284. At T = 0, all particles are in the ground state in the ideal model. The excited fraction follows T^(3/2) because g(ε) ∝ √ε in three dimensions; change the dimension or the trap geometry and the exponent changes. In a harmonic trap, the usual laboratory case, the exponent is 3 instead of 3/2. State your geometry before quoting an exponent.

## Numbers: why nanokelvin for atoms, kelvin for helium

Rubidium-87: m = 87 × 1.661 × 10⁻²⁷ = 1.44 × 10⁻²⁵ kg. A typical condensate density n = 10²⁰ m⁻³, which is 10¹⁴ per cubic centimetre, about a hundred thousand times more dilute than air. Compute: (n/2.612)^(2/3) = (3.83 × 10¹⁹)^(2/3) = 1.14 × 10¹³ m⁻². Prefactor 2π ħ²/(m k_B) = 2π × (1.055 × 10⁻³⁴)²/(1.44 × 10⁻²⁵ × 1.381 × 10⁻²³) = 3.52 × 10⁻²⁰ K·m². T_c = 3.52 × 10⁻²⁰ × 1.14 × 10¹³ = 4.0 × 10⁻⁷ K, 400 nanokelvin. That is the experimental regime: laser cooling plus evaporative cooling to below a microkelvin. The thermal wavelength at T_c is λ_th = (2.612/n)^(1/3) = 3.0 × 10⁻⁷ m, and the mean interatomic spacing is n^(−1/3) = 2.2 × 10⁻⁷ m: condensation occurs when thermal wave packets overlap, λ_th comparable to spacing. That overlap criterion, n λ_th³ ≈ 2.612, is the portable form of the condition, and Topic 8 uses it as the general quantum-degeneracy test.

Helium-4 liquid: n ≈ 2.18 × 10²⁸ m⁻³, m = 6.64 × 10⁻²⁷ kg. The ideal-gas formula gives T_c ≈ 3.1 K. Observed superfluid transition: 2.17 K. Agreement within a factor of 1.5 for a dense, strongly interacting liquid treated as an ideal gas is remarkable and also not exact — interactions shift T_c and deplete the condensate: even at T = 0 only about 10% of helium-4 atoms are in the zero-momentum state, though essentially all the liquid is superfluid. Established facts: the transition temperature, the superfluid fraction, the condensate fraction from neutron scattering. Interpretation to keep straight: "superfluid = condensate" is an analogy with quantitative limits in helium; in dilute atomic gases the condensate fraction and the coherent fraction track each other far more closely. Do not transfer helium numbers to rubidium or vice versa.

Why not condense at higher temperature by using higher density? Because real atoms interact and form molecules or solids first. Rubidium at liquid density would be a solid long before reaching microkelvin temperatures; the dilute gas is metastable, held in a trap, kept from condensing in the chemical sense by low collision rates. The 70-year gap between prediction and observation in atomic gases was a technology gap — cooling and trapping — not a theory gap. Photons, with μ = 0 and non-conserved number, do not condense in free space in this way: cooling a cavity just removes photons. Photon condensation has been engineered in dye-filled microcavities where photon number is approximately conserved; that is a specialised, established laboratory result, not a contradiction.

Condensates matter beyond curiosity. A condensate is a coherent matter wave: atom lasers, interferometers with sensitivity to rotation and gravity, quantum simulation of lattice models, and precision measurement all use it. Superfluid helium is the working fluid of cryogenics: the Large Hadron Collider's magnets sit in superfluid helium at 1.9 K because it conducts heat extraordinarily well and flows without viscosity. If you ever work near superconducting systems, the lambda transition at 2.17 K is an operating boundary, not trivia.

> **Misconception:** "Bose-Einstein condensation is just freezing, atoms sticking together when cold." Freezing is interaction-driven ordering into a lattice, at densities of a solid. Condensation here is occupation of one quantum state by a macroscopic fraction, in a gas a hundred thousand times more dilute than air, with no lattice and, ideally, no interactions. A condensate expands as a coherent wave when released; a frozen solid does not. Same word "condense", different phenomenon.

> **Misconception:** "Below T_c all atoms are in the ground state and the gas has zero energy and zero pressure." Only the condensed fraction is in the ground state; the excited fraction (T/T_c)^(3/2) remains, carries all the thermal energy, and provides the pressure, which in the ideal condensed phase depends on T alone, not volume — adding volume at fixed T moves atoms from condensate to excited states. At T = 0.5 T_c, 35% of atoms are still excited.

## Worked checks

**Check 1 — condensed fraction.** T = 0.5 T_c: N_0/N = 1 − (0.5)^1.5 = 1 − 0.354 = 0.646. T = 0.1 T_c: 1 − 0.0316 = 0.968. Most of the action is in the last factor of a few in temperature; cooling from T_c to 0.8 T_c condenses only 28%. Experiments therefore aim well below T_c for a clean condensate. Limiting cases: T = T_c gives 0, T = 0 gives 1. Correct.

**Check 2 — density scaling.** Increase rubidium density eightfold, n = 8 × 10²⁰ m⁻³: T_c scales as n^(2/3), factor 4, so T_c = 1.6 μK. Decrease density to 10¹⁹ m⁻³: factor (0.1)^(2/3) = 0.215, T_c = 86 nK. Density is a weak lever (two-thirds power) compared with the orders of magnitude laser cooling must span from room temperature. Mass is the other lever: lighter atoms condense hotter at the same density, T_c ∝ 1/m, which is why hydrogen and helium were early candidates and why helium's T_c is in kelvin.

**Check 3 — overlap criterion.** At T_c for the rubidium example, n λ_th³ = 2.612 by construction. At T = 10 T_c, λ_th shrinks by √10, so n λ_th³ = 2.612/31.6 = 0.083: wave packets barely overlap, gas is nearly classical. At T = 0.1 T_c, formal n λ_th³ = 2.612 × 31.6 = 82.6, deep in the degenerate regime, with most atoms condensed. The single number n λ_th³ tells you the regime before any detailed calculation.

**Check 4 — helium estimate honesty.** Ideal formula: 3.1 K. Observed: 2.17 K. Ratio 1.44. If a student claimed exact agreement, that would be overclaiming; if they claimed the ideal gas is irrelevant to helium, that would undersell a parameter-free estimate landing within 44% for a liquid. Report both numbers and the reason for the gap: interactions. That is the fact/interpretation discipline this sprint keeps asking for.

A note on fermions for contrast: fermions never condense this way, because exclusion caps ground-state occupation at one per spin state. Fermionic atoms instead form a degenerate Fermi gas, the atomic analogue of Topic 3's electron sea, and can pair into molecules that then condense as composite bosons — the physics behind superfluidity in fermionic gases and, by analogy, superconductivity. The two statistics give two opposite low-temperature fates: pile into one state, or stack into a sea. Everything in this sprint is one of those two sentences made quantitative.

## Calculation exercises

1. Compute N_0/N at T/T_c = 0.9, 0.7, and 0.3 for a uniform ideal Bose gas.
2. Rubidium-87 at n = 10²⁰ m⁻³ has T_c = 400 nK (text). Find T_c at n = 10²¹ m⁻³ and at n = 10¹⁹ m⁻³ by scaling.
3. Sodium-23 (m = 23 u) at the same density n = 10²⁰ m⁻³: estimate T_c by mass scaling from rubidium. Why did early experiments use both species?
4. Compute λ_th = h/√(2π m k_B T) for rubidium-87 at T = 400 nK and compare with interatomic spacing n^(−1/3) at n = 10²⁰ m⁻³.
5. An ideal Bose gas is cooled at fixed density from T_c to 0.5 T_c. What fraction of atoms leaves the excited states? If N = 10⁶, how many atoms are condensed at 0.5 T_c?
6. Using the ideal formula, estimate T_c for helium-4 gas at liquid density n = 2.18 × 10²⁸ m⁻³, m = 6.64 × 10⁻²⁷ kg. Compare with 2.17 K and state the percentage difference.
7. A condensate has T_c = 1.0 μK. At what temperature is half the gas condensed? At what temperature is 90% condensed?
8. Show from N_ex,max ∝ T^(3/2) that at fixed T below T_c, compressing the gas (raising n at fixed N, T) increases N_0. What happens to pressure in the ideal model, and why is that unlike a classical gas?

## Essay prompts

1. Explain condensation to a shopkeeper as a capacity problem — excited states fill up, surplus atoms have one place to go — without claiming atoms attract each other. Where does the capacity image mislead?
2. Helium-4: ideal-gas T_c = 3.1 K, observed 2.17 K, condensate fraction at T = 0 only about 10% yet superfluid fraction near 100%. What do these numbers together say about using ideal-gas theory on a liquid?
3. Photons do not condense in a cooling cavity, but rubidium atoms condense in a trap. Trace the difference to particle-number conservation and μ, and say what experimental trick makes photon condensation possible in microcavities.

## Solutions

1. (0.9)^1.5 = 0.854, N_0/N = 0.146. (0.7)^1.5 = 0.586, fraction 0.414. (0.3)^1.5 = 0.164, fraction 0.836. Condensation is gradual in T, not a sudden all-or-nothing jump, though the transition itself is sharp in derivatives.
2. T_c ∝ n^(2/3). Tenfold density: factor 10^(2/3) = 4.64, T_c = 1.86 μK. One-tenth density: factor 0.215, T_c = 86 nK. Density buys temperature slowly; cooling technology does the heavy lifting.
3. T_c ∝ 1/m: T_c(Na) = 400 nK × 87/23 = 1510 nK ≈ 1.5 μK at the same density. Lighter atoms condense hotter, easing cooling; rubidium's convenient laser wavelengths compensated. Species choice is engineering, not principle.
4. λ_th = 6.626 × 10⁻³⁴/√(2π × 1.44 × 10⁻²⁵ × 1.381 × 10⁻²³ × 4.0 × 10⁻⁷) = 6.626 × 10⁻³⁴/√(5.0 × 10⁻⁵⁴) = 6.626 × 10⁻³⁴/2.24 × 10⁻²⁷ = 3.0 × 10⁻⁷ m. Spacing n^(−1/3) = (10²⁰)^(−1/3) = 2.2 × 10⁻⁷ m. Comparable, as the overlap criterion requires; n λ_th³ ≈ 2.7, near 2.612 within rounding.
5. Excited fraction falls from 1 to (0.5)^1.5 = 0.354, so 64.6% of atoms leave excited states. Condensed number = 0.646 × 10⁶ = 646,000 atoms in one state. Macroscopic occupation, counted.
6. Prefactor 2π ħ²/(m k_B) = 2π × 1.113 × 10⁻⁶⁸/(6.64 × 10⁻²⁷ × 1.381 × 10⁻²³) = 7.63 × 10⁻¹⁹ K·m². (n/2.612)^(2/3) = (8.35 × 10²⁷)^(2/3) = 4.11 × 10¹⁸ m⁻². T_c = 3.14 K. Difference from 2.17 K: (3.14−2.17)/2.17 = 45% high. Interactions in the liquid shift the transition; the ideal estimate is a scale, not a prediction to three figures.
7. Half condensed: (T/T_c)^1.5 = 0.5, T/T_c = 0.5^(2/3) = 0.630, T = 0.63 μK. Ninety percent: (T/T_c)^1.5 = 0.10, T/T_c = 0.215, T = 0.22 μK. The last 10% of atoms requires cooling by another factor of three.
8. N_ex,max at fixed T is fixed by T and V through 2.612 V/λ_th³; compressing reduces V, so N_ex,max falls and N_0 = N − N_ex grows. Pressure is carried only by excited atoms and depends on T alone in the ideal condensed phase, so compression at fixed T does not raise P, unlike a classical gas where P ∝ 1/V. Real interactions restore some volume dependence; the ideal result flags its own limits.

## Summary

A conserved boson gas condenses because excited states saturate: below T_c = (2π ħ²/(m k_B))(n/2.612)^(2/3), the surplus atoms macroscopically occupy the ground state, with N_0/N = 1 − (T/T_c)^(3/2) for a uniform gas. Rubidium condenses near 400 nK at trap densities; helium-4's 2.17 K superfluid transition is the interacting relative, estimated at 3.1 K by the ideal formula. You can now compute T_c, condensed fractions, and the overlap criterion n λ_th³ ≈ 2.612. Forward: Topic 8 generalises that criterion into the classical limit, deciding for any system whether Boltzmann statistics suffices or quantum counting is mandatory.
