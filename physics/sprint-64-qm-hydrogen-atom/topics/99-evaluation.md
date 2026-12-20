# Evaluation — PHYS-064 The Hydrogen Atom

Sprint UUID: c6eb49d9-85cf-42c1-aed3-065a6ac38b99

This evaluation is the only part of the sprint fed back for grading. Your answers determine what the next sprint assumes you know, what it revisits, and where it slows down. The practical project and the engineering appendix are not evaluated and do not affect that judgement. Answer all questions. Show working, units, and the constants you use. State assumptions, such as hydrogen-like scaling or dipole selection rules, when a formula needs them. A wrong answer with visible working is more useful than a blank, because it shows exactly where the gap is. There are no solutions in this PDF. Submit your answers with the sprint UUID above, which also appears in the QR code on the cover. If you photograph handwritten work, keep the UUID visible on the first page and number every answer to match the numbering here. Constants you may use without derivation: ground-state energy magnitude 13.6 eV, Bohr radius a₀ = 0.0529 nm, hc = 1240 eV nm, e^2/(4π ε₀) = 1.44 eV nm, h/(2π) = 1.055 × 10^-34 J s, Bohr magneton μ_B = 5.79 × 10^-5 eV/T, (h/(2π))^2/(2 m_e) = 3.81 eV Å^2 with 1 Å = 0.1 nm. Order-of-magnitude checks earn credit even when arithmetic slips, provided you state the check and notice the discrepancy. Do not look up configurations or spectral wavelengths during the calculation section. The point is to test what the sprint installed, not search skill. Time yourself honestly and report it in the self-report. There is no penalty for taking long. There is a penalty, in misadapted future material, for pretending.

Grading emphasis: calculation questions test fluency with levels, counting, distributions, angular momentum, and configurations. Essay questions test whether the picture behind the formulas is correct, especially orbits versus clouds, degeneracy versus symmetry, and filling order versus capacity. A numerically correct answer built on an orbit picture will be marked as a conceptual gap, because that picture will fail in molecules and solids. State definitions where terms are ambiguous, notably atomic size, probability density, and orbital. If a question seems to need a constant not listed, derive it from listed constants or state the value you assumed.

## Calculation questions

1. Hydrogen starts in n = 4 and drops to n = 2. Compute photon energy in electronvolts, wavelength in nanometres, series name, and spectral region. Then compute the longest and shortest wavelengths possible in that same series, and state what physical process the shortest wavelength corresponds to.
2. List every allowed (l, m) pair for n = 3, name each subshell, and give orbital degeneracy of the shell, electron capacity of the shell, and energy of every state in hydrogen. State which of these numbers change in a many-electron atom and why, in one or two sentences each.
3. Which proposals are forbidden, and which rule forbids each: (a) n = 2, l = 2, m = 0; (b) n = 4, l = 3, m = −3, m_s = −1/2; (c) n = 3, l = 1, m = 2; (d) two electrons both in (2, 1, 0, +1/2); (e) n = 1, l = 0, m = 0, m_s = 0.
4. For the 1s state, state probability density behaviour at the nucleus, most probable radius, mean radius, and approximate probability inside r = a₀ and inside r = 3 a₀. Explain in numbers why maximum density at the nucleus does not mean the electron is usually there. Include shell volume scaling in your explanation.
5. A state has one radial node and two angular nodes. Identify l, find n, name the subshell, give its hydrogen energy, its subshell electron capacity, and the radial peak estimate near n^2 a₀ in nanometres if it is a circular state, stating whether that estimate applies here.
6. Compute centrifugal barrier energy at r = 0.80 Å for l = 1 and l = 2. Compute Coulomb potential energy at the same radius. Form V_eff for l = 2 and interpret the sign and magnitude for where that electron can be.
7. For l = 2, compute |L| in units of h/(2π) and in J s, list allowed L_z values, and compute the cone angle for m = 2. Explain why L_z can never equal |L|, and give the large-l limit of their ratio.
8. A magnetic field of 1.2 T is applied. Compute adjacent orbital m-level Zeeman splitting in electronvolts, spin up-down splitting in electronvolts, and the spin resonance frequency in gigahertz. Compare spin splitting with kT at 300 K, 0.0259 eV, and state one consequence.
9. He+ and Li2+ are hydrogen-like. Compute ground-state energy, first excitation energy 2 → 1 photon energy and wavelength, and characteristic radius a₀/Z for each. State where Z^2 scaling eventually fails and why.
10. Transition analysis: for each of 2p → 1s, 2s → 1s, 3d → 2p, 3d → 1s, state Δl, whether single-photon dipole emission is allowed, and expected relative lifetime where relevant. Give photon energy for the allowed 3d → 2p case by level energies.
11. Write electron configurations for phosphorus Z = 15, iron Z = 26, Fe2+, and copper Z = 29. Count unpaired electrons in each neutral atom. Explain iron ion configuration using removal order, and copper using the known exception.
12. Sodium first ionization energy is 5.14 eV, second is 47.3 eV. Potassium first is 4.34 eV. Estimate Z_eff for the valence electron of each using E = 13.6 Z_eff^2/n^2 with n = 3 for sodium and n = 4 for potassium. Explain the sodium jump between first and second ionization, and why potassium binds its valence electron more weakly despite larger Z.

## Essay questions

1. A student insists the electron orbits the nucleus, quantum mechanics merely restricting orbit radii and tilts. Refute this with at least four specific facts from the sprint: ground-state angular momentum, radial distribution width, nodal planes, space quantization, or density at the nucleus. For each fact, state what the orbit picture predicts and what is observed or calculated. End by stating what Bohr's model got right and why it still failed as a picture.
2. Degeneracy is symmetry made visible. Explain hydrogen degeneracy in l and m, which part survives screening in many-electron atoms, which part survives a magnetic field, and how fine structure and the Lamb shift fit the hierarchy of scales. Give energy magnitudes for gross, fine, and Lamb-scale effects.
3. Starting from screening and penetration, explain the Aufbau order anomaly 4s before 3d, period lengths 2, 8, 8, 18, 18, 32, and one chemical trend across a period and one down a group. Include where the octet rule comes from and one case where it fails.
4. Orbital pictures are used by chemists, materials engineers, and spectroscopists, yet every picture omits something. Discuss probability contours, phase, radial nodes, and degeneracy lifting by environment, using p and d orbitals as examples. State what you would check before trusting an orbital diagram in a technical document.

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It is used to adapt the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which results can you now write from memory without looking: E_n formula, allowed l and m ranges, node counts, most probable radius for 1s, |L| and L_z formulas, selection rule Δl, subshell capacities, Aufbau order up to 4p? Mark each as solid, shaky, or absent.
3. Did density versus radial probability, or capacity versus filling order, cause errors? If so, in which question, and what rule would have prevented it?
4. How long did the sprint take, in how many sittings, and was the topic size right?
5. What is one thing in this sprint you still do not believe or do not understand, stated as sharply as you can?
