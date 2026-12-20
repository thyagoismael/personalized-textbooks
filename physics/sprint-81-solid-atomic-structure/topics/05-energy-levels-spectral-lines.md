# Topic 5 — Atomic Energy Levels and Spectral Lines

Heat sodium vapour and it glows an intense yellow: two closely spaced lines at 589.0 and 589.6 nanometres, the sodium D lines, familiar from street lamps. Every element has such a fingerprint — a set of discrete wavelengths it emits and absorbs. Spectroscopy, the study of these lines, is how we know the composition of stars, how quantum mechanics was forced into existence, and how the energy-level structure of atoms is measured. A spectral line is a transition between two energy levels of the atom, and its wavelength reports the energy difference exactly.

## Levels, transitions, and the Rydberg formula

An atom's electrons occupy a ground state of lowest total energy and excited states above it. When an atom drops from an upper level to a lower one, it emits a photon whose energy equals the difference: E(photon) = E(upper) − E(lower) = hc/λ. Absorption is the reverse. Because levels are discrete, wavelengths are discrete — lines, not a continuum. With hc = 1240 eV·nm, a visible photon of 500 nm carries 2.48 eV; the sodium D photon at 589 nm carries 2.105 eV, the energy of sodium's 3p level above its 3s ground state.

For hydrogen the levels are E(n) = −13.6 eV/n², and transitions obey the **Rydberg formula**,

$$ 1/λ = R (1/n₁² − 1/n₂²) $$

with R = 1.097 × 10⁷ m⁻¹ and n₂ above n₁. Transitions to n₁ = 1 form the Lyman series in the ultraviolet (Lyman-alpha at 121.6 nm, 10.2 eV); to n₁ = 2, the Balmer series in the visible (H-alpha at 656.3 nm, H-beta at 486.1 nm, converging to a limit at 364.6 nm); to n₁ = 3, the Paschen series in the infrared. The series limit, where n₂ → ∞, is the ionisation threshold from that level: 13.6 eV from the ground state, 3.40 eV from n = 2. Beyond the limit lies a continuum, since a freed electron can carry any kinetic energy.

## Many-electron levels and term symbols

In many-electron atoms the level structure is richer because electron–electron interactions split a configuration into several levels. The total orbital angular momentum L and total spin S combine the individual electrons' contributions, and levels are labelled by **term symbols** of the form (2S+1)L(J), where L is written S, P, D, F for L = 0, 1, 2, 3, the superscript is the spin multiplicity 2S + 1, and the subscript J is the total angular momentum. Sodium's ground state, one 3s electron outside a closed core, is ²S(1/2). Its 3p excited state splits by spin–orbit coupling into ²P(1/2) and ²P(3/2), separated by 0.0021 eV — exactly the D-line doublet at 589.6 and 589.0 nm. Carbon's ground configuration 2p² gives a ³P ground term, as Hund's rules require: maximum S first (S = 1, multiplicity 3), then maximum L.

**Hund's rules** in full: (1) maximise S; (2) for that S, maximise L; (3) for a less-than-half-filled subshell, J = |L − S| is lowest; for more than half-filled, J = L + S is lowest. Oxygen (2p⁴, more than half-filled) has ground term ³P(2); carbon (2p², less than half) has ³P(0). The degeneracy of a level, counting magnetic sublevels, is 2J + 1, which matters for intensities and for statistical mechanics.

## Selection rules

Not every pair of levels connects by emitting a photon. For electric-dipole radiation — the dominant process — the **selection rules** require: parity must change; the orbital angular momentum of the jumping electron changes by Δl = ±1; total spin is unchanged, ΔS = 0 (approximately, weakening for heavy atoms); ΔJ = 0 or ±1, but J = 0 to J = 0 is forbidden. Sodium's 3p → 3s transition has Δl = −1 and is strong. A 3d → 3s transition (Δl = −2) is forbidden as electric dipole and proceeds only by much slower routes; such **metastable** levels can live milliseconds to seconds instead of the typical 10 nanoseconds, storing energy that lasers exploit. The green auroral line of atomic oxygen at 557.7 nm is a forbidden transition (¹S → ¹D, ΔS = 0 but ΔL = 2 and no parity change) with an upper-state lifetime near 0.7 seconds; it shines in the thin upper atmosphere precisely because collisions there are too rare to quench the level first.

Selection rules explain spectral simplicity: hydrogen's Balmer lines are all Δl = ±1 transitions into n = 2, and alkali spectra resemble hydrogen's because one valence electron jumps outside a closed core. Alkali levels fit a Rydberg-like formula with a **quantum defect** δ: E = −13.6 eV/(n − δ)², where δ measures core penetration — large for s states (sodium 3s: δ ≈ 1.37), small for d states (δ ≈ 0.01), since d electrons stay outside the core and see a nearly pure +1 charge.

## Fine structure and spin–orbit coupling

An electron's spin interacts with the magnetic field it experiences moving through the atom's electric field: **spin–orbit coupling**. It splits levels with L above 0 into J components — the sodium doublet is the textbook case — and grows rapidly with nuclear charge, roughly as Z⁴ for hydrogen-like atoms. In heavy atoms it reaches tenths of an electronvolt or more, comparable to level spacings themselves, and the coupling scheme shifts from LS coupling (L and S separately meaningful) toward jj coupling. The same interaction, relativistically enhanced, drives the chemistry anomalies of Topic 8.

> **Misconception:** Each spectral line corresponds to one electron falling between two orbits, and the number of lines equals the number of orbit pairs. Levels belong to the whole atom, not to individual electrons; a configuration splits into multiple terms, selection rules forbid most conceivable transitions, and some allowed-looking lines are absent while forbidden ones appear faintly under special conditions. Iron, with its open 3d shell, has thousands of observed lines — a term-structure forest, not a ladder.

## Worked examples

**Example 1 — Balmer H-alpha from the Rydberg formula.** For n₁ = 2, n₂ = 3: 1/λ = 1.097 × 10⁷ × (1/4 − 1/9) = 1.097 × 10⁷ × 0.1389 ≈ 1.524 × 10⁶ m⁻¹, so λ ≈ 6.56 × 10⁻⁷ m = 656 nm. Photon energy: 1240/656 ≈ 1.89 eV, matching the level difference 13.6 × (1/4 − 1/9) = 13.6 × 0.1389 ≈ 1.89 eV. This red line dominates emission nebulae and gives hydrogen gas its pink glow in discharge tubes.

**Example 2 — Sodium quantum defect.** Sodium's ionisation energy is 5.139 eV, the binding of its 3s ground state. Writing 5.139 = 13.6/(n(eff))² gives (n(eff))² = 2.646, n(eff) ≈ 1.627, so the quantum defect is δ = 3 − 1.627 ≈ 1.37. The 3s electron behaves as if in a hydrogen-like orbit of effective n = 1.63 around a +1 core: penetration into the neon core binds it far more than a pure n = 3 orbit (1.51 eV) would. For lithium's 2s (binding 5.392 eV): n(eff) = √(13.6/5.392) ≈ 1.588, δ ≈ 0.41 — smaller core, smaller defect.

**Example 3 — The sodium doublet splitting.** The D lines at 589.0 and 589.6 nm differ by 0.6 nm. The energy splitting is approximately hc Δλ/λ² = 1240 × 0.6/(589)² ≈ 744/346921 ≈ 0.00214 eV, about 17 cm⁻¹ in spectroscopic wavenumbers. This is the spin–orbit splitting of sodium's 3p level. Compare hydrogen's 2p fine-structure splitting, about 4.5 × 10⁻⁵ eV: sodium's larger Z and core penetration amplify the effect roughly fiftyfold.

## Exercises

1. Compute the wavelength and photon energy of the hydrogen transition n = 4 → n = 2 (H-beta) using the Rydberg formula, and check against 486.1 nm.
2. A spectral line is observed at 434.0 nm in hydrogen. Show it is the Balmer transition from n = 5, by computing the level difference in eV.
3. Give ground-state term symbols (with J) for nitrogen (2p³), fluorine (2p⁵), and calcium ([Ar]4s²). State each level's degeneracy 2J + 1.
4. Which of these transitions are electric-dipole allowed? (a) sodium 4s → 3p; (b) sodium 4d → 3s; (c) hydrogen 2s → 1s; (d) hydrogen 2p → 1s. Justify each with selection rules.
5. Potassium's 4s binding energy is 4.341 eV. Find its quantum defect and compare with sodium's 1.37 and lithium's 0.41. What trend do you see and why?
6. The auroral oxygen line at 557.7 nm is forbidden, with upper-state lifetime about 0.7 s, while an allowed transition lives about 10 ns. Estimate the ratio of emission rates, and explain why the forbidden line is nevertheless bright in the upper atmosphere but absent in a laboratory discharge at atmospheric pressure.

### Solutions

1. 1/λ = 1.097 × 10⁷ × (1/4 − 1/16) = 1.097 × 10⁷ × 0.1875 ≈ 2.057 × 10⁶ m⁻¹, λ ≈ 486 nm. Energy: 1240/486 ≈ 2.55 eV; check: 13.6 × 0.1875 = 2.55 eV.
2. Photon energy: 1240/434.0 ≈ 2.857 eV. Balmer differences: 13.6 × (1/4 − 1/n²). Setting equal to 2.857 gives 1/4 − 1/n² = 0.2101, so 1/n² = 0.0399, n² ≈ 25.1, n = 5. Confirmed.
3. Nitrogen 2p³: half-filled, S = 3/2, L = 0, term ⁴S(3/2), degeneracy 4. Fluorine 2p⁵: one hole in the shell, equivalent to one p electron for L and S but more than half-filled, so J = L + S = 3/2: ²P(3/2), degeneracy 4. Calcium 4s²: closed subshell, S = 0, L = 0, ¹S(0), degeneracy 1.
4. (a) Δl = +1 for the jumping electron in absorption (3p to 4s is Δl = −1 in emission): allowed. (b) Δl = −2: forbidden as electric dipole. (c) 2s → 1s has Δl = 0 and no parity change: forbidden (it decays by two-photon emission, lifetime about 0.12 s). (d) Δl = −1, parity changes: allowed — Lyman-alpha.
5. n(eff) = √(13.6/4.341) ≈ √3.133 ≈ 1.770, δ = 4 − 1.770 ≈ 2.23. The defect grows down the group (0.41, 1.37, 2.23) because the s electron penetrates a larger core with more inner shells; the effective n stays near 1.6–1.8 while nominal n climbs.
6. Rates are inverse lifetimes: allowed about 10⁸ per second, forbidden about 1.4 per second, ratio near 10⁸. In the upper atmosphere the density is so low that an excited oxygen atom typically waits undisturbed for the full 0.7 s and radiates. At atmospheric pressure collisions occur every nanosecond or so and remove the excitation as heat long before the slow radiation can happen — collisional quenching.

## Essay prompts

1. Selection rules are approximate: spin selection weakens in heavy atoms, and forbidden lines appear in nebulae and aurorae. Discuss what "forbidden" really means physically, and how astronomers turned forbidden lines into diagnostics of density and temperature.
2. The quantum defect packages core penetration into one number per series. Compare this semi-empirical description with Slater's rules and the Madelung rule: what do such compressed summaries preserve, what do they hide, and when does each stop being trustworthy?
