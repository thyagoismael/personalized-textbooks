# Topic 4 — Absolute Temperature and the Thermodynamic Scale

A thermometer made of mercury, alcohol, or a gas gives slightly different readings between its calibration points, because each substance expands in its own way. Physics needs a temperature scale that belongs to nature, not to a chosen liquid. The Carnot cycle provides it. This topic explains where the kelvin scale's zero and size come from, why every formula in this sprint demands kelvin, and what absolute zero does and does not mean.

Start from Carnot's theorem (Topic 3): all reversible engines between the same two reservoirs have the same efficiency, whatever their working substance. Therefore the ratio Q_c/Q_h for a reversible engine depends only on the two reservoirs — only on their temperatures, in some substance-independent sense. Kelvin's proposal: *define* the ratio of absolute temperatures by that heat ratio,

$$T_c/T_h = Q_c/Q_h \quad \text{(reversible engine)}$$

This defines temperature ratios. To fix the size of the unit, one reference point is assigned a value. Historically the triple point of water — the unique temperature and pressure where ice, liquid water, and vapour coexist, 0.01 °C — was defined as exactly 273.16 K. Since 2019 the kelvin is defined by fixing Boltzmann's constant k = 1.380649 × 10⁻²³ J/K exactly, tying temperature directly to energy; the triple point is then a measured 273.1600 K to very high precision. For all work in this sprint, T(K) = T(°C) + 273.15 is exact enough, and the distinction between definitions changes nothing at our precision. What matters is the structure: a scale with a true zero, defined by nature's behaviour rather than a substance's expansion.

Why is there a zero at all? From η = 1 − T_c/T_h, efficiency reaches 1 only if T_c = 0. The Kelvin statement forbids η = 1 for a cyclic engine, so T_c = 0 cannot be reached by any reservoir we can build — it is a limit. Extrapolating gas thermometers points to the same place: at constant volume, the pressure of a dilute gas falls linearly with Celsius temperature and extrapolates to zero pressure at −273.15 °C. Different gases, different amounts, same intercept. That convergence is the experimental face of absolute zero: the temperature at which a classical ideal gas would exert no pressure, and at which thermal motion is at its quantum minimum. Note carefully: atoms do not stop moving entirely at 0 K — quantum zero-point motion remains — and the third law of thermodynamics (a later sprint) says 0 K cannot be reached in any finite sequence of steps. You can approach it, asymptotically, at ever-increasing cost. Cooling records sit within billionths of a kelvin of zero, never at it.

> **Misconception:** "Negative temperatures are colder than absolute zero." In special systems with a bounded energy spectrum, such as inverted spin populations in lasers, the formal definition 1/T = dS/dU can give negative T. Those states are *hotter* than any positive temperature — heat flows from a negative-temperature system to a positive-temperature one. They are not below zero on the ordinary scale, and they do not let a Carnot engine beat its ceiling. For gases, engines, and everything in this sprint, T is positive.

> **Misconception:** "Temperature is average kinetic energy, full stop." For a monatomic ideal gas, (1/2)m⟨v²⟩ = (3/2)kT exactly, which is why the slogan survives. But temperature is defined for radiation, solids, spin systems, and chemical mixtures where that formula does not apply. The general definition, met properly in the statistical mechanics sprint, is through entropy: 1/T = (∂S/∂U) at fixed volume and composition. Kinetic energy is a special case, not the meaning.

The practical consequence you must internalise: **every thermodynamic formula uses absolute temperature**. Carnot efficiency, entropy changes Q/T, ideal-gas law pV = nRT, radiation laws — all kelvin. Temperature *differences* are the same in kelvin and Celsius (ΔT of 10 K equals 10 °C), so heat-capacity calculations Q = mcΔT work in either. Ratios and products demand kelvin. A quick sanity habit: if a temperature in a formula is below 100, ask whether it should really be near 300. Room temperature is about 300 K, body temperature 310 K, boiling water 373 K, a hot oven 500 K, molten steel near 1800 K, the Sun's surface about 5800 K. These anchors catch most unit slips.

## Worked checks

**Check 1 — defining a temperature by heats.** A reversible engine between boiling water (373.15 K) and an unknown reservoir absorbs 1000 J and rejects 800 J. Then T_unknown = 373.15 × 800/1000 = 298.5 K, about 25.4 °C. No thermometer fluid was consulted; the heat ratio *is* the temperature ratio. Real measurement this way is impractical, but it shows what the scale means.

**Check 2 — the Celsius trap, quantified.** Engine between 100 °C and 0 °C. Correct: η = 1 − 273.15/373.15 = 0.268. Celsius misuse: 1 − 0/100 = 1.00, claiming perfect conversion, a Kelvin violation. Whenever a calculation returns η near 1 for modest temperatures, suspect Celsius contamination.

**Check 3 — gas thermometer extrapolation.** A constant-volume gas thermometer reads pressure 100 kPa at 0 °C and 136.6 kPa at 100 °C. Pressure is proportional to absolute temperature: ratio 1.366 over 100 degrees implies zero pressure at 0 − 100/0.366 = −273 °C, matching absolute zero within rounding. Two calibration points and linearity locate the zero; that is the experimental backbone of the scale.

**Check 4 — cost of cold.** A Carnot refrigerator removing heat at T_c and dumping at 300 K has COP = T_c/(300 − T_c). At T_c = 270 K, COP = 9; at 150 K, COP = 1; at 30 K, COP = 0.11, so removing 1 W needs at least 9 W of work; at 3 K, COP = 0.010, removing 1 W needs at least 99 W. Real cryocoolers are far worse than Carnot. This is why liquid helium systems are expensive and why each factor of ten colder costs roughly a factor of ten more work per watt removed. Absolute zero is not forbidden by a wall; it is priced out of reach.

Temperature also sets the scale of thermal energy per particle, kT. At 300 K, kT = 4.14 × 10⁻²¹ J, or about 0.026 eV in the units of atomic physics. Chemical bonds are a few eV, which is why room-temperature thermal motion does not tear molecules apart, and why reactions with activation barriers of ~1 eV are slow without a catalyst or heating. Keep kT at 300 K ≈ 1/40 eV as a pocket number; it will recur in statistical mechanics and electronics.

## Calculation exercises

1. Convert to kelvin: −40 °C, 37 °C, 100 °C, 1000 °C. Convert 0 K, 77 K (liquid nitrogen), and 5800 K to Celsius.
2. A reversible engine between 500 K and an unknown T_c absorbs 600 J and rejects 360 J. Find T_c and η.
3. A reversible engine between an unknown T_h and 300 K has η = 0.40. Find T_h. If Q_h = 1000 J, find W and Q_c.
4. Show the Celsius error: compute η between 200 °C and 20 °C correctly and by the Celsius misuse. How large is the overestimate?
5. A gas thermometer at constant volume reads 80.0 kPa at 20 °C. What pressure at 100 °C? At what Celsius temperature would the (extrapolated) pressure be 40.0 kPa?
6. Compute the Carnot refrigerator COP for T_c = 250 K, 100 K, 10 K, 1 K, all dumping at 300 K. Work needed to remove 1.0 W at each?
7. Compute kT in joules and electron-volts at 300 K and at 3000 K. (k = 1.381 × 10⁻²³ J/K; 1 eV = 1.602 × 10⁻¹⁹ J.)
8. A reversible engine absorbs heat at 400 K and rejects at 200 K. A second reversible engine absorbs the rejected heat of the first at 200 K and rejects at 100 K. Find each efficiency and the overall efficiency from 400 K to 100 K. Compare with a single Carnot engine 400 K to 100 K.

## Essay prompts

1. Why does defining temperature through reversible-engine heat ratios give a scale independent of any working substance? What experimental fact makes this possible?
2. "Absolute zero is where all motion stops, and with good enough insulation we will reach it." Correct both halves of this sentence.
3. A student computes a Carnot efficiency of 0.92 between steam at 327 °C and a river at 27 °C and proposes a power station. Diagnose the error and give the correct ceiling and a realistic expectation.

## Solutions

1. 233.15 K; 310.15 K; 373.15 K; 1273.15 K. −273.15 °C; −196.15 °C; 5526.85 °C.
2. T_c = 500 × 360/600 = 300 K. η = 1 − 300/500 = 0.40. Check: W = 240 J, 240/600 = 0.40. Consistent.
3. 0.40 = 1 − 300/T_h gives T_h = 500 K. W = 400 J, Q_c = 600 J.
4. Correct: T_h = 473.15 K, T_c = 293.15 K, η = 1 − 293.15/473.15 = 0.380. Misuse: 1 − 20/200 = 0.90. Overestimate by 0.52, more than double the true ceiling. Any investment decision on the wrong number loses money.
5. p proportional to T: p₂ = 80.0 × 373.15/293.15 = 101.8 kPa. For 40.0 kPa: T = 293.15 × 0.5 = 146.6 K = −126.6 °C. (Real gases liquefy long before, which is why extrapolation, not direct reading, locates zero.)
6. COP = T_c/(300 − T_c): 250 K → 5.0, work 0.20 W; 100 K → 0.50, work 2.0 W; 10 K → 0.0345, work 29 W; 1 K → 0.00334, work 299 W. Each step colder multiplies the minimum work per watt removed. Real machines multiply further.
7. At 300 K: kT = 4.14 × 10⁻²¹ J = 0.0259 eV. At 3000 K: 4.14 × 10⁻²⁰ J = 0.259 eV. Ten times the temperature, ten times the thermal energy per particle; still below typical bond energies of a few eV, which is why flames ionise only slightly.
8. First: η₁ = 1 − 200/400 = 0.50. Second: η₂ = 1 − 100/200 = 0.50. Overall: start with Q at 400 K; first engine rejects 0.50Q, second rejects 0.50 × 0.50Q = 0.25Q; total work 0.75Q, overall η = 0.75. Single Carnot 400 K to 100 K: 1 − 100/400 = 0.75. Identical, as it must be: staging reversible engines gains nothing over one reversible engine between the extremes.

## Summary

Absolute temperature is defined so that Q_c/Q_h = T_c/T_h for any reversible engine, making the kelvin scale substance-independent with a true zero at −273.15 °C, approachable but unreachable. All thermodynamic ratios require kelvin; differences are the same in Celsius. You can now convert, define temperatures from heat ratios, and estimate the cost of cold. Forward: Topic 5 uses Q_rev/T to define entropy, the quantity whose increase is the second law in its most general form.
