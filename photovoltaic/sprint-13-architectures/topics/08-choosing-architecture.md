# Topic 8 — Choosing an Architecture: Decision Framework

Architecture choice is a decision under stated requirements: energy saving, backup, autonomy, budget, roof and connection constraints, tariff, outage pattern, and tolerance for complexity. This closing topic assembles the sprint into a framework: define the service, audit the load, quantify flows and values, test each architecture against hard constraints, then compare lifecycle cost among survivors. Equipment selection comes last. Most disappointing systems were not badly built; they were the wrong architecture for the service actually wanted.

## Define the service first

Questions that decide architecture: Is backup required, for which loads, how long, how often do outages occur and what do they cost? Is grid connection available, at what capacity and export limit? What tariff and compensation apply, and how might they change? Is the goal bill reduction, independence, resilience, or carbon reduction, and in what priority? A household with rare short outages and generous export compensation needs grid-tie simplicity. A rural property with daily outages and refrigeration losses needs hybrid or off-grid with generator. Writing the service definition, with numbers, before quotations prevents vendors from defining it by inventory.

## Hard constraints filter architectures

Connection capacity and hosting limit cap export and array size. Roof area, structure, and shading cap generation. Critical-load surge and energy cap backup promises. Battery location, ventilation, and fire separation constrain storage. Budget caps everything. Architectures failing a hard constraint are eliminated regardless of brochure merit. Constraints are verified by measurement and documents — service rating, utility requirements, structural assessment, load audit — not assumed. The load audit of the next sprint and sizing sprint that follows supply the numbers this framework consumes.

## Lifecycle comparison among survivors

Surviving architectures compare on lifecycle cost for equal service: capital, replacements, maintenance, fuel, grid purchases, export revenue, curtailment, and residual value, discounted at a stated rate, with sensitivity to tariff and degradation assumptions. Equal service is the hard part: comparing grid-tie (no backup) with hybrid (backup) on cost alone prices backup at zero. Either monetise backup value from outage cost, or present cost difference as the price of the backup service for explicit decision. Sensitivity analysis shows which assumption flips the ranking; a decision robust across plausible tariffs beats one optimal at a point estimate.

## Decision record and review triggers

The chosen architecture, service definition, assumptions, and rejected alternatives belong in a decision record the owner keeps. Review triggers — tariff change, load change (vehicle, heating, occupancy), outage pattern change, battery state of health, connection rule change — prompt dispatch or expansion review. Systems are long-lived; requirements move. Modular architecture that allows battery addition, array expansion, or export-limit renegotiation preserves options at modest premium. The framework's product is not only a system but a documented reasoning chain that future decisions can update instead of restart.

Lifecycle comparison skeleton:

$$ NPV = -C_0 + Σ_t (savings_t + export\ revenue_t + backup\ value_t - O\&M_t - replacements_t)/(1+r)^(t) $$

Example: hybrid premium over grid-tie R$20,000. Annual shifting margin R$900, backup value from avoided outage losses R$1,500/year, extra maintenance R$200/year, battery replacement R$14,000 at year 11, discount rate 8 percent. Annual net benefit R$2,200; present value of 15 years of benefit ≈ 2,200 × 8.56 ≈ R$18,800; replacement present value ≈ 14,000/1.08¹¹ ≈ R$6,000. NPV ≈ −20,000 + 18,800 − 6,000 = −R$7,200: hybrid not justified on these values. If outage cost doubles, backup value R$3,000/year, annual net R$3,700, present value ≈ R$31,700, NPV positive. The decision hinges on outage cost — exactly what the service definition must quantify.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around service required versus architecture cost and complexity. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with service required versus architecture cost and complexity is to test the limiting cases before trusting a detailed model. When service required versus architecture cost and complexity tends toward zero, the result should approach no service requirement and no system; when it becomes large, outage cost and tariff assumptions should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: tens of thousands of reais lifecycle difference. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** The best architecture is the one with most features or highest self-sufficiency. Features unused are cost and failure modes; self-sufficiency beyond the point where marginal storage cycles rarely is expensive symbolism. The best architecture meets the defined service at lowest lifecycle cost and complexity, with margins stated.

## Worked examples

**Example 1 — Filtering by constraint.** Service: backup refrigerator, lights, communications for 24 h; budget premium over grid-tie at most R$22,000; export limit 3 kW. Grid-tie fails backup constraint. Off-grid fails grid-use and budget logic where grid exists. Hybrid with critical panel, usable battery for average critical load 180 W × 24 h = 4.3 kWh plus reserve, export limiting at 3 kW, survives filtering. Sizing then proceeds within one architecture instead of comparing incomparables.

**Example 2 — Sensitivity flip.** Battery shifting margin at export value R$0.45/kWh was R$0.14/kWh delivered; at export value R$0.70 it turns negative (computed in hybrid topic). A hybrid justified mainly by shifting under today's compensation may be unjustified if compensation rises, while one justified by backup value is tariff-robust. Sensitivity analysis identifies which justification the purchase rests on.

**Example 3 — Option value of modularity.** Grid-tie inverter that is hybrid-ready costs R$1,500 premium; adding battery later without it would require inverter replacement costing R$8,000. If probability of wanting backup within five years exceeds roughly 1500/8000 ≈ 19 percent (ignoring discounting), the premium is rational insurance. Modularity is priced probability, not feature collecting.

## Exercises

1. Define service requirements that would select (a) plain grid-tie, (b) hybrid, (c) off-grid with generator. One paragraph each with numbers.
2. Hybrid premium R$18,000; annual net benefit R$2,600 for 12 years; discount rate 8 percent; annuity factor for 12 years at 8 percent is about 7.54. Find present value of benefits and simple NPV ignoring replacements.
3. Critical average load 220 W, required endurance 36 h without sun. Find usable battery energy needed before reserve margin.
4. Export limit 2 kW; array potential export peaks 5.5 kW. State two design responses and their energy consequences.
5. State three review triggers after installation and what each might change.
6. Why must architectures be compared at equal service, and how is backup value handled when it cannot be monetised confidently?

## Solutions

1. Grid-tie: grid reliable, outages rare/short and low-cost, goal bill reduction, export compensation reasonable. Hybrid: outages frequent or costly, defined critical loads and endurance, tariff spread or backup value justifies battery. Off-grid: no grid or connection cost prohibitive, autonomy days specified, generator for worst weeks, load disciplined to resource. Numbers should appear in each.
2. Present value ≈ 2,600 × 7.54 ≈ R$19604. NPV ≈ −18,000 + 19,600 ≈ +R$1604 before replacements/maintenance beyond those in net benefit.
3. Usable energy = 0.220 × 36 = 7.9 kWh, plus reserve and degradation margin in specification.
4. Responses: export limiting with curtailment estimated from duration curve; battery/flexible-load diversion absorbing surplus; smaller or east-west array reducing peak export; higher self-consumption load scheduling. Any two with energy consequence stated.
5. Tariff/compensation change (dispatch, expansion); load change such as vehicle or heating (sizing, self-consumption); outage pattern change (reserve, backup); battery state of health (replacement timing); connection rule change (export limit). Any three.
6. Unequal service comparison prices the extra service at zero or infinity implicitly. Monetise backup from outage frequency × cost per outage where possible; otherwise present cost difference explicitly as the price of backup service for the owner's decision, with sensitivity.

## Essay prompts

1. Present the full architecture decision framework — service definition, hard constraints, lifecycle comparison at equal service, sensitivity, decision record — applied to a stated household case with numbers.
2. Self-sufficiency as a goal: marginal cost of the last percentages, storage cycling frequency, and when independence is rational versus symbolic. Quantify with flow accounting.
