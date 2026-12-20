# Evaluation — PHYS-068 Time-Dependent Perturbation Theory and Transitions

Sprint UUID: e6f26eaa-3f88-4390-a809-53565e531a36

This evaluation is the only part of the sprint that is fed back. Your answers here — and only here — are used to judge what you have mastered, what gaps remain, and how later material should adapt. The topics, practical project, and appendix are not graded and do not affect that judgement. Answer all questions. Show working, units, and stated assumptions. A wrong answer with visible working is more useful than a blank, because it shows exactly where the gap is. There are no solutions in this PDF. Submit your answers together with the sprint UUID above, which also appears in the QR code on the sprint cover; quote it exactly so your answers are matched to this sprint. Use h/(2π) = 6.582×10⁻¹⁶ eV·s and h = 4.136×10⁻¹⁵ eV·s where needed. Constants: c = 3.00×10⁸ m/s, 1 eV = 1.602×10⁻¹⁹ J.

Work without notes first, then check constants if needed; note where you consulted anything, since that itself is useful feedback. Aim for roughly ninety minutes. Order matters less than completeness: if a question stalls you, write what you do know — the relevant formula, the regime, the expected size of the answer — and move on. Several questions deliberately mix topics: a linewidth question that needs a lifetime, a laser question that needs a mode spacing and a gain width, a selection-rule question that ends in a lifetime comparison. That mixing is the point. Real problems do not announce which topic they belong to, and the skill being tested is choosing the right tool, stating its validity conditions, and carrying units through to a number whose size you can defend. Where a question asks for comment, two or three sentences with a physical reason earn more than a paragraph of restatement. Estimates within a factor of two, with sound reasoning, are acceptable where the question says estimate; exact-looking answers with no reasoning are not.

## Calculation questions

1. A system starts in state i. After a pulse, amplitudes are c_i = 0.80, c_a = 0.60i, all others zero. Find the probability of each state, check normalization, and state whether first-order theory would have been trustworthy to predict c_a.
2. A transition energy is 2.48 eV. Find the wavelength, ordinary frequency, and Bohr angular frequency. Which colour region is this?
3. A constant perturbation with |H′_fi| = 4.0×10⁻⁷ eV acts at exact resonance for 0.25 μs. Find the first-order transition probability. Repeat for detuning ΔE = 4.0×10⁻⁵ eV, giving the maximum probability over time, and comment on the difference.
4. A laser pulse lasts 2.0 ps. Estimate its energy bandwidth h/t in eV. Can it selectively excite one of two levels separated by 0.0050 eV? What pulse duration would you choose instead, roughly?
5. A driven two-level system has Ω/(2π) = 12 MHz on resonance. Find π-pulse and π/2-pulse durations. If detuning Δ = Ω is introduced, find the maximum upper-state probability and the generalized Rabi frequency.
6. A dipole matrix element is d = 3.0×10⁻²⁹ C·m and the field amplitude is E₀ = 2.0×10³ V/m. Compute Ω and the π-pulse time. Intensity is then quadrupled; what happens to both?
7. Fermi's golden rule: |H′_fi| = 1.5×10⁻⁶ eV, ρ(E_f) = 2.0×10⁶ states per eV. Compute the rate W and lifetime τ. State two conditions for the rule's validity.
8. An excited level decays with partial rates 6.0×10⁷ /s and 2.0×10⁷ /s radiatively, plus 2.0×10⁷ /s non-radiatively. Find lifetime, both branching ratios, and quantum yield.
9. Two transitions share the same dipole matrix element; wavelengths are 500 nm and 5.0 μm. Ratio of Einstein A coefficients and of lifetimes? Explain the physical origin of the scaling.
10. Classify each hydrogen transition as electric-dipole allowed or forbidden, with the rule used: 4d → 2p; 4s → 2s; 5f → 4d; 3p → 3s. For one forbidden case, name a decay channel that remains.
11. A line has excited-state lifetime 8.0 ns. Find natural linewidth in Hz. The same line in sodium vapour at 600 K has Doppler width near 1.9 GHz. Which dominates, by what factor, and name two ways to recover narrow-line information.
12. A laser cavity has length L = 0.45 m and mirror product R₁R₂ = 0.97. Find threshold gain coefficient and longitudinal mode spacing. If gain linewidth is 1.2 GHz, about how many modes oscillate?

## Essay questions

Write in complete sentences. Each essay should state the governing formula or principle, apply it to the situation, and name at least one limit or failure mode. Diagrams described in words are welcome where they clarify; a labelled sketch of a resonance peak, a level scheme, or a population curve often carries an argument faster than prose. Avoid restating the question. The marker is looking for mechanism: what causes what, what scales with what, and what would change if a parameter doubled.

1. Starting from the first-order amplitude integral, explain how resonance, Fermi's golden rule, and exponential decay each emerge, and state where each approximation breaks.
2. Absorption and stimulated emission have equal strength per atom. Explain how lasers nevertheless amplify, what population inversion costs in three- versus four-level schemes, and what clamps gain above threshold.
3. Selection rules are exact zeros, yet forbidden lines are observed and used. Explain the origin of the zeros, the channels that remain, and one application where forbiddenness is the point.
4. A colleague proposes a brighter, shorter laser pulse to excite one narrow line more selectively. Criticize the proposal using bandwidth, power broadening, and saturation, and propose a better operating point.

## Self-report

There is no advantage in overstating confidence. If Rabi calculations felt mechanical but selection rules felt like memorized lists, say so; the next sprint can then rebuild the weak part from symmetry instead of repeating the strong part. Equally, if a topic felt easy because the exercises resembled the worked examples too closely, that is worth reporting, because transfer to unlike problems is the real test.

Answer briefly and honestly; this guides adaptation and is not scored for correctness.

1. Which topic felt least secure, and at which specific step did you first lose the thread?
2. Rate your confidence from 1 to 5 on: setting up amplitudes and matrix elements; Rabi and pulse-area calculations; golden-rule rates; selection rules; linewidth estimates.
3. Did you use the worked examples before attempting exercises, after, or not at all?
4. What one question about transitions remains open for you after this sprint?

## A note on constants and significant figures

Two significant figures are enough throughout; three where a given value carries three. If your answer differs from a neighbour's in the second figure but the method matches, the physics is right. If it differs by a factor of 2π, suspect a frequency-versus-angular-frequency slip, the most common error in this sprint. If it differs by 10³, suspect electronvolt-versus-joule or nanometre-versus-metre conversion. Naming the likely slip in your self-report is itself evidence of understanding.

## After you finish

Before submitting, reread each answer once for units, signs, and order of magnitude. Check that probabilities lie between zero and one, that lifetimes and rates are reciprocals where they should be, and that every resonance condition matches energies on both sides. Note any question where you guessed a formula rather than deriving or recalling it with confidence, and list those in the self-report. That list, more than the score, decides what the next sprint repairs first.
