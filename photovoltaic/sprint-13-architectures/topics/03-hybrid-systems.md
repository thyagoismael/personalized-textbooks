# Topic 3 — Hybrid Systems

A hybrid system combines grid connection with battery storage and an inverter that can operate grid-parallel and, during outages, form an island for backed-up loads. It promises self-consumption shifting, backup, and sometimes peak shaving in one unit. It also multiplies operating modes, protection cases, and configuration errors. Hybrid value depends entirely on dispatch: when the battery charges, when it discharges, what reserve is held for outages, and what each shifted kilowatt-hour is worth under the tariff. Hardware without a dispatch strategy is an expensive ornament.

## Operating modes

Grid-parallel mode: array serves load, surplus charges battery or exports, deficit imports; battery may discharge to load in the evening. Outage mode: the inverter disconnects from grid, forms voltage and frequency for the backed-up panel, and supplies critical loads from array plus battery within power and energy limits. Reconnection resynchronises when grid returns within windows. Charging from grid may be allowed (for outage preparation or tariff arbitrage where rules permit) or prohibited by settings or regulation. Each mode has distinct protection: anti-islanding in parallel mode, earth-fault and overload behaviour in island mode where fault current is inverter-limited. Mode transitions, transfer time, and which loads ride through must be specified, not assumed.

## Dispatch and value

A battery cycle shifts energy in time at round-trip efficiency typically 85–92 percent for lithium systems including inverter conversions. Shifting is worthwhile when value difference exceeds loss and degradation cost: charge from surplus that would export at R$0.45, discharge to avoid import at R$0.90, and each delivered kilowatt-hour required about 1/0.88 ≈ 1.14 kWh of surplus. Degradation cost per kilowatt-hour throughput — battery price divided by lifetime throughput — must be charged against the margin. Holding reserve for outages conflicts with daily cycling: energy kept for a possible blackout cannot also shave tonight's bill. The reserve fraction is an insurance decision, priced by outage frequency, duration, and cost of unserved critical load.

## Power versus energy in backup

Backup capability has two ratings: inverter power (kilowatts, including surge for motor starting) and battery usable energy (kilowatt-hours). A 5 kW inverter with 10 kWh usable runs a 500 W critical load for about 20 hours, or a 3 kW load for about 3.3 hours, before array contribution. Critical-load selection decides which figure matters: refrigeration, lighting, communications, and medical devices draw modest average power; air conditioning, showers, and cooking exhaust small banks quickly. Hybrid design therefore begins with a critical-load audit (power, energy, surge, duty) separate from whole-house consumption. Whole-house backup is possible at correspondingly larger inverter and battery cost; pretending a small hybrid backs up everything is the common sales failure.

## Complexity and failure modes

Hybrid systems add battery management communication, current transformers for import/export measurement, transfer switching, firmware settings, and tariff programming. Misplaced current transformers, wrong grid-code settings, or reserve misconfiguration produce systems that charge from grid at peak price, export battery energy unintentionally, or fail to island. Commissioning must test each mode, including simulated outage under load, not merely grid-parallel generation. Maintenance includes battery state-of-health tracking and settings review when tariffs change. Complexity is justified only where backup or shifting value is real; where outages are rare and export compensation generous, plain grid-tie remains the rational architecture.

Dispatch arithmetic:

$$ E_{delivered} = E_{charged} × η_{roundtrip},     value_{shift} = p_{avoided} - p_{charge}/η_{roundtrip} - c_{degradation} $$

$$ backup\ hours ≈ E_{usable}/P_{critical,avg} \ (plus\ array\ contribution\ in\ daylight) $$

Example: surplus value R$0.45/kWh, avoided import R$0.90/kWh, round-trip 88 percent, degradation R$0.25/kWh delivered. Margin per delivered kWh = 0.90 − 0.45/0.88 − 0.25 ≈ 0.90 − 0.51 − 0.25 = R$0.14. Positive but thin; if export value rises to R$0.70, margin becomes 0.90 − 0.80 − 0.25, negative. Battery cycling economics are tariff-sensitive and must be recomputed when rules change.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move battery dispatch between grid, generation, and load by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around battery dispatch between grid, generation, and load. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

> **Misconception:** Adding a battery to a grid-tie system automatically saves money and backs up the house. Savings depend on tariff spread, round-trip loss, degradation, and reserve policy; backup covers only the critical-loads panel within inverter power and battery energy. Both claims require dispatch and load numbers, not hardware presence.

## Worked examples

**Example 1 — Evening shift value.** Battery delivers 8 kWh each evening, 300 cycles/year, margin R$0.14/kWh delivered as computed above. Annual margin = 8 × 300 × 0.14 = R$336. Against a battery system premium of, say, R$18,000, shifting alone repays in 54 years — backup value must justify the rest, or the battery is oversized for the tariff.

**Example 2 — Backup duration.** Usable battery 9 kWh, critical loads average 450 W (refrigerator cycling, lights, router, phone charging). Duration without sun ≈ 9/0.45 = 20 h. Adding a 1,500 W air conditioner raises average to about 1.95 kW and cuts duration to 4.6 h. Load selection, not battery branding, sets endurance.

**Example 3 — Reserve trade-off.** Usable 10 kWh with 40 percent reserve held for outages leaves 6 kWh for daily cycling. At margin R$0.20/kWh and 300 cycles, reserve costs 4 × 300 × 0.20 = R$240/year in forgone shifting — the insurance premium for guaranteed backup energy. Whether it is worth paying depends on outage cost, stated explicitly.

## Exercises

1. Round-trip efficiency 90 percent. How much surplus energy must charge to deliver 7 kWh in the evening?
2. Charge value R$0.40/kWh, avoided import R$0.95/kWh, round-trip 88 percent, degradation R$0.30/kWh delivered. Find margin per delivered kWh.
3. Usable battery 12 kWh, critical average load 600 W. Find backup hours without sun. With array contributing average 400 W in daylight, find net drain and extended duration while sun lasts.
4. Inverter backup rating 4 kW continuous, surge 6 kW. Critical loads: refrigerator surge 900 W, pump surge 2,500 W, base load 500 W. Assess simultaneous starting.
5. Battery delivers 6 kWh/day for 320 days/year at margin R$0.25/kWh. Find annual margin.
6. Reserve 30 percent of 14 kWh usable. Find cycling energy and reserve energy.

## Solutions

1. Charged energy = 7/0.90 ≈ 7.8 kWh.
2. Margin = 0.95 − 0.40/0.88 − 0.30 ≈ 0.95 − 0.45 − 0.30 ≈ R$0.20/kWh delivered.
3. Without sun: 12/0.6 = 20 h. With 400 W array contribution, net drain 200 W, duration while that contribution lasts ≈ 12/0.2 = 60 h (daylight-limited in practice).
4. Simultaneous surge demand ≈ 900 + 2500 + 500 = 3900 W, below 6 kW surge rating; continuous load after starting must also stay below 4 kW. Staggered starting reduces risk further.
5. Annual margin = 6 × 320 × 0.25 = R$480.
6. Reserve = 0.30 × 14 = 4.2 kWh. Cycling energy = 9.8 kWh.

## Essay prompts

1. Hybrid operating modes and protection cases: grid-parallel, islanded backup, reconnection, grid charging. What must commissioning test in each mode?
2. Battery dispatch economics: tariff spread, round-trip loss, degradation, reserve policy. When is a hybrid battery justified, and when is plain grid-tie rational?
