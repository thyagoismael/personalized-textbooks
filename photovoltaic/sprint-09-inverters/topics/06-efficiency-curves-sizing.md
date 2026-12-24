# Topic 6 — Efficiency Curves, Sizing, and Derating

Inverter efficiency is a curve over load, voltage, and temperature, not a number. Sizing matches that curve to the system's actual operating distribution: an inverter oversized for its array idles in the inefficient light-load region; undersized, it clips peak energy and runs hot. This topic covers weighted efficiency, DC/AC ratio, surge and continuous ratings, standby consumption, and thermal derating.

## The efficiency curve

Efficiency rises steeply from zero load, where fixed losses (control, gate drive, magnetics, fans) dominate, peaks around 40–80 percent of rated power at 96–98.5 percent for modern units, and falls slightly at full load as conduction losses grow with current squared. Input voltage shifts the curve: higher DC voltage generally improves efficiency until switching losses rise; battery inverters are least efficient at low battery voltage and high current. Weighted efficiencies summarise the curve over an assumed load distribution: European efficiency weights mid-load points heavily; CEC efficiency, used in North America, weights similarly with different points. A single peak-efficiency figure flatters every product; weighted figures at the system's actual voltage are the comparison basis.

Standby and night consumption matter in battery systems. An inverter drawing 15 W idle consumes 360 Wh/day, comparable to a small refrigerator's daily energy in efficient models, and 131 kWh/year. Search or sleep modes pulse the output to detect loads, cutting idle draw to a few watts at the cost of compatibility with small or electronic loads. Grid-tie inverters consume a few watts at night from the grid; hybrid inverters in backup-ready mode consume more, keeping control and relays alive. Datasheet idle figures belong in energy budgets.

## DC/AC ratio and clipping

For grid-tie and hybrid inverters, DC/AC ratio is array peak power divided by inverter AC rating. Ratios of 1.1–1.4 are common: array rarely delivers nameplate (temperature, soiling, orientation), and morning/evening gains outweigh noon clipping, exactly the oversizing logic of the previous sprint. Simulation with local irradiance and temperature data finds the economic ratio; rules of thumb mislead across climates. Battery inverters size instead to load: continuous rating above maximum coincident load, surge rating above motor starting, and charge-current rating matched to battery acceptance and array or generator capacity.

Oversizing a battery inverter for future loads trades idle consumption and light-load efficiency today against expansion tomorrow. Modular or parallelable units resolve the trade: install one now, add another when loads grow, and let units sleep at light load. Undersizing risks overload shutdowns, which in off-grid service means darkness, not merely lost export revenue; reliability-critical sizing carries explicit margin.

## Thermal derating and environment

Continuous rating assumes stated ambient temperature and airflow. Above roughly 40–45 °C ambient, most inverters derate output to protect semiconductors and capacitors; a 5 kW unit may deliver 4 kW in a hot roof space at noon, precisely when array peak arrives. Mounting in shade with clearance, avoiding recirculated hot air, and respecting orientation requirements are performance measures. Dust, insects, and blocked filters degrade cooling over years; fan-cooled units need filter maintenance, sealed passively cooled units trade size for silence and reliability. Altitude derating applies as air thins.

Capacitor and fan lifetimes dominate service planning. Electrolytic capacitor life roughly halves per 10 °C rise; designs targeting 10–15 year life keep capacitor hot-spot temperatures low or use film capacitors. Warranty length, often 5–12 years extendable, signals manufacturer confidence and should enter cost comparisons as expected replacement timing.

## Sizing procedure

For grid-tie: array peak and orientation, DC/AC ratio by simulation, string voltage window against MPPT range at temperature extremes, maximum input current per tracker, export limits, phase balance. For battery/hybrid: coincident continuous load, surge loads and duration, charge power needed for recovery, battery voltage and current limits, idle consumption, derating at installation temperature, expansion path. Both end with protection, cable, and earthing checks by qualified professionals under applicable codes, NR-10 in Brazil.

Input-voltage window interacts with sizing. MPPT voltage range, maximum input voltage, and start voltage bound string design; efficiency varies across that window, so a string designed at the low-voltage edge may convert measurably worse than one centred in the range. Battery inverters similarly specify efficiency at nominal battery voltage, while real operation spans discharged to absorption voltage, with worst efficiency at low voltage and high current — exactly the heavy-load condition. Sizing calculations should use efficiency at the operating point, not the headline.

Noise is a sizing-adjacent specification. Fan-cooled inverters under full load in hot rooms can exceed comfortable levels for living spaces; passively cooled units are silent but larger and derate sooner in confined spaces. Placement decisions — garage, exterior wall, utility room — trade acoustic, thermal, cable-length, and service-access considerations together, and belong in design documentation rather than installer improvisation.

Spare and replacement planning closes sizing: mean time between failures, warranty terms, local service, and whether a failed unit stops the whole system or one string. Critical off-grid systems may carry a spare inverter or parallel redundancy; grid-tie systems usually accept downtime until replacement, priced as lost generation.

Load-profile measurement before sizing beats estimation: a week of logged demand reveals coincident peaks, motor surges, and idle periods that nameplate addition overstates.

> **Misconception:** Peak efficiency and continuous watts fully describe an inverter, and bigger is always safer. Light-load efficiency, idle draw, surge duration, derating, and charge limits decide real performance; oversizing wastes idle energy and money, undersizing clips or shuts down. Sizing matches the curve to the duty distribution.

## Worked examples

**Example 1 — Weighted efficiency intuition.** Efficiency at 10, 30, 60, 100 percent load: 90, 96, 97.5, 97 percent. If energy distribution across those bands is 10, 35, 40, 15 percent, weighted efficiency ≈ 0.10×90 + 0.35×96 + 0.40×97.5 + 0.15×97 = 9 + 33.6 + 39 + 14.55 ≈ 96.2 percent. Peak 97.5 percent overstates annual conversion by over a point.

**Example 2 — Idle consumption.** Hybrid inverter idle 18 W in backup-ready mode: daily 432 Wh, annual 158 kWh. Against household consumption of 300 kWh/month (3600 kWh/year), idle draw is 4.4 percent — visible in bills and battery autonomy calculations. A sleep mode at 4 W cuts it to 35 kWh/year if loads permit.

**Example 3 — Derating at noon.** Inverter rated 6 kW at 40 °C, derating 2 percent per °C above 40. Enclosure air at 52 °C: available = 6 × (1 − 0.02 × 12) = 6 × 0.76 = 4.56 kW. Array peak 6.5 kW clips against derated limit, losing more than DC/AC calculations assumed. Relocating to shade at 38 °C restores full rating.

## Exercises

1. Efficiency points at 5, 20, 50, 100 percent load: 85, 94, 97, 96.5 percent. Energy weights 5, 25, 45, 25 percent. Find weighted efficiency.
2. Inverter idle draw 12 W; sleep mode 3 W for 10 night hours, idle otherwise. Find daily consumption in each mode and saving.
3. Array 7.2 kW peak, inverter AC rating 6 kW. DC/AC ratio? If simulation shows clipping loss 2.5 percent of 10 800 kWh annual potential, find clipped energy.
4. Derating: rated 5 kW to 45 °C, then 3 percent per °C. Available power at 55 °C? At 65 °C?
5. Battery inverter charge limit 80 A at 48 V nominal (about 52 V charging). Array surplus available for charging is 5 kW. How much charges, how much is curtailed or exported?
6. Two parallel 3 kW inverters versus one 6 kW unit, idle draw 10 W each small unit (one sleeps at 2 W), 14 W large unit. Compare idle consumption at light load.

## Solutions

1. Weighted = 0.05×85 + 0.25×94 + 0.45×97 + 0.25×96.5 = 4.25 + 23.5 + 43.65 + 24.1 ≈ 95.5 percent.
2. Always idle: 288 Wh/day. Sleep: 14×12 + 10×3 = 198 Wh/day. Saving 90 Wh/day, about 33 kWh/year.
3. Ratio 1.20. Clipped = 0.025 × 10 800 = 270 kWh/year, the price of morning/evening and cloudy gains from oversizing.
4. At 55 °C: 5 × (1 − 0.03×10) = 3.5 kW. At 65 °C: 5 × 0.40 = 2.0 kW, if operation is permitted at all.
5. Charge power limit ≈ 80 × 52 = 4160 W. Of 5 kW surplus, about 4.16 kW charges; 0.84 kW exported or curtailed.
6. Parallel pair at light load: 10 + 2 = 12 W. Single large: 14 W. Pair wins slightly at idle and offers redundancy, at higher capital and complexity.

## Essay prompts

1. Efficiency is a curve over load, voltage, and temperature. Explain weighted efficiency, idle consumption, and how sizing matches curve to duty for grid-tie and battery inverters.
2. DC/AC ratio, clipping, derating, and surge rating form one sizing problem. Build the procedure for a stated residential hybrid system with numbers.
