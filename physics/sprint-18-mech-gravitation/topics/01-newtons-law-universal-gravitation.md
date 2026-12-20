# 1. Newton's Law of Universal Gravitation

Drop a wrench in a worklocal shop and it falls. The Moon does not fall to the ground, yet it is pulled by the same Earth. Newton's claim, published in 1687, is that these are one phenomenon with one formula: every mass attracts every other mass, the pull grows with both masses, and it weakens with the square of the distance between them. That single sentence, made precise, predicts falling tools, tides, satellite orbits, and the motion of planets. This sprint turns it into numbers you can check.

## The law

For two point masses m₁ and m₂ separated by distance r (centre to centre), the magnitude of the attractive force on each is

$$F = G m₁ m₂ / r²$$

**G** is the gravitational constant, G = 6.674×10⁻¹¹ N·m²/kg². It is measured in laboratories, not derived; it is one of the least precisely known constants in physics, known to about 2 parts in 100,000. The force on m₁ points toward m₂, and the force on m₂ points toward m₁, with equal magnitude. That equality is Newton's third law: Earth pulls you down with about 700 N, and you pull Earth up with exactly the same 700 N. Earth barely accelerates because its mass is enormous: a = F/M ≈ 700 / (5.97×10²⁴) ≈ 1.2×10⁻²² m/s². The asymmetry you feel is in the accelerations, not in the forces.

**Point mass** means an object small compared with r, or — a result Newton proved with calculus — any spherically symmetric body, viewed from outside it. A uniform sphere attracts an external object exactly as if all its mass sat at its centre. That is why we may treat Earth, the Moon, and the Sun as points at their centres for most orbit calculations, even though they are large. Inside a sphere the rule changes; Topic 2 handles that.

Constants used throughout this sprint. State them in your own work; a number without its inputs cannot be checked.

| Quantity | Symbol | Value used |
|---|---|---|
| Gravitational constant | G | 6.674×10⁻¹¹ N·m²/kg² |
| Earth mass | M_E | 5.97×10²⁴ kg |
| Earth mean radius | R_E | 6.37×10⁶ m = 6370 km |
| Earth GM product | μ_E = G M_E | 3.984×10¹⁴ m³/s² |
| Moon mass / radius | M_M, R_M | 7.35×10²² kg, 1.74×10⁶ m |
| Sun mass | M_S | 1.99×10³⁰ kg |
| Earth–Sun distance | 1 AU | 1.496×10¹¹ m |
| Earth–Moon distance | d | 3.84×10⁸ m = 384,000 km |

The product μ = GM, called the **standard gravitational parameter**, appears so often that engineers tabulate μ directly, because orbits measure μ far more precisely than G and M separately. For Earth, μ_E = 3.984×10¹⁴ m³/s². Check the units of G: F = G m₁m₂/r² gives [G] = N·m²/kg² = (kg·m/s²)·m²/kg² = m³/(kg·s²). Then [μ] = m³/s², as tabulated. Unit checks like this catch most algebra slips before they become wrong answers.

## Inverse-square means fast weakening

Double the distance, quarter the force. Triple it, one ninth. Move ten times farther, one hundredth. This is not a gentle fade; it is the reason gravity from a nearby small object is undetectable while gravity from a distant huge one dominates. Two 70 kg people standing 1 m apart attract each other with F = 6.674×10⁻¹¹ × 70 × 70 / 1² ≈ 3.3×10⁻⁷ N, about the weight of a 0.03 mg grain — far below friction, air currents, and any workshop scale. Two 1000 kg machine blocks 1 m apart: F ≈ 6.7×10⁻⁵ N. Still nothing. Gravity between human-scale objects is real and irrelevant; it matters only when at least one mass is astronomical, or in precision laboratory instruments built to isolate it (Cavendish-type torsion balances, which is how G is measured).

Superposition holds: with several masses, the total force is the vector sum of the pairwise forces. The Sun and Moon both pull on Earth; a satellite near Earth feels Earth mainly, the Moon and Sun as small corrections. Vector sum means directions matter: two equal pulls at right angles give a resultant √2 times each, at 45° between them, not double.

## Worked example 1: your weight from the law

Take m = 80 kg at Earth's surface, r = R_E = 6.37×10⁶ m.

F = G M_E m / R_E² = μ_E m / R_E² = (3.984×10¹⁴ × 80) / (6.37×10⁶)².

Numerator: 3.19×10¹⁶. Denominator: 4.06×10¹³. F ≈ 786 N. Divide by m: 9.82 m/s². That is g, recovered from G, M_E, and R_E — Topic 2 makes this systematic. Note the small difference from the familiar 9.81: we used a mean radius; Earth is slightly flattened and rotating, so measured g varies from about 9.78 at the equator to 9.83 at the poles. A 0.1% discrepancy from rounding inputs is normal; a factor of two is an error. Learn to tell those apart.

## Worked example 2: Earth–Moon and Sun–Earth forces

Earth–Moon: F = G M_E M_M / d² = 6.674×10⁻¹¹ × 5.97×10²⁴ × 7.35×10²² / (3.84×10⁸)² ≈ 1.98×10²⁰ N.

Sun–Earth: F = G M_S M_E / (1 AU)² = 6.674×10⁻¹¹ × 1.99×10³⁰ × 5.97×10²⁴ / (1.496×10¹¹)² ≈ 3.54×10²² N, about 180 times larger. Yet the Moon dominates the tides (Topic 8), because tides depend on the *difference* of pull across Earth, which scales as 1/r³, punishing distance harder. Keep that distinction: force scales as 1/r², tidal effect as 1/r³. Confusing them is the standard error in popular explanations.

Check by acceleration instead: Earth's acceleration toward the Sun is F/M_E = 3.54×10²² / 5.97×10²⁴ ≈ 5.9×10⁻³ m/s². Over one year that centripetal acceleration bends Earth's velocity vector (29.8 km/s) around a full circle: a = v²/r = (2.98×10⁴)² / 1.496×10¹¹ ≈ 5.9×10⁻³ m/s². Same number, two routes. That agreement is the whole theory of orbits in miniature, developed in Topic 4.

> **Misconception:** "Gravity needs air, or stops in space; astronauts float because there is no gravity up there." Wrong on both counts. At 400 km altitude, where the space station flies, g is still about 8.7 m/s², 89% of its surface value (Topic 2). Astronauts float because station and crew are in continuous free fall around Earth together — everything accelerates at the same rate, so nothing presses on anything. Gravity in orbit is nearly as strong as on the ground; what is missing is a floor pushing back.

## Limits of the law

Newton's law is an approximation. It assumes instantaneous action at a distance and works when speeds are far below light speed and fields are weak. Mercury's orbit precesses by an extra 43 arcseconds per century that Newton cannot explain; Einstein's general relativity does. For satellites, planets, and engineering, Newton is accurate to far better than other error sources (drag, Earth's lumpiness). Knowing a model's domain is part of using it: Newton for orbits and structures, relativity for GPS clock corrections at the nanosecond level and for black holes. The law also says nothing about *why* mass attracts; it is a precise description, tested to extraordinary accuracy, not a mechanism.

## Exercises

1. Compute the gravitational force between two 1000 kg blocks whose centres are 2.0 m apart. Compare with the weight of one block.
2. A 60 kg person stands on Earth. Compute the force Earth exerts on the person and the force the person exerts on Earth, using μ_E and R_E. Compute Earth's resulting acceleration.
3. At what distance from Earth's centre is the force on a 1 kg mass exactly 1.00 N? Give the altitude above the surface.
4. The force between two masses is 36 N at separation r. What is it at separation 3r? At r/2?
5. Mars: M = 6.42×10²³ kg, R = 3.39×10⁶ m. Compute the weight of an 80 kg person on Mars and the surface acceleration.
6. Two equal masses m attract with force F at distance r. One mass is doubled and the distance is doubled. What is the new force in terms of F?
7. Estimate the force between you (80 kg) and the Moon when it is overhead, d = 3.84×10⁸ m. Compare with your weight.
8. Show from F = G m₁m₂/r² that G has units m³/(kg·s²), and that μ = GM has units m³/s². Why is μ easier to measure precisely than M alone?

## Solutions

1. F = 6.674×10⁻¹¹ × 10⁶ / 4 ≈ 1.7×10⁻⁵ N. Weight of one block ≈ 9810 N. Ratio ≈ 1.7×10⁻⁹. Undetectable in a workshop.
2. F = μ_E m/R_E² = 3.984×10¹⁴ × 60 / 4.06×10¹³ ≈ 589 N, both ways. a_Earth = 589 / 5.97×10²⁴ ≈ 9.9×10⁻²³ m/s².
3. 1.00 = μ_E × 1 / r², so r = √(3.984×10¹⁴) ≈ 2.00×10⁷ m = 20,000 km from the centre; altitude ≈ 20,000 − 6370 ≈ 13,600 km. Check: g there is 1.00 m/s², about a tenth of surface g, and (6370/20,000)² ≈ 0.10. Consistent.
4. At 3r: 36/9 = 4 N. At r/2: 36 × 4 = 144 N.
5. a = GM/R² = 6.674×10⁻¹¹ × 6.42×10²³ / (3.39×10⁶)² ≈ 3.73 m/s². Weight = 80 × 3.73 ≈ 298 N, about 38% of Earth weight.
6. Numerator doubles, denominator quadruples: F_new = (2/4)F = F/2.
7. F = 6.674×10⁻¹¹ × 80 × 7.35×10²² / (3.84×10⁸)² ≈ 2.7×10⁻³ N, versus weight 786 N — about 3 parts per million. Real, negligible for standing, but its variation across Earth drives tides.
8. [G] = [F][r²]/[m²] = (kg·m/s²)(m²)/(kg²) = m³/(kg·s²). [μ] = m³/(kg·s²) × kg = m³/s². Orbits respond to μ directly (periods and speeds, Topics 4–5), so μ is measured from tracking; separating M requires G from a laboratory, the imprecise step.

## Essay prompts

1. Explain to a shopkeeper why he pulls Earth exactly as hard as Earth pulls him, yet only he falls. Use numbers, not slogans.
2. "Gravity is weak" and "gravity rules the universe" are both said. Reconcile them using G, the masses involved, and the fact that gravity only attracts and cannot be shielded.
3. Newton's law gives no mechanism and is slightly wrong for Mercury. Why is it still rational to build satellite systems on it? What would count as evidence that you must switch models?

## Summary

Every pair of masses attracts with F = G m₁m₂/r², along the line joining their centres, equal and opposite on the two bodies. Spherically symmetric bodies act as point masses at their centres from outside. With G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg, R_E = 6.37×10⁶ m, the law reproduces weight, the Earth–Moon force (≈2.0×10²⁰ N), and Earth's orbital acceleration. Inverse-square weakening makes human-scale gravity negligible and astronomical gravity dominant.

What you can now do: compute gravitational forces between any two masses, check units and magnitudes, and explain why equal forces produce wildly unequal accelerations.

Forward link: Topic 2 divides force by test mass to get the gravitational field g(r); orbits (mech-gravitation, Topics 4–8) and later electromagnetism reuse the field idea with a different source.
