# Topic 7 — Lightning Protection Awareness

Lightning is a current source of tens of kiloamperes with microsecond fronts. Protection divides into external lightning protection (air terminations, down conductors, earth termination) that intercepts direct strikes and conducts them safely to earth, and internal protection (bonding and SPDs) that limits surges inside the structure. Whether a building needs an external system is a risk assessment under the applicable Brazilian standard (NBR 5419 series) by qualified professionals. Photovoltaic arrays change the assessment: they add roof metalwork, cable routes into the building, and sometimes height. This topic is awareness, not design instruction.

## Risk assessment, not guesswork

Lightning risk depends on strike density in the region (Brazil has high lightning incidence in many areas), structure dimensions and height, occupancy, contents, and consequences of fire or failure. Standards formalise this into risk components compared with tolerable values; protection measures reduce components until tolerable or until further measures are not justified. A photovoltaic array does not automatically require external lightning protection, nor is it exempt by being 'only panels'. If the building has or needs a lightning protection system, array placement must respect separation distances from air terminations and down conductors, or be bonded into the system by design — the worst outcome is accidental proximity that invites side-flash into DC cabling.

## Separation distance and side-flash

Lightning current in a down conductor raises its potential enormously during the stroke front, through resistance and especially inductance. Nearby metalwork, including module frames and cables, can be flashed to if separation is insufficient. Required separation scales with lightning current share, material, and length along the conductor; values of order half a metre to over a metre arise in practice. Where separation cannot be kept, bonding the array structure to the lightning protection system and upgrading SPDs to Type 1 duty on DC and AC sides is the designed alternative. Improvised partial bonding — a wire here, a rod there — can route lightning current through inverter electronics. The design must be one coherent system.

## Induced surges and cable routing

Most photovoltaic surge damage comes not from direct strikes but induced surges from nearby strikes coupling into array loops and long cable runs, as treated in the SPD topic. Mitigation is layered: minimise loop area, route DC cables together and away from down conductors, bond structures equipotentially, install coordinated SPDs at inverter DC input and AC connection with short leads to the earthing system, and maintain them. Cable routes from roof to inverter are surge entry paths; where they run determines what the SPD must handle. These are installation-design decisions made before cables are fixed, not accessories added after damage.

## After a strike or surge event

Post-event inspection looks for SPD status indication, inverter error logs, insulation damage, connector heating marks, and protection operation. Latent damage — weakened varistors, degraded insulation — may fail weeks later. Insurance and warranty processes need documentation: dates, photographs, monitoring data showing the event. A maintenance plan that includes SPD inspection after storms and periodic earth/bonding verification converts lightning from an act of fate into a managed residual risk. No system promises zero damage; a designed system makes damage unlikely, bounded, and detectable.

Order-of-magnitude relations:

$$ V_{down\ conductor} ≈ I R + L\,di/dt,     L ≈ 1\ μH/m $$

A partial lightning current of 25 kA rising in 10 μs (di/dt = 2.5 kA/μs) along 10 m of down conductor (L ≈ 10 μH) develops inductive voltage near 25,000 V along its length during the front, before resistance is counted. That number explains separation distances and side-flash: kilovolts per metre are available to jump gaps to nearby cables. It also explains why SPD lead length, treated earlier, matters at the same physics with smaller currents. Lightning protection is inductance management as much as resistance management.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move lightning current division and induced surge exposure by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around lightning current division and induced surge exposure. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

> **Misconception:** Panels on a roof attract lightning, or conversely panels are immune because they are glass. Arrays neither significantly attract strikes beyond the structure's existing exposure nor withstand surge coupling by material. Risk assessment, separation or bonding, routing, and coordinated SPDs decide outcomes; folklore in either direction misleads.

## Worked examples

**Example 1 — Down-conductor voltage.** Partial current 20 kA, front 10 μs, conductor length 12 m (L ≈ 12 μH). di/dt = 2 kA/μs; inductive drop ≈ 12 × 10⁻⁶ × 2 × 10⁹ = 24000 V. Nearby unbonded metalwork within striking distance of kilovolts is a side-flash candidate; separation or bonding is mandatory design, not decoration.

**Example 2 — Current division.** A 50 kA strike divides among four down conductors; ideally each carries 12.5 kA, but geometry and inductance make division unequal, and standards assume shares for separation calculations. Designing to the ideal equal share understates the worst conductor.

**Example 3 — Induced loop comparison.** Array loop area reduced from 30 m² to 1.5 m² by paired routing cuts induced surge voltage by factor 20 for the same external field change. Combined with SPDs, routing is the cheapest order of magnitude in surge protection.

## Exercises

1. Partial lightning current 30 kA rises in 10 μs along 8 m down conductor (1 μH/m). Estimate inductive voltage.
2. State two conditions under which photovoltaic array structure is bonded to a lightning protection system rather than separated.
3. Why does SPD type on the DC side change when the array is bonded to external lightning protection?
4. A building has no lightning protection system and risk assessment does not require one. State the internal protection measures still appropriate for a photovoltaic system.
5. List three post-storm inspection items for a photovoltaic system.
6. Separation distance required is 0.8 m; array frame is 0.3 m from a down conductor. State the design options in principle.

## Solutions

1. di/dt = 3 kA/μs; L ≈ 8 μH; V ≈ 8 × 10⁻⁶ × 3 × 10⁹ = 24000 V.
2. When required separation distance cannot be maintained, or when the design intentionally integrates the array into the lightning protection system with corresponding SPD duty. Either way by qualified design under the applicable standard, not improvisation.
3. Bonding admits partial lightning current into the electrical installation paths; SPDs must then handle Type 1 (10/350 μs) duty rather than only induced-surge Type 2 duty, on DC and AC sides as designed.
4. Equipotential bonding of structures, paired cable routing minimising loop area, coordinated Type 2 SPDs on DC and AC with short leads, sound earthing, and maintenance/inspection. Absence of external system does not remove induced-surge risk.
5. SPD status indicators; inverter logs and operation; visual inspection for connector/insulation damage and heating marks; protection device operation; monitoring data for string loss. Any three.
6. Increase separation by relocating array or conductor route, or bond array into the lightning protection system by design with upgraded SPDs. Leaving 0.3 m unbonded proximity is not an acceptable option.

## Essay prompts

1. Explain external versus internal lightning protection, risk assessment, separation distance, and how a rooftop photovoltaic array enters each decision.
2. Induced surges cause most photovoltaic surge damage. Develop the layered mitigation — routing, bonding, SPDs, earthing, maintenance — with quantitative estimates.
