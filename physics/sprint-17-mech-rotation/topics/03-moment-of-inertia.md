# 3. Moment of inertia: mass, but where it sits

Two wheels have the same mass. One is a solid disc; the other is a hoop with all its mass at the rim. Spin both with the same torque. The hoop is lazier: it accelerates more slowly. Mass alone does not measure resistance to rotation. Where the mass sits relative to the axis matters as much as how much there is. **Moment of inertia** I is the quantity that captures both, and it plays the role in rotation that mass plays in straight-line motion.

## 3.1 Definition: I = Σ m r²

For a collection of point masses, I = Σ mᵢrᵢ², summing each mass times the square of its distance from the axis. For a continuous body the sum becomes an integral, I = ∫ r² dm. Units: kg·m². Note the square. Move a mass twice as far from the axis and its contribution quadruples. This is why a figure skater spins faster pulling arms in, why a tightrope walker carries a long pole, and why flywheels put mass at the rim: distance squared is leverage over rotational inertia.

Worked check. Two 2.0 kg masses sit on a light rod, each 0.50 m from the centre axis. I = 2 × (2.0 × 0.50²) = 2 × 0.50 = 1.0 kg·m². Slide them out to 1.0 m: I = 2 × (2.0 × 1.0²) = 4.0 kg·m². Same total mass, four times the inertia. If that surprises you, the r² is doing its job of teaching.

> **Misconception:** "Moment of inertia is just the rotational name for mass, so equal masses resist equally." No. I depends on the axis and on the distribution. The same rod has a large I about an axis through its end and a much smaller one about its centre. Mass is a property of the object; I is a property of object plus axis.

## 3.2 Standard shapes

Integrating r² dm for common shapes gives results worth knowing. All are about an axis through the centre unless stated, M is total mass, R radius, L length.

| Body | Axis | I |
|---|---|---|
| Hoop / thin ring | centre, perpendicular | MR² |
| Solid disc / cylinder | centre, perpendicular (its own axis) | (1/2)MR² |
| Solid sphere | through centre | (2/5)MR² |
| Hollow sphere (thin shell) | through centre | (2/3)MR² |
| Rod | centre, perpendicular | (1/12)ML² |
| Rod | one end, perpendicular | (1/3)ML² |

Read the table as a story about distribution. The hoop, all mass at maximum r, has the largest coefficient, 1. The disc spreads mass inward: 1/2. The solid sphere spreads it in three dimensions, much of it near the axis: 2/5. Same M, same R, different I, purely from geometry. You do not need to memorise every entry, but hoop versus disc versus sphere should become reflexes, because rolling and spinning problems hinge on them.

Worked check. A solid disc flywheel, M = 40 kg, R = 0.30 m: I = (1/2)(40)(0.09) = 1.8 kg·m². A hoop of same mass and radius: I = 40 × 0.09 = 3.6 kg·m², exactly double. An engineer wanting maximum inertia per kilogram chooses the hoop shape; that is why real flywheels have heavy rims and light spokes.

## 3.3 Parallel-axis theorem

Often the axis is not through the centre of mass. The **parallel-axis theorem** handles this: I = I_cm + Md², where I_cm is about a parallel axis through the centre of mass and d is the distance between axes. Shifting the axis always increases I, by Md². A door swinging on its hinges: treat it as a rod of width L about one end, I = (1/3)ML², which the theorem reproduces: (1/12)ML² + M(L/2)² = (1/12 + 1/4)ML² = (1/3)ML². Good consistency check.

Worked check. A solid sphere M = 5.0 kg, R = 0.20 m rolls on a surface; later we need I about the contact point. I_cm = (2/5)(5.0)(0.04) = 0.080 kg·m². About the contact point, d = R: I = 0.080 + 5.0 × 0.04 = 0.28 kg·m². Note Md² dominates. Axes far from the mass are expensive.

## 3.4 Radius of gyration and composite bodies

The **radius of gyration** k compresses a body's distribution into one length: I = Mk², so k = √(I/M). It is the radius at which all the mass could sit, as a hoop, to give the same I. For a disc, k = R/√2 ≈ 0.71R. Engineers quote k because it separates size from shape.

Real objects are composites: a wheel is rim plus spokes plus hub. Compute I for each part about the common axis and add. Subtraction works too: a disc with a hole is a full disc minus a small disc. This add-and-subtract method, plus the table and the parallel-axis theorem, handles nearly every practical shape without new integrals.

Worked check. A pulley: rim as hoop M = 3.0 kg, R = 0.20 m; hub as disc M = 1.0 kg, R = 0.050 m; spokes negligible. I_rim = 3.0 × 0.04 = 0.12 kg·m². I_hub = (1/2)(1.0)(0.0025) ≈ 0.0013 kg·m². Total ≈ 0.121 kg·m². The hub contributes about 1%. Lesson: in rotation, outer mass runs the show; inner mass is nearly decoration. Designers spend material at the rim or save it near the axle accordingly.

One more warning. I is defined for a specific axis. Quote an I without its axis and you have said nothing complete. In three dimensions a body has different I about different axes, and the full description is a tensor — the linear algebra you have seen returns there. This sprint mostly uses one fixed axis at a time, which keeps I a single number.

## Exercises — calculation

1. A 0.50 kg point mass is 0.80 m from an axis. Find its contribution to I. What if it moves to 0.40 m?
2. Find I for a hoop M = 6.0 kg, R = 0.40 m, and for a solid disc of the same M and R.
3. A rod M = 2.4 kg, L = 1.2 m. Find I about its centre and about one end.
4. A solid sphere M = 10 kg, R = 0.25 m. Find I about a diameter, and about an axis tangent to its surface.
5. Find the radius of gyration of a hoop of radius R, a disc of radius R, and a rod of length L about its centre.
6. A disc M = 8.0 kg, R = 0.30 m has a concentric hole of radius 0.10 m drilled out. The remaining mass is 7.11 kg. Estimate I of the result. (Hint: subtract a disc of mass 0.89 kg, radius 0.10 m from the full disc.)
7. Four 1.0 kg masses sit at the corners of a square of side 0.60 m. Find I about an axis through the centre perpendicular to the square.
8. A flywheel must have I = 12 kg·m² with rim radius 0.50 m, hoop-shaped. What rim mass is needed? What if it were a solid disc of the same radius?

## Exercises — essay

1. Explain why a tightrope walker's long pole helps, using I = Σmr² and the idea of slow angular acceleration giving time to correct.
2. Two wheels, same mass and radius, one hoop and one disc. Which is harder to spin up, and why does the answer not depend on the material?
3. A student says moment of inertia is "the mass of rotation" and quotes a value without an axis. Correct both halves of that statement.

## Solutions

1. I = 0.50 × 0.64 = 0.32 kg·m². At 0.40 m: 0.50 × 0.16 = 0.080 kg·m², one quarter. Halving r quarters I.
2. Hoop: 6.0 × 0.16 = 0.96 kg·m². Disc: half that, 0.48 kg·m².
3. Centre: (1/12)(2.4)(1.44) = 0.288 kg·m². End: (1/3)(2.4)(1.44) = 1.15 kg·m², four times larger.
4. Diameter: (2/5)(10)(0.0625) = 0.25 kg·m². Tangent axis: add MR² = 10 × 0.0625 = 0.625, total 0.875 kg·m².
5. Hoop k = R. Disc k = R/√2 ≈ 0.71R. Rod k = L/√12 ≈ 0.29L.
6. Full disc I = (1/2)(8.0)(0.09) = 0.36. Hole disc I = (1/2)(0.89)(0.01) ≈ 0.0045. Result ≈ 0.356 kg·m². Removing central mass barely changes I, as expected.
7. Each corner is (0.60/√2) = 0.424 m from centre; r² = 0.18. I = 4 × 1.0 × 0.18 = 0.72 kg·m².
8. Hoop: M = I/R² = 12/0.25 = 48 kg. Disc: I = (1/2)MR² gives M = 96 kg. The hoop shape halves the material for the same inertia.

## Summary

Moment of inertia I = Σmr² measures resistance to angular acceleration and depends on mass distribution and axis. Hoop MR², disc (1/2)MR², sphere (2/5)MR², rod (1/12)ML² about its centre. The parallel-axis theorem I = I_cm + Md² shifts axes; composites add and subtract.

**What you can now do:** compute I for standard shapes and composites, shift axes correctly, and explain why rim mass dominates rotational behaviour.

**Forward:** Topic 4 puts torque and inertia together: τ = Iα. That law drives motors, wheels, and every rotating machine in mech-rotation and beyond.
