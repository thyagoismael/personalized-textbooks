# Topic 1 — Irradiance and Insolation: Power per Area, Energy per Area

Photovoltaic engineering begins with a distinction that is simple and repeatedly consequential: irradiance is a rate, insolation is an accumulated amount. **Irradiance**, symbol G, is radiant power arriving per unit area, measured in watts per square metre (W/m²). **Insolation** (also called irradiation in some standards) is irradiance integrated over time, measured in watt-hours or kilowatt-hours per square metre (Wh/m², kWh/m²), or in megajoules per square metre. A panel rated at 550 W does not produce 550 W because the Sun is shining; it produces approximately that power only when the irradiance in its own plane is near 1000 W/m² and its cell temperature is near 25 °C, the standard test conditions examined in a later sprint. At 500 W/m² the same panel produces roughly half as much current and somewhat less than half as much maximum power, because voltage falls only weakly while current falls almost proportionally. Confusing the instantaneous rate with the daily total leads directly to systems that are wrong by factors of several.

The scale of the numbers is worth fixing. Outside the atmosphere, facing the Sun at the mean Earth–Sun distance, irradiance is about 1361 W/m². At ground level on a clear day near solar noon, a surface perpendicular to the rays commonly receives 900–1050 W/m², while a horizontal surface receives less unless the Sun is near overhead. Under thick cloud, horizontal irradiance may fall to 50–200 W/m²; under thin cloud it may remain 300–600 W/m². A bright overcast sky still delivers useful energy, but an order of magnitude less power at that instant than clear noon. At night it is zero for practical purposes, apart from moonlight at roughly a milliwatt per square metre, which is irrelevant to power generation. These ranges explain why a photovoltaic array is simultaneously a large power source at noon and a modest energy source averaged over twenty-four hours.

Formally, insolation H over an interval is the time integral of irradiance:

$$ H = ∫_{t_1}^{t_2} G(t) dt $$

If G is in W/m² and t in hours, H is in Wh/m². A day on which irradiance averages 250 W/m² over 10 daylight hours therefore delivers H = 250 × 10 = 2500 Wh/m² = 2.5 kWh/m², even if the midday peak reached 900 W/m². Conversely, a clear day peaking at 1000 W/m² with an approximately sinusoidal profile over 12 hours has an average near (2/π) × 1000 ≈ 637 W/m² during daylight and delivers about 7.6 kWh/m². Real daily totals on a horizontal surface in sunny low-latitude regions are often 4–6.5 kWh/m² per day as monthly averages, with clear individual days higher and rainy days much lower. Annual totals of roughly 1400–2300 kWh/m² per year span many inhabited regions, from cloudy temperate sites to arid ones. The annual figure, not the noon peak, sets the energy a system can harvest.

Three components make up ground-level irradiance on a horizontal surface. **Direct normal irradiance (DNI)** is the beam component measured perpendicular to the Sun's rays. **Diffuse horizontal irradiance (DHI)** is light scattered by air, aerosols and clouds, arriving from the whole sky dome. **Global horizontal irradiance (GHI)** is the total on a horizontal surface: GHI = DNI × cos θ_z + DHI, where θ_z is the solar zenith angle, the angle between the Sun's direction and the vertical. The cosine factor is pure geometry: a beam of given cross-section is spread over a larger horizontal area when it arrives obliquely. At θ_z = 60°, cos θ_z = 0.5, so an 800 W/m² beam contributes only 400 W/m² to a horizontal surface, before diffuse light is added. On a tilted panel the same reasoning uses the angle of incidence between the rays and the panel normal, which is why orientation matters and is treated in Topic 5.

Energy and power must also be kept apart at the system level. A 5 kWp array (kilowatt-peak, its rating at 1000 W/m²) exposed to 5 kWh/m² in a day does not produce 25 kWh unless every loss is zero; temperature, inverter, wiring, soiling and mismatch losses typically reduce the yield to roughly 75–85% of that ideal product, giving about 19–21 kWh. The ratio of actual energy to the product of rated power and insolation in units of 1 kW/m² is the performance ratio, a central diagnostic in later sprints. Likewise, a load consuming 300 kWh per month averages only 300 / 720 ≈ 0.42 kW, yet may peak at several kilowatts when motors or heaters start. Sizing an array from energy and sizing an inverter from peak power are different tasks, and irradiance data serve the first while load data serve the second.

Measurement follows the definitions. A pyranometer measures hemispherical irradiance on its sensor plane, usually horizontal, giving GHI or, when shaded from the beam, DHI. A pyrheliometer, a collimated tube tracking the Sun, measures DNI. A reference cell measures irradiance in a spectral band similar to a photovoltaic module and is often mounted in the plane of the array. Instruments have cosine-response, temperature and calibration uncertainties of a few percent even when well maintained; satellite-derived estimates carry larger uncertainties, treated in Topic 8. For engineering, the practical rule is to state plane, period and units with every number: "5.2 kWh/m² per day on a horizontal surface, annual average" is a usable datum, while "the site gets 5.2 of sun" is not.

> **Misconception:** A site with 1000 W/m² at noon must produce five times the energy of a site peaking at 200 W/m² under morning cloud. Peak irradiance says nothing alone about duration; daily energy is the area under the irradiance curve, and a long moderate day can out-yield a short brilliant one.

## Worked examples

1. **Daily insolation from an average.** Irradiance averages 420 W/m² over 11 h. H = 420 × 11 = 4620 Wh/m² = 4.62 kWh/m². In megajoules, 1 kWh = 3.6 MJ, so H = 4.62 × 3.6 ≈ 16.6 MJ/m².
2. **GHI from components.** DNI = 850 W/m², DHI = 120 W/m², θ_z = 35°, cos 35° ≈ 0.819. GHI = 850 × 0.819 + 120 = 696 + 120 = 816 W/m².
3. **Ideal and realistic yield.** A 4 kWp array receives 5.5 kWh/m² in its plane in one day. Ideal energy = 4 × 5.5 = 22 kWh. At performance ratio 0.80, actual ≈ 17.6 kWh.

## Exercises

1. Irradiance averages 310 W/m² for 9.5 h. Find insolation in kWh/m² and MJ/m².
2. DNI = 780 W/m², DHI = 95 W/m², θ_z = 48°. Find GHI. (cos 48° ≈ 0.669.)
3. A horizontal surface receives GHI = 6.0 kWh/m² in a day. A 10 m² array at 21% efficiency lies horizontal; ignoring losses beyond efficiency, find electrical energy.
4. Annual insolation is 1900 kWh/m². Find the mean daily insolation and the 24-hour mean irradiance.
5. A 6 kWp array produces 27 kWh on a day with plane-of-array insolation 5.6 kWh/m². Find its performance ratio.
6. Beam irradiance normal to the rays is 950 W/m². Find its contribution to a horizontal surface at θ_z = 0°, 30° and 70°.

## Solutions

1. H = 310 × 9.5 = 2945 Wh/m² = 2.95 kWh/m²; × 3.6 = 10.6 MJ/m².
2. GHI = 780 × 0.669 + 95 = 522 + 95 = 617 W/m².
3. Incident energy = 6.0 × 10 = 60 kWh; electrical = 0.21 × 60 = 12.6 kWh.
4. Daily = 1900/365 = 5.21 kWh/m² per day. Mean irradiance = 5210 Wh / 24 h ≈ 217 W/m².
5. Ideal = 6 × 5.6 = 33.6 kWh. Performance ratio = 27/33.6 ≈ 0.80.
6. 950 × cos θ_z: 950 W/m²; 950 × 0.866 = 823 W/m²; 950 × 0.342 = 325 W/m².

## Essay prompts

1. Explain why annual energy yield is governed by insolation rather than peak irradiance, and how the performance ratio separates resource from system quality.
2. A data sheet quotes "solar radiation: 5.5" with no units, plane or period. List the interpretations possible, the factor by which they differ, and what must be specified to make the number usable.
