# Topic 3 — The Elevator Thought Experiment

In 1907, two years after special relativity, Einstein asked what gravity really is, and answered with a box. Imagine a sealed cabin — the famous elevator — with an observer inside who cannot see out. Two situations are compared. In the first, the cabin rests on Earth, and everything inside behaves as we expect under gravity: dropped objects fall to the floor at 9.8 m/s², a person stands with weight on their feet, a pendulum swings. In the second, the cabin floats in deep space, far from any mass, but a rocket accelerates it "upward" at exactly 9.8 m/s². Dropped objects now rush toward the floor because the floor rushes up to meet them; the observer is pressed against the floor; the pendulum swings. Einstein's claim: no experiment performed inside the cabin can distinguish the two situations. Gravity and acceleration are locally equivalent. That single sentence, taken seriously, generates most of this sprint.

## Why the equivalence holds for falling objects

The cabin experiment works because of Topic 1. In the accelerating cabin, a released object keeps its inertial motion while the cabin accelerates up; relative to the cabin, every object — hammer, feather, photon of a given direction aside — accelerates downward at exactly the cabin's acceleration, independent of composition. In the cabin on Earth, objects fall at g independent of composition because m_g = m_i. If some material fell faster on Earth, the observer could drop it beside another material, see the difference, and know they were in a gravitational field rather than a rocket. The universality of free fall is precisely what makes the two cabins indistinguishable by mechanical experiments. Conversely, if the cabins are truly indistinguishable, universality must hold. The two statements are the same fact wearing different clothes.

Einstein extended the claim beyond mechanics: **all** local physics — electromagnetism, optics, atomic clocks, biology — behaves identically in a uniform gravitational field and in a uniformly accelerating cabin. This stronger statement is the Einstein equivalence principle, dissected in Topic 7. Its power is that we can compute gravitational effects by computing acceleration effects, which special relativity already understands, and vice versa.

## The falling cabin: gravity switched off

Run the experiment in reverse. Let the cabin fall freely toward Earth, cable cut. Inside, released objects float beside the observer; the observer feels no weight; a pendulum does not swing. Locally, this is indistinguishable from floating in deep space far from all masses. Einstein called this "the happiest thought of my life": a person falling freely does not feel their own weight. Gravity, locally, can be transformed away by choosing a freely falling frame — something no true force allows. You cannot transform away an electric field by accelerating, because the required acceleration qE/m depends on the charge-to-mass ratio of each object; different objects would need different frames. Gravity's universality means one falling frame works for everything at once. A field that can be removed by a change of frame is, in the geometric view, not a force but a feature of the coordinate system — like the centrifugal "force" in a rotating frame, except that gravity's version cannot be removed everywhere at once, only locally. The residue that cannot be removed is tidal effect, the subject of Topic 4.

## "Locally": the fine print that saves the principle

The equivalence is exact only for a sufficiently small cabin over a sufficiently short time. Earth's field is not uniform: it points toward Earth's centre and weakens with height. In a large cabin, two dropped objects side by side fall along slightly converging lines, drifting toward each other; an object dropped near the ceiling falls very slightly slower than one near the floor. In the accelerating rocket, dropped objects keep their separation exactly. A patient observer with precise instruments in a big cabin can tell the difference. These **tidal** differences measure the genuine, non-removable part of gravity — in general relativity, spacetime curvature.

Quantify it: the vertical gradient of g is dg/dr = −2g/R ≈ −2 × 9.8/6.37 × 10⁶ ≈ −3.1 × 10⁻⁶ s⁻², i.e. g decreases by about 3.1 × 10⁻⁶ m/s² per metre of height. Across a 3 m cabin the difference is about 10⁻⁵ m/s², one part in a million of g. Across a human body, about 5 × 10⁻⁶ m/s². These are utterly negligible for daily life but measurable with modern gravimeters, and they define what "local" means: small enough that tidal accelerations are below your measurement precision.

## What the elevator predicts

Treating the equivalence as exact locally lets us derive real gravitational physics from kinematics:

- **Light bends in a gravitational field.** In the accelerating cabin, a light beam crossing horizontally appears to curve downward, because the cabin accelerates up while the light travels straight. By equivalence, light crossing a gravitational field must also bend. Topic 5 develops this.
- **Clocks run slow deeper in a gravitational field.** In the accelerating cabin, signals from floor to ceiling are Doppler-shifted because the ceiling moves away faster by the time the light arrives. By equivalence, light climbing out of a gravitational field loses frequency — gravitational redshift — and clocks at lower altitude tick slower. Topics 5 and 6.
- **Free fall is inertial motion.** The falling cabin is an inertial frame, so its occupants follow the natural paths of spacetime. Topic 8 builds geometry from this.

Each prediction was made years before the full theory existed, from the elevator alone. That is the mark of a principle, not a model: it constrains any future theory of gravity to reproduce these effects.

> **Misconception:** The equivalence principle says gravity and acceleration are the same thing, full stop. It says they are indistinguishable **locally** — in a small enough region, for a short enough time, at a stated precision. Globally they differ: Earth's field has tides and points to a centre; the rocket's pseudo-field does not. Confusing the local statement with a global identity leads to paradoxes, such as expecting a rocket cabin to have an event horizon at its floor (it does have a horizon, but behind it, at distance c²/g — see the exercises).

## Worked examples

**Example 1 — Weight in the rocket.** A 70 kg observer stands in a cabin accelerating at 9.8 m/s² in deep space. The floor must push up with F = m_i a = 70 × 9.8 = 686 N to accelerate the observer with the cabin. A bathroom scale reads this normal force: 686 N, exactly the reading on Earth, where the floor pushes up against gravity with the same force. Weight, as felt and as measured by scales, is the normal force, not gravity itself — which is why the falling observer, with gravity fully present but no floor pushing, feels weightless.

**Example 2 — Light across the cabin.** A light beam crosses a 3.0 m wide cabin horizontally. Crossing time t = 3.0/3.00 × 10⁸ = 1.0 × 10⁻⁸ s. In that time the accelerating cabin (a = 9.8 m/s²) moves up by (1/2) a t² = 0.5 × 9.8 × 10⁻¹⁶ = 4.9 × 10⁻¹⁶ m relative to the light's straight path, so the beam appears to sag by that amount — utterly unmeasurable in one cabin, but the same physics accumulated over the Sun's enormous field gives the famous 1.75 arcsecond deflection of starlight (Topic 8). The apparent angle in the cabin is roughly aL/c² = 9.8 × 3.0/9.0 × 10¹⁶ ≈ 3.3 × 10⁻¹⁶ rad.

**Example 3 — Tidal limit on cabin size.** How tall can a cabin be before tidal acceleration across it reaches 10⁻⁹ m/s², the sensitivity of a good gravimeter? Δg ≈ (2g/R) h, so h = Δg R/(2g) = 10⁻⁹ × 6.37 × 10⁶/19.6 ≈ 3.3 × 10⁻⁴ m — a third of a millimetre. At modern precision, "local" is small. At human sensory precision (we notice perhaps 0.01 m/s² changes), h could be kilometres. Locality is precision-relative.

## Exercises

1. A cabin accelerates at 4.9 m/s² in deep space. An observer drops a ball from 2.0 m. How long until it hits the floor, and what would a scale under a 60 kg observer read? On which planet's surface would the same readings occur (Mars g = 3.7 m/s², Moon 1.62 m/s² — or neither)?
2. In the accelerating cabin, a pendulum of length 1.0 m swings with what period? Compare with Earth. What happens to the period in the freely falling cabin, and why is "infinite period" the right description?
3. Two balls are dropped simultaneously 10 m apart horizontally in a large cabin on Earth. Estimate their relative acceleration toward each other. (Hint: each falls toward Earth's centre; the angle between their verticals is 10/R.)
4. A rocket cabin accelerates at g forever. Signals from behind can never catch it if emitted from farther than c²/g behind. Compute c²/g in metres and light-years. What does equivalence suggest about signals climbing out of a gravitational field?
5. An observer in a sealed cabin notices that dropped objects drift slowly toward one wall. Give two explanations consistent with the equivalence principle, and an experiment (using a second dropped object) that distinguishes a tidal field from uniform acceleration.
6. Why can an electric field not be "transformed away" for all objects at once by choosing an accelerating frame, while gravity can (locally)? Use charge-to-mass ratios in your answer.

### Solutions

1. t = √(2 × 2.0/4.9) = 0.90 s. Scale reads m a = 60 × 4.9 = 294 N. Neither Mars nor Moon matches 4.9 m/s²; the readings mimic a hypothetical planet with g = 4.9 m/s².
2. T = 2π√(L/a) = 2π√(1.0/9.8) = 2.01 s, same as Earth. In free fall there is no restoring acceleration relative to the cabin: the bob stays wherever placed, period infinite — the pendulum clock stops, not because time stops but because its mechanism needs an effective gravity.
3. Each ball's acceleration tilts toward the other by angle θ/2 where θ = 10/6.37 × 10⁶ = 1.57 × 10⁻⁶ rad. Horizontal component each ≈ gθ/2, so relative acceleration ≈ gθ = 9.8 × 1.57 × 10⁻⁶ ≈ 1.5 × 10⁻⁵ m/s² toward each other. In the rocket cabin the relative acceleration is zero: this is a tidal measurement.
4. c²/g = 9.0 × 10¹⁶/9.8 = 9.2 × 10¹⁵ m ≈ 0.97 light-years. By equivalence, light climbing out of a sufficiently deep gravitational potential is correspondingly delayed and redshifted; at the extreme, a horizon forms where escape becomes impossible — the black hole limit of Topic 6.
5. Either the cabin accelerates sideways (objects drift opposite the acceleration) or it sits in a gravitational field with a sideways component / tidal gradient. Drop two objects separated vertically: in uniform acceleration they maintain separation; in a real gravitational field the higher one falls slightly slower and horizontally separated pairs converge — tidal signatures no uniform acceleration mimics.
6. To cancel an electric field E for a particle of charge q and mass m, the frame must accelerate at a = qE/m, which differs for electrons, protons, and neutral objects; no single frame works for all. For gravity, a = (m_g/m_i)g is universal, so one freely falling frame cancels gravity for every object simultaneously — the operational meaning of m_g = m_i.

## Essay prompts

1. "The happiest thought of my life": explain why the falling cabin, rather than the accelerating one, was the revolutionary insight, and what it suggests about the nature of gravity as a force.
2. The equivalence principle is exact only locally, and "local" shrinks as instruments improve. Does this make the principle an approximation that better instruments will refute, or a precise statement about a limit? Defend your answer with the tidal numbers.
