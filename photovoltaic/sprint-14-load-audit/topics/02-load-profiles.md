# Topic 2 — Load Profiles: Shape over Time

A load profile is power against time: the daily curve with morning and evening peaks, the weekly pattern of workdays and weekends, the seasonal swing of cooling or heating. Two buildings with identical monthly energy can need opposite photovoltaic designs if one consumes at noon and the other at 20:00. Profile shape determines self-consumption, battery value, peak demand, and export. Auditing shape, not only total, is what separates system design from bill division.

## Reading a daily profile

Typical residential profile: low overnight base (refrigeration, standby, network equipment), morning rise (shower, cooking, lighting), daytime trough if occupants leave or plateau if home, evening peak (lighting, cooking, entertainment, shower, air conditioning). Commercial profiles peak in business hours, aligning well with solar generation. The audit quantifies base load, daytime load, evening peak magnitude and timing, and ramp rates. Base load deserves attention: a 300 W overnight base is 2.4 kWh over eight hours and 7.2 kWh/day if present around the clock — often a third of household energy, invisible to occupants who think in appliances they switch.

## Profile metrics that drive design

Design-relevant metrics: energy by period (solar hours versus evening versus night), peak power and its timing, load during generation hours for self-consumption estimation, minimum daytime load for export estimation, and critical-load profile for backup. A system generating 25 kWh/day into a house using 8 kWh during solar hours self-consumes at most 8 kWh directly, whatever the annual totals say. Battery sizing uses evening/night energy to be shifted; inverter sizing uses peak; export limiting uses generation minus minimum daytime load. Each metric comes from the profile, and each design decision names the metric it used.

## Weekday, weekend, and seasonal variation

Profiles repeat with variation. Weekends shift load later and raise daytime consumption; holidays empty houses or fill them. Summer air conditioning can double evening energy; winter shower and heating loads rise in cooler regions. Annual design uses representative profiles per season and day type, weighted by frequency, or full-year interval data where available. Worst-case design (off-grid, backup) uses adverse profiles: highest load coinciding with lowest generation. Averaging away variation produces systems correct on the average day and wrong on every actual day — the profile equivalent of sizing to annual-average sun.

## Obtaining profiles

Sources in increasing resolution: monthly bills (energy only, seasonal shape), utility interval data where smart meters provide it, clamp or plug-in logging of whole house or circuits, appliance-level plug meters, and structured occupant interview for timing of major loads. Each source has bias: bills hide shape, short logging misses seasons, interviews misremember duration. Combining sources — bill totals to scale logged shape, interview to explain peaks — yields a defensible profile with stated uncertainty. Privacy matters: interval load data reveals occupancy patterns and should be handled as personal data, shared only with consent and purpose.

Profile arithmetic:

$$ E_{period} = Σ_{hours\ in\ period} P_h × 1h,     self-consumption_max,direct = Σ_h min(P_{pv,h}, P_{load,h}) × 1h $$

Example: solar-hours load averages 0.7 kW over 8 h (5.6 kWh), generation in those hours 24 kWh with hourly shape. Direct self-consumption cannot exceed 5.6 kWh and, by hourly minimum, will be less where generation peaks above load. Battery or flexible load must absorb the difference or it exports. The hourly-minimum formula, applied to measured or modelled profiles, is the honest self-consumption estimator; annual-total ratios are not.

## Quantitative checks and limits

Quantitative work on load power as a function of hour and season should always carry its assumptions in the open. The calculation above assumes representative day types weighted by frequency. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move load power as a function of hour and season by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around load power as a function of hour and season. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

> **Misconception:** Monthly kilowatt-hours divided by days describes the load well enough to size a system. Shape decides self-consumption, battery value, peak, and export. Two houses at 600 kWh/month, one daytime-loaded and one evening-loaded, are different design problems sharing only a bill total.

## Worked examples

**Example 1 — Period energies.** Profile averages: night 0–6 h at 0.30 kW, morning 6–9 h at 1.4 kW, day 9–17 h at 0.65 kW, evening 17–22 h at 2.1 kW, late 22–24 h at 0.6 kW. Energies: 1.8, 4.2, 5.2, 10.5, 1.2 kWh; total 22.9 kWh/day. Evening is 46 percent of energy in 21 percent of hours — battery and tariff design revolve around that block.

**Example 2 — Self-consumption ceiling.** Generation during solar hours 26 kWh; load during same hours 7 kWh. Direct self-consumption ceiling is 7 kWh, fraction at most 27 percent before hourly-shape losses. Claims of 80 percent self-consumption for this house without storage or load shifting fail arithmetic, however efficient the panels.

**Example 3 — Base load audit.** Overnight minimum measured 380 W. If that base persists 24 h, base energy = 0.38 × 24 = 9.1 kWh/day. Against total 22 kWh/day, base is 41 percent. Hunting base load — standby clusters, pumps, refrigeration faults, forgotten heaters — often finds the cheapest kilowatt-hours in the audit.

## Exercises

1. Profile: 0–6 h 0.25 kW, 6–9 h 1.1 kW, 9–17 h 0.55 kW, 17–22 h 1.9 kW, 22–24 h 0.45 kW. Find daily energy and evening share.
2. Solar-hours load 6.5 kWh, generation 21 kWh in same hours. Find maximum direct self-consumption fraction.
3. Overnight base 260 W, total daily energy 18 kWh. Find base energy if continuous and its share.
4. Weekday daily energy 20 kWh (5 days), weekend 26 kWh (2 days). Find weekly energy and daily average.
5. Hourly generation/load pairs (kW): (3.0, 0.8), (4.2, 0.7), (4.5, 1.5), (3.8, 0.9). Find direct self-consumption over these 4 hours and export.
6. Summer daily energy 34 kWh for 90 days, rest of year 20 kWh/day for 275 days. Find annual energy.

## Solutions

1. Energies: 1.5 + 3.3 + 4.4 + 9.5 + 0.9 = 19.6 kWh. Evening share = 9.5/19.6 ≈ 48 percent.
2. Ceiling fraction = 6.5/21 ≈ 31 percent, before hourly mismatch reduces it further.
3. Base energy = 0.26 × 24 = 6.2 kWh/day, share 35 percent.
4. Weekly = 5 × 20 + 2 × 26 = 152 kWh. Daily average = 152/7 ≈ 21.7 kWh.
5. Self-consumption = 0.8 + 0.7 + 1.5 + 0.9 = 3.9 kWh. Generation total = 15.5 kWh; export = 15.5 − 3.9 = 11.6 kWh.
6. Annual = 90 × 34 + 275 × 20 = 8560 kWh.

## Essay prompts

1. Load profile shape as design input: period energies, self-consumption ceiling, base load, seasonal variation. Why do monthly totals mislead?
2. Obtaining defensible profiles from bills, interval data, logging, and interview: biases of each source, combination strategy, privacy handling.
