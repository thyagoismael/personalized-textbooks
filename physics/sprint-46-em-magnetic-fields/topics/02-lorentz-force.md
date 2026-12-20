# Topic 2 — The Lorentz Force

In an old cathode-ray television, a beam of electrons flies from the back of the tube toward the screen. Coils around the tube neck deflect the beam left-right and up-down, painting the picture line by line. No electrode touches the beam. The deflection is magnetic: a field pushes sideways on moving charge. The same push bends the paths of charged particles in the Earth's field into auroras, steers ions in a mass spectrometer, and, summed over the electrons in a copper wire, turns every electric motor. One law covers all of it.

## The law

A particle of charge q moving with velocity **v** in magnetic field **B** experiences the **magnetic force**

$$ F = q v × B $$

read as vectors: **F** = q (**v** × **B**). The magnitude is

$$ F = |q| v B sin θ $$

where θ is the angle between **v** and **B**. The direction is given by the right-hand rule: point fingers along **v**, curl toward **B**, thumb gives the direction of **v** × **B**, which is the force direction for positive q. For negative q — an electron — the force is exactly opposite. Three limiting cases fix the geometry in memory. If **v** is parallel or antiparallel to **B**, sin θ = 0 and there is no force: the particle slides along the field untouched. If **v** is perpendicular to **B**, the force is maximum, |q|vB, perpendicular to both. In between, only the component of v perpendicular to B matters; the parallel component is ignored by the field. Memorise that decomposition; Topics 3 and 4 are built on it.

Units check: tesla is defined so that F in newtons equals q in coulombs times v in m/s times B in tesla. So 1 T = 1 N·s/(C·m) = 1 N/(A·m), using A = C/s. If your computed force has units of anything else, you substituted a wrong quantity, most commonly current for charge or gauss for tesla.

When both fields are present, the total electromagnetic force on a charge is the **Lorentz force**:

$$ F = q(E + v × B) $$

The electric part q**E** acts regardless of motion, along E. The magnetic part acts only in motion, sideways. In most laboratory situations one part dominates: in a capacitor, E; in a motor air gap, B; in a velocity selector (below), they are deliberately balanced. In the Earth's atmosphere both can matter for ions. The full Lorentz force is the complete classical law of how fields push charges; Maxwell's equations (em-maxwell-equations) say how charges and currents make the fields. Together they are classical electromagnetism.

## The magnetic force does no work

Because **F** is always perpendicular to **v**, the magnetic force never changes the particle's speed, only its direction. Work is force dotted with displacement; displacement is along v; the dot product is zero at every instant. Kinetic energy is therefore constant under a purely magnetic force, however strong the field or curved the path.

> **Misconception:** "A magnet attracts a moving charge and speeds it up, like gravity pulling a falling stone." No. A static magnetic field cannot increase any particle's kinetic energy. A magnet attracting a paperclip does work only because the clip is magnetised matter whose internal domain structure changes, and the energy comes from the field-matter system, not from a point charge gaining speed. If a calculation shows a charge leaving a static B region faster than it entered, with no E field present, the calculation is wrong.

## Direction discipline

Most errors in this topic are direction errors, not magnitude errors. Use a fixed coordinate habit. Set axes explicitly: say B points in +z (out of the page toward you, often drawn as dots; into the page is crosses). A positive charge moving in +x then feels **v** × **B** in the direction x cross z = −y. An electron moving in +x feels +y. Write the axes down before computing; do not do cross products in your head while also tracking signs.

## Velocity selector: E and B balanced

Crossed fields give a practical device. Send charges through a region with E perpendicular to B, arranged so q**E** and q**v** × **B** oppose. They cancel when E = vB, i.e. v = E/B, independent of q and of mass. Only particles with that speed go straight; faster ones deflect one way, slower the other. This **velocity selector** is the front end of many mass spectrometers (Topic 4) and a clean demonstration that the Lorentz force is a sum of two distinguishable parts. Note the cancellation speed does not depend on the sign of q either: both forces flip together. What changes with sign is which side the rejected particles hit.

## Magnitudes in practice

For a single electron at v = 1.0 × 10⁷ m/s (a television beam, roughly) in B = 0.010 T, F = evB = 1.602 × 10⁻¹⁹ × 1.0 × 10⁷ × 0.010 ≈ 1.6 × 10⁻¹⁴ N. Tiny in absolute terms; but the electron's mass is 9.11 × 10⁻³¹ kg, so acceleration a = F/m ≈ 1.8 × 10¹⁶ m/s². Small forces on small masses bend paths sharply. For a macroscopic charge, q = 2.0 μC at v = 3.0 × 10⁵ m/s in B = 0.40 T perpendicular, F = 0.24 N — the weight of about 24 grams. Macroscopic charges at macroscopic speeds are hard to arrange (such charge on a small object would spark away), which is why magnetic forces in engineering usually act on currents in wires, Topic 5, where enormous numbers of charges move together.

## Worked checks

**Check 1 — angle matters.** A proton (q = +e) moves at 2.0 × 10⁶ m/s at θ = 60 degrees to B = 0.50 T. F = evB sin θ = 1.602 × 10⁻¹⁹ × 2.0 × 10⁶ × 0.50 × 0.866 ≈ 1.4 × 10⁻¹³ N, perpendicular to the plane containing v and B. Check limits: at θ = 90 degrees it would be 1.6 × 10⁻¹³ N; at θ = 0, zero. The 60-degree value sits between, nearer the maximum, as sin 60 = 0.866 requires.

**Check 2 — selector.** A selector has B = 0.020 T and must pass v = 2.0 × 10⁵ m/s. Required E = vB = 4000 V/m. If the plates are 2.0 cm apart, the plate voltage is E × d = 4000 × 0.020 = 80 V. Both numbers are ordinary laboratory values, which is the point: velocity selection is cheap hardware. Check units: (m/s)(T) = (m/s)(N·s/(C·m)) = N/C = V/m. Correct.

**Check 3 — no work, numerically.** An electron enters a 0.10 T region at 5.0 × 10⁶ m/s perpendicular to B, curves, and exits. Its exit speed is 5.0 × 10⁶ m/s, exactly, whatever the exit direction, provided no E field acted. Its kinetic energy stays (1/2)mv² ≈ 1.1 × 10⁻¹⁷ J, about 71 eV. If a problem statement implies the magnet boosted the beam energy, look for the hidden electric field or reject the claim.

## Calculation exercises

1. An electron moves at 3.0 × 10⁶ m/s perpendicular to B = 0.050 T. Find the force magnitude and acceleration. State the force direction relative to v and B, and how it differs for a positron (charge +e, same mass) with the same velocity.
2. A charge q = −4.0 μC moves at 1.0 × 10⁵ m/s at θ = 30 degrees to B = 0.80 T. Find F. What is F at θ = 0 and θ = 90 degrees, all else equal?
3. A proton moves in +x at 1.0 × 10⁶ m/s. B = 0.30 T in +z. Find the force vector direction and magnitude. Repeat for an electron with the same velocity.
4. A velocity selector must pass ions at 4.0 × 10⁵ m/s with B = 0.10 T. Find E, and the voltage across plates 1.0 cm apart.
5. In a selector with E = 6000 V/m and B = 0.030 T, what speed passes straight? A particle at twice that speed enters: which force wins, electric or magnetic, and by what factor?
6. A charge q = 1.0 × 10⁻⁸ C moves at 2.0 × 10⁴ m/s in crossed fields E = 300 V/m and B = 0.020 T arranged to oppose. Find each force magnitude and the net force. At what speed would they cancel?
7. An alpha particle (q = +2e, m = 6.64 × 10⁻²⁷ kg) moves at 1.0 × 10⁷ m/s perpendicular to B = 0.20 T. Find F and a. Compare a with g = 9.8 m/s² as a ratio.
8. A cosmic-ray proton at 0.90c (c = 3.00 × 10⁸ m/s) crosses the Earth's field B = 50 μT perpendicular to its velocity. Find F. (Force needs no relativistic correction; say why the resulting curvature still would.)

## Essay prompts

1. Explain to a television repair technician, without equations first and then with one equation, why the deflection coils bend the beam but cannot brighten it. Where does the beam's energy actually come from?
2. "Magnetic force does no work, so magnets are useless for doing work." Refute this using a motor: trace where the mechanical work's energy comes from, and what the magnetic force's actual role is. Why does a motor draw more current when loaded?
3. Two students disagree on the direction of force on an electron moving north in a field pointing down into the Earth. Set up axes, apply the right-hand rule carefully, and give two independent checks (reversal, perpendicularity) that settle it.

## Solutions

1. F = evB = 1.602 × 10⁻¹⁹ × 3.0 × 10⁶ × 0.050 ≈ 2.4 × 10⁻¹⁴ N. a = F/m ≈ 2.6 × 10¹⁶ m/s². Direction: perpendicular to both v and B, opposite to v × B because q is negative. A positron feels the same magnitude in the v × B direction.
2. F = |q|vB sin θ = 4.0 × 10⁻⁶ × 1.0 × 10⁵ × 0.80 × 0.50 = 0.16 N. At θ = 0: zero. At θ = 90 degrees: 0.32 N.
3. v × B: x cross z = −y. Proton: F = evB = 1.602 × 10⁻¹⁹ × 1.0 × 10⁶ × 0.30 ≈ 4.8 × 10⁻¹⁴ N in −y. Electron: same magnitude, +y.
4. E = vB = 4.0 × 10⁵ × 0.10 = 4.0 × 10⁴ V/m. Voltage = E × 0.010 m = 400 V.
5. v = E/B = 6000/0.030 = 2.0 × 10⁵ m/s. At twice that speed the magnetic force qvB doubles while qE is unchanged, so magnetic wins by a factor of 2 over electric; net force equals qE in the magnetic direction.
6. Electric: qE = 1.0 × 10⁻⁸ × 300 = 3.0 × 10⁻⁶ N. Magnetic: qvB = 1.0 × 10⁻⁸ × 2.0 × 10⁴ × 0.020 = 4.0 × 10⁻⁶ N. Net 1.0 × 10⁻⁶ N in the magnetic direction. Cancellation at v = E/B = 300/0.020 = 1.5 × 10⁴ m/s.
7. F = 2evB = 2 × 1.602 × 10⁻¹⁹ × 1.0 × 10⁷ × 0.20 ≈ 6.4 × 10⁻¹³ N. a = F/m ≈ 9.6 × 10¹³ m/s², about 9.8 × 10¹² times g. Gravity is irrelevant for charged-particle trajectories in laboratory fields.
8. F = evB = 1.602 × 10⁻¹⁹ × 0.90 × 3.00 × 10⁸ × 5.0 × 10⁻⁵ ≈ 2.2 × 10⁻¹⁵ N. The force law is relativistically exact; curvature needs p = γmv instead of mv, so the radius is larger than the non-relativistic formula gives, by γ ≈ 2.3 at 0.90c.

## Summary

The Lorentz force **F** = q(**E** + **v** × **B**) is the complete rule for fields pushing charges. The magnetic part has magnitude |q|vB sin θ, direction by the right-hand rule (flipped for negative charge), vanishes for motion along B, and does no work, changing direction only. Balanced crossed fields select one speed, v = E/B. You can now compute magnetic forces with correct direction, run the reversal and perpendicularity checks, and size a velocity selector. Forward: Topic 3 follows a charge in a uniform B to its circular path; the full field-source laws arrive in em-ampere-law and em-maxwell-equations.
