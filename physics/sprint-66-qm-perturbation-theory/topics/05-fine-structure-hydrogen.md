# Topic 5 — Fine Structure of Hydrogen I: Relativity and Spin-Orbit Coupling

Look at a hydrogen spectral line through a good spectrometer. The single line predicted by E_n = −13.6 eV / n² is not single. It is a close group of lines, split by about one part in 10⁵. That splitting is the **fine structure**. It was a crisis for early quantum theory and is now a triumph of perturbation theory: two small corrections, relativity and spin-orbit coupling, account for the pattern quantitatively. This topic builds both corrections and their sizes.

## The small parameter: α²

The electron in hydrogen moves at roughly v ≈ α c, where **α**, the **fine-structure constant**, is:

$$ α = e²/(4π ε_0 (h/(2π)) c) ≈ 1/137.036 $$

So v/c ≈ 0.0073. Relativistic corrections enter at order (v/c)² = α² ≈ 5.3 × 10⁻⁵. That is the size of fine structure relative to the gross levels, and it tells you the perturbation parameter before any calculation. H_0 is nonrelativistic hydrogen. H' collects terms of relative order α². First-order perturbation theory in H' gives energies accurate to relative order α⁴, about 3 × 10⁻⁹, before still smaller effects, Topic 6, take over. Know your small parameter. It sets expectations and catches algebra errors: any fine-structure shift coming out at 10⁻² of E_n is wrong on sight.

## Correction 1: relativistic kinetic energy

Relativistic kinetic energy expands as p²/(2m) − p⁴/(8 m³ c²) + …. The first term is in H_0. The second is a perturbation:

$$ H_r' = −p⁴/(8 m³ c²) $$

Its expectation value in hydrogen states gives:

$$ E_r¹ = −[E_n²/(2 m c²)] × [4n/(l + 1/2) − 3] $$

where l is the orbital angular momentum quantum number and m c² = 511 keV. The shift is always negative: relativity makes the electron effectively heavier at speed, deepening binding. It depends on l, not only n, so it lifts part of the hydrogen degeneracy. States with small l penetrate closer to the nucleus, move faster there, and shift more. For n = 1, l = 0: E_r¹ = −(13.6²/(2 × 511,000)) × (8 − 3) eV = −9.0 × 10⁻⁴ eV. Keep this number. It is larger than the total fine-structure shift of the ground state, because other terms partly cancel it. Cancellations between corrections are normal; do not panic when individual terms exceed the total.

## Correction 2: spin-orbit coupling

The electron has spin, a magnetic moment. Orbiting the nucleus, it sees the nucleus circling it, a current loop, a magnetic field at the electron. Spin moment in that field: an energy depending on the relative orientation of spin **S** and orbital angular momentum **L**. This is **spin-orbit coupling**:

$$ H_so' = [1/(2 m² c²)] × (1/r)(dV/dr) × L·S $$

The factor 1/2 is the **Thomas precession** correction, a relativistic kinematic effect; the naive rest-frame argument overcounts by two. For hydrogen, V = −e²/(4π ε_0 r), and the expectation value gives:

$$ E_so¹ = [E_n²/(m c²)] × n [j(j+1) − l(l+1) − 3/4] / [l (l + 1/2)(l + 1)] $$

where j is total angular momentum, j = l ± 1/2. Note the structure. The shift depends on j: spin aligned with orbit versus against it split apart. For l = 0 it vanishes, correctly, since L = 0; the formula's denominator warns you not to apply it there. And the good states are |n l j m_j⟩, Topic 4's lesson: H_so' is diagonal in j, not in m_l and m_s separately. Choose the basis the perturbation respects.

## Correction 3: the Darwin term

A third term of the same order, the **Darwin term**, comes from the electron's relativistic position jitter, zitterbewegung in the Dirac theory, smearing its charge over a Compton-scale volume. It affects only l = 0 states, which have probability density at the nucleus:

$$ E_D¹ = α⁴ m c²/(2 n³), for l = 0; zero otherwise $$

For n = 1: α⁴ = 2.84 × 10⁻⁹, times 511,000 eV, divided by 2: +7.2 × 10⁻⁴ eV. Add the relativistic term −9.0 × 10⁻⁴ eV and spin-orbit zero: total ground-state fine shift −1.8 × 10⁻⁴ eV. The cancellation between −9.0 and +7.2, in units of 10⁻⁴ eV, is real physics, not fine-tuning. All three terms come from one relativistic theory, the Dirac equation, expanded. Perturbation theory is how you extract its predictions order by order without solving it in full.

> **Misconception:** "Fine structure is a small fudge added to make theory match experiment." Wrong direction. The three corrections are derived, with no adjustable parameters, from relativity plus spin. They predicted splittings that spectroscopy then confirmed, including the exact degeneracy pattern of Topic 6. A fudge fits numbers. This predicted a pattern.

## Worked examples

**Example 1 — size check.** Estimate the fine shift of n = 2 levels: |E_2| = 3.4 eV, times α² = 5.3 × 10⁻⁵ gives 1.8 × 10⁻⁴ eV as the scale, with formula prefactors reducing it. Actual shifts, Topic 6: −5.7 × 10⁻⁵ and −1.1 × 10⁻⁵ eV. Same order. Frequency equivalent of the splitting 4.5 × 10⁻⁵ eV: divide by h = 4.136 × 10⁻¹⁵ eV s, giving 1.1 × 10¹⁰ Hz, about 11 GHz, microwave territory. Check: optical line near 656 nm, splitting in wavelength near 0.016 nm. Resolving it needs resolving power near 40,000. That is why fine structure waited for good spectrometers.

**Example 2 — spin-orbit splitting of 2p.** n = 2, l = 1. Prefactor E_n²/(m c²) = 11.56/511,000 = 2.26 × 10⁻⁵ eV. For j = 3/2: bracket j(j+1) − l(l+1) − 3/4 = 3.75 − 2 − 0.75 = 1. So E_so = 2.26 × 10⁻⁵ × 2 × 1/(1 × 1.5 × 2) = 2.26 × 10⁻⁵ × 0.667 = +1.51 × 10⁻⁵ eV. For j = 1/2: bracket = 0.75 − 2 − 0.75 = −2. E_so = 2.26 × 10⁻⁵ × 2 × (−2)/3 = −3.02 × 10⁻⁵ eV. Splitting from spin-orbit alone: 4.53 × 10⁻⁵ eV. The relativistic term is the same for both j at fixed l, so it cancels in the splitting. Total 2p splitting equals the spin-orbit splitting. Clean.

**Example 3 — relativistic term for 2s versus 2p.** Prefactor E_n²/(2 m c²) = 1.13 × 10⁻⁵ eV. 2s, l = 0: bracket 8/(0.5) − 3 = 13, shift −1.47 × 10⁻⁴ eV. 2p, l = 1: bracket 8/1.5 − 3 = 2.33, shift −2.64 × 10⁻⁵ eV. The 2s electron dives through the nucleus region and pays a far larger relativistic price. Then the Darwin term repays 2s by +9.1 × 10⁻⁵ eV, and spin-orbit adjusts 2p. Topic 6 totals the ledger and finds a famous degeneracy surviving.

## Calculation exercises

1. Compute α² and α⁴ from α = 1/137.036. What relative accuracy does first-order fine-structure theory claim for hydrogen energies?
2. Electron speed in hydrogen ground state is about α c. Compute it in m/s, and (v/c)². Compare (1/2) m v² with 13.6 eV as a consistency check.
3. Compute E_r¹ for n = 3, l = 2 and n = 3, l = 0. Which shifts more, and what is the physical reason?
4. Compute E_so¹ for n = 3, l = 2, j = 5/2 and j = 3/2. Find the splitting.
5. Compute the Darwin shift for n = 2, l = 0 and n = 3, l = 0. Verify the 1/n³ scaling numerically.
6. Total the three corrections for 1s and express the shift as a fraction of 13.6 eV. Compare with α²/4.
7. A spectral line at 486 nm has fine splitting 4.5 × 10⁻⁵ eV. Estimate the wavelength splitting and the resolving power needed.
8. Why does spin-orbit coupling vanish for l = 0, in one physical sentence and one formula sentence?

## Essay prompts

1. Three corrections, one small parameter. Explain how α organizes the whole calculation, and how you would use it to catch an algebra error.
2. The Thomas factor 1/2: a naive argument gives twice the observed spin-orbit coupling. What does this teach about deriving relativistic effects from rest-frame intuition?
3. Individual fine-structure terms partly cancel. When is cancellation between corrections a sign of deep structure, and when is it a warning that your split is bad?

## Solutions

1. α² = 5.33 × 10⁻⁵. α⁴ = 2.84 × 10⁻⁹. First-order in H' captures relative order α², leaving relative error near α⁴, about 3 × 10⁻⁹, until other physics, Topic 6, enters at that scale.
2. v = c/137.036 = 2.19 × 10⁶ m/s. (v/c)² = 5.33 × 10⁻⁵. (1/2) m v² = 0.5 × 9.11 × 10⁻³¹ × (2.19 × 10⁶)² = 2.18 × 10⁻¹⁸ J = 13.6 eV. Consistent: kinetic energy equals binding energy magnitude, as the virial theorem requires.
3. E_3 = −13.6/9 = −1.511 eV. Prefactor E_n²/(2 m c²) = 2.284/1,022,000 = 2.23 × 10⁻⁶ eV. l = 2: bracket 12/2.5 − 3 = 1.8, shift −4.0 × 10⁻⁶ eV. l = 0: bracket 12/0.5 − 3 = 21, shift −4.7 × 10⁻⁵ eV. Small l penetrates to high speed near the nucleus and shifts more.
4. Prefactor E_n²/(m c²) = 4.47 × 10⁻⁶ eV. Denominator l(l+1/2)(l+1) = 2 × 2.5 × 3 = 15. j = 5/2: bracket 8.75 − 6 − 0.75 = 2. E_so = 4.47 × 10⁻⁶ × 3 × 2/15 = +1.79 × 10⁻⁶ eV. j = 3/2: bracket 3.75 − 6 − 0.75 = −3. E_so = 4.47 × 10⁻⁶ × 3 × (−3)/15 = −2.68 × 10⁻⁶ eV. Splitting 4.47 × 10⁻⁶ eV.
5. n = 2: 7.24 × 10⁻⁴/8 = 9.1 × 10⁻⁵ eV. n = 3: 7.24 × 10⁻⁴/27 = 2.7 × 10⁻⁵ eV. Ratio 27/8 = 3.375; 9.1/2.7 = 3.37. Scaling confirmed.
6. E_r = −9.05 × 10⁻⁴, E_D = +7.24 × 10⁻⁴, E_so = 0. Total −1.81 × 10⁻⁴ eV. Fraction of 13.6: 1.33 × 10⁻⁵. α²/4 = 1.33 × 10⁻⁵. Exact agreement, as Topic 6's combined formula requires.
7. Δλ = λ² ΔE/(h c), h c = 1240 eV nm. Δλ = 486² × 4.5 × 10⁻⁵/1240 = 236,000 × 4.5 × 10⁻⁵/1240 ≈ 0.0086 nm. Resolving power λ/Δλ ≈ 486/0.0086 ≈ 57,000. Serious spectrometer, routine today, heroic in 1916.
8. Physical: l = 0 means no orbital motion, no current loop, no magnetic field at the electron from orbiting. Formula: L·S has expectation proportional to j(j+1) − l(l+1) − 3/4 with j = 1/2, l = 0, giving 0.75 − 0 − 0.75 = 0.

## Summary

Fine structure is perturbation theory with small parameter α² ≈ 5.3 × 10⁻⁵. Relativistic kinetic correction: always negative, larger for small l. Spin-orbit coupling: splits j = l ± 1/2, zero for l = 0, good states |n l j m_j⟩. Darwin term: l = 0 only, positive. Terms partly cancel; totals land at relative order α²/4 for the ground state, −1.8 × 10⁻⁴ eV.

**What you can now do:** estimate fine-structure sizes from α alone, compute each of the three corrections, and explain physically why each has its sign and its l, j dependence.

Forward link: Topic 6 adds the three terms into one formula, finds the degeneracy that survives, and meets the Lamb shift, where perturbation theory needed quantum field theory to finish the job.
