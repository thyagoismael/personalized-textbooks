# Topic 4 — Two-Level Systems and the Schottky Anomaly

Cool a magnetic salt and its heat capacity does something odd: instead of falling smoothly to zero, it rises to a bump, then falls. No phase transition, no latent heat — just a population of two-level systems soaking up energy as temperature passes the level spacing. This bump is the **Schottky anomaly**, and the two-level system behind it is the simplest model that shows how microscopic levels become macroscopic heat capacity.

A **two-level system** is any entity with two relevant energy levels separated by ε: a spin in a magnetic field (aligned or anti-aligned), an atom in a double-well defect, a molecule with two conformations. Set the ground energy to 0 and the excited to ε. From Topic 3, with x = ε/(k_B T):

$$P_excited = 1/(exp(x) + 1), \qquad <E> = \varepsilon/(exp(x) + 1)$$

per system. For N independent systems, multiply by N; for one mole, <U> = N_A ε/(exp(x) + 1), where N_A is Avogadro's number.

## Three temperature regimes

**Cold, k_B T far below ε (x large).** Almost everything sits in the ground state. P_excited ≈ exp(−x), exponentially small. Adding a little heat excites almost nothing, because the quantum of energy needed, ε, is large compared with what thermal motion offers. Heat capacity is exponentially suppressed. This is the deep reason heat capacities fall toward zero at low temperature: modes freeze out when k_B T drops below their level spacing.

**Crossover, k_B T near ε (x near 1).** Populations shift rapidly with T. Each kelvin of warming moves a noticeable fraction of systems up, absorbing ε per system moved. Heat capacity is large: the material soaks up heat by internal rearrangement rather than by getting hotter quickly.

**Hot, k_B T far above ε (x small).** Populations saturate at half and half; <E> approaches Nε/2 and stops growing. There is nothing left to excite — the two-level system has a *maximum* energy. So heat capacity falls again, this time as roughly (ε/(k_B T))². Saturation is the signature that distinguishes a finite level scheme from, say, a gas, whose energy keeps growing with T.

## Heat capacity and the Schottky peak

Heat capacity at constant volume is C = d<U>/dT. Differentiating the expression above gives, per mole:

$$C/R = x^2\ exp(x)/(1 + exp(x))^2, \qquad x = \varepsilon/(k_B T)$$

You may verify the shape numerically rather than trusting the derivative: at x = 5 (cold), C/R = 0.166; at x = 3, C/R = 0.407; at x = 2.4, C/R = 0.439, the maximum; at x = 2, C/R = 0.420; at x = 1, C/R = 0.197; at x = 0.5, C/R = 0.0588. So C peaks at x ≈ 2.4, that is k_B T_peak ≈ ε/2.4 ≈ 0.42 ε, with peak height C_max ≈ 0.44 R per mole of two-level systems ≈ 3.65 J/(mol·K). The peak temperature measures ε directly: find the bump, read off the level spacing. That is how Schottky anomalies are used as spectroscopy by calorimetry.

Entropy tells the same story. At low T all systems are in one state: S near 0. At high T each system is equally likely in two states: S = N k_B ln 2, or R ln 2 = 5.76 J/(mol·K) per mole. The area under C/T plotted against T across the anomaly equals that entropy gain, a consistency check experimentalists actually run.

## Worked example

A defect has ε/k_B = 100 K (that is, ε = 100 k_B in temperature units, a common way to quote spacings). Find the excited fraction at 10 K, 50 K, 100 K, and 1000 K, and the Schottky peak temperature.

Solution: x = 100/T. At 10 K, x = 10, P = 1/(exp(10) + 1) ≈ 4.5 × 10⁻⁵. At 50 K, x = 2, P = 1/(exp(2) + 1) = 0.119. At 100 K, x = 1, P = 0.269. At 1000 K, x = 0.1, P = 0.475. Peak at T_peak ≈ 100/2.4 ≈ 42 K.

Check: fractions rise monotonically toward 0.5, never past it. The peak sits below ε/k_B = 100 K, where populations are still changing fastest in relative terms. If your peak came out above 100 K, you inverted x.

## Why this model matters beyond magnets

Any degree of freedom with a gap behaves this way at some temperature: rotational levels of molecules (spacing of order kelvin to tens of kelvin), vibrational levels (hundreds to thousands of kelvin, hence frozen at room temperature for stiff bonds), crystal-field levels of rare-earth ions, tunnelling defects in glasses at millikelvin. The Schottky shape is the universal fingerprint of "a finite set of levels being thermally populated." Recognising it prevents a classic blunder: mistaking a Schottky bump for a phase transition and hunting for latent heat that does not exist.

> **Misconception:** "Heat capacity measures how much energy a material holds." No: it measures the *slope* dU/dT. The two-level system holds its maximum energy at high T precisely where its heat capacity falls to zero, because U has saturated. Confusing level with slope is the error; the Schottky peak is where the slope, not the energy, is largest.

> **Misconception:** "At high enough temperature, populations keep shifting to higher states without limit." Only if higher states exist. A bounded spectrum saturates, and with enough care this even allows negative absolute temperatures in isolated spin systems, where more systems occupy the upper level than the lower. That is a real, measured regime, not a paradox; it requires a bounded spectrum and isolation from unbounded degrees of freedom.

## Reading a Schottky anomaly like an experimentalist

Suppose a measured heat capacity shows a bump peaking at 12 K with height 1.8 J/(mol·K) per mole of sample. Two numbers, two inferences. Peak temperature gives the spacing: ε/k_B ≈ 2.4 × 12 ≈ 29 K. Peak height gives the concentration: a full mole of two-level systems would peak at 0.44 R ≈ 3.65 J/(mol·K), so 1.8/3.65 ≈ 0.49 suggests about half a mole of two-level entities per mole of sample — or a different degeneracy scheme, which changes the height. That ambiguity is real and is resolved by the entropy check: integrate C/T across the bump and compare with R ln 2 times the inferred concentration. If the numbers reconcile, the model is right; if not, the level scheme is richer than two levels. This is the general pattern of statistical mechanics as a laboratory tool: a macroscopic curve, read through a microscopic model, yields level spacings and counts that no direct inspection could give. Calorimetry becomes spectroscopy, cheaply.

## Exercises

### Calculation

1. ε/k_B = 200 K. Find P_excited at 50 K, 200 K, and 2000 K.
2. Find the Schottky peak temperature and peak C per mole for ε/k_B = 60 K.
3. One mole of two-level systems, ε = 0.010 eV. Find <U> at 300 K in J/mol. (ε per mole = 0.010 × 96,485 J/mol.)
4. Using C/R = x² exp(x)/(1 + exp(x))², compute C/R at x = 4 and x = 0.25, and state which side of the peak each is on.
5. A Schottky peak is found at 8.0 K. Estimate ε in eV. (k_B = 8.617 × 10⁻⁵ eV/K.)
6. Compute the high-temperature entropy per mole of two-level systems, R ln 2, and the entropy if each system had 4 equally likely states at high T.
7. ε/k_B = 300 K, T = 300 K. Find <E> per system in units of k_B T, and C/R.
8. A spin system has ε = 2 μ_B B with μ_B = 9.27 × 10⁻²⁴ J/T and B = 1.0 T. Find ε/k_B in kelvin and the peak temperature.

### Essay

1. Explain freeze-out: why does a mode with level spacing ε stop contributing to heat capacity when k_B T is far below ε? Connect to vibrational modes of stiff molecules at room temperature.
2. A heat-capacity bump is observed. How do you distinguish a Schottky anomaly from a phase transition? Name at least two experimental tests.
3. Explain saturation and why it makes negative temperatures possible in principle for bounded spectra but not for a gas.

## Solutions

1. x = 4, 1, 0.1. P = 1/(exp(4)+1) = 0.0180; 0.269; 0.475.
2. T_peak ≈ 60/2.4 = 25 K. C_max ≈ 0.44 R = 3.65 J/(mol·K), independent of ε; ε sets only the temperature scale.
3. ε per mole = 965 J/mol. x = 0.010/0.0259 = 0.386. <U> = 965/(exp(0.386) + 1) = 965/2.471 = 390 J/mol. Check: ceiling is 965/2 = 482 J/mol; 390 is below it.
4. x = 4: C/R = 16 × exp(4)/(1 + exp(4))² = 16 × 54.6/3092 = 0.283, cold side. x = 0.25: C/R = 0.0625 × 1.284/(2.284)² = 0.0803/5.22 = 0.0154, hot side, near saturation.
5. ε/k_B ≈ 2.4 × 8.0 = 19.2 K. ε = 19.2 × 8.617 × 10⁻⁵ = 1.65 × 10⁻³ eV.
6. R ln 2 = 5.76 J/(mol·K). Four states: R ln 4 = 11.5 J/(mol·K), exactly double, since ln 4 = 2 ln 2.
7. x = 1. <E> = ε/(e + 1) = 0.269 ε = 0.269 k_B T (since ε = k_B T here). C/R = 1 × e/(1 + e)² = 2.718/13.83 = 0.197.
8. ε = 2 × 9.27 × 10⁻²⁴ = 1.85 × 10⁻²³ J. ε/k_B = 1.85 × 10⁻²³/1.381 × 10⁻²³ = 1.34 K. T_peak ≈ 1.34/2.4 = 0.56 K. Magnetic Schottky peaks live at low temperature unless fields are large.

## Summary

A two-level system has P_excited = 1/(exp(ε/(k_B T)) + 1), saturating energy Nε/2, and a heat-capacity peak — the Schottky anomaly — at k_B T ≈ ε/2.4 with height about 0.44 R per mole. Cold means frozen out, crossover means large C, hot means saturated. The same shape appears for any gapped degree of freedom.

What you can now do: compute populations, average energy, and C for two-level systems, locate the Schottky peak, and infer a level spacing from a measured peak temperature.

Forward: Topic 5 quantifies fluctuations around these averages; stat-partition-functions derives C from Z generally, and stat-quantum-statistics extends levels to many-particle occupancy.
