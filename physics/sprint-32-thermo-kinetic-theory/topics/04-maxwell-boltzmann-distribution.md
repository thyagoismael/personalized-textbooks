# 4. The Maxwell–Boltzmann Distribution

Leave a saucer of water in a room at 25 °C, far below boiling, and it still evaporates. Some molecules at the surface have enough energy to escape; most do not. Averages cannot explain evaporation, chemical reaction rates, or why a gas leaks through a pinhole faster than its average molecule would suggest. For those, you need the whole distribution of speeds: how many molecules move at each speed. Maxwell derived it in 1860 from probability arguments; Boltzmann grounded it deeper. It is one of the great results of nineteenth-century physics, and it is still the working tool for everything from vacuum engineering to stellar atmospheres.

## What a distribution means

The **speed distribution** f(v) is defined so that f(v) dv is the fraction of molecules with speed between v and v + dv. It is a probability density: f has units of 1/(speed), the area under the curve from 0 to infinity is exactly 1, and averages are integrals, for example ⟨v⟩ = ∫ v f(v) dv over all v. A tall narrow curve means speeds are tightly clustered; a low broad curve means a wide spread. Temperature and mass set the width.

Start from velocity components. In equilibrium each component, say v_x, follows a Gaussian (bell curve) centred at zero:

$$f(v_x) = \sqrt{m/(2\pi k_B T)} \exp(-m v_x^2/(2 k_B T))$$

This is plausible from two facts: isotropy, the joint distribution depends only on v² = v_x² + v_y² + v_z², and independence of components, the joint distribution factorises. The only function satisfying both is the exponential of a sum of squares: the Gaussian. Its width is set by ⟨(1/2) m v_x²⟩ = (1/2) k_B T from Topic 3.

Speed is different: v = √(v_x² + v_y² + v_z²) is never negative, and the number of velocity states with speed near v grows as the surface area of a sphere in velocity space, 4π v². Multiplying the Gaussian weight exp(−m v²/(2 k_B T)) by that v² factor gives the **Maxwell–Boltzmann speed distribution**:

$$f(v) = 4\pi (m/(2\pi k_B T))^{3/2} v^2 \exp(-m v^2/(2 k_B T))$$

Read it as competition: the v² factor pushes the peak away from zero (few ways to be very slow in all three components at once), the exponential kills the high-speed tail (fast molecules cost energy, and Boltzmann's factor exp(−E/(k_B T)) prices energy). The peak sits between.

## Shape and scaling

Three landmarks, derived in Topic 5: most probable speed v_p = √(2 k_B T/m), mean speed ⟨v⟩ = √(8 k_B T/(π m)), root-mean-square v_rms = √(3 k_B T/m). Their ratios are fixed numbers, v_p : ⟨v⟩ : v_rms = 1 : 1.128 : 1.225, independent of gas and temperature. The curve is asymmetric, with a long tail to high speeds, so mean exceeds most probable, and rms, weighting the tail by v², exceeds both.

Scaling laws matter more than the formula's details. Raise T: peak shifts right as √T, curve broadens, peak height falls as 1/√T, area stays 1. Raise molecular mass at fixed T: peak shifts left as 1/√m, curve narrows and grows taller. Hydrogen at 300 K is a low broad hill centred near 1800 m/s; oxygen is a taller narrower hill near 450 m/s. Same temperature, same mean kinetic energy, utterly different speed distributions. A sketch described in words: both start at zero at v = 0, rise roughly as v², peak, then decay with a tail that never quite reaches zero.

How few? The fraction with speed above some threshold falls roughly like exp(−E/(k_B T)) where E = (1/2) m v². This exponential sensitivity is the engine of Arrhenius reaction rates: rate proportional to exp(−E_a/(R T)) for activation energy E_a per mole. Raise T from 300 K to 310 K for a reaction with E_a = 50 kJ/mol and the rate multiplies by exp[−(50000/8.314)(1/310 − 1/300)] = exp(0.647) ≈ 1.9. Ten degrees, roughly double the rate: the old chemistry rule of thumb, explained by the tail of this distribution. Evaporation, thermionic emission, and semiconductor carrier numbers obey the same exponential logic.

Worked check, constants stated: nitrogen, m = 4.65×10⁻²⁶ kg, T = 300 K, k_B = 1.381×10⁻²³ J/K. v_p = √(2 k_B T/m) = √(2 × 1.381×10⁻²³ × 300/4.65×10⁻²⁶) = √(1.782×10⁵) ≈ 422 m/s. ⟨v⟩ ≈ 1.128 × 422 ≈ 476 m/s. v_rms ≈ 1.225 × 422 ≈ 517 m/s. These match Topic 5's molar formulas; two routes, same numbers, as they must.

Worked check on the tail: fraction of molecules with kinetic energy above, say, 10 k_B T. The energy distribution gives roughly of order exp(−10) times a polynomial factor, about 10⁻⁴ to 10⁻⁵. In a litre of air, 2.45×10²² molecules, that is still about 10¹⁸ molecules carrying more than ten times the mean thermal energy scale. Tails are small fractions and enormous counts simultaneously. Chemistry lives in that tension.

## Boltzmann factor: the general principle

Step back. The exponential exp(−E/(k_B T)) is not special to speeds. In thermal equilibrium, the probability of a system being in a state of energy E is proportional to exp(−E/(k_B T)), times the number of states at that energy. That is the **Boltzmann distribution**, the foundation of statistical mechanics. The speed distribution is its application to translational kinetic energy with the 4π v² counting factor. Barometric pressure fall-off with height, exp(−m g h/(k_B T)), is the same principle applied to gravitational potential energy, and it explains why hydrogen escapes Earth's atmosphere while oxygen stays: at exosphere temperatures around 1000 K, hydrogen's tail reaches escape velocity 11.2 km/s far more often than oxygen's.

> **Misconception:** "At a given temperature molecules all move at about the rms speed, give or take a little." The spread is not little. The standard deviation of speed is comparable to the mean itself; speeds from near zero to twice v_rms are all common. Any process with an energy threshold, evaporation, reaction, escape, ionisation, is governed by the tail, not the average. Using only the average speed to judge such processes is not an approximation; it is the wrong physics.

## Where the distribution comes from

Collisions maintain the distribution. A molecule knocked to high speed soon shares energy in later collisions; detailed balance between collision types makes the Maxwell–Boltzmann form the unique steady state for a classical ideal gas in equilibrium. Drive the gas out of equilibrium, a shock front, a rapidly expanding jet, a plasma with separate electron and ion temperatures, and distributions distort, sometimes into two humps. Measuring that distortion is how physicists diagnose plasmas and upper atmospheres. The equilibrium distribution is the reference against which non-equilibrium is defined.

Units check: m/(k_B T) is kg/J = kg/(kg·m²/s²) = s²/m². Raised to 3/2: s³/m³. Times v², m²/s², gives s/m = 1/(speed). Correct for f(v).

## Exercises

Constants: k_B = 1.381×10⁻²³ J/K, R = 8.314 J/(mol·K). Ratios v_p : ⟨v⟩ : v_rms = 1 : 1.128 : 1.225 may be used.

1. Oxygen at 300 K has v_rms ≈ 484 m/s. Find v_p and ⟨v⟩. Sketch the distribution in words: where is the peak, how does it decay?
2. Nitrogen at 600 K: find v_p, ⟨v⟩, v_rms, given v_rms = 517 m/s at 300 K. By what factor does peak height change?
3. Helium (M = 4 g/mol) and argon (M = 40 g/mol) at 300 K: compare v_p for each. Which distribution is taller and narrower, and why must area stay 1?
4. A reaction has activation energy 75 kJ/mol. By what factor does its rate change from 300 K to 320 K? Use rate proportional to exp(−E_a/(R T)).
5. Estimate the Boltzmann factor exp(−E/(k_B T)) for E = 5 k_B T and E = 15 k_B T. What does the ratio imply for processes with those thresholds?
6. Show that f(v) has units of s/m, and explain why f(0) = 0 even though slow molecules exist.
7. Earth's escape velocity is 11.2 km/s. At T = 1000 K, find v_rms for atomic hydrogen (M = 1 g/mol) and for oxygen atoms (M = 16 g/mol). Which escapes more readily, and why does the tail matter more than v_rms itself?
8. The distribution of v_x is Gaussian centred at zero, but the speed distribution peaks away from zero. Explain the difference in one paragraph, using the 4π v² factor.

## Solutions

1. v_p = 484/1.225 ≈ 395 m/s. ⟨v⟩ = 1.128 × 395 ≈ 446 m/s. Curve zero at origin, rises as v² to peak near 395 m/s, then decays with a long tail; appreciable numbers out to about 1000 m/s, few beyond.
2. Speeds scale as √T: factor √2 ≈ 1.414. v_p ≈ 597 m/s, ⟨v⟩ ≈ 673 m/s, v_rms ≈ 731 m/s. Peak height scales as 1/√T, falling to about 0.71 of its 300 K value, preserving area 1.
3. v_p = √(2 R T/M): helium √(2 × 8.314 × 300/0.004) ≈ 1117 m/s; argon √(2 × 8.314 × 300/0.040) ≈ 353 m/s. Argon's distribution is taller and narrower: same area, smaller width, so greater height. Area is total probability, fixed at 1.
4. Ratio = exp[−(75000/8.314)(1/320 − 1/300)] = exp[−9021 × (−2.083×10⁻⁴)] = exp(1.88) ≈ 6.6. Twenty degrees multiplies rate by about 6.6. Temperature is a powerful lever because it acts in an exponent.
5. exp(−5) ≈ 6.7×10⁻³; exp(−15) ≈ 3.1×10⁻⁷. Ratio about 2×10⁴. Tripling the threshold in units of k_B T cuts the eligible fraction by more than four orders of magnitude, before polynomial factors.
6. Shown in the text: f(v) has units s/m, probability per unit speed. f(0) = 0 because the v² counting factor vanishes: being slow requires all three components near zero simultaneously, a tiny volume in velocity space. Slow molecules exist; exactly-zero speed has zero probability density weight.
7. v_rms = √(3 R T/M): hydrogen √(3 × 8.314 × 1000/0.001) ≈ 4990 m/s; oxygen √(3 × 8.314 × 1000/0.016) ≈ 1250 m/s. Escape needs 11.2 km/s, about 2.2 times hydrogen's v_rms but 9 times oxygen's. The tail fraction above escape speed is exponentially larger for hydrogen, so hydrogen leaks away over geological time while oxygen is retained.
8. v_x is one component, equally likely positive or negative, most likely near zero: Gaussian peak at zero. Speed combines three components; states with speed v form a spherical shell of area 4π v² in velocity space. More states at larger v, weighted against the Boltzmann penalty exp(−m v²/(2 k_B T)), shifts the speed peak to v_p > 0.

## Essay prompts

1. Explain to a shopkeeper why water evaporates below boiling and why a wet cloth cools, using the speed distribution and its tail. No equations needed, but be precise about which molecules leave and what happens to the average energy of those remaining.
2. "The average molecule cannot break this bond, so the reaction cannot happen at room temperature." Attack this argument quantitatively using the Boltzmann factor.
3. Maxwell derived the distribution from isotropy and independence assumptions. What physical conditions could break those assumptions, and how would the distribution change? Give one laboratory and one astrophysical example.

## Summary

Speeds in equilibrium follow f(v) = 4π (m/(2π k_B T))^(3/2) v² exp(−m v²/(2 k_B T)): v² state-counting against the Boltzmann factor exp(−E/(k_B T)). Landmarks v_p : ⟨v⟩ : v_rms = 1 : 1.128 : 1.225, all scaling as √(T/m). The distribution is broad and asymmetric; thresholds are crossed by its tail, giving Arrhenius rates, evaporation, and atmospheric escape.

What you can now do: read and sketch f(v), scale it with T and m, compute its landmarks, and estimate Boltzmann factors for threshold processes.

Forward link: Topic 5 computes v_p, ⟨v⟩, and v_rms in detail and puts numbers on real gases from hydrogen to carbon dioxide (thermo-kinetic-theory).
