# Topic 4 — The Rankine Cycle and Steam Plants

Most electricity on Earth, from coal, gas, nuclear, geothermal, and concentrated solar plants, is made by boiling water, expanding steam through a turbine, condensing it, and pumping it back to the boiler. That loop is the **Rankine cycle**. It differs from Otto and Diesel in one decisive way: the working fluid changes phase. Liquid water is pumped cheaply, boiled at high pressure, expanded as steam, and condensed at low pressure. Phase change is not a detail; it is what makes large power stations practical.

Definitions. **Enthalpy** h, in kJ/kg, is the energy quantity that balances steady-flow machines: for a turbine, pump, boiler, or condenser, heat and work per kilogram equal enthalpy changes, with kinetic and potential energy usually negligible. Steam tables list h and entropy s for water and steam at each pressure and temperature; engineers read cycle states from tables or software, not from ideal-gas formulas, because steam near saturation is not an ideal gas. **Superheat** means heating steam above its boiling temperature at that pressure, raising mean heat-addition temperature and keeping turbine blades dry. **Condenser pressure** is set by cooling-water temperature; at 30 °C, water boils at only about 4.2 kPa, so the condenser runs under deep vacuum.

## The four steps

- **1 to 2, pumping.** Saturated liquid from the condenser is pumped to boiler pressure. Liquid barely compresses, so pump work is small: roughly v × Δp, with specific volume v near 0.001 m³/kg. Raising pressure by 10 MPa costs about 10 kJ/kg, tiny beside turbine work near 1000 kJ/kg. This cheap compression is the Rankine cycle's great advantage over gas cycles, where compressing gas eats a large share of turbine work.
- **2 to 3, boiler.** Heat from fuel, reactor, or hot brine warms liquid, boils it, and superheats the steam, often to 540–600 °C at 16–25 MPa in modern plants. Q_h = h_3 − h_2 per kilogram.
- **3 to 4, turbine.** Steam expands, doing work W_turbine = h_3 − h_4. Ideally the expansion is reversible adiabatic, constant entropy; real turbines achieve 85–92% of ideal work between the same pressures.
- **4 to 1, condenser.** Exhaust steam condenses at low pressure, rejecting Q_c = h_4 − h_1 to cooling water or air. The cycle closes.

Efficiency is η = (W_turbine − W_pump)/Q_h. Because pump work is small, η ≈ (h_3 − h_4)/(h_3 − h_2).

## Numbers for a real plant

Take steam at 10 MPa and 500 °C: h_3 ≈ 3375 kJ/kg, s_3 ≈ 6.60 kJ/(kg·K). Expand ideally to a condenser at 10 kPa, where saturated liquid h_f = 192 kJ/kg, h_fg = 2392 kJ/kg, s_f = 0.649, s_fg = 7.50 kJ/(kg·K). At constant entropy, steam quality x (mass fraction vapour) at turbine exit: x = (6.60 − 0.649)/7.50 = 0.793. Then h_4 = 192 + 0.793 × 2392 = 2089 kJ/kg. Turbine work = 3375 − 2089 = 1286 kJ/kg. Pump work ≈ 0.001 × (10,000 − 10) ≈ 10 kJ/kg, so h_2 ≈ 202 kJ/kg. Q_h = 3375 − 202 = 3173 kJ/kg. η = (1286 − 10)/3173 = 0.402. A simple ideal Rankine cycle at these conditions gives 40%. Carnot between 773 K and 319 K (condenser saturation near 46 °C at 10 kPa) would allow 0.587. The gap exists because much boiler heat is added while warming liquid and boiling at temperatures below 500 °C; mean heat-addition temperature is lower than peak steam temperature, exactly as in Topic 1.

Improvements all attack that mean temperature or the losses. **Reheat**: expand steam partway, return it to the boiler, heat again, expand further. Raises mean temperature and keeps exit steam drier. **Regenerative feedwater heating**: bleed some steam from the turbine to preheat boiler feedwater in stages, so fuel heat is added only at high temperature. **Higher pressure and temperature**: supercritical plants above 22.1 MPa and 600 °C reach η near 0.45. **Lower condenser pressure**: colder cooling water helps, which is why plants sit on rivers and coasts, and why hot dry sites with air-cooled condensers pay an efficiency penalty — directly relevant to thermoelectric plants in Brazil's Northeast.

Exit steam quality matters mechanically. Liquid droplets in the last turbine stages erode blades at high speed. Designers keep quality above roughly 0.88 to 0.90, using superheat and reheat. The simple cycle above, at x = 0.79, would damage a real turbine; it is a teaching calculation, not a design.

> **Misconception:** "Steam plants are inefficient because steam is a bad working fluid." The fluid is chosen because water is cheap, stable, has huge latent heat, and condenses near ambient temperature, enabling cheap pumping and deep vacuum expansion. Efficiency limits come from mean temperatures and materials, not from water being defective. Nuclear plants at η near 0.33 reflect modest steam temperature near 285 °C imposed by reactor design, not turbine incompetence.

> **Misconception:** "The condenser waste heat is a design flaw that better engineering will eliminate." The second law requires Q_c rejection. Better engineering reduces it per unit work and sometimes sells it as district or process heat (Topic 8), but a cyclic plant rejecting zero heat is impossible.

## Worked checks

**Check 1 — mass flow.** A 500 MW plant with net work 1276 kJ/kg needs steam flow 500,000 kW / 1276 kJ/kg = 392 kg/s. Heat input = 392 × 3173 = 1244 MW thermal. Rejected heat = 744 MW to cooling water. If river water warms by 8 K, required flow = 744 × 10⁶/(4186 × 8) = 22,200 kg/s, about 22 m³/s. Cooling water is a river-scale commitment, which is why water rights decide plant sites.

**Check 2 — pump cheapness.** Pump work 10 kJ/kg against turbine 1286 kJ/kg is under 1%. In a gas turbine, compressor work is typically 40–60% of turbine work. Phase change buys this difference; it is the deepest reason steam dominates large generation.

**Check 3 — condenser temperature.** Raising condenser temperature from 30 °C to 45 °C raises saturation pressure from 4.2 to 9.6 kPa and cuts turbine work. Rule of thumb: each 10 K warmer condenser costs roughly 1 to 2 efficiency points. Hot climate is a direct tax on thermal generation.

**Check 4 — mean temperature.** With η = 0.402 and rejection near 319 K, effective mean addition temperature from 0.402 = 1 − 319/T_mean gives T_mean = 533 K, far below the 773 K peak. Feedwater heating and reheat exist to push T_mean upward.

## Calculation exercises

1. A Rankine cycle has h_1 = 192, h_2 = 202, h_3 = 3375, h_4 = 2089 kJ/kg. Find pump work, turbine work, Q_h, Q_c, η. Verify Q_h − Q_c = net work.
2. Steam flow is 300 kg/s in a plant with net work 1200 kJ/kg and η = 0.40. Find electric power (ignore generator loss), heat input rate, rejected rate.
3. At 10 kPa, h_f = 192, h_fg = 2392 kJ/kg, s_f = 0.649, s_fg = 7.50 kJ/(kg·K). Turbine inlet entropy is 7.00 kJ/(kg·K). Find exit quality and h_4 for ideal expansion. Is quality acceptable for blades?
4. Pump raises liquid water (v = 0.001 m³/kg) from 10 kPa to 15 MPa. Estimate pump work per kg. Compare with turbine work 1300 kJ/kg as a percentage.
5. A plant delivers 1000 MW at η = 0.42, rejecting heat to cooling water warming by 10 K. Find rejected power and water mass flow. Use c = 4186 J/(kg·K).
6. Carnot ceiling for steam at 600 °C (873 K) and condenser at 35 °C (308 K). A supercritical plant achieves 0.45. Find second-law efficiency. Why is the gap not mainly turbine friction?
7. Reheat and feedwater heating raise η from 0.40 to 0.44 at fixed 500 MW output. Find heat input before and after, and annual fuel-heat saving at 8000 operating hours.
8. A geothermal plant uses steam at 200 °C (473 K), condensing at 35 °C (308 K), achieving η = 0.15. Find Carnot ceiling and second-law efficiency. If heat input is 200 MW thermal, find power and rejected heat.

## Essay prompts

1. Explain why pumping liquid instead of compressing gas is the Rankine cycle's central advantage, with numbers.
2. A plant proposed for a hot, dry inland site must use air-cooled condensers. Trace the consequences for condenser temperature, efficiency, water use, and cost. When is the trade still worth it?
3. Why do reheat and regenerative feedwater heating raise efficiency even though both add complexity and cost? Answer using mean temperature of heat addition.

## Solutions

1. Pump = 10, turbine = 1286, Q_h = 3173, Q_c = 2089 − 192 = 1897 kJ/kg. Net work = 1276. η = 1276/3173 = 0.402. Check: 3173 − 1897 = 1276. Consistent.
2. Power = 300 × 1200 = 360,000 kW = 360 MW. Heat input = 360/0.40 = 900 MW. Rejected = 540 MW.
3. x = (7.00 − 0.649)/7.50 = 0.847. h_4 = 192 + 0.847 × 2392 = 2218 kJ/kg. Quality 0.85 means 15% liquid mass; below the usual 0.88–0.90 guideline, so droplet erosion is a concern without reheat or more superheat.
4. Work ≈ v Δp = 0.001 × 14,990 kPa = 15.0 kJ/kg. That is 15/1300 = 1.2% of turbine work. Cheap compression confirmed.
5. Heat input = 1000/0.42 = 2381 MW. Rejected = 1381 MW. Water flow = 1381 × 10⁶/(4186 × 10) = 33,000 kg/s, about 33 m³/s.
6. Carnot = 1 − 308/873 = 0.647. Second-law = 0.45/0.647 = 0.70. The gap is mostly heat added below peak temperature while warming and boiling water, plus boiler and condenser temperature gaps; turbine friction is a smaller share.
7. Before: 500/0.40 = 1250 MW. After: 500/0.44 = 1136 MW. Saving 114 MW thermal. Annual: 114 × 8000 = 912,000 MWh of heat, about 3.28 × 10¹⁵ J. At coal near 24 GJ/tonne, roughly 137,000 tonnes of coal per year saved.
8. Carnot = 1 − 308/473 = 0.349. Second-law = 0.15/0.349 = 0.43. Power = 0.15 × 200 = 30 MW. Rejected = 170 MW. Low temperature heat means large flows and large cooling per megawatt, viable when heat is free and continuous.

## Summary

The Rankine cycle pumps liquid cheaply, boils and superheats at high pressure, expands steam in a turbine, and condenses under vacuum. Efficiency near 0.40 to 0.45 is set by mean heat-addition temperature, condenser temperature, and materials. You can now balance a steam cycle from enthalpies and size its cooling water. Forward: Topic 5 reverses the engine into a refrigerator (node thermo-heat-engines).
