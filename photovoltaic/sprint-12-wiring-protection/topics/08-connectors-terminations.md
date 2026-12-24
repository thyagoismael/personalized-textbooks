# Topic 8 — Connectors, Terminations and Contact Resistance

More photovoltaic failures occur at connections than in modules or inverters. A termination must maintain low resistance for decades through thermal cycling, moisture, vibration, and ultraviolet exposure, while carrying continuous current. Contact resistance of even a few milliohms dissipates watts at string current, concentrated in a small volume: the recipe for hotspots, melted connector housings, and arc faults. Connector discipline — matched pairs, correct crimping, torque, strain relief, inspection — is unglamorous engineering with fire-safety consequences.

## Contact resistance and heating

A clean metal-to-metal contact conducts through microscopic spots; resistance depends on contact force, surface films, and material. Power dissipated at a contact is I²R_c. At 12 A string current, R_c = 10 mΩ dissipates 1.44 W in a connector body a few centimetres long; R_c = 100 mΩ dissipates 14.4 W, enough to soften plastics and accelerate oxidation, which raises resistance further — thermal runaway at a point. Series arc faults can follow when contact becomes intermittent: DC arcs at string voltage sustain and ignite surroundings, which is why arc-fault detection is required or offered in some jurisdictions and inverter standards. The numbers argue for treating every connection as a component with a resistance budget, not as an afterthought.

## Matched connectors and crimping

Photovoltaic plug connectors (MC4-type and equivalents) must be mated only with the same manufacturer and series unless cross-compatibility is certified; look-alike connectors from different makers differ in tolerances, contact material, and sealing, and mixed mating is a documented failure and warranty-voiding cause. Crimping requires the specified tool, die, conductor size, and strip length; a crimp made with pliers deforms rather than cold-welds strands, leaving voids that admit moisture and raise resistance. Torque terminations in combiner boxes and switchboards require calibrated torque to manufacturer values: under-torque leaves high resistance, over-torque damages strands and lugs. Aluminium conductors need rated lugs, oxide inhibitor where specified, and re-torque policies per manufacturer, because aluminium creeps under pressure.

## Environmental sealing and strain relief

Connectors achieve ingress ratings only when fully mated, with correct cable diameter sealing and undamaged gaskets. Cables must be supported so connector bodies carry no mechanical load, with bend radius respected and no tension at entries; wind movement and thermal expansion otherwise work contacts loose over years. Connectors lying in standing water, buried in debris, or baked against hot roof surfaces age faster than their ratings assume. Cable ties and clips must be ultraviolet-rated for roof life; a failed tie drops cable onto sharp edges, abrading insulation. Installation quality is visible in these details long before electrical testing reveals it.

## Inspection and thermal imaging

Commissioning and periodic inspection include connector mating verification, torque checks where specified, insulation resistance and continuity testing by qualified persons, and thermal imaging under load to find hot connections. A connector 20 K hotter than its neighbours at the same current is a defect in progress. String current comparison at combiners or inverter inputs detects high-resistance strings electrically. Records — connector types, torque values, thermal images, string measurements — make later fault-finding comparative rather than speculative. Maintenance budgets that omit connection inspection save little and risk much.

The contact-heating relation is:

$$ P_{contact} = I^2 R_c,     ΔV_{contact} = I R_c $$

Budget example: allow at most 0.5 W per connector at 13 A. Then R_c ≤ 0.5/169 ≈ 3.0 mΩ, and voltage drop per connector ≤ 39 mV. A string with twenty connectors at that limit drops 0.78 V total — acceptable — while one degraded connector at 50 mΩ drops 0.65 V alone and dissipates 8.5 W locally. Total string voltage barely reveals it; temperature reveals it immediately. That asymmetry is why thermal inspection outperforms voltage measurement for connection health.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around contact resistance at a termination. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with contact resistance at a termination is to test the limiting cases before trusting a detailed model. When contact resistance at a termination tends toward zero, the result should approach ideal zero-resistance contact; when it becomes large, local heating and oxidation feedback should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: milliohms mattering at tens of amperes. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** If a connector clicks together and current flows, the connection is good. Initial conduction says nothing about contact resistance margin, sealing, crimp quality, or mixed-manufacturer mating. Failures develop over thermal cycles and seasons; correct parts, tools, torque, and inspection are what make a connection durable, not the click.

## Worked examples

**Example 1 — Hot connector power.** String current 12.5 A, degraded contact R_c = 60 mΩ. Dissipation = 12.5² × 0.060 ≈ 9.4 W in the connector body; drop = 12.5 × 0.060 = 0.75 V. Against string voltage near 400 V the drop is invisible in production data; against connector plastic softening temperatures, 9 W concentrated is a fire precursor.

**Example 2 — Torque and resistance.** Teaching values: a lug termination at specified torque measures 0.2 mΩ; under-torqued it measures 5 mΩ. At 80 A battery current, dissipation rises from 80² × 0.0002 = 1.3 W to 80² × 0.005 = 32 W. Battery and inverter DC terminations, carrying the largest currents in the system, deserve the most rigorous torque discipline.

**Example 3 — Mixed connector risk, quantified as resistance.** Matched connector pair R_c ≈ 0.5 mΩ dissipates at 13 A about 0.08 W. A mixed pair ageing to 20 mΩ dissipates 3.4 W, forty times more, in the same housing. The failure is thermal and progressive, which is why mixing is prohibited by manufacturers rather than merely discouraged.

## Exercises

1. Contact resistance 25 mΩ at 11 A: find dissipation and voltage drop.
2. Allow at most 1.0 W per connector at 14 A. Find maximum contact resistance.
3. Battery termination carries 120 A with R_c = 2 mΩ. Find dissipation. What R_c keeps dissipation below 5 W?
4. List four causes of rising contact resistance over service life.
5. Why does string voltage measurement poorly detect one hot connector, while thermal imaging detects it well? Answer with numbers from the topic.
6. A crimp is made with pliers instead of the specified die. State two defect mechanisms and the correct remedy.

## Solutions

1. P = 11² × 0.025 ≈ 3.0 W. ΔV = 11 × 0.025 = 0.28 V (275 mV).
2. R_c ≤ 1.0/14² ≈ 5.1 mΩ.
3. P = 120² × 0.002 = 29 W. For P < 5 W, R_c < 5/120² ≈ 0.35 mΩ.
4. Any four: oxidation/corrosion films; loss of contact force (creep, thermal cycling, vibration); moisture ingress through failed seals; mixed-manufacturer mating; incorrect crimp or torque; fretting; ultraviolet/thermal ageing of housing.
5. One 50 mΩ connector at 13 A drops 0.65 V against a string of hundreds of volts (below 0.2 percent, within measurement noise) while dissipating 8.5 W locally, producing a clear temperature anomaly against neighbouring connectors.
6. Voids between strands admit moisture and oxygen; uneven compression leaves high-resistance paths and strand damage. Remedy: cut back and re-terminate with specified tool, die, and connector by a qualified person; do not reuse the defective crimp.

## Essay prompts

1. Connections as components: develop contact-resistance heating, thermal runaway, arc-fault risk, and inspection strategy with numbers.
2. Specify connector and termination discipline for a rooftop array and battery inverter: matched pairs, crimping, torque, sealing, strain relief, records. What does each rule prevent?
