# Topic 5 — The Liquid-Drop Model and Semi-Empirical Mass Formula

Saturation, constant density, surface effects: everything learned so far says a nucleus resembles a drop of liquid. In the 1930s Gamow, Bohr, and Weizsäcker turned that resemblance into a quantitative model. The **liquid-drop model** treats the nucleus as an incompressible charged droplet, and its energy accounting — the **semi-empirical mass formula** — predicts binding energies of thousands of nuclei to within about 1 percent using five terms, each with a clear physical meaning. It explains the B/A curve, the valley of stability, and fission. What it cannot explain — the special stability of certain "magic" numbers — is the subject of Topic 6.

## The five terms

The binding energy is written as a sum of contributions:

$$ B(Z,A) = a_v A − a_s A^(2/3) − a_c Z(Z−1)/A^(1/3) − a_a (N−Z)²/A ± δ $$

with coefficients fitted to measured masses, typically a_v ≈ 15.8 MeV, a_s ≈ 18.3 MeV, a_c ≈ 0.714 MeV, a_a ≈ 23.2 MeV, and pairing δ ≈ 12/A^(1/2) MeV (sign below). Different fits shift these slightly; the structure is what matters.

**Volume term, +a_vA.** Each interior nucleon binds to its neighbors with a fixed energy, so total attraction is proportional to the number of nucleons — to the volume, since density is constant. a_v ≈ 15.8 MeV is the binding per nucleon that infinite nuclear matter would have if there were no surface and no charge. Note it is nearly twice the observed maximum B/A of 8.8 MeV; the other terms subtract the difference.

**Surface term, −a_sA^(2/3).** Nucleons at the surface have fewer neighbors and are less bound. The deficit is proportional to the number of surface nucleons, hence to the surface area 4πR² ∝ A^(2/3). This term is why light nuclei have low B/A: their surface fraction is huge. It is also the term that resists fission, because splitting a drop increases total surface area.

**Coulomb term, −a_cZ(Z−1)/A^(1/3).** The electrostatic self-energy of a uniformly charged sphere, (3/5)Z²e²/(4πε₀R), with R = r₀A^(1/3) and Z(Z−1) replacing Z² so a proton does not repel itself. With r₀ = 1.2 fm the coefficient works out to (3/5)(1.44 MeV·fm)/1.2 fm = 0.72 MeV, matching the fitted 0.714 MeV — a satisfying check that the model's geometry is right. This term drives heavy nuclei neutron-rich and ultimately unstable.

**Asymmetry term, −a_a(N−Z)²/A.** Protons and neutrons fill separate ladders of quantum states (Pauli principle). If N greatly exceeds Z, the extra neutrons are forced into higher states than the empty proton states they could have occupied, costing energy. The cost is quadratic in the imbalance and diluted by A. This term is why light stable nuclei have N ≈ Z, and why the neutron excess of heavy nuclei is a compromise: asymmetry pushes toward N = Z, Coulomb pushes toward neutrons, and the valley of stability (Topic 7) is where they balance.

**Pairing term, ±δ.** Nucleons pair up with opposite spins, gaining extra binding. Even–even nuclei (Z and N both even) get +δ; odd–odd nuclei get −δ; odd-A nuclei get 0. With δ ≈ 12/A^(1/2) MeV, the effect is about 1.6 MeV at A = 56. Consequences are visible everywhere: even–even nuclei dominate the stable list (about 160 of the roughly 280 stable nuclides), odd–odd stable nuclei number only four (H-2, Li-6, B-10, N-14), and the mass surface at fixed A zigzags between two parabolas.

## What the formula predicts

Test it on iron-56 (Z = 26, N = 30): volume 15.8 × 56 = 884.8; surface 18.3 × 56^(2/3) = 18.3 × 14.64 = 267.9; Coulomb 0.714 × 26 × 25/3.83 = 121.2; asymmetry 23.2 × 16/56 = 6.6; pairing +12/√56 = +1.6. Total B = 884.8 − 267.9 − 121.2 − 6.6 + 1.6 = 490.7 MeV, against the measured 492.3 MeV — agreement within 0.3 percent from five fitted numbers. For uranium-235 the formula gives about 1791 MeV versus 1784 measured. Errors of a few MeV remain, and they are not random: they spike at magic numbers, where real nuclei are extra bound. The formula gives the smooth landscape; shell effects (Topic 6) add the local hills.

From the formula one can derive the B/A curve's shape analytically, find the most stable Z for each A by minimizing mass at fixed A (giving Z ≈ A/(2 + (a_c/(2a_a))A^(2/3)) — check: for A = 208 this gives Z ≈ 208/(2 + 0.0154 × 35.1) = 208/2.54 = 82, exactly lead), and estimate fission barriers.

## Fission in the drop picture

Deform a charged drop and two terms fight: surface energy rises (more area), Coulomb energy falls (charges farther apart). For small deformations the surface term wins and the drop snaps back; beyond a critical deformation Coulomb wins and the drop splits. The energy hill between — the **fission barrier** — is about 6 MeV for uranium nuclei. This explains a famous puzzle: U-235 fissions when struck by a slow neutron, but U-238 needs a fast neutron of about 1 MeV or more. Absorbing a neutron forms an excited compound nucleus; the excitation energy equals the neutron's binding energy in the new nucleus. In U-236 that binding is 6.5 MeV, above the barrier; in U-239 it is only 4.8 MeV, below it — a difference traceable to pairing (U-235 has odd N, so the added neutron pairs up and binds more strongly). The liquid-drop model plus pairing thus explains which isotopes are fissile with thermal neutrons, a fact of enormous practical consequence, from five terms and a droplet analogy.

The model also sets the limit of the periodic table in principle: as Z grows, the fission barrier shrinks, vanishing when Coulomb repulsion overwhelms surface tension entirely, around Z²/A ≈ 47 (the fissility limit). Real superheavy nuclei survive only because shell effects add extra stability the drop model lacks.

> **Misconception:** The liquid-drop model is a crude cartoon superseded by "real" theory, or its coefficients are arbitrary fudge factors. Each term corresponds to a definite physical effect, the Coulomb coefficient is derivable from geometry, and the formula predicts masses, stability, and fission barriers quantitatively. Its failures are equally informative: systematic deviations at magic numbers pointed directly to shell structure. A model that is 99 percent right and wrong in an interesting pattern is a scientific triumph, not a cartoon.

## Worked examples

**Example 1.** Use the formula to estimate B for oxygen-16 (Z = N = 8) and compare with 127.6 MeV.
Volume: 15.8 × 16 = 252.8. Surface: 18.3 × 16^(2/3) = 18.3 × 6.35 = 116.2. Coulomb: 0.714 × 8 × 7/2.52 = 15.9. Asymmetry: 0. Pairing: +12/4 = +3.0. B = 252.8 − 116.2 − 15.9 + 3.0 = 123.7 MeV. Underestimates by 3.9 MeV — oxygen-16 is doubly magic (Topic 6) and extra bound beyond the drop prediction.

**Example 2.** Predict the most stable Z for A = 120.
Z ≈ A/(2 + (a_c/(2a_a))A^(2/3)). a_c/(2a_a) = 0.714/46.4 = 0.01539. A^(2/3) = 24.3. Denominator = 2 + 0.374 = 2.374. Z ≈ 120/2.374 = 50.5. The stable isobars at A = 120 are indeed Sn-120 (Z = 50) and Te-120 (Z = 52), straddling the prediction.

**Example 3.** Estimate the surface-energy cost of splitting a spherical A = 236 nucleus into two equal A = 118 spheres.
Surface term scales as A^(2/3). Initial: 18.3 × 236^(2/3) = 18.3 × 38.2 = 699 MeV. Final: 2 × 18.3 × 118^(2/3) = 2 × 18.3 × 24.0 = 878 MeV. Cost: about 179 MeV. The Coulomb term falls from 0.714 × 92 × 91/6.18 = 967 MeV to 2 × 0.714 × 46 × 45/4.90 = 603 MeV, a gain of 364 MeV. Net release ≈ 364 − 179 = 185 MeV, plus asymmetry and pairing changes — in the right neighborhood of the observed ~200 MeV per fission. (Real fragments are unequal and neutron-rich; this is an estimate.)

## Exercises

1. Compute each term and total B for calcium-40 (Z = N = 20). Measured B = 342.1 MeV. Comment on the discrepancy.
2. Compute B for helium-4 from the formula and compare with 28.30 MeV. Why is the drop model expected to fail badly here?
3. Using Z ≈ A/(2 + 0.01539A^(2/3)), predict the most stable Z for A = 56 and A = 238. Compare with iron (Z = 26) and uranium (Z = 92); why is U-238 not stable despite sitting near the formula's optimum?
4. Show that the surface term per nucleon falls as A^(-1/3), and evaluate a_sA^(-1/3) at A = 16 and A = 208.
5. A nucleus has Z = 50, A = 132. Compute the asymmetry term. How much binding would it gain, in this term alone, if two neutrons converted to protons (Z = 52, N = 80)?
6. Estimate the fissility parameter Z²/A for U-238 and for a hypothetical Z = 118, A = 294 nucleus. Compare with the limit near 47.

### Solutions

1. Volume: 632.0. Surface: 18.3 × 11.70 = 214.1. Coulomb: 0.714 × 20 × 19/3.42 = 79.3. Asymmetry: 0. Pairing: +12/√40 = +1.9. B = 632.0 − 214.1 − 79.3 + 1.9 = 340.5 MeV, within 1.6 MeV of measured. Ca-40 is doubly magic, so a small underestimate is expected.
2. Volume: 63.2. Surface: 18.3 × 2.52 = 46.1. Coulomb: 0.714 × 2 × 1/1.59 = 0.90. Pairing: +12/2 = +6.0. B = 63.2 − 46.1 − 0.9 + 6.0 = 22.2 MeV, well below 28.30 MeV. With four nucleons there is no interior at all; "surface" and "volume" lose meaning, and shell closure (Z = N = 2) adds exceptional binding.
3. A = 56: A^(2/3) = 14.64; Z = 56/(2 + 0.225) = 25.2, near iron's 26. A = 238: A^(2/3) = 38.4; Z = 238/(2 + 0.591) = 91.9, essentially uranium. But optimum Z at fixed A only means stability against beta decay; U-238 can still alpha-decay and fission, channels the fixed-A analysis does not consider. Heavy nuclei are unstable to reducing A itself.
4. Surface per nucleon = a_sA^(2/3)/A = a_sA^(-1/3). A = 16: 18.3/2.52 = 7.26 MeV. A = 208: 18.3/5.93 = 3.09 MeV. The shrinking surface penalty is the rising part of the B/A curve.
5. N − Z = 82 − 50 = 32. Asymmetry = 23.2 × 32²/132 = 23.2 × 7.76 = 180.0 MeV. After conversion N − Z = 28: 23.2 × 28²/132 = 137.8 MeV. Gain in this term: 42.2 MeV — but Coulomb energy rises too, which is why the nucleus does not simply convert. (Sn-132 is in fact doubly magic and the conversion is blocked by total mass balance.)
6. U-238: 92²/238 = 35.6. Z = 118, A = 294: 118²/294 = 47.4, at the fissility limit. In the pure drop model such a nucleus would fission immediately; its brief existence is owed to shell stabilization.

## Essay prompts

1. The semi-empirical mass formula has five terms and fits thousands of masses to about 1 percent. Discuss what "semi-empirical" means here: which parts are derived, which are fitted, and why the pattern of its residuals was historically more important than its successes.
2. Explain, using surface and Coulomb terms, why fission releases energy yet requires a barrier to be crossed, and how pairing decides that U-235 is fissile with slow neutrons while U-238 is not.
