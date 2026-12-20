# Topic 3 — Circular Motion of Charges in a Magnetic Field

Fire an electron into a region of uniform magnetic field, perpendicular to the field, and it does not deflect once and leave on a new straight line. It curves continuously, at constant speed, tracing a circle. In a demonstration tube you can see the glowing circle shrink as you raise the coil current. That circle is the working principle of the cyclotron, the bending magnets of every accelerator, the confinement of plasma in a tokamak, and the measurement of particle momentum in detectors: photograph the curve, measure its radius, read off the momentum. This topic derives the radius, period, and frequency, and states exactly when the simple formulas hold.

## Derivation: magnetic force as centripetal force

Take a particle of mass m, charge q, speed v, moving perpendicular to a uniform B. The magnetic force has constant magnitude |q|vB and is always perpendicular to v, pointing toward a fixed centre (verify with the right-hand rule at two points of the path). A force of constant magnitude always perpendicular to velocity produces uniform circular motion, with the force supplying the centripetal requirement:

$$ |q|vB = mv²/r $$

Cancel one v (the case v = 0 is no motion at all) and solve for the **radius of curvature**, also called the gyroradius or Larmor radius:

$$ r = mv/(|q|B) = p/(|q|B) $$

where p = mv is the momentum magnitude. Read the formula as a measuring instrument: at fixed B, radius is proportional to momentum and inversely proportional to charge. Double the speed, double the radius. Double the field, halve the radius. A heavier particle at the same speed curves less. This proportionality is why a magnetic spectrometer sorts particles by momentum per unit charge, the quantity p/|q| sometimes called magnetic rigidity, because it measures how stiff the trajectory is against bending.

## Period and frequency: independent of speed

The time for one revolution is circumference over speed, T = 2πr/v. Substituting r:

$$ T = 2πm/(|q|B) $$

The speed cancels. A faster particle travels a bigger circle in exactly the same time. The **cyclotron frequency** f = 1/T and angular frequency ω = 2πf are

$$ f = |q|B/(2πm), ω = |q|B/m $$

also independent of v (non-relativistically). This is a strange and useful result. It means an alternating electric field at frequency f can push the particle in step every turn, whatever its current speed — the cyclotron idea of Topic 4. It also means that in plasma physics each species has its characteristic gyrofrequency in a given field: electrons gyrate about 1836 times faster than protons, the mass ratio, in the same B.

Check the numbers. An electron in B = 0.010 T: ω = eB/m = 1.602 × 10⁻¹⁹ × 0.010/9.11 × 10⁻³¹ ≈ 1.76 × 10⁹ rad/s, f ≈ 2.80 × 10⁸ Hz = 280 MHz, T ≈ 3.6 ns. A proton in B = 0.50 T: f = eB/(2πm) ≈ 7.6 MHz. These frequencies sit in the radio range, which is why cyclotrons and magnetic-resonance devices use radio-frequency electronics. Electron cyclotron resonance at 2.45 GHz in a microwave oven's magnetron environment corresponds to B near 0.088 T; the same formula sizes it.

> **Misconception:** "A faster particle completes its circle sooner, like a faster runner on a track." On a fixed track, yes. Here the track grows with speed, r proportional to v, exactly compensating. The period depends only on m, |q|, and B. If a problem gives you v and asks for T, the v is either a distractor or needed for r, not for T. (Relativity breaks the compensation: at speeds near c, m is effectively replaced by γm, the period grows, and classic cyclotrons fail — Topic 4.)

## Energy, radius, and accelerating voltage

Particles are usually prepared by accelerating through a voltage V, gaining kinetic energy K = |q|V (for a particle starting from rest, charge magnitude |q|). Then (1/2)mv² = |q|V gives v, and substituting into r gives the working formula for spectrometer design:

$$ r = (1/B) × sqrt(2mV/|q|) $$

for singly charged particles |q| = e. Note the square roots: quadrupling the accelerating voltage only doubles the radius. Mass enters as sqrt(m): at the same V and B, a particle four times heavier curves with twice the radius. That sqrt(m) separation is the mass spectrometer's sorting rule, quantified in Topic 4.

Conversely, measuring r in known B gives momentum, hence energy. An electron curving with r = 0.020 m in B = 0.010 T has v = |q|Br/m = 1.602 × 10⁻¹⁹ × 0.010 × 0.020/9.11 × 10⁻³¹ ≈ 3.5 × 10⁷ m/s, about 0.12c, and K = (1/2)mv² ≈ 5.6 × 10⁻¹⁶ J ≈ 3500 eV. The check matters: at 0.12c the non-relativistic energy is off by under 1 percent, acceptable; had v come out at 0.8c, you would need p = γmv and r = p/(|q|B), which remains exact. The radius formula in terms of momentum never fails; the conversion from momentum to speed or energy is what needs relativity at high speed.

## Boundaries of the model

The derivation assumed uniform B, velocity perpendicular to B, no E field, no collisions, non-relativistic speed. Each assumption has a named failure. Non-uniform B: the radius changes from place to place and the guiding centre drifts; that drift confines or loses plasma in fusion devices. Velocity at an angle: helix, Topic 4. Collisions with gas: the circle spirals inward as energy is lost, the classic cloud-chamber track. Radiation: an accelerating charge radiates (synchrotron radiation), so a real circling electron slowly loses energy; in large accelerators this is a major design limit, and also a useful light source. For bench-top problems in this sprint, the ideal model is the right tool, provided you state it.

## Worked checks

**Check 1 — electron circle.** Electron, v = 1.0 × 10⁷ m/s, B = 0.010 T perpendicular. r = mv/(eB) = 9.11 × 10⁻³¹ × 1.0 × 10⁷/(1.602 × 10⁻¹⁹ × 0.010) ≈ 5.7 × 10⁻³ m = 5.7 mm. T = 2πm/(eB) ≈ 3.6 × 10⁻⁹ s. Check consistency: circumference 2πr ≈ 0.036 m, divided by v = 1.0 × 10⁷ m/s gives 3.6 × 10⁻⁹ s. The two routes agree, as they must.

**Check 2 — proton, same field.** Proton at the same speed in the same B: r scales with m, so r ≈ 1836 × 5.7 mm ≈ 10 m. A proton beam is stiff; bending it needs strong fields or large radius. This single ratio explains why electron devices fit on a bench and proton synchrotrons are kilometres around.

**Check 3 — alpha particle.** Alpha: m = 6.64 × 10⁻²⁷ kg, q = +2e, v = 1.0 × 10⁶ m/s, B = 0.20 T. r = mv/(|q|B) = 6.64 × 10⁻²⁷ × 1.0 × 10⁶/(2 × 1.602 × 10⁻¹⁹ × 0.20) ≈ 0.10 m. f = |q|B/(2πm) ≈ 1.5 × 10⁶ Hz. Units: kg·(m/s)/(C·T) = kg·m/(s·C·N·s/(C·m)) = m. Correct.

## Calculation exercises

1. An electron moves at 2.0 × 10⁷ m/s perpendicular to B = 0.020 T. Find r, T, and f.
2. A proton moves at 3.0 × 10⁶ m/s perpendicular to B = 0.40 T. Find r and f. Compare f with the electron value in exercise 1 and explain the difference using m and B separately.
3. An ion of mass 40 u (1 u = 1.66 × 10⁻²⁷ kg), charge +e, is accelerated from rest through 5000 V, then enters B = 0.50 T perpendicular. Find its speed and radius.
4. A particle of unknown mass, charge +e, accelerated through 2000 V, curves with r = 0.10 m in B = 0.30 T. Find its mass in kg and in atomic mass units.
5. An electron beam must curve with r = 0.050 m. Its speed is 1.5 × 10⁷ m/s. Find the required B. What happens to r if B is halved, and to T?
6. A proton in B = 1.0 T: find the cyclotron frequency. An electron in the same field: find f. State the ratio and its origin.
7. A singly charged ion, m = 12 u, enters B = 0.25 T with r = 0.080 m. Find v, kinetic energy in joules and electron-volts, and the accelerating voltage that would produce that energy from rest.
8. A deuteron (m = 3.34 × 10⁻²⁷ kg, q = +e) and a proton have the same kinetic energy and enter the same B perpendicular. Find the ratio of their radii and the ratio of their periods. (Use p = sqrt(2mK).)

## Essay prompts

1. Explain why the period of magnetic circular motion does not depend on speed, in plain language first, then with the two formulas. Where does the argument break at relativistic speeds, and what machine design does that force?
2. A detector photograph shows two curved tracks in the same field, curving opposite ways, one with twice the radius of the other. What can you conclude, and what can you not conclude, about the two particles? What extra measurement settles the masses?
3. "To bend a proton beam in a small circle, just use a stronger magnet; size is only money." Assess this with r = p/(|q|B): what field would bend a 1 GeV/c proton (p = 5.3 × 10⁻¹⁹ kg·m/s) into r = 1.0 m, and why do real machines choose large radius instead?

## Solutions

1. r = mv/(eB) = 9.11 × 10⁻³¹ × 2.0 × 10⁷/(1.602 × 10⁻¹⁹ × 0.020) ≈ 5.7 × 10⁻³ m. T = 2πm/(eB) ≈ 1.8 × 10⁻⁹ s. f ≈ 5.6 × 10⁸ Hz. Note r equals Check 1's value: doubling v and B cancels.
2. r = 1.673 × 10⁻²⁷ × 3.0 × 10⁶/(1.602 × 10⁻¹⁹ × 0.40) ≈ 0.078 m. f = eB/(2πm) ≈ 6.1 × 10⁶ Hz. Electron f is about 92 times larger: B is 20 times smaller for the electron but mass is 1836 times smaller; 1836/20 ≈ 92. Mass dominates.
3. m = 40 × 1.66 × 10⁻²⁷ = 6.64 × 10⁻²⁶ kg. v = sqrt(2eV/m) = sqrt(2 × 1.602 × 10⁻¹⁹ × 5000/6.64 × 10⁻²⁶) ≈ 1.6 × 10⁵ m/s. r = mv/(eB) ≈ 0.13 m.
4. From r = (1/B)sqrt(2mV/e), m = (rB)²e/(2V) = (0.030)² × 1.602 × 10⁻¹⁹/4000 ≈ 3.6 × 10⁻²⁶ kg ≈ 22 u.
5. B = mv/(er) = 9.11 × 10⁻³¹ × 1.5 × 10⁷/(1.602 × 10⁻¹⁹ × 0.050) ≈ 1.7 × 10⁻³ T. Halving B doubles r to 0.10 m and doubles T (f halves), since T = 2πm/(eB).
6. Proton: f = e × 1.0/(2π × 1.673 × 10⁻²⁷) ≈ 1.52 × 10⁷ Hz = 15 MHz. Electron: f ≈ 2.80 × 10¹⁰ Hz = 28 GHz. Ratio ≈ 1836, the proton-to-electron mass ratio, since f is proportional to 1/m at fixed B and |q|.
7. m = 12 × 1.66 × 10⁻²⁷ = 1.99 × 10⁻²⁶ kg. v = eBr/m = 1.602 × 10⁻¹⁹ × 0.25 × 0.080/1.99 × 10⁻²⁶ ≈ 1.6 × 10⁵ m/s. K = (1/2)mv² ≈ 2.6 × 10⁻¹⁶ J ≈ 1600 eV. Accelerating voltage ≈ 1600 V for a singly charged ion.
8. At fixed K, p = sqrt(2mK) scales as sqrt(m). Deuteron mass is twice proton mass, so r ratio = sqrt(2) ≈ 1.41. Period T = 2πm/(eB) scales as m, so period ratio = 2. Same charge, same field: radius cares about momentum, period about mass.

## Summary

A charge moving perpendicular to uniform B circles at constant speed with r = mv/(|q|B), period T = 2πm/(|q|B), and frequency f = |q|B/(2πm), the last two independent of speed. Sign of charge sets the sense of circulation; accelerating voltage connects through r = (1/B)sqrt(2mV/|q|). You can now size bending magnets, read momentum from curvature, and keep relativistic limits in view. Forward: Topic 4 tilts the velocity to get helical motion and builds the mass spectrometer and cyclotron on these formulas.
