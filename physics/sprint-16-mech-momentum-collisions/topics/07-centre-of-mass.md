# 7. Centre of Mass

Watch a firework shell burst high over a festival: fragments streak outward in every direction, yet the cloud as a whole keeps following the smooth parabola the shell was on, until air resistance spoils it. Watch a thrown wrench spin: its ends wobble wildly, but one point inside it follows a clean parabola. That point is the **centre of mass**. It is the mass-weighted average position of a system, and it moves as if all the mass were concentrated there and all external forces acted there. Internal explosions, collisions, and contortions cannot deflect it. This is the deepest simplification in mechanics of systems.

## Definition

For particles with masses mᵢ at positions **r**ᵢ, total mass M = Σmᵢ, the centre of mass position is

**R**_cm = (Σ mᵢ**r**ᵢ) / M.

Component-wise: X_cm = (Σ mᵢxᵢ)/M, similarly Y, Z. For a continuous body, sums become integrals: **R**_cm = (1/M)∫**r** dm. Symmetry shortcuts: a uniform rod's centre is its midpoint; a uniform disk's is its geometric centre; a uniform triangular plate's is the average of vertices. For composite bodies, treat each part as a point mass at its own centre — the standard engineering method for finding balance points of assemblies.

Differentiate with respect to time: **V**_cm = (Σ mᵢ**v**ᵢ)/M = **P**/M. Total momentum is M**V**_cm, exactly as if one particle of mass M moved with the centre. Differentiate again: M**A**_cm = Σ**F**_external, because internal forces cancel in pairs. So:

**F**_external,net = M**A**_cm.

The centre of mass obeys Newton's second law with total mass and external forces only. If external net force is zero, **V**_cm is constant — momentum conservation restated. Under gravity alone, **A**_cm = **g**: the firework cloud's centre follows the shell's parabola regardless of the explosion, and the wrench's centre follows a parabola while it tumbles.

## Kinetic energy split

Total kinetic energy separates into centre-of-mass motion plus motion relative to the centre:

K_total = (1/2)M V_cm² + K_relative.

The first term is locked in when external impulse is negligible; internal forces cannot change it. The second term is what collisions dissipate or explosions increase. Perfectly inelastic collision: K_relative after = 0, maximum loss, as Topic 5 claimed. Elastic collision: K_relative unchanged, and in the centre-of-mass frame velocities simply reverse (1D) or rotate (2D). Viewing collisions from the centre-of-mass frame — subtract **V**_cm from every velocity — turns messy lab-frame numbers into symmetric ones. Physicists do this reflexively; now you can too.

## Worked example 1: finding a balance point

A 2.0 kg mass sits at x = 0, a 3.0 kg mass at x = 1.0 m, a 5.0 kg mass at x = 2.0 m, all on a light rod. X_cm = (2×0 + 3×1 + 5×2)/10 = 13/10 = 1.3 m. Check: closer to the heavy end, between middle and heavy mass, plausible. Support the rod at 1.3 m and it balances, because gravitational torques about that point cancel — centre of mass and centre of gravity coincide in uniform gravity. Units: kg·m/kg = m. Limiting case: if the 5 kg mass were 500 kg, X_cm would approach 2.0 m. The formula behaves.

## Worked example 2: explosion and the unmoved centre

A 6.0 kg shell moves at 30 m/s horizontally and explodes into 2.0 kg at 60 m/s forward and 4.0 kg at unknown v. Momentum: 180 = 120 + 4v, v = 15 m/s. Centre-of-mass velocity before: 30 m/s. After: (2×60 + 4×15)/6 = 180/6 = 30 m/s. Unchanged, as required. In the centre frame, fragments move at +30 and −15 m/s: momenta +60 and −60, equal and opposite. Every two-body explosion or collision looks like that from the centre. Energy: lab frame before (1/2)(6)(900) = 2700 J; after (1/2)(2)(3600) + (1/2)(4)(225) = 3600 + 450 = 4050 J. Centre term (1/2)(6)(900) = 2700 J throughout; relative energy rose from 0 to 1350 J, supplied by explosive. The split makes the audit transparent.

> **Misconception:** "The centre of mass is a physical point inside the material where mass is concentrated," and "internal forces can move the centre of mass if they are strong enough." Both wrong. A ring's centre of mass is in the empty hole; a boomerang's may lie outside the wood. It is a weighted average, not a lump. And no internal force, however violent — explosion, collision, a person jumping inside a sealed box — can accelerate the centre of mass. Only external forces can. A person in a boat walking toward shore moves the boat backward so the combined centre stays put (ignoring water drag); that is why stepping off a small boat is treacherous.

## Human and vehicle applications

Your own centre of mass, standing, is near the navel, roughly 55% of height. High jumpers arch so their centre of mass passes under the bar while their body passes over it — legal exploitation of the definition. A loaded truck's centre height decides rollover threshold: lateral acceleration tips it when the line of effective gravity falls outside the wheelbase. Engineers compute composite centres for aircraft (weight and balance, where exceeding limits is dangerous), cranes, and ships. The formula is elementary; the discipline is accounting for every part and every load case.

## Exercises

1. Masses 1.0 kg at x = 0, 1.0 kg at x = 2.0 m, 2.0 kg at x = 3.0 m. Find X_cm.
2. A uniform rod 2.0 m long, mass 3.0 kg, has a 1.0 kg point mass attached at one end. Find centre of mass measured from the rod's centre.
3. Two carts, 2.0 kg at 6.0 m/s east and 4.0 kg at rest, collide and stick. Find V_cm before and after, and final velocity. Compare Topic 5.
4. A 70 kg person stands at one end of a 5.0 m, 30 kg boat at rest on still water, then walks to the other end. How far does the boat move relative to water? (Neglect drag; centre of mass of system stays fixed.)
5. A shell explodes at the top of its trajectory into two equal fragments, one falling straight down. Describe the other's motion and the centre's path.
6. Particles: 2.0 kg at (0, 0), 2.0 kg at (4.0, 0), 4.0 kg at (0, 3.0), metres. Find centre of mass coordinates.
7. A 3.0 kg cart at 8.0 m/s and 1.0 kg cart at −4.0 m/s collide elastically. Use centre frame: find V_cm, velocities in centre frame, reverse them, transform back. Verify energy.
8. A system of two masses has M = 10 kg, V_cm = 3.0 m/s, total kinetic energy 100 J. How much kinetic energy is relative motion? What is the minimum possible total kinetic energy for this momentum?

## Solutions

1. X_cm = (0 + 2 + 6)/4.0 = 2.0 m.
2. Rod centre at 0, attached mass at +1.0 m: X_cm = (3×0 + 1×1.0)/4.0 = 0.25 m toward the attached mass.
3. V_cm = 12/6.0 = 2.0 m/s before; after sticking both move at 2.0 m/s, so V_cm = 2.0 m/s. Identical, as conservation requires.
4. System centre fixed. Person moves 5.0 m relative to boat; let boat move distance d opposite. Person's displacement relative to water is 5.0 − d. Centre fixed: 70(5.0 − d) = 30d, 350 = 100d, d = 3.5 m. The boat slides back 3.5 m; person advances only 1.5 m relative to water. Small boats punish walking.
5. At apex, shell velocity horizontal. One fragment falling straight down has zero horizontal velocity, so the other must carry all horizontal momentum: with equal masses it moves horizontally at twice the shell's apex speed (plus whatever vertical component balances the first fragment's downward momentum — equal and opposite vertical momenta). Centre continues on the original parabola.
6. X_cm = (0 + 8 + 0)/8.0 = 1.0 m. Y_cm = (0 + 0 + 12)/8.0 = 1.5 m.
7. P = 24 − 4 = 20; M = 4.0; V_cm = 5.0 m/s. Centre-frame velocities: 8 − 5 = +3.0; −4 − 5 = −9.0. Elastic: reverse: −3.0 and +9.0. Back to lab: −3 + 5 = 2.0 m/s; 9 + 5 = 14 m/s. Check momentum: 3×2 + 1×14 = 20. Energy before: 96 + 8 = 104 J; after: 6 + 98 = 104 J.
8. Centre term: (1/2)(10)(9) = 45 J. Relative: 100 − 45 = 55 J. Minimum total, when relative motion is zero (stuck together), is 45 J. Internal collisions can remove at most the 55 J.

## Essay prompts

1. Explain why a firework's fragments' centre follows the original trajectory, and what eventually breaks this in reality. What external forces did you neglect?
2. A high jumper's centre of mass can pass below the bar. Explain how, and why this does not violate any conservation law. Where is the centre during the arch?
3. Why is the centre-of-mass frame the natural frame for collisions? Describe elastic and perfectly inelastic collisions as seen from that frame.

## Summary

Centre of mass **R**_cm = Σmᵢ**r**ᵢ/M moves under external forces alone: **F**_ext = M**A**_cm, with **P** = M**V**_cm. Kinetic energy splits into locked centre motion plus relative motion, the only part collisions can dissipate.

**What you can now do:** locate centres of mass, predict system motion through explosions and collisions, and solve elastic collisions via the centre frame.

**Forward:** Topic 8 lets mass itself change — rockets and jets — where centre-of-mass thinking must handle expelled mass. Rotation (mech-rotation) reuses centre of mass for rigid bodies.
