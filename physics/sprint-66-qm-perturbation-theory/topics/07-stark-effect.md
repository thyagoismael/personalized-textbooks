# Topic 7 — The Stark Effect: Atoms in an Electric Field

Put hydrogen between charged plates and its spectral lines split. Johannes Stark saw this in 1913, in canal rays, and the splitting grew in direct proportion to the field. That linearity is the fingerprint of hydrogen's accidental degeneracy. Most atoms respond only quadratically, far more weakly. The **Stark effect** is degenerate perturbation theory with the field as the perturbation, and it is the cleanest application of Topic 4 in this sprint.

## The perturbation

Uniform electric field **E** along z. Electric potential φ = −E z. Electron charge −e, so potential energy:

$$ H' = e E z $$

Sign discipline matters. The electron's energy rises where z is positive if E points along +z, because the electron is pulled toward −z, toward the positive plate. Get this sign wrong and every state label flips, though splitting magnitudes survive. State your convention, then compute.

Size check first, always. e E a_0 at E = 10⁵ V/m is 5.3 × 10⁻⁶ eV, against level gaps of electron-volts. Perturbation theory is safe for ground and low excited states at laboratory fields. At E near 5 × 10¹¹ V/m, the atomic field, the atom ionizes instead. Between those extremes lies the whole subject: shifts, splitting, then field ionization, used deliberately in ion sources and atom probes.

## Ground state: quadratic Stark effect

Ground state 1s is nondegenerate, apart from spin, which the field does not touch. Topic 2: E¹ = e E ⟨z⟩ = 0 by parity. The spherical charge cloud has no dipole moment. Topic 3: second order gives

$$ E_1² = −(9/4)(4π ε_0) a_0³ E² = −(1/2) α_p E² $$

with polarizability α_p = (9/2)(4π ε_0) a_0³ from Topic 3. The shift is downward, quadratic in E: the **quadratic Stark effect**. Physically, the field distorts the cloud, inducing a dipole moment p = α_p E aligned with the field, and the energy −(1/2) p E follows. The factor 1/2 is because the dipole is induced, growing with the field, not permanent. Numbers: at E = 10⁷ V/m, shift −2.3 × 10⁻⁸ eV. At 10⁵ V/m, −2.3 × 10⁻¹² eV, utterly negligible spectroscopically. Ground-state hydrogen barely notices laboratory fields. Excited hydrogen is another story.

## n = 2: linear Stark effect from degeneracy

The n = 2 manifold, 2s, 2p_x, 2p_y, 2p_z, is degenerate in H_0, ignoring fine structure for the moment. Topic 4 applies. Build the secular matrix of H' = e E z in this basis. Parity: z is odd, so diagonal elements vanish, and z couples only opposite-parity states. Angular momentum about z: z carries m = 0, so it couples only states with the same m. 2s (m = 0) couples to 2p_z (m = 0). 2p_x and 2p_y, combinations of m = ±1, couple to nothing in the manifold. One matrix element survives:

$$ ⟨200| e E z |210⟩ = −3 e a_0 E $$

The secular matrix in the (2s, 2p_z) block is [[0, −3 e a_0 E], [−3 e a_0 E, 0]]. Eigenvalues: ±3 e a_0 E. Good states: (|200⟩ ∓ |210⟩)/√2. The 2p_x, 2p_y states shift zero at first order. So n = 2 splits into three levels: +3 e a_0 E, 0 (doubly degenerate), −3 e a_0 E. Splitting proportional to E: the **linear Stark effect**.

Read the good states physically. Mixing s and p_z makes a charge cloud lopsided along z: a permanent dipole moment of magnitude 3 e a_0, pointing along or against the field. Energy −p·E with p = ∓3 e a_0 gives ±3 e a_0 E. Hydrogen n = 2 has states with permanent dipole moments because degeneracy lets the field build them at no energy cost. Other atoms, no s-p degeneracy, must pay the gap, and respond only quadratically. Degeneracy is not a mathematical nuisance here. It is the entire phenomenon.

Numbers: E = 10⁵ V/m gives shift 3 × 5.29 × 10⁻⁶ eV = 1.59 × 10⁻⁵ eV, splitting between outer levels 3.17 × 10⁻⁵ eV, frequency 7.7 GHz. Compare fine structure, 4.53 × 10⁻⁵ eV. At this field they are comparable, which raises the honest complication: real hydrogen has both. If Stark splitting is much smaller than fine splitting, diagonalize fine structure first, then treat the field in that basis, and the linear effect is quenched, because 2S_1/2 and 2P_1/2 are split by the Lamb shift and 2P_3/2 by fine structure. If Stark dominates, diagonalize the field first. Comparable: diagonalize both together in the n = 2 manifold. Topic 4's quasi-degenerate rule, with real stakes. The crossover field, 3 e a_0 E ≈ 4.5 × 10⁻⁵ eV, is E ≈ 2.8 × 10⁵ V/m.

## Uses and limits

Stark splitting measures electric fields inside plasmas, where probes cannot go: line shapes report the field distribution. Rydberg atoms, n near 100, have radii scaling as n² a_0 and dipole moments scaling as n², making them exquisitely field-sensitive electrometers, and easily field-ionized, which is how they are detected. The **quantum-confined Stark effect** in semiconductor wells shifts absorption with applied voltage, the working principle of fast optical modulators. Same perturbation, engineered materials.

Limits: strong fields mix different n, then ionize. Perturbation theory in E fails when e E times the atomic size rivals the gap to neighbouring n or to the continuum. For n = 2, size about 4 a_0, binding 3.4 eV: field ionization scale E ≈ 3.4 eV/(e × 4 a_0) ≈ 1.6 × 10¹⁰ V/m, far above the fine-structure crossover. Know both scales: where your approximation changes character, and where the atom ceases to exist.

> **Misconception:** "The linear Stark effect means hydrogen atoms have permanent dipole moments." Only the field-prepared good states do, and only within the degenerate n = 2 manifold, ignoring fine structure. The ground state has none. Switch the field off and the dipole states are no longer energy eigenstates; they oscillate between s and p character. The dipole is a property of the state the field selects, not of hydrogen in general.

## Worked examples

**Example 1 — splitting at a stated field.** E = 2.0 × 10⁵ V/m. Outer shifts ±3 e a_0 E = ±3 × 5.29 × 10⁻¹¹ × 2.0 × 10⁵ eV = ±3.17 × 10⁻⁵ eV. Total spread 6.35 × 10⁻⁵ eV. In frequency: 6.35 × 10⁻⁵/4.136 × 10⁻¹⁵ = 1.53 × 10¹⁰ Hz. Compare fine splitting 10.95 GHz: Stark already dominates. Diagonalize field first, fine structure as correction.

**Example 2 — ground versus excited response.** Same field, 10⁵ V/m. Ground shift: −2.3 × 10⁻¹² eV. n = 2 shift: 1.59 × 10⁻⁵ eV. Ratio near 10⁷. One atom, two states, seven orders of magnitude apart in field sensitivity. Any instrument using Stark shifts chooses its state accordingly. This is why Rydberg electrometry works and ground-state electrometry does not.

**Example 3 — dipole reading.** Good state (|200⟩ − |210⟩)/√2 has ⟨z⟩ = +3 a_0. Electron charge −e gives dipole moment p_z = −e ⟨z⟩ = −3 e a_0. Energy in field: −p_z E = +3 e a_0 E, matching the eigenvalue. Check consistency: state with electron cloud displaced toward +z has dipole pointing −z, energy raised in a +z field. Signs cohere. Run this check whenever Stark signs confuse you; they confuse everyone once.

## Calculation exercises

1. Compute n = 2 Stark shifts at E = 5.0 × 10⁴ V/m, in eV and GHz. Compare with the Lamb shift, 1.058 GHz.
2. Find the field where 3 e a_0 E equals the Lamb shift energy 4.37 × 10⁻⁶ eV. Below this field, what happens to the linear Stark effect in real hydrogen?
3. Ground-state shift at E = 10⁶ V/m, in eV. Induced dipole moment p = α_p E with α_p = 7.4 × 10⁻⁴¹ C m²/V, in C m, and compare with e a_0 = 8.48 × 10⁻³⁰ C m.
4. Why do 2p_x and 2p_y not shift at first order? Give parity and m arguments.
5. A Rydberg state n = 50 has size near n² a_0. Estimate its dipole scale n² e a_0 and Stark shift at E = 100 V/m, in eV. Compare with its binding energy 13.6/2500 eV.
6. Estimate field-ionization field for n = 10: binding 0.136 eV, size 100 a_0. Use E ≈ binding/(e × size).
7. Secular matrix [[0, −3 e a_0 E], [−3 e a_0 E, 0]]: verify eigenvalues and normalized eigenvectors explicitly.
8. Sodium ground state has no degenerate opposite-parity partner nearby. Predict its Stark effect order in E, and what quantity sets its size.

## Essay prompts

1. Degeneracy is the phenomenon: explain how s-p degeneracy creates permanent dipole states, and why other atoms respond quadratically.
2. Fine structure and Stark effect compete in n = 2. Describe the three regimes by field strength and the correct diagonalization order in each.
3. Stark spectroscopy measures fields inside plasmas without probes. Explain the principle and one systematic error that could corrupt the measurement.

## Solutions

1. Shift 3 e a_0 E = 3 × 5.29 × 10⁻¹¹ × 5.0 × 10⁴ eV = 7.9 × 10⁻⁶ eV. Frequency: 7.9 × 10⁻⁶/4.136 × 10⁻¹⁵ = 1.9 × 10⁹ Hz = 1.9 GHz. Larger than the Lamb shift, smaller than fine splitting 10.95 GHz. Intermediate regime: treat Lamb and Stark together for precision.
2. E = 4.37 × 10⁻⁶/(3 × 5.29 × 10⁻¹¹) = 2.75 × 10⁴ V/m. Below this, the Lamb splitting separates 2S_1/2 from 2P_1/2 before the field can mix them fully. Response becomes quadratic in E, linear effect quenched. Real hydrogen's linear Stark effect needs fields above roughly 10⁴ to 10⁵ V/m.
3. Shift scales as E²: at 10⁷ V/m it was −2.3 × 10⁻⁸ eV, so at 10⁶, −2.3 × 10⁻¹⁰ eV. p = 7.4 × 10⁻⁴¹ × 10⁶ = 7.4 × 10⁻³⁵ C m. Ratio to e a_0: 8.7 × 10⁻⁶. The induced dipole is a hundred-thousandth of an atomic dipole. Stiff atom.
4. Diagonal elements vanish by parity: |ψ|² even, z odd. Coupling to 2s requires same m about z; 2p_x, 2p_y are m = ±1 combinations, 2s is m = 0, and z cannot change m. Coupling between 2p_x and 2p_y also fails parity, both odd. Nothing couples; first-order shift zero.
5. Dipole scale: 2500 × 8.48 × 10⁻³⁰ = 2.12 × 10⁻²⁶ C m. Shift scale p E = 2.12 × 10⁻²⁴ J = 1.3 × 10⁻⁵ eV. Binding: 5.44 × 10⁻³ eV. Shift is 0.24 percent of binding at only 100 V/m. Enormous sensitivity, as advertised.
6. E ≈ 0.136 V/(100 × 5.29 × 10⁻¹¹ m) = 0.136/5.29 × 10⁻⁹ = 2.6 × 10⁷ V/m. Modest by laboratory standards. Rydberg atoms field-ionize easily, which detectors exploit.
7. Characteristic equation: E¹ squared minus (3 e a_0 E)² = 0, so E¹ = ±3 e a_0 E. For +3 e a_0 E: −3 e a_0 E × b = 3 e a_0 E × a in components, so b = −a, state (|200⟩ − |210⟩)/√2. For the minus eigenvalue, (|200⟩ + |210⟩)/√2. Normalized, orthogonal. Done.
8. Quadratic. No degenerate partner means first order vanishes by parity, second order through virtual opposite-parity states sets the shift, summarized by the polarizability. Larger, more diffuse atoms have larger polarizability and stronger quadratic response.

## Summary

H' = e E z. Ground state: no first-order shift, quadratic shift −(1/2) α_p E², tiny at laboratory fields. n = 2: degeneracy gives linear splitting ±3 e a_0 E and an unshifted pair, from good states with dipole moments 3 e a_0. Fine structure and Lamb shift quench the linear effect at low fields; crossover near 10⁵ V/m. Rydberg states amplify Stark sensitivity by n² and field-ionize readily.

**What you can now do:** set up the Stark secular matrix, explain linear versus quadratic response from degeneracy and parity, and estimate crossover and ionization fields.

Forward link: Topic 8 replaces the electric field with a magnetic one. The Zeeman effect splits m states, reads out g-factors, and underlies MRI and solar magnetometry.
