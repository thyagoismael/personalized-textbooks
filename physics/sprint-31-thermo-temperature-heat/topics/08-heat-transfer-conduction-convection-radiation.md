# 8. Heat Transfer: Conduction, Convection, and Radiation

A roof in an equatorial town at midday can make the room below feel like an oven even with windows open. Energy arrives from the Sun across vacuum, heats the tiles, conducts through the ceiling, and warms air that then circulates. Three mechanisms are chained together, and fixing the room means attacking the right link: reflective surface, insulation, ventilation, or shade. This topic gives first quantitative models for each mechanism. A later sprint on heat transfer and the heat equation goes deeper; here, order-of-magnitude competence is the goal.

## Conduction: through matter, no bulk motion

**Conduction** is energy transfer through a material by molecular interaction, without bulk flow of the material. For a flat slab in steady state, **Fourier's law** in simple form:

$$P = k A ΔT / d$$

P is power in watts, A area, d thickness, ΔT temperature difference across the slab, and **k** thermal conductivity in W/(m·K). Metals conduct well: copper about 400, aluminium 237, steel about 50. Building materials poorly: concrete about 1.0, brick 0.7, wood 0.15, insulation foam 0.03, still air 0.026. That is why insulation is mostly trapped air, and why a metal spoon in hot soup burns fingers while a wooden spoon does not.

Define **thermal resistance** for a slab: R_th = d/(k A), so P = ΔT/R_th, analogous to Ohm's law with temperature difference as voltage and power as current. Layers in series add resistances. Doubling thickness halves conduction; doubling area doubles it. Windows, thermal bridges through concrete columns, and gaps that let air bypass insulation often dominate a wall's real performance. The weakest parallel path wins.

## Worked example 1: wall and insulation

A wall area 10 m², concrete 0.15 m thick, k = 1.0, inside-outside ΔT = 8 K. P = 1.0×10×8/0.15 ≈ 533 W leaking through. Add 0.050 m foam, k = 0.030, in series. Resistances: concrete d/(kA) = 0.15/(1.0×10) = 0.015 K/W. Foam: 0.050/(0.030×10) ≈ 0.167 K/W. Total ≈ 0.182 K/W. P = 8/0.182 ≈ 44 W. Twelve times less. The thin foam dominates resistance because k is thirty times smaller. Check limits: if foam thickness went to zero, P returns to 533 W; if k approached zero, P approaches zero. Formula behaves correctly.

Note direction: in an equatorial town the leak is usually inward by day. Insulation slows both directions; it does not care which side is hot. Ventilation and shading decide what temperature the outer surface reaches in the first place.

## Convection: carried by moving fluid

**Convection** is energy transport by bulk motion of liquid or gas. **Natural convection**: warm fluid expands, density falls, buoyancy lifts it; cool fluid sinks. **Forced convection**: a fan or pump drives flow. Surface transfer is modelled by **Newton's cooling law**:

$$P = h A (T_surface − T_fluid)$$

where **h**, heat-transfer coefficient in W/(m²·K), is not a material constant. It depends on flow speed, geometry, and fluid: still air about 5–10, windy air 25–100, water much higher, boiling and condensing higher still. Blowing on soup raises h and also speeds evaporation. A fan does not cool air; it raises h between skin and air and speeds sweat evaporation. If air is hotter than skin and humidity blocks evaporation, a fan can heat you faster. Physics, not comfort marketing.

Newton's law also gives exponential cooling of a lumped object: dT/dt proportional to −(T − T_environment), time constant τ = m c/(h A). Large mass, small area, small h: slow cooling, a full pot. Small mass, large area: fast, a thin sheet. Topic 2's settling thermometer was this model.

## Radiation: no medium needed

Every surface above absolute zero emits electromagnetic radiation. **Stefan-Boltzmann law** for emitted power:

$$P_emit = ε σ A T⁴$$

T is absolute temperature, σ = 5.67×10⁻⁸ W/(m²·K⁴), and **emissivity** ε, between 0 and 1, measures how well the surface emits compared with a perfect blackbody. Matte black paint ε near 0.95; polished aluminium ε near 0.05. Net radiative exchange with surroundings at T_surr is

$$P_net = ε σ A (T⁴ − T_surr⁴)$$

positive when the object loses energy. The T⁴ dependence is fierce: doubling absolute temperature multiplies emission by 16. At 300 K, σT⁴ ≈ 459 W/m². That sounds large, but surroundings radiate back almost as much; net flow depends on the difference. A person, area about 1.8 m², skin and clothing near 305 K in a 300 K room, ε about 0.95, net loss roughly 0.95×5.67×10⁻⁸×1.8×(305⁴−300⁴) ≈ 55 W. Comparable to conduction and convection losses; radiation is never negligible at room temperature.

Sunlight is radiation from a 5800 K surface, diluted by distance to about 1000 W/m² at ground on a clear midday. A dark roof absorbs most of it; a white or reflective roof absorbs far less. Absorptivity for solar wavelengths and emissivity for infrared are related but not identical for selective surfaces, which is how a surface can reflect sunlight yet emit infrared well. Shade is simplest: stop the 1000 W/m² before it becomes a hot surface.

## Worked example 2: roof energy budget

A 40 m² roof receives 900 W/m² solar. Dark tiles absorb 85%: absorbed power ≈ 0.85×900×40 = 30,600 W, 30.6 kW. White coating absorbs 25%: about 9.0 kW. Difference about 21.6 kW at the surface, before re-radiation, convection to outside air, and conduction inward split the absorbed energy. Not all absorbed power enters the house; hot tiles radiate and convect much of it back outside. But surface temperature, and therefore inward conduction, drops sharply with reflectance. This is why white roofs work in hot climates and why the same measure is minor in a cloudy cold climate where solar input is small and heating dominates.

Check scale: 30 kW is twenty kettles. Solar input dwarfs internal gains from people, about 100 W each, and appliances. In hot-climate building, envelope and shade first, air conditioner second. Sizing cooling before fixing the roof is buying electricity to fight the Sun.

> **Misconception:** "Insulation keeps cold in, shiny surfaces are always cooler, and radiation only matters for hot glowing things." Insulation resists heat flow either direction; there is no cold substance to keep. Shiny low-ε surfaces emit poorly, so a shiny hot pipe stays hot longer and fools infrared thermometers, while a shiny roof reflects sunlight and stays cooler: wavelength and direction matter. Radiation at 300 K is hundreds of watts per square metre gross; net exchange matters whenever temperatures differ.

## Choosing the dominant mechanism

Estimate all three, keep the largest, refine if close. Conduction through solids with Fourier's law. Convection at surfaces with h values honestly chosen for flow conditions. Radiation with absolute temperatures and emissivity, never Celsius in T⁴. Vacuum eliminates conduction and convection, leaving radiation, which is why vacuum flasks are silvered and why spacecraft thermal design is radiation engineering. In air at room temperature all three often compete; in furnaces radiation dominates; in liquids convection usually beats conduction, which is why stirring a pot evens temperature.

## Exercises

1. Heat conduction through 2.0 m² glass, d = 4 mm, k = 1.0, ΔT = 10 K. Power? Why are double panes better if glass is thin?
2. A wall 12 m²: brick 0.20 m, k = 0.70, plus foam 0.040 m, k = 0.030, in series, ΔT = 9 K. Find resistances and power.
3. Newton cooling: h = 8 W/(m²·K), A = 0.50 m², surface 60 °C, air 30 °C. Power? If wind raises h to 30, power?
4. A 1.0 kg water mass, c = 4186, in a pot area 0.080 m², h = 10. Estimate cooling time constant τ = m c/(h A). Meaning?
5. Blackbody emission per square metre at 300 K and at 600 K. Ratio? Use σ = 5.67×10⁻⁸.
6. Net radiation from 1.0 m², ε = 0.90, surface 350 K, surroundings 300 K. Power lost?
7. Solar 1000 W/m² on 20 m² roof. Absorbed power for absorptivity 0.90 versus 0.30. Difference in kW?
8. A vacuum flask has silvered walls and vacuum gap. Which mechanisms does each feature attack, and what remains?

## Solutions

1. P = 1.0×2.0×10/0.004 = 5000 W by glass conduction alone, showing single glass is a poor insulator; real windows are limited also by surface convection films. Double panes trap still air or gas, low k, and add resistances in series; the air gap, not extra glass, does the work.
2. R_brick = 0.20/(0.70×12) ≈ 0.0238 K/W. R_foam = 0.040/(0.030×12) ≈ 0.111 K/W. Total ≈ 0.135 K/W. P = 9/0.135 ≈ 67 W.
3. Still air: P = 8×0.50×30 = 120 W. Wind: 30×0.50×30 = 450 W. Same temperatures, nearly four times the loss; h is a flow property.
4. τ = 4186/(10×0.080) = 4186/0.80 ≈ 5230 s, about 1.45 hours. Temperature difference to environment decays by factor e each τ, roughly, if h and area stay constant.
5. At 300 K: 5.67×10⁻⁸×300⁴ ≈ 459 W/m². At 600 K: 5.67×10⁻⁸×600⁴ ≈ 7348 W/m². Ratio 16, as T⁴ predicts.
6. P = 0.90×5.67×10⁻⁸×1.0×(350⁴−300⁴). 350⁴ ≈ 1.501×10¹⁰, 300⁴ = 0.81×10¹⁰, difference 0.691×10¹⁰. P ≈ 0.90×5.67×10⁻⁸×6.91×10⁹ ≈ 353 W.
7. Dark: 0.90×1000×20 = 18,000 W. Light: 0.30×1000×20 = 6000 W. Difference 12 kW absorbed at the surface.
8. Vacuum removes conduction and convection across the gap. Silvering lowers emissivity, cutting radiation. Remaining losses: neck and stopper conduction, residual gas, radiation through imperfect coating. Hence flasks work for hours, not forever.

## Essay prompts

1. Design a cooler room near the equator without air conditioning: rank shade, white roof, insulation, ventilation, and thermal mass by mechanism and estimated effect.
2. Why does a fan cool a person but not a room, and when can it make things worse? Use h, evaporation, and air temperature versus skin.
3. Spacecraft and vacuum flasks both fight heat transfer with no air available. Explain their shared physics and different constraints.

## Summary

Conduction follows P = k A ΔT/d, with series thermal resistances adding. Convection follows P = h A ΔT, where h depends on flow, and gives exponential cooling. Radiation follows ε σ A (T⁴ − T_surr⁴) with absolute temperature and emissivity. Estimate all three; the largest sets the design problem.

What you can now do: estimate wall losses, surface cooling, radiative exchange, and solar roof gains, and choose which mechanism to attack.

Forward link: thermo-kinetic-theory explains temperature microscopically, then thermo-first-law makes energy accounting exact.
