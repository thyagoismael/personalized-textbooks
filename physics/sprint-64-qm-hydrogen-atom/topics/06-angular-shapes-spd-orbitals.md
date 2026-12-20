# Topic 6 — Angular Shapes: s, p, and d Orbitals

Carbon forms four bonds pointing to the corners of a tetrahedron, angle 109.5°. Water bends at 104.5°. Those angles are not in the hydrogen atom alone, but their raw material is: directional p orbitals with lobes along axes and nodal planes between them. Chemistry's geometry starts with the angular functions Y(θ, φ) from Topic 2. This topic draws them in words and numbers, carefully, because orbital pictures are the most misread diagrams in science.

## s orbitals: no direction

For l = 0, Y is constant. The cloud depends only on r. **s orbitals** are spherically symmetric: same density in every direction at given radius. 1s is a ball-like cloud fading outward. 2s adds a radial node, an inner sphere of cloud, a zero-density spherical surface at 2 a₀, then an outer shell of cloud. 3s has two radial nodes, three radial regions. Sign of ψ alternates between regions. Density |ψ|^2 does not show sign. Phase, the sign here, matters when orbitals overlap and interfere in bonding, constructive where signs match, destructive where they oppose. A density picture alone hides that. Ask for phase shading in any serious orbital diagram.

Spherical symmetry has a consequence: an s electron has zero orbital angular momentum, Topic 7, and its cloud exerts and feels spherically averaged forces. In many-electron atoms, s electrons penetrate to the nucleus, Topic 5, and screen other electrons in a roughly spherical way. They are the penetrating, tightly bound, directionless part of the atom.

## p orbitals: one nodal plane

For l = 1 there are three states. Real combinations give **p orbitals** labelled p_x, p_y, p_z, each with two lobes along one axis and a **nodal plane** through the nucleus perpendicular to that axis. p_z is proportional to cos θ: positive lobe above the xy-plane, negative below, zero in the plane. p_x is proportional to sin θ cos φ, lobes along ±x, nodal plane x = 0. p_y likewise along y. The three are identical shapes rotated 90° apart. In an isolated atom no axis is preferred, so p_x, p_y, p_z are degenerate, and the m = 0, ±1 description and the x, y, z description are equivalent choices of basis. Put the atom in a molecule or a crystal and the environment picks directions. Then the choice stops being arbitrary. Directionality is latent in the atom, activated by surroundings.

Each p orbital has angular node count l = 1, the nodal plane. Density is zero in that plane and at the nucleus. Lobes are not two separate electrons or two containers. One electron in p_z has probability in both lobes, with opposite phase. A position measurement finds it in one lobe or the other, never split. Bonding uses the phase: a p lobe pointing at a neighbour overlaps strongly, head-on, forming sigma bonds. Side-on overlap of parallel p orbitals forms pi bonds, weaker, the second bond in double bonds. Graphene, benzene, and every polymer backbone run on this geometry. An engineer choosing materials is, at root, choosing orbital overlaps.

## d and f orbitals: more nodes, more directions

For l = 2, five **d orbitals** exist. Four have four lobes in a plane with two nodal planes, cloverleaf patterns: d_xy, d_xz, d_yz with lobes between axes, and d_x2−y2 with lobes along x and y axes. The fifth, d_z2, is different: two lobes along z plus a torus, a doughnut ring, in the xy-plane, with two conical nodal surfaces. All five are degenerate in a free atom. In an octahedral crystal or complex, surrounding charges point along axes, so d orbitals with lobes along axes, d_x2−y2 and d_z2, are repelled more and rise in energy, while between-axes orbitals drop. That crystal-field splitting, typically 1 eV to 3 eV, sets colours of transition-metal compounds, magnetism, and catalytic activity. Rust colour, haemoglobin oxygen binding, and many pigments are d-orbital splitting made visible. The free-atom degeneracy is the starting point, the environment does the splitting, and the size of splitting against pairing energy decides high-spin or low-spin behaviour.

For l = 3, seven **f orbitals** have still more angular nodes, complex shapes, and in lanthanides they are buried inside filled outer shells, shielded, weakly bonding, which is why rare-earth chemistry is similar across the series and separation is hard. Their magnetism and optical transitions still matter: neodymium magnets, erbium-doped fibre amplifiers at 1550 nm, the telecom wavelength from earlier sprints, rely on f-electron transitions shielded enough to stay sharp in glass. Shielded does not mean useless. It means narrow lines and strong magnetism.

Node counting remains the check: angular nodes = l. s: none. p: one plane. d: two planes or cones. f: three. Total nodes n − 1. A picture labelled 3d must show two angular nodes and no radial node. A picture labelled 4d must show two angular and one radial node. Verify before believing.

## Phase, overlap, and what pictures omit

Orbital diagrams usually draw a contour surface enclosing a chosen probability, 90% say, shaded by phase sign. They omit the radial tail, the inner nodes if the contour is opaque, and the fact that the electron is not on the surface. Used with those warnings, they are powerful: they predict bond direction, symmetry, and which overlaps vanish by symmetry. **Symmetry-forbidden overlap** is exact: an s orbital overlapping a p_x orbital centred at the same point integrates to zero, positive and negative lobes cancel. Whole reaction rules, spectroscopy selection rules from Topic 4, and band structures in solids rest on such cancellations. When an integral vanishes by symmetry, no amount of engineering effort makes it nonzero. Change the symmetry or change the process.

> **Misconception:** "The two lobes of a p orbital are where two electrons sit, one in each lobe." Wrong. One p orbital holds up to two electrons by Pauli, but a single electron's cloud spans both lobes, and two electrons in the same orbital share the same spatial cloud with opposite spins. Lobes are regions of one wavefunction separated by a nodal plane, not seats. Confusing lobes with electrons breaks every configuration count in Topic 8.

## Worked examples

**Example 1 — identifying an orbital.** A state has n = 4, one radial node, two angular nodes. Angular nodes give l = 2. Radial nodes n − l − 1 = 4 − 2 − 1 = 1. Consistent. It is a 4d orbital. Capacity of the subshell: 10 electrons. In hydrogen its energy is −13.6/16 = −0.85 eV, same as 4s, 4p, 4f.

**Example 2 — p_z density at angles.** Density proportional to cos^2 θ. At θ = 0°, along z: maximum, factor 1. At θ = 60°: cos^2 = 0.25, quarter of maximum at same r. At θ = 90°: zero, nodal plane. A detector at fixed r scanning angle sees that pattern. Numbers, not just a dumbbell sketch.

**Example 3 — overlap cancellation.** Overlap of s, constant angular factor, with p_z, proportional to cos θ, over a sphere: integral of cos θ over θ from 0 to π with weight sin θ. Substitute u = cos θ, integral of u from −1 to 1 equals zero. Positive lobe cancels negative. Symmetry forbids s-p_z mixing in a spherically symmetric atom. In a molecule with a chosen axis, symmetry lowers and mixing appears. The integral tells you when.

## Calculation exercises

1. State angular node count, radial node count, and subshell capacity for 2p, 3d, 4f, 5s.
2. p_x density is proportional to sin^2 θ cos^2 φ. Evaluate the angular factor on the +x axis, +y axis, and +z axis. Confirm the nodal plane.
3. A d orbital picture shows four lobes along the x and y axes. Name it, give l, m possibilities in general terms, and state where its nodal planes lie.
4. Why are p_x, p_y, p_z degenerate in free hydrogen but not necessarily in a molecule? Answer using symmetry, and give an energy-scale estimate for splitting in a chemical environment, order of magnitude only.
5. Count total nodes for 4p and split into radial and angular. Sketch in words where zeros occur.
6. The 3d subshell in hydrogen has energy −1.51 eV. In a transition-metal complex, crystal-field splitting is 2.0 eV. Compare scales and state which determines colour, roughly what wavelength 2.0 eV corresponds to.
7. Show by symmetry reasoning, no integration, that overlap of p_x with p_y on the same centre vanishes. Hint: reflect x to −x.
8. Carbon valence orbitals are 2s and 2p. Estimate radial peak of 2p as 4 a₀ in nanometres. Compare with carbon-carbon bond length near 0.154 nm and comment on overlap.

## Essay prompts

1. Orbital pictures are models with omissions. List three things a standard contour diagram hides, and how each omission can mislead a student or engineer.
2. Explain how free-atom degeneracy plus environmental splitting produces colour in transition-metal compounds. Include d-orbital orientation relative to ligands and a photon energy estimate.
3. Hybridization predicts tetrahedral carbon. Argue for and against treating sp3 hybrids as physically real, using superposition and total molecular energy.

## Solutions

1. 2p: angular 1, radial 0, capacity 6. 3d: angular 2, radial 0, capacity 10. 4f: angular 3, radial 0, capacity 14. 5s: angular 0, radial 4, capacity 2.
2. +x axis: θ = 90°, φ = 0°, factor 1. +y axis: φ = 90°, cos φ = 0, factor 0. +z axis: θ = 0°, sin θ = 0, factor 0. Nodal plane is x = 0, containing y and z axes. Correct for p_x.
3. d_x2−y2. l = 2. Nodal planes are the diagonal planes x = y and x = −y, between the lobes.
4. Free atom is spherically symmetric, no preferred axis, rotations map p_x to p_y to p_z, same energy. Molecule or crystal breaks spherical symmetry, directions relative to neighbours differ, energies split by amounts comparable to bonding, roughly 0.1 eV to a few eV.
5. 4p: total nodes 3. Angular 1, nodal plane. Radial 2, nodal spheres at two radii. Density zero on plane and on both spheres.
6. Splitting 2.0 eV exceeds hydrogen 3d binding magnitude 1.51 eV in scale comparison, though systems differ. Wavelength for 2.0 eV: 1240/2.0 = 620 nm, orange-red absorption, complementary colour observed. Crystal-field splitting sets visible colour.
7. Under x → −x, p_x changes sign, p_y does not. Product changes sign, integral over symmetric space equals its own negative, so it is zero.
8. 4 a₀ = 0.212 nm. Bond length 0.154 nm is smaller, so neighbouring carbon clouds overlap substantially at bonding distance. Overlap is not a small correction. It is the bond.

## Summary

Angular functions give shape and direction. s orbitals are spherical, no angular nodes. p orbitals have one nodal plane and two lobes along x, y, or z. d orbitals, five in number, have two angular nodes, cloverleaf or d_z2 forms. f orbitals, seven, have three angular nodes and are often shielded. Phase sign matters for overlap and bonding. Free-atom degeneracy among orientations is lifted by molecular or crystal environments, producing bond geometry, crystal-field splitting, colour, and magnetism. Symmetry can forbid overlap exactly.

**What you can now do:** identify orbitals from node counts, describe s, p, d, f shapes and nodal surfaces, compute angular density factors, and explain degeneracy lifting and symmetry-forbidden overlap.

Forward link: Topic 7 quantifies the angular momentum behind l and m, including space quantization and spin.
