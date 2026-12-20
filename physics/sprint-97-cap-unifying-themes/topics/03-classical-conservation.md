# Topic 3 — The Classical Conservation Laws Revisited

Energy, momentum, and angular momentum are usually met as three separate rules, each with its own derivation and its own list of conditions. Seen through Noether's theorem they are one rule applied three times, to the three great spacetime symmetries: translation in time, translation in space, and rotation. This topic revisits each law from that vantage point, adds the fourth spacetime symmetry — boosts — whose conserved quantity is less famous but equally real, and examines what happens when the symmetries are only approximate, as they always are in practice.

## Momentum and the uniformity of space

Momentum conservation says that the total momentum of an isolated system does not change. The symmetry behind it is that space is uniform: the laws do not care where an experiment is performed. In Newtonian language, internal forces cancel in pairs by Newton's third law, so only external forces change total momentum. In Noether's language, the Lagrangian of an isolated system depends on relative positions only, so it is invariant under shifting every particle by the same vector, and total momentum is the charge.

The practical content is a bookkeeping discipline. In any collision, explosion, or decay, the vector sum of momenta before equals the vector sum after, provided external impulses during the event are negligible. This holds when the interaction is brief compared with the timescale on which external forces act, which is why momentum conservation is usable in a laboratory sitting in a gravitational field: during a millisecond collision, gravity's impulse is tiny.

Momentum conservation also explains recoil and rocketry. A rocket accelerates by expelling mass backward; the centre of mass of rocket plus exhaust continues unaccelerated if no external force acts. No symmetry is violated when a subsystem accelerates — the subsystem is not isolated, and the missing momentum is carried by what it expelled.

## Angular momentum and the isotropy of space

Angular momentum conservation rests on space having no preferred direction. For a particle,

$$ L = r × p $$

and for a system, the sum over particles. Central forces exert no torque about the centre, so a planet's angular momentum about its star is constant, giving Kepler's second law: equal areas in equal times, because the areal velocity is L/(2m).

Rotational symmetry also governs spinning bodies. A figure skater pulling in arms reduces the moment of inertia I, and since L = Iω is fixed, the angular speed ω rises. The kinetic energy (1/2)Iω² = L²/(2I) rises too, paid for by muscular work. Conservation of one quantity never implies conservation of another; each tracks its own symmetry, and the skater's manoeuvre preserves rotation symmetry while breaking the conditions for mechanical energy conservation by doing internal work.

In quantum mechanics angular momentum becomes discrete, with components quantised in units of ħ, but the conservation law survives intact because rotational symmetry survives. Selection rules for atomic transitions — which photon emissions are allowed — are angular momentum conservation applied to atoms plus radiation field. The field carries angular momentum too, a point Topic 5 develops: conservation laws apply to everything, including fields, and apparent violations usually mean a field was left out of the ledger.

## Energy and the uniformity of time

Energy conservation rests on the laws not changing with time. Its classical forms — kinetic, potential, thermal, chemical, radiant — are interconvertible currencies with a fixed total. The discovery that heat is a form of energy, with a definite exchange rate against mechanical work, unified mechanics and thermodynamics in the nineteenth century. Mass-energy equivalence, E = mc², extended the ledger further: rest mass is a form of energy, and in nuclear reactions the mass difference appears as kinetic and radiant energy. One gram of mass corresponds to about 9.0 × 10¹³ J, which is why tiny mass changes release large energies.

Energy differs from momentum in being a scalar and in having many forms, which makes it both more flexible and easier to misuse. The statement "energy is conserved" is empty unless the forms included are specified and measurable. Its power comes from the fact that each form can be measured independently, so the ledger can fail — and historically, when it appeared to fail in beta decay, the resolution was a new particle, not a revised ledger.

## Boosts and the motion of the centre of mass

The fourth spacetime symmetry is invariance under boosts: changing to a frame moving at constant velocity, or equivalently, the laws' indifference to the overall uniform velocity of an isolated system. Its Noether charge, in Newtonian mechanics, is essentially the statement that the centre of mass moves at constant velocity: the quantity Σ mᵢrᵢ − t Σ pᵢ is constant, which rearranges to uniform centre-of-mass motion. In relativity the boost charge mixes energy and momentum, and its conservation is tied to the centre of energy moving uniformly.

This law is easy to overlook because it is often used silently. In collision analysis one moves to the centre-of-mass frame precisely because that frame's uniform motion is guaranteed. The ten conserved quantities of Topic 1 — energy, three momenta, three angular momenta, three boost charges — are the complete Noether harvest of flat spacetime.

## When symmetries are approximate

Real systems sit in environments that break the symmetries weakly. A pendulum's energy decays through friction: time-translation symmetry of the pendulum alone is broken by coupling to air and support, and the missing energy becomes heat. A projectile's horizontal momentum is nearly conserved while its vertical momentum is not, because the environment is uniform horizontally and not vertically. The art is to identify which symmetry is broken, by how much, and over what timescale the conservation law remains a good approximation.

Scaling symmetry is a cautionary case: generic systems have no exact scaling symmetry because nature contains fixed scales (particle masses, ħ, c). Where scaling is exact it yields a conserved dilatation charge; where broken, the breaking is measurable, as in the running of coupling constants.

> **Misconception:** Conservation laws are approximate rules of thumb that fail whenever friction or other complications appear. The laws themselves, applied to the complete isolated system, have never been observed to fail. What fails is the application to a subsystem while ignoring what crosses its boundary. Friction does not destroy energy; it converts ordered kinetic energy into thermal energy of the surroundings. The correct response to an apparent violation is to enlarge the system or find the carrier, as with the neutrino — not to abandon the law.

## Worked examples

**Example 1 — Collision and centre of mass.** Two carts on a level track: mass 2.0 kg moving at 3.0 m/s, mass 1.0 kg moving at −3.0 m/s. Total momentum is 2.0 × 3.0 + 1.0 × (−3.0) = 3.0 kg m/s. Total mass is 3.0 kg, so the centre of mass moves at 1.0 m/s. If the carts stick together, the combined mass moves at exactly that 1.0 m/s. Kinetic energy falls from (1/2)(2.0)(9.0) + (1/2)(1.0)(9.0) = 13.5 J to (1/2)(3.0)(1.0) = 1.5 J; the missing 12 J becomes heat, sound, and deformation. Momentum conservation and kinetic-energy loss are compatible because the collision's internal forces break no spatial symmetry but do convert energy forms.

**Example 2 — Kepler's second law from angular momentum.** A planet of mass m has angular momentum L about its star. The areal velocity is L/(2m), constant. If at perihelion the distance is 0.50 units and the speed is 40 km/s (velocity perpendicular to the radius), then L/m = rv = 20 units of km/s. At aphelion, distance 1.50 units, the speed must satisfy rv = 20, giving v = 13 km/s. The planet moves three times slower at three times the distance, sweeping equal areas.

**Example 3 — Mass-energy bookkeeping.** A nuclear reaction converts 0.0010 g of mass into other energy forms. The energy released is mc² = (1.0 × 10⁻⁶ kg)(3.00 × 10⁸ m/s)² = 9.0 × 10¹⁰ J. For comparison, burning a kilogram of coal releases roughly 3 × 10⁷ J, about three thousand times less. The ledger balances only when rest mass is counted as energy.

## Exercises

1. A 0.20 kg ball moving at 5.0 m/s collides elastically head-on with a stationary 0.20 kg ball. Using momentum and kinetic-energy conservation, find both final velocities. Which symmetry underlies each conservation law?
2. A skater with moment of inertia 3.0 kg m² spins at 2.0 rad/s, then reduces the moment of inertia to 1.0 kg m². Find the new angular speed and the change in rotational kinetic energy. Where does the extra energy come from?
3. A satellite in circular orbit at radius r has speed v. It is moved to a circular orbit at radius 4r. Using angular momentum conservation for the transfer's endpoints is not valid for circular orbits of different energy — explain why, and instead use the circular-orbit condition v² = GM/r to find the new speed in terms of v.
4. Two masses, 4.0 kg at x = 0 and 1.0 kg at x = 5.0 m, move with velocities 1.0 m/s and −4.0 m/s respectively, isolated from external forces. Find the centre-of-mass position and velocity, and the centre-of-mass position after 10 s.
5. A 2.0 kg block slides with initial speed 3.0 m/s and stops due to friction over 1.5 m. Compute the energy converted to heat and the average friction force. State which conservation law was used and which symmetry the block alone lacks.
6. How much mass must be converted to supply 3.6 × 10¹² J (one gigawatt for one hour)? Give the answer in grams.

### Solutions

1. Equal masses in an elastic head-on collision exchange velocities: the incoming ball stops, the target leaves at 5.0 m/s. Momentum conservation follows from spatial translation symmetry; energy conservation from time-translation symmetry.
2. L = Iω = 6.0 kg m²/s, so the new ω = 6.0/1.0 = 6.0 rad/s. Kinetic energy rises from (1/2)(3.0)(4.0) = 6.0 J to (1/2)(1.0)(36) = 18 J, an increase of 12 J supplied by muscular work pulling the arms inward.
3. Angular momentum is conserved during free flight under gravity, but moving between circular orbits requires thrust or drag — external (non-gravitational) torques and work — so L changes between the two circular states. From v² = GM/r, quadrupling r halves v: the new speed is v/2. (The angular momentum per unit mass, rv, actually doubles.)
4. Centre of mass: x = (4.0 × 0 + 1.0 × 5.0)/5.0 = 1.0 m. Total momentum = 4.0 × 1.0 + 1.0 × (−4.0) = 0, so the centre of mass is stationary and remains at x = 1.0 m after 10 s, by boost symmetry.
5. Initial kinetic energy = (1/2)(2.0)(9.0) = 9.0 J, all converted to heat. Average friction force = 9.0 J / 1.5 m = 6.0 N. Energy conservation for block plus surroundings was used; the block alone lacks time-translation symmetry of its own subsystem because friction couples it to the surface, and lacks translation symmetry because the surface defines a preferred frame.
6. m = E/c² = 3.6 × 10¹² / 9.0 × 10¹⁶ = 4.0 × 10⁻⁵ kg = 0.040 g.

## Essay prompts

1. Energy, momentum, and angular momentum are one theorem applied to three symmetries. Explain each pairing, and discuss what this unification adds beyond the three separate empirical rules.
2. "Apparent violations of conservation laws mean the system was drawn too small." Defend or refute this claim using the neutrino, friction, and the expanding universe as evidence.
