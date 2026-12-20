# Topic 8 — Applications to Solids, Defects, and Activation

A perfect crystal at room temperature does not exist. Heat itself creates disorder: missing atoms, misplaced atoms, electrons promoted across gaps. And chemical reactions that thermodynamics allows may still crawl, because molecules must climb an energy barrier. Both facts are Boltzmann factors, and both are where this sprint pays rent in materials and chemistry.

## Defects: disorder with a price tag

A **vacancy** is a missing atom in a crystal lattice. Creating one costs an energy E_v, typically about 1 eV in metals. At temperature T, equilibrium between perfect and defective arrangements gives a vacancy fraction of order:

$$n/N \approx exp(-E_v/(k_B T))$$

(more precisely with an entropy prefactor of order unity to ten). For E_v = 1.0 eV: at 300 K, exp(−38.6) ≈ 1.6 × 10⁻¹⁷, essentially none. At 900 K, k_B T = 0.0776 eV, exp(−12.9) ≈ 2.5 × 10⁻⁶. At 1200 K, exp(−9.67) ≈ 6.3 × 10⁻⁵. Near melting, roughly one site in ten thousand is empty — and that small fraction controls diffusion, creep, and much of metallurgy, because atoms move by jumping into vacancies. Quench a hot metal fast and you freeze in excess vacancies; anneal it and they migrate out. Heat treatment is defect-population management.

The same form governs **interstitials** (extra atoms squeezed between sites), substitutional impurities in equilibrium, and charge carriers in semiconductors. In intrinsic silicon, electrons must cross a band gap E_g = 1.1 eV, and the carrier concentration carries the factor exp(−E_g/(2 k_B T)) — the 2 appears because electrons and holes are created in pairs. At 300 K the exponent is −1.1/(2 × 0.0259) = −21.2. Warm silicon from 300 K to 310 K and the carrier concentration roughly doubles (ratio about 1.99 by direct calculation). That is why semiconductor devices are temperature-sensitive and why thermal runaway is a design failure mode: more carriers, more current, more heat, more carriers.

## Activation: barriers and the Arrhenius law

Many processes require crossing an **activation energy** E_a: a chemical reaction rearranging bonds, an atom jumping between sites, a dislocation moving. The system attempts the crossing at some attempt frequency ν, of order 10¹² to 10¹³ per second for atomic vibrations, and succeeds with Boltzmann probability exp(−E_a/(k_B T)) per attempt. The rate is:

$$rate = \nu\ exp(-E_a/(k_B T)) \qquad or\ per\ mole: \quad k = A\ exp(-E_a/(RT))$$

This is the **Arrhenius law**. Take logarithms: ln(rate) plotted against 1/T is a straight line with slope −E_a/R. That plot is how activation energies are measured in practice, from food spoilage to corrosion to battery degradation.

Numbers give the feel. E_a = 50 kJ/mol: warming from 300 K to 310 K multiplies the rate by exp[−(50,000/8.314)(1/310 − 1/300)] = exp(0.646) ≈ 1.91, roughly doubling per 10 K — the old rule of thumb for reaction rates, now derived. Warming to 350 K multiplies by about 17.5. For diffusion in a solid with E_a = 100 kJ/mol, warming from 600 K to 700 K also multiplies by about 17.5 (same exponent arithmetic). Conversely, refrigeration works by shrinking the Boltzmann tail: at 277 K instead of 300 K, a 50 kJ/mol process slows by a factor of about exp[−6014 × (1/277 − 1/300)] = exp(−1.66) ≈ 0.19, five times slower. Your refrigerator is an Arrhenius machine.

**Catalysts** work by lowering E_a, not by changing thermodynamics. Lower the barrier by 20 kJ/mol at 300 K and the rate multiplies by exp(20,000/(8.314 × 300)) = exp(8.02) ≈ 3000. A modest barrier reduction, an enormous rate gain — exponential leverage again. The equilibrium position, set by ΔG, is untouched; only the speed of reaching it changes. Confusing those two is a permanent source of error in chemistry and in claims about miracle additives.

## Worked example

A diffusion process has E_a = 120 kJ/mol and pre-exponential A = 10⁻⁴ m²/s in D = A exp(−E_a/(RT)). Find D at 800 K and at 1000 K.

Solution: at 800 K, E_a/(RT) = 120,000/(8.314 × 800) = 18.0, D = 10⁻⁴ × exp(−18.0) = 10⁻⁴ × 1.5 × 10⁻⁸ = 1.5 × 10⁻¹² m²/s. At 1000 K, exponent = 120,000/8314 = 14.4, D = 10⁻⁴ × 5.4 × 10⁻⁷ = 5.4 × 10⁻¹¹ m²/s. Ratio about 36 for a 200 K rise.

Check: diffusion length in time t is of order sqrt(D t). At 1000 K for one hour, sqrt(5.4 × 10⁻¹¹ × 3600) = sqrt(1.9 × 10⁻⁷) ≈ 4.4 × 10⁻⁴ m, about 0.4 mm. That is the scale of carburising a steel surface in an hour — plausible, and the reason case-hardening is done hot.

## Lifetime and reliability

The same law prices failure. A memory bit, a polymer bond, an insulation material: each fails by thermal activation over a barrier, with lifetime proportional to exp(E_a/(k_B T)). Designers specify barriers in units of k_B T at operating temperature: a barrier of 40 k_B T with attempt frequency 10¹²/s gives a rate of 10¹² × exp(−40) ≈ 4 × 10⁻⁶/s, a lifetime of days; 60 k_B T gives about 10¹² × 8.8 × 10⁻²⁷, effectively forever. Accelerated ageing tests exploit this: run hot, measure the rate, extrapolate down the Arrhenius line. The extrapolation is only as good as the assumption that one mechanism with one E_a dominates across the whole range — when a new mechanism takes over at high T, the straight line bends and predictions fail. Knowing the failure mode of the method is part of using it.

> **Misconception:** "If ΔG is negative, the process happens quickly; if positive, never." ΔG sets direction and equilibrium; E_a sets speed. Diamond converting to graphite has negative ΔG and a barrier so large it does not happen on human timescales. Thermodynamics says where, kinetics says when. The Boltzmann factor governs the second.

> **Misconception:** "Defects are manufacturing flaws to be eliminated." Equilibrium defects are created by heat itself, in Boltzmann proportion, in a perfect crystal grown perfectly. You can quench in more or anneal toward equilibrium, but at any T above zero the equilibrium vacancy fraction is nonzero. Zero defects at finite T would violate the counting.

## Putting numbers on a workshop decision

Suppose you carburise steel at 900 °C and consider raising the furnace to 950 °C to save time, with diffusion activation energy 140 kJ/mol. Temperatures in kelvin: 1173 K to 1223 K. Rate ratio = exp[−(140,000/8.314)(1/1223 − 1/1173)] = exp(0.588) ≈ 1.80. The same case depth, which scales as sqrt(D t), takes about 1/1.8 of the time — a 44% saving — at the cost of more furnace energy, more grain growth, and more distortion risk. Whether that trade is worth it is an engineering judgement, but the Arrhenius factor is what makes it a judgement with numbers instead of a guess. The same calculation, with the sign reversed, tells a food producer what a broken cold chain costs in shelf life, and tells you why the freezer at −18 °C preserves food for months while the refrigerator at 4 °C preserves it for days. Barriers and temperatures, exponentiated, run the practical world.

## Exercises

### Calculation

1. Vacancy energy E_v = 0.9 eV. Find n/N at 300 K and at 1000 K.
2. A reaction has E_a = 80 kJ/mol. By what factor does its rate increase from 300 K to 320 K?
3. From an Arrhenius plot, ln(rate) falls by 4.6 when 1/T increases by 0.001 K⁻¹. Find E_a.
4. A catalyst lowers E_a by 15 kJ/mol at 300 K. By what factor does the rate increase?
5. Intrinsic carrier factor exp(−E_g/(2 k_B T)) for germanium, E_g = 0.66 eV, at 300 K. Compare with silicon's exp(−21.2).
6. Attempt frequency 10¹³/s, barrier 0.80 eV, T = 300 K. Find the jump rate per atom.
7. A process doubles in rate from 290 K to 300 K. Estimate E_a.
8. Diffusion D = 10⁻⁵ exp(−150,000/(RT)) m²/s. Find D at 1200 K and the diffusion length in 10 hours.

### Essay

1. Explain why equilibrium vacancy concentration is never zero at finite T, using energy cost versus multiplicity gain. Connect to ΔG = ΔH − TΔS.
2. A vendor claims a catalyst "shifts equilibrium toward product, increasing yield beyond the thermodynamic limit." Refute precisely, distinguishing rate from equilibrium.
3. Accelerated ageing at high temperature predicts a 20-year lifetime at 300 K, but devices fail in 2 years. Give two distinct Arrhenius-based explanations and how you would test each.

## Solutions

1. At 300 K, exponent = −0.9/0.0259 = −34.8, n/N ≈ 7.6 × 10⁻¹⁶. At 1000 K, k_B T = 0.0862 eV, exponent = −10.4, n/N ≈ 3.0 × 10⁻⁵.
2. Ratio = exp[−(80,000/8.314)(1/320 − 1/300)] = exp(2.00) ≈ 7.4.
3. Slope = −4.6/0.001 = −4600 K = −E_a/R, so E_a = 4600 × 8.314 ≈ 38,200 J/mol ≈ 38 kJ/mol.
4. Factor = exp(15,000/(8.314 × 300)) = exp(6.01) ≈ 410.
5. Exponent = −0.66/(2 × 0.0259) = −12.7, factor ≈ 3.0 × 10⁻⁶. Silicon: exp(−21.2) ≈ 6.2 × 10⁻¹⁰. Germanium's factor is about 5000 times larger: smaller gap, far more intrinsic carriers, leakier devices.
6. Exponent = −0.80/0.0259 = −30.9, exp(−30.9) ≈ 3.8 × 10⁻¹⁴. Rate = 10¹³ × 3.8 × 10⁻¹⁴ ≈ 0.38 jumps per second per atom.
7. ln 2 = (E_a/R)(1/290 − 1/300) = (E_a/R)(1.149 × 10⁻⁴). E_a/R = 6030 K, E_a ≈ 50 kJ/mol. The doubling-per-10-K rule corresponds to about 50 kJ/mol near room temperature.
8. Exponent = −150,000/(8.314 × 1200) = −15.0, D = 10⁻⁵ × 3.0 × 10⁻⁷ = 3.0 × 10⁻¹² m²/s. Length = sqrt(D t) = sqrt(3.0 × 10⁻¹² × 36,000) = sqrt(1.08 × 10⁻⁷) ≈ 3.3 × 10⁻⁴ m, about 0.33 mm.

## Summary

Defect fractions, semiconductor carriers, reaction rates, diffusion, and failure lifetimes all carry Boltzmann or Arrhenius factors exp(−E/(k_B T)) or exp(−E_a/(RT)). Small temperature changes and small barrier changes produce large rate changes. Thermodynamics (ΔG) sets direction; activation sets speed; catalysts lower barriers without moving equilibrium.

What you can now do: estimate defect fractions and carrier factors, use the Arrhenius law forwards and backwards (rates, E_a from plots or doubling temperatures), and price catalyst and temperature effects exponentially.

Forward: stat-partition-functions builds the general machinery behind every formula in this sprint; stat-quantum-statistics handles occupancy when particles are indistinguishable.
