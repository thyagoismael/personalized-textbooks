# Topic 5 — Surge Protection Devices

Surges are brief overvoltages — from lightning, switching, and grid faults — that puncture insulation and destroy electronics. A surge protection device (SPD, DPS in Brazil) diverts surge current to earth and clamps voltage to a level equipment can survive, for microseconds. Photovoltaic systems present large exposed loop areas on roofs, long cable runs, and sensitive inverter electronics at the junction of DC and AC networks, making coordinated surge protection on both sides a standard part of design. SPDs are selected and installed by qualified professionals; this topic explains the quantities on their datasheets.

## Surge sources and coupling

Direct lightning strike to a structure is the extreme case, handled by lightning protection systems; far more common are induced surges: a nearby strike's changing magnetic field induces voltage in cable loops proportional to loop area and rate of change of current. Utility switching and fault clearing inject surges on the AC network. Photovoltaic array wiring forms loops on the roof; minimising loop area by routing positive and negative conductors together reduces induced voltage before any SPD acts — layout is the first surge measure. Surge waveforms are standardised for testing, notably 8/20 μs current waves for induced surges and 10/350 μs for partial direct lightning current, the latter carrying far more charge and energy per kiloampere.

## SPD types and key ratings

Type 1 SPDs handle partial direct lightning current (10/350 μs) at service entrances where lightning protection exists or exposure demands; Type 2 handle induced surges (8/20 μs) in distribution boards; Type 3 protect sensitive equipment locally. Combined Type 1+2 devices are common. Datasheet quantities: maximum continuous operating voltage U_c (must exceed maximum system voltage, including cold string V_oc on DC side), voltage protection level U_p (the clamped voltage at rated surge current; lower protects better), nominal and maximum discharge currents I_n and I_max, and short-circuit withstand with its required backup fuse or breaker. An SPD whose U_c is too low conducts continuously and fails thermally; whose U_p is too high lets damaging voltage reach equipment. Both bounds must be satisfied simultaneously.

## Coordination and lead length

Protection is a chain: upstream SPD diverts bulk energy, downstream device clamps residual, equipment withstand (impulse voltage rating) must exceed let-through with margin. Coordination requires either manufacturer-tested combinations or sufficient impedance/distance between stages. Installation geometry matters as much as device choice: connecting leads add inductance, roughly 1 μH per metre, and at surge current slew rates each metre can add hundreds of volts to let-through. Short, straight leads, V-shaped (Kelvin) connections, and a solid earth connection are therefore specified. An excellent SPD installed with long coiled leads is a mediocre protector; the datasheet U_p was not measured that way.

## Failure, indication, and replacement

Metal-oxide varistors, the common SPD element, degrade with each surge and age under continuous voltage; end of life is thermal runaway if not disconnected. Quality SPDs include thermal disconnectors and status indication, local and sometimes remote-contact, because a silently failed SPD leaves the system unprotected while appearing protected. After major surge events, inspection and possible replacement are maintenance tasks. Backup protection must clear an SPD short-circuit failure without disconnecting the whole installation unnecessarily, coordinated per manufacturer instructions. Surge protection is thus a maintained system — device, leads, earth, backup fuse, indication — not a component bought once and forgotten.

The selection inequalities are:

$$ U_c > V_{system,max},     U_p + ΔV_{leads} < V_{equipment\ impulse\ withstand}/margin $$

$$ ΔV_{leads} ≈ L\,di/dt,     L ≈ 1\ μH/m\ of\ lead\ loop $$

Scale check: surge current rising 10 kA in 8 μs has di/dt ≈ 1.25 kA/μs. One metre of lead loop (1 μH) adds about 1,250 V during the front — comparable to the SPD's own clamping voltage. Halving lead length is worth more than upgrading device class in many installations. This is why installation instructions specify maximum lead lengths and connection topology, and why inspection checks geometry, not only device presence.

## Quantitative checks and limits

A useful habit with surge voltage let through to equipment is to test the limiting cases before trusting a detailed model. When surge voltage let through to equipment tends toward zero, the result should approach no surge and no SPD conduction; when it becomes large, device energy rating and lead inductance should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: kilovolts clamped to equipment withstand levels. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

Quantitative work on surge voltage let through to equipment should always carry its assumptions in the open. The calculation above assumes standard surge waveforms and lead inductance near 1 μH/m. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** An SPD absorbs lightning and makes equipment immune. SPDs divert and clamp within rated energy; direct-strike current beyond rating destroys them, and let-through voltage is never zero. Protection is coordination of layout, earthing, device class, lead geometry, and equipment withstand — with residual risk stated, not immunity promised.

## Worked examples

**Example 1 — Lead-length penalty.** Surge front di/dt = 0.8 kA/μs; SPD leads total 0.8 m loop, L ≈ 0.8 μH. Added voltage ≈ 0.8 × 10⁻⁶ × 0.8 × 10⁹ = 640 V. If U_p = 1,200 V, equipment sees roughly 1840 V. Shortening leads to 0.25 m cuts the addition to about 200 V.

**Example 2 — DC-side U_c selection.** String cold V_oc = 1,050 V. A DC SPD with U_c = 1,000 V would conduct continuously at cold open-circuit and fail; U_c must exceed 1,050 V, so a 1,200 V or 1,500 V class photovoltaic SPD is selected, then U_p checked against inverter impulse withstand. Continuous-voltage rating is checked first because its violation is certain, not probabilistic.

**Example 3 — Loop-area reduction.** Induced voltage scales with loop area. Routing array positive and negative 2 m apart over a 15 m run encloses 30 m²; routing them together 0.05 m apart encloses 0.75 m², forty times less induced voltage for the same external field change. Cable layout is surge protection that costs no components.

## Exercises

1. Surge di/dt = 1.0 kA/μs, lead loop 0.5 m (≈0.5 μH). Find added lead voltage.
2. String cold V_oc = 780 V; candidate DC SPDs have U_c = 750 V and 1,000 V. Select and justify.
3. Equipment impulse withstand 2.5 kV; SPD U_p = 1.5 kV; lead addition estimated 0.6 kV. Assess margin.
4. State the difference between Type 1 and Type 2 SPDs in waveform and application.
5. An SPD status indicator shows end-of-life. State the system condition and required action in principle.
6. Array cable loop is 1.5 m × 20 m; rerouting reduces separation to 0.1 m. Find area ratio and induced-voltage implication.

## Solutions

1. ΔV = L·di/dt = 0.5 × 10⁻⁶ × 1.0 × 10⁹ = 500 V.
2. U_c must exceed maximum system voltage 780 V; the 750 V device is unsuitable, select the 1,000 V class device subject to U_p and discharge ratings.
3. Let-through ≈ 1.5 + 0.6 = 2.1 kV, below 2.5 kV withstand with 0.4 kV margin. Acceptable on these numbers; shortening leads would improve margin.
4. Type 1: tested with 10/350 μs partial lightning current, installed at origin where direct-strike current may enter. Type 2: 8/20 μs induced-surge duty in distribution boards. Combined devices cover both where specified.
5. The SPD no longer protects (disconnected at end of life) while the installation may remain energised. Replace with correct type/rating by a qualified professional and investigate surge history; do not rely on the failed device.
6. Areas: 30 m² versus 2 m², ratio 15. Induced voltage falls by about the same factor, other things equal.

## Essay prompts

1. Explain surge coupling into photovoltaic systems and why cable layout, earthing, SPD class, U_c, U_p, and lead length form one coordinated design.
2. An SPD datasheet lists U_c, U_p, I_n, I_max, and backup-fuse requirements. Explain each quantity, the failure mode if it is violated, and end-of-life behaviour.
