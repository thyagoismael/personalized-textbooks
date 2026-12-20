# Topic 1 — Multi-Electron Atoms and Screening

Hydrogen is the one atom quantum mechanics solves exactly: one proton, one electron, energies −13.6 eV divided by n². Add a second electron and exact solution disappears; helium already has no closed-form solution. Yet helium is not mysterious in practice: its total ground-state energy is −79.0 eV, its spectrum is mapped, and calculations reproduce both. This sprint explains how approximate many-electron models account for the periodic table, chemical trends, and spectra. The central ideas are screening, the central-field approximation, and self-consistency.

## Why many electrons are hard

For an atom with nuclear charge Ze and N electrons, the Hamiltonian contains three kinds of term: the kinetic energy of each electron, its attraction to the nucleus, and the repulsion between every pair of electrons. In symbols, with e²/(4πε₀) written compactly,

$$ H = Σᵢ [pᵢ²/(2m) − Ze²/(4πε₀rᵢ)] + Σᵢ<ⱼ e²/(4πε₀rᵢⱼ) $$

The last term is the problem. It couples the coordinates of electrons i and j through their separation rᵢⱼ, so the Schrödinger equation cannot be separated into one equation per electron. For hydrogen the repulsion term is absent and separation is trivial. For helium it is not a small correction either: if we ignore repulsion entirely, each electron sees the full charge Z = 2 and sits in a hydrogen-like ground state of energy −13.6 × 2² = −54.4 eV, giving a total of −108.8 eV. The measured value is −79.0 eV. Electron repulsion therefore raises the energy by about 29.8 eV — more than a third of the total. Any useful model must include it from the start, not as an afterthought.

## Screening and effective nuclear charge

The physical picture that tames the problem is **screening**: other electrons partially cancel the nuclear attraction, so an electron feels an **effective nuclear charge** Z(eff) smaller than Z and behaves roughly like a hydrogen electron around charge Z(eff)e. For helium, a variational calculation — a hydrogen-like wavefunction with adjustable Z(eff), energy minimised including repulsion — gives Z(eff) = 27/16 = 1.6875, a screening constant σ = Z − Z(eff) = 0.3125 per electron. The predicted total, −2 × 13.6 × (1.6875)² ≈ −77.5 eV, is within about 2 percent of the measured −79.0 eV. One adjustable number captures most of the physics.

Screening depends on where the electron is. Deep inside the electron cloud, an electron feels nearly the full Z; far outside a neutral atom, it feels a net charge of only +e, the nucleus minus all the other electrons. So Z(eff) is not a constant of the atom but a function of radius, and different orbitals, which sample different radii, experience different effective charges. This single fact — inner electrons screen outer ones, but outer electrons barely screen inner ones — drives almost everything in this sprint: why subshells split in energy, why the periodic table has its shape, and why ionisation energies zigzag.

## The central-field approximation

The standard working model is the **central-field approximation(eff)*. Replace the exact repulsion from the other electrons, which depends on their instantaneous positions, by an average spherically symmetric charge cloud. Each electron then moves in a potential V(r) that depends only on its distance from the nucleus: the nuclear attraction plus the averaged repulsion of the cloud. Because V(r) is spherically symmetric, each electron's states are still labelled by quantum numbers n, l, m, and spin, exactly as in hydrogen, and the radial wavefunction depends on n and l. These one-electron states are the **orbitals** of chemistry: 1s, 2p, 3d, and so on.

Two consequences follow. First, energy now depends on l as well as n, unlike hydrogen. An s orbital (l = 0) penetrates inside the inner cloud and feels a larger Z(eff); p and d orbitals are kept from the centre by angular momentum. For fixed n, E(ns) lies below E(np), below E(nd), below E(nf). Second, orbitals are approximations: the true state is one many-electron wavefunction, and orbital energies are model quantities. What is measurable is total energy and its differences — ionisation energies and spectral lines.

## Self-consistency: Hartree and Hartree–Fock

The central field depends on the electron cloud, but the cloud is made of the orbitals, which depend on the field. The resolution is **self-consistency**: guess a potential, solve for the orbitals, rebuild the charge cloud from those orbitals, recompute the potential, and repeat until input and output agree. Douglas Hartree turned this into a practical numerical method in the late 1920s. The refined version, the **Hartree–Fock** method, additionally enforces the Pauli exclusion principle exactly by writing the total wavefunction as an antisymmetrised product (a Slater determinant) of orbitals. Antisymmetry produces an extra **exchange** term with no classical analogue: electrons of the same spin avoid each other more than classical repulsion alone would dictate, lowering the energy. Exchange is why half-filled subshells, with maximum parallel spins, are unusually stable — a fact that will explain chromium and copper in Topic 2.

Hartree–Fock still misses the instantaneous avoidance of electrons beyond exchange: the **correlation energy**. For helium it gives −77.9 eV against the exact −79.0 eV, a 1.1 eV gap that matters at chemical energy scales (Topic 8). For the periodic table, central field plus screening is already enough.

> **Misconception:** Electrons in an atom occupy fixed circular orbits like planets, each with its own definite radius, and screening means inner planets block the Sun's gravity. Orbitals are probability distributions, not trajectories; an s electron has some probability of being found inside the inner shells and even at the nucleus. Screening is a statement about the average electric field of a charge cloud, not about shadowing. The planetary picture also fails on energies: it cannot explain why 4s fills before 3d, while the penetration argument can.

## Worked examples

**Example 1 — Helium without and with screening.** Ignoring electron repulsion, helium's total energy would be 2 × (−13.6 eV × 2²) = −108.8 eV. The measured value is −79.0 eV, so repulsion costs 29.8 eV. The variational screened model with Z(eff) = 1.6875 gives −2 × 13.6 × (1.6875)² = −2 × 13.6 × 2.848 ≈ −77.5 eV. The error shrinks from 29.8 eV to 1.5 eV. Note the logic: Z(eff) is not measured directly; it is the value that makes the model energy lowest, and the variational principle guarantees that energy is an upper bound on the true ground-state energy. Indeed −77.5 eV lies above −79.0 eV.

**Example 2 — Ionising helium in two steps.** Removing one electron from helium costs 24.59 eV (first ionisation energy). Removing the second from He⁺, which is hydrogen-like with Z = 2, costs 13.6 × 4 = 54.4 eV. Total: 24.59 + 54.4 = 79.0 eV, matching the total binding energy. The first electron is far cheaper to remove because in neutral helium it is screened (Z(eff) ≈ 1.69), while the last electron feels the bare nucleus. This pattern — each successive ionisation more expensive, with jumps when a new shell is breached — recurs across the table in Topic 4.

**Example 3 — Penetration and subshell splitting in sodium.** Sodium (Z = 11) has configuration 1s²2s²2p⁶3s¹. Its first ionisation energy is 5.14 eV, so the 3s electron is bound by 5.14 eV. If it felt the full Z = 11 at n = 3, hydrogen-like binding would be 13.6 × 121/9 ≈ 183 eV — absurdly larger. If it felt only the net +1 charge outside the neon-like core, binding would be 13.6/9 ≈ 1.51 eV — too small. The truth lies between because the 3s orbital penetrates the core part of the time. Solving 5.14 = 13.6 × (Z(eff))²/9 gives (Z(eff))² = 3.40, so Z(eff) ≈ 1.84. A hypothetical 3d electron in sodium, kept outside the core by angular momentum, would have Z(eff) close to 1 and binding near 1.5 eV; indeed sodium's 3d level lies about 1.5 eV below the ionisation limit. Same n, different l, very different binding: penetration quantified.

## Exercises

1. Ignoring electron repulsion, predict the total ground-state energy of Li⁺ (Z = 3, two electrons) and of neutral lithium's inner pair treated the same way. Why is the neutral-atom estimate worse?
2. For helium, the variational optimum is Z(eff) = 1.6875. Compute the screening constant σ and the model energy per electron. By what percentage does the model total energy miss the measured −79.0 eV?
3. The second ionisation energy of lithium is 75.64 eV and the third is 122.45 eV. Verify the third value hydrogenically, and find the total binding energy of lithium given a first ionisation energy of 5.39 eV.
4. An outer electron in potassium (Z = 19, configuration ending 4s¹) has ionisation energy 4.34 eV. Estimate its Z(eff) from 4.34 = 13.6 × (Z(eff))²/16, and compare with the sodium value 1.84 from Example 3. What does the comparison suggest?
5. Explain, using penetration, why in a many-electron atom E(3s) is below E(3p), which is below E(3d), while in hydrogen all three are equal (ignoring fine structure).
6. Hartree–Fock gives helium's energy as −77.9 eV and the exact value is −79.0 eV. State the correlation energy, and explain why a 1.1 eV error matters for chemistry even though it is only about 1.4 percent of the total.

### Solutions

1. Li⁺: each electron hydrogen-like with Z = 3, energy −13.6 × 9 = −122.4 eV, total −244.8 eV before repulsion. The same estimate applies to lithium's 1s pair. It is worse for neutral lithium because the third electron also repels the inner pair and is itself strongly screened; ignoring all repulsion in a three-electron atom throws away more physics, and the outer electron's naive binding, −13.6 × 9/4 ≈ −30.6 eV at n = 2, is nowhere near the measured 5.39 eV.
2. σ = 2 − 1.6875 = 0.3125. Energy per electron: −13.6 × (1.6875)² ≈ −38.7 eV, total ≈ −77.5 eV. The miss is 79.0 − 77.5 = 1.5 eV, about 1.9 percent of 79.0 eV.
3. Third ionisation removes the last electron from Li²⁺, hydrogen-like with Z = 3: 13.6 × 9 = 122.4 eV, matching 122.45 eV. Total binding = 5.39 + 75.64 + 122.45 = 203.48 eV.
4. (Z(eff))² = 4.34 × 16/13.6 = 5.11, so Z(eff) ≈ 2.26. This exceeds sodium's 1.84: the 4s electron penetrates a larger core and, when inside, feels a larger nuclear charge. Yet potassium is easier to ionise because n = 4 in the denominator wins over the larger Z(eff).
5. In hydrogen the potential is exactly Coulombic, and a special symmetry makes energy depend on n alone. In a many-electron atom the potential is screened at large r but nearly unscreened at small r. s orbitals penetrate to small r and sample the deep potential; p and especially d orbitals are excluded from the centre by angular momentum and sample mainly the screened region. Hence s binds most, then p, then d.
6. Correlation energy = exact minus Hartree–Fock = −79.0 − (−77.9) = −1.1 eV. Chemical bonds and reaction energies are typically 1 to 5 eV per molecule, so an error of 1.1 eV in total energies can swamp the differences one wants to predict. Percentage of total energy is the wrong yardstick; absolute error in differences is what matters.

## Essay prompts

1. "Orbitals are not real, but the periodic table is." Discuss what orbitals are in the central-field and Hartree–Fock models, which of their properties correspond to measurable quantities, and why the model nevertheless predicts real chemical patterns.
2. Screening explains why outer electrons are loosely bound, yet potassium's outer electron has a larger effective nuclear charge than sodium's while being easier to remove. Reconcile these facts and use them to explain why atomic size grows down a group while ionisation energy falls.
