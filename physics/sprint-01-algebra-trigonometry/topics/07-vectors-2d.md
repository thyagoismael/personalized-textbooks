# 7. Vectors in 2D (introduction)

Walk 3 km east, then 4 km north. You walked 7 km, but you are not 7 km from home. You are 5 km from home, in a direction northeast but more north than east. Distance walked and displacement from start are different quantities, and the difference is direction. A **scalar** quantity has magnitude only: mass, temperature, distance walked. A **vector** quantity has magnitude and direction: displacement, velocity, force. Physics needs vectors because the world pushes in directions, and pushes at angles do not add like prices.

## 7.1 Vectors as arrows, components as bookkeeping

Draw a vector as an arrow: length for magnitude, pointing for direction. Two vectors are equal if they have the same magnitude and direction, wherever they are drawn. Location does not matter; displacement east 3 km is the same vector at home or in another city.

The working tool is **components**: split a vector into horizontal (x) and vertical (y) parts. If a vector has magnitude A and makes angle θ with the positive x-axis, then by Topic 5:

$$ A_x = A cos θ, A_y = A sin θ $$

Worked example. A force of 50 N pulls at 30° above horizontal. Horizontal component: 50 × cos 30° = 50 × 0.866 = 43.3 N. Vertical: 50 × sin 30° = 25 N. The pull mostly drags forward and partly lifts. That decomposition — how much forward, how much up — is the entire practical content of the angled force.

Reverse direction: given components, magnitude comes from Pythagoras, |A| = √(A_x² + A_y²), and direction from tan θ = A_y/A_x, so θ = arctan(A_y/A_x), with quadrant checked from the signs of the components. For the walk: displacement components (3, 4) km, magnitude √(9+16) = 5 km, direction arctan(4/3) ≈ 53.1° north of east. The 3-4-5 triangle, third appearance in this sprint. It will not be the last.

We write a vector by its components: A = (A_x, A_y). This pair is the vector, for calculation purposes. The arrow is the picture; components are the arithmetic.

## 7.2 Adding vectors: components add, magnitudes do not

To add vectors, add components separately: (a, b) + (c, d) = (a + c, b + d). Graphically this is placing arrows tip-to-tail. Arithmetically it is bookkeeping per axis, and axes do not interfere: east-west motion and north-south motion are independent. That independence is deep. It is why a projectile's horizontal and vertical motions can be solved separately.

Worked example. Two forces act on a crate: F₁ = (30, 0) N east, F₂ = (0, 40) N north. Resultant F = (30, 40) N, magnitude 50 N, direction arctan(40/30) ≈ 53.1° north of east. Note: 30 + 40 = 70 ≠ 50. Magnitudes add only when vectors point the same way. At right angles, Pythagoras governs. In opposite directions, they subtract.

> **Misconception:** "Two 10 N forces always make 20 N." Only if aligned. At right angles they make about 14.1 N. Opposite, they cancel to zero. Direction is not a detail; it is half the quantity.

Subtraction is addition of the negative: A − B = A + (−B), where −B flips both component signs, reversing direction. Multiplying a vector by a scalar scales magnitude; a negative scalar also reverses direction. 2 × (3, 4) = (6, 8), magnitude 10. −1 × (3, 4) = (−3, −4), magnitude 5, pointing opposite.

## 7.3 Unit vectors

A **unit vector** has magnitude 1 and exists to carry direction. The standard pair: î = (1, 0) pointing east (positive x), ĵ = (0, 1) pointing north (positive y). Any vector is A = A_x î + A_y ĵ. The walk displacement is 3î + 4ĵ km. This notation is compact and makes component arithmetic visible. You will meet it in every mechanics text.

## 7.4 Equilibrium: when vectors cancel

If the vector sum of forces on an object is zero, the object does not accelerate. This is **equilibrium**, and component-wise it means ΣF_x = 0 and ΣF_y = 0 separately. Two equations, because a vector equation in 2D is always two scalar equations. That is a general principle: one vector equation, one equation per component.

Worked example. A lamp hangs from two ropes. Rope 1 pulls with components (−30, 40) N, rope 2 with (30, 40) N. Sum: (0, 80) N upward. For equilibrium, gravity must pull down with 80 N, so the lamp's weight is 80 N, mass about 8.2 kg. Horizontal components cancelled by symmetry; vertical components added. Real structures work exactly like this, with more ropes.

## 7.5 Relative velocity: vectors in everyday life

A boat crosses a river. Relative to the water it moves north at 3 m/s. The river flows east at 4 m/s. Relative to the bank, the boat's velocity is (4, 3) m/s: magnitude 5 m/s, direction arctan(3/4) ≈ 36.9° north of east. It lands downstream of where it aimed. Pilots correct for wind the same way. The rule: velocities add as vectors when changing reference frames. "Reference frame" means the viewpoint from which motion is measured — bank, water, boat. Stating the frame is part of stating the velocity, just as stating the unit is part of stating a quantity.

## Summary

Vectors have magnitude and direction; scalars have magnitude only. Components split a vector into independent x and y parts using cosine and sine. Add vectors component by component; magnitudes add only when aligned. Magnitude from Pythagoras, direction from arctangent with quadrant check. Equilibrium means each component sum is zero. Velocities add as vectors across reference frames.

**What you can now do:** decompose an angled force or velocity into components, add vectors and find the resultant's magnitude and direction, and set up equilibrium conditions per axis.

**Used later in:** mechanics (forces, projectile motion), momentum, electric fields — vectors are the native language of physics from here on.

## Calculation exercises

1. A displacement has components (6, 8) m. Find magnitude and direction (angle from positive x-axis).
2. A force of 100 N acts at 60° above horizontal. Find its components.
3. Add A = (2, −3) and B = (−5, 7). Give the resultant components and magnitude.
4. Two forces: 40 N east and 30 N west act on a box, plus 50 N north. Find the resultant magnitude and direction.
5. A plane flies north at 200 km/h relative to the air. Wind blows east at 50 km/h. Find velocity relative to the ground: magnitude and direction.
6. Vector A = 4î − 3ĵ. Find |A| and the unit vector in A's direction.
7. A sign hangs in equilibrium. Two ropes pull with components (−20, 30) N and (20, 30) N. What is the sign's weight? What changes if the right rope is cut — in words, which way does the sign move first?
8. A hiker walks 5 km at 37° north of east, then 5 km east. Find total displacement components, magnitude, and direction. (Use sin 37° ≈ 0.60, cos 37° ≈ 0.80.)

## Solutions

1. Magnitude √(36 + 64) = **10 m**. Direction arctan(8/6) ≈ **53.1°**.
2. F_x = 100 × cos 60° = **50 N**. F_y = 100 × sin 60° = **86.6 N**.
3. Resultant (−3, 4). Magnitude √(9 + 16) = **5**.
4. Components: x: 40 − 30 = 10 N east; y: 50 N north. Magnitude √(100 + 2,500) = √2,600 ≈ **51.0 N**. Direction arctan(50/10) ≈ **78.7°** north of east.
5. Components (50, 200) km/h. Magnitude √(2,500 + 40,000) = √42,500 ≈ **206 km/h**. Direction arctan(200/50) ≈ **76.0°** north of east, i.e. about 14° east of north.
6. |A| = √(16 + 9) = **5**. Unit vector: A/5 = **0.8î − 0.6ĵ**. Check magnitude: √(0.64 + 0.36) = 1. Correct.
7. Rope sum: (0, 60) N up, so weight is **60 N** down. If the right rope is cut, the remaining rope pulls up and to the left, and gravity pulls down: the sign swings left and down, toward hanging under the remaining attachment point.
8. First leg: (5 × 0.80, 5 × 0.60) = (4.0, 3.0) km. Add second leg (5, 0): total **(9.0, 3.0) km**. Magnitude √(81 + 9) = √90 ≈ **9.49 km**. Direction arctan(3/9) ≈ **18.4°** north of east.

## Essay prompts

1. Explain to a delivery driver why "I drove 100 km today" and "I am 100 km from the depot" are different statements, and which one is a vector. What extra information does the vector carry?
2. Two people pull a crate with equal force. Explain how the crate can stay still, move slowly, or move fast depending only on the angle between the ropes. What angle gives the strongest pull, and why do tug-of-war teams line up straight?
3. A swimmer aims straight across a river but lands downstream. Explain using components why aiming upstream at an angle can fix this, and what trade-off the swimmer pays.
