# Topic 7 — Seasonality, Variation and Data Quality

Load varies by hour, day, season, weather, occupancy, and year. Audit estimates annual and design quantities from finite samples, so uncertainty quantification is part of the result. A load figure without period, season, and uncertainty invites false precision in sizing. This topic treats variation sources, sampling strategy, weather normalisation, and honest reporting of ranges.

## Sources of variation

Weather drives cooling, heating, refrigeration duty, and water-heating inlet temperature. Occupancy drives cooking, shower, laundry, entertainment. Calendar drives weekday/weekend and holiday patterns. Appliance stock changes as devices are bought, fail, and are replaced. Behaviour drifts with tariffs and feedback. Each source has timescale and magnitude; audit design samples across the variations that matter for the decision. Sizing backup for a house measured only while occupants travelled is a sampling failure, not bad luck. Recording context — dates, weather, occupancy, unusual events — beside measurements allows later interpretation and correction.

## Sampling and annualisation

Annual energy from a short campaign multiplies sampling error by extrapolation. A week measured at 150 kWh annualises to 7,800 kWh naively, but if that week was mild and half-empty, true annual may differ by tens of percent. Better annualisation anchors to twelve months of bills for total energy and uses campaigns for shape and composition, scaling shape to bill total. Seasonal profiles weighted by season length annualise transparently. Uncertainty statements combine instrument error (small), sampling variation (large), and extrapolation assumptions (dominant). Reporting a range — annual load 6,800–7,600 kWh, design value 7,200 — is more useful than a point value pretending exactness.

## Weather normalisation

Cooling energy correlates with cooling degree-days: sum over days of positive difference between mean temperature and a base, commonly near 24–26 °C for cooling-dominated buildings (base chosen by fit, not dogma). Regressing monthly energy against degree-days separates weather-sensitive from base consumption and predicts consumption in a typical year. The same logic applies to solar generation variability between years. Normalisation prevents crediting efficiency measures for mild weather or blaming systems for heatwaves. Audit reports whether figures are as-measured, weather-normalised, or design worst-case; mixing the three in one comparison invalidates it.

## Data quality checks

Checks include: totals reconciliation against bills; profile plausibility (base load, peaks, timing); missing-interval handling stated, not silently interpolated; clock and timezone alignment between load and generation data; unit audit (W versus kW, cumulative versus interval energy); outlier investigation before deletion. Smart-meter and logger data contain gaps, resets, and cumulative-register rollovers that naive processing turns into phantom loads. A data-quality log — source, period, resolution, gaps, corrections — accompanies every audit dataset. Decisions sized on unexamined data inherit its defects at full cost.

Variation arithmetic:

$$ CV = σ/mean,     standard\ error\ of\ mean ≈ σ/√n\ (independent\ days) $$

Example: daily energy mean 21 kWh, standard deviation across days 5 kWh. One week of measurement: standard error ≈ 5/√7 ≈ 1.9 kWh/day, about 9 percent of mean, before seasonal bias. Four weeks spread across seasons cut random error to about 4.5 percent and, more importantly, sample seasonal variation. Sampling design beats instrument precision: a 1 percent meter for one unrepresentative week loses to a 3 percent meter across seasons.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move uncertainty in annualised load estimates by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around uncertainty in annualised load estimates. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with uncertainty in annualised load estimates is to test the limiting cases before trusting a detailed model. When uncertainty in annualised load estimates tends toward zero, the result should approach constant load and exact annualisation; when it becomes large, seasonal sampling bias should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: percent-level to tens-of-percent annualisation error. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** More decimal places and a precise meter make an audit accurate. Representativeness dominates: season, occupancy, and weather sampling errors dwarf instrument error. Accuracy claims must address sampling and extrapolation, not only device specification.

## Worked examples

**Example 1 — Annualisation error.** Mild-season week measures 126 kWh (18 kWh/day). Naive annual = 18 × 365 = 6570 kWh. Bills show true annual 7,900 kWh, daily average 21.6 kWh. The campaign week understates annual by 17 percent because summer cooling was absent. Anchoring shape to bill total corrects the level while keeping composition insight.

**Example 2 — Degree-day separation.** Monthly energy model fitted: E_month = 380 + 9.5 × CDD kWh, CDD cooling degree-days base 25 °C. A month with CDD 60 predicts 950.0 kWh; CDD 120 predicts 1520.0 kWh. Base consumption 380 kWh/month is weather-independent; cooling adds 9.5 kWh per degree-day. Efficiency evaluation compares coefficients before/after, not raw months with different weather.

**Example 3 — Missing data bias.** Logger misses the 17:00–22:00 evening peak on 3 of 14 days due to battery failure. Treating missing as zero understates daily energy by roughly evening share (35 percent) on those days, biasing campaign mean down by about 8 percent. Correct handling flags gaps, excludes or imputes by stated method, and reports sensitivity. Silent zeros are the worst option.

## Exercises

1. Daily energy mean 19 kWh, standard deviation 4.5 kWh. Find standard error of mean for 7 and 28 independent days, as percent of mean.
2. Campaign week 140 kWh in winter; bills annual 8,400 kWh. Naive annualised estimate and percentage error?
3. Model E_month = 320 + 11 × CDD. Predict months with CDD 40 and 110. State base consumption.
4. Logger gaps remove 12 percent of intervals, concentrated at midday. State bias direction for energy total and self-consumption estimate if gaps treated as zero.
5. List four data-quality checks before sizing from interval data.
6. Design value from range 6,500–7,500 kWh/year: state how sizing should use the range for grid-tie versus off-grid decisions.

## Solutions

1. SE_7 = 4.5/√7 ≈ 1.7 kWh/day, 9 percent of mean. SE_28 = 4.5/√28 ≈ 0.85 kWh/day, 4.5 percent. Seasonal bias additional.
2. Naive annual = 140 × 52 ≈ 7280 kWh (or 20 × 365 = 7,300). Error versus 8,400: about 13 percent low. Winter week misses summer cooling.
3. CDD 40: 760 kWh. CDD 110: 1530 kWh. Base 320 kWh/month weather-independent in this model.
4. Energy total biased low; midday load understated, so self-consumption underestimated and export overestimated. Gaps must be flagged and handled by stated imputation/exclusion with sensitivity.
5. Any four: bill reconciliation; profile plausibility; gap/missing handling; clock alignment; unit audit; outlier investigation; cumulative-register reset handling.
6. Grid-tie sizing can use central value with sensitivity, since error costs money gradually. Off-grid/backup sizing uses adverse end of range (high load, low generation) because shortfall costs service failure; the range thus enters decisions asymmetrically.

## Essay prompts

1. Uncertainty in load audit: variation sources, sampling design, annualisation anchored to bills, reporting ranges. Why does representativeness dominate instrument precision?
2. Weather normalisation by degree-days: model fitting, base versus weather-sensitive load, evaluating efficiency without weather confounding.
