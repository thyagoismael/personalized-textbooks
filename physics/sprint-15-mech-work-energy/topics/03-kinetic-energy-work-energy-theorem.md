# 3. Kinetic Energy and the Work–Energy Theorem

A moving truck is dangerous in proportion to something that grows fast with speed. Double the speed and braking takes four times the distance, not two. That square is the signature of **kinetic energy**, the energy of motion, and the theorem connecting it to work is the bridge between Newton's laws (forces, accelerations) and energy accounting (scalars, endpoints). It is derived, not postulated — which matters, because it tells you exactly when it holds: always, for a particle, whatever the forces.

## Definition and derivation

The kinetic energy of a particle of mass m moving at speed v is

K = (1/2) m v².

Units: kg·(m/s)² = kg·m²/s² = J, same as work. K depends on speed, not velocity direction: reversing direction at the same speed leaves K unchanged. K is never negative.

Derivation in one dimension: net force F = m dv/dt. Net work over a displacement: W_net = ∫ F dx = ∫ m (dv/dt) dx. Write dx = v dt, or use the chain rule dv/dt = v dv/dx; either way W_net = ∫ m v dv from v₁ to v₂ = (1/2)m v₂² − (1/2)m v₁². Hence the **work–energy theorem**:

W_net = ΔK = K₂ − K₁.

Net work — the sum of works of all forces, Topic 1 — equals the change in kinetic energy. The three-dimensional version holds identically, with v the speed. This is Newton's second law integrated over distance instead of time. (Integrated over time it gives impulse and momentum, next sprint.) Same law, different bookkeeping; choose whichever matches the data: distances and speeds favour energy, times and directions favour momentum or Newton directly.

## Using it

The theorem shines when you know endpoints and total work but not the detailed motion — no time, no acceleration profile needed. Procedure: list every force, compute each work (Topics 1–2), sum, set equal to (1/2)m(v₂² − v₁²), solve. Forces doing zero work (normal force on a flat slide, gravity in horizontal motion) drop out at the listing stage, which is where most errors are prevented.

## Worked example 1: accelerating a car

A 1000 kg car accelerates from rest to 20 m/s (72 km/h). ΔK = 0.5 × 1000 × 400 = 200,000 J = 200 kJ. That is the net work the road's friction force on the tyres must do (ignoring drag and rolling losses, which would add to the engine's bill). If the acceleration happens over 100 m, the average net force is W/d = 2000 N. Check with Newton: constant acceleration to 20 m/s over 100 m means a = v²/(2d) = 2 m/s², F = ma = 2000 N. Same answer, less machinery via energy. Note the square again: reaching 40 m/s would need 800 kJ, four times the work for twice the speed. This is why highway speeds dominate fuel use in stop-and-go driving and why crash severity explodes with speed.

## Worked example 2: braking distance

The same car at 15 m/s brakes with a constant friction force of 6000 N. K₁ = 0.5 × 1000 × 225 = 112,500 J. Stopping means ΔK = −112,500 J = −f·d, so d = 112,500/6000 = 18.75 m. (Exercise 5 below uses a 1200 kg car; compare.) Double the initial speed to 30 m/s and K quadruples, so the braking distance quadruples to 75 m at the same friction force. Reaction distance only doubles. Total stopping distance is therefore dominated by the v² term at speed — a quantitative fact behind every speed limit, derivable in two lines from this theorem.

## What the theorem does not say

W_net = ΔK involves net work. A single force's work equals ΔK only if it is the only force doing work. Lifting a sack at constant speed: your work is +147 J, ΔK = 0, because gravity's −147 J completes the sum. Forgetting a force's work is the standard error; listing all forces first is the standard cure. Also, the theorem says nothing about time or direction: it cannot tell you how long acceleration took or where the object went. If the question asks for time, energy alone will not answer it.

> **Misconception:** "Kinetic energy is (1/2)mv², so a heavier object is proportionally more dangerous, and speed matters the same way." Half right. K is linear in m but quadratic in v. Doubling mass doubles K; doubling speed quadruples it. A 2 kg stone at 10 m/s (K = 100 J) carries more energy than a 4 kg stone at 6 m/s (K = 72 J). Intuition trained on momentum (mv, linear in both) misleads here. In collisions and braking, speed is the expensive variable.

## Energy as a state, work as a transfer

K is a property of the object's state (mass and speed now). Work is a transfer during a process. The theorem equates a transfer (net work in) to a change of state (ΔK) — the pattern for all of energy physics, including thermodynamics later. Keeping the categories straight prevents nonsense like "the work stored in the car": work is not stored; kinetic energy is possessed, work is done.

## Kinetic energy in systems and frames

Kinetic energy depends on the reference frame: a passenger sitting still in a moving bus has K = 0 relative to the bus and substantial K relative to the road. Both are correct; work also differs between frames, and the theorem W_net = ΔK holds in each inertial frame separately. Mixing frames — work computed in one, speeds in another — produces nonsense. For a system of particles, total kinetic energy is the sum over particles; it splits into motion of the centre of mass plus motion relative to it, a decomposition that becomes essential in collisions next sprint. A thrown wrench tumbling through the air carries both translational and rotational kinetic energy; this sprint's (1/2)mv² covers translation of a particle or centre of mass, and rotation (mech-rotation) adds (1/2)Iω². Knowing the boundary of a formula is part of knowing the formula: if the object spins, rolls, or vibrates internally, (1/2)mv² of the centre is only part of its kinetic energy, and an energy balance that ignores the rest will show a phantom loss.

## Exercises

1. Kinetic energy of a 2 kg mass at 3 m/s? At 6 m/s? Ratio?
2. A 0.5 kg ball moves at 10 m/s. K?
3. Net work 150 J is done on a 3 kg mass starting from rest. Final speed?
4. A 4 kg mass slows from 5 m/s to 3 m/s. ΔK, and hence net work?
5. A 1200 kg car at 15 m/s brakes with friction force 6000 N. Stopping distance?
6. Net force 40 N acts on an 8 kg mass over 10 m, starting from rest. Final speed by energy; check by a = F/m and v² = 2ad.
7. An object has K = 100 J and m = 2 kg. Speed? (Its momentum mv is for next sprint; compute it anyway.)
8. A 2 kg stone falls 5 m from rest; ignore air resistance. Net work by gravity, and speed on landing, using g = 9.8.

## Solutions

1. K = 0.5 × 2 × 9 = 9 J. At 6 m/s: 0.5 × 2 × 36 = 36 J. Four times — v².
2. K = 0.5 × 0.5 × 100 = 25 J.
3. (1/2)(3)v² = 150, v² = 100, v = 10 m/s.
4. K₁ = 0.5 × 4 × 25 = 50 J; K₂ = 0.5 × 4 × 9 = 18 J; ΔK = −32 J = net work.
5. K₁ = 0.5 × 1200 × 225 = 135,000 J. d = 135,000/6000 = 22.5 m.
6. W = 40 × 10 = 400 J = 0.5 × 8 × v², so v² = 100, v = 10 m/s. Check: a = 5 m/s², v² = 2 × 5 × 10 = 100. Agrees.
7. v = √(2K/m) = √100 = 10 m/s. Momentum mv = 20 kg·m/s.
8. W_gravity = mgh = 2 × 9.8 × 5 = 98 J = ΔK = 0.5 × 2 × v², so v = √98 ≈ 9.9 m/s.

## Essay prompts

1. Derive the work–energy theorem in words for a shopkeeper: what is being added up, over what, and why does a square of speed appear? Avoid the word "obviously."
2. A car at 30 m/s needs four times the braking distance of one at 15 m/s, same brakes. Explain why, and what this implies for following distance at highway speed versus in town.
3. The theorem is Newton's second law integrated over distance. What questions can it answer that Newton answers awkwardly, and what questions can it never answer? Give one concrete example of each.

## Summary

Kinetic energy K = (1/2)mv² is the energy of motion, quadratic in speed. Net work equals its change: W_net = ΔK. List all forces, sum their works, equate to ΔK. The theorem trades vector detail and time information for fast endpoint accounting.

What you can now do: compute kinetic energies and speed changes from net work, find braking distances, and check energy answers against Newton where both apply.

Forward link: Topic 4 splits work into a stored part (potential energy) and the rest; momentum (mech-momentum-collisions) is the time-integral twin of this theorem.
