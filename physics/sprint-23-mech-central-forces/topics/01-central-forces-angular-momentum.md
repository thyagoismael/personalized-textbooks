# 1. Central Forces and Angular Momentum Conservation

Tie a stone to a string, swing it in a circle over your head, then pull the string shorter through a tube. The stone speeds up. Nobody pushed it tangentially. The string pulls only toward your hand, yet the tangential speed rises. That one experiment contains this whole sprint: a force aimed at a fixed centre cannot change angular momentum, so shrinking the radius forces the tangential speed up. Planets, satellites, electrons in the old Bohr picture, and alpha particles scattering off gold nuclei all obey versions of the same bookkeeping.

You already met gravitation (PHYS-018), angular momentum in rotation, and Lagrangian ideas (PHYS-019). This sprint turns those into a general machine. Feed in any force that points along the line joining two bodies and depends only on their separation. Out come conserved quantities, a one-dimensional effective problem, orbit shapes, Kepler's laws as theorems rather than observations, stability tests, and scattering angles. Gravity is the main example, but the Coulomb force between charges has the same 1/r² form, and a spring anchored at a point is also central. Learn the machine once, use it everywhere.

## Definitions

A **central force** is a force of the form

$$F = f(r) r-hat$$

where r is the position vector from a chosen centre, r = |r|, r-hat = r/r is the unit vector pointing outward, and f(r) is a scalar function of distance only. Sign convention: f(r) negative means attraction toward the centre, positive means repulsion. Gravity on mass m due to mass M at the origin: f(r) = −GMm/r². Coulomb force on charge q due to charge Q: f(r) = kqQ/r², where k = 8.988×10⁹ N·m²/C²; same signs repel, so f is positive. An anchored spring with natural length zero: f(r) = −kr.

The **torque** about the centre is tau = r × F. For a central force F is parallel or antiparallel to r, and the cross product of parallel vectors is zero. Therefore tau = 0, always, at every instant, whatever f(r) is. That is the whole secret; everything else is bookkeeping.

**Angular momentum** about the centre is L = r × p = m r × v. Its rate of change equals torque: dL/dt = tau. With tau = 0,

$$L = constant vector$$

Both magnitude and direction are fixed. Direction fixed means the motion stays in one plane: the plane perpendicular to L, containing r and v at all times. A planet cannot wander out of its orbital plane under pure central gravity; changing the plane of a satellite orbit costs propellant precisely because it requires an external torque, a sideways push. Magnitude fixed gives the speed-radius trade-off.

Use plane polar coordinates (r, θ) in the orbital plane. Velocity splits into radial part r-dot (rate of change of distance; dot means time derivative) and transverse part r θ-dot. Angular momentum magnitude becomes

$$L = m r² θ-dot$$

and it is often cleaner to divide by m and work per unit mass. **Specific angular momentum** h = L/m = r² θ-dot, units m²/s. **Specific energy** epsilon = E/m will appear in Topic 4. Per-unit-mass quantities remove the satellite's mass from every orbit formula, which is why a bolt and a space station in the same orbit move identically.

Areal velocity: the area swept by the radius line per unit time is (1/2) r² θ-dot = h/2, constant. That is Kepler's second law, already, for any central force, before we know anything about 1/r². Topic 6 returns to this.

## Worked check 1: satellite at 7000 km

A satellite in a circular orbit of radius r = 7000 km around Earth, mu_E = GM_E = 3.984×10¹⁴ m³/s². Circular speed v = √(mu/r) = √(3.984×10¹⁴ / 7.00×10⁶) = √(5.691×10⁷) ≈ 7544 m/s. Specific angular momentum h = r v = 7.00×10⁶ × 7544 ≈ 5.28×10¹⁰ m²/s. Period T = 2π r / v ≈ 5830 s ≈ 97.2 min. Checks: units of h are m × m/s = m²/s, correct. Magnitude: low Earth orbit speed near 7.5 km/s and period near 97 minutes are the familiar ISS-scale numbers (ISS is a bit lower, about 92 min). If this satellite were somehow moved to r = 3500 km keeping the same h (inside Earth, so purely hypothetical), its transverse speed would double to about 15.1 km/s, because v_transverse = h/r. Halving r doubles transverse speed. That inverse relation, not intuition about "falling faster", is the law.

## Worked check 2: stone on a string

A 0.20 kg stone circles at r₁ = 1.00 m with tangential speed v₁ = 3.0 m/s. Angular momentum L = m r₁ v₁ = 0.20 × 1.00 × 3.0 = 0.60 kg·m²/s. Pull the string to r₂ = 0.50 m. Conservation gives v₂ = L/(m r₂) = 0.60/(0.20 × 0.50) = 6.0 m/s. Kinetic energy rises from (1/2)(0.20)(3.0)² = 0.90 J to (1/2)(0.20)(6.0)² = 3.6 J. Energy is not conserved here because your hand does work pulling against tension. Angular momentum is conserved because tension is central. Two different conservation laws, two different conditions; confusing them is the classic error. In a gravitational orbit, by contrast, the force is conservative and no hand does work, so both E and L are conserved, and the pair (E, L) will classify the orbit completely in Topic 4.

In Lagrangian language (PHYS-019): the Lagrangian in polar coordinates, (1/2)m(r-dot² + r² θ-dot²) − U(r), does not contain θ itself, only θ-dot. A coordinate absent from the Lagrangian is called **cyclic**, and its conjugate momentum is conserved. Here p_θ = m r² θ-dot = L. Central-force symmetry — the physics is unchanged by rotating θ — is exactly what makes L conserved. Symmetry first, conservation second; that pattern runs through all of mechanics.

> **Misconception:** "Angular momentum is conserved only for circular orbits, or only when the speed is constant." No. L = m r² θ-dot is conserved for any central force and any orbit shape, including a comet plunging from 35 AU to 0.59 AU. Speed changes enormously; r and θ-dot change in compensation. What breaks conservation is a non-central force: air drag (opposite velocity, not toward centre), thrust, a third body's pull, or Earth's oblateness making gravity slightly non-central. Real satellite orbits precess and decay for exactly those reasons.

Practical rule: before solving any orbit problem, write down what is conserved and why. If the only force is central and conservative, E and L are constants and the problem is already half solved. If drag or thrust acts, say so and do not use conservation.

## Exercises

1. A 2.0 kg mass moves in a circle of radius 0.80 m at 5.0 m/s under a central force. Find L and h. If r shrinks to 0.40 m with L conserved, find the new tangential speed.
2. A satellite has h = 5.28×10¹⁰ m²/s. At r = 10,000 km, what is its transverse speed? At what r would transverse speed be 10.0 km/s?
3. Show from tau = r × F that a central force exerts no torque, and state in one sentence why the orbit is planar.
4. Earth: r = 1.496×10¹¹ m, v = 29.8 km/s (nearly circular). Compute h for Earth around the Sun. Compare with the satellite value in Worked check 1 and explain the difference in one line.
5. A comet at perihelion r_p = 0.59 AU moves at 54 km/s tangentially. Using h conservation, find its aphelion speed if r_a = 35.0 AU. (1 AU = 1.496×10¹¹ m, but note the units cancel.)
6. Which of these forces are central about the origin? (a) F = −k r (vector). (b) Friction opposite v. (c) F = (3 N) x-hat constant. (d) Coulomb force from a charge at the origin. Justify each in a phrase.
7. A particle has L = 12 kg·m²/s, m = 3.0 kg, r = 2.0 m, and radial speed r-dot = 1.0 m/s. Find θ-dot, transverse speed, and total speed.
8. Areal velocity of the Moon: r = 3.84×10⁸ m, period 27.3 days, near-circular. Compute h/2 in m²/s and h. Check against h = r v with v = 2π r/T.

## Solutions

1. L = m r v = 2.0 × 0.80 × 5.0 = 8.0 kg·m²/s. h = L/m = 4.0 m²/s. New speed v₂ = L/(m r₂) = 8.0/(2.0 × 0.40) = 10 m/s. Halved radius, doubled speed.
2. v_t = h/r = 5.28×10¹⁰/1.00×10⁷ = 5280 m/s. For v_t = 10,000 m/s, r = h/v_t = 5.28×10⁶ m = 5280 km, below Earth's surface — impossible for an Earth satellite with that h; the orbit cannot reach that radius with that transverse speed.
3. F is parallel to r, so r × F = 0. Hence dL/dt = 0; L keeps a fixed direction, and r, always perpendicular to L, stays in the plane perpendicular to L.
4. h = r v = 1.496×10¹¹ × 2.98×10⁴ ≈ 4.46×10¹⁵ m²/s, about 84,000 times the satellite's h. Larger radius and larger speed both contribute; h scales roughly as √(mu r) for circular orbits, and the Sun's mu is vastly larger.
5. r_p v_p = r_a v_a, so v_a = 54 × 0.59/35.0 ≈ 0.91 km/s. The comet crawls at aphelion, as Kepler's second law requires.
6. (a) Central: parallel to r, magnitude depends on r. (b) Not central: direction set by v, not r; it exerts torque and reduces L. (c) Not central: fixed direction, not along r except on one line. (d) Central: along the line joining the charges, magnitude depends only on separation.
7. θ-dot = L/(m r²) = 12/(3.0 × 4.0) = 1.0 rad/s. Transverse speed = r θ-dot = 2.0 m/s. Total speed = √(1.0² + 2.0²) = √5 ≈ 2.24 m/s. Note L sees only the transverse part.
8. v = 2π × 3.84×10⁸/(27.3 × 86,400) ≈ 1023 m/s. h = r v ≈ 3.93×10¹¹ m²/s. Areal velocity h/2 ≈ 1.96×10¹¹ m²/s. Consistent by construction; the check is that both routes agree.

## Essay prompts

1. Explain to a shopkeeper, using the stone-on-a-string, why a comet speeds up near the Sun even though gravity only pulls it inward, never forward. Where does the extra kinetic energy come from in the comet case, and how does that differ from the string case?
2. A satellite operator wants to change an orbit's plane by 10 degrees and discovers it costs more propellant than raising the orbit by hundreds of kilometres. Explain using angular momentum as a vector: what exactly must change, and why does a central force never help?
3. "Symmetry implies conservation" was asserted via the cyclic coordinate θ. Explain in your own words what symmetry a central force has, what breaks it in a real Earth orbit (name two effects), and what observable consequence each breaking has.

## Summary

A central force F = f(r) r-hat exerts zero torque about its centre, so angular momentum L = m r × v is a constant vector: motion is planar, L = m r² θ-dot, h = r² θ-dot, areal velocity h/2 is constant, and transverse speed scales as h/r. Energy conservation is separate and needs a conservative force with no external work. In Lagrangian terms, θ is cyclic.

What you can now do: test whether a force is central, compute L and h, predict transverse speed at a new radius, and state why orbits are planar.

Forward link: Topic 2 removes the fixed-centre assumption and reduces two moving bodies to one equivalent body; h and energy conservation then drive the effective potential in Topic 3.
