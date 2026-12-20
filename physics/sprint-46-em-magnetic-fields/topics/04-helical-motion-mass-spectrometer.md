# Topic 4 — Helical Motion, the Mass Spectrometer, and the Cyclotron

Charged particles from the Sun stream toward Earth and mostly miss the ground. The Earth's magnetic field catches them and they spiral along field lines toward the poles, where they strike the upper atmosphere and make auroras. The spiral — a helix — is the generic motion of a charge in a magnetic field; the perfect circle of Topic 3 is the special case where the velocity happens to be exactly perpendicular. This topic decomposes the velocity, derives the helix, and then puts the circle to work in two machines: the mass spectrometer, which weighs atoms, and the cyclotron, which accelerates particles. Both are direct applications of r = mv/(|q|B); understanding them is understanding what that formula is for.

## Decomposing the velocity

Let the velocity **v** make angle θ with uniform **B**. Split v into components parallel and perpendicular to B:

$$ v_parallel = v cos θ, v_perp = v sin θ $$

The magnetic force q**v** × **B** ignores the parallel component entirely (Topic 2) and acts on the perpendicular component exactly as in Topic 3. The motion is therefore a superposition: uniform drift along B at v_parallel, plus circular motion in the plane perpendicular to B with radius

$$ r = m v_perp/(|q|B) $$

and the same period T = 2πm/(|q|B) as always. The combined path is a **helix** wound around a field line. The distance advanced along B in one turn is the **pitch**:

$$ pitch = v_parallel × T = v cos θ × 2πm/(|q|B) $$

Limiting cases check the decomposition. θ = 90 degrees: v_parallel = 0, pitch zero, pure circle. θ = 0: v_perp = 0, radius zero, straight line along B. Small θ: a tight, stretched helix, nearly straight. Large θ near 90 degrees: a flat coil advancing slowly. A particle in a field that strengthens along its path can be reflected — the magnetic mirror effect that traps particles in the Van Allen belts and in mirror fusion machines — because as B grows, v_perp must grow to conserve a quantity called the magnetic moment, leaving less for v_parallel until it reverses. The full treatment needs non-uniform fields; the qualitative fact is worth knowing: magnetic fields guide and can trap charged particles without touching them.

## Worked helix

An electron at v = 3.0 × 10⁶ m/s, θ = 60 degrees to B = 0.10 T. Components: v_parallel = 3.0 × 10⁶ × cos 60 = 1.5 × 10⁶ m/s; v_perp = 3.0 × 10⁶ × sin 60 ≈ 2.6 × 10⁶ m/s. Radius r = mv_perp/(eB) = 9.11 × 10⁻³¹ × 2.6 × 10⁶/(1.602 × 10⁻¹⁹ × 0.10) ≈ 1.5 × 10⁻⁴ m = 0.15 mm. Period T = 2πm/(eB) ≈ 3.6 × 10⁻¹⁰ s. Pitch = v_parallel T ≈ 1.5 × 10⁶ × 3.6 × 10⁻¹⁰ ≈ 5.4 × 10⁻⁴ m = 0.54 mm. The electron winds a sub-millimetre helix, advancing half a millimetre per turn, billions of turns per second. In a plasma or an electron microscope column, this tight winding is why a modest axial field keeps a beam collimated: sideways excursions are limited to the gyroradius.

## The mass spectrometer

A **mass spectrometer** measures the mass-to-charge ratio of ions. The classic design has three stages. First, atoms or molecules are ionised, typically to charge +e. Second, ions are accelerated through a known voltage V (and often velocity-selected, Topic 2), so each has known kinetic energy |q|V. Third, they enter a uniform B perpendicular to their velocity, curve in a semicircle, and strike a detector. The landing position measures the diameter 2r, and from Topic 3,

$$ r = (1/B) sqrt(2mV/|q|) $$

so m is determined by r². Heavier ions land farther out. The instrument weighs atoms one species at a time and counts how many land at each position, giving isotopic abundances — how much carbon-12 versus carbon-13 in a sample, for instance. That measurement underlies radiocarbon dating calibration, doping control in sport, isotope analysis in geology and forensics, and quality control in semiconductor and pharmaceutical production.

> **Misconception:** "The spectrometer sorts by mass alone." It sorts by mass-to-charge ratio, m/|q|. A doubly charged ion of mass 80 u lands exactly where a singly charged ion of mass 40 u lands, because r depends on m/|q| at fixed V (check: r = (1/B)sqrt(2(m/|q|)V)). Forgetting charge state is how spectra get misread. The same warning applies to every magnetic sorting device: it measures rigidity p/|q|, never mass by itself.

## The cyclotron

The **cyclotron** accelerates particles using the speed-independence of the period. Two hollow semicircular electrodes (dees) sit in a uniform B, with an alternating voltage between them at the cyclotron frequency f = |q|B/(2πm). A particle spirals outward: inside a dee it is shielded from the electric field and simply curves; crossing the gap between dees, it gets an electric push. Because T is constant, it arrives at the gap in step with the alternating voltage every half-turn, gaining energy each crossing, radius growing as speed grows, until it reaches the edge and is extracted. Magnetic field bends, electric field accelerates — Topic 2's division of labour made into a machine.

## Worked checks

**Check 1 — pitch and radius together.** A proton, v = 2.0 × 10⁶ m/s at θ = 30 degrees to B = 0.50 T. v_perp = 1.0 × 10⁶ m/s, v_parallel ≈ 1.73 × 10⁶ m/s. r = mv_perp/(eB) = 1.673 × 10⁻²⁷ × 1.0 × 10⁶/(1.602 × 10⁻¹⁹ × 0.50) ≈ 0.021 m. T = 2πm/(eB) ≈ 1.3 × 10⁻⁷ s. Pitch = 1.73 × 10⁶ × 1.3 × 10⁻⁷ ≈ 0.23 m. A wide, stretched helix: small radius, long pitch, because most velocity is along B. Compare the electron example: same formulas, wildly different scales, set by m.

**Check 2 — isotope separation.** Carbon ions, +e, V = 3000 V, B = 0.40 T. Mass 12 u: m = 1.99 × 10⁻²⁶ kg, r = (1/0.40)sqrt(2 × 1.99 × 10⁻²⁶ × 3000/1.602 × 10⁻¹⁹) ≈ 0.108 m. Mass 13 u: r scales by sqrt(13/12) ≈ 1.041, r ≈ 0.113 m. Separation in diameter ≈ 2 × 0.005 = 0.010 m = 1.0 cm. Comfortable. Check the scaling shortcut instead of recomputing from scratch; ratio reasoning is faster and less error-prone.

**Check 3 — cyclotron turns.** Protons, B = 1.5 T, dee voltage 30 kV, target energy 6.0 MeV. Frequency f = eB/(2πm) ≈ 23 MHz. Energy gain per turn: two gap crossings, 60 keV per turn, so turns needed ≈ 6.0 MeV/60 keV = 100 turns. Final radius from r = mv/(eB) with K = 6.0 MeV: v = sqrt(2K/m) ≈ 3.4 × 10⁷ m/s (0.11c, mildly relativistic), r ≈ 0.24 m. The magnet must cover a disc about half a metre across — a bench-scale machine, as hospital cyclotrons for isotope production indeed are.

## Calculation exercises

1. An electron moves at 4.0 × 10⁶ m/s at θ = 45 degrees to B = 0.020 T. Find v_parallel, v_perp, r, T, and pitch.
2. A proton moves at 1.0 × 10⁶ m/s at θ = 80 degrees to B = 0.30 T. Find r and pitch. Explain qualitatively why the helix is a flat coil.
3. Ions of mass 28 u, charge +e, accelerated through 4000 V, enter B = 0.60 T. Find r and the detector position (diameter). Where does mass 29 u land, and what is the separation?
4. A doubly charged ion of mass 80 u and a singly charged ion of mass 40 u pass through the same spectrometer (same V, same B). Show numerically or by ratio that they land together.
5. A cyclotron for protons has B = 0.80 T. Find the required radio frequency. If the dee voltage is 20 kV, how many turns to reach 4.0 MeV, and what final radius?
6. An alpha particle (m = 6.64 × 10⁻²⁷ kg, q = +2e) spirals in B = 0.10 T with r = 0.050 m and pitch 0.20 m. Find v_perp, T, v_parallel, total speed, and angle θ.
7. A mass spectrometer must separate masses 100 u and 101 u (singly charged) with at least 2.0 mm separation in diameter. With V = 5000 V, estimate the required B, or show that B = 0.50 T suffices by computing the separation.
8. An electron beam in a microscope travels along B = 0.050 T with a small angular spread: typical θ = 5 degrees, v = 6.0 × 10⁷ m/s. Estimate the gyroradius of the stray perpendicular motion. Why does the axial field keep the beam narrow?

## Essay prompts

1. Explain auroras using helical motion: where the particles come from, why they spiral, why they concentrate near the poles, and why the light is emitted high in the atmosphere. What role does the magnetic mirror effect play?
2. "A mass spectrometer is just a scale for atoms." Improve this statement: what does it actually measure, what must be known or controlled (V, B, charge state), and what goes wrong if each drifts?
3. The cyclotron works because T is independent of v. Explain the machine to a mechanic using a merry-go-round analogy, then state exactly where the analogy and the machine both break at high energy.

## Solutions

1. v_parallel = v_perp = 4.0 × 10⁶ × 0.707 ≈ 2.8 × 10⁶ m/s. r = mv_perp/(eB) = 9.11 × 10⁻³¹ × 2.8 × 10⁶/(1.602 × 10⁻¹⁹ × 0.020) ≈ 8.0 × 10⁻⁴ m. T = 2πm/(eB) ≈ 1.8 × 10⁻⁹ s. Pitch = 2.8 × 10⁶ × 1.8 × 10⁻⁹ ≈ 5.1 × 10⁻³ m.
2. v_perp = 1.0 × 10⁶ × sin 80 ≈ 9.8 × 10⁵ m/s; v_parallel = 1.0 × 10⁶ × cos 80 ≈ 1.7 × 10⁵ m/s. r = mv_perp/(eB) ≈ 0.034 m. T = 2πm/(eB) ≈ 2.2 × 10⁻⁷ s. Pitch ≈ 1.7 × 10⁵ × 2.2 × 10⁻⁷ ≈ 0.038 m. Nearly all velocity is perpendicular, so the particle circles many times while advancing slowly: a flat coil.
3. m = 28 × 1.66 × 10⁻²⁷ = 4.65 × 10⁻²⁶ kg. r = (1/0.60)sqrt(2 × 4.65 × 10⁻²⁶ × 4000/1.602 × 10⁻¹⁹) ≈ 0.080 m; diameter 0.161 m. Mass 29: ratio sqrt(29/28) ≈ 1.018, diameter ≈ 0.164 m. Separation ≈ 2.9 mm.
4. r depends on m/|q|: 80 u/2e = 40 u/e, identical to the singly charged 40 u ion. Same V and B therefore give the same r. They land together; distinguishing them needs another measurement, such as energy or charge-sensitive detection.
5. f = eB/(2πm) = 0.80 × 15.2 MHz ≈ 12 MHz. Gain per turn 40 keV, so turns = 4.0 MeV/40 keV = 100. Final v = sqrt(2 × 4.0 × 10⁶ × 1.602 × 10⁻¹⁹/1.673 × 10⁻²⁷) ≈ 2.8 × 10⁷ m/s. r = mv/(eB) ≈ 0.36 m.
6. v_perp = |q|Br/m = 2 × 1.602 × 10⁻¹⁹ × 0.10 × 0.050/6.64 × 10⁻²⁷ ≈ 2.4 × 10⁵ m/s. T = 2πm/(|q|B) ≈ 1.3 × 10⁻⁶ s. v_parallel = pitch/T = 0.20/1.3 × 10⁻⁶ ≈ 1.5 × 10⁵ m/s. Total v = sqrt(v_perp² + v_parallel²) ≈ 2.9 × 10⁵ m/s. θ = arctan(v_perp/v_parallel) ≈ 58 degrees from B.
7. At B = 0.50 T, V = 5000 V: mass 100 u gives r = (1/0.50)sqrt(2 × 100 × 1.66 × 10⁻²⁷ × 5000/1.602 × 10⁻¹⁹) ≈ 0.204 m, diameter 0.407 m. Mass 101: ratio sqrt(101/100) ≈ 1.005, diameter larger by about 2.0 mm. B = 0.50 T just suffices; in practice you would add margin, since detector width and beam spread eat resolution.
8. v_perp = v sin 5 degrees ≈ 6.0 × 10⁷ × 0.087 ≈ 5.2 × 10⁶ m/s. r = mv_perp/(eB) = 9.11 × 10⁻³¹ × 5.2 × 10⁶/(1.602 × 10⁻¹⁹ × 0.050) ≈ 5.9 × 10⁻⁴ m, about 0.6 mm. Any sideways velocity becomes tight gyration around a field line instead of steady sideways drift, so the beam stays within about a gyroradius of its axis. (At 6.0 × 10⁷ m/s = 0.20c, relativity shifts this by about 2 percent.)

## Summary

Velocity splits into a parallel part that drifts untouched and a perpendicular part that circles; together they make a helix with r = mv_perp/(|q|B), T = 2πm/(|q|B), and pitch = v_parallel T. The mass spectrometer sorts ions by m/|q| through r = (1/B)sqrt(2mV/|q|); the cyclotron exploits constant T to accelerate in step until relativity intervenes. You can now analyse helical paths, size isotope separation, and estimate cyclotron frequency, turns, and radius. Forward: Topic 5 sums the Lorentz force over a wire's charges to get the force that runs motors.
