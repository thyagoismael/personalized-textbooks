# Topic 1 — Symmetry: When the Laws Do Not Change

A ball rolls across a level table. Move the whole experiment two metres to the left and repeat it with the same initial velocity: the motion is the same, shifted. Rotate the table, the ball, and every measuring instrument together by thirty degrees: again the motion is the same, rotated. Wait until tomorrow and repeat: the same again, provided nothing else has changed. These are not three separate facts about balls. They are statements about the laws themselves — that the laws contain no preferred place, no preferred direction, and no preferred moment. A **symmetry** of a physical theory is a transformation of a system, or of its description, that leaves the laws, and therefore the set of possible motions, unchanged.

This idea sounds abstract, but it is the most productive single idea in modern physics. Symmetries dictate conservation laws, restrict the form of every force law, classify the particles that can exist, and explain why some quantities can never be created or destroyed. This sprint gathers threads from mechanics, electromagnetism, relativity, quantum theory, and particle physics and shows that they are woven from a small number of ideas: symmetry, conservation, fields, and stationary action.

## Symmetries of a system and symmetries of the laws

Two different things are both called symmetry, and confusing them causes real errors. A particular object or state may be symmetric: a uniform sphere looks the same after any rotation about its centre; a crystal looks the same after shifts by one lattice spacing. Separately, the laws governing the object may be symmetric: the equations of mechanics are unchanged by rotations even when applied to a lopsided object that itself has no rotational symmetry at all.

The distinction matters because conservation laws come from symmetries of the laws (more precisely, of the action introduced in Topic 6), not from symmetries of a particular state. A planet in an elliptical orbit breaks rotational symmetry as a state — the ellipse points somewhere — yet angular momentum is conserved because the gravitational law is rotationally symmetric. Conversely, a state can be more symmetric than the dynamics that produced it, and a symmetric law routinely produces asymmetric states. That gap is the seed of symmetry breaking, treated in Topic 7.

Transforming a system and transforming its coordinate description are related operations; physics must be indifferent to coordinate labels, an indifference that general relativity elevates to a principle.

## Discrete and continuous symmetries

Symmetries come in two broad kinds. **Discrete symmetries** involve a finite jump: reflecting space in a mirror (parity, P), reversing the direction of time (T), replacing every particle by its antiparticle (charge conjugation, C), or exchanging two identical particles. **Continuous symmetries** involve a parameter that can vary smoothly: shifting by any distance, rotating by any angle, advancing time by any amount, or multiplying a quantum wave function by a phase factor e raised to i times any angle.

The distinction is not cosmetic. Noether's theorem (Topic 2) applies to continuous symmetries and produces a conserved quantity for each independent continuous parameter. Discrete symmetries produce selection rules instead: quantities that are either even or odd, processes that are allowed or forbidden, but no continuously conserved charge. Parity conservation, for example, forbids certain nuclear transitions; it does not define a "parity fluid" that flows from place to place.

Continuous symmetries are described by groups. Translations in three directions form a group with three parameters; rotations form the group SO(3) with three parameters (for example, three Euler angles); the phase rotations of a complex number form U(1) with one parameter. Counting parameters is counting conservation laws: three translation parameters will give three components of momentum, three rotation parameters three components of angular momentum, one time-translation parameter one energy. The arithmetic of groups becomes the bookkeeping of physics.

## Invariants: quantities the transformation cannot touch

Every symmetry leaves some quantities unchanged, called invariants, and these are often the physically meaningful ones. Under rotations, lengths and angles between vectors are invariant, while components change. Under Galilean boosts — changing to a frame moving at constant velocity — time intervals and lengths are invariant, but velocities and kinetic energies are not. Under Lorentz transformations, the spacetime interval is invariant:

$$ (cΔt)² − (Δx)² − (Δy)² − (Δz)² = (cΔτ)² $$

where Δτ is the proper time between two events along a straight worldline. If cΔt = 5 units of length and Δx = 3 of the same units, with no displacement in y or z, then cΔτ = 4 units: the familiar 3-4-5 triangle with a minus sign. Energy and momentum separately depend on the frame, but the combination E² − (pc)² is invariant and equals (mc²)². For an electron with pc = 0.300 MeV and rest energy mc² = 0.511 MeV, the total energy is the square root of 0.300² + 0.511² MeV, which is 0.593 MeV, in whatever frame those momentum values were measured; another frame gives different E and p but the same invariant.

Invariants discipline theory-building: a law depending on a quantity that changes under a symmetry must combine it with others so the dependence cancels. Scalars, vectors, tensors, and spinors are precisely objects with specified transformation behaviour.

## Approximate and broken symmetries

Not every symmetry is exact, and the failures are as informative as the successes. The laws of mechanics are translationally symmetric, but a laboratory near the surface of a planet is not: gravity picks out a vertical direction and a height, so vertical momentum of a falling ball is not conserved, while horizontal momentum nearly is. The symmetry is broken by the environment, not by the fundamental law; include the planet in the system and total momentum conservation returns.

Some symmetries are broken by the fundamental laws themselves. Parity is violated by the weak interaction: certain decays prefer left-handed over right-handed configurations, an experimental fact established in 1957. Charge conjugation is also violated by the weak interaction, while the combined operation CPT — charge conjugation, parity, and time reversal together — is preserved in every local relativistic quantum field theory, a result known as the CPT theorem. Isospin, an approximate symmetry exchanging protons and neutrons, holds only insofar as their mass and charge differences can be ignored. Approximate symmetries still organise spectra and predict which effects must be small; the right question is how badly a symmetry is broken, by what mechanism, and with what consequences.

> **Misconception:** A symmetric law must produce symmetric outcomes. It need not. A pencil balanced exactly on its tip obeys rotationally symmetric laws, yet it falls in one particular direction. The law forbids preferring a direction in advance; it does not forbid a particular history from having a direction. Confusing symmetry of laws with symmetry of states also leads to the false expectation that a rotationally symmetric force should make every orbit circular. Elliptical orbits violate no symmetry; the ellipse's orientation is a property of the initial conditions, and the conserved angular momentum is exactly what the symmetry guarantees.

## Worked examples

**Example 1 — Counting conservation laws.** A free particle in empty space is governed by laws symmetric under three translations, three rotations, one time translation, and (in relativity) three boosts. Noether's theorem therefore promises 3 + 3 + 1 + 3 = 10 conserved quantities. They are the three components of momentum, the three of angular momentum, the energy, and three boost charges related to the uniform motion of the centre of mass. Ten is also the number of parameters of the Poincaré group, the full symmetry group of flat spacetime. The match is not a coincidence; it is the theorem at work.

**Example 2 — An invariant at work.** A particle has energy E = 5.00 MeV and momentum pc = 4.00 MeV in one frame. Its rest energy is the square root of E² − (pc)² = the square root of 25.0 − 16.0 = 3.00 MeV. In a second frame the same particle might have E = 3.75 MeV; then (pc)² = E² − (mc²)² = 14.06 − 9.00 = 5.06, so pc = 2.25 MeV. Energy and momentum both changed; the invariant did not. Any theory of this particle must respect that constraint in every frame.

**Example 3 — Discrete symmetry as a selection rule.** A nucleus in a state of definite parity decays by emitting a photon. Parity conservation requires the product of the parities of the final nucleus and the emitted radiation field to equal the initial parity. If the initial parity is even and the final nuclear parity is odd, the radiation must carry odd parity, which restricts the allowed multipole types. No continuous quantity is conserved here; instead, whole classes of decay are forbidden. That is the characteristic fingerprint of a discrete symmetry.

## Exercises

1. List the continuous symmetries of the laws governing an isolated two-body gravitational system, and state how many conserved quantities Noether's theorem predicts from translations, rotations, and time translation alone.
2. A particle has E = 13.0 MeV and pc = 12.0 MeV. Find its rest energy. If in another frame pc = 0, what is E there?
3. Two events are separated by cΔt = 10 units and Δx = 6 units. Compute cΔτ. Repeat for cΔt = 6 and Δx = 10, and comment on the sign.
4. Classify each as discrete or continuous: (a) reflection in a mirror; (b) rotation by an arbitrary angle; (c) exchange of two identical bosons; (d) multiplication of a wave function by e raised to iθ for arbitrary real θ.
5. A pendulum swings in a laboratory. Which components of its momentum are approximately conserved, which are not, and what breaks the symmetry in each case?
6. A proposed force law depends on the absolute position of a particle, F = −k(x − x₀) with fixed x₀, in otherwise empty space. Which symmetry does it break, and what physical object could restore the symmetry if included in the system?

### Solutions

1. Three translations, three rotations, one time translation (and three boosts in relativity). From the seven listed: 3 + 3 + 1 = 7 conserved quantities — momentum (3), angular momentum (3), energy (1).
2. Rest energy = square root of 169 − 144 = square root of 25 = 5.0 MeV. At rest, E equals the rest energy, 5.0 MeV.
3. cΔτ = square root of 100 − 36 = 8 units. For cΔt = 6, Δx = 10: (cΔτ)² = 36 − 100 = −64, so the separation is spacelike; no signal travelling at or below c can connect the events, and their time order depends on the frame.
4. (a) Discrete. (b) Continuous. (c) Discrete. (d) Continuous — this is the U(1) phase symmetry behind charge conservation.
5. Horizontal momentum is approximately conserved because the laboratory environment is nearly uniform horizontally. Vertical momentum is not: gravity and the support forces pick out the vertical and vary with height. Including the planet and support in the system restores total momentum conservation.
6. It breaks translational symmetry: the law cares where x₀ is. Including a physical anchor at x₀ — a wall, a spring support, a mass distribution producing the force — as part of the system restores the symmetry of the total laws; only the subsystem sees a preferred point.

## Essay prompts

1. "Symmetry of the laws" and "symmetry of a state" are different claims with different consequences. Explain both, give one example of each, and show how confusing them leads to a wrong prediction.
2. Discrete symmetries give selection rules while continuous symmetries give conserved quantities. Explain why this difference is expected, using parity and rotation as your examples.
