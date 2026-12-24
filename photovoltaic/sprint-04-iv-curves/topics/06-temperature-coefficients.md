# Topic 6 — Temperature Coefficients and Cell Temperature

Temperature is the second great variable, and it acts mainly on voltage. For crystalline silicon modules, typical coefficients relative to 25 °C cell temperature are: power γ ≈ −0.34 to −0.40%/K, open-circuit voltage β ≈ −0.27 to −0.32%/K (about −2.0 to −2.3 mV/K per cell), short-circuit current α ≈ +0.04%/K. Heterojunction modules improve power coefficient to about −0.26%/K through higher voltage; CdTe sits near −0.25%/K. Coefficients are stated on datasheets and are not optional detail: a module at 65 °C cell temperature with γ = −0.38%/K delivers 1 − 0.0038 × 40 = 0.848 of nameplate power at the same irradiance, a 15% reduction that dominates hot-climate yield differences between technologies.

The physics is Topic 5 of PV-003: saturation current grows near-exponentially with temperature through intrinsic carrier density, dragging V_oc down about 2.2 mV/K per cell, while band-gap shrinkage adds a little current. Fill factor also falls slightly as normalised voltage drops and metal resistivity rises. The coefficients are approximately linear over the operating range −20 to 80 °C cell temperature, which licenses the simple correction formulas used in translation and yield models, with small errors at extremes. Voltage coefficient matters most for safety and compatibility: cold modules produce high V_oc that string design must keep below inverter and module maximum system voltage (PV-005), while hot modules produce low V_mp that must stay above inverter minimum tracking voltage. Temperature thus bounds string length from both ends.

Cell temperature is not ambient temperature. Under 1000 W/m², cells in a glass–backsheet module mounted with rear ventilation run roughly 25–30 K above ambient; the nominal module operating temperature (NMOT, formerly NOCT) rating captures this: cell temperature at 800 W/m², 20 °C ambient, 1 m/s wind, open rack — typically 42–46 °C. A working estimate is T_cell ≈ T_amb + (NMOT − 20) × G/800. At T_amb = 32 °C, G = 950 W/m², NMOT = 44 °C: T_cell = 32 + 24 × 950/800 = 32 + 28.5 = 60.5 °C. Roof-integrated modules without rear airflow run hotter, perhaps 15 K more; ground-mounted with wind, cooler. Mounting choice is therefore a thermal design decision worth several percent of yield, and the same module yields differently on a ventilated rack, flush on a roof, or integrated into it.

Heat comes from the loss budget: of 1000 W/m² incident, about 220 W leaves as electricity, roughly 50–100 W is reflected or transmitted, and the remaining roughly 700 W heats the module, rejected by convection and radiation from both faces. Higher efficiency modules run slightly cooler at equal irradiance because more energy leaves electrically — a small positive feedback. Bifacial modules absorb rear irradiance too, part converted, part heat. Thermal modelling in yield software uses wind speed, mounting type and irradiance to estimate cell temperature hour by hour; the NMOT formula is the hand-calculation version.

Temperature measurement in the field uses sensors bonded to the module backsheet, corrected by 2–3 K to cell temperature at high irradiance, or inferred electrically from V_oc with known coefficient — a method that also serves as a consistency check. Infrared thermography maps temperature patterns: hot cells, hot bypass diodes and hot junction boxes stand out against the uniform field, and a cell 20 K hotter than neighbours is dissipating power it should be generating. Uniform temperature is health; pattern is diagnosis.

Design consequences collect: choose technology partly by γ for hot sites; ventilate where possible; size strings for cold V_oc and hot V_mp extremes using site record temperatures, not averages; correct every field measurement to reference temperature before judging performance; and remember that nameplate watts are 25 °C watts, a condition field modules meet only on cool bright mornings. Annual yield models integrate temperature hour by hour because irradiance and temperature correlate: the brightest hours are the hottest, so energy-weighted cell temperature exceeds the simple average.

Coefficients themselves vary slightly with irradiance and temperature, and between production batches. Voltage coefficient magnitude grows at low irradiance because V_oc is lower while millivolt-per-kelvin loss persists; power coefficient measured at standard conditions is an approximation across the operating envelope. High-accuracy yield models use temperature-dependent coefficients or full diode-model translation. For design bounds, using datasheet coefficients with record temperatures and explicit margin is the correct level of rigour; false precision in the third decimal place helps no one, while omitting margin because coefficients look exact is a genuine risk.

Thermal design interacts with electrical design through mounting and layout. Row spacing affects convective cooling as well as shading; roof standoff height trades wind load against temperature; module colour and backsheet choice alter radiative balance; vegetation or gravel beneath ground arrays changes both albedo and air temperature. A few kelvin of cell temperature is worth about one percent of energy, comparable to a module efficiency bin. Thermal choices made by structural engineers therefore have electrical consequences that belong in the same calculation, not in separate silos.

Temperature also affects degradation rates: many chemical and corrosion processes roughly double per 10 K, so hot operation ages encapsulants, backsheets and interconnects faster. Ventilation that gains one percent energy may also extend service life. Thermal design is therefore reliability design, and temperature coefficients are only its most visible electrical symptom. Lifetime energy, not first-year energy, is the quantity optimisation should maximise.

Coefficient values also differ between module families enough to affect procurement scoring in hot climates, where a tenth of a percent per kelvin compounds over decades of hot operation into megawatt-hours. Datasheets state coefficients to two decimal places; design should use them with margin rather than treat them as exact constants of nature.

> **Misconception:** Module temperature equals ambient temperature, so a 30 °C day means near-rating performance. Cells run 25–30 K above ambient in full Sun; a 30 °C day means roughly 58 °C cells and about 12% below nameplate power at that irradiance.

## Worked examples

1. **Hot power.** P_mp = 570 W, γ = −0.36%/K, T_cell = 63 °C. Factor = 1 − 0.0036 × 38 = 0.863. Power at 1000 W/m² ≈ 492 W.
2. **Cold V_oc.** Module V_oc = 49.7 V, β = −0.29%/K, T_cell = −10 °C. Factor = 1 + 0.0029 × 35 = 1.102. V_oc ≈ 54.8 V.
3. **Cell temperature.** NMOT = 45 °C, T_amb = 28 °C, G = 850 W/m². T_cell = 28 + 25 × 850/800 = 28 + 26.6 = 54.6 °C.

## Exercises

1. γ = −0.38%/K, T_cell = 70 °C. Find power factor and P_mp for a 550 W module at 1000 W/m².
2. V_oc = 41.0 V, β = −0.30%/K. Find V_oc at −15 °C and at 65 °C cell temperature.
3. NMOT = 43 °C, T_amb = 35 °C, G = 1000 W/m². Estimate T_cell. Then estimate power factor for γ = −0.36%/K.
4. I_sc = 13.9 A at 25 °C, α = +0.04%/K. Find I_sc at 60 °C, same irradiance.
5. Two modules both 570 W: γ = −0.40%/K and −0.26%/K. Compare power at T_cell = 65 °C.
6. Backsheet sensor reads 57 °C at 950 W/m². Estimate cell temperature and state the correction direction.

## Solutions

1. Factor = 1 − 0.0038 × 45 = 0.829. P_mp = 456 W.
2. At −15 °C: ΔT = −40 K, factor = 1 + 0.0030 × 40 = 1.120, V_oc = 45.9 V. At 65 °C: factor = 1 − 0.0030 × 40 = 0.880, V_oc = 36.1 V.
3. T_cell = 35 + 23 × 1000/800 = 35 + 28.8 = 63.8 °C. Power factor = 1 − 0.0036 × 38.8 = 0.860.
4. Factor = 1 + 0.0004 × 35 = 1.014. I_sc = 14.1 A.
5. ΔT = 40 K. A: 570 × (1 − 0.160) = 479 W. B: 570 × (1 − 0.104) = 511 W. Difference 32 W, about 6.7% relative.
6. Cell is hotter than backsheet by roughly 2–3 K at this irradiance: T_cell ≈ 59–60 °C.

## Essay prompts

1. Explain the sign and size of α, β and γ from cell physics, and why higher-voltage technologies tend to better power coefficients.
2. Cell temperature estimation: NMOT method, mounting effects, measurement options, and the design decisions temperature bounds from both ends.
