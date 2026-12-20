# 1. Temperature, Scales, and Thermometers

At noon in an equatorial town a metal gate in the sun feels much hotter than a wooden bench beside it, although both have sat in the same air for hours. Your hand is not a thermometer. It senses how fast energy leaves your skin, and metal conducts that energy away or into you faster than wood. Physics therefore needs a definition of temperature that does not depend on one person's hand, one material, or whether something feels hot. This sprint builds that definition, then uses it for heat, gases, expansion, and heat transfer. It is the entry to thermodynamics: the physics of energy, equilibrium, engines, refrigerators, and why some processes cannot run backwards.

## What temperature is, operationally

**Temperature** is the property that decides the direction of spontaneous energy transfer between objects in thermal contact: energy flows from higher temperature to lower temperature until the temperatures equalise. That operational statement comes first because it is testable. The microscopic picture, developed properly in the kinetic-theory sprint, is that temperature measures the average microscopic kinetic energy scale of particles in equilibrium. For an ideal gas, (1/2)m times mean square speed equals (3/2)k_B T per particle. Do not turn that into a universal slogan for every solid and liquid, where potential energy between atoms also matters. It is a good scale picture, not the whole definition.

Temperature is **intensive**: cut a uniform block of iron at 80 °C in half and each half is still at 80 °C. Mass and internal energy halve; temperature does not. This distinction will matter constantly. A bathtub of warm water can contain far more internal energy than a tiny spark at 1000 °C, while the spark is unquestionably at the higher temperature.

A **thermometer** is a device with a measurable property that changes reproducibly with temperature: length of a liquid column, electrical resistance, voltage at a junction, pressure of a fixed volume of gas, or emitted infrared radiation. The thermometer must come into equilibrium with what it measures, and it must be small enough not to change the object's temperature appreciably. Sticking a large cold metal probe into a thimble of hot water measures the compromise the two reach, not the water's original temperature.

## Celsius, kelvin, Fahrenheit

The **Celsius scale** sets 0 °C near the freezing point of water and 100 °C near its boiling point at standard atmospheric pressure. The **kelvin**, symbol K, is the SI unit. Its zero is **absolute zero**, the lower limit of temperature, and its degree size equals the Celsius degree:

$$T(K) = T(°C) + 273.15$$

No degree sign is used with kelvin: write 300 K, not 300 °K. Absolute zero is −273.15 °C. Ordinary matter cannot be cooled below it; approaching it gets progressively harder, a point the third law of thermodynamics formalises later.

The **Fahrenheit scale**, still used in the United States and in some equipment manuals, has smaller degrees:

$$T(°F) = (9/5)T(°C) + 32$$
$$T(°C) = (5/9)[T(°F) - 32]$$

The 32 is an offset, not a conversion factor to apply to temperature differences. A difference of 10 °C is a difference of 10 K and of 18 °F. Confusing a temperature with a temperature difference is the most common scale error, and it corrupts expansion and calorimetry calculations where only ΔT appears.

| Situation | °C | K | °F |
|---|---|---|---|
| Absolute zero | −273.15 | 0 | −459.67 |
| Ice-water equilibrium | 0 | 273.15 | 32 |
| Cool room | 20 | 293.15 | 68 |
| Hot afternoon | 35 | 308.15 | 95 |
| Human body, typical | 37 | 310.15 | 98.6 |
| Boiling water, 1 atm | 100 | 373.15 | 212 |

## Worked example 1: conversions and differences

Convert 35 °C: T = 35 + 273.15 = 308.15 K. In Fahrenheit, (9/5)(35) + 32 = 63 + 32 = 95 °F. Check by landmarks: 30 °C is 86 °F and each extra Celsius degree adds 1.8 °F, so 5 degrees add 9 °F, giving 95 °F. Consistent.

Now suppose water warms from 25 °C to 85 °C. ΔT = 60 °C = 60 K. In Fahrenheit the endpoints are 77 °F and 185 °F, a difference of 108 °F = 60 × 1.8. If a formula needs ΔT in kelvin, use 60, never 60 + 273.15. If a formula needs absolute T, as the ideal-gas law and radiation law do, use kelvin with the offset included. That single decision — difference or absolute? — should be made explicitly in every problem this sprint.

## Kinds of thermometer

A **liquid-in-glass thermometer** uses thermal expansion of alcohol or, historically, mercury. It is simple and needs no power, but it is slow, fragile, and reads only where it is. A **bimetallic strip** bonds two metals with different expansion coefficients; heating bends the strip, moving a pointer or opening a thermostat contact. Bakery ovens, old air-conditioner thermostats, and thermal cut-outs use versions of it.

A **thermocouple** joins two different conductors. The junction voltage depends on the temperature difference between the measuring junction and a reference junction. It is cheap, fast, robust, and works over a huge range, which is why kilns, engines, and industrial controllers use it. Its weakness is small voltage and the need for reference compensation. A **resistance thermometer (RTD)**, often platinum Pt100, uses resistance rising predictably with temperature: 100 Ω at 0 °C, about 138.5 Ω at 100 °C. It is accurate and stable, but slower and more expensive than a thermocouple.

An **infrared thermometer** infers temperature from emitted radiation. It is excellent for a moving belt, a hot bearing you cannot touch, or scanning an electrical panel. It is easily fooled by shiny surfaces, which emit weakly and reflect radiation from elsewhere. Pointing it at polished aluminium and trusting the number is a classic maintenance error. Emissivity, Topic 8, is the correction factor, and guessing it badly gives a precise-looking wrong answer.

## Calibration and fixed points

A thermometer is only as good as its calibration: comparison against known temperatures. Ice-water mixture, well stirred with excess ice, is a practical 0 °C point. Boiling water is 100 °C only at standard pressure, 101.325 kPa. At altitude, pressure is lower and water boils cooler; in a pressure cooker it boils hotter. That is why boiling point is a pressure-dependent reference, while a properly made ice point is forgiving. Modern temperature scales are defined through fixed physical constants and reproducible fixed points, but the workshop rule survives: check the sensor at a known temperature before blaming the process.

> **Misconception:** "Temperature is how much heat an object contains, and cold flows into things." Both halves fail. Temperature is intensive and does not measure stored energy; Topic 3 separates temperature, heat, and internal energy. And there is no substance called cold that flows. Energy transfers from hotter to colder. A cold drink warms because energy enters it from the room, not because cold leaks out, although everyday language will keep saying otherwise.

## Worked example 2: choosing an instrument

You must check three things in a small bakery: dough proofing near 28 °C, oven air near 220 °C, and whether a motor bearing is overheating. For dough, a clean probe thermometer or RTD in the dough mass is right; infrared reads only the surface, which evaporation cools. For oven air, a thermocouple rated well above 220 °C, placed away from direct element radiation, reads air temperature; a shiny tray's infrared reading would mix emission and reflection. For the bearing, infrared scanning is ideal for finding the hot one among many, then confirm with a contact probe if the decision is expensive. Same quantity, three instruments, chosen by range, contact, speed, and what failure would cost.

Check the oven number in other scales: 220 °C = 493.15 K = 428 °F. A recipe written as 425 °F is therefore about 218 °C, close enough for bread, not identical. Unit literacy prevents a burnt batch.

## Exercises

1. Convert 40 °C to kelvin and Fahrenheit. Convert 68 °F to Celsius and kelvin.
2. A freezer is at −18 °C. Give kelvin and Fahrenheit. How many kelvin below a 32 °C room is it?
3. Water cools from 90 °C to 30 °C. State ΔT in °C, K, and °F (as a difference). Why is adding 273.15 wrong here?
4. At what temperature do Celsius and Fahrenheit readings coincide? Solve algebraically.
5. A Pt100 reads about 107.8 Ω. Using 100 Ω at 0 °C and 0.385 Ω per °C, estimate temperature.
6. A thermocouple system has an error of 2 °C at oven temperature 230 °C. Express the temperature in kelvin and the error as a percentage of absolute temperature.
7. Rank by temperature and separately by likely internal energy: a 1 g spark at 1000 °C, 50 kg of water at 40 °C, 1 kg of ice at 0 °C. Justify the second ranking qualitatively.
8. A recipe says bake at 350 °F. Convert to Celsius. A second recipe says 180 °C; which is hotter, and by how many Celsius degrees?

## Solutions

1. 40 °C = 313.15 K; (9/5)(40)+32 = 104 °F. 68 °F: (5/9)(36) = 20 °C = 293.15 K.
2. −18 °C = 255.15 K; (9/5)(−18)+32 = −0.4 °F, about 0 °F. Difference from 32 °C is 50 K.
3. ΔT = −60 °C = −60 K; magnitude 60 degrees, equal to 108 °F difference. The offset cancels in a difference; adding it would invent a 333 K change.
4. Set x = (9/5)x + 32, so −(4/5)x = 32 and x = −40. Both read −40.
5. ΔR = 7.8 Ω; ΔT ≈ 7.8/0.385 ≈ 20.3 °C. About 20 °C.
6. 230 °C = 503.15 K. 2/503 ≈ 0.0040, about 0.40%. Note the same 2 °C error is a larger fraction of a Celsius reading, which is why percentages need absolute scales.
7. Temperature: spark, then water, then ice. Internal energy: the 50 kg water almost certainly holds far more than the 1 g spark despite lower temperature; ice versus spark depends on reference state, but mass dominates the practical point. Temperature alone does not rank stored energy.
8. (5/9)(350−32) = (5/9)(318) ≈ 176.7 °C. The 180 °C recipe is hotter by about 3.3 °C.

## Essay prompts

1. Explain to a shopkeeper why the metal gate feels hotter than the wooden bench at the same temperature, and why that makes skin a bad thermometer but a good burn alarm.
2. Why must gas-law and radiation formulas use kelvin while calorimetry usually needs only ΔT? Give one numerical disaster from mixing them up.
3. Choose a thermometer for a freezer, a kiln, and a shiny aluminium sheet. Defend each choice by range, contact, and failure mode.

## Summary

Temperature decides the direction of spontaneous energy transfer and is intensive. Kelvin is absolute, with the same degree size as Celsius: T(K) = T(°C) + 273.15. Fahrenheit differs in both offset and degree size, so differences convert by 9/5 with no offset. Thermometers exploit expansion, resistance, junction voltage, or radiation, and each has a failure mode.

What you can now do: convert temperatures and temperature differences without mixing them, and choose and sanity-check a thermometer for a real job.

Forward link: Topic 2 states the zeroth law, which is why a thermometer reading means anything at all (thermo-temperature-heat).
