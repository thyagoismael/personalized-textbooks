# Topic 3 — Peak Demand and Coincidence

Peak demand is the maximum average power over a defined interval — commonly 15 minutes for billing, instantaneous for equipment sizing. Peaks set inverter rating, service capacity, demand charges, and network reinforcement, yet they occupy minutes per month. Managing peaks by staggering, shifting, or shaving with storage is often cheaper than supplying them. Audit must measure peaks with their duration and cause, not merely record a maximum number stripped of context.

## Demand intervals and measurement

Billing demand averages power over sliding or fixed intervals, often 15 minutes, so a 10 kW load for 3 minutes inside an otherwise 1 kW quarter-hour registers demand near (10 × 3 + 1 × 12)/15 = 2.8 kW. Equipment, by contrast, sees instantaneous current and surge. Audit records both: interval demand for tariff, instantaneous and surge for inverter and protection. Clamp logging at one-minute or finer resolution captures peaks that hourly data smooth away; hourly averages understate true peak systematically. Stating the averaging interval beside every peak figure is mandatory — a peak without an interval is undefined.

## What causes residential peaks

Coincidence of thermal loads: electric shower (3–7 kW), cooking, air conditioning, water heating, clothes drying, vehicle charging (7 kW single-phase class). Two such loads overlapping define the peak; three define a rare extreme. Behavioural staggering — shower after cooking, vehicle charging scheduled overnight or solar hours — cuts peak without reducing energy service. Thermostatically controlled loads cycle, so coincidence is probabilistic: expected peak grows with number of cycling loads but saturates. Audit identifies the top few peak contributors by name; generic advice to 'reduce peak' without named loads changes nothing.

## Demand charges and peak shaving

Where tariffs charge for demand (kW) as well as energy, one 15-minute excursion can set a month's demand charge. Battery peak shaving discharges during predicted peaks, requiring reserve, forecasting, and enough power and energy for peak duration. Photovoltaic generation shaves only peaks coinciding with sun; evening peaks need storage or shifting. Shaving economics compare demand-charge saving per kilowatt-month against battery degradation and reserve opportunity cost. A battery cycling daily for energy shifting may be empty at the billing peak; dispatch must prioritise the peak event. Audit quantifies peak magnitude, timing predictability, and duration — the three inputs shaving design needs.

## Peak and network capacity

Service breaker, feeder, and transformer are sized for coincident peak with margins; photovoltaic export creates a reverse peak at midday that can bind network capacity as treated earlier. Load peak and generation peak are separate design events at opposite hours. Managed vehicle charging and flexible loads flatten both. At building scale, peak reduction defers service upgrade cost; at street scale, coincidence across houses (diversity) means transformer peak is far below sum of house peaks. Audit at the right aggregation level — appliance, house, street — matches the decision being made.

Demand arithmetic:

$$ P_{demand,15min} = E_{15min}/0.25h,     coincidence = P_{peak,coincident}/ΣP_{individual\ maxima} $$

Example: shower 5.5 kW for 10 min, air conditioner 1.4 kW continuous, base 0.4 kW. Instantaneous peak 7.3 kW. Fifteen-minute demand if shower occupies 10 of the 15 minutes: energy = 5.5 × (10/60) + 1.8 × 0.25 = 0.917 + 0.45 = 1.367 kWh; demand = 1.367/0.25 ≈ 5.5 kW. Inverter must supply 7.3 kW plus surge if backing up these loads; billing sees 5.5 kW. Same event, two correct numbers for two purposes.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move maximum demand over a stated interval by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around maximum demand over a stated interval. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with maximum demand over a stated interval is to test the limiting cases before trusting a detailed model. When maximum demand over a stated interval tends toward zero, the result should approach flat load and peak equal to average; when it becomes large, thermal-load coincidence should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: kilowatts for minutes setting monthly charges. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** Peak demand is the sum of appliance ratings, and reducing energy automatically reduces peak. Coincidence, duty, and interval averaging separate nameplate sum from measured peak, and energy measures (efficient lighting) may leave thermal-load peaks untouched. Peak is managed by timing and named large loads.

## Worked examples

**Example 1 — Interval demand.** A 7 kW dryer runs 6 minutes in a 15-minute interval with other load 1.2 kW throughout. Interval energy = 7 × 0.1 + 1.2 × 0.25 = 1.0 kWh. Demand = 1.0/0.25 = 4.0 kW. Instantaneous peak was 8.2 kW. Billing and equipment see different peaks from the same event.

**Example 2 — Staggering saving.** Shower 5.5 kW and oven 2.2 kW overlap with base 0.5 kW: peak 8.2 kW. Staggering shower after cooking: peak becomes max(5.5, 2.2) + 0.5 = 6.0 kW, reduction 2.2 kW with identical energy service. At a generic demand charge of R$25/kW-month, saving ≈ R$55/month where such tariff applies.

**Example 3 — Battery shaving energy.** Peak exceeds target by 3 kW for 40 minutes. Battery must deliver 3 × 40/60 = 2.0 kWh at 3 kW power, plus losses. A battery with 10 kWh usable but 2 kW discharge rating cannot shave this peak: power rating binds before energy. Both ratings enter shaving design.

## Exercises

1. A 6 kW load runs 5 minutes in a 15-minute interval, other load 0.8 kW constant. Find interval demand and instantaneous peak.
2. Nameplate maxima sum 22 kW, measured coincident peak 7.7 kW. Find coincidence and diversity factors.
3. Demand charge generic R$30/kW-month; peak reduced from 9 kW to 6.5 kW by scheduling. Find monthly and annual saving.
4. Battery shaving: excess peak 2.5 kW for 1.5 h. Find delivered energy needed; with 90 percent discharge efficiency, stored energy drawn?
5. Vehicle charging 7.4 kW scheduled from 19:00 peak to solar hours. State effects on house peak, self-consumption, and export, one sentence each.
6. Hourly average maximum is 3.1 kW; one-minute logging shows peak 6.8 kW. Explain the discrepancy and which figure sizes a backup inverter.

## Solutions

1. Interval energy = 6 × 5/60 + 0.8 × 0.25 = 0.7 kWh. Demand = 0.7/0.25 = 2.8 kW. Instantaneous peak = 6.8 kW.
2. Coincidence = 7.7/22 = 0.35. Diversity = 22/7.7 ≈ 2.86.
3. Monthly saving = 2.5 × 30 = R$75. Annual ≈ R$900.0.
4. Delivered = 2.5 × 1.5 = 3.75 kWh. Stored drawn = 3.75/0.90 ≈ 4.2 kWh.
5. House evening peak falls by up to 7.4 kW if charging was coincident. Self-consumption rises as charging absorbs solar generation. Midday export falls correspondingly, easing voltage rise.
6. Hourly averaging smooths brief thermal-load coincidences; one-minute data captures them. Backup inverter sizing uses instantaneous/surge peak (6.8 kW class plus surge), while billing demand uses its defined interval.

## Essay prompts

1. Peak demand: intervals, coincidence, causes, demand charges, shaving design. Why must every peak figure carry its averaging interval?
2. Managing peaks by staggering, scheduling, flexible load, and storage: quantify each on a stated household case and state failure modes.
