# Topic 1 — Two Kinds of Mass

Drop a hammer and a feather in air and the hammer wins easily. Drop them in a vacuum chamber — or, as Apollo 15 astronauts did on the Moon in 1971, on an airless surface — and they strike the ground together. This everyday-looking fact hides one of the deepest coincidences in physics. In Newton's mechanics, mass does two completely different jobs. It measures how strongly an object resists acceleration, and it measures how strongly gravity pulls on the object. There is no logical reason, inside Newtonian theory, why the number doing the first job should equal the number doing the second. Yet experiment says they are equal to extraordinary precision. Einstein took that coincidence seriously, promoted it to a principle, and built general relativity on it. This sprint follows that path: from two kinds of mass, through the elevator thought experiment, to gravitational redshift and clocks that tick at different rates at different heights.

## Inertial mass: resistance to acceleration

**Inertial mass**, written m_i, appears in Newton's second law. Apply a known force F to an object, measure its acceleration a, and the ratio defines m_i:

$$ F = m_i a $$

Push twice as hard and the acceleration doubles; double the mass and the same push produces half the acceleration. Inertial mass is measured with springs, collisions, oscillations — any interaction except gravity. A balance in a weightless space station cannot compare weights, but an inertial balance (a tray on a spring, oscillating sideways) still measures m_i perfectly well, because it never asks gravity for help.

Inertial mass also appears in momentum p = m_i v and kinetic energy (1/2) m_i v². It is, in short, the quantity that says how much an object insists on keeping its current state of motion.

## Gravitational mass: the charge of gravity

**Gravitational mass**, written m_g, appears in Newton's law of gravitation. The force between two bodies depends on the product of their gravitational masses:

$$ F = G M_g m_g / r² $$

Here gravitational mass plays the role electric charge plays in Coulomb's law: it is the "charge" to which gravity couples. An object with twice the gravitational mass feels twice the pull in the same gravitational field, just as a charge of 2 coulombs feels twice the force of a charge of 1 coulomb in the same electric field.

Nothing in the structure of Newtonian mechanics forces the gravitational charge of a body to equal its inertial mass. For electric charge the analogous statement is plainly false: an electron and a proton have equal and opposite charges but masses differing by a factor of about 1836, so their charge-to-mass ratios differ enormously, and in an electric field they accelerate at wildly different rates. If gravity worked like electricity, different materials would fall at different rates according to their m_g/m_i ratio, and "the acceleration due to gravity" would not be a single number g but a property of each falling object.

## Why everything falls together

Combine the two laws for a body falling near Earth. Gravity supplies the force, inertia resists it:

$$ m_i a = G M_g m_g / r² $$

$$ a = (m_g / m_i) × G M_g / r² $$

The acceleration is independent of the falling body exactly when m_g/m_i is the same for all bodies. We then choose units so that this universal ratio is 1, write simply m for both, and call G M_g/r² the gravitational field strength g ≈ 9.80 m/s² at Earth's surface. The universality of free fall — all bodies fall alike, air resistance aside — is therefore equivalent to the statement that gravitational and inertial mass are proportional, with the same constant for wood, lead, feathers, and astronauts.

Galileo argued for this from thought experiments and inclined planes; Newton tested it with pendulums of different materials, reasoning that a pendulum's period depends on m_i/m_g, and found equality to about one part in a thousand. Each century since has tightened the bound. Topic 2 follows those tests to their modern precision of about one part in 10¹⁵.

## A coincidence that demands explanation

Within Newtonian physics the equality m_g = m_i is an unexplained empirical accident, like discovering that every object's electric charge happened to be exactly proportional to its mass. Einstein's move in 1907 was to refuse to treat it as an accident. If all bodies fall identically, then perhaps gravity is not a force pulling on a special charge at all. Perhaps a freely falling observer is simply moving inertially — following the natural, unforced path through spacetime — and what we call gravity is the behaviour of those natural paths near a massive body. That reinterpretation is general relativity. But it begins with the modest-looking observation of this topic: one number, not two, describes how matter responds to gravity and to everything else.

Throughout this sprint we use g = 9.80 m/s², c = 3.00 × 10⁸ m/s, and Earth's radius R = 6.37 × 10⁶ m, with GM = 3.99 × 10¹⁴ m³/s² for Earth, so that GM/R² = 9.83 m/s² at the mean surface — close enough to the local g, which varies slightly with latitude and altitude.

> **Misconception:** Heavy objects fall faster because gravity pulls them harder. Gravity does pull a heavy object harder — force is proportional to m_g — but the heavy object is also proportionally harder to accelerate, because resistance is proportional to m_i. The two effects cancel exactly when m_g = m_i. The feather loses in air not because gravity treats it differently, but because air resistance, a non-gravitational force, is large compared with its small weight. Remove the air and the cancellation is exposed.

## Worked examples

**Example 1 — A world where the ratio differs.** Suppose, contrary to fact, that lead had m_g/m_i = 1.001 while wood had exactly 1.000, with g defined by wood as 9.80 m/s². Lead would fall with a = 1.001 × 9.80 = 9.81 m/s². Dropped together from 45 m, wood takes t = √(2 × 45/9.80) = 3.03 s. In that time lead falls (1/2)(9.81)(3.03)² = 45.05 m, landing about 5 cm ahead — easily visible. Real experiments exclude differences a trillion times smaller than this hypothetical one.

**Example 2 — Pendulum test.** A pendulum of length L has period T = 2π√((m_i/m_g)(L/g₀)), where g₀ = GM/r² is the field strength. For L = 1.00 m and m_i = m_g, T = 2π√(1.00/9.80) = 2.01 s. If some material had m_g/m_i larger by 1 part in 10⁶, its period would shrink by half that fraction, 5 × 10⁻⁷, i.e. by about 1.0 μs per swing. Timing 10⁵ swings (about 56 hours) would accumulate a 0.10 s discrepancy — Newton's method, pushed with better clocks and materials.

**Example 3 — Electric contrast.** In an electric field E = 100 V/m, a proton (charge 1.60 × 10⁻¹⁹ C, mass 1.67 × 10⁻²⁷ kg) accelerates at a = qE/m = 9.6 × 10⁹ m/s². An electron in the same field accelerates about 1836 times faster, 1.8 × 10¹³ m/s², in the opposite direction. Charge-to-mass ratios are material properties; gravitational-mass-to-inertial-mass ratio, experimentally, is not. That contrast is the whole puzzle.

## Exercises

1. A body has m_i = 2.0 kg and, hypothetically, m_g = 2.2 kg, in a field g₀ = 9.80 m/s². Find the gravitational force on it and its free-fall acceleration.
2. Two materials differ in m_g/m_i by 1 part in 10⁹. Dropped from rest through 100 m in vacuum, by roughly how much distance does one lead the other at landing? (Use Δa/a = 10⁻⁹ and think about fractions.)
3. A spring of stiffness k = 50 N/m oscillates with a 0.50 kg mass on a horizontal frictionless surface. Find the period. Would the period change on the Moon? Would a pendulum clock's period change on the Moon? Explain the difference.
4. Show that if m_g = k m_i for all bodies with a universal constant k ≠ 1, the constant can be absorbed into G. What observable would distinguish k ≠ 1 if k depended on composition?
5. An astronaut on a space station measures a tool's mass with (a) a spring scale hanging it from a hook, (b) an inertial balance oscillating it sideways. Which works, and which mass does it measure?
6. Earth's surface field is g₀ = GM/R². Using GM = 3.99 × 10¹⁴ m³/s² and R = 6.37 × 10⁶ m, compute g₀. A 70 kg person: compute weight and the acceleration if m_g/m_i were 0.999 for people but 1.000 for the test masses defining g.

### Solutions

1. Force = m_g g₀ = 2.2 × 9.80 = 21.6 N. Acceleration = F/m_i = 21.6/2.0 = 10.8 m/s², i.e. 10 percent faster than standard free fall.
2. Fall time t = √(2 × 100/9.80) = 4.52 s. The fractional distance difference at fixed time equals the fractional acceleration difference, 10⁻⁹, so the lead is about 100 m × 10⁻⁹ = 10⁻⁷ m = 0.1 μm. Detecting such differences needs either huge drops or, better, the null methods of Topic 2.
3. T = 2π√(m_i/k) = 2π√(0.50/50) = 2π × 0.10 = 0.63 s. Unchanged on the Moon: only inertial mass and spring stiffness enter. A pendulum period T = 2π√(L/g) lengthens on the Moon because lunar g is about 1.62 m/s²; the pendulum compares m_i against gravity, the spring balance does not.
4. With m_g = k m_i universally, F = G(kM_i)(km_i)/r² = (Gk²)M_i m_i/r², so defining G′ = Gk² makes the theory identical with m_g′ = m_i. Only composition-dependence of k is observable, as different free-fall accelerations or pendulum periods for different materials.
5. (a) Fails: station and tool fall together, so the spring is unstretched and reads zero. (b) Works: oscillation period T = 2π√(m_i/k) measures inertial mass, no gravity needed.
6. g₀ = 3.99 × 10¹⁴/(6.37 × 10⁶)² = 3.99 × 10¹⁴/4.06 × 10¹³ = 9.83 m/s². Weight = 70 × 9.83 ≈ 688 N (taking m_g = 70 kg). With m_g/m_i = 0.999 the acceleration would be 0.999 × 9.83 = 9.82 m/s² — a 0.01 m/s² deficit, grossly excluded by experiment.

## Essay prompts

1. "The equality of inertial and gravitational mass is the most precisely verified coincidence in physics, and Newtonian theory cannot explain it." Discuss what would break, observationally and conceptually, if m_g/m_i depended on composition at the level of one part in a million.
2. Compare gravity with electromagnetism as interactions: charge, mass, universality, shielding. Why does the universality of free fall suggest gravity might not be a force in the same sense at all?
