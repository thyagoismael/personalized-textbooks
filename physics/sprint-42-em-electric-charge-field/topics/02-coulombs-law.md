# Topic 2 — Coulomb's Law

Two small charged spheres hang from threads. Bring them near each other and the threads angle apart or pull together. Double the separation and the deflection falls to a quarter. Double one charge and the deflection doubles. That experiment, done carefully with a torsion balance by Charles-Augustin de Coulomb in the 1780s, is the foundation of electrostatics. It has the same inverse-square shape as Newton's gravitation, which is why the two laws are taught side by side, and why their differences matter.

A **point charge** is an idealisation: a charged object small enough compared with the distances in the problem that its size and shape can be ignored. A charged metal ball of radius 1 cm viewed from 1 m away is a point charge. The same ball 2 cm from another ball is not; charge redistributes over the surfaces and the simple law needs correction. State the assumption when you use it.

## The law

The magnitude of the electric force between two point charges q₁ and q₂ separated by distance r in vacuum is

$$ F = k |q₁ q₂| / r², k = 1/(4π ε₀) ≈ 8.99 × 10⁹ N·m²/C² $$

where **ε₀**, the permittivity of free space, is ε₀ ≈ 8.854 × 10⁻¹² C²/(N·m²). Both constants describe the same physics; k is convenient for point charges, ε₀ appears naturally for sheets, capacitors, and Maxwell's equations. In this sprint use k = 8.99 × 10⁹ N·m²/C² and ε₀ = 8.85 × 10⁻¹² C²/(N·m²) unless more digits are given.

Direction is along the line joining the charges. Like signs repel: each charge is pushed away from the other. Unlike signs attract: each is pulled toward the other. The forces form a Newton third-law pair, equal in magnitude, opposite in direction, acting on different bodies. A common error is to cancel them on one body; they never act on the same body.

In vector form, the force on charge 2 due to charge 1 is

$$ F₂ = k q₁ q₂ / r² × r̂₁₂ $$

where r̂₁₂ is the unit vector pointing from charge 1 to charge 2. Check the signs: if q₁q₂ is positive, F₂ points along r̂₁₂, away from charge 1, repulsion. If q₁q₂ is negative, F₂ points opposite, toward charge 1, attraction. The formula carries the direction if you let the signs work. Do not insert absolute values and then guess directions separately unless you draw the diagram; sign errors live there.

Units check: k has units N·m²/C², q₁q₂ has C², r² has m², so F has newtons. If your answer has other units, the algebra is wrong before the arithmetic starts.

> **Misconception:** "Electric force is always stronger than gravity, so gravity can be ignored between charged objects." Between elementary particles the electric force is stronger by about 10³⁶. Between macroscopic objects, near-perfect charge cancellation makes net electric force small, while mass adds up. Two 1 kg masses attract gravitationally with about 6.7 × 10⁻¹¹ N at 1 m; two objects each carrying 1 μC repel with about 9 × 10⁻³ N at 1 m. Which force matters depends on net charge, not on slogans.

## Superposition: forces add as vectors

With more than two charges, **superposition** applies: the total force on a charge is the vector sum of the forces from each other charge, computed as if the others were absent. This linearity is an experimental fact of electrostatics in vacuum and the reason the whole subject is tractable. Procedure: draw positions, compute each force magnitude, resolve into x and y components with signs from the diagram, add components, then find magnitude and angle. Never add magnitudes of forces pointing in different directions.

Equilibrium problems use the same machinery: a charge placed where net force is zero. For two fixed charges of the same sign, the zero point lies between them, closer to the smaller charge. For opposite signs, it lies outside, on the side of the smaller magnitude charge. Setting magnitudes equal gives a quadratic; discard roots that contradict the assumed region, and check direction, not only magnitude.

Coulomb's law in a material medium is modified. In a dielectric, polarisation reduces the force between embedded charges, roughly by the relative permittivity εᵣ: F ≈ k|q₁q₂|/(εᵣr²) for charges in a large uniform dielectric. Water has εᵣ ≈ 80, which is one reason ions in solution interact more weakly than in vacuum. Air has εᵣ ≈ 1.0006, so vacuum formulas work in air to better than a tenth of a percent. This sprint works in vacuum or air unless stated.

The law is also an approximation in time. It assumes charges at rest. Moving charges produce magnetic forces as well, and changes in the field propagate at the speed of light, not instantly. For statics, and for slowly moving charges in most engineering, Coulomb's law is exact enough; full electrodynamics comes in later nodes.

> **Misconception:** "The force depends on the masses or materials of the charged objects." In vacuum it depends only on the charges and separation. A charged plastic bead and a charged metal bead with the same q at the same r exert the same force on a third charge. Material matters for how charge distributes on extended bodies, not for the point-charge law itself.

## Worked checks

**Check 1 — two microcoulombs.** q₁ = +2.0 μC, q₂ = −3.0 μC, r = 0.10 m. F = 8.99 × 10⁹ × (2.0 × 10⁻⁶)(3.0 × 10⁻⁶)/(0.10)² = 8.99 × 10⁹ × 6.0 × 10⁻¹²/0.010 ≈ 5.4 N, attractive. That is the weight of about 0.55 kg, from charges you could put on small spheres. Units: (N·m²/C²)(C²)/(m²) = N. Limiting case: at r = 1.0 m the force falls by 100, to 0.054 N. Inverse-square scaling is brutal; distance is the strongest lever you control.

**Check 2 — inside the hydrogen atom.** Proton and electron separated by about 0.53 × 10⁻¹⁰ m, the Bohr radius. F = k e²/r² = 8.99 × 10⁹ × (1.602 × 10⁻¹⁹)²/(0.53 × 10⁻¹⁰)² ≈ 8.2 × 10⁻⁸ N. Tiny in newtons, but the electron mass is 9.11 × 10⁻³¹ kg, so acceleration a = F/m ≈ 9.0 × 10²² m/s². Magnitude check: atomic forces look small only because atomic masses are smaller still. This classical picture is not the real quantum atom, but the force scale is right.

**Check 3 — three charges on a line.** q₁ = +4.0 μC at x = 0, q₂ = −2.0 μC at x = 0.30 m, q₃ = +1.0 μC at x = 0.50 m. Force on q₃ from q₁: repulsive, +x direction, F₁₃ = 8.99 × 10⁹ × 4.0 × 10⁻¹²/0.25 ≈ 0.144 N. Force on q₃ from q₂: attractive toward q₂, −x direction, distance 0.20 m, F₂₃ = 8.99 × 10⁹ × 2.0 × 10⁻¹²/0.040 ≈ 0.450 N. Net F = 0.144 − 0.450 = −0.306 N, that is 0.31 N in the −x direction. The nearer, smaller charge wins because r² beats q. Always compare q/r² contributions, not q alone.

## Calculation exercises

1. Two point charges, +5.0 μC and +5.0 μC, are 0.20 m apart. Find the force magnitude and direction on each.
2. Charges +1.0 μC and −4.0 μC are 0.30 m apart. Find the force. If the separation is halved, what is the new force?
3. Two identical charges 0.20 m apart repel with 0.90 N. Find each charge.
4. An electron and a proton are 1.0 × 10⁻¹⁰ m apart. Find the attractive force and the electron's acceleration.
5. q₁ = +3.0 μC at x = 0, q₂ = +3.0 μC at x = 0.40 m. Where on the x-axis is the net force on a third charge zero? Does the answer depend on the third charge's sign or size?
6. Charges +2.0 μC at (0, 0) and −2.0 μC at (0.30 m, 0). Find the force vector on a +1.0 μC charge at (0.30 m, 0.40 m). Give components, magnitude, and angle.
7. Two protons are 1.0 fm = 1.0 × 10⁻¹⁵ m apart in a nucleus. Find the repulsive electric force. The strong nuclear force must overcome this; comment on its required strength.
8. A charge q hangs in equilibrium at angle θ from vertical on a thread, repelled horizontally by a fixed charge. If q = 1.0 μC, mass 0.010 kg, horizontal force 0.020 N, find θ and thread tension. Use g = 9.8 m/s².

## Essay prompts

1. Coulomb's law and Newton's gravitation have the same form. List three differences that matter physically, and explain why planets are governed by the weaker force.
2. "Superposition means charges do not affect each other's fields." Explain what superposition actually claims, and where it fails or needs care for extended conductors.
3. Why does increasing separation reduce electrostatic problems in a workshop faster than reducing charge? Use the exponents, and give a practical example such as dust, sparks, or electronics handling.

## Solutions

1. F = 8.99 × 10⁹ × 25 × 10⁻¹²/0.040 ≈ 5.6 N, repulsive: each pushed away from the other, equal and opposite.
2. F = 8.99 × 10⁹ × 4.0 × 10⁻¹²/0.090 ≈ 0.40 N attractive. Halving r multiplies F by four: 1.6 N.
3. q = r√(F/k) = 0.20 × √(0.90/8.99 × 10⁹) = 0.20 × 1.0 × 10⁻⁵ = 2.0 × 10⁻⁶ C = 2.0 μC.
4. F = 8.99 × 10⁹ × (1.602 × 10⁻¹⁹)²/10⁻²⁰ ≈ 2.3 × 10⁻⁸ N. a = F/mₑ = 2.3 × 10⁻⁸/9.11 × 10⁻³¹ ≈ 2.5 × 10²² m/s² toward the proton.
5. By symmetry at x = 0.20 m, midway. Independent of the third charge: both forces scale with it, and directions reverse together if its sign flips. It is unstable equilibrium along x, stable along the perpendicular direction for a positive test charge; check by displacing slightly.
6. From +2.0 μC at origin: distance 0.50 m, direction from origin to (0.30, 0.40) is (0.6, 0.8), magnitude F = 8.99 × 10⁹ × 2.0 × 10⁻¹²/0.25 = 0.0719 N, components (0.0431, 0.0575) N. From −2.0 μC at (0.30, 0): distance 0.40 m, attraction downward, F = 8.99 × 10⁹ × 2.0 × 10⁻¹²/0.16 = 0.112 N, components (0, −0.112) N. Net (0.043, −0.055) N, magnitude 0.070 N, angle about 52 degrees below the +x axis.
7. F = 8.99 × 10⁹ × (1.602 × 10⁻¹⁹)²/10⁻³⁰ ≈ 230 N. Two protons repel with roughly the weight of a 23 kg mass. The strong force must exceed this at femtometre range, then switch off beyond a few femtometres, which is why heavy nuclei need neutrons as glue.
8. tan θ = F/(mg) = 0.020/(0.010 × 9.8) = 0.204, θ ≈ 11.5 degrees. Tension T = √((mg)² + F²) = √(0.098² + 0.020²) ≈ 0.100 N.

## Summary

Coulomb's law, F = k|q₁q₂|/r² with k ≈ 8.99 × 10⁹ N·m²/C², gives the force between point charges: along the joining line, repulsive for like signs, attractive for unlike, and adding by vector superposition for many charges. You can now compute magnitudes, directions, components, and equilibrium points, and check units and inverse-square scaling. Forward: Topic 3 repackages this force as a field, so one charge can be described once and then applied to any test charge placed near it.
