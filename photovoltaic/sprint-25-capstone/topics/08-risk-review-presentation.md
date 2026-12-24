# Topic 8 — Risk Review, Commissioning Checklist, and Presentation

The design is complete on paper: 3.3 kWp array, 3 kW hybrid inverter, 7.68 kWh battery, essential-load backup, R$22,700 installed, about 6.3-year simple payback, roughly 19 hours of essential-load autonomy from a full battery. This final topic tries to break it. Risk review, failure analysis, and honest presentation are not decoration on engineering; they are where a design becomes trustworthy. A capstone that only advocates is a sales brochure. A capstone that states its assumptions, failure modes, and residual risks — and shows the checks that will catch them — is engineering.

## Failure modes, one by one

**Grid outage longer than autonomy.** Battery empties after roughly 19 hours of essential load from full, less from partial charge. Mitigation: reserve floor policy (Topic 5), load prioritisation (refrigerator and router last to shed), owner guidance on conserving during outages. Residual risk accepted and stated: multi-day outages without sun exceed the design; a generator inlet could be added if owners want that layer priced.

**Cloudy sequence with grid present.** Generation falls to about 3.7 kWh/day for days; imports rise; battery cycles shallowly. No failure, only economics: annual yield uncertainty already covers this in sensitivity analysis. The design does not promise a zero bill in any month.

**Inverter failure.** Single point of failure for generation and backup. Mitigation: reputable equipment with local warranty support, monitoring that alarms on zero generation, essential loads reverting to grid supply through a bypass arrangement so a dead inverter does not darken the house while awaiting repair. Mean repair time, not just failure rate, belongs in the review: a two-week parts delay during outage season is the scenario to plan around.

**Battery degradation and failure.** Capacity fades to perhaps 82 percent by year 10; autonomy statements made at end-of-life capacity (Topic 5). BMS failure or cell fault removes storage and possibly backup; the system should still operate grid-tied without the battery — a configuration requirement to verify, not assume. Thermal events in LFP are rare and less violent than other lithium chemistries, but siting, clearances, and manufacturer instructions are followed regardless; rarity is not a design basis.

**Roof and weather.** Wind uplift on modules, water ingress at penetrations, hail, lightning surge. Mitigations: structure fixed to roof members with sealed flashings, torque and clamp zones per manufacturer, SPDs on DC and AC sides, earthing continuity verified. Insurance implications stated for the owners to check with their insurer.

**Load growth and behaviour drift.** An air conditioner added to the backup panel, a heater in a backup outlet, shower expectations creeping toward backup. Mitigations: labelled panels and outlets, load-management relay, dossier trigger conditions ("adding any load above 500 W to the essential panel requires design review"), and monitoring data reviewed annually against the original audit.

**Tariff and rule changes.** Export credit reduction is the largest economic risk identified in Topic 7. Mitigation is structural: high self-consumption by design, storage already present, array not grossly oversized against consumption. The design remains viable, if less lucrative, at zero export credit only if self-consumption rises toward 84 percent — stated as a boundary, not a hope.

## Commissioning and handover checklist

Commissioning verifies predictions: string V_oc against temperature-corrected expectation (about 287 V at 40 °C cell temperature for this string), polarity, insulation resistance, earth continuity, RCD trip times, protection device ratings against the schedule, inverter settings (export limit, reserve floor, grid-code parameters) recorded, backup transfer tested by simulating outage with essential loads running, battery charge and discharge observed, monitoring reporting generation, consumption, self-consumption, and battery state of charge to the owners' account. Handover includes the dossier: brief, audit, calculations, drawings, schedules, settings, warranties, maintenance plan (annual inspection, cleaning as soiling requires, vegetation and shading check), and the trigger conditions for design review. A system without its dossier will be maintained by guesswork within five years.

## Presenting the design

Presentation structure mirrors the sprint: brief and exclusions first, load audit with bill cross-check, resource and yield with uncertainty, component choices with rejected alternatives, wiring and protection plan, economics with sensitivity, risks with mitigations, and the decisions reserved to the owners — battery or not, reserve floor setting, expansion provision. Every headline number carries its assumption: generation 4517 kWh in year one at PR 0.75; payback 6.3 years at stated prices and 70 percent self-consumption; autonomy about 19 hours essential load from full battery. Graphs earn their place when they show what tables hide: monthly generation versus consumption, daily profile with storage charging and discharging, sensitivity tornado of NPV against inputs. The presentation ends with what would change the design — tariff regime, whole-house backup requirement, air conditioning — so the owners see the design as a function of their choices, not a verdict delivered to them.

The critical-review habit generalises beyond this case. For any design: state the brief and exclusions, show the audit, bound the resource, justify components against alternatives, price honestly with sensitivity, enumerate failure modes with mitigations and residuals, and specify commissioning tests that compare measurement with prediction. That sequence, executed with arithmetic that recomputes, is the capstone skill. The next design will have different numbers; it should have the same skeleton.

> **Misconception:** Risk review is pessimism that weakens a proposal. The opposite: a design whose failure modes are enumerated, mitigated, and priced can be trusted, while one claiming no risks merely has unexamined ones. Owners forgive a stated residual risk that materialises; they do not forgive a surprise the designer could have foreseen.

## Worked examples

**Example 1 — Autonomy under adverse start.** Outage begins at 19:00 after a cloudy day; battery at 45 percent state of charge. Usable delivered energy above a 10 percent floor: (0.45 − 0.10) × 6.6/0.90 ≈ 2.6 kWh (approximating delivered energy proportional to charge). Essential load 0.35 kW: autonomy about 7.4 hours — through the night, not through the next day. The dossier states autonomy as a function of starting charge, not a single number.

**Example 2 — Inverter failure consequence.** Inverter down for 10 days awaiting a part, grid present, bypass feeding essential panel. Lost generation about 10 × 12.4 = 124 kWh, value roughly 124 × R$0.795 ≈ R$99. Backup unavailable during the window — the real cost is risk exposure, not energy. Monitoring alarm on day one versus discovery on day ten is worth most of the difference.

**Example 3 — Sensitivity summary for presentation.** Base NPV +R$1850. Tariff/export −20 percent: about −R$3000. Yield −10 percent: roughly −R$600. Self-consumption 55 percent: roughly −R$400. Battery lasts 15 years: about +R$4600. Presented as a ranked list, this tells owners where the design is fragile (tariff rules) and where it is robust (hardware performance), which is the information a decision needs.

## Exercises

1. Outage starts with battery at 60 percent state of charge; essential load averages 0.40 kW; usable delivered energy from full is 6.6 kWh with a 10 percent floor. Estimate autonomy. Repeat if owners shed fans, cutting essential load to 0.28 kW.
2. A three-day cloudy spell yields 1.5 PSH/day. Compute generation per day and over the spell for the 3.3 kWp array at PR 0.75, total load over the spell, and grid import assuming battery starts and ends at the same charge.
3. Inverter failure rate is assumed one failure in 12 years with 14-day repair. Estimate expected lost generation over 15 years and its value at R$0.795/kWh. State what monitoring changes.
4. Load growth adds a 1.2 kW air conditioner used 4 h/day in summer (assume 120 days/year) on the grid side. Compute added annual energy, new annual consumption, and the effect on generation coverage fraction. What design review triggers does this addition fire?
5. Export credit falls to zero. Recompute energy value at 70 percent self-consumption and simple payback. What battery reserve and load-shifting changes would you propose, and what self-consumption would restore payback to 7 years?
6. Write the commissioning prediction table for this design: five measurements, predicted values with tolerances, and the action if each is out of tolerance.

## Solutions

1. Delivered energy available: (0.60 − 0.10)/0.90 × 6.6 ≈ 3.67 kWh. Autonomy at 0.40 kW ≈ 9.2 hours. At 0.28 kW ≈ 13.1 hours. Load shedding buys time almost linearly — owner guidance is a design component.
2. Generation per day = 3.3 × 1.5 × 0.75 ≈ 3.71 kWh; spell total ≈ 11.1 kWh. Load = 30 kWh. Import ≈ 30 − 11.1 ≈ 18.9 kWh (battery net zero over the spell by assumption; losses make import slightly higher).
3. Expected failures in 15 years ≈ 15/12 = 1.25; downtime ≈ 17.5 days; lost generation ≈ 17.5 × 12.4 ≈ 217 kWh; value ≈ R$173. Monitoring does not change expected energy much; it changes detection time, warranty claim speed, and backup-risk exposure — the dominant costs.
4. Added energy = 1.2 × 4 × 120 = 576 kWh/year. New consumption = 3650 + 576 = 4226 kWh/year. Generation coverage = 4517/4226 ≈ 107 percent, down from 124 percent. Triggers: essential-panel allocation review if backup is wanted for cooling, inverter peak check, self-consumption re-estimate (summer daytime cooling actually improves self-consumption), economics update.
5. Value = 4517 × 0.70 × 0.90 ≈ R$2846/year; payback = 22700/2846 ≈ 8.0 years. Propose: lower reserve floor to cycle more energy daily, shift washer/pump/water heating into solar hours, consider daytime cooling loads. Payback 7 years needs value 22700/7 ≈ R$3243/year, i.e. self-consumed energy 3243/0.90 ≈ 3603 kWh, self-consumption fraction 3603/4517 ≈ 80 percent.
6. Example table: string V_oc ≈ 287 V at 40 °C cell temperature (±5 percent; investigate beyond, check for disconnected module near 48 V steps); insulation resistance above manufacturer/norm threshold (do not energise below); earth continuity within norm limits (remediate bonding); RCD trip at 30 mA within specified time (replace device, check wiring); backup transfer with essential loads running, no drop-out beyond specified milliseconds (check settings and panel allocation); battery charge from solar surplus observed at expected power (check BMS communication and limits). Any five with predictions, tolerances, and actions earn full credit.

## Essay prompts

1. Write the risk review for the stated design as you would deliver it: failure modes, mitigations, residual risks, and the trigger conditions that require design review. Rank by expected consequence, not by drama.
2. Present the complete design to the owners in structured prose — brief, audit, resource, components, protection, economics, risks, and their decisions — with every headline number carrying its assumption. End with what would change your design.
