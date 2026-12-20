# Topic 2 — Nuclear Size, Density, and Shape

How big is a nucleus, and how is its matter distributed? The answers, established by scattering experiments beginning with Rutherford's alpha-particle work in 1911, are strikingly simple. Nuclei behave approximately like drops of incompressible fluid: add more nucleons and the volume grows in direct proportion, so the density stays nearly constant from carbon to uranium. That one fact — constant density — underlies the liquid-drop model of Topic 5, explains why the strong force must saturate (Topic 4), and sets the scale for every nuclear calculation.

## Measuring nuclear size

Rutherford fired alpha particles (helium-4 nuclei) at thin gold foil and found that a small fraction bounced back at large angles. Only a tiny, massive, charged center could deflect them so strongly. From the scattering pattern he estimated the gold nucleus to be smaller than about 10⁻¹⁴ m — already a hundred thousand times smaller than the atom.

Modern measurements are more precise and use several probes. High-energy electrons scatter from the charge distribution of the nucleus; the diffraction pattern of the scattered electrons reveals the charge radius and how charge is distributed with radius. Muonic atoms, in which a muon (207 times heavier than an electron) orbits close to the nucleus, are sensitive to nuclear size through their X-ray spectra. Alpha decay lifetimes and nuclear reaction cross sections probe the matter distribution, including neutrons, which electrons barely see.

The results fit a simple formula. The radius of a nucleus with mass number A is approximately

$$ R ≈ r₀ A^(1/3), \qquad r₀ ≈ 1.2 \text{ fm} $$

where 1 fm (femtometre, also called a fermi) is 10⁻¹⁵ m. For iron-56, A^(1/3) = 3.83, so R ≈ 4.6 fm. For uranium-238, A^(1/3) = 6.20, so R ≈ 7.4 fm. Even the heaviest nucleus is under 15 fm across — about 1/10,000 of an atomic diameter. The formula is approximate: r₀ ranges roughly from 1.1 to 1.3 fm depending on the nucleus and on whether charge or matter radius is measured, and very light nuclei such as the deuteron are more diffuse. The proton itself has a charge radius of 0.84 fm, so r₀ = 1.2 fm means nucleons in a nucleus are packed with center-to-center spacings of roughly 1.7–1.9 fm, close to touching.

## Constant density

If R ∝ A^(1/3), then volume V = (4/3)πR³ ∝ A: each nucleon occupies the same volume regardless of the size of the nucleus. The density is therefore constant:

$$ ρ = A u / ((4/3)π r₀³ A) = u / ((4/3)π r₀³) ≈ 2.3 × 10¹⁷ \text{ kg/m³} $$

Compute it once to feel the number: (4/3)π(1.2 × 10⁻¹⁵ m)³ = 7.24 × 10⁻⁴⁵ m³ per nucleon, and one nucleon has mass about 1.66 × 10⁻²⁷ kg, giving ρ ≈ 2.3 × 10¹⁷ kg/m³. A teaspoon (5 cm³) of nuclear matter would have mass 5 × 10⁻⁶ m³ × 2.3 × 10¹⁷ kg/m³ = 1.15 × 10¹² kg — over a billion tonnes, comparable to a cubic kilometre of rock compressed into a spoon. In particle units the nucleon number density is about 0.14 nucleons per fm³ (the saturation density of nuclear matter is often quoted as n₀ ≈ 0.16 fm⁻³, using a slightly smaller r₀).

Constant density is a deep clue about the force. If every nucleon attracted every other nucleon with undiminished strength, larger nuclei would be squeezed denser and denser, the way gravity compresses a star. Instead the interior of a heavy nucleus has the same density as a light one. The attraction must therefore be short-ranged and **saturating**: each nucleon binds appreciably only to its immediate neighbors, like molecules in a liquid drop. Topic 4 develops this; Topic 5 turns it into a quantitative model.

## The surface and the interior

Electron scattering shows the charge density is roughly constant in the interior, then falls smoothly to zero over a surface layer about 2–2.5 fm thick (the distance over which density drops from 90 to 10 percent of its central value). A common parametrization is the Woods–Saxon (Fermi) form:

$$ ρ(r) = ρ₀ / (1 + exp((r − R)/a)) $$

with diffuseness a ≈ 0.5 fm. For a heavy nucleus, R ≈ 7 fm, so there is a genuine interior region at full density wrapped in a relatively thin skin. For a light nucleus such as carbon-12, R ≈ 2.7 fm, comparable to the surface thickness itself: essentially every nucleon is a surface nucleon. This distinction between volume and surface nucleons returns in the liquid-drop model, where surface nucleons are less tightly bound because they have fewer neighbors, costing an energy proportional to the surface area, A^(2/3).

Two further refinements matter. First, in neutron-rich nuclei the neutron distribution extends slightly beyond the proton distribution, forming a **neutron skin** a few tenths of a femtometre thick; measuring it (as in lead-208) constrains how nuclear matter behaves under extreme conditions, including inside neutron stars. Second, at the extreme of neutron excess, a few nuclei develop a **halo**: one or two neutrons orbit far outside a compact core, as in lithium-11, whose matter radius rivals that of lead despite having only 11 nucleons. Halos are quantum-mechanical — weakly bound neutrons tunnel far into the classically forbidden region — and they warn us that the tidy R = r₀A^(1/3) rule describes ordinary nuclei, not exotic ones.

## Shape: spheres, ellipsoids, and deformation

Many nuclei are not spherical. Nuclei far from closed shells (Topic 6) often adopt a prolate shape, like a rugby ball, with the long axis perhaps 20–30 percent longer than the short axes. Deformation is measured through the electric quadrupole moment and through rotational spectra: a deformed nucleus can rotate collectively, producing a ladder of states with energies proportional to J(J+1), like a spinning top. Spherical nuclei, especially those with magic numbers of protons or neutrons, show no such rotational ladder. Shape is thus a bridge between the liquid-drop picture (a drop can deform) and the shell picture (filled shells favor spheres) — the two models of Topics 5 and 6 are complementary descriptions of one object.

## Cross sections: size as a target

Nuclear size also appears as an interaction probability. The geometric cross section for a projectile hitting a nucleus of radius R is σ ≈ πR². For uranium, R ≈ 7.4 fm gives σ ≈ π × 55 fm² ≈ 173 fm². Nuclear physicists measure cross sections in **barns**: 1 barn = 10⁻²⁸ m² = 100 fm², a unit named, with deliberate irony, because a nucleus seemed "as big as a barn" to early experimenters trying to hit one. The geometric cross section of uranium is thus about 1.7 barns; actual reaction cross sections vary widely around this scale depending on energy and mechanism, from millibarns to thousands of barns for slow neutrons captured by certain nuclei. The barn remains the working unit of reactor physics and nuclear engineering.

> **Misconception:** Bigger nuclei are denser, and nucleons sit in a nucleus like marbles in a jar with empty space between. In fact the density is essentially the same for all ordinary nuclei; a uranium nucleus is bigger than a carbon nucleus only because it contains more nucleons at the same packing density. Nor are nucleons hard marbles with sharp surfaces: each nucleon is itself a quantum object about 1.7 fm across, and the nucleus is better pictured as a self-bound quantum fluid whose density fades smoothly at the edge.

## Worked examples

**Example 1.** Estimate the radius and volume of a lead-208 nucleus.
A^(1/3) = 208^(1/3) ≈ 5.93, so R ≈ 1.2 × 5.93 = 7.1 fm. Volume = (4/3)π(7.1 fm)³ ≈ 1500 fm³, or about 7.2 fm³ per nucleon, consistent with constant density.

**Example 2.** What is the mass of a spherical lump of nuclear matter 1.0 mm in radius, at density 2.3 × 10¹⁷ kg/m³?
Volume = (4/3)π(10⁻³ m)³ = 4.19 × 10⁻⁹ m³. Mass = 4.19 × 10⁻⁹ × 2.3 × 10¹⁷ = 9.6 × 10⁸ kg, roughly a million tonnes — the mass of about ten aircraft carriers in a sphere the size of a pinhead.

**Example 3.** Estimate the geometric cross section of a calcium-40 nucleus in barns, for a pointlike projectile.
R = 1.2 × 40^(1/3) = 1.2 × 3.42 = 4.1 fm. σ = πR² = π × 16.8 fm² = 53 fm² = 0.53 barn. If the projectile is itself a nucleus of radius R₂, use π(R + R₂)² instead.

## Exercises

1. Estimate the radii of O-16 and Au-197 using R = 1.2A^(1/3) fm. What is the ratio of their volumes, and how does it compare with the ratio of mass numbers?
2. Show that the average density of a nucleus is independent of A under the R = r₀A^(1/3) rule, and evaluate it in nucleons per fm³.
3. The proton charge radius is 0.84 fm. If a proton were a uniform sphere of that radius, what would its density be? Compare with nuclear density and comment.
4. A neutron star has mass 1.4 times the Sun's mass (2.0 × 10³⁰ kg) and radius 12 km. Compute its mean density and compare with nuclear density.
5. Estimate the fraction of nucleons in the surface layer of a uranium nucleus, taking the surface thickness as 2 fm and R = 7.4 fm. (Fraction ≈ 1 − (1 − t/R)³.) Repeat for carbon-12 with R = 2.7 fm.
6. A beam of alpha particles (R ≈ 1.9 fm) strikes a thin gold foil. Estimate the geometric cross section per gold nucleus (A = 197) in barns.

### Solutions

1. O-16: R = 1.2 × 2.52 = 3.0 fm. Au-197: R = 1.2 × 5.82 = 7.0 fm. Volume ratio = (7.0/3.0)³ ≈ 12.7; mass-number ratio = 197/16 = 12.3. They agree within the accuracy of the radius rule, as constant density requires.
2. ρ = Au/((4/3)πr₀³A) = u/((4/3)πr₀³); A cancels. Number density = 1/((4/3)π(1.2 fm)³) = 1/7.24 fm³ = 0.138 fm⁻³.
3. Volume = (4/3)π(0.84 × 10⁻¹⁵)³ = 2.48 × 10⁻⁴⁵ m³. Density = 1.67 × 10⁻²⁷/2.48 × 10⁻⁴⁵ = 6.7 × 10¹⁷ kg/m³, about three times the average nuclear density. Nucleons inside a nucleus are packed close to their own size; there is little empty space.
4. Mass = 2.8 × 10³⁰ kg; volume = (4/3)π(1.2 × 10⁴ m)³ = 7.24 × 10¹² m³; density = 3.9 × 10¹⁷ kg/m³, the same order as nuclear density. A neutron star is, to first approximation, a giant nucleus held together by gravity.
5. Uranium: 1 − (1 − 2/7.4)³ = 1 − (0.73)³ = 1 − 0.39 = 0.61. Carbon: 1 − (1 − 2/2.7)³ = 1 − (0.26)³ ≈ 0.98. Even in uranium most nucleons are within 2 fm of the surface; in carbon essentially all are. (The "surface" defined this generously includes much of the nucleus; the density fall-off region proper is thinner.)
6. R(Au) ≈ 7.0 fm; σ = π(7.0 + 1.9)² = π × 79 fm² = 249 fm² ≈ 2.5 barns.

## Essay prompts

1. Constant nuclear density is sometimes called the most important single fact about nuclei. Explain what it implies about the range and saturation of the nuclear force, and contrast with a gravitationally bound system such as a star.
2. Electron scattering measures charge distributions, yet physicists also quote matter radii and neutron skins. Discuss how different probes see different aspects of the nucleus, and why the neutron distribution is harder to measure than the proton distribution.
