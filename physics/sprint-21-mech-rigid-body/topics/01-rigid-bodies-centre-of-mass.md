# 1. Rigid bodies and centre-of-mass motion

Throw a hammer so it tumbles end over end. The head and handle trace complicated curves, yet one point inside it follows a clean parabola, exactly as if all the mass were concentrated there and gravity acted only on that point. That point is the centre of mass. This sprint is about bodies like the hammer: extended, rotating in three dimensions, where one moment of inertia and one fixed axis are no longer enough. The first step is separating the motion into two manageable parts: where the centre of mass goes, and how the body turns around it.

## 1.1 What "rigid" means, and the six degrees of freedom

A **rigid body** is an idealised object in which the distance between every pair of its material points stays constant. Real steel flexes, real tyres deform, but when the deformation is small compared with the motion you care about, the rigid model predicts positions, forces, and energies well. When it does not — a crashing car, a vibrating shaft near resonance — you need elasticity, which is a later subject. Knowing which model you are in is half of engineering judgement.

A free rigid body in space has **six degrees of freedom**: three coordinates for the position of one reference point, and three angles for its orientation. The three orientation angles are often chosen as Euler angles (precession, nutation, spin), met properly in Topic 7. Six numbers, plus their rates of change, describe the entire motion of a body with effectively infinitely many atoms. That compression is the power of the rigid model. Constraints remove degrees of freedom: a door on hinges has one, a rolling ball on a floor has fewer than six, a body with one point fixed has three (pure rotation).

Any displacement of a rigid body can be described as a translation of a chosen point plus a rotation about that point. This is not an approximation; it is geometry. Choose the centre of mass as the reference point and the two parts decouple in a way no other point allows, as Sections 1.3 and 1.4 show.

## 1.2 Centre of mass: definition and calculation

For point masses, the centre of mass (CM) position is the mass-weighted average

R = (Σ mᵢ rᵢ) / M,   M = Σ mᵢ.

For a continuous body the sum becomes an integral, R = (1/M) ∫ r dm. The CM need not be inside the material: a ring's CM is in the empty middle, a boomerang's can be outside the wood entirely. It is a bookkeeping point, not a special atom.

Worked check. A 2.0 kg mass sits at x = 0 and a 3.0 kg mass at x = 0.50 m on a light rod. R = (2.0 × 0 + 3.0 × 0.50)/5.0 = 0.30 m from the 2.0 kg mass, closer to the heavier one, as it must be. Limiting check: if the 3.0 kg mass were infinitely heavy, R would approach 0.50 m. If the masses were equal, R would be the midpoint 0.25 m. Both limits behave.

For composite bodies, replace each part by a point mass at its own CM and average those. A machine base, a loaded truck, a human body in biomechanics: all are handled by splitting into pieces whose centres are known and weighting by mass. Symmetry shortcuts help: for a uniform body, the CM lies on every symmetry plane, so a uniform disc, sphere, or rectangular block has its CM at its geometric centre. Remove a hole and you can treat it as negative mass at the hole's centre — a trick that returns in Topic 2 for inertia.

> **Misconception:** "The centre of mass is where gravity acts, so it is the same as the centre of gravity, always." In a uniform gravitational field the two coincide, and near Earth's surface the distinction is negligible for workshop-sized objects. In a field that varies across the body — a long tethered satellite, a tall structure in precision work — they differ, and gravity can exert a net torque about the CM. That gravity-gradient torque is real and is used to stabilise some satellites passively. For this sprint, g is uniform unless stated otherwise.

## 1.3 The CM moves like a particle

Differentiate the CM definition twice. Internal forces occur in equal and opposite pairs (Newton's third law), so they cancel in the total. Only external forces survive:

M A = F_ext,   where A = d²R/dt².

This is exact, whatever the body is doing internally: tumbling, vibrating, exploding. The hammer's CM follows a parabola because the only external force (ignoring air) is gravity, M g downward, so A = g downward. A shell that explodes mid-flight: the fragments scatter, but their CM continues on the original parabola until fragments hit the ground and new external forces appear. If F_ext = 0, the CM moves at constant velocity, however violently the parts move among themselves.

Worked check. Two skaters, 60 kg and 80 kg, push apart on frictionless ice, starting at rest. The CM stays fixed. If the 60 kg skater moves off at 2.0 m/s, momentum conservation (the same statement as M A = 0) gives the 80 kg skater 60 × 2.0/80 = 1.5 m/s the opposite way. Neither skater's motion is simple to predict alone without the other; the CM statement ties them together for free.

The practical consequence: translation problems and rotation problems can be attacked separately. First find how the CM accelerates from external forces. Then find how the body rotates about the CM (or about a fixed point) from external torques. Topic 8's rolling problems are exactly this split, done systematically.

## 1.4 Rotation about the CM, and König's theorem

Write each particle's position as rᵢ = R + rᵢ′, where rᵢ′ is measured from the CM. By definition Σ mᵢ rᵢ′ = 0. Velocities split the same way: vᵢ = V + vᵢ′, and for rigid rotation vᵢ′ = ω × rᵢ′, with ω the angular velocity vector. The kinetic energy then splits with no cross term, because Σ mᵢ vᵢ′ = 0:

K = (1/2) M V² + (1/2) Σ mᵢ |ω × rᵢ′|².

This is **König's theorem**: translational energy of the CM plus rotational energy about the CM. The second term is what Topics 2–4 turn into (1/2) ω · L. Angular momentum splits similarly: total L about a fixed origin equals R × (M V) plus L about the CM. And the torque law about the CM keeps its simple form, τ_CM = dL_CM/dt, even though the CM may be accelerating. That is a special privilege of the CM (and of fixed points); about an arbitrary accelerating point, extra terms appear. When in doubt, write equations about the CM or a fixed point.

Worked check. A solid sphere, M = 2.0 kg, R = 0.10 m, rolls without slipping at V = 3.0 m/s. I_CM = (2/5) M R² = 0.0080 kg·m². ω = V/R = 30 rad/s. K_trans = 0.5 × 2.0 × 9.0 = 9.0 J. K_rot = 0.5 × 0.0080 × 900 = 3.6 J. Total 12.6 J. The rotational share is 2/7 of the total — the same fraction that decides rolling races in Topic 8.

## Exercises — calculation

1. Masses 1.0, 2.0, and 3.0 kg sit at x = 0, 0.40, and 1.0 m. Find the CM.
2. A uniform rod of length 1.2 m has a 0.40 m piece cut off one end. Where is the CM of the remaining piece, measured from the cut?
3. A 5.0 kg body has external forces totalling (10, −20, 0) N. Find the CM acceleration.
4. A shell explodes at the top of its trajectory into equal halves. One half falls vertically. Describe the other half's motion, quantitatively if the shell's speed at the top was 40 m/s.
5. A disc M = 4.0 kg, R = 0.25 m rolls without slipping at V = 2.0 m/s. Find K_trans, K_rot, and the total.
6. Two masses 3.0 kg at (0, 0) and 1.0 kg at (0.80, 0.60) m. Find the CM coordinates.
7. A person of 70 kg walks 3.0 m along a 200 kg boat of length 6.0 m, initially at rest, no water resistance. How far does the boat move?
8. A rigid body has CM velocity (2.0, 0, 0) m/s and ω = (0, 0, 5.0) rad/s. A point sits at r′ = (0.30, 0.40, 0) m from the CM. Find that point's velocity.

## Exercises — essay

1. Explain why internal forces, however violent, cannot move the CM. Where exactly does Newton's third law enter, and what would break if it failed?
2. A thrown wrench tumbles but its CM follows a parabola. Explain to a shopkeeper why, and say what air resistance changes.
3. König's theorem has no cross term between translation and rotation. Explain why the CM is the point that makes the cross term vanish, and what goes wrong with a different reference point.

## Solutions

1. R = (0 + 0.80 + 3.0)/6.0 = 0.633 m.
2. Remaining length 0.80 m, uniform, CM at its midpoint: 0.40 m from the cut (0.80 m from the original far end).
3. A = F/M = (2.0, −4.0, 0) m/s².
4. CM continues at 40 m/s horizontally. Equal halves: (0 + v₂)/2 = 40, so the other half moves at 80 m/s horizontally, then falls under gravity.
5. I = (1/2)(4.0)(0.0625) = 0.125 kg·m², ω = 8.0 rad/s. K_trans = 8.0 J, K_rot = 0.5 × 0.125 × 64 = 4.0 J, total 12 J.
6. R = ((0 + 0.80)/4.0, (0 + 0.60)/4.0) = (0.20, 0.15) m.
7. CM fixed. Person moves 3.0 m relative to boat; boat moves x opposite: 70(3.0 − x) = 200x gives x = 210/270 ≈ 0.78 m.
8. ω × r′ = (0,0,5) × (0.30,0.40,0) = (−2.0, 1.5, 0). Add V: (0, 1.5, 0) m/s. That point momentarily moves purely sideways.

## Summary

A rigid body keeps all internal distances fixed and has six degrees of freedom. Its CM, the mass-weighted average position, obeys M A = F_ext exactly, and kinetic energy and angular momentum split cleanly into CM translation plus rotation about the CM (König's theorem). Equations about the CM or a fixed point keep their simple forms.

**What you can now do:** locate CMs of composite bodies, predict CM motion regardless of internal violence, and split energy and angular momentum into translational and rotational parts.

**Forward:** Topic 2 builds the inertia tensor, which describes rotation about the CM in full three-dimensional generality. This split underlies mech-rigid-body problem solving throughout the sprint.
