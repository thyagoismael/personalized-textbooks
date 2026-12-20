# Topic 2 — Cubic and Close-Packed Structures

Most elemental metals, and a large share of all inorganic solids, adopt one of a handful of structures. This topic examines the important ones — simple cubic, body-centred cubic, face-centred cubic, hexagonal close-packed, and the diamond network — through three quantitative lenses: coordination number (how many nearest neighbours each atom has), nearest-neighbour distance in terms of the lattice parameter, and atomic packing fraction (what fraction of space the atoms, modelled as touching hard spheres, actually fill). These three numbers explain a surprising amount of materials behaviour, from why metals deform easily to why silicon is mostly empty space.

## The three cubic structures

In **simple cubic** (sc), atoms sit at cube corners only, touching along the cube edges: the atomic radius is r = a/2, each atom has 6 neighbours (along ±x, ±y, ±z), and there is 1 atom per cell. The packing fraction is the sphere volume divided by the cell volume:

$$ APF_{sc} = (4/3)π r^{3} / a^{3} = π/6 ≈ 0.524 $$

Barely half of space is filled. Almost no element adopts this structure — polonium is the standard exception — because atoms generally gain energy by acquiring more neighbours.

In **body-centred cubic** (bcc), an extra atom sits at the cube centre, touching all eight corners along the body diagonals. The body diagonal has length √3 a and spans four radii (corner–centre–corner), so r = √3 a/4. Each atom has 8 nearest neighbours, there are 2 atoms per cell, and

$$ APF_{bcc} = 2 × (4/3)π (√3 a/4)^{3} / a^{3} = π√3/8 ≈ 0.680 $$

Iron at room temperature, tungsten, chromium, and the alkali metals are bcc. Note the second-nearest neighbours: 6 atoms at distance a, only about 15 percent farther than the nearest at (√3/2)a = 0.866a. That near-degeneracy matters for bcc elasticity and phase stability.

In **face-centred cubic** (fcc), atoms occupy corners and face centres, touching along face diagonals of length √2 a = 4r, so r = a/(2√2). Each atom has 12 nearest neighbours — the maximum possible for equal spheres — there are 4 atoms per cell, and

$$ APF_{fcc} = 4 × (4/3)π (a/(2√2))^{3} / a^{3} = π/(3√2) ≈ 0.740 $$

Copper, aluminium, gold, silver, nickel, and lead are fcc. The value 0.740 is the densest possible packing of equal spheres, a result Kepler conjectured in 1611 and proved only in 1998. Fcc can be visualised as stacking close-packed atomic layers in the sequence ABCABC…, where each layer nestles into the hollows of the previous one.

## Hexagonal close packing and stacking

The alternative stacking of close-packed layers is ABAB…, giving **hexagonal close-packed** (hcp): magnesium, titanium, zinc, and cobalt. Ideal hcp has the same coordination (12) and packing fraction (0.740) as fcc; the two differ only in layer sequence. The hcp conventional cell is a hexagonal prism with lattice parameters a (in-plane) and c (stacking axis); ideal geometry requires c/a = √(8/3) = 1.633. Real metals deviate: magnesium has c/a = 1.624, nearly ideal, while zinc has 1.856, signalling that the hard-sphere picture is incomplete and electronic effects distort the packing.

Stacking errors are cheap in close-packed metals because ABC and ABAB are so similar in energy. A single misplaced layer is a **stacking fault**, and the energy per unit area of such a fault — the stacking-fault energy, ranging from about 20 mJ/m^{2} in silver to 160 mJ/m^{2} in aluminium — controls how dislocations dissociate and hence how the metal work-hardens (Topic 8). Cobalt even switches between hcp and fcc with temperature, the two structures separated by a tiny energy difference.

## Diamond and zinc blende: covalent networks

Silicon, germanium, and carbon (as diamond) adopt the **diamond structure**: an fcc lattice with a two-atom basis at (0, 0, 0) and (1/4, 1/4, 1/4). Each atom bonds tetrahedrally to 4 neighbours at distance (√3/4)a; for silicon, a = 5.431 Å gives a bond length of 2.35 Å. The packing fraction, treating atoms as touching spheres of radius (√3/8)a with 8 atoms per cell, is

$$ APF_{diamond} = π√3/16 ≈ 0.340 $$

Only a third of space is filled. This openness is the price of directional covalent bonding: four strong, well-aimed bonds beat twelve weak contacts. Replace the two identical atoms by two different species — gallium arsenide, zinc sulfide — and you get the **zinc blende** structure, the backbone of optoelectronics. The openness has a famous consequence: ice (also a tetrahedral network) is less dense than liquid water, and silicon expands on freezing too, which is why it is cast, not moulded, in some processes.

## Ionic structures and radius ratio

Ionic crystals pack oppositely charged ions to maximise unlike neighbours while keeping like ions apart. Sodium chloride is fcc-based: Cl^{-} ions form an fcc arrangement with Na^{+} in all octahedral holes, equivalently an fcc lattice with a two-ion basis; each ion has 6 neighbours of the opposite kind. Caesium chloride has 8-fold coordination, simple cubic lattice with a two-ion basis. Zinc blende gives 4-fold coordination. Which structure forms correlates with the **radius ratio** r_{+}/r_{-}: roughly, above 0.732 eightfold coordination is geometrically comfortable, 0.414–0.732 favours sixfold, 0.225–0.414 fourfold. For NaCl, r(Na^{+}) = 1.02 Å and r(Cl^{-}) = 1.81 Å give ratio 0.56, correctly predicting sixfold coordination. The rule is a guide, not a law — covalency and polarisability bend it — but it captures the geometric core of ionic packing.

Coordination also links structure to properties. Twelve-coordinate fcc metals have many slip systems and are typically ductile. Eight-coordinate bcc metals show a ductile-to-brittle transition at low temperature, a fact of grim historical importance in steel structures. Four-coordinate covalent networks are hard and brittle. Structure is not bookkeeping; it is destiny, at least until defects intervene.

> **Misconception:** Face-centred cubic is "denser" than body-centred cubic in the sense that fcc metals are always denser materials. The packing fraction compares equal spheres; real density also depends on atomic mass and radius. Tungsten (bcc) has density 19.3 g/cm^{3}, far above aluminium (fcc) at 2.70 g/cm^{3}, because tungsten atoms are heavy. Packing fraction tells you how efficiently a given atom fills space, not how much mass a cubic centimetre contains. A related error: quoting APF = 0.740 for an fcc alloy whose atoms have very different sizes — the equal-sphere derivation no longer applies.

## Worked examples

**Example 1 — Atomic radius of copper.** Copper is fcc with a = 3.615 Å. Touching along the face diagonal: r = a/(2√2) = 3.615/2.828 = 1.278 Å. The nearest-neighbour distance is 2r = 2.556 Å. Check density: 4 atoms of 63.55 g/mol in (3.615 × 10^{-8} cm)^{3} gives 8.93 g/cm^{3}, as in Topic 1. If copper were forced into simple cubic with the same atomic radius, a would be 2r = 2.556 Å with 1 atom per cell, giving density 63.55/(6.022 × 10^{23} × (2.556 × 10^{-8})^{3}) = 6.32 g/cm^{3} — the 0.524/0.740 packing ratio made concrete.

**Example 2 — Iron, bcc to fcc.** Iron is bcc at room temperature (a = 2.866 Å) and transforms to fcc at 912 °C (a = 3.647 Å at that temperature). Bcc volume per atom: a^{3}/2 = 23.54/2 = 11.77 Å^{3}. Fcc volume per atom: a^{3}/4 = 48.5/4 = 12.13 Å^{3}. Despite fcc's better packing fraction, the fcc phase here occupies more volume per atom because thermal expansion and the larger effective atomic size at high temperature outweigh the packing gain. This is why steel contracts or expands measurably at the transformation, an effect exploited and feared in heat treatment. (At equal atomic radius, fcc would win by the ratio 0.680/0.740, about 8 percent denser.)

**Example 3 — Interstitial holes.** The fcc structure has octahedral holes (6 neighbours) at edge centres and the body centre — 4 per cell, one per atom — and tetrahedral holes (4 neighbours), 8 per cell. The largest sphere fitting an octahedral hole has radius 0.414r; a tetrahedral hole, 0.225r. For iron (r ≈ 1.24 Å in bcc; fcc iron r = 3.647/(2√2) = 1.29 Å), the fcc octahedral hole radius is 0.53 Å, comfortably larger than a carbon atom's effective radius of about 0.7 Å only with some lattice distortion — which is precisely why carbon dissolves far better in fcc iron (austenite, up to 2.1 weight percent) than in bcc iron (ferrite, 0.02 percent), the foundation of steelmaking.

## Exercises

1. Derive the bcc packing fraction π√3/8 from r = √3 a/4 and 2 atoms per cell, and evaluate it numerically.
2. Aluminium is fcc, a = 4.050 Å, M = 26.98 g/mol. Find its atomic radius, nearest-neighbour distance, and density.
3. Tungsten is bcc, a = 3.165 Å, M = 183.84 g/mol. Find its density and atomic radius.
4. Magnesium is hcp with a = 3.209 Å, c = 5.211 Å. Compute c/a, compare with ideal, and find the in-plane nearest-neighbour distance.
5. A hypothetical metal has atomic radius 1.40 Å and molar mass 90 g/mol. Compute its density if (a) fcc, (b) bcc, assuming the radius is unchanged.
6. Diamond carbon has a = 3.567 Å. Find the C–C bond length, the density (M = 12.011 g/mol, 8 atoms per cell), and compare with graphite's 2.26 g/cm^{3}.

### Solutions

1. APF = 2 × (4/3)π(√3 a/4)^{3}/a^{3} = (8π/3) × (3√3/64) = (24√3 π)/(192) = π√3/8 = 3.1416 × 1.732/8 = 0.680.
2. r = 4.050/2.828 = 1.432 Å; nearest neighbour 2.864 Å. Density: mass 4 × 26.98/6.022 × 10^{23} = 1.792 × 10^{-22} g; volume (4.050 × 10^{-8})^{3} = 6.643 × 10^{-23} cm^{3}; ρ = 2.70 g/cm^{3}.
3. Mass per cell = 2 × 183.84/6.022 × 10^{23} = 6.105 × 10^{-22} g; volume = (3.165 × 10^{-8})^{3} = 3.171 × 10^{-23} cm^{3}; ρ = 19.25 g/cm^{3}. r = √3 × 3.165/4 = 1.370 Å.
4. c/a = 5.211/3.209 = 1.624, within 0.6 percent of ideal 1.633. In-plane nearest neighbours touch along a: distance 3.209 Å, radius 1.605 Å.
5. (a) Fcc: a = 2√2 r = 3.960 Å; ρ = 4 × 90/(6.022 × 10^{23} × (3.960 × 10^{-8})^{3}) = 5.978 × 10^{-22}/6.210 × 10^{-23} = 9.63 g/cm^{3}. (b) Bcc: a = 4r/√3 = 3.233 Å; ρ = 2 × 90/(6.022 × 10^{23} × (3.233 × 10^{-8})^{3}) = 2.989 × 10^{-22}/3.379 × 10^{-23} = 8.85 g/cm^{3}. Ratio 9.63/8.85 = 1.088 = 0.740/0.680, as expected.
6. Bond length = (√3/4) × 3.567 = 1.545 Å. Density: 8 × 12.011/6.022 × 10^{23} = 1.596 × 10^{-22} g over (3.567 × 10^{-8})^{3} = 4.536 × 10^{-23} cm^{3}, giving 3.52 g/cm^{3} — much denser than graphite despite the open network, because graphite's layers are far apart.

## Essay prompts

1. Fcc and hcp have identical coordination and packing fraction, yet metals choose one or the other and behave differently. Explain what distinguishes them, and how stacking-fault energy connects the distinction to mechanical behaviour.
2. Silicon fills only 34 percent of space with touching spheres, yet it is a strong, high-melting solid. Reconcile these facts, and discuss one technological consequence of the diamond network's openness.
