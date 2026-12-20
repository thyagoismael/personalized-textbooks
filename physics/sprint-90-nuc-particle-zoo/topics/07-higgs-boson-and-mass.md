# Topic 7 — The Higgs Boson and the Origin of Mass

The electroweak theory of Topic 5 has an embarrassment at its centre. Gauge symmetry, the principle that generates the photon and gluon, forbids mass terms for the W and Z bosons and for the fermions. Yet the W and Z are heavy, and so are quarks and charged leptons. Writing masses in by hand breaks the symmetry and wrecks the theory's predictions at high energy. The resolution, proposed in 1964 by Peter Higgs, François Englert, Robert Brout, and others, is a field that fills all of space. Particles acquire mass by interacting with it; the field's own quantum is the Higgs boson, discovered in 2012. This topic explains the mechanism, the numbers, and what the Higgs does and does not explain about mass.

## A field with a nonzero vacuum value

Most fields are zero in empty space. The Higgs field is not: its potential energy is minimized at a nonzero field value, like a ball resting in the circular trough of a Mexican hat rather than at the central peak. The vacuum expectation value is:

$$ v = 246 GeV $$

in natural units, fixed by the Fermi constant through v = (√2 G_F)^(−1/2). Check: √2 × 1.166 × 10^(−5) = 1.649 × 10^(−5) GeV^(−2); its inverse square root is 1/√(1.649 × 10^(−5)) = 1/0.00406 ≈ 246 GeV. Space itself carries this background field. The equations retain the full electroweak symmetry; the vacuum state does not, because the field points in a particular direction in its internal space. This is spontaneous symmetry breaking, the same logic by which a ferromagnet's equations are rotationally symmetric while its magnetization picks a direction.

## How masses arise

The W and Z acquire mass by interacting with the background field:

$$ m_W = g v/2,   m_Z = √(g^2 + g′^2) v/2 $$

With g ≈ 0.653, m_W = 0.653 × 246/2 ≈ 80.3 GeV/c^2, matching measurement. The photon, corresponding to the unbroken electromagnetic symmetry, remains massless. Three of the Higgs field's four components become the longitudinal polarization states that massive W and Z bosons need; the fourth remains as a physical particle, the Higgs boson H, a spin-0 scalar.

Fermions acquire mass through Yukawa couplings y_f to the Higgs field:

$$ m_f = y_f v/√2 $$

The coupling is different for each fermion and is not predicted. For the top quark, y_t = √2 × 172.7/246 ≈ 0.99, near unity. For the electron, y_e = √2 × 0.000511/246 ≈ 2.9 × 10^(−6). The Higgs mechanism explains how fermion masses are possible without breaking gauge symmetry; it does not explain their values, which span six orders of magnitude. Those Yukawa couplings are among the Standard Model's free parameters, measured, not derived.

The Higgs boson's own mass is set by the curvature of its potential at the minimum:

$$ m_H^2 = 2 λ v^2 $$

where λ is the Higgs self-coupling. With m_H = 125.2 GeV/c^2, λ = 125.2^2/(2 × 246^2) = 15,675/121,032 ≈ 0.130. Before 2012, m_H was the theory's great unknown, bounded indirectly by precision measurements to lie below roughly 160 GeV/c^2. Measuring Higgs self-interactions, to test whether the potential truly has the Mexican-hat shape, is a central goal of future colliders, because that shape governed the electroweak phase transition in the early universe.

## Discovery and properties

On 4 July 2012 the ATLAS and CMS experiments at the Large Hadron Collider announced a new particle near 125 GeV/c^2, each with significance above five standard deviations, in proton–proton collisions at 7–8 TeV. The cleanest discovery channels were H → γγ, a rare decay with branching ratio about 0.23 percent but a sharp mass peak, and H → ZZ → four leptons, the golden channel. Subsequent measurements established spin 0, even parity, and couplings proportional to particle masses, as the mechanism requires: the Higgs couples most strongly to top quarks, W and Z bosons, and decays preferentially to the heaviest available products.

Approximate branching ratios: b anti-b 58 percent, W W 21 percent, gluons 8.6 percent, tau pairs 6.3 percent, Z Z 2.6 percent, photon pairs 0.23 percent. The total width is only about 4.1 MeV, giving a lifetime τ = ħ/Γ ≈ 6.58 × 10^(−22) MeV·s / 4.1 MeV ≈ 1.6 × 10^(−22) s. The Higgs is never observed directly, only through its decay products, whose invariant masses reconstruct the parent. Production at a hadron collider is dominated by gluon fusion, two gluons fusing through a top-quark loop, with cross section near 49 picobarns at 13 TeV; with 140 fb^(−1) of data that is roughly 49 × 140 × 1000 ≈ 6.9 million Higgs bosons produced per experiment, of which a small fraction are recorded in clean channels. Higgs physics is a statistics game played against enormous strong-force backgrounds.

## What the Higgs does not do

Three clarifications prevent the standard confusions. First, the Higgs field gives mass to elementary particles, but most mass in ordinary matter is QCD energy inside protons and neutrons, as Topic 6 showed; switching off the Higgs would make electrons massless and atoms impossible, yet nucleons would keep most of their mass. Second, the Higgs boson is not a sticky medium that particles plough through, slowing down; mass is not friction, and a particle moving through the vacuum field at constant velocity feels no drag. The coupling changes the particle's dispersion relation, E^2 = p^2 c^2 + m^2 c^4, not its motion through a substance. Third, the mechanism does not explain why the vacuum value is 246 GeV rather than the Planck scale near 10^(19) GeV, a disparity of seventeen orders of magnitude that quantum corrections threaten to erase. That is the hierarchy problem, a leading motivation for physics beyond the Standard Model in Topic 8.

> **Misconception:** The Higgs boson gives everything its mass, so without it nothing would weigh anything. Nucleons would retain about 99 percent of their mass from QCD; what would vanish is the mass of electrons and light quarks, and with it atoms, chemistry, and the W/Z masses that make the weak force short-range. A second error pictures mass as resistance from wading through Higgs particles. The vacuum field is uniform and Lorentz-invariant; it cannot define a rest frame or exert drag. Particles do not bump into Higgs bosons to become heavy.

## Worked examples

**Example 1 — Yukawa couplings.** Compute y for the bottom quark (4.18 GeV/c^2) and the muon (0.10566 GeV/c^2). y_b = √2 × 4.18/246 = 5.91/246 ≈ 0.0240. y_μ = √2 × 0.10566/246 = 0.1494/246 ≈ 6.07 × 10^(−4). The ratio of couplings equals the ratio of masses, about 40, which is why Higgs decays to bottom pairs dominate over muon pairs by far more than phase space alone would suggest: rates scale as y^2.

**Example 2 — Invariant mass reconstruction.** Two photons from H → γγ have energies 62 GeV and 63 GeV with opening angle 180 degrees in the Higgs rest frame. The invariant mass satisfies m^2 c^4 = 2 E_1 E_2 (1 − cos θ). With θ = 180°, cos θ = −1, so m c^2 = √(2 × 62 × 63 × 2) = √(15,624) ≈ 125 GeV. In the laboratory the photons are not back-to-back, but the same formula with the measured angle reconstructs 125 GeV/c^2 event by event, building the discovery peak.

**Example 3 — How many Higgs bosons?** A collider delivers integrated luminosity 140 fb^(−1). Gluon-fusion production cross section is 49 pb = 49,000 fb. Events produced: N = σ × L = 49,000 × 140 ≈ 6.86 × 10^6. The γγ branching ratio 0.0023 leaves about 15,800 such decays produced, before detector acceptance and selection efficiencies cut further. Discovery required sifting thousands of signal events from millions of background photon pairs, which is why two independent experiments and five-sigma standards mattered.

## Exercises

1. Verify v = 246 GeV from G_F = 1.166 × 10^(−5) GeV^(−2), showing each step.
2. Compute the Yukawa couplings of the tau (1.777 GeV/c^2) and charm quark (1.27 GeV/c^2). Which Higgs decay, τ pairs or charm pairs, has the larger rate from coupling alone, and by what factor?
3. From m_W = g v/2 with m_W = 80.37 GeV/c^2 and v = 246 GeV, find g. Then find g′ from m_Z = 91.19 GeV/c^2 using m_Z = √(g^2 + g′^2) v/2.
4. Two photons of 50 GeV each emerge at 120 degrees to each other. Compute the invariant mass of the pair. Could this be a Higgs decay?
5. The Higgs width is 4.1 MeV. Compare its lifetime with the Z lifetime from Topic 5 and explain the difference qualitatively.
6. If λ were 1 instead of 0.130, with the same v, what would m_H be? Would H → W W then dominate even more strongly?

### Solutions

1. √2 G_F = 1.414 × 1.166 × 10^(−5) = 1.649 × 10^(−5) GeV^(−2). Its square root is 4.061 × 10^(−3) GeV^(−1). The reciprocal is 246.2 GeV. This is v, the electroweak scale.
2. y_τ = 1.414 × 1.777/246 ≈ 0.0102. y_c = 1.414 × 1.27/246 ≈ 0.00730. Rates scale as y^2 times color factors: charm has three colors, tau one. Coupling-squared ratio (0.0102/0.00730)^2 ≈ 1.95, but color multiplies charm by 3, so charm pairs win by about 3/1.95 ≈ 1.5, before mass and QCD corrections. Measured branching ratios, about 6.3 percent tau and 2.9 percent charm, show corrections matter.
3. g = 2 × 80.37/246 = 0.653. √(g^2 + g′^2) = 2 × 91.19/246 = 0.741, so g^2 + g′^2 = 0.549, g′^2 = 0.549 − 0.427 = 0.123, g′ ≈ 0.350. Then tan θ_W = g′/g = 0.536, giving sin^2 θ_W ≈ 0.223, near the measured 0.231 with corrections.
4. m c^2 = √(2 × 50 × 50 × (1 − cos 120°)) = √(5000 × 1.5) = √7500 ≈ 86.6 GeV. Not a Higgs at 125 GeV/c^2; it is background or another process.
5. τ_H ≈ 1.6 × 10^(−22) s versus τ_Z ≈ 2.6 × 10^(−25) s: the Higgs lives about 600 times longer. Its couplings to light decay products are small because they scale with product masses, and its heaviest channels, top pairs, are kinematically closed since 2 m_t exceeds m_H.
6. m_H = v√(2λ) = 246 × √2 ≈ 348 GeV/c^2. Then H → W W and Z Z, fully open with large couplings, would dominate overwhelmingly, and the width would be many GeV rather than 4 MeV. The observed narrow 125 GeV state is a specific, mild value of λ.

## Essay prompts

1. Explain spontaneous symmetry breaking with the ferromagnet analogy, then state precisely where the analogy fails for the Higgs field. Why does the photon stay massless?
2. "The Higgs explains mass." Assess this claim: what it explains, what parameters it merely accommodates, and why most of the mass of ordinary matter lies outside its scope.
