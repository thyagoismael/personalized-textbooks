# Topic 8 — X-Ray Diffraction and Bragg's Law

In 1912 Max von Laue reasoned that if X-rays are waves with wavelength near atomic spacing, and crystals are regular atomic arrays, then a crystal should diffract X-rays like a three-dimensional grating. It did. Within a year, William Henry Bragg and William Lawrence Bragg turned spots on photographic plates into crystal structures, starting with sodium chloride. A century later, X-ray diffraction determines structures of proteins, drugs, battery materials, and minerals, and identifies unknown powders in geology and industry. This topic is an introduction: enough to compute, interpret, and respect the method, not a crystallography course.

## Why X-rays, why crystals

Atomic spacing in solids is typically 0.1 nm to 0.5 nm, 1 Å to 5 Å, where 1 Å = 10^-10 m = 0.1 nm. Visible λ = 550 nm is a thousand times larger; grating equation d sin θ = m λ has no solution except m = 0 because λ ÷ d is huge. No diffraction orders, no structural detail. X-rays with λ near 0.1 nm match spacing. Copper Kα radiation, common laboratory source, λ = 0.154 nm, photon energy about 8.0 keV. Molybdenum Kα, λ = 0.071 nm, suits some single-crystal work. Synchrotrons provide intense tunable X-rays across wide range.

A **crystal** is a periodic arrangement of atoms: unit cell repeated in three dimensions. **Lattice planes** are families of parallel planes through lattice points, labelled by Miller indices (hkl), spacing d_hkl between adjacent planes. Different families have different spacing and orientation. Diffraction selects planes oriented correctly to reflect constructively.

Electrons and neutrons also diffract from crystals, electron wavelength picometres at microscope voltages, neutron wavelength near 0.1 nm for thermal neutrons. Each probe has strengths: X-rays scatter from electron clouds, neutrons from nuclei and magnetic moments, electrons strongly from thin specimens. Bragg geometry underlies all.

## Bragg's law

Treat lattice planes as partially reflecting mirrors spaced d apart. X-ray incident at grazing angle θ to the planes, note: θ measured from plane surface, not from normal, opposite convention to earlier optics angles. Ray reflecting from deeper plane travels extra path 2 d sin θ compared with ray from plane above. Constructive interference when extra path is whole wavelengths:

$$ 2 d sin θ = m λ,   m = 1, 2, 3, ... $$

This is **Bragg's law**. m is diffraction order, usually absorbed into plane indices, so first order from planes spacing d is main case. Detector angle in many instruments is 2θ, angle between incident and diffracted beam. Confusing θ with 2θ is the standard beginner error, factor two in angle, wrong d. State which angle every number uses.

Derivation check: θ here from plane. If planes are vertical and beam horizontal, θ near 0 means beam skims planes, path difference near 0. Increasing θ increases path difference. Maximum 2d at θ = 90°, beam perpendicular to planes, back-reflection geometry. Solutions require λ ≤ 2d for m = 1. For d = 0.20 nm, λ = 0.154 nm: sin θ = λ ÷ (2d) = 0.385, θ = 22.6°, detector 2θ = 45.3°. For d = 0.3135 nm, silicon (111) planes: sin θ = 0.154 ÷ 0.627 = 0.246, θ = 14.2°, 2θ = 28.4°, a famous silicon peak position with copper radiation. For large d = 1.0 nm, protein or layered material: sin θ = 0.077, θ = 4.4°, small-angle region. Large spacing diffracts to small angles. Inverse relationship again, same moral as slit: big structure, small angle.

## What a diffraction pattern tells you

Peak positions give plane spacings d through Bragg's law, hence unit cell dimensions and crystal symmetry. Peak intensities encode atom positions within unit cell: which atoms, where, how strongly they scatter. Peak widths encode crystallite size and strain: smaller crystals broaden peaks, Scherrer relation, size roughly inversely proportional to width. Missing peaks encode symmetry: systematic absences reveal lattice centring and screw axes. Full structure determination fits a model to positions and intensities, refining until calculated pattern matches measured. Phase problem, intensities give amplitudes but not phases directly, is central technical difficulty, solved by clever methods and computation, beyond this sprint.

**Powder diffraction**: specimen is many tiny crystals in random orientations. Each plane family finds some crystallites at Bragg angle, producing cones of diffracted X-rays, recorded as peaks versus 2θ. Pattern is fingerprint: identify mineral, drug polymorph, corrosion product, by matching peak positions and intensities to database. Quality control in cement, pharmaceuticals, mining uses this daily. **Single-crystal diffraction**: one crystal rotated in beam, spots in three dimensions, richer data, protein crystallography standard when crystals grow. **Laue method**: white X-ray beam, fixed crystal, spots from many wavelengths at once, orientation determination.

Amorphous material, glass, liquid, gives broad halos, not sharp peaks: short-range order only, range of spacings. Sharp peaks prove long-range periodicity. Broadening or disappearance on heating tracks phase transitions, melting, disordering.

## Worked interpretation

Unknown powder, copper Kα λ = 0.154 nm, strong peak at 2θ = 28.4°. Then θ = 14.2°, sin θ = 0.245, d = λ ÷ (2 sin θ) = 0.154 ÷ 0.490 = 0.314 nm. Matches silicon (111) or other materials with similar spacing; one peak never identifies uniquely. Full pattern, several peaks with relative intensities, does. Second peak at 2θ = 47.3°: θ = 23.65°, sin θ = 0.401, d = 0.154 ÷ 0.802 = 0.192 nm. Ratio d1 ÷ d2 ≈ 1.64, near √(8 ÷ 3) = 1.633, consistent with cubic silicon (111) and (220). Ratios test crystal system before absolute identification. That is pattern reasoning, not peak astrology.

Small-angle X-ray scattering, SAXS, extends to nanometre-to-micrometre structures: polymers, nanoparticles, pores, using very small angles. Wide-angle, WAXS, covers atomic spacing. Same physics, different d range, different instrument geometry.

## Safety and practical limits

X-rays are ionising radiation. Laboratory diffractometers are enclosed, interlocked, shielded instruments. Never defeat interlocks, never put hands in beam path, follow local radiation rules and training. This sprint gives no procedure for building X-ray sources. Calculation and interpretation only. That boundary is absolute.

Specimen limits: need crystalline order, enough material, radiation damage in proteins, preferred orientation distorting powder intensities, fluorescence background with some elements and copper radiation, iron-rich specimens fluoresce strongly. Choose wavelength, geometry, preparation to manage these. Synchrotron access solves intensity and tunability, adds competition for beamtime.

> **Misconception:** "Bragg diffraction is ordinary reflection off crystal surface, so surface polish determines pattern." Wrong. Reflection language is a model for constructive interference from many internal lattice planes. Signal comes from bulk periodic structure. A polished amorphous glass gives no sharp Bragg peaks. A rough powder of tiny crystals gives excellent pattern. Periodicity, not surface shine, is the requirement.

## Worked examples

**Example 1 — sodium chloride spacing.** NaCl lattice planes spacing d = 0.282 nm for a prominent family, λ = 0.154 nm. sin θ = 0.154 ÷ (2 × 0.282) = 0.273, θ = 15.8°, 2θ = 31.7°. Check λ ≤ 2d: 0.154 ≤ 0.564, yes.

**Example 2 — find d from peak.** Peak 2θ = 38.2°, λ = 0.154 nm. θ = 19.1°, sin θ = 0.327. d = 0.154 ÷ (2 × 0.327) = 0.235 nm. If someone mistakenly uses 2θ as θ: d_wrong = 0.154 ÷ (2 sin 38.2°) = 0.125 nm, about half. Factor errors announce themselves when compared with known structures.

**Example 3 — order and wavelength limit.** d = 0.10 nm, λ = 0.154 nm. m = 1 needs sin θ = 0.154 ÷ 0.20 = 0.77, θ = 50.4°, possible. m = 2 needs sin θ = 1.54, impossible. Small spacing planes appear only at high angle in first order, or not at all if d below λ ÷ 2 = 0.077 nm. Shorter wavelength, molybdenum 0.071 nm, accesses smaller d at moderate angles.

## Calculation exercises

1. d = 0.25 nm, λ = 0.154 nm. Find θ and 2θ for m = 1.
2. Peak 2θ = 44.7°, λ = 0.154 nm. Find d.
3. d = 0.40 nm. Longest λ that diffracts in m = 1? Angle for λ = 0.154 nm?
4. Molybdenum λ = 0.071 nm, d = 0.3135 nm silicon. Find 2θ. Compare copper result 28.4°.
5. Layered material d = 1.5 nm, λ = 0.154 nm. Find θ and 2θ. Which regime, SAXS or WAXS tendency?
6. Copper Kα energy: E in keV using E ≈ 1.24 keV·nm ÷ λ_nm. Verify near 8.0 keV.
7. Two peaks 2θ = 28.4° and 56.1°, λ = 0.154 nm. Find both d values and ratio. Suggest relation.
8. Crystal plane d = 0.060 nm, λ = 0.154 nm. Does m = 1 Bragg diffraction occur? What λ would place θ at 30°?

## Essay prompts

1. Derive Bragg's law from path difference, explaining angle convention difference from grating equation, and why detector reports 2θ.
2. Powder pattern identification is fingerprinting. Explain why full pattern beats single peak, how preferred orientation and amorphous content complicate matching, and one industrial decision depending on result.
3. Compare X-ray, neutron, and electron diffraction for: protein structure, magnetic ordering, thin-film surface. Match probe to question with wavelength and interaction reasons.

## Solutions

1. sin θ = 0.154 ÷ 0.50 = 0.308, θ = 17.9°, 2θ = 35.9°.
2. θ = 22.35°, sin θ = 0.380, d = 0.154 ÷ 0.760 = 0.203 nm.
3. Longest λ = 2d = 0.80 nm at θ = 90°. For λ = 0.154 nm: sin θ = 0.154 ÷ 0.80 = 0.193, θ = 11.1°, 2θ = 22.2°.
4. sin θ = 0.071 ÷ 0.627 = 0.113, θ = 6.5°, 2θ = 13.0°. Shorter λ, smaller angle for same d.
5. sin θ = 0.154 ÷ 3.0 = 0.0513, θ = 2.94°, 2θ = 5.88°. Small angle, SAXS tendency for nanometre spacing.
6. E ≈ 1.24 ÷ 0.154 ≈ 8.05 keV.
7. First d = 0.314 nm from text. Second: θ = 28.05°, sin θ = 0.470, d = 0.154 ÷ 0.940 = 0.164 nm. Ratio ≈ 1.92, near 2, suggesting second peak is higher-order or related planes with about half spacing, silicon (111) and (311) family check would use full indexing.
8. sin θ = 0.154 ÷ 0.120 = 1.28, impossible. No Bragg peak. For θ = 30°, λ = 2 d sin 30° = 2 × 0.060 × 0.50 = 0.060 nm.

## Summary

X-ray diffraction uses λ near atomic spacing, about 0.154 nm for copper Kα, with crystals as three-dimensional gratings. Bragg's law 2 d sin θ = m λ, θ from lattice planes, detector angle 2θ, converts peak positions to plane spacings. Intensities encode atom positions, widths encode crystallite size and strain, absences encode symmetry. Powder patterns fingerprint materials; single-crystal data determine structures; amorphous matter gives broad halos. Ionising radiation demands enclosed, interlocked instruments and trained operation.

**What you can now do:** apply Bragg's law both ways, avoid θ versus 2θ errors, estimate accessible spacing range, read powder peaks as spacings and ratios, and state what positions, intensities, and widths each reveal.

Forward link: diffraction now spans slit to crystal. Next nodes build on wave optics toward polarisation, coherence, and quantum ideas where wave behaviour of matter itself becomes central.
