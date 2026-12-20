# Evaluation — PHYS-065 Spin and Angular Momentum

Sprint UUID: 96bd6387-a31f-43dd-ab07-b6c05dd86fa7

This evaluation is fed back: your answers are graded and used to adapt later sprints, targeting the exact gaps shown. Answer all questions. Show working, units, and sign conventions, especially electron magnetic moment signs. State assumptions when a formula needs them, such as weak field or LS coupling. A wrong answer with visible working is more useful than a blank. There are no solutions in this PDF. Submit answers with the sprint UUID above, which also appears in the QR code on the sprint cover; quote it exactly so grading attaches to the right sprint. Do not look up solutions during the attempt; note where you got stuck instead, because that information is part of the feedback. Time is not scored. Accuracy of reasoning, checks, and limiting cases is scored.

Constants you may use: h = 6.626 × 10⁻³⁴ J·s, h/(2π) = 1.055 × 10⁻³⁴ J·s, μ_B = 9.27 × 10⁻²⁴ J/T, e = 1.602 × 10⁻¹⁹ C, m_e = 9.11 × 10⁻³¹ kg, k = 1.381 × 10⁻²³ J/K, c = 3.00 × 10⁸ m/s, hc = 1240 eV·nm, proton resonance 42.58 MHz/T, electron resonance 28 GHz/T.

## How to present answers

Write each answer with formula first, numbers second, unit and check last. A check can be a limiting case, order of magnitude, state count, normalisation, or comparison with a remembered scale: electron resonance 28 GHz/T, proton 42.58 MHz/T, μ_B = 9.27 × 10⁻²⁴ J/T, thermal energy at 300 K near 0.026 eV. If result differs from scale by factor 1000, suspect unit conversion between J and eV or MHz and GHz before suspecting physics. For probabilities, verify they lie between 0 and 1 and sum to 1 over all outcomes. For state counting, verify coupled count equals product count. For term symbols, verify J range |L−S| to L+S contains subscript and multiplicity gives S. For spin-orbit shifts, verify degeneracy-weighted centre. These checks are part of physics competence and earn credit even when arithmetic slips.

Coverage map, for your own review after attempting: Questions 1–2 orbital quantisation and Zeeman; 3–4 Stern-Gerlach and sequential measurement; 5–7 spinors and Pauli operators; 8–9 resonance, populations, MRI scale; 10 singlet correlations; 11 terms, Landé factor, selection rules; 12 spin-orbit coupling. Essays test explanation, not recall alone: each expects mechanism, numbers, and a distinguishing prediction or engineering consequence. If an essay answer contains no number, it is probably incomplete. If a calculation answer contains no unit, it is incomplete. Submit legible working in order, labelled by question number, with UUID quoted exactly as above.

## Calculation questions

1. For orbital l = 3, compute |L| in J·s, list m_l values, and find angle between L and z for m_l = 3 and m_l = 1. Hydrogen shell n = 4: count orbital states and total including spin.
2. A p electron, l = 1, m_l = −1, sits in B = 1.5 T along z. Compute μ_z, energy U, and adjacent m_l splitting in J, eV, and frequency.
3. Silver Stern-Gerlach: gradient 150 T/m, magnet length 0.080 m, atom mass 1.79 × 10⁻²⁵ kg, speed 400 m/s. Compute force, acceleration, deflection inside magnet, and separation between spots at magnet exit. State which spin state deflects toward stronger field, with sign reasoning.
4. Spin up along z is measured along axis at 50° to z. Probabilities up and down? From 5,000 atoms, expected counts and fluctuation scale. Then the up output is measured along z again: probabilities, and explain difference from original certainty.
5. Normalise spinor (1, 2) up to phase, compute P(z-up), P(z-down), ⟨S_z⟩, ⟨S_x⟩ in units of h/(4π), and check Bloch length. Is this state an eigenstate of any of S_x, S_y, S_z? Justify.
6. State |ψ⟩ = (|↑⟩ + i|↓⟩)/√2. Compute expectation values ⟨S_x⟩, ⟨S_y⟩, ⟨S_z⟩, probabilities for x, y, z up measurements, and identify the state in axis language.
7. Apply σ_x then σ_y to |↑⟩, and σ_y then σ_x to |↑⟩. Compare results, relate to commutator [σ_x, σ_y], and state implication for simultaneous S_x, S_y values.
8. Electron spin in B = 0.80 T: Zeeman splitting ΔE in J and eV, resonance frequency, lower state identification, population ratio lower/upper at 300 K and at 2.0 K.
9. Proton MRI at 1.5 T and 3.0 T: frequencies, photon energies in eV, thermal excess fraction at 300 K for 3.0 T. A B₁ = 0.80 mT pulse: estimate π pulse duration for protons.
10. Two spin-1/2 particles in singlet state. Particle 1 measured z-up; particle 2 then measured along axis 60° from z. Probability particle 2 is up along that axis? Repeat if particle 2 axis aligns with z, and if perpendicular. Explain using state update.
11. Decode terms 3F_2, 2D_5/2, 1S_0: S, L, J, degeneracy, Landé g where defined. Classify transitions 3F_2 → 3D_1, 3F_2 → 1D_2, 2D_5/2 → 2P_3/2, 1S_0 → 1P_0 as electric-dipole allowed or forbidden, with rule cited each time.
12. Sodium-like doublet L = 1, S = 1/2 with measured separation 0.0040 eV. Find A, individual spin-orbit shifts, weighted centre check, effective internal field estimate from ΔE = 2μ_B B_eff. Repeat bracket calculation for L = 2, S = 1/2 and give separation in terms of A.

## Essay questions

1. Stern-Gerlach gave two spots for silver with l = 0 outer electron. Explain why classical magnets predict a smear, why orbital theory predicts one spot, and why spin-1/2 with g near 2 fits spot count, spacing scale, and sign. Include why spin is not literal rotation, with an estimate.
2. Superposition versus ignorance: use singlet state and sequential Stern-Gerlach to distinguish coherent superposition from classical mixture or hidden labels. State predictions of each model for at least two measurement axis choices and which experiment decides.
3. Compare electron spin resonance, proton NMR/MRI, and atomic Zeeman spectroscopy: frequencies at 1 T, population differences at 300 K, what is detected, and one engineering constraint each. Use numbers, not adjectives.
4. Spin-orbit coupling is tiny in hydrogen and decisive in heavy atoms and spintronic materials. Explain mechanism, Z scaling, interval rule, and two device consequences, one exploiting strong coupling and one requiring weak coupling.

Grading emphasis: correct physical identification before arithmetic. Naming state, axis, sign, and regime, weak field or strong coupling, singlet or triplet, allowed or forbidden, is half the answer. Numerical results without identification cannot be distinguished from coincidence. Conversely, correct setup with one arithmetic slip loses little if checks flag inconsistency. Essays are graded on causal chain: mechanism, quantitative scale, observable consequence. Vague statements such as spin is important in technology earn nothing without device, number, and limiting factor. State uncertainty where approximation used, g_s = 2 instead of 2.0023, LS coupling instead of intermediate coupling, thermal approximation ΔE much smaller than kT. Recognising approximation domain is engineering judgement, tested deliberately in several questions.

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It is used to adapt the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which formulas can you now write from memory without looking: |L| and L_z rules, cos²(θ/2), Pauli matrices, commutator, Zeeman splitting, Larmor frequency, singlet and triplet states, term symbol decoding, selection rules, spin-orbit shift? Mark each solid, shaky, or absent.
3. Did sign errors occur, especially electron moment versus spin direction? Where, and what check would have caught them?
4. How long did the sprint take, in how many sittings, and was topic size right?
5. What is one thing in this sprint you still do not believe or do not understand, stated as sharply as you can?
