# Topic 8 — The Audit Method: From Inventory to Design Inputs

This closing topic assembles the audit into a method with deliverables: inventory, measurement, profile, reconciliation, efficiency ranking, and design inputs for architecture and sizing. A complete audit answers, with numbers and uncertainty: how much energy, when, at what peak, which loads are critical, what efficiency removes, and what remains for generation to serve. Anything less transfers guesswork into sizing, where it becomes hardware cost.

## Step 1–2: bills, inventory, interview

Collect twelve months of bills for energy level and seasonality; inventory appliances with rating, quantity, location, and estimated use; interview occupants on routines, occupancy, planned changes (vehicle, heating, occupants, home working), outage experience, and service priorities. Planned changes are design inputs, not gossip: a vehicle arriving next year adds more load than the existing house in some cases. Inventory plus interview produces a first bottom-up estimate whose disagreement with bills is itself diagnostic. Privacy and consent govern data collection; the audit purpose is stated before meters are installed.

## Step 3–4: measurement and profile construction

Measure whole-premises profile where possible, major appliances by plug meter, standby clusters, and overnight base. Construct representative profiles by day type and season, period energies, peak demand with interval, critical-load table. Reconcile bottom-up inventory to metered totals within a stated residual, hunting missing loads until residual is explained or bounded. Record data-quality log: sources, periods, gaps, corrections, uncertainty. The profile, not the bill average, passes to architecture and sizing.

## Step 5–6: efficiency ranking and post-efficiency load

Rank efficiency measures by cost of saved energy with profile/peak effects; select measures beating generation cost or meeting other stated criteria; construct post-efficiency load profile. Generation is sized to post-efficiency load. Where measures are deferred, record reason and revisit trigger. Efficiency and generation proposals presented together, with sequence, prevent the stranded-oversize failure. Savings verification method is agreed before measures are installed, ideally with baseline profile already measured in step 3.

## Deliverables and handover to sizing

Audit deliverable list: annual and monthly energy with uncertainty; representative daily profiles by season/day type; period energies (solar, evening, night); peak demand magnitude, interval, timing, causes; base load; critical-load table (power, energy, surge, endurance need); efficiency measures ranked with costs and effects; post-efficiency design load; planned load changes; data-quality and assumptions log. Sizing then proceeds: array from energy and resource, inverter from peak and export limit, battery from shiftable/critical energy and power, cables from current and drop. Each sizing input traces to an audit line; traceability is the audit's value.

Audit closure checks:

$$ ΣE_{appliances} + residual = E_{metered},     E_{post-efficiency} = E_{baseline} - ΣE_{saved,selected} $$

$$ design\ inputs = \{E_{period}, P_{peak}, P_{critical}, E_{critical}, profile_{season,daytype}\} $$

Example closure: metered annual 7,600 kWh; inventory reconciles to 7,250 with residual 350 (4.6 percent, bounded and attributed to minor unmetered loads); selected efficiency saves 1,150 kWh/year; post-efficiency design load 6,450 kWh/year with evening peak reduced from 7.8 to 6.1 kW by water-heating and lighting measures. Sizing uses 6,450 and the new profile, with sensitivity at residual and savings uncertainty. Every number has a source line.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around reconciled load audit deliverables for sizing. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with reconciled load audit deliverables for sizing is to test the limiting cases before trusting a detailed model. When reconciled load audit deliverables for sizing tends toward zero, the result should approach known constant load needing no audit; when it becomes large, unreconciled residual and planned changes should dominate risk. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: annual kilowatt-hours, period energies, kilowatt peaks. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

Quantitative work on reconciled load audit deliverables for sizing should always carry its assumptions in the open. The calculation above assumes twelve months bills plus campaign measurement reconciled. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** A load audit is a list of appliances and wattages. The deliverable is reconciled, time-resolved, uncertainty-stated design input: period energies, peaks, critical loads, efficiency-ranked post-efficiency profile. An inventory without reconciliation and shape cannot size a system defensibly.

## Worked examples

**Example 1 — Bottom-up versus bill.** Inventory estimate 5,900 kWh/year; bills 7,400 kWh. Gap 1500 kWh, 20 percent of metered. Overnight base measurement finds unexplained 170 W continuous: 1489 kWh/year, explaining nearly all gap. Audit found a load — likely pump, heater, or faulty refrigeration — worth more than any sizing refinement.

**Example 2 — Post-efficiency sizing input.** Baseline daily load 23 kWh, solar-hours load 7 kWh, evening peak 8.2 kW. Selected measures save 4.5 kWh/day, mostly evening water heating and lighting; post-efficiency load 18.5 kWh/day, peak 5.8 kW (shower peak largely displaced). Array, battery, and inverter all size smaller; battery evening shift requirement falls most because savings concentrate in discharge hours.

**Example 3 — Planned load change.** Vehicle planned: 12,000 km/year at 0.17 kWh/km = 2040 kWh/year, about 5.6 kWh/day, comparable to half the house load. Charging scheduled solar hours raises self-consumption and daytime load; evening charging raises peak by charger rating. Audit records the plan and charging strategy as design inputs with timing, not as a footnote.

## Exercises

1. Metered annual 6,900 kWh; inventory 6,200; residual attributed bound 300 kWh unexplained beyond minor loads. Find residual, fraction, and audit action.
2. Baseline 26 kWh/day; selected efficiency saves 5.2 kWh/day. Post-efficiency load? Array yield 4.0 kWh/kWp/day; array for energy balance before/after?
3. Critical loads: average 210 W, daily energy 5.0 kWh, surge peak 2.6 kW. State battery usable energy for 24 h endurance and inverter surge requirement.
4. List six audit deliverables and the sizing decision each feeds.
5. Planned heat-pump water heater replaces resistive: shower energy 1.8 kWh/day, COP 3.2. Find post-measure energy and saving; state peak effect qualitatively.
6. Why are planned load changes and occupant interview part of engineering audit rather than sales conversation?

## Solutions

1. Residual = 700 kWh, fraction 10 percent. Beyond the 300 kWh minor-load bound, about 400 kWh unexplained: continue hunt (base load, water heating, pumps) before final sizing; report uncertainty meanwhile.
2. Post-efficiency = 20.8 kWh/day. Array before = 26/4.0 = 6.5 kWp; after = 20.8/4.0 = 5.2 kWp; avoided 1.3 kWp.
3. Usable battery at least 5.0 kWh for 24 h at stated critical energy (average check: 0.21 × 24 ≈ 5.0 kWh, consistent), plus reserve/degradation margin. Inverter surge rating must exceed 2.6 kW coincident surge, continuous rating above critical coincident running load.
4. Annual/monthly energy → array energy sizing. Period energies/profile → self-consumption, battery shift. Peak demand/timing → inverter, service, demand management. Critical-load table → backup inverter/battery. Efficiency ranking → post-efficiency load. Planned changes → expansion/modularity. Data-quality log → uncertainty/sensitivity. Any six with mapping.
5. Post-measure = 1.8/3.2 ≈ 0.56 kWh/day. Saving ≈ 1.24 kWh/day. Peak effect: resistive shower peak (kilowatts, morning/evening) replaced by heat-pump input of roughly a third the thermal power, schedulable to solar hours, cutting peak and improving self-consumption.
6. Future loads change sizing, architecture, and expansion decisions more than measurement refinements do; interview reveals routines, priorities, outage cost, and plans that no meter records. Engineering design to a load that is about to change is precise waste.

## Essay prompts

1. Present the complete audit method from bills and inventory to reconciled design inputs, with closure checks and deliverable-to-sizing traceability.
2. Audit failure modes: unreconciled inventory, unrepresentative sampling, nameplate arithmetic, ignored planned loads, efficiency after sizing. Quantify one failure's sizing consequence.
