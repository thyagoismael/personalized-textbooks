# Topic 7 — Cryogenics: An Introduction

Cooling an experiment far below room temperature suppresses thermal noise, enables superconductivity, freezes out unwanted processes, and reveals quantum behaviour hidden by thermal agitation. Cryogenics is the technology of reaching and holding such temperatures: liquid nitrogen at 77 K, liquid helium at 4.2 K, and, with further stages, millikelvin temperatures near absolute zero. The physics is thermodynamics under unforgiving accounting. Every watt leaking into a cold space must be removed by a refrigerator whose efficiency collapses as temperature falls, so cryogenic design is mostly the art of keeping heat out.

## Temperature scales and cryogens

Room temperature is about 300 K. **Liquid nitrogen** boils at 77 K at atmospheric pressure; it is cheap, widely available, and suffices for many purposes: cooling infrared detectors, trapping vapours in vacuum systems, demonstrating superconductors with transition temperatures above 77 K, and precooling apparatus bound for lower temperatures. **Liquid helium-4** boils at 4.2 K and is the workhorse for superconducting magnets and low-temperature physics. Pumping on liquid helium reduces its boiling point, reaching about 1 K. Helium-3 boils at 3.2 K and, pumped, reaches about 0.3 K. Below that, dilution refrigerators, exploiting the mixing of helium-3 and helium-4, reach a few millikelvin, and adiabatic demagnetisation reaches lower still for specialised work. Each decade of temperature costs disproportionately more effort, which is why the first design question is always: how cold does the physics actually require?

Latent heats set consumption. Vaporising liquid nitrogen absorbs about 199 kJ per kilogram, and its density is about 0.81 kg per litre, so one litre absorbs roughly 160 kJ as it boils. A heat leak of 1.0 W delivers 86.4 kJ in one day and therefore boils about 0.54 litres per day. Liquid helium absorbs far less: latent heat about 20.9 kJ per kilogram at density about 0.125 kg per litre gives only about 2.6 kJ per litre. The same 1.0 W leak boils roughly 33 litres of liquid helium per day. That sixtyfold difference is why helium systems are engineered obsessively against heat leak, why nitrogen shields intercept heat before it reaches helium, and why helium is recovered and reliquefied where possible.

## Heat leaks: conduction, radiation, and gas

Heat reaches a cold stage by three routes. **Conduction** through supports, wires, and plumbing follows Fourier's law: power equals thermal conductivity times cross-sectional area times temperature difference, divided by length. Thin, long, low-conductivity supports — stainless steel rather than copper, thin-walled tubes, composite straps — cut conduction, at the cost of mechanical stiffness and of electrical resistance in leads. Every wire into a cryostat is a heat leak with a signal attached; choosing wire material and gauge balances electrical against thermal requirements, and superconducting leads, carrying current without resistance below their transition, break the trade where applicable.

**Radiation** follows the Stefan–Boltzmann law, power proportional to emissivity, area, and the difference of fourth powers of temperature. A surface at 300 K radiates about 459 W per square metre as a blackbody; at 77 K, about 2.0 W per square metre; at 4.2 K, negligibly. Hence the nested-shield architecture: a nitrogen-cooled shield at 77 K intercepts room-temperature radiation, reducing the load on the helium stage by more than two hundredfold, and polished low-emissivity surfaces and multilayer insulation — many reflective layers in vacuum — cut radiation further. **Gas conduction** is suppressed by vacuum insulation, Topic 6: the cryostat is a vacuum vessel, and loss of insulating vacuum is a classic failure, announcing itself by rapidly rising boil-off.

$$ P = ε σ A (Thot⁴ − Tcold⁴) $$

The refrigerator's burden grows as temperature falls. An ideal Carnot refrigerator removing heat Q at cold temperature Tc and rejecting at Th needs work at least Q × (Th − Tc)/Tc. Removing 1.0 W at 4.2 K to a 300 K room ideally requires about 70 W of work; real machines need far more, commonly hundreds of watts to kilowatts per watt of cooling at helium temperature. At 77 K the ideal factor is only about 2.9. Cooling power is therefore specified at a temperature, and a cooler delivering watts at 77 K may deliver milliwatts at 4 K. Closed-cycle cryocoolers, which recirculate helium gas through a compressor, avoid liquid cryogen handling and suit many instruments, at the cost of vibration, cost, and limited cooling power at the lowest temperatures.

## Thermometry and thermal contact

Measuring low temperature uses sensors calibrated for the range: platinum resistance thermometers work well down to about 30 K and lose sensitivity below; silicon diodes serve from room temperature to a few kelvin; germanium and ruthenium-oxide resistors, and Cernox-type sensors, cover helium temperatures and below with good sensitivity and magnetic-field tolerance varying by type. Topic 1's lessons apply with force: self-heating matters acutely where thermal links are weak and heat capacities tiny, so excitation currents shrink as temperature falls. A thermometer measures its own temperature; if its thermal contact to the sample is poor, or its leads conduct heat to it, it reports a fiction with many digits.

Thermal contact itself becomes difficult at low temperature. Heat capacities plummet, so tiny heat inputs swing temperatures; thermal boundary resistance between materials grows; greases freeze, though some remain useful, and clamped joints with soft metal foils such as indium improve contact. Cooling a sample is not the same as the refrigerator reaching temperature: the sample, its mount, and its wiring must all arrive, and equilibration can take hours. Experiments that ignore this measure their own cooldown transients.

Safety is specific and non-negotiable. Cryogenic liquids cause cold burns and embrittle materials; nitrogen and helium are odourless asphyxiants that displace oxygen without warning, so ventilation and oxygen monitoring matter where large volumes boil. Sealed containers of cryogen are pressure bombs as they warm: one litre of liquid nitrogen becomes roughly 700 litres of gas at room conditions, and relief paths must never be blocked. Quenching superconducting magnets boil helium rapidly. These hazards are managed by procedure and design, not by care alone.

Cooldown and warmup are operations in their own right. Cooling too fast stresses joints between materials of different thermal contraction and can crack samples, seals, and solder joints; warming a sealed cold volume without relief is the pressure hazard already noted. Residual gas condensing on cold surfaces during cooldown can also insulate or contaminate the experiment, so purging with dry gas and pumping before cooling are standard preparation. Planning the thermal cycle, not only the steady state, is part of competent cryogenic design.

> **Misconception:** Colder is simply better, and a refrigerator rated by its lowest temperature will cool any apparatus to that temperature. Cooling power at the working temperature, heat leaks through every support and wire, radiation shielding, and thermal contact decide what temperature a real sample reaches and holds. An unloaded refrigerator reaching 3 K may hold a poorly shielded experiment at 30 K. Specify the load, then the temperature.

## Worked examples

**Example 1 — Boil-off.** A nitrogen dewar has heat leak 2.0 W. Daily energy input is 2.0 × 86400 = 172800 J, about 173 kJ. At roughly 160 kJ absorbed per litre boiled, consumption is about 1.1 litres per day. The same leak into liquid helium, at about 2.6 kJ per litre, would boil about 66 litres per day. Shielding the helium stage with nitrogen is not refinement; it is survival.

**Example 2 — Radiation shielding.** A helium vessel of area 0.50 m² faces a 300 K wall with effective emissivity 0.050. Radiative load is 0.050 × 5.67 × 10⁻⁸ × 0.50 × 300⁴. Since 300⁴ = 8.1 × 10⁹, the load is about 11 W — catastrophic for helium. Interposing a 77 K shield: 77⁴ ≈ 3.5 × 10⁷, and the load becomes 0.050 × 5.67 × 10⁻⁸ × 0.50 × 3.5 × 10⁷ ≈ 0.050 W. The shield buys a factor of more than two hundred.

**Example 3 — Carnot cost.** Removing 0.10 W at 4.2 K with rejection at 300 K needs ideal work 0.10 × (300 − 4.2)/4.2 ≈ 7.0 W. At a realistic overall efficiency of a few percent of Carnot, electrical input is hundreds of watts. The same 0.10 W at 77 K needs ideal work 0.10 × (300 − 77)/77 ≈ 0.29 W. Temperature is bought at steeply rising price.

## Exercises

1. A liquid nitrogen bath absorbs a steady 5.0 W. Using about 160 kJ per litre, estimate litres boiled per day.
2. Compare blackbody radiative flux at 300 K and 77 K using σ = 5.67 × 10⁻⁸ W per square metre per kelvin to the fourth. What ratio results?
3. A stainless support rod of cross-section 1.0 cm² and length 0.20 m connects 300 K to 77 K. Taking average thermal conductivity 10 W per metre per kelvin, estimate conducted power. How does halving the cross-section change it?
4. Ideal Carnot work to remove 1.0 W at 77 K, rejecting at 300 K? Compare with 1.0 W at 4.2 K.
5. One litre of liquid nitrogen produces roughly 700 litres of gas at room temperature and pressure. A sealed 10 litre vessel contains 1.0 litre of liquid and warms fully. Estimate the pressure, in atmospheres, if nothing escapes. State the safety conclusion.
6. Why does thermometer self-heating become more serious at low temperature even at the same excitation power?

### Solutions

1. Energy per day = 5.0 × 86400 ≈ 432 kJ. Litres per day ≈ 432/160 ≈ 2.7 litres per day.
2. Flux at 300 K: 5.67 × 10⁻⁸ × 8.1 × 10⁹ ≈ 459 W per square metre. At 77 K: 5.67 × 10⁻⁸ × 3.5 × 10⁷ ≈ 2.0 W per square metre. Ratio about 230, the fourth power of 300/77.
3. Power = kAΔT/L = 10 × 1.0 × 10⁻⁴ × 223/0.20 ≈ 1.1 W. Halving cross-section halves conduction, to about 0.56 W, at reduced stiffness.
4. At 77 K: work = 1.0 × (300 − 77)/77 ≈ 2.9 W ideal. At 4.2 K: 1.0 × (300 − 4.2)/4.2 ≈ 70 W ideal, about twenty-four times more, before real-machine inefficiency.
5. Gas that would occupy 700 litres at one atmosphere confined to about 10 litres reaches roughly 70 atmospheres. Sealed cryogen containers must have unobstructed pressure relief; a blocked vent converts a dewar into a bomb.
6. Thermal links weaken and heat capacities fall at low temperature, so the same dissipated power produces a larger temperature rise of the sensor above the sample, and the sample itself is more easily warmed. Excitation must fall with temperature.

## Essay prompts

1. Design the thermal architecture of an experiment to be held near 4 K: discuss shields, supports, wiring, vacuum insulation, and cooling power, with order-of-magnitude estimates of each heat leak.
2. Compare liquid cryogens with closed-cycle cryocoolers for a laboratory instrument: temperature reach, cooling power, vibration, operating cost, safety, and failure modes.
