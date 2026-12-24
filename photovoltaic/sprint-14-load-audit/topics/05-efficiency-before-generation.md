# Topic 5 — Efficiency Before Generation

The cheapest kilowatt-hour is usually the one not consumed. Efficiency measures — lighting, refrigeration, insulation, shading, efficient air conditioning, standby elimination, solar water heating — reduce load before array and battery are sized, shrinking every downstream component. The audit ranks measures by cost per kilowatt-hour saved over measure life, compares with cost per kilowatt-hour generated, and sequences efficiency first where it wins. Generation sized to waste locks in waste for decades.

## Cost of saved energy

Cost of saved energy divides annualised measure cost by annual energy saved. A measure costing R$600, lasting 10 years, saving 400 kWh/year has simple cost 600/(10 × 400) = R$0.15/kWh saved, before discounting and maintenance. Photovoltaic generation cost per kilowatt-hour, computed in the economics sprint, is commonly higher. Measures are ranked into a conservation supply curve: cheapest saved kilowatt-hours first, until marginal saved cost meets generation cost. Non-energy benefits — comfort, noise, reliability, avoided peak — and non-energy costs — hassle, aesthetics — enter explicitly where they matter. Rebound, where efficiency savings are partly taken as increased service, is real but rarely total; assume a stated fraction rather than ignoring or exaggerating it.

## Where household energy goes

In many Brazilian households, electric shower water heating, refrigeration, air conditioning, lighting, and standby clusters dominate. Each has an efficiency lever: solar water heating or heat-pump water heating displaces resistive shower energy; modern inverter air conditioners and building shading/insulation cut cooling; efficient refrigerators halve older units' consumption; LED lighting cuts lighting energy by most of an order of magnitude against incandescent; switched power strips or smart plugs eliminate standby clusters. Audit measures the actual shares before prescribing: a house without air conditioning gains nothing from cooling advice, and a house with a faulty refrigerator gasket needs repair before replacement analysis.

## Efficiency changes profile and peak, not only total

Measures differ in timing. Solar water heating removes morning/evening shower peaks. Efficient lighting cuts evening load, reducing battery discharge need. Shading cuts afternoon cooling, reducing both peak and export coincidence. Standby elimination cuts base load around the clock, improving off-grid autonomy disproportionately. Efficiency evaluation therefore reports energy, peak, and period effects, feeding architecture and sizing with the post-efficiency profile. Sizing generation before efficiency, then retrofitting efficiency, strands oversized array exporting at low value — sequence is an economic decision, not a preference.

## Limits and honest accounting

Efficiency cannot remove energy services people actually want, and deep retrofits face diminishing returns: the first measures are cheap, the last approach generation cost. Embodied energy and disposal of replaced appliances, remaining life of existing equipment, and landlord-tenant split incentives constrain real programmes. Savings estimates need measurement or conservative engineering factors; vendor savings claims are hypotheses. The audit states baseline, measure, expected saving with uncertainty, cost, life, and verification method. Efficiency-first is a ranking discipline, not a slogan: where generation is genuinely cheaper per kilowatt-hour than the next efficiency measure, generation wins and the curve says so.

Ranking arithmetic:

$$ CSE = annualised\ cost / annual\ kWh\ saved,     payback = measure\ cost/(annual\ saving × energy\ price) $$

Example: replacing ten 60 W incandescent lamps used 4 h/day with 8 W LEDs. Saving per lamp 52 W; total 520 W × 4 h = 2.08 kWh/day, about 759 kWh/year. At R$25 per lamp, cost R$250; simple payback at R$0.90/kWh is 250/(759 × 0.90) ≈ 0.37 years. Few generation investments repay in under five months. The conservation supply curve exists to find such measures before sizing anything.

## Quantitative checks and limits

A useful habit with cost per kilowatt-hour saved versus generated is to test the limiting cases before trusting a detailed model. When cost per kilowatt-hour saved versus generated tends toward zero, the result should approach no waste and no saving available; when it becomes large, diminishing returns should eventually favour generation. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: reais per kilowatt-hour saved versus generated. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

Quantitative work on cost per kilowatt-hour saved versus generated should always carry its assumptions in the open. The calculation above assumes measure life, saving, and energy price as stated. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** Efficiency is a moral preliminary; real engineering sizes generation to the load as found. Load as found includes waste whose removal costs less per kilowatt-hour than generation, and sizing to it overspends on array, battery, and inverter for decades. Ranking by cost of saved energy is engineering, not virtue signalling.

## Worked examples

**Example 1 — Refrigerator replacement.** Old refrigerator averages 110 W (2.64 kWh/day, 964 kWh/year). Efficient replacement averages 55 W (482 kWh/year). Saving ≈ 482 kWh/year, worth about R$434/year at R$0.90/kWh. At replacement cost R$2,800 and 12-year life, simple CSE = 2800/(12 × 482) ≈ R$0.48/kWh saved, competitive with generation and cutting base load continuously.

**Example 2 — Solar water heating displacement.** Electric shower energy 1.6 kWh/day. Solar thermal with electric backup displaces 75 percent: saving 1.2 kWh/day, about 438 kWh/year, and removes much of a 5.5 kW morning/evening peak load. Array that would have generated that energy, at yield 1,500 kWh/kWp/year, is 0.29 kWp not bought; battery and inverter peak relief come additionally.

**Example 3 — Standby elimination.** Standby cluster 45 W continuous = 394 kWh/year. Smart strip costing R$120 eliminates 80 percent: saving 315 kWh/year worth R$284/year. Payback ≈ 0.42 years. Base-load measures also extend off-grid autonomy hour for hour.

## Exercises

1. Measure costs R$900, life 8 years, saves 350 kWh/year. Find simple cost of saved energy and payback at R$0.95/kWh.
2. Replace six 100 W lamps (3 h/day) with 12 W LEDs. Find annual saving and, at R$30/lamp, payback at R$0.90/kWh.
3. Air conditioner upgrade saves 1,100 kWh/year, cost premium R$1,600, life 10 years. CSE and payback at R$0.90/kWh?
4. Shower energy 2.0 kWh/day; heat-pump water heating COP 3 displaces resistive heating. Find new electricity use and saving per day/year.
5. Efficiency programme cuts daily load from 24 to 19 kWh. Array yield 4.2 kWh/kWp/day after losses. Find array size before/after for energy balance and capacity avoided.
6. State two reasons a measure with CSE below generation cost might still be deferred, and how audit records them.

## Solutions

1. CSE = 900/(8 × 350) ≈ R$0.32/kWh. Annual saving value = 350 × 0.95 = R$332. Payback = 900/332 ≈ 2.7 years.
2. Saving per lamp 88 W; total 528 W × 3 h = 1.58 kWh/day, annual ≈ 578 kWh. Cost R$180. Payback = 180/(578 × 0.90) ≈ 0.35 years.
3. CSE = 1600/(10 × 1100) ≈ R$0.15/kWh. Payback = 1600/(1100 × 0.90) ≈ 1.6 years.
4. New use = 2.0/3 ≈ 0.67 kWh/day. Saving ≈ 1.33 kWh/day, about 487 kWh/year.
5. Before: 24/4.2 ≈ 5.7 kWp. After: 19/4.2 ≈ 4.5 kWp. Avoided ≈ 1.2 kWp, plus battery/inverter relief.
6. Any two: remaining life of existing equipment (early replacement wastes embodied value); capital constraint or split incentives; disruption/aesthetics; uncertainty in savings; rebound. Audit records them as explicit constraints or cost adjustments, not silent omissions.

## Essay prompts

1. Conservation supply curve: cost of saved energy, ranking, comparison with generation cost, rebound, and sequencing efficiency before sizing. Include calculations.
2. Efficiency effects on profile and peak: water heating, lighting, cooling, standby. Why does timing of savings change architecture value?
