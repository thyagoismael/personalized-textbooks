# 1. Vector fields

Stand beside a river in an equatorial town after rain. At each point of the water there is a velocity: a speed and a direction. Near the bank it is slow. In the middle it is fast. Behind a rock it may point upstream in an eddy. One number cannot describe this. You need a rule that assigns a vector to every point. That rule is a vector field. The same object describes wind over an equatorial region, electric force around a charged wire, heat flowing through a metal plate, and the force on a cart at every position on a slope. This sprint is about extracting numbers from such fields: how much they spread out, how much they rotate, how much work they do along a path, and how much flows through a surface.

## 1.1 Scalar fields and vector fields

A **scalar field** assigns one number to each point. Temperature in a room is a scalar field: T(x, y, z), in degrees. Pressure in a pipe is a scalar field. Height of land above sea level is a scalar field, h(x, y).

A **vector field** assigns a vector to each point. In three dimensions we write

$$ F(x, y, z) = (P(x, y, z), Q(x, y, z), R(x, y, z)) $$

P, Q, and R are ordinary scalar functions, called the **components** of F. They are the x-, y-, and z-components of the vector at that point. In two dimensions, F(x, y) = (P(x, y), Q(x, y)). Nothing more exotic is hiding here: a vector field is two or three functions packaged together, because the physical quantity has direction.

Worked example. Let F(x, y) = (2x, 3y). At the point (1, −1), F = (2, −3). Its magnitude is √(4 + 9) = √13 ≈ 3.61. At (0, 0), F = (0, 0). At (−2, 1), F = (−4, 3), magnitude 5. Check the pattern: the x-component always points away from the y-axis, and the y-component away from the x-axis, three times as strongly per unit distance. The field stretches space outward, harder in y than in x. Topic 2 turns that sentence into a number.

> **Misconception:** "A vector field is a lot of arrows drawn on paper, so it is a picture, not a function." The picture is a sample. The field itself is the rule F(x, y, z), defined at infinitely many points, most of which nobody drew. Calculations use the rule, never the picture. The picture only guides intuition, and it can mislead if the sample points are badly chosen.

## 1.2 Three fields to know by sight

**Radial field.** F = (x, y), or in space F = (x, y, z). At each point the vector points straight away from the origin, with magnitude equal to the distance from the origin. Write r = (x, y, z) for the position vector and r = |r| = √(x² + y² + z²) for its length. Then the radial field is simply F = r. A variant with constant magnitude is the unit radial field r/r. A variant that weakens with distance is r/r³, whose magnitude is 1/r². That is the shape of gravity and of the electric field of a point charge. It will return in Topic 8, where it does something surprising.

**Rotation field.** F = (−y, x). At (3, 4), F = (−4, 3), magnitude 5. Check perpendicularity: the dot product with the position vector (3, 4) is 3 × (−4) + 4 × 3 = 0. So F is always perpendicular to r, pointing counterclockwise when viewed from positive z. Its magnitude equals the distance from the origin. This is exactly the velocity field of a rigidly rotating disk with angular speed 1 radian per second: a point at distance r from the axle moves at speed r, tangent to its circle. Topic 3 measures this rotation.

**Constant field.** F = (0, −9.8) near Earth's surface, if y is height and the field is gravitational acceleration in m/s². Same vector everywhere. Boring, and constantly useful as an approximation: over a workshop, gravity does not measurably change.

Notice the units. A velocity field has units m/s. A force field has units newtons. The components P, Q, R each carry that unit, while x, y, z carry metres. When you differentiate a component with respect to x later, you divide by metres. Keeping track of this is the cheapest error check in the whole sprint.

## 1.3 Field lines

A **field line** (also called a streamline for a velocity field) is a curve that is everywhere tangent to the field. Drop a leaf in the river: if the flow does not change with time, the leaf follows a field line. For F = (−y, x), field lines are circles around the origin. For F = (x, y), they are rays outward from the origin. For a constant field, they are parallel straight lines.

Field lines obey a differential equation. If the curve is y as a function of x, its slope dy/dx must equal the ratio of the field's components, Q/P, because the tangent direction is (P, Q), and slope is rise over run.

Worked example. Find the field lines of F = (1, 2x). Here dy/dx = 2x/1 = 2x. Integrate: y = x² + C. The field lines are parabolas, shifted up or down by the constant C. Check at x = 0: the field is (1, 0), purely horizontal, and the parabola y = x² + C indeed has slope 0 at x = 0. At x = 1: field (1, 2), slope 2, and the parabola's slope 2x is 2. Consistent.

> **Misconception:** "Field lines can cross." At a crossing point the field would need two different directions at once, which a function cannot give. The exception is a point where F = (0, 0), where direction is undefined; lines may approach such a point from several sides. If your sketch shows crossing lines elsewhere, the sketch is wrong.

## 1.4 Gradient fields: fields that come from a scalar

From Calculus III you know the **gradient** of a scalar field f: ∇f = (∂f/∂x, ∂f/∂y, ∂f/∂z). The gradient is itself a vector field. It points in the direction of fastest increase of f, and its magnitude is that rate of increase per metre.

Worked example. Let f(x, y) = x² + 3xy − y². Then ∇f = (2x + 3y, 3x − 2y). At (1, 2): ∇f = (2 + 6, 3 − 4) = (8, −1). So at that point f increases fastest in roughly the +x direction, at rate |∇f| = √65 ≈ 8.06 units of f per unit distance. Check with a small step: moving 0.01 in x from (1, 2) should increase f by about 8 × 0.01 = 0.08. Compute f(1, 2) = 1 + 6 − 4 = 3. f(1.01, 2) = 1.0201 + 6.06 − 4 = 3.0801. Increase 0.0801. Matches.

A field that is the gradient of some scalar is called a **conservative field**, and f is its **potential**. Gravity is conservative, with potential energy as f (up to sign). Friction is not. Not every field is a gradient: the rotation field (−y, x) is not, and Topic 3 gives the test that proves it. The distinction matters because conservative fields make work calculations trivial, as Topic 4 shows.

One sign convention to fix now. In physics, force is usually F = −∇U, where U is potential energy: force points downhill, toward lower U. In mathematics problems, F = ∇f with no minus sign. Both are used in this sprint, and each problem states which. Confusing the two flips signs, the most common error in the subject.

## Summary

A vector field assigns a vector (P, Q, R) to each point; a scalar field assigns one number. Radial, rotation, and constant fields are the three reference shapes. Field lines are tangent to the field and obey dy/dx = Q/P. The gradient of a scalar is a vector field pointing uphill, fastest increase first.

**What you can now do:** evaluate a field at a point, find its magnitude and direction, recognize radial and rotation patterns, derive field lines in simple cases, and compute a gradient field and check it with a small step.

**Used later in:** every topic of this sprint, then electromagnetism (electric and magnetic fields), fluid mechanics (velocity fields), and heat transfer (heat flux fields).

## Exercises

1. For F(x, y) = (x², xy), find F at (2, 3) and at (−1, 4), with magnitudes.
2. For F(x, y) = (−y, x), find F at (0, 5) and at (−3, 0). State the direction of each in words.
3. A velocity field is v(x, y) = (3, 4) m/s everywhere. A leaf starts at (0, 0). Where is it after 10 s? What is its speed?
4. Find the field lines of F = (x, y) by solving dy/dx = y/x. Describe them geometrically.
5. Find the field lines of F = (2, −1) (constant). What is dy/dx?
6. Let f(x, y, z) = x²y + yz². Compute ∇f and evaluate it at (1, 2, 3).
7. The unit radial field in space is r/r. What is its magnitude at (3, 4, 0)? What are its components there?
8. A point charge field has magnitude proportional to 1/r². If the magnitude at r = 1 m is 900 units, what is it at r = 3 m and at r = 0.5 m?

## Solutions

1. At (2, 3): F = (4, 6), magnitude √(16 + 36) = √52 ≈ **7.21**. At (−1, 4): F = (1, −4), magnitude √17 ≈ **4.12**.
2. At (0, 5): F = (−5, 0), pointing in the **−x direction**. At (−3, 0): F = (0, −3), pointing in the **−y direction**. Both are tangent to circles, counterclockwise, as expected.
3. Displacement = velocity × time = (30, 40) m, so the leaf is at **(30, 40) m**. Speed = √(9 + 16) = **5 m/s**. Check: distance travelled √(30² + 40²) = 50 m in 10 s is 5 m/s. Consistent.
4. dy/dx = y/x separates: dy/y = dx/x, so ln|y| = ln|x| + C, giving **y = Cx**. These are straight rays through the origin. Check: on y = Cx the direction vector is (1, C), parallel to F = (x, Cx) = x(1, C). Tangent, correct.
5. dy/dx = −1/2, so **y = −x/2 + C**: parallel lines of slope −1/2, matching the constant direction (2, −1).
6. ∇f = (2xy, x² + z², 2yz). At (1, 2, 3): (4, 1 + 9, 12) = **(4, 10, 12)**.
7. r = √(9 + 16) = 5, so components are **(3/5, 4/5, 0) = (0.6, 0.8, 0)** and magnitude is **1**, by construction. Check: 0.36 + 0.64 = 1.
8. At 3 m: 900/9 = **100 units**. At 0.5 m: 900/0.25 = **3,600 units**. Halving the distance quadruples the field; tripling divides by nine. This is the inverse-square law.

## Essay prompts

1. Why does a temperature map need only one number per point, while a wind map needs a vector per point? What physical question can the wind map answer that no collection of speed-only measurements can?
2. Explain to a shopkeeper, without formulas, what a field line is, using water flowing past his shop in a gutter. Why can two field lines not cross?
3. What would break if the gradient of a hill's height pointed downhill instead of uphill? Trace one concrete consequence for a ball rolling on the hill and for the sign convention F = −∇U.
