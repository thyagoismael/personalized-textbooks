# 2. Torque: force that turns

A stuck bolt resists your hand on a short wrench. Slip a longer pipe over the handle and the same hand force frees it. Nothing about your muscles changed. What changed is the leverage: the force now acts farther from the bolt's axis. **Torque** is the quantity that captures this. Force alone does not determine turning; force, distance from the axis, and angle between them together do. Every lever, gear, door, and engine crankshaft is torque management.

## 2.1 Definition: τ = rF sin φ

Torque τ (tau) about an axis is τ = rF sin φ, where r is the distance from the axis to where the force F is applied, and φ is the angle between the position direction (axis to application point) and the force direction. Only the component of force perpendicular to the lever arm turns anything: F_perp = F sin φ. The component along the arm merely pulls or pushes the axle and produces no rotation. Units: newton-metres, N·m. Torque is not energy, even though joules are also N·m; torque is N·m of turning effect, energy is N·m of work along a displacement. Keep the names separate.

Three ways to increase torque: push harder, push farther out, push more nearly perpendicular. A door handle sits far from the hinges for exactly this reason. Push a door near its hinge, or push along the door's plane toward the hinge, and you feel the sin φ factor punish you.

Worked check. You push a wrench handle 0.25 m from the bolt with 80 N, perpendicular. τ = 0.25 × 80 × 1 = 20 N·m. Now push at 30° from the handle direction instead: sin 30° = 0.50, so τ = 10 N·m. Half your effort wasted pulling along the handle. With a 0.75 m pipe and the same 80 N perpendicular, τ = 60 N·m — triple, which is why the pipe works and also why it can snap a bolt that a short wrench would have spared.

> **Misconception:** "Torque is just force with a fancy name; a strong push anywhere turns the thing." No. A huge force applied at the axis (r = 0) or along the lever arm (φ = 0) gives zero torque. Location and direction are not details; they are half the physics.

## 2.2 Torque as a vector: τ = r × F

Torque is a vector: τ = r × F, the cross product of position and force. Its magnitude is rF sin φ, and its direction is along the rotation axis by the right-hand rule: point fingers along r, curl toward F, thumb gives τ. For a fixed axis, only the component of τ along that axis changes the spin; perpendicular components try to tip the axis, and bearings usually absorb them. Sign convention: pick a positive axis direction; torques along it are positive, against it negative. Net torque is the algebraic sum, exactly like net force in one dimension.

This vector view pays off twice later. In Topic 6, torque is the rate of change of angular momentum, τ = dL/dt, the rotational Newton's second law in its most general form. In Topic 8, a torque perpendicular to a spinning wheel's angular momentum rotates the axis instead of speeding the wheel — precession, which looks like magic until you draw the vectors.

## 2.3 Equilibrium: net torque zero

A body in rotational equilibrium has net torque zero (and net force zero). This is the working principle of levers, balances, seesaws, and every static structure. A lever balances when the torques on the two sides cancel: r₁F₁ = r₂F₂ with perpendicular forces. Small force, long arm balances large force, short arm. The price is distance: the long arm must move farther. Torque trades force for travel, never creating energy from nothing — Topic 5 makes that accounting exact.

Worked check. A 70 kg person sits 1.2 m from a seesaw pivot. Where must a 35 kg child sit on the other side to balance? Torques: 70 × 9.8 × 1.2 = 35 × 9.8 × r₂, so r₂ = 2.4 m. Gravity cancels; only mass × distance matters. Check the limiting case: equal masses, equal distances. Correct.

The same equation sizes crane counterweights, torque wrenches, and the clamp force of a bolted joint. When you tighten a bolt to a specified torque, you are really specifying how hard the bolt stretches and clamps; torque is the measurable proxy. Too little and the joint loosens under vibration; too much and the bolt yields or strips. Mechanics who "just tighten hard" are running an uncontrolled experiment on that trade-off.

## 2.4 Centre of mass and gravity's torque

Gravity acts on every particle of a body, but for torque purposes it acts as a single force Mg applied at the **centre of mass**. If the centre of mass is directly above or below the pivot, gravity's lever arm is zero and it exerts no torque. Displace it sideways and gravity produces a restoring (or overturning) torque τ = −Mg d sin θ, where d is pivot-to-centre distance and θ the angle from vertical. A hanging sign, a pendulum, and a tipping truck all obey this. A vehicle tips when its centre of mass passes outside the wheelbase, because gravity's torque then flips sign from restoring to overturning. High loads raise the centre of mass, shrink the safe tilt angle, and that is geometry, not bad luck.

Worked check. A uniform door 0.90 m wide, mass 20 kg, hinges on one edge. Its centre of mass is 0.45 m from the hinge line. If the door were held horizontal like a trapdoor, gravity's torque about the hinge would be Mg × 0.45 = 20 × 9.8 × 0.45 ≈ 88 N·m. That is the torque the hinge screws must resist in that position — a concrete number a carpenter can respect.

## Exercises — calculation

1. A force of 50 N acts perpendicular at 0.40 m from an axis. Find the torque. What if the same force acts at 0.10 m?
2. A 120 N force acts at 0.30 m, at 60° to the lever arm. Find the torque.
3. A torque wrench is set to 90 N·m. Your hand grips 0.45 m from the bolt. What perpendicular force must you apply?
4. Two children balance a seesaw: 40 kg at 1.5 m, and a second child at 2.0 m. Find the second mass.
5. A uniform beam 4.0 m long, mass 30 kg, rests on a pivot at its centre. A 20 kg mass hangs at the left end. Where on the right must a 15 kg mass hang to balance?
6. A force F = 30 N in the +y direction acts at position r = 0.50 m in the +x direction. Find τ magnitude and direction.
7. A crane lifts 2,000 kg at 8.0 m horizontal distance from its mast. Find gravity's torque about the mast base, and the counterweight mass needed at 4.0 m behind the mast to cancel it.
8. A sign of mass 12 kg hangs from a horizontal arm; its centre of mass is 0.80 m from the wall pivot. Find the torque the wall bracket must resist.

## Exercises — essay

1. Explain why pushing a door near the hinge is hard, and pushing along the door toward the hinge does nothing, using the sin φ factor in plain language.
2. "Give me a lever long enough and I will move the Earth." What is right about this claim, and what does it hide about distance and energy?
3. Torque and energy share the unit N·m. Explain why they are still different quantities, with an example where torque exists but no energy is transferred.

## Solutions

1. τ = 0.40 × 50 = 20 N·m. At 0.10 m: 5.0 N·m. Same force, quarter the torque.
2. τ = rF sin φ = 0.30 × 120 × sin 60° = 36 × 0.866 ≈ 31 N·m.
3. F = τ/r = 90/0.45 = 200 N, about the weight of a 20 kg mass. Plausible for a firm pull.
4. 40 × 1.5 = m × 2.0, so m = 30 kg.
5. Left torque ∝ 20 × 2.0 = 40. Right: 15 × r = 40, so r = 2.67 m — beyond the beam's 2.0 m half-length. Impossible on this beam; the 15 kg mass is too light. Recognising impossibility is part of the answer.
6. τ = rF sin 90° = 0.50 × 30 = 15 N·m. r × F: x cross y is +z, so τ points in +z, out of the page if x is right and y is up.
7. τ = Mg × 8.0 = 2,000 × 9.8 × 8.0 ≈ 157,000 N·m. Counterweight: m × 9.8 × 4.0 = 157,000, so m ≈ 4,000 kg. Double the mass at half the distance, as the lever rule demands.
8. τ = 12 × 9.8 × 0.80 ≈ 94 N·m.

## Summary

Torque τ = rF sin φ measures turning effect: force times lever arm times the sine of the angle between them. As a vector, τ = r × F along the axis. Rotational equilibrium means net torque zero, which is the lever principle. Gravity acts at the centre of mass, and its torque decides balance and tipping.

**What you can now do:** compute torque for any force, arm, and angle; solve lever and balance problems; estimate bracket, crane, and bolt torques with unit checks.

**Forward:** Topic 3 defines what resists torque — moment of inertia — and Topic 4 combines them into τ = Iα, the rotational Newton's second law (mech-rotation).
