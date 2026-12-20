# Topic 4 — Matter Diffraction from Crystals

A metallurgist wants to know whether a steel sample is ferrite or austenite, and what its grain size is. She does not cut it open. She diffracts X-rays, or neutrons, or electrons from it, reads the angles of the bright spots, and converts angles to atomic plane spacings. Every diffraction instrument in materials science runs on one equation and on the fact, established for electrons in 1927, that matter waves diffract from periodic structures exactly as light does from a grating.

## Bragg's law

A crystal is a three-dimensional periodic array. Families of parallel atomic planes, spacing d, reflect waves. Reflections from successive planes reinforce when the extra path travelled by the deeper reflection, 2 d sin θ, equals a whole number of wavelengths. θ here is the **glancing angle**, measured from the plane surface, not from the normal. This is the opposite convention from optics angles in earlier sprints, and confusing the two is the standard error in this topic.

$$ 2 d sin θ = n λ,  n = 1, 2, 3, ... $$

This is **Bragg's law**. Given λ and measured θ, it gives d. Given d and λ, it predicts the angles. If λ is larger than 2d, no solution exists for n = 1 and that plane family cannot diffract at all. That is why visible light, λ near 500 nm, cannot measure 0.2 nm spacings, and why probe wavelengths must be at or below the structure size (Topic 2).

## Davisson and Germer, 1927

Davisson and Germer scattered electrons from a nickel crystal and found a strong reflected peak at a specific angle for 54 V electrons, λ = 0.167 nm. Treating the surface rows of atoms, spacing 0.215 nm, as a reflection grating gives λ = 0.215 × sin 50° = 0.165 nm at the observed peak. Agreement within experimental error. The peak moved with voltage as λ = 1.227/√V predicts. That voltage dependence is the decisive check: a classical particle scattering model has no reason to produce a peak that tracks h/p.

Thomson, independently, sent faster electrons through thin gold foil and obtained diffraction rings, the pattern of many randomly oriented crystals. Two geometries, reflection and transmission, same wavelength law. De Broglie's hypothesis passed from proposal to measurement. Note what was demonstrated: angular distributions matching wave diffraction with λ = h/p. No one observed an electron "being a wave" in transit.

## Choosing the probe: electrons, neutrons, X-rays

Three probes dominate, all with λ near 0.1 nm at practical settings, differing in interaction. **Electrons** scatter strongly from electrostatic potential, so low-energy electrons, 20 eV to 500 eV, reflect from the top few atomic layers: LEED, low-energy electron diffraction, is a surface-structure tool. High-energy electrons in a transmission microscope diffract from thin specimens and image them. **Neutrons** scatter from nuclei, penetrate centimetres of metal, and carry a magnetic moment that scatters from magnetic order; neutron diffraction measures bulk structure, hydrogen positions, and magnetism, at the cost of a reactor or spallation source. **X-rays** scatter from electron clouds, are available from tubes and synchrotrons, and remain the workhorse for crystal structure.

The engineering trade is interaction versus access. A university laboratory can afford electron and X-ray diffraction. Neutron beam time is allocated by proposal. Helium atom scattering, λ near 0.1 nm at thermal speeds, touches only the outermost surface layer without penetrating or damaging, ideal for delicate surfaces. Same Bragg geometry throughout; the probe physics decides the application.

## Rings, spots, and powder patterns

A single crystal gives discrete spots, each a plane family at its Bragg angle. A polycrystalline sample, many small grains at random orientations, gives rings: each plane family diffracts into a cone, intersecting the detector as a circle. Weld inspection, phase identification in alloys, and residual-stress measurement all read ring positions and widths. Ring broadening indicates small crystallite size or strain; the Scherrer relation connects width to grain size. Amorphous materials, glass, liquids, give broad halos instead of sharp rings, because only short-range order exists. The pattern is a direct portrait of structural order, which is why diffraction, not microscopy, is the first tool for identifying an unknown crystalline phase.

Electron backscatter diffraction in a scanning electron microscope maps grain orientation point by point across a polished metal surface. A welding engineer uses it to see grain growth in the heat-affected zone. The physics is Bragg diffraction; the product is a colour map of crystal orientation. This is wave-particle duality earning money in a fabrication shop.

## Reading a pattern like an engineer

Three features of a diffraction pattern carry most of the information. Peak position gives spacing through Bragg's law, and a table of spacings identifies the phase against reference data. Peak width gives crystallite size and strain: narrow peaks mean large, well-ordered crystals, broad peaks mean small grains or heavy deformation, as in a cold-worked or welded region. Peak intensity gives phase fractions and texture: a rolled sheet shows some orientations over-represented, which predicts how it will bend and tear. A competent report states all three, with the probe, wavelength, and geometry, because a pattern without those is a picture, not a measurement. The same discipline applies to the electron patterns of Topic 3: spacing, visibility, and background, stated with conditions.

> **Misconception:** "Bragg's θ is measured from the normal, like reflection angles in optics." Wrong. In Bragg's law θ is the glancing angle from the crystal planes themselves. If a problem gives incidence from the normal, convert first: θ_glancing = 90° − θ_normal. Skipping the conversion gives spacings wrong by large factors, not small corrections.

## Worked examples

**Example 1 — measuring a spacing.** X-rays of λ = 0.154 nm, copper K-alpha, diffract from a plane family at glancing angle θ = 22.5°, first order. d = λ/(2 sin θ) = 0.154/(2 × 0.383) = 0.201 nm. That matches the (110) planes of ferritic iron. One angle, one spacing, phase identification begins.

**Example 2 — predicting electron diffraction.** Electrons at 100 V, λ = 0.123 nm, strike planes of d = 0.20 nm. sin θ = λ/(2d) = 0.123/0.40 = 0.308, θ = 17.9°. Second order: sin θ = 2λ/(2d) = 0.615, θ = 37.9°. Third order would need sin θ = 0.923, θ = 67.4°, allowed but usually weaker. Check the limit: λ < 2d is satisfied, so diffraction exists.

**Example 3 — why light fails.** Visible light λ = 500 nm, d = 0.20 nm. sin θ = 500/(0.40) = 1250. Impossible. No angle satisfies Bragg's law. The failure is arithmetic, not instrumental; no lens or detector fixes a sine greater than one. Shorter wavelength is the only remedy.

## Calculation exercises

1. Neutrons of λ = 0.18 nm diffract from d = 0.30 nm planes. Find the first-order glancing angle.
2. Electrons at 54 V, λ = 0.167 nm, diffract from d = 0.203 nm planes. Find first and second order angles.
3. A diffraction peak appears at glancing angle 15.0° for λ = 0.154 nm X-rays, first order. Find d.
4. What electron voltage gives λ exactly equal to d = 0.25 nm, so that sin θ = 0.50 and θ = 30° in first order?
5. A beam of λ = 0.10 nm hits planes d = 0.04 nm. Show that no Bragg diffraction is possible and state the maximum d that just fails for this λ.
6. Convert: a ray strikes crystal planes at 70° from the normal. State the glancing angle and compute d if λ = 0.154 nm and the peak is first order.
7. Helium atoms at 1000 m/s, λ = 0.10 nm, reflect from a surface grating of row spacing 0.30 nm. Using λ = D sin φ for the first-order peak angle φ from the surface normal direction of specular reflection, estimate φ.
8. A powder ring for λ = 0.154 nm sits at glancing angle 32.0°. Find d, then find the angle for the same planes with neutrons of λ = 0.18 nm.

## Essay prompts

1. Davisson-Germer's voltage dependence was the decisive evidence. Explain why a single peak at one voltage would have been weak evidence, and what the √V tracking ruled out.
2. Choose probes for three jobs: surface reconstruction of a catalyst, hydrogen positions in a bulk hydride, phase identification in a weld. Justify each by interaction and access, with λ values.
3. A diffraction pattern shows broad halos, no sharp rings. What do you conclude about the material, what do you not conclude, and what second measurement would you run?

## Solutions

1. sin θ = 0.18/(2 × 0.30) = 0.30, θ = 17.5°.
2. sin θ = 0.167/0.406 = 0.411, θ = 24.3°. Second order sin θ = 0.823, θ = 55.4°.
3. d = 0.154/(2 × sin 15.0°) = 0.154/0.518 = 0.297 nm.
4. V = (1.227/0.25)² = 24.1 V.
5. sin θ = λ/(2d) = 0.10/0.08 = 1.25, impossible. Diffraction requires d at least λ/2 = 0.05 nm. Below that, this wavelength cannot see the planes at any angle.
6. Glancing angle = 90° − 70° = 20°. d = 0.154/(2 × sin 20°) = 0.154/0.684 = 0.225 nm.
7. sin φ = 0.10/0.30 = 0.333, φ = 19.5° from the specular direction. Surface grating geometry differs from Bragg planes; state which model you use.
8. d = 0.154/(2 × sin 32.0°) = 0.154/1.060 = 0.145 nm. Neutrons: sin θ = 0.18/(2 × 0.145) = 0.621, θ = 38.4°. Same planes, longer λ, larger angle.

## Summary

Bragg's law, 2 d sin θ = n λ with θ from the planes, converts diffraction angles to atomic spacings. Davisson-Germer and Thomson demonstrated electron diffraction with λ = h/p in 1927. Electrons, neutrons, X-rays, and atoms share the geometry and differ in interaction, which decides surface versus bulk, magnetic, and practical access.

**What you can now do:** apply Bragg's law with the correct angle convention, predict and interpret diffraction peaks and rings, and choose a probe by wavelength and interaction.

Forward link: Topic 5 introduces the wavefunction, the amplitude whose square gives the probability of each detection the last two topics counted.
