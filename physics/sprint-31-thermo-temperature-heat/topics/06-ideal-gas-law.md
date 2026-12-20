# 6. The Ideal Gas Law

A motorcycle tyre checked on a cool morning reads lower pressure than after a hot ride. A sealed empty bottle taken from a cold room into the sun swells. A syringe with a capped tip resists compression, and the resistance grows sharply as volume shrinks. Gases are springy, expand to fill containers, and respond to temperature in a way solids do not. One equation captures the pattern well enough to design tyres, engines, compressors, and weather balloons, provided its limits are respected.

## State variables of a gas

A fixed amount of gas in equilibrium is described by **pressure** P, force per unit area, in pascals, Pa = N/m²; **volume** V in m³; **absolute temperature** T in kelvin; and **amount** n in moles. One **mole** contains Avogadro's number N_A ≈ 6.022×10²³ particles. Molar mass converts mass to moles: air about 29 g/mol, oxygen 32 g/mol, carbon dioxide 44 g/mol, water 18 g/mol.

Atmospheric pressure at sea level is about 101,325 Pa = 101.3 kPa = 1 atm. It equals the weight of air above each square metre. Weather changes it by a few percent; altitude reduces it strongly. **Gauge pressure** is pressure above atmospheric; **absolute pressure** is gauge plus atmospheric. Tyre gauges and most pressure gauges read gauge. Gas-law calculations need absolute. Forgetting the extra atmosphere is the classic tyre and compressor error.

## The law and its special cases

For an **ideal gas** — particles treated as points with no interactions except elastic collisions, a model good at low density and temperatures well above liquefaction —

$$P V = n R T$$

with **gas constant** R = 8.314 J/(mol·K). Equivalently P V = N k_B T, where N is particle number and Boltzmann constant k_B = R/N_A ≈ 1.381×10⁻²³ J/K.

Special cases are slices of the same law. At constant T, **Boyle's law**: P V = constant; halve volume, double pressure. At constant P, **Charles's law**: V/T = constant with T absolute; warming from 300 K to 330 K expands volume 10%, while Celsius numbers 27 to 57 would absurdly suggest doubling. At constant V, pressure is proportional to absolute T: the sealed tyre or bottle. At constant P and T, volume is proportional to n, **Avogadro's law**: equal volumes of ideal gases at same P, T contain equal numbers of molecules, whatever the gas.

**Standard conditions** need care because definitions vary. At 0 °C and 1 atm, one mole occupies V = R T/P = 8.314×273.15/101,325 ≈ 0.0224 m³ = 22.4 litres. At 25 °C and 1 atm it is about 24.5 litres. State conditions whenever quoting molar volume.

## Worked example 1: air in a room

A room 4 m by 3 m by 2.7 m has V = 32.4 m³. At 30 °C, T = 303 K, P = 101 kPa. n = P V/(R T) = 101,000×32.4/(8.314×303) ≈ 3272/2519 ≈ 1.30×10³ mol. Mass = 1300 × 0.029 ≈ 37.7 kg of air. That surprises people: the invisible air in a room weighs as much as a child. Density = 37.7/32.4 ≈ 1.16 kg/m³ at 30 °C, versus about 1.29 kg/m³ at 0 °C. Warm air is less dense at same pressure, which drives convection and chimney draft, Topic 8.

Check by molar volume: at about 30 °C one mole is near 24.9 litres, so 32,400 litres hold about 1300 mol. Consistent.

## Worked example 2: tyre pressure and temperature

A tyre gauge reads 220 kPa at 20 °C, T₁ = 293 K. Absolute pressure P₁ = 220 + 101 = 321 kPa. Riding heats the air to 50 °C, T₂ = 323 K, volume roughly constant. P₂ = P₁ T₂/T₁ = 321×323/293 ≈ 354 kPa absolute, so gauge reads about 253 kPa. Rise of about 33 kPa, roughly 15% on the gauge.

If a student wrongly uses gauge pressure in the ratio, P₂ gauge = 220×323/293 ≈ 243 kPa, underestimating. If they use Celsius, 220×50/20 = 550 kPa, nonsense. Two rules prevent both: absolute pressure, absolute temperature. Also note volume is not perfectly constant and air leaks slowly; the model gives the main effect, measurement gives the rest. Never bleed a hot tyre down to the cold specification; it will be underinflated when cold.

## Density and buoyancy form

Rewrite the law with n = m/M, M molar mass: P V = (m/M) R T, so density ρ = m/V = P M/(R T). At fixed pressure, density falls as 1/T. Hot-air balloons, thermal updrafts over hot ground, and smoke rising all use this. A 10 K warming near 300 K cuts density about 3.3%, enough for strong convection over large volumes.

Mixtures: **Dalton's law** says total pressure is sum of partial pressures, each gas contributing as if alone in the volume. Humid air pressure is dry-air partial pressure plus water-vapour partial pressure. That matters for evaporation limits, engine intake, and diving. Oxygen partial pressure, not percentage alone, decides breathing at altitude: percentage stays about 21%, total pressure falls, so oxygen partial pressure falls.

## Real gases and limits

Real molecules have size and attract each other. At high pressure, finite molecular volume makes pressure higher than ideal; at low temperature near condensation, attraction makes it lower and eventually liquid forms. The van der Waals equation patches both effects with two constants per gas. For air near atmospheric pressure and room temperature, ideal law is accurate to well under 1%. For a scuba tank at 200 atm, a refrigerant near condensation, or steam tables for power plants, use real-gas data. Model choice is an engineering decision: state density and temperature regime, estimate error, then compute.

> **Misconception:** "Gas pressure is caused by molecules repelling each other, and heating a sealed gas creates more molecules." Pressure comes from molecular collisions with walls; ideal molecules do not repel at distance. Heating a sealed rigid container raises molecular speeds and collision rate and force, so pressure rises at fixed n and V. Amount changes only if gas enters, leaves, or reacts.

## Exercises

1. Find n and mass of air in a 0.50 m³ tank at 200 kPa absolute and 27 °C. M = 29 g/mol.
2. A gas at 100 kPa, 2.0 litres, 300 K is compressed isothermally to 0.50 litres. Final pressure?
3. A balloon volume 5.0 litres at 20 °C warms to 40 °C at constant pressure. Final volume? What wrong answer does Celsius give?
4. Tyre gauge 200 kPa at 25 °C; air cools to 5 °C overnight, volume constant. New gauge reading? Use atmospheric 101 kPa.
5. Density of carbon dioxide at 100 kPa and 300 K. M = 44 g/mol. Compare with air density at same conditions, M = 29.
6. A 10 litre vessel holds 0.40 mol gas at 350 K. Pressure? If temperature doubles at constant volume, pressure?
7. Weather balloon: 1.0 m³ at ground, 101 kPa, 300 K. At altitude pressure 30 kPa, temperature 240 K, same n. Volume?
8. A room's air is heated from 20 °C to 30 °C at constant pressure, some air escaping. Fraction of moles remaining? If sealed rigid instead, pressure change factor?

## Solutions

1. T = 300 K. n = 200,000×0.50/(8.314×300) = 100,000/2494 ≈ 40.1 mol. Mass ≈ 40.1×0.029 ≈ 1.16 kg.
2. Boyle: P₂ = P₁V₁/V₂ = 100×2.0/0.50 = 400 kPa.
3. T₁ = 293 K, T₂ = 313 K. V₂ = 5.0×313/293 ≈ 5.34 litres. Celsius ratio 40/20 would give 10 litres, wildly wrong.
4. P₁ absolute = 301 kPa at 298 K. At 278 K, P₂ = 301×278/298 ≈ 281 kPa absolute, gauge about 180 kPa. A cold-morning drop of about 20 kPa.
5. ρ = P M/(R T) = 100,000×0.044/(8.314×300) ≈ 1.76 kg/m³. Air: 100,000×0.029/2494 ≈ 1.16 kg/m³. CO₂ is denser, pools in pits and cellars, a real safety hazard.
6. P = n R T/V = 0.40×8.314×350/0.010 ≈ 116,000 Pa = 116 kPa. Doubling T at constant V doubles P to about 233 kPa.
7. V₂ = V₁(P₁/P₂)(T₂/T₁) = 1.0×(101/30)×(240/300) ≈ 2.69 m³. Pressure drop expands it despite cooling.
8. At constant P, V fixed by room, n proportional to 1/T: n₂/n₁ = 293/303 ≈ 0.967, about 3.3% escapes. Sealed rigid: P₂/P₁ = 303/293 ≈ 1.034, pressure rises 3.4%.

## Essay prompts

1. Explain to a motorcyclist why tyre pressure is specified cold, using absolute pressure and kelvin, with numbers.
2. Why does hot air rise if individual molecules move in all directions? Use density from the gas law and buoyancy, not slogans.
3. When is the ideal-gas model good enough and when is it dangerous? Give one case of each and the physical reason.

## Summary

Ideal gases obey P V = n R T with absolute pressure and kelvin temperature. Boyle, Charles, Gay-Lussac, and Avogadro laws are constant-variable slices. Density is P M/(R T), partial pressures add, and real-gas corrections matter at high pressure or near condensation.

What you can now do: compute amounts, densities, tyre and balloon changes, and spot gauge-versus-absolute and Celsius-versus-kelvin errors before they happen.

Forward link: Topic 7 returns to solids and liquids, which expand far less than gases but with large forces when constrained (thermo-temperature-heat).
