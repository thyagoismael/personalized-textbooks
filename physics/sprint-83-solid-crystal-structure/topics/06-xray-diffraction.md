# Topic 6 — X-Ray Diffraction

How do we know any of this? The atomic-scale structures described in this sprint were established, and are still routinely measured, by diffraction: scattering waves whose wavelength is comparable to interatomic spacings — X-rays of about 1 Å, neutrons, or electrons — from the crystal and recording the directions in which scattered waves reinforce. This topic develops Bragg's law, the Laue condition that unifies it with the reciprocal lattice, the structure factor that determines spot intensities, and the practical methods — powder, single-crystal, and Laue — used to identify materials and solve structures.

## Bragg's law

Consider X-rays of wavelength λ reflecting from a family of parallel lattice planes with spacing d, at grazing angle θ measured from the plane surface (not from the normal — the crystallographer's convention). Rays reflecting from successive planes differ in path length by 2d sin θ. Constructive interference requires this to be a whole number of wavelengths:

$$ 2 d sin θ = n λ $$

This is **Bragg's law** (1913). Each family of planes (hkl) produces a reflection at its own angle, with d = d_{hkl}; the integer n, the order, is usually absorbed into the indices, since second order from (100) is first order from (200). The detector angle in most instruments is 2θ, the angle between incident and diffracted beams. Typical laboratory radiation is copper Kα, λ = 1.5406 Å, from an X-ray tube; synchrotrons provide tunable, intense beams.

Bragg's law immediately gives a scale check: diffraction requires λ ≤ 2d. With d ≈ 2 Å and λ = 1.54 Å, sin θ = 0.385, θ = 22.6°. Visible light (λ ≈ 5000 Å) cannot diffract from atomic planes at any angle — which is why structure determination waited for X-rays, discovered in 1895 and first diffracted by a crystal in 1912.

## The Laue condition and the Ewald sphere

Bragg's picture treats planes as mirrors; the wave picture is more general. An incident wave with wavevector **k** (|**k**| = 2π/λ) scatters to **k**′ with |**k**′| = |**k**| for elastic scattering. Summing the scattered amplitude over all lattice points gives constructive interference only when the momentum transfer equals a reciprocal lattice vector:

$$ k' − k = G $$

the **Laue condition**. Bragg's law is its magnitude form: |**G**| = 2π/d and |**k**′ − **k**| = 2|**k**| sin θ combine to give 2d sin θ = λ. Geometrically, draw a sphere of radius |**k**| = 2π/λ centred at the tip of −**k** relative to the reciprocal lattice origin (the **Ewald sphere**): diffraction occurs for every reciprocal lattice point lying on the sphere's surface. Rotating the crystal sweeps reciprocal points through the sphere, generating spots one by one; a powder, containing all orientations at once, gives cones of diffracted radiation at each 2θ, recorded as rings or as peaks in a 2θ scan.

## Structure factor and systematic absences

The lattice decides where spots can occur; the basis decides how strong they are. The **structure factor** for reflection (hkl) sums the scattering from each atom j in the unit cell, with atomic scattering factor f_{j} (roughly the number of electrons, falling off with angle) and phase from the atom's fractional position (x_{j}, y_{j}, z_{j}):

$$ F_{hkl} = Σ_{j} f_{j} e^{2π i (h x_{j} + k y_{j} + l z_{j})} $$

and the measured intensity is proportional to |F_{hkl}|^{2}. When the phase sum cancels exactly, the reflection is absent even though Bragg's law allows it: a **systematic absence**, and a fingerprint of the lattice centring and basis.

Three classic cases, for identical atoms with scattering factor f. Simple cubic: F = f for all (hkl), no absences. Body-centred cubic, atoms at (0,0,0) and (1/2,1/2,1/2): F = f[1 + e^{π i (h+k+l)}], which vanishes when h + k + l is odd. Face-centred cubic, atoms at (0,0,0), (0,1/2,1/2), (1/2,0,1/2), (1/2,1/2,0): F is 4f when h, k, l are all even or all odd, and zero when mixed. Diamond adds a second fcc sublattice offset by (1/4,1/4,1/4), further extinguishing reflections such as (200) and (222) while allowing (111), (220), (311), (400). These rules let an experimentalist identify the lattice type from the first few peaks of a pattern, before any detailed analysis.

For compounds, unequal f values make "absent" reflections merely weak. In NaCl, f(Na^{+}) and f(Cl^{-}) differ, so reflections with h, k, l all odd have F = 4(f_{Cl} − f_{Na}) while all-even have F = 4(f_{Cl} + f_{Na}): the odd reflections are present but weaker. In KCl, K^{+} and Cl^{-} have nearly equal electron counts (18 each), so the odd reflections nearly vanish and KCl masquerades as simple cubic with half the true lattice parameter — a historical puzzle resolved by exactly this analysis.

## Methods and what they measure

**Powder diffraction** grinds the sample to randomly oriented microcrystals and records intensity versus 2θ. Peak positions give lattice parameters (routinely to 1 part in 10^{4} or better); peak intensities identify the phase by fingerprint matching against databases; peak widths give crystallite size through the Scherrer formula, L = Kλ/(β cos θ), where β is the peak width in radians and K ≈ 0.9. A width β = 0.5° = 0.00873 rad at θ ≈ 20° with λ = 0.154 nm gives L = 0.9 × 0.154/(0.00873 × 0.94) ≈ 17 nm. **Single-crystal diffraction** rotates one crystal and records thousands of spot intensities, from which the full atomic structure — positions to picometre precision — is solved; this is how protein structures and new materials are determined. **Laue diffraction** uses white (multi-wavelength) radiation on a stationary crystal; the spot pattern reveals orientation and symmetry at a glance, used to align crystals before cutting.

Neutron diffraction complements X-rays: neutrons scatter from nuclei (locating hydrogen, which X-rays barely see) and from magnetic moments, mapping magnetic order. Electron diffraction in a transmission electron microscope examines nanometre-sized regions. The physics — Laue condition plus structure factor — is identical; only the scattering factors change.

> **Misconception:** A missing peak means the corresponding planes do not exist. The planes exist; the structure factor vanishes because atoms within the unit cell scatter exactly out of phase for that reflection. Fcc copper has (100) planes with d = 3.615 Å, but no (100) diffraction peak, because face-centre atoms cancel the corner atoms' scattering. Systematic absences are information about the basis and centring, not about missing planes. A related error: reading θ in Bragg's law from the surface normal, as in optics — crystallographers measure from the plane, so θ_{Bragg} = 90° − θ_{optics}.

## Worked examples

**Example 1 — Silicon powder pattern.** Silicon, a = 5.431 Å, λ = 1.5406 Å. First allowed reflection (111): d = 3.135 Å, sin θ = λ/(2d) = 1.5406/6.271 = 0.2457, θ = 14.22°, 2θ = 28.44°. Next (220): d = 1.920 Å, sin θ = 0.4012, θ = 23.65°, 2θ = 47.30°. Next (311): d = 5.431/√11 = 1.638 Å, sin θ = 0.4703, 2θ = 56.12°. The (200) reflection is absent (diamond extinction) — its absence between (111) and (220) is diagnostic.

**Example 2 — Identifying an unknown cubic metal.** A powder pattern (λ = 1.5406 Å) shows peaks at 2θ = 38.5°, 44.7°, 65.1°, 78.2°. Convert: sin^{2}θ values are proportional to h^{2} + k^{2} + l^{2}. θ = 19.25°, 22.35°, 32.55°, 39.10°; sin^{2}θ = 0.1087, 0.1446, 0.2896, 0.3975. Ratios to the first: 1, 1.330, 2.664, 3.657 ≈ 3/3, 4/3, 8/3, 11/3. So h^{2} + k^{2} + l^{2} = 3, 4, 8, 11: reflections (111), (200), (220), (311) — all same parity, hence fcc. From (111): d = λ/(2 sin 19.25°) = 1.5406/0.6594 = 2.336 Å, a = d√3 = 4.046 Å. The metal is aluminium (a = 4.050 Å).

**Example 3 — Structure factor of bcc iron.** Iron, a = 2.866 Å. Allowed reflections have h + k + l even: (110), (200), (211), (220). d_{110} = 2.027 Å gives sin θ = 1.5406/4.053 = 0.3801, 2θ = 44.67° — the famous iron (110) peak. The (100) reflection at d = 2.866 Å would appear at 2θ = 31.2° but is systematically absent: F = f[1 + e^{π i}] = 0. Its absence, with (110) present, distinguishes bcc from simple cubic at a glance.

## Exercises

1. A crystal has planes with d = 2.50 Å. With λ = 1.5406 Å, at what 2θ does the first-order reflection appear? What is the largest d that can diffract at 2θ = 10°?
2. Sodium chloride, a = 5.640 Å. Compute 2θ for the (111), (200), and (220) reflections with λ = 1.5406 Å, and state which is weakest and why.
3. Show from the structure factor that fcc (110) is absent but (111) and (200) are present, for identical atoms.
4. A powder peak at 2θ = 40° has width β = 0.30° (in 2θ). Estimate the crystallite size with the Scherrer formula, λ = 0.154 nm, K = 0.9. (Careful: β in the formula is the width in θ-space convention — use β as given in radians of 2θ as is standard practice for this estimate.)
5. Diamond-structure germanium has a = 5.658 Å. List the first four allowed reflections and compute 2θ for the first, λ = 1.5406 Å.
6. Why can visible light not be used for crystal diffraction, and what wavelength range is suitable? What property of the sample does neutron diffraction measure that X-rays cannot?

### Solutions

1. sin θ = 1.5406/(2 × 2.50) = 0.3081, θ = 17.94°, 2θ = 35.9°. At 2θ = 10°, θ = 5°, d = λ/(2 sin 5°) = 1.5406/0.1743 = 8.84 Å; larger spacings diffract below 10°.
2. d_{111} = 5.640/√3 = 3.257 Å, sin θ = 0.2365, 2θ = 27.36°. d_{200} = 2.820 Å, sin θ = 0.2732, 2θ = 31.70°. d_{220} = 5.640/√8 = 1.994 Å, sin θ = 0.3863, 2θ = 45.45°. The (111) is weakest: F = 4(f_{Cl} − f_{Na}) with f_{Cl} > f_{Na}, partial cancellation, while (200) and (220) have F = 4(f_{Cl} + f_{Na}).
3. F = f[1 + e^{π i (k+l)} + e^{π i (h+l)} + e^{π i (h+k)}]. For (110): exponents give 1 + e^{π i} + e^{π i} + e^{2π i} = 1 − 1 − 1 + 1 = 0. For (111): each exponent is 2π i × integer: F = 4f. For (200): exponents 0, 2π i, 2π i, 0 in units: F = 4f. Mixed parity cancels; unmixed adds.
4. β = 0.30° = 0.005236 rad; θ = 20°, cos θ = 0.9397. L = 0.9 × 0.154/(0.005236 × 0.9397) = 0.1386/0.004920 = 28.2 nm.
5. Diamond allowed: (111), (220), (311), (400) — (200) and (222) extinct. d_{111} = 5.658/√3 = 3.266 Å; sin θ = 1.5406/6.533 = 0.2358; θ = 13.64°, 2θ = 27.28°.
6. Bragg's law needs λ ≤ 2d ≈ 4 Å; visible light has λ ≈ 4000–7000 Å, a thousand times too long, so no angle satisfies the condition. X-rays, neutrons, and electrons with λ ≈ 0.5–2 Å are suitable. Neutrons scatter from magnetic moments, revealing magnetic ordering, and from nuclei with strengths unrelated to electron count, locating light atoms such as hydrogen.

## Essay prompts

1. Derive Bragg's law from the Laue condition, explaining the Ewald sphere construction. Why does a powder give rings while a single crystal gives spots?
2. Systematic absences are described as "information, not missing planes". Explain using fcc, bcc, and diamond, and discuss how the KCl case shows both the power and the pitfall of absence analysis.
