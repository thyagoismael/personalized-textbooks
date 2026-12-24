# Topic 7 — Ageing, Temperature, and Lifetime

Batteries age by two clocks. Cycle ageing accumulates with charge throughput and depth of discharge. Calendar ageing accumulates with time, temperature, and state of charge, even if the battery never cycles. Whichever clock reaches end of life first — conventionally 80 percent of rated capacity remaining — ends the battery's service. Design that counts only cycles, or only years, will be surprised by the other clock.

## Mechanisms

In lead-acid, the main mechanisms are positive-grid corrosion (accelerated by high voltage and temperature), sulfation from undercharge, active-material shedding from deep cycling, water loss from gassing, and stratification in flooded cells. Corrosion is the usual calendar-life limiter in float service; sulfation dominates abused PV service. In lithium-ion, the solid-electrolyte interphase (SEI) layer on the graphite anode grows slowly, consuming cyclable lithium and raising resistance; electrolyte oxidation at high voltage, lithium plating during cold or fast charging, and particle cracking from volume change add further loss. LFP's cathode is structurally stable, so anode-side SEI growth is typically the main calendar mechanism.

Ageing rates follow Arrhenius-like temperature dependence: reaction rates roughly double per 10 °C rise. A rule of thumb for lead-acid float life is halving per 8–10 °C above 25 °C: a battery rated 10 years at 25 °C lasts about 5 years at 35 °C and 2.5 years at 45 °C. Lithium calendar ageing similarly accelerates with temperature and with dwelling at high SoC; storing LFP at 50–70 percent SoC in a cool place ages it far slower than holding it at 100 percent in a hot enclosure. Heat is the common enemy, which makes battery siting — shade, ventilation, insulation from roof heat — a lifetime decision, not an installation detail. Note the asymmetry: cold reduces available capacity temporarily but slows ageing, while heat raises apparent capacity and consumes life.

## Lifetime arithmetic

Lifetime delivered energy is the figure that converts purchase price into cost per kilowatt-hour:

$$ E_{life} ≈ E_{usable/cycle} × N_{cycles} $$

capped by calendar life: if cycles would take longer than calendar life allows, the calendar cap applies. A lead-acid bank delivering 3 kWh per cycle for 800 cycles gives 2400 kWh. At a generic teaching price of R$ 6000 for such a bank, storage cost is R$ 2.50 per delivered kilowatt-hour, before array, inverter, and losses. An LFP bank delivering 6 kWh per cycle for 4000 cycles gives 24 000 kWh; at R$ 18 000, that is R$ 0.75/kWh. Prices vary widely and these are order-of-magnitude teaching values, not quotations, but the structure of the comparison — throughput in the denominator — is the durable lesson. Discounting future replacements and valuing reliability refine, but rarely reverse, a throughput gap of this size.

Capacity fade also interacts with system behaviour. As capacity falls to 80 percent, the same nightly load becomes a deeper discharge, accelerating further fade: a positive feedback near end of life. Internal resistance rises with age, increasing voltage sag and heat. A bank that "suddenly" fails often crossed the threshold where sag trips the inverter under ordinary loads, although its remaining ampere-hours looked adequate on paper.

## Operating choices that buy life

For lead-acid: recharge fully and promptly, limit DoD, temperature-compensate charging, water flooded cells with distilled water, equalise flooded cells per manufacturer schedule, and keep terminals clean and tight. For LFP: avoid dwelling at 100 percent SoC when the application allows, block charging below 0 °C, keep within BMS current limits, and avoid sustained high temperature. For both: size so that normal operation stays inside the design window even as capacity fades, monitor SoC and temperature, and record capacity checks annually — a controlled discharge test at known current to a stated cutoff, compared with previous years, turns ageing from surprise into data.

Warranty language deserves reading with these mechanisms in mind. Cycle warranties specify DoD, temperature, and remaining-capacity threshold; a "6000-cycle" claim at 80 percent DoD and 25 °C to 80 percent capacity is a different promise from 6000 cycles unspecified. Calendar warranty years cap the cycle promise in any case.

Second-life and repurposed batteries complicate lifetime arithmetic further. A vehicle battery retired at 80 percent capacity may still serve years in stationary duty at gentler rates, but its remaining life depends on its unknown history of temperature, fast charging, and depth of discharge, and its cells may be unevenly aged. Capacity testing, resistance measurement, and a battery management system matched to the pack are prerequisites, not optional extras, and the purchase price must reflect the shortened and uncertain remaining throughput. The same throughput equation applies; only the confidence interval widens. For new batteries, recording commissioning capacity, resistance, and temperature gives the baseline against which later measurements reveal ageing rate early enough to plan replacement before failure.

State of health is the usual summary variable: present maximum capacity divided by rated capacity, expressed as a percentage. It is a measured or estimated quantity with real uncertainty, because capacity tests depend on rate and temperature, and estimators infer it from resistance growth and charge throughput. Treating a displayed state-of-health figure as exact repeats the nameplate error in a new form; trends measured the same way each year carry the information.

> **Misconception:** A battery rated for 4000 cycles will last 4000 cycles regardless of temperature and storage conditions, and heat is good because capacity looks higher when warm. Calendar ageing runs in parallel, roughly doubling per 10 °C, and the warm-capacity bonus is borrowed against life. Cycle ratings are conditional statements; the conditions are part of the rating.

## Worked examples

**Example 1 — Temperature and float life.** A lead-acid battery is rated 12 years float life at 25 °C, halving per 10 °C. In an enclosure averaging 35 °C, expect about 6 years; at 45 °C, about 3 years. Moving the bank to a shaded, ventilated space at 28 °C recovers most of the rating: factor 2^{−0.3} ≈ 0.81, about 9.7 years.

**Example 2 — Which clock wins?** An LFP battery cycles 250 times per year at 80 percent DoD, rated 5000 cycles: cycle clock allows 20 years. Calendar life is 12 years. Calendar ageing wins; expected service is about 12 years and roughly 3000 cycles actually used. Paying extra for a 8000-cycle rating would buy nothing in this duty.

**Example 3 — Cost per delivered kilowatt-hour.** Bank A (lead-acid): R$ 5000, delivers 2.5 kWh/cycle, 900 cycles: throughput 2250 kWh, cost ≈ R$ 2.22/kWh. Bank B (LFP): R$ 15 000, delivers 5 kWh/cycle, 4000 cycles: throughput 20 000 kWh, cost = R$ 0.75/kWh. Bank B costs three times more and delivers energy at one third the storage cost.

## Exercises

1. Float life is 10 years at 25 °C, halving per 10 °C. Estimate life at 32 °C and at 18 °C.
2. A battery cycles daily at 50 percent DoD, rated 1200 cycles, calendar life 5 years. Which limit is reached first, and after how long?
3. Throughput calculation: 8 kWh nameplate LFP, 85 percent window, 4500 cycles. Find lifetime delivered energy. At R$ 20 000, find cost per kilowatt-hour.
4. Capacity has faded to 80 percent. A nightly load that was 40 percent DoD when new is now what DoD? Why does fade accelerate?
5. Ageing rate doubles per 10 °C. Compare relative ageing at 45 °C versus 25 °C, and at 15 °C versus 25 °C.
6. A lead-acid bank costs R$ 8000, delivers 4 kWh per cycle. How many cycles must it achieve for storage cost of R$ 1.00/kWh? Is that plausible at 50 percent DoD?

## Solutions

1. At 32 °C: 10 × 2^{−0.7} ≈ 10 × 0.62 ≈ 6.2 years. At 18 °C: 10 × 2^{0.7} ≈ 16 years, though other mechanisms may cap real life below that.
2. Cycles: 1200 days ≈ 3.3 years, before the 5-year calendar limit. Cycle ageing wins.
3. Per cycle 8 × 0.85 = 6.8 kWh; lifetime = 6.8 × 4500 = 30 600 kWh. Cost = 20 000/30 600 ≈ R$ 0.65/kWh.
4. DoD = 40/0.8 = 50 percent. Deeper relative discharge and higher resistance increase stress per cycle, so fade per cycle grows.
5. At 45 °C: 2² = 4 times the 25 °C rate. At 15 °C: half the rate.
6. Required throughput = 8000 kWh; cycles = 8000/4 = 2000 cycles. At 50 percent DoD typical lead-acid ratings are nearer 800–1200 cycles, so R$ 1.00/kWh is implausible for that bank.

## Essay prompts

1. Explain cycle and calendar ageing for lead-acid and LFP, their mechanisms, and their temperature and SoC dependence. How should siting and operating windows respond?
2. Lifetime throughput converts price into cost per delivered kilowatt-hour. Build the comparison for representative lead-acid and LFP banks, state every assumption, and discuss what warranty conditions and discounting change.
