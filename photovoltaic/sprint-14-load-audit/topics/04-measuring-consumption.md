# Topic 4 — Measuring Consumption Safely and Well

Audit quality is measurement quality. Plug-in energy meters, clamp loggers, smart-meter data, and appliance nameplates each measure different things with different errors. Measurement in fixed wiring belongs to qualified professionals; plug-in and non-invasive methods cover most household audit needs safely. This topic covers instrument choice, sampling, calibration sanity checks, and uncertainty statements that make audit numbers defensible.

## Instruments and what they actually measure

Plug-in energy meters measure voltage, current, power factor, and accumulated energy for one appliance at a socket — ideal for refrigerator, washing machine, entertainment clusters. Accuracy at low power and low power factor varies; standby measurements of a few watts need meters specified for that range. Clamp current transformers measure current only; power requires voltage and power-factor assumptions unless the logger measures voltage too. Smart-meter interval data measures whole-premises import/export accurately for billing, at 5–60 minute resolution. Nameplates measure nothing; they bound. Choosing instrument by question — appliance energy, whole-house profile, peak, standby — prevents precise answers to the wrong quantity.

## Sampling, duration, and representativeness

Cycling loads need logging over many cycles: a refrigerator measured for one hour may be all-on or all-off; a week captures duty, defrost, and door-opening patterns. Seasonal loads need seasonal measurement or modelled correction. Sampling interval must resolve events of interest: one-minute data for peaks, hourly for energy shape, instantaneous capture for surge. Short campaigns extrapolated to annual energy carry uncertainty that must be stated: a week in mild weather does not measure summer air conditioning. Audit plans state duration, season, and extrapolation method beside results.

## Sanity checks and reconciliation

Measured appliance energies should sum, with an explicit residual, to metered total over the same period. Residual larger than about 15–20 percent signals missed loads or measurement error. Base load from overnight minimum should reconcile with always-on inventory. Bill energy should reconcile with logged total scaled to the billing period. Discrepancies are investigated, not averaged away: they locate forgotten loads — pumps, heaters, faulty refrigeration, neighbour-shared circuits, meter misreading. Reconciliation is the audit's internal proof, equivalent to flow identity in architecture analysis.

## Safety and legality of measurement

Plug-in meters are used within their current rating, never for high-power fixed appliances beyond rating, and never as permanent installation substitutes. Clamp loggers around insulated conductors by qualified persons where switchboards must be opened; opening switchboards and working on fixed wiring is NR-10 professional work, not audit homework. Measurement must not defeat protection, overload sockets, or leave temporary wiring in place. Data privacy: interval consumption reveals occupancy and routine; store and share it as personal data with consent. A measurement plan that is unsafe or invasive fails regardless of data quality.

Uncertainty and reconciliation arithmetic:

$$ residual = E_{meter} - ΣE_{appliances},     residual\ fraction = residual/E_{meter} $$

$$ E_{annual,estimated} = E_{measured\ period} × (days_{year}/days_{measured}) × seasonal\ correction $$

Example: metered week 148 kWh; appliance inventory sums 121 kWh; residual 27 kWh, 18 percent. Before sizing generation, find the missing fifth: overnight base check, water heating, pump, or measurement gaps. Sizing to the inventory total would undersize by nearly a fifth; sizing to meter total without understanding composition misallocates efficiency effort. Both totals are needed, reconciled.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around measured energy with stated uncertainty. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with measured energy with stated uncertainty is to test the limiting cases before trusting a detailed model. When measured energy with stated uncertainty tends toward zero, the result should approach perfect measurement and zero residual; when it becomes large, sampling representativeness should dominate uncertainty. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: percent-level residuals on hundreds of kilowatt-hours. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

Quantitative work on measured energy with stated uncertainty should always carry its assumptions in the open. The calculation above assumes instrument accuracy and sampling as stated. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** A clamp meter reading of current times nominal voltage gives power, and a day of logging gives annual energy. Power factor, voltage variation, duty cycles, and seasonality each break those shortcuts. Measurement without stated method, duration, and uncertainty is anecdote with decimals.

## Worked examples

**Example 1 — Power factor error.** Clamp reads 4.0 A on a 220 V circuit; naive power = 880 W. True power factor is 0.72 (motor load), so real power ≈ 880 × 0.72 ≈ 634 W. The naive figure overstates real power by (880 − 634)/634 ≈ 39 percent. Current-only measurement needs power-factor correction for motor and electronic loads.

**Example 2 — Refrigerator logging duration.** One-hour measurement during compressor-on period: 150 W, extrapolated 3.6 kWh/day. Week-long logging: average 62 W, 1.49 kWh/day. The short measurement overstates by factor 2.4. Duty-cycle loads demand long logging; the instrument was accurate, the sampling was not.

**Example 3 — Residual hunt.** Metered month 540 kWh; inventory 430 kWh; residual 110 kWh (20 percent). Overnight base measured 420 W against inventoried always-on 180 W: unexplained base 240 W × 24 × 30/1000 ≈ 173 kWh/month, most of the residual. A faulty pump or heater is the likely find; audit continues until residual is explained or bounded.

## Exercises

1. Clamp current 6.5 A at 127 V, power factor 0.85. Find naive and real power, and percentage overstatement.
2. Metered fortnight 310 kWh; inventory sum 255 kWh. Find residual and fraction; state the audit implication.
3. Appliance measured 1.9 kWh over 3 days. Estimate monthly (30-day) and annual energy, stating the representativeness caveat in one sentence.
4. Standby cluster measures 28 W. Find annual energy and cost at R$0.92/kWh.
5. A plug meter rated 10 A is proposed for a 5.5 kW, 220 V shower circuit. Assess current and suitability.
6. Why does hourly smart-meter data understate peak demand for inverter sizing, and what logging resolution is appropriate?

## Solutions

1. Naive = 6.5 × 127 ≈ 826 W. Real = 825 × 0.85 ≈ 702 W. Overstatement ≈ 18 percent relative to real power.
2. Residual = 55 kWh, fraction 18 percent. Inventory misses about a sixth of consumption; find missing loads before sizing or efficiency ranking.
3. Monthly ≈ 1.9 × 10 = 19 kWh. Annual ≈ 1.9/3 × 365 ≈ 231 kWh, valid only if the 3 days represent seasonal and usage variation, which must be argued, not assumed.
4. Annual = 0.028 × 8760 ≈ 245 kWh. Cost ≈ 245 × 0.92 ≈ R$226/year.
5. Shower current = 5500/220 = 25 A, far above the 10 A plug meter rating and typically a fixed circuit, not a socket load. Unsuitable and unsafe; measure by nameplate/duty calculation or qualified professional methods.
6. Hourly averaging smooths minute-scale coincidences of thermal loads. Peak/inverter work needs one-minute or finer logging, plus surge capture for motor starting; hourly data suits energy shape.

## Essay prompts

1. Instrument choice by audit question: plug meters, clamp loggers, smart-meter data, nameplates. Errors, sampling duration, reconciliation, safety boundaries.
2. Design a two-week household measurement campaign that reconciles to the bill within a stated residual, with privacy and safety provisions.
