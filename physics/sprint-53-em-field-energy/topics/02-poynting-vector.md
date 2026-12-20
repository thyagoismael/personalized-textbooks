# Topic 2 — The Poynting Vector

Stand in sunlight. About 1000 W falls on each square metre facing the Sun. That energy crossed 150 million kilometres of vacuum. No wire, no air, no moving matter carried it. The fields carried it, and the rate and direction of that carrying have a name and a formula: the Poynting vector. It also describes energy flow in places you would not expect, including inside a charging capacitor and around a resistor. Learn to compute it and to read its direction, and much of electromagnetism becomes bookkeeping you can audit.

## Definition

The **Poynting vector** S is the energy flux density of the electromagnetic field: energy crossing unit area per unit time, with direction of flow.

$$ S = (1/μ₀) E × B $$

E × B is the cross product: a vector perpendicular to both E and B, with direction given by the right-hand rule. Point fingers along E, curl toward B, thumb gives E × B. Magnitude is EB sin φ, where φ is the angle between E and B. For perpendicular fields, sin φ = 1 and S = EB/μ₀. Unit check: E in V/m, B in T = N/(A·m), μ₀ in T·m/A. EB/μ₀ has units of (V/m × T)/(T·m/A) = V·A/m² = W/m². Correct for energy per area per time.

S is instantaneous. It can change with time, reverse, or circulate. Its time average over a cycle, for a wave, is the **intensity** I, also in W/m². Power crossing a surface is the surface integral P = ∫_S S · dA, read as: add the component of S perpendicular to each small patch of surface, times patch area. If S is uniform and perpendicular to area A, P = SA. If S meets the surface at angle θ from the normal, meaning from the perpendicular direction, P = SA cos θ.

## Plane wave: S = c u

For a plane electromagnetic wave in vacuum, E and B are perpendicular, in phase, with E = cB, and E × B points along travel. Then S = EB/μ₀ = E²/(μ₀c) = ε₀cE², using 1/(μ₀c) = ε₀c. Total energy density from Topic 1 is u = ε₀E², half electric and half magnetic. So:

$$ S = c u $$

This must hold physically. Energy density u moving at speed c gives flux c u, exactly as mass density times velocity gives mass flux. Use it as an audit: any derived S for a vacuum plane wave that does not equal c u contains an algebra error.

For a sinusoidal wave with electric amplitude E₀, S oscillates as cos², from zero to S_max = ε₀cE₀². Detectors, panels, and specifications use the average:

$$ I = (1/2)ε₀cE₀² = ε₀cE_rms² = E_rms²/Z₀ = E₀²/(2Z₀) $$

Here E_rms = E₀/√2 is the root-mean-square field, and Z₀ = √(μ₀/ε₀) ≈ 377 Ω is the impedance of free space. Amplitude versus rms is the standard factor-of-two trap. State which field you are using, every time.

Sunlight check: I = 1000 W/m² gives E_rms = √(I Z₀) = √(377,000) ≈ 614 V/m, E₀ ≈ 868 V/m, B₀ = E₀/c ≈ 2.9 × 10⁻⁶ T, and average u = I/c = 3.3 × 10⁻⁶ J/m³. The energy density is tiny. The speed is not. Flux is density times speed, and c rescues the product.

## S beyond waves

S is defined wherever E and B both exist, even static fields. Crossed static fields, E = 1.0 × 10⁴ V/m perpendicular to B = 0.10 T, give S = EB/μ₀ = 1000/(4π × 10⁻⁷) ≈ 8.0 × 10⁸ W/m². That looks alarming. It does not mean a static arrangement delivers gigawatts to a load. In a truly static configuration, S may circulate in closed loops or point in a way whose net flux through any closed surface is zero. Energy is not accumulating anywhere, so inflow equals outflow. The local S still matters for momentum, Topic 5 and Topic 8, because S/c² is momentum density. But do not read a static S as available power without checking the closed-surface integral.

The useful rule is conservation. For any closed surface, net outward flux ∫_S S · dA equals minus the rate of change of field energy inside, minus power delivered to charges inside. Topic 8 states this as the Poynting theorem. Here, use the intuition: if field energy inside a volume is growing, S must net point inward. If a resistor inside is heating, S must net point inward to supply it. Direction of S is a diagnostic, not decoration.

Around a charging capacitor, E points from positive to negative plate, B circles the axis by the right-hand rule, and E × B points radially inward, into the gap volume where u_E is increasing. Energy does not travel down the wire and hop across the gap. It flows in from the sides, through the space around the plates. Around a resistor, Topic 3 computes this in detail. The pattern is general: wires guide the fields, fields carry the energy.

> **Misconception:** "S is only a formula for light waves, and in circuits energy flows inside the metal." S is defined for any E and B. In a DC circuit at steady state, E outside the wires and B around them give S pointing from source to load through the surrounding space, and inward into the resistor. The metal guides and dissipates; the field transports. Topic 3 proves the total equals VI exactly.

## Worked checks

**Check 1 — wave fields.** E₀ = 100 V/m. Then B₀ = 3.33 × 10⁻⁷ T, S_max = E₀B₀/μ₀ = 26.5 W/m², and I = S_max/2 = 13.3 W/m². Also I = E₀²/(2Z₀) = 10,000/754 = 13.3 W/m². Average u = I/c = 4.4 × 10⁻⁸ J/m³. Limiting case: E₀ → 0 gives I → 0 quadratically. Double E₀, quadruple I.

**Check 2 — laser spot.** A 1.0 mW laser in a spot of diameter 1.0 mm: area = π(5.0 × 10⁻⁴)² = 7.85 × 10⁻⁷ m², I = 10⁻³/7.85 × 10⁻⁷ ≈ 1270 W/m², comparable to sunlight per area. The hazard is not total power. It is that the eye focuses it further onto a tiny retinal area, raising I by orders of magnitude.

**Check 3 — direction.** Wave travelling in +x, E along +z. Need E × B along +x. Try B along −y: z × (−y) = +x, since z × y = −x. So B is along −y. Check with cyclic order x, y, z: x × y = z, y × z = x, z × x = y. Direction errors are sign errors in every later force and momentum result. Do this check explicitly, not by feel.

## Calculation exercises

1. A plane wave has E₀ = 300 V/m. Find B₀, S_max, I, and average u.
2. Intensity is 50 W/m². Find E_rms, E₀, and B₀.
3. An isotropic source radiates 10 W. Find I and E_rms at r = 5.0 m. Isotropic means equal in all directions, so I = P/(4πr²).
4. Sunlight I = 800 W/m² falls on a panel of area 0.20 m² tilted 45 degrees from facing the Sun. Find intercepted power.
5. Static crossed fields: E = 5000 V/m, B = 0.020 T, perpendicular. Find S magnitude. State why this is not automatically deliverable power.
6. A wave has average u = 6.7 × 10⁻⁶ J/m³. Find I. What E_rms does that imply?
7. E along +y, B along +z, both for a plane wave. Which way does energy travel? If E₀ = 60 V/m, find I.
8. A receiver needs 1.0 × 10⁻¹² W and has effective area 0.010 m² facing the source. Find required I and E_rms.

## Essay prompts

1. Explain why S = c u must hold for a vacuum plane wave, in words a mechanic would accept, and how you use it to audit a calculation.
2. A static crossed-field arrangement can have enormous S yet deliver no net power. Explain using closed surfaces and energy accumulation. Where does the momentum go? Preview only; reason qualitatively.
3. "Intensity is just how strong the field is, so doubling E doubles power." Attack this with the formulas and one numerical example. Why do engineers use decibels here?

## Solutions

1. B₀ = 300/(3.00 × 10⁸) = 1.00 × 10⁻⁶ T. S_max = E₀B₀/μ₀ = 3.00 × 10⁻⁴/(1.257 × 10⁻⁶) = 239 W/m². I = 119 W/m². Average u = I/c = 4.0 × 10⁻⁷ J/m³.
2. E_rms = √(50 × 377) = 137 V/m. E₀ = √2 × 137 = 194 V/m. B₀ = 194/(3.00 × 10⁸) = 6.5 × 10⁻⁷ T.
3. I = 10/(4π × 25) = 0.0318 W/m². E_rms = √(0.0318 × 377) = 3.46 V/m.
4. P = IA cos θ = 800 × 0.20 × 0.707 = 113 W intercepted, before efficiency.
5. S = EB/μ₀ = 100/(1.257 × 10⁻⁶) = 8.0 × 10⁷ W/m². Not deliverable power by itself: for static fields the net flux through a closed surface is zero if no energy accumulates and no load absorbs. Local flow can circulate.
6. I = c u = 3.00 × 10⁸ × 6.7 × 10⁻⁶ = 2010 W/m², about 2.0 × 10³ W/m². E_rms = √(I Z₀) = √(2010 × 377) ≈ 870 V/m.
7. y × z = x, so energy travels in +x. I = E₀²/(2Z₀) = 3600/754 = 4.8 W/m².
8. I = P/A = 10⁻¹²/0.010 = 1.0 × 10⁻¹⁰ W/m². E_rms = √(10⁻¹⁰ × 377) = 1.9 × 10⁻⁴ V/m. Radio receivers work with fields far below anything you can feel.

## Summary

The Poynting vector S = (1/μ₀)E × B gives energy flux density in W/m², direction included. For a vacuum plane wave S = c u and average intensity is I = E₀²/(2Z₀) = E_rms²/Z₀. S also describes flow in circuits and static crossed fields, where net closed-surface flux is the meaningful power. **What you can now do:** compute S and I, get directions by cross product, convert between I, E₀, E_rms, B₀, and u, and audit with S = c u. Forward: Topic 3 — follow S through a real circuit and see where the energy actually travels.
