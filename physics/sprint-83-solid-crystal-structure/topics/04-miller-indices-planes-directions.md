# Topic 4 — Miller Indices: Planes and Directions

Crystals cleave along particular planes, slip along particular directions, grow fastest along particular axes, and diffract from particular families of atomic planes. To talk about any of this precisely, crystallography uses **Miller indices**: compact integer labels for directions and planes, defined relative to the conventional cell. This topic defines them, shows how to compute interplanar spacings and angles, and connects the labels to physical behaviour — cleavage, slip, and texture.

## Directions: [uvw]

A direction is specified by the components of a vector along the cell axes, reduced to the smallest integers and written in square brackets: [uvw]. The vector u**a** + v**b** + w**c** points along [uvw]; negative components carry a bar, written here with a minus sign, e.g. [1-10]. Thus [100] is the x-axis direction, [110] the face diagonal, [111] the body diagonal. A family of symmetry-equivalent directions is written with angle brackets: ⟨110⟩ in a cubic crystal comprises [110], [101], [011], [1-10], and all sign and permutation variants — twelve directions in total (six axes, two senses each, though as slip directions the senses pair up). In cubic crystals, and only in cubic crystals, the direction [hkl] is perpendicular to the plane (hkl) defined below. In lower-symmetry systems this fails, a trap for the unwary.

## Planes: (hkl)

A plane is labelled by the reciprocals of its intercepts with the cell axes, cleared of fractions to the smallest integers, in round brackets: (hkl). The procedure: find where the plane cuts the a, b, c axes in units of the lattice parameters; take reciprocals; multiply through to integers. A plane cutting the axes at 1, 1, ∞ (parallel to c) has reciprocals 1, 1, 0: it is (110). A plane cutting at 1/2, 1, 1/3 has reciprocals 2, 1, 3: (213). A plane parallel to an axis has intercept ∞ and index 0. The family of equivalent planes is {hkl}: in cubic, {100} is the six cube faces (three orientations, both senses), {111} the eight octahedral planes (four orientations), {110} twelve planes (six orientations).

Why reciprocals? Because the physically important quantity is the spacing between parallel planes, and reciprocals make spacing simple. The set of lattice planes (hkl) is the set of parallel planes, equally spaced by d_{hkl}, that together pass through every lattice point. The plane nearest the origin intercepts the axes at a/h, b/k, c/l. Larger indices mean planes that cut the axes sooner — more closely spaced planes. For a cubic crystal of lattice parameter a,

$$ d_{hkl} = a / √(h^{2} + k^{2} + l^{2}) $$

so d_{100} = a, d_{110} = a/√2 = 0.707a, d_{111} = a/√3 = 0.577a, d_{200} = a/2. Note that (200) planes are parallel to (100) but with half the spacing: the (200) family includes planes halfway between the (100) planes, which in an fcc crystal pass through the face-centre atoms. Miller indices are not reduced by common factors when describing diffraction, precisely because (100) and (200) are physically distinct plane families with different spacings — although as pure orientations they coincide.

For non-cubic systems the formula generalises through the reciprocal lattice (Topic 5): 1/d^{2} is a quadratic form in h, k, l with coefficients from the cell geometry. For orthorhombic,

$$ 1/d^{2} = h^{2}/a^{2} + k^{2}/b^{2} + l^{2}/c^{2} $$

and for hexagonal, using four-index Miller–Bravais notation (hkil) with i = −(h + k) to respect the sixfold symmetry,

$$ 1/d^{2} = (4/3)(h^{2} + hk + k^{2})/a^{2} + l^{2}/c^{2} $$

## Angles and planar density

The angle φ between planes (h_{1}k_{1}l_{1}) and (h_{2}k_{2}l_{2}) in a cubic crystal follows from the angle between their normals [h_{1}k_{1}l_{1}] and [h_{2}k_{2}l_{2}]:

$$ cos φ = (h_{1}h_{2} + k_{1}k_{2} + l_{1}l_{2}) / (√(h_{1}^{2}+k_{1}^{2}+l_{1}^{2}) √(h_{2}^{2}+k_{2}^{2}+l_{2}^{2})) $$

Between (111) and (100): cos φ = 1/√3, φ = 54.74°. Between distinct {111} planes, e.g. (111) and (1-11): cos φ = (1 − 1 + 1)/3 = 1/3, φ = 70.53° — the tetrahedral angle, familiar from diamond bonding and from the geometry of {111} cleavage in silicon wafers.

**Planar density** — atoms per unit area in a plane — and **linear density** — atoms per unit length along a direction — quantify how crowded a plane or direction is. Close-packed planes have the highest planar density and usually dominate surface energy, cleavage, and slip. In fcc, {111} planes are the close-packed layers of Topic 2; slip occurs on {111} planes along ⟨110⟩ directions, giving 4 planes × 3 directions = 12 slip systems, the geometric root of fcc ductility. In bcc, slip directions are ⟨111⟩ (the close-packed direction, corner to body centre) on {110}, {112}, or {123} planes. Diamond-structure silicon cleaves on {111}, the planes across which the fewest bonds per unit area must be cut.

## Texture and orientation

A polycrystal whose grains share a preferred orientation is **textured**. Rolled sheet metal, drawn wire, and vapour-deposited films all develop texture, described by stating which crystallographic direction aligns with the processing direction: a ⟨111⟩ fibre texture in a film means most grains have a ⟨111⟩ axis normal to the substrate. Texture makes properties directional — magnetic steel for transformer cores is textured so the easy magnetisation direction ⟨100⟩ of iron aligns with the flux path, cutting energy losses substantially. Miller indices are the language in which all of this is specified on engineering drawings and datasheets.

Surfaces deserve a final word. Cutting a crystal exposes a plane (hkl), and the exposed atoms have fewer neighbours than bulk atoms, so each orientation carries a surface energy. Low-index, densely packed planes generally have the lowest surface energy and dominate equilibrium crystal shapes — the Wulff construction — which is why fcc crystallites facet on {111} and {100}, and why a catalyst nanoparticle's shape, and hence its activity, can be tuned by favouring one facet family over another. Stepped surfaces, cut at a small angle to a low-index plane, consist of terraces separated by atomic steps whose spacing is set by the miscut angle; they are workhorses of surface science and crystal growth.

> **Misconception:** The (100) and (200) planes are the same thing with indices doubled. As orientations, yes; as plane families, no. The (200) family has half the spacing and includes additional planes. In diffraction this is decisive: an fcc crystal shows a (200) reflection but no (100) reflection, because the face-centre atoms scatter exactly out of phase for (100). Reducing indices by common factors destroys physical information. A second error is assuming [hkl] is normal to (hkl) in general — true only for cubic (and, with care, for the c-axis in hexagonal and tetragonal systems).

## Worked examples

**Example 1 — Spacings in silicon.** Silicon, a = 5.431 Å. d_{111} = 5.431/√3 = 3.135 Å; d_{220} = 5.431/√8 = 1.920 Å; d_{400} = 5.431/4 = 1.358 Å. These are the spacings that appear in the silicon powder diffraction pattern (Topic 6): with copper Kα radiation, λ = 1.5406 Å, Bragg's law gives 2θ = 28.44° for (111) — the strongest line, and a fingerprint of silicon in any diffractometer.

**Example 2 — Planar density of fcc (111) versus (100).** Take copper, a = 3.615 Å, r = 1.278 Å. The (100) plane: the square face of area a^{2} = 13.07 Å^{2} contains 4 corners × 1/4 + 1 face centre = 2 atoms, so planar density = 2/13.07 = 0.153 atoms/Å^{2}. The (111) plane: within the conventional cell it cuts a triangle of side √2 a = 5.113 Å and area (√3/4)(5.113)^{2} = 11.32 Å^{2}, containing 3 corners × 1/6 + 3 edge atoms × 1/2 = 0.5 + 1.5 = 2 atoms, giving 2/11.32 = 0.177 atoms/Å^{2}. The (111) plane is about 15 percent more densely packed — it is the close-packed plane, has the lowest surface energy, and dominates the facets of copper crystallites.

**Example 3 — Direction of a Burgers vector.** In fcc metals the slip (Burgers) vector is (a/2)⟨110⟩, the vector from a corner atom to the nearest face-centre atom. Its magnitude is (a/2)√2 = a/√2; for aluminium, a = 4.050 Å, so |b| = 2.864 Å, equal to the nearest-neighbour distance, as expected. In bcc the Burgers vector is (a/2)⟨111⟩ with magnitude (a/2)√3; for iron, a = 2.866 Å, |b| = 2.482 Å, again the nearest-neighbour distance. Dislocations prefer the shortest lattice translation vector, because their elastic energy scales as |b|^{2} (Topic 8).

## Exercises

1. A plane intercepts the axes at a/2, b/3, ∞. Give its Miller indices. Another plane intercepts at 2a, −b, c/2 (in a cubic crystal): indices?
2. For a cubic crystal with a = 4.00 Å, compute d_{110}, d_{111}, d_{211}, and d_{220}.
3. Compute the angle between the (110) and (111) planes in a cubic crystal, and between the directions [110] and [111].
4. Count the distinct orientations in the cubic families {100}, {110}, {111}, and the distinct direction axes in ⟨100⟩, ⟨110⟩, ⟨111⟩.
5. An orthorhombic crystal has a = 4 Å, b = 5 Å, c = 6 Å. Compute d_{110}, d_{101}, d_{011}, and d_{111}.
6. Compute the linear density (atoms per ångström) along [110] and [100] in fcc copper (a = 3.615 Å), counting shared atoms correctly.

### Solutions

1. Intercepts 1/2, 1/3, ∞; reciprocals 2, 3, 0: (230). Second: intercepts 2, −1, 1/2; reciprocals 1/2, −1, 2; multiply by 2: (1-24).
2. d_{110} = 4/√2 = 2.828 Å; d_{111} = 4/√3 = 2.309 Å; d_{211} = 4/√6 = 1.633 Å; d_{220} = 4/√8 = 1.414 Å.
3. cos φ = (1 + 1 + 0)/(√2 √3) = 2/√6 = 0.816, φ = 35.26°. In cubic crystals the direction [hkl] is normal to (hkl), so the angle between directions [110] and [111] is the same 35.26°.
4. {100}: 3 orientations; {110}: 6; {111}: 4. ⟨100⟩: 3 axes; ⟨110⟩: 6 axes; ⟨111⟩: 4 axes. (Counting both senses doubles the direction counts; plane families conventionally count orientations.)
5. 1/d_{110}^{2} = 1/16 + 1/25 = 0.1025, d = 3.124 Å. 1/d_{101}^{2} = 1/16 + 1/36 = 0.0903, d = 3.328 Å. 1/d_{011}^{2} = 1/25 + 1/36 = 0.0678, d = 3.841 Å. 1/d_{111}^{2} = 0.0625 + 0.0400 + 0.0278 = 0.1303, d = 2.771 Å.
6. Along [110], the repeat segment is the face diagonal, length √2 a = 5.113 Å, containing 2 end atoms × 1/2 + 1 face-centre atom = 2 atoms: linear density 2/5.113 = 0.391 atoms/Å. Along [100], segment length a = 3.615 Å containing 2 × 1/2 = 1 atom: 0.277 atoms/Å. The ⟨110⟩ direction is the close-packed row, about 41 percent denser.

## Essay prompts

1. Explain why Miller indices use reciprocals of intercepts, connecting the definition to interplanar spacing and to the reciprocal lattice. Why must (100) and (200) be distinguished?
2. Fcc metals are ductile, hcp metals often less so, and silicon cleaves on {111}. Explain all three facts using slip systems, planar densities, and bond geometry.
