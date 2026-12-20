# Topic 7 — The Magnetic Dipole Moment

A bar magnet, a current loop, a compass needle, an electron, the Earth itself: at a distance, all of them produce the same pattern of field, and all of them twist the same way in an external field. That shared behaviour is captured by one vector, the **magnetic dipole moment**, symbol **μ**. Topic 6 introduced μ = NIA for a coil as bookkeeping for torque. This topic makes μ the central object: its definition for loops and magnets, torque and energy in an external field, the field a dipole itself produces, and the atomic scale where μ originates. If Topic 6 was about machines, this one is about the quantity the machines and magnets have in common.

## Definition and units

For a planar current loop, μ has magnitude

$$ μ = NIA $$

N turns, current I, area A, and direction along the loop normal by the right-hand rule: curl fingers in the current direction, thumb points along μ, which is also the direction from the loop's south face to its north face. Units: A·m². Equivalently, since torque τ = μB, units are N·m/T; the two forms are identical, as 1 T = 1 N/(A·m). For a permanent magnet, μ is whatever value makes τ = μ × B and the distant field come out right; it is measured, not computed from NIA, because the internal currents are atomic. A typical small bar magnet has μ of order 0.1 to 1 A·m². A compass needle, far less. The Earth's dipole moment is about 8 × 10²² A·m². An electron's intrinsic moment, the Bohr magneton scale, is μ_B = 9.27 × 10⁻²⁴ A·m². The span from electron to Earth is 46 orders of magnitude, one formula covering all of it.

## Torque and energy in an external field

In uniform external B, a dipole μ experiences

$$ τ = μ × B, U = −μ·B = −μB cos θ $$

θ the angle between μ and B. Torque twists μ toward B; energy is minimum, −μB, at alignment, maximum +μB at anti-alignment, and the work to flip a dipole from aligned to anti-aligned is 2μB. These are exactly the electric-dipole formulas with p replaced by μ and E by B, and the stability discussion of Topic 6 applies unchanged.

The energy scale decides whether alignment actually happens against thermal agitation. Compare μB with k_B T, thermal energy per particle, about 4.1 × 10⁻²¹ J at 300 K. For an electron moment in B = 1.0 T, μB ≈ 9.3 × 10⁻²⁴ J, about 450 times smaller than k_B T: individual atomic moments in a paramagnetic material are only weakly aligned by laboratory fields at room temperature, a slight statistical bias, not a lock-in. Ferromagnets escape this because neighbouring moments align each other through exchange interaction, a quantum effect far stronger than μB from the external field; domains then rotate together. For a macroscopic magnet, μ = 0.50 A·m² in B = 0.10 T, μB = 0.050 J, astronomically above k_B T per object — the magnet snaps into alignment and stays. The same formula, two regimes, separated by whether μ belongs to one atom or to 10²³ aligned atoms.

In a non-uniform field, a dipole also feels a net force, pulled toward stronger field if aligned with it, pushed away if anti-aligned: F is proportional to the gradient of μ·B. This is why a magnet attracts a paperclip (the clip's induced moment aligns, then is pulled toward stronger field near the pole), why magnetic separators pull iron filings from grain, and why a dipole in a uniform field only twists while a dipole near a pole also translates. The gradient force is the working principle of magnetic levitation bearings, magnetic drug targeting, and the Stern-Gerlach experiment that first showed atomic moments are quantised.

## Field produced by a dipole

At distances large compared with the dipole's size, the field on its axis (along μ) at distance r is

$$ B_axis = (μ₀/4π)(2μ/r³) $$

directed along μ. On the perpendicular bisector (equatorial plane), at the same distance,

$$ B_equator = (μ₀/4π)(μ/r³) $$

directed opposite to μ. The 1/r³ falloff is the signature of a dipole: faster than a wire's 1/r, faster than a point charge's 1/r², because north and south contributions nearly cancel at distance, leaving the small difference. The factor of 2 between axis and equator mirrors the electric dipole result. With μ₀/4π = 1.0 × 10⁻⁷ in SI, arithmetic is easy: a magnet with μ = 1.0 A·m² gives on axis at r = 0.10 m, B = 1.0 × 10⁻⁷ × 2.0/0.0010 = 2.0 × 10⁻⁴ T = 200 μT, four times the Earth's field; at r = 1.0 m, B = 2.0 × 10⁻⁷ T = 0.20 μT, negligible. Dipole fields are strong nearby and vanish quickly with distance, which is why magnetic interference is a short-range problem and why a phone's magnetometer must be calibrated away from the phone's own magnets and steel.

> **Misconception:** "A stronger magnet is one with more magnetic charge at its poles." There is no magnetic charge. Strength is μ, set by how much atomic moment is aligned and over what volume. Two magnets with the same μ produce the same distant field and the same torque in a given B, whatever their shape. Shape matters for the near field and for how the magnet resists demagnetisation, not for the dipole totals. Specifying a magnet by pole strength is obsolete language; μ, remanence, and coercivity are the engineer's quantities.

## Worked checks

**Check 1 — torque and flip work.** Magnet μ = 0.30 A·m² in B = 0.20 T. Maximum torque μB = 0.060 N·m at θ = 90 degrees. Energy at alignment −0.060 J, anti-alignment +0.060 J, flip work 0.12 J. Lifting a 12 g mass by 1.0 m costs about 0.12 J; that is the scale of flipping a small magnet in a moderate field. If it snaps around by itself, it delivers that energy as motion, then oscillation, then heat in whatever damps it.

**Check 2 — dipole field versus Earth.** A magnet μ = 0.50 A·m², on axis: at what distance does its field fall to 50 μT, the Earth's value? Solve 50 × 10⁻⁶ = 1.0 × 10⁻⁷ × 2 × 0.50/r³, so r³ = 1.0 × 10⁻⁷/5.0 × 10⁻⁵ = 2.0 × 10⁻³, r ≈ 0.13 m. Within about 13 cm on axis the magnet dominates a compass; beyond, Earth wins. The cube root makes the distance insensitive to μ: eight times the moment only doubles the range. Short range is intrinsic to 1/r³.

**Check 3 — coil versus magnet.** A coil N = 200, I = 0.50 A, A = 0.0020 m² has μ = 200 × 0.50 × 0.0020 = 0.20 A·m², comparable to a small bar magnet. To match a strong neodymium magnet of μ = 2.0 A·m² with the same coil needs I = 5.0 A, with I²R heating to match. Permanent magnets provide μ for free, continuously, with no power or cooling; coils provide adjustable μ at an energy cost. That trade is the whole permanent-magnet versus electromagnet decision.

## Calculation exercises

1. A loop N = 60, I = 2.5 A, A = 0.0040 m². Find μ. What single-turn loop of the same area would need what current for the same μ?
2. A dipole μ = 0.80 A·m² in B = 0.15 T at θ = 60 degrees. Find torque, U, and the work to rotate it from θ = 60 degrees to θ = 180 degrees.
3. A magnet μ = 1.5 A·m²: find B on axis and on the equator at r = 0.20 m. State directions relative to μ.
4. At what distance on axis does a μ = 0.20 A·m² magnet's field equal 25 μT? Repeat for the equatorial plane.
5. Compare μB with k_B T at 300 K (k_B = 1.381 × 10⁻²³ J/K) for: (a) an electron moment μ_B = 9.27 × 10⁻²⁴ A·m² in B = 3.0 T; (b) a compass needle μ = 0.010 A·m² in Earth's 50 μT. What does each ratio imply?
6. The Earth's μ ≈ 8 × 10²² A·m². Estimate B at the magnetic pole surface using the axis formula, r = 6.37 × 10⁶ m, and compare with the equatorial estimate in the text. Is the factor of 2 observed in reality, roughly?
7. A coil must provide μ = 0.60 A·m² with N = 300 turns of area 0.0010 m². Find I. If winding resistance is 4.0 Ω, find heating power. Comment on continuous operation.
8. Two dipoles, μ₁ = 0.40 and μ₂ = 0.10 A·m², are each placed in B = 0.25 T. Find the ratio of maximum torques and of flip works. If both are bar magnets of the same material, what roughly is the ratio of their volumes?

## Essay prompts

1. Explain why a magnet attracts an unmagnetised paperclip but a uniform field cannot pull a compass needle sideways across a table. Use induced moment, alignment, and field gradient. Why does the clip stick at the pole rather than the magnet's side?
2. Electric and magnetic dipoles share torque, energy, and far-field formulas but differ in source. Lay out the analogy precisely, then give two places it breaks: inside the source, and when you try to isolate one end.
3. A designer chooses between permanent magnets and electromagnets for: a bicycle dynamo, an MRI scanner, a scrapyard crane, a phone vibration motor. Argue each choice from μ fixed versus adjustable, power, heating, and the need to switch the field off.

## Solutions

1. μ = 60 × 2.5 × 0.0040 = 0.60 A·m². Single turn: I = μ/A = 0.60/0.0040 = 150 A. Turns trade current for copper; μ is what the field sees.
2. τ = μB sin θ = 0.80 × 0.15 × 0.866 ≈ 0.10 N·m. U = −μB cos θ = −0.12 × 0.50 = −0.060 J. Work to θ = 180 degrees: ΔU = U(180) − U(60) = +0.12 − (−0.060) = 0.18 J.
3. Axis: B = 1.0 × 10⁻⁷ × 2 × 1.5/0.0080 ≈ 3.8 × 10⁻⁵ T, along μ. Equator: half, ≈ 1.9 × 10⁻⁵ T, opposite μ.
4. Axis: r³ = 1.0 × 10⁻⁷ × 2 × 0.20/(25 × 10⁻⁶) = 1.6 × 10⁻³, r ≈ 0.12 m. Equator: r³ half as large, r ≈ 0.093 m. Cube root compresses the factor of 2 in field to about 1.26 in distance.
5. k_B T ≈ 4.14 × 10⁻²¹ J. (a) μB = 9.27 × 10⁻²⁴ × 3.0 ≈ 2.8 × 10⁻²³ J, ratio about 0.0067: thermal agitation overwhelms alignment; only a slight bias. (b) μB = 0.010 × 5.0 × 10⁻⁵ = 5.0 × 10⁻⁷ J, ratio about 10¹⁴: alignment is absolute; the needle points along B despite thermal noise, limited only by pivot friction.
6. Axis: B = 1.0 × 10⁻⁷ × 2 × 8 × 10²²/(6.37 × 10⁶)³ ≈ 6.2 × 10⁻⁵ T = 62 μT, twice the equatorial 31 μT. Observed polar field is indeed roughly double the equatorial, about 60 μT versus 30 μT. The dipole model earns its keep.
7. I = μ/(NA) = 0.60/(300 × 0.0010) = 2.0 A. Heating I²R = 4.0 × 4.0 = 16 W in a small coil: continuous operation needs cooling or a bigger winding. A permanent magnet of the same μ dissipates nothing.
8. Torque and flip work both scale with μ: ratio 4. Same material, fully magnetised, μ scales with volume, so volume ratio is roughly 4, linear size ratio about 1.6. Doubling a magnet's size in each dimension multiplies μ by 8, not 2.

## Summary

The dipole moment μ — NIA for a coil, a measured constant for a magnet, μ_B scale for atoms, 8 × 10²² A·m² for Earth — governs torque τ = μ × B, energy U = −μ·B, gradient force toward stronger field, and the dipole's own 1/r³ field, twice as strong on axis as on the equator. Comparing μB with k_B T separates atomic weak alignment from macroscopic snap-to alignment. You can now specify magnets and coils in one quantity and estimate their fields, torques, and range. Forward: Topic 8 closes the sprint with the Hall effect, where Lorentz force inside a conductor becomes a measurable voltage.
